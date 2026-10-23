# /// script
# requires-python = ">=3.11"
# dependencies = ["python-flint==0.9.0"]
# ///
"""Complete-source optical matching and optional critical-point certificate.

Run without --coordinates for the joined period-four/period-five array.
An input coordinate decimal is an exact rational center; its mean is removed.
All source modes after --modes are enclosed by a proved geometric tail.
"""

import argparse
import json
from pathlib import Path

from flint import acb, acb_mat, acb_poly, arb, ctx


parser = argparse.ArgumentParser()
parser.add_argument("--rank", type=int, default=40)
parser.add_argument("--coordinates", type=Path)
parser.add_argument("--root-radius")
parser.add_argument("--modes", type=int, default=20)
parser.add_argument("--output", type=Path)
args = parser.parse_args()
ctx.prec = 256
pi, ii = arb.pi(), acb(0, 1)


def upper_cap(values):
    values = list(values)
    estimate = max(float(value.upper()) for value in values)
    if estimate == 0:
        return arb(0)
    candidate = arb(f"{estimate * 1.00001:.12e}")
    while not all(value < candidate for value in values):
        candidate *= 2
    return candidate


def matrix_row_cap(matrix):
    return upper_cap(sum(abs(matrix[i, j]) for j in range(matrix.ncols())) for i in range(matrix.nrows()))


def complex_error(radius):
    return acb(arb(0, 1) * radius, arb(0, 1) * radius)


