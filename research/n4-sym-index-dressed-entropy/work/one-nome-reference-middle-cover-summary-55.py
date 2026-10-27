"""Exact-rational aggregation of successful actual middle support patches.

Run: uv run python <this-file>
Only writes the final summary after the complete interval [3/5,3/4] is covered.
The physical and angular certificates are not rerun here.
"""

import json
from fractions import Fraction
from pathlib import Path

BASE = Path(__file__).parent
TARGET = (Fraction(3,5),Fraction(3,4))
OUTPUT = BASE/'one-nome-reference-middle-cover-summary-55.json'
GRID = json.loads((BASE/'one-nome-positive-moment-grid-52.json').read_text())['grid']
EXPECTED_LABELS = {row['label'] for row in GRID['vertex']}
EXPECTED_CELLS = {tuple(row['lower_left']) for row in GRID['cell']}


def require(condition,message):
    if not condition:
        raise ValueError(message)


def inspect(path):
    data = json.loads(path.read_text())
    require(data['status'].startswith('Passed outward complete actual-profile support certificate'),path.name)
    low,high = map(Fraction,data['radial_interval_exact'])
    require(TARGET[0] <= low < high <= TARGET[1],'Patch outside the target interval')
    require(data['profile']=='psi54, unchanged','Unexpected profile')
    require(data['moment_order']==24,'Unexpected trial order')
    require(Fraction(data['localization_padding'])==Fraction(6,25),'Unexpected localization padding')
    require(data['global_localization_clearance_lower']>6/25,'Insufficient localization clearance')
    require(data['height_interval'][0]>.43 and data['height_interval'][1]<.49,'Height outside stable gap')
    require(0<data['a_interval'][0]<data['a_interval'][1]<1,'Invalid real automorphism interval')
    require({row['label'] for row in data['vertex']}==EXPECTED_LABELS,'Vertex set changed')
    require({tuple(row['lower_left']) for row in data['cell']}==EXPECTED_CELLS,'Cell set changed')
    vertices = {row['label']:Fraction(row['rate_upper']) for row in data['vertex']}
    cell_max = max(Fraction(row['rate_upper']) for row in data['cell'])
    require(max(vertices.values())<Fraction(-9,64),'Vertex margin not below -9/64')
    require(cell_max<Fraction(-1,64),'Cell margin not below -1/64')
    require(Fraction(data['largest_vertex_rate_upper'])==max(vertices.values()),'Vertex maximum mismatch')
    require(Fraction(data['largest_cell_rate_upper'])==cell_max,'Cell maximum mismatch')
    require(len(data['half_circle_partition_in_units_of_pi'])==data['accepted_half_circle_intervals'],'Arc count mismatch')
    return (low,high),{
        'file':path.name,'radial_interval_exact':[str(low),str(high)],
        'radial_interval_decimal':data['radial_interval_exact'],
        'certificate_script':data.get('certificate_script','one-nome-reference-middle-circle-55.py'),
        'height_method':data.get('height_enclosure_method','Direct complete retained height box'),
        'largest_vertex_rate_upper':float(max(vertices.values())),
        'largest_cell_rate_upper':float(cell_max),
        'accepted_half_circle_intervals':data['accepted_half_circle_intervals'],
        'circle_interval_evaluations':data['circle_interval_evaluations'],
        'elapsed_seconds':data['elapsed_seconds'],
    }


def main():
    intervals,patches = [],[]
    for path in sorted(BASE.glob('one-nome-reference-middle-circle-55-r*.json')):
        interval,record = inspect(path)
        intervals.append(interval)
        patches.append(record)
    merged = []
    for low,high in sorted(intervals):
        if not merged or low>merged[-1][1]:
            merged.append([low,high])
        else:
            merged[-1][1] = max(merged[-1][1],high)
    cursor,gaps = TARGET[0],[]
    for low,high in merged:
        if low>cursor:
            gaps.append([str(cursor),str(low)])
        cursor = max(cursor,high)
    if cursor<TARGET[1]:
        gaps.append([str(cursor),str(TARGET[1])])
    if gaps:
        print(json.dumps({'status':'Incomplete middle cover; no final summary written.',
                          'covered_union_exact':[[str(low),str(high)] for low,high in merged],
                          'remaining_gap_exact':gaps,'successful_patch_count':len(patches)},indent=2))
        return 1
    patches.sort(key=lambda row:tuple(Fraction(value) for value in row['radial_interval_exact']))
    result = {'status':'Complete exact-rational actual psi54 support cover of [3/5,3/4].',
              'target_radial_interval_exact':[str(value) for value in TARGET],
              'covered_union_exact':[[str(low),str(high)] for low,high in merged],
              'full_target_covered':True,'profile':'psi54, unchanged','patch_count':len(patches),
              'clean_vertex_rate_upper':'-9/64','clean_cell_rate_upper':'-1/64',
              'actual_total_variation':'C*N^6*exp(-N^2/64), N>=3, complete trace-form normalization',
              'moment_order':24,'vertex_count_per_patch':37,'cell_count_per_patch':25,
              'global_largest_vertex_rate_upper':max(row['largest_vertex_rate_upper'] for row in patches),
              'global_largest_cell_rate_upper':max(row['largest_cell_rate_upper'] for row in patches),
              'total_accepted_half_circle_intervals':sum(row['accepted_half_circle_intervals'] for row in patches),
              'total_circle_interval_evaluations':sum(row['circle_interval_evaluations'] for row in patches),
              'total_elapsed_seconds':sum(row['elapsed_seconds'] for row in patches),
              'patch':patches,'scope':'Aggregation of saved successful outputs only; no old physical or angular certificate rerun.'}
    OUTPUT.write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({key:value for key,value in result.items() if key!='patch'},indent=2))
    return 0


if __name__=='__main__':
    raise SystemExit(main())
