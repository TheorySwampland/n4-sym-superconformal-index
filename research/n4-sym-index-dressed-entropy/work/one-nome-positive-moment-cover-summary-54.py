"""Aggregate successful batch-54 and preserved batch-53 radial patches using exact rational endpoints.

Run: uv run python <this-file>
This only reads existing certificate outputs. It writes the final summary
after their union covers [4/5,1) and every required check passes.
An incomplete cover prints its remaining gaps and exits with status 1.
"""

import json
import re
from decimal import Decimal
from fractions import Fraction
from pathlib import Path

BASE = Path(__file__).parent
OUTPUT = BASE/'one-nome-positive-moment-cover-summary-54.json'
PATTERN = 'one-nome-positive-moment-circle-taylor-5[34]-r*.json'
TARGET = (Fraction(4,5),Fraction(1))
PADDING = Fraction(6,25)
STATUS_PREFIX = 'Passed outward complete circle Taylor certificate'
DECIMAL_ENDPOINT = re.compile(r'^[+-]?\d+(?:\.\d+)?$')
FILE_ENDPOINTS = re.compile(
    r'^one-nome-positive-moment-circle-taylor-5[34]-r([0-9p]+)-([0-9p]+)\.json$')


def require(condition,message):
    if not condition:
        raise ValueError(message)


def exact_endpoint(value):
    require(isinstance(value,str) and DECIMAL_ENDPOINT.fullmatch(value),
            f'Radius endpoint must be an exact decimal string: {value!r}')
    return Fraction(value)


def exact_number(value):
    require(isinstance(value,(int,Decimal)) and not isinstance(value,bool),
            f'Expected a finite JSON number, got {value!r}')
    if isinstance(value,Decimal):
        require(value.is_finite(),f'Nonfinite number: {value!r}')
    return Fraction(value)


def fraction_pair(interval):
    return [str(interval[0]),str(interval[1])]


def decimal_pair(interval):
    return [str(Decimal(value.numerator)/Decimal(value.denominator))
            for value in interval]


def merge_intervals(intervals):
    merged = []
    for low,high in sorted(intervals):
        if not merged or low > merged[-1][1]:
            merged.append([low,high])
        else:
            merged[-1][1] = max(merged[-1][1],high)
    return merged


def remaining_gaps(merged):
    cursor = TARGET[0]
    gaps = []
    for low,high in merged:
        if high < TARGET[0] or low > TARGET[1]:
            continue
        low,high = max(low,TARGET[0]),min(high,TARGET[1])
        if low > cursor:
            gaps.append((cursor,low))
        cursor = max(cursor,high)
    if cursor < TARGET[1]:
        gaps.append((cursor,TARGET[1]))
    return gaps


def inspect_patch(path):
    data = json.loads(path.read_text(),parse_float=Decimal)
    require(str(data.get('status','')).startswith(STATUS_PREFIX),
            'Output does not carry the successful Taylor-certificate status')
    raw_endpoints = data['radial_interval_exact']
    require(len(raw_endpoints)==2,'Expected two radial endpoints')
    low,high = map(exact_endpoint,raw_endpoints)
    require(low < high,'Radial interval must have positive width')
    match = FILE_ENDPOINTS.fullmatch(path.name)
    require(match is not None,'Unexpected certificate filename')
    filename_endpoints = tuple(Fraction(part.replace('p','.')) for part in match.groups())
    require(filename_endpoints==(low,high),'Filename and exact endpoints disagree')
    require(data['moment_order']==24,'Moment order must be 24')
    require(Fraction(data['localization_padding'])==PADDING,
            'Localization padding must be exactly 6/25')
    clearance = exact_number(data['global_localization_clearance_lower'])
    require(clearance>PADDING,'Certified localization clearance does not exceed 6/25')
    vertices = data['vertex']
    cells = data['cell']
    require(len(vertices)==37,'Expected 37 vertex certificates')
    require(len(cells)==25,'Expected 25 cell certificates')
    vertex_labels = {row['label'] for row in vertices}
    cell_locations = {tuple(exact_number(value) for value in row['lower_left'])
                      for row in cells}
    require(len(vertex_labels)==37,'Vertex labels are not distinct')
    require(len(cell_locations)==25,'Cell locations are not distinct')
    vertex_max = max(exact_number(row['rate_upper']) for row in vertices)
    cell_max = max(exact_number(row['rate_upper']) for row in cells)
    require(vertex_max<Fraction(-5,32),'A vertex rate is not strictly below -5/32')
    require(cell_max<Fraction(-1,32),'A cell rate is not strictly below -1/32')
    terminal = high == 1
    if terminal:
        require(data.get('real_nonpositive_slope_terminal_transfer') is True, 'Endpoint 1 requires the real-slope monotonicity theorem')
        require(data.get('radial_upper_endpoint_open') is True, 'Boundary endpoint must be open')
        require(cell_max<Fraction(-1,8), 'Terminal cell rate must be below -1/8')
    require(exact_number(data['largest_vertex_rate_upper'])==vertex_max,
            'Stored largest vertex rate disagrees with the individual bounds')
    require(exact_number(data['largest_cell_rate_upper'])==cell_max,
            'Stored largest cell rate disagrees with the individual bounds')
    arcs = data['accepted_half_circle_intervals']
    evaluations = data['circle_interval_evaluations']
    require(isinstance(arcs,int) and arcs>0,'Invalid accepted arc count')
    require(arcs==len(data['half_circle_partition_in_units_of_pi']),
            'Accepted arc count disagrees with the stored partition')
    require(isinstance(evaluations,int) and evaluations>=arcs,
            'Invalid circle-interval evaluation count')
    elapsed = exact_number(data['elapsed_seconds'])
    require(elapsed>=0,'Negative elapsed time')
    record = {
        'file':path.name,
        'radial_interval_decimal':raw_endpoints,
        'radial_interval_exact':fraction_pair((low,high)),
        'vertex_count':len(vertices),'cell_count':len(cells),
        'terminal_monotone_transfer':terminal,'radial_upper_endpoint_open':terminal,
        'largest_vertex_rate_upper':float(vertex_max),
        'largest_cell_rate_upper':float(cell_max),
        'accepted_half_circle_intervals':arcs,
        'circle_interval_evaluations':evaluations,
        'elapsed_seconds':float(elapsed),
        'global_localization_clearance_lower':float(clearance),
        'moment_order':24,'localization_padding':'6/25',
    }
    return record,(low,high),vertex_labels,cell_locations


