# /// script
# requires-python = ">=3.11"
# dependencies = ["sympy==1.14.0", "python-flint==0.8.0"]
# ///
"""Staged exact reconstruction, using the proved total-degree-49 bound."""
import json, sys, time
from pathlib import Path
import sympy as S
from flint import fmpq, fmpq_poly, fmpq_mat

sys.set_int_max_str_digits(0)
L = S.Symbol('L')
F = S.QQ.frac_field(L)
unit = Path('research/n4-sym-index-dressed-entropy')
work = unit / 'work'
tmp = unit / 'tmp'
alg = json.loads((work / 'finite-beta-three-minority-accessory-algebra-41.json').read_text())
data = json.loads((work / 'finite-beta-three-minority-bloch-polynomial-42.json').read_text())
stamp = time.monotonic()
zero = fmpq_poly()
one = fmpq_poly([1])

def log(*args):
    print(*args, 'seconds', round(time.monotonic() - stamp, 3), flush=True)

def up(p):
    d = p.to_dict()
    v = [fmpq(0)] * (max((j[0] for j in d), default=-1) + 1)
    for j, c in d.items():
        v[j[0]] = fmpq(str(c))
    return fmpq_poly(v)

def pair(value):
    x = F.from_sympy(S.sympify(value))
    return up(x.numer), up(x.denom)

raw = [[[pair(v) for v in row] for row in alg['multiplication'][name]] for name in ('r', 'q')]
coeff = [[fmpq_poly([fmpq(c) for c in p]) for p in row] for row in data['numerator_coefficients_ascending_s_basis_lambda']]

def mm(A, B):
    return [[sum((A[i][k] * B[k][j] for k in range(7)), fmpq(0)) for j in range(7)] for i in range(7)]

def determinant(M):
    M = [list(row) for row in M]
    prev = one
    sign = 1
    for k in range(6):
        if not M[k][k]:
            j = next(j for j in range(k + 1, 7) if M[j][k])
            M[k], M[j] = M[j], M[k]
            sign = -sign
        pivot = M[k][k]
        for i in range(k + 1, 7):
            for j in range(k + 1, 7):
                num = pivot * M[i][j] - M[i][k] * M[k][j]
                value = num // prev
                assert value * prev == num
                M[i][j] = value
            M[i][k] = zero
        prev = pivot
    return M[6][6] * sign

def exact_node(lam):
    started = time.monotonic()
    Mr, Mq = [[[n(lam) / d(lam) for n, d in row] for row in M] for M in raw]
    Mq2 = mm(Mq, Mq)
    basis = [[[fmpq(int(i == j)) for j in range(7)] for i in range(7)], Mr, Mq,
             mm(Mr, Mr), mm(Mr, Mq), Mq2, mm(Mq2, Mq)]
    v = [fmpq_poly([coeff[j][i](lam) for j in range(8)]) for i in range(7)]
    M = [[sum((v[k] * basis[k][i][j] for k in range(7)), zero) for j in range(7)] for i in range(7)]
    nk = fmpq_mat([[M[i][j][7] for j in range(7)] for i in range(7)]).det()
    if not nk:
        raise ZeroDivisionError('The chosen coordinate frame has zero norm(det K).')
    result = determinant(M) * (1 / nk)
    assert result.degree() == 49 and result[49] == 1
    return {'lambda': str(lam), 'u': str(lam * lam),
            'coefficients_ascending_s': [str(c) for c in result.coeffs()],
            'seconds': time.monotonic() - started,
            'max_coefficient_characters': max(len(str(c)) for c in result.coeffs())}

nodes_path = tmp / 'three_minority_whole_norm_nodes_42.json'
nodes = json.loads(nodes_path.read_text()) if nodes_path.exists() else []
known = {v['lambda'] for v in nodes}
count = int(sys.argv[1]) if len(sys.argv) > 1 else 50
log('Inputs parsed', 'cached nodes', len(nodes), 'target', count)
for value in range(10, 80):
    if len(nodes) >= count:
        break
    if str(value) in known:
        continue
    try:
        record = exact_node(fmpq(value))
    except ZeroDivisionError:
        log('Coordinate-singular node skipped', value)
        continue
    nodes.append(record)
    nodes_path.write_text(json.dumps(nodes, indent=2) + '\n')
    log('Exact node', value, 'cost', round(record['seconds'], 3),
        'max coefficient characters', record['max_coefficient_characters'])
log('Stage complete', 'nodes', len(nodes), 'cache bytes', nodes_path.stat().st_size)

if len(nodes) == 50:
    us = [fmpq(node['u']) for node in nodes]
    values = [[fmpq(c) for c in node['coefficients_ascending_s']] for node in nodes]
    def interpolate(xs, ys):
        dd = list(ys)
        for order in range(1, len(dd)):
            for j in range(len(dd) - 1, order - 1, -1):
                dd[j] = (dd[j] - dd[j - 1]) / (xs[j] - xs[j - order])
        result = fmpq_poly([dd[-1]])
        for j in range(len(dd) - 2, -1, -1):
            result = result * fmpq_poly([-xs[j], 1]) + dd[j]
        return result
    result = []
    for a in range(50):
        n = 50 - a
        p = interpolate(us[:n], [v[a] for v in values[:n]])
        assert p.degree() <= 49 - a
        assert all(p(x) == v[a] for x, v in zip(us, values))
        result.append(p)
    baseline = one
    for j in range(1, 8):
        baseline *= fmpq_poly([j * (j + 1), 1])
    assert fmpq_poly([p[0] for p in result]) == baseline ** 7
    half = json.loads((work / 'finite-beta-three-minority-half-frequency-42.json').read_text())
    U = S.Symbol('u')
    half_expr = S.Poly(S.sympify(half['numerator_u']) / S.sympify(half['denominator_u']), U)
    half_poly = fmpq_poly([fmpq(str(half_expr.nth(j))) for j in range(50)])
    assert sum((p * fmpq(1, 4**a) for a, p in enumerate(result)), zero) == half_poly
    record = {'batch': 42, 'physical_dimension': 8, 'relative_branches': 7,
              'identity': 'N(s,u)=Norm(det(H_theta)/(s det(K))), s=theta(1-theta), u=lambda^2',
              'total_degree': 49, 'monic_s': True,
              'coefficients_ascending_s_u': [[str(c) for c in p.coeffs()] for p in result],
              'exact_lambda_nodes': [node['lambda'] for node in nodes],
              'coordinate_singular_node_skipped': '15',
              'verification': ['all 50 exact node values', 'triangular degree constraints',
                               'N(s,0)=product_{j=1}^7(s+j(j+1))^7',
                               'independent symbolic half-frequency norm'],
              'coefficient_count': sum(sum(bool(c) for c in p.coeffs()) for p in result),
              'max_coefficient_characters': max(len(str(c)) for p in result for c in p.coeffs()),
              'seconds': time.monotonic() - stamp,
              'stability_scan_used': False}
    output = work / 'finite-beta-three-minority-whole-frequency-norm-42.json'
    output.write_text(json.dumps(record, indent=2) + '\n')
    log('Exact full norm saved', 'coefficients', record['coefficient_count'],
        'largest coefficient', record['max_coefficient_characters'], 'bytes', output.stat().st_size)