def build_joined(rank):
    a, h = 2 * arb(3).atan() / pi, arb(5).log() / pi
    q4 = [acb(a, -h), acb(2 - a, h), acb(2 + a, h), acb(4 - a, -h)]
    color4 = [1, 0, 0, 1]
    five_a = arb(52).sqrt() / 7
    angle = 5 * (-five_a / 2).acos() / (2 * pi)
    q5_color = [(acb(angle), 0), (acb(5 - angle), 0)]
    b_roots = acb_poly([-arb(1029) * five_a / 26, 7, -arb(7) * five_a / 2, 1]).roots(1e-65)
    real_roots = [root for root in b_roots if root.imag.contains(0)]
    assert len(real_roots) == 1 and real_roots[0].real > 0
    # The real cubic has exactly one isolated real root; its other two isolated
    # roots lie in opposite open half-planes. Its imaginary part is exactly zero.
    for root in b_roots:
        if root.imag.contains(0):
            root = acb(root.real, 0)
        value = 5 * root.log() / (2 * pi * ii)
        if value.real < 0:
            value += 5
        q5_color.append((value, 1))
    q5_color.sort(key=lambda item: float(item[0].real.mid()))
    for j in range(4):
        assert q5_color[j][0].real < q5_color[j + 1][0].real
    imaginary_mean = sum(value.imag for value, _ in q5_color) / 5
    q5_color = [(value - ii * imaginary_mean + ii * arb(13) / 100, color) for value, color in q5_color]
    position, colors, cells = [], [], []
    half = rank // 2
    for cell in range(half // 4):
        start = len(position)
        for value, color in zip(q4, color4):
            position.append((4 * cell + value) / rank - color)
            colors.append(color)
        cells.append(list(range(start, start + 4)))
    for cell in range(half // 5):
        start = len(position)
        for value, color in q5_color:
            position.append((half + 5 * cell + value) / rank - color)
            colors.append(color)
        cells.append(list(range(start, start + 5)))
    mean = sum(position) / rank
    return [value - mean for value in position], colors, cells


if args.coordinates:
    payload = json.loads(args.coordinates.read_text())
    rank = int(payload["rank"])
    assert rank >= 40 and rank % 40 == 0
    position = [acb(arb(real), arb(imag)) for real, imag in payload["coordinates"]]
    assert len(position) == rank
    mean = sum(position) / rank
    position = [value - mean for value in position]
    _, colors, cells = build_joined(rank)
else:
    rank = args.rank
    assert rank >= 40 and rank % 40 == 0
    position, colors, cells = build_joined(rank)

beta = pi / arb(15).sqrt()
delta = beta / rank**2
tau = acb(-arb(1) / 10, 1 / (2 * arb(15).sqrt()))
flavors = [
    acb(arb(1) / 5, delta / (2 * pi)),
    acb(arb(3) / 10, (beta - delta / 2) / (2 * pi)),
    acb(arb(3) / 10, (beta - delta / 2) / (2 * pi)),
]
nome = (-2 * pi * ii / tau).exp()
bases_a = [(-2 * pi * ii * flavor / tau).exp() for flavor in flavors]
bases_b = [(-2 * pi * ii * (1 - flavor) / tau).exp() for flavor in flavors]
coefficients = []
for mode in range(1, args.modes + 1):
    am = [base**mode for base in bases_a]
    bm = [base**mode for base in bases_b]
    A, B, q = sum(am), sum(bm), nome**mode
    C = (A - B) / (mode * (1 - q))
    V = (
        (sum((1 - flavor / tau) * av + (1 + (1 - flavor) / tau) * bv
             for flavor, av, bv in zip(flavors, am, bm)) - 2 * q) / (mode * (1 - q))
        + (B - A) / (2 * pi * ii * mode**2 * (1 - q))
        + q * (B - A) / (tau * mode * (1 - q)**2)
    )
    coefficients.append((C, V))

pairs = [(i, j, position[i] - position[j]) for i in range(rank) for j in range(i + 1, rank)]
pair_size = upper_cap(abs(value) for _, _, value in pairs)
pair_height = upper_cap(abs(value.imag) for _, _, value in pairs)
rho = (2 * pi * pair_height).exp() / 400
assert rho < 1
geometric_tail = rho**(args.modes + 1) / (1 - rho)
weighted_tail = rho**(args.modes + 1) * ((args.modes + 1) - args.modes * rho) / (1 - rho)**2
c_bound, v_bound = arb(102) / 100, arb(33) / 10
source_force_tail = 2 * c_bound * geometric_tail / (args.modes + 1) + 4 * pi * (pair_size * c_bound + v_bound) * geometric_tail
source_jacobian_tail = 8 * pi * c_bound * geometric_tail + 8 * pi**2 * (pair_size * c_bound + v_bound) * weighted_tail

force = [acb(0) for _ in range(rank)]
jacobian = acb_mat(rank, rank)
guard_distances = []
for i, j, value in pairs:
    nearest = round(float(value.real.mid()))
    assert abs(value.real - nearest) < arb(3) / 4
    guard_distances.extend(abs(value - integer) for integer in range(nearest - 1, nearest + 2))
    exponential = (2 * pi * ii * value).exp()
    positive, negative = acb(1), acb(1)
    h = hp = hpp = vp = vpp = acb(0)
    for mode, (C, V) in enumerate(coefficients, 1):
        positive *= exponential
        negative /= exponential
        odd, even = positive - negative, positive + negative
        frequency = 2 * pi * mode
        h += C * odd
        hp += ii * frequency * C * even
        hpp -= frequency**2 * C * odd
        vp += ii * frequency * V * odd
        vpp -= frequency**2 * V * even
    source_force = h + value * hp + vp + complex_error(source_force_tail)
    source_derivative = 2 * hp + value * hpp + vpp + complex_error(source_jacobian_tail)
    sine, cosine = (pi * value).sin(), (pi * value).cos()
    pair_force = 2 * pi * cosine / sine + 2 * pi * ii * value + source_force
    force[i] += pair_force / rank
    force[j] -= pair_force / rank
    edge = (2 * pi**2 / sine**2 - source_derivative) / rank
    jacobian[i, j] = jacobian[j, i] = edge
    jacobian[i, i] -= edge
    jacobian[j, j] -= edge
for i in range(rank):
    jacobian[i, i] += 2 * pi * ii

guard_estimate = min(float(distance.lower()) for distance in guard_distances)
assert guard_estimate > 0
guard = arb(f"{guard_estimate * 0.999:.12e}")
assert guard < 1
assert all(distance > guard for distance in guard_distances)
force_cap = upper_cap(abs(value) for value in force)

# Orthogonal real Helmert basis: one normalized constant per cell, followed by
# all within-cell difference vectors. No cell interaction has been dropped.
cell_count = len(cells)
basis = acb_mat(rank, rank)
optical_column = cell_count
for acoustic_column, cell in enumerate(cells):
    length = len(cell)
    for particle in cell:
        basis[particle, acoustic_column] = 1 / arb(length).sqrt()
    for k in range(1, length):
        normalization = arb(k * (k + 1)).sqrt()
        for index in range(k):
            basis[cell[index], optical_column] = 1 / normalization
        basis[cell[k], optical_column] = -arb(k) / normalization
        optical_column += 1
assert optical_column == rank
block = basis.transpose() * jacobian * basis
acoustic = acb_mat([[block[i, j] for j in range(cell_count)] for i in range(cell_count)])
coupling = acb_mat([[block[i, j] for j in range(cell_count, rank)] for i in range(cell_count)])
optical = acb_mat([[block[i, j] for j in range(cell_count, rank)] for i in range(cell_count, rank)])
optical_inverse = optical.inv()
mixed = coupling * optical_inverse
schur = acoustic - mixed * coupling.transpose()
schur_inverse = schur.inv()
upper_right = -(schur_inverse * mixed)
lower_right = optical_inverse + mixed.transpose() * schur_inverse * mixed
inverse_block = acb_mat(rank, rank)
for i in range(rank):
    for j in range(rank):
        if i < cell_count and j < cell_count:
            inverse_block[i, j] = schur_inverse[i, j]
        elif i < cell_count:
            inverse_block[i, j] = upper_right[i, j - cell_count]
        elif j < cell_count:
            inverse_block[i, j] = upper_right[j, i - cell_count]
        else:
            inverse_block[i, j] = lower_right[i - cell_count, j - cell_count]
physical_inverse = basis * inverse_block * basis.transpose()
constant_inverse_entry = 1 / (2 * pi * ii * rank)
for i in range(rank):
    for j in range(rank):
        physical_inverse[i, j] -= constant_inverse_entry

inverse_cap = matrix_row_cap(physical_inverse)
inverse_entry_cap = upper_cap(abs(physical_inverse[i, j]) for i in range(rank) for j in range(rank))
optical_cap = matrix_row_cap(optical_inverse)
schur_trace_inverse = acb_mat(schur_inverse)
for i, cell_i in enumerate(cells):
    for j, cell_j in enumerate(cells):
        schur_trace_inverse[i, j] -= arb(len(cell_i) * len(cell_j)).sqrt() / (2 * pi * ii * rank)
schur_cap = matrix_row_cap(schur_trace_inverse)
newton = physical_inverse * acb_mat([[value] for value in force])
newton_cap = upper_cap(abs(newton[i, 0]) for i in range(rank))

result = {
    "rank": rank,
    "coordinate_source": str(args.coordinates) if args.coordinates else "exact joined four/five cell construction",
    "trace_convention": "Subtract the exact mean; constant Gaussian extension removed from the reported inverse.",
    "regulator": str(delta),
    "explicit_source_modes": args.modes,
    "all_mode_force_tail_per_pair": str(source_force_tail),
    "all_mode_jacobian_tail_per_pair": str(source_jacobian_tail),
    "pair_size_cap": str(pair_size),
    "pair_imaginary_height_cap": str(pair_height),
    "vector_divisor_clearance_lower_bound": str(guard),
    "cell_count": cell_count,
    "optical_dimension": rank - cell_count,
    "full_optical_block_inverse_row_norm_cap": str(optical_cap),
    "acoustic_schur_trace_inverse_row_norm_cap": str(schur_cap),
    "complete_physical_trace_inverse_row_norm_cap": str(inverse_cap),
    "complete_physical_trace_inverse_maximum_entry_cap": str(inverse_entry_cap),
    "complete_force_maximum_norm_cap": str(force_cap),
    "complete_linear_newton_displacement_cap": str(newton_cap),
    "max_physical_imaginary_height_cap": str(upper_cap(abs(value.imag) for value in position)),
}

if args.root_radius:
    radius = arb(args.root_radius)
    assert radius > 0 and 4 * radius < guard
    ball_guard = guard - 2 * radius
    ball_height, ball_size = pair_height + 2 * radius, pair_size + 2 * radius
    ball_rho = (2 * pi * ball_height).exp() / 400
    assert ball_rho < 1
    source_second = (
        24 * pi**2 * c_bound * ball_rho / (1 - ball_rho)**2
        + 16 * pi**3 * (ball_size * c_bound + v_bound)
        * ball_rho * (1 + ball_rho) / (1 - ball_rho)**3
    )
    # |sin(pi s)| >= 2 dist(s,Z), |cos(pi s)| <= exp(pi |Im s|).
    # The normalized Laplacian and pair displacement each contribute a factor 2.
    lipschitz = 2 * pi**3 * (pi * ball_height).exp() / ball_guard**3 + 4 * source_second
    center_step = inverse_cap * force_cap
    contraction = inverse_cap * lipschitz * radius
    assert center_step < radius / 2
    assert contraction < arb(1) / 2
    result["critical_point_certificate"] = {
        "status": "Unique exact trace-zero zero of the complete physical force in the stated maximum-norm ball.",
        "radius": str(radius),
        "jacobian_lipschitz_cap_on_ball": str(lipschitz),
        "center_inverse_times_force_cap": str(center_step),
        "contraction_cap": str(contraction),
        "complete_inverse_row_norm_cap_on_ball": str(inverse_cap / (1 - contraction)),
        "vector_divisor_clearance_lower_bound_on_ball": str(ball_guard),
        "limitation": "Finite-rank certificate; no microscopic large-rank profile or physical-cycle statement.",
    }

output = args.output or Path(__file__).with_suffix(".json")
output.write_text(json.dumps(result, indent=2) + "\n")
print(json.dumps(result, indent=2))
