# /// script
# requires-python = ">=3.11"
# dependencies = ["python-flint==0.8.0"]
# ///
"""Staged fraction-free polynomial Hurwitz certificate on all frequencies."""
import argparse, json, math, sys, time
from pathlib import Path
from flint import fmpq, fmpq_poly, fmpz_poly

sys.set_int_max_str_digits(0)
unit = Path('research/n4-sym-index-dressed-entropy')
work = unit / 'work'
tmp = unit / 'tmp'
stamp = time.monotonic()
data = json.loads((work / 'finite-beta-three-minority-whole-frequency-norm-42.json').read_text())
N = [[fmpq(c) for c in row] for row in data['coefficients_ascending_s_u']]
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('--through', type=int, default=49)
parser.add_argument('--stage-seconds', type=float)
parser.add_argument('--resume', action='store_true')
args = parser.parse_args()
limit = args.through
assert 2 <= limit <= 49
cache = tmp / 'three_minority_whole_hurwitz_cache_42.json'

def log(*args):
    print(*args, 'seconds', round(time.monotonic() - stamp, 3), flush=True)

def summary(p, order):
    cs = p.coeffs()
    return {'order': order, 'degree': p.degree(),
            'valuation': next((j for j, c in enumerate(cs) if c), None),
            'negative_coefficients': sum(c < 0 for c in cs),
            'positive_coefficients': sum(c > 0 for c in cs),
            'maximum_coefficient_bits': max((abs(int(c)).bit_length() for c in cs), default=0)}

if args.resume and cache.exists():
    saved = json.loads(cache.read_text())
    rows = {int(k): [fmpz_poly([int(c) for c in p]) for p in row]
            for k, row in saved['rows'].items()}
    minors = {int(k): fmpz_poly([int(c) for c in p]) for k, p in saved['needed_minors'].items()}
    summaries = saved['summaries']
    current = saved['current']
    log('Cache loaded', 'completed minor', current)
else:
    plus = fmpq_poly([1, 1])
    minus = fmpq_poly([1, -1])
    powers_plus = [plus**j for j in range(50)]
    powers_minus = [minus**j for j in range(50)]
    # (1+t)^49(1+h)^49 N(t/[4(1+t)], (1-h)/(1+h)).
    cayley = [powers_minus[b] * powers_plus[49-b] for b in range(50)]
    aa = [fmpq_poly() for _ in range(50)]
    for a, row in enumerate(N):
        frequency = powers_plus[49-a] * fmpq_poly([0]*a + [fmpq(1, 4**a)])
        for b, c in enumerate(row):
            if c:
                for j, k in enumerate(cayley[b].coeffs()):
                    if k:
                        aa[49-j] += frequency * (c*k)
    denominator = 1
    for p in aa:
        for c in p.coeffs():
            denominator = math.lcm(denominator, int(c.q))
    integers = [[int(c*denominator) for c in p.coeffs()] for p in aa]
    content = 0
    for cs in integers:
        for c in cs:
            content = math.gcd(content, c)
    aa = [fmpz_poly([c//content for c in cs]) for cs in integers]
    if aa[0][0] < 0:
        aa = [-p for p in aa]
    assert aa[0][0] > 0
    rows = {0: aa[0::2], 1: aa[1::2]}
    minors = {0: fmpz_poly([1]), 1: aa[1]}
    summaries = [summary(aa[0], 0), summary(aa[1], 1)]
    current = 1
    log('Transform complete', summaries)

zero = fmpz_poly()
assert all(item['negative_coefficients'] == 0 and item['positive_coefficients'] > 0 for item in summaries)
for order in range(current+1, limit+1):
    started = time.monotonic()
    previous = rows[order-1]
    before = rows[order-2]
    denominator = minors[order-3] if order >= 3 else fmpz_poly([1])
    result = []
    for j in range((49-order)//2 + 1):
        left = before[j+1] if j+1 < len(before) else zero
        right = previous[j+1] if j+1 < len(previous) else zero
        numerator = previous[0]*left - before[0]*right
        value = numerator // denominator
        assert value*denominator == numerator
        result.append(value)
    rows[order] = result
    minors[order] = result[0]
    item = summary(result[0], order)
    item['seconds'] = time.monotonic()-started
    summaries.append(item)
    log('Hurwitz minor', item)
    rows = {k: row for k,row in rows.items() if k >= order-1}
    minors = {k: p for k,p in minors.items() if k >= order-2}
    current = order
    if item['negative_coefficients'] or not item['positive_coefficients']:
        log('Coefficient positivity failed; stopping this sufficient test')
        break
    if args.stage_seconds is not None and time.monotonic()-stamp > args.stage_seconds:
        log('Staged time budget reached')
        break

saved = {'current': current, 'rows': {str(k): [[str(c) for c in p.coeffs()] for p in row] for k,row in rows.items()},
         'needed_minors': {str(k): [str(c) for c in p.coeffs()] for k,p in minors.items()},
         'summaries': summaries,
         'transform': '(1+t)^49(1+h)^49 N(t/(4(1+t)),(1-h)/(1+h)); positive global primitive normalization'}
cache.write_text(json.dumps(saved) + '\n')
log('Stage cached', 'last minor', current, 'bytes', cache.stat().st_size)

if current == 49:
    assert len(summaries) == 50
    assert all(item['negative_coefficients'] == 0 and item['positive_coefficients'] > 0 for item in summaries)
    assert all(item['degree'] == 49 * item['order'] for item in summaries[1:])
    assert all(item['valuation'] == 0 for item in summaries[:-1])
    assert summaries[-1]['valuation'] == 1
    constant_h = minors[49] // minors[48]
    assert constant_h * minors[48] == minors[49]
    plus = fmpq_poly([1, 1])
    raw_constant_h = sum((plus**(49-a) * fmpq_poly([0]*a + [sum(row, fmpq(0))/4**a])
                          for a,row in enumerate(N)), fmpq_poly())
    assert fmpq_poly(constant_h.coeffs()) * raw_constant_h[49] == raw_constant_h * constant_h[49]
    certificate = {'batch': 42, 'physical_dimension': 8, 'relative_branches': 7,
                   'scope': 'Every frequency 0<s<=1/4 and every |u|<=1; all seven branches wherever regular',
                   'transform': saved['transform'],
                   'method': 'Exact fraction-free polynomial Hurwitz recurrence; positive coefficients in t',
                   'leading_coefficient_and_minor_summary': summaries,
                   'all_required_coefficients_nonnegative': True,
                   'each_required_polynomial_nonzero': True,
                   'last_minor_identity': 'Delta_49=a_49 Delta_48 verified exactly up to positive common normalization',
                   'endpoint': 'Every leading coefficient is positive; independently verified half-frequency certificate also available',
                   'input': 'finite-beta-three-minority-whole-frequency-norm-42.json',
                   'stability_scan_used': False,
                   'seconds_sum_recurrence': sum(item.get('seconds', 0) for item in summaries)}
    output = work / 'finite-beta-three-minority-whole-frequency-hurwitz-42.json'
    output.write_text(json.dumps(certificate, indent=2) + '\n')
    log('Complete all-frequency certificate saved', 'bytes', output.stat().st_size)