def main():
    patches = []
    intervals = []
    failures = []
    expected_vertices = None
    expected_cells = None
    for path in sorted(BASE.glob(PATTERN)):
        try:
            record,interval,vertices,cells = inspect_patch(path)
            if expected_vertices is None:
                expected_vertices,expected_cells = vertices,cells
            require(vertices==expected_vertices,'Vertex labels differ between patches')
            require(cells==expected_cells,'Auxiliary cells differ between patches')
            patches.append(record)
            intervals.append(interval)
        except (ValueError,KeyError,TypeError,json.JSONDecodeError) as error:
            failures.append({'file':path.name,'reason':str(error)})
    merged = merge_intervals(intervals)
    gaps = remaining_gaps(merged)
    if failures or gaps:
        print(json.dumps({
            'status':'Incomplete or invalid patch set; no final summary written.',
            'validated_patch_count':len(patches),
            'covered_union_exact':[fraction_pair(interval) for interval in merged],
            'remaining_gap_exact':[fraction_pair(interval) for interval in gaps],
            'remaining_gap_decimal':[decimal_pair(interval) for interval in gaps],
            'validation_failure':failures,
            'existing_summary_preserved':OUTPUT.exists(),
        },indent=2))
        return 2 if failures else 1
    patches.sort(key=lambda row:tuple(Fraction(value) for value in row['radial_interval_exact']))
    summary = {
        'status':'Complete exact-rational cover of [4/5,1) by successful outward circle Taylor patches.',
        'target_radial_interval_exact':fraction_pair(TARGET),
        'target_radial_interval_decimal':decimal_pair(TARGET),
        'covered_union_exact':[fraction_pair(interval) for interval in merged],
        'full_target_covered':True,'target_upper_endpoint_open':True,'patch_count':len(patches),
        'moment_order':24,'vertex_count_per_patch':37,'cell_count_per_patch':25,
        'localization_padding':'6/25',
        'clean_vertex_rate_upper':'-5/32','clean_cell_rate_upper':'-1/32',
        'terminal_clean_cell_rate_upper':'-1/8',
        'new_patch_count':sum('taylor-54-' in row['file'] for row in patches),
        'new_accepted_half_circle_intervals':sum(row['accepted_half_circle_intervals'] for row in patches if 'taylor-54-' in row['file']),
        'new_circle_interval_evaluations':sum(row['circle_interval_evaluations'] for row in patches if 'taylor-54-' in row['file']),
        'new_elapsed_seconds':sum(row['elapsed_seconds'] for row in patches if 'taylor-54-' in row['file']),
        'global_largest_vertex_rate_upper':max(row['largest_vertex_rate_upper'] for row in patches),
        'global_largest_cell_rate_upper':max(row['largest_cell_rate_upper'] for row in patches),
        'global_localization_clearance_lower':min(row['global_localization_clearance_lower'] for row in patches),
        'total_accepted_half_circle_intervals':sum(row['accepted_half_circle_intervals'] for row in patches),
        'total_circle_interval_evaluations':sum(row['circle_interval_evaluations'] for row in patches),
        'total_elapsed_seconds':sum(row['elapsed_seconds'] for row in patches),
        'patch':patches,
        'scope':'Aggregation of existing successful outputs only; no physical coefficient, circle, or interval certificate was rerun.',
    }
    temporary = OUTPUT.with_suffix('.json.tmp')
    temporary.write_text(json.dumps(summary,indent=2)+'\n')
    temporary.replace(OUTPUT)
    print(json.dumps({key:value for key,value in summary.items() if key!='patch'},indent=2))
    return 0


if __name__=='__main__':
    raise SystemExit(main())
