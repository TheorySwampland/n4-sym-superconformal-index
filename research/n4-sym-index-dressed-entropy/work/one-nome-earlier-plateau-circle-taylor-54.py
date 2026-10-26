"""Outward circle Taylor certificate for the earlier constant-height plateau construction.

Finite vectors and auxiliary dual slopes are proposals from discovery. This
script independently encloses their complete support inequalities, all
physical tails, the finite quadratic values, and rational cover geometry.
Fixed-height reference transport moves only the rational centering function
M_b. The full physical basis remains at the batch-52 radius 9/10.

Run: uv run --with python-flint python <this-file> --rlo <radius> --rhi <radius>
     --reference <slope-reference-radius> [--vertex-target <negative-rate>]
Use --real-boundary with --rhi 1 for terminal real-slope monotonicity.
"""

import json
import math
import os
import sys
import time
from fractions import Fraction
from pathlib import Path

for variable in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS",
                 "VECLIB_MAXIMUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ[variable] = "1"

from flint import acb, acb_mat, arb, ctx

BASE = Path(__file__).parent
GRID = json.loads((BASE / "one-nome-positive-moment-grid-52.json").read_text())
CIRCLE = json.loads((BASE / "one-nome-positive-moment-circle-grid-52.json").read_text())
RADIUS_LOW = sys.argv[sys.argv.index("--rlo") + 1] if "--rlo" in sys.argv else "0.89"
RADIUS_HIGH = sys.argv[sys.argv.index("--rhi") + 1] if "--rhi" in sys.argv else "0.91"
REFERENCE_RADIUS = sys.argv[sys.argv.index("--reference") + 1] if "--reference" in sys.argv else "0.9"
REAL_BOUNDARY = "--real-boundary" in sys.argv
DIRECTION = json.loads((BASE / "one-nome-chiral-rank-one-certificate-51.json").read_text())
PHYSICAL = GRID["physical_data"]
ORDER = PHYSICAL["order"]
P_CUTOFF = 180
SOURCE_CUTOFF = 80
INITIAL_INTERVALS = 32
MAX_DEPTH = 20
VERTEX_TARGET = arb(sys.argv[sys.argv.index("--vertex-target") + 1]) if "--vertex-target" in sys.argv else -arb(1) / 4
ctx.prec = 192
START = time.monotonic()


def upper_float(value):
    return math.nextafter(float(value.upper()), math.inf)


def lower_float(value):
    return math.nextafter(float(value.lower()), -math.inf)


def bounds(value):
    return [lower_float(value), upper_float(value)]


def tail0(z, cutoff):
    assert z < 1
    return z**(cutoff + 1) / (1 - z)


def tail1(z, cutoff):
    assert z < 1
    return z**(cutoff + 1) * ((cutoff + 1) / (1 - z) + z / (1 - z)**2)


theta = arb(13) / 10
p = acb(-theta / 17, -5 * arb.pi() / 102).exp()
q = p**50
xi = acb(0, (-theta).exp())
P, Q, X = abs(p), abs(q), abs(xi)
f1 = (3 * xi - 3 * xi**2 - p - q + 2 * p * q) / ((1 - p) * (1 - q))
phase0 = -(1 - f1).arg() / 2
radius = arb(9) / 10
phase = (phase0.sin() * (1 - radius**2) / ((1 - radius**2)**2 + (2 * radius * phase0.sin() / (arb(49) / 100))**2).sqrt()).asin()
c = acb(radius * phase.cos(), radius * phase.sin())
a = c.atanh().real.tanh()
sqrt_k = [arb(k).sqrt() for k in range(1, ORDER + 1)]
u = [arb(n) / DIRECTION["fixed_direction_denominator"] for n in DIRECTION["fixed_direction_numerator"][:15]]
B = sum(u[k - 1] * a**k / arb(k).sqrt() for k in range(1, 16))


def coefficients_power(m, center):
    previous = center**m
    current = m * (1 - center**2) * previous / center
    row = []
    for k in range(1, ORDER + 1):
        row.append(sqrt_k[k - 1] * current)
        following = ((m * (1 - center**2) - k * (1 + center**2)) * current - center * (k - 1) * previous) / (center * (k + 1))
        previous, current = current, following
    return row


uc = [arb(0) for _ in range(ORDER)]
for m in range(1, 16):
    row = coefficients_power(m, a)
    for k in range(ORDER):
        uc[k] += u[m - 1] * row[k] / arb(m).sqrt()

# The rational shifted disk includes every conditional mean plus radius 1/4.
mean_center = arb(6).sqrt() * u[0] * a / (1 + a**2)
mean_radius = abs(mean_center) + arb(6).sqrt() * sum(abs(u[k - 1]) / arb(k).sqrt() for k in range(2, 16))
localization_clearance = arb(167) / 100 - abs(mean_center - arb(121) / 100) - mean_radius
assert localization_clearance > arb(6) / 25
global_localization_clearance = arb(288) / 100 - arb(6).sqrt() * sum(abs(u[k - 1]) / arb(k).sqrt() for k in range(1, 16))
assert arb(6).sqrt() * u[0] > arb(242) / 100
assert global_localization_clearance > arb(6) / 25
height = 2 * c.imag / (1 - radius**2)
assert height > arb(97) / 200 and height < arb(49) / 100
reference_s = c.atanh().real


def plateau_s(r):
    return (((1 + r**2) / ((1 - r**2) * (1 + height**2).sqrt())).acosh()) / 2


b_high = (reference_s - plateau_s(arb(RADIUS_LOW))).tanh()
b_low = b_high if REAL_BOUNDARY else (reference_s - plateau_s(arb(RADIUS_HIGH))).tanh()
if REAL_BOUNDARY:
    assert Fraction(RADIUS_HIGH) == 1
constraint_b = b_low.union(b_high)

binomial = [[math.comb(k - 1, n - 1) if n <= k else 0 for n in range(1, ORDER + 1)] for k in range(1, ORDER + 1)]
kernel = acb_mat(ORDER, ORDER)
scalar = (1 - c**2).log()
p_data = []
for n in range(1, P_CUTOFF + 1):
    factor = p**n
    d = c * (1 - factor) / (1 - factor * c**2)
    t = factor * (1 - c**2)**2 / (1 - factor * c**2)**2
    d_power = [(-d)**k for k in range(ORDER + 1)]
    V = acb_mat([[sqrt_k[k - 1] * binomial[k - 1][l - 1] * d_power[k - l] if l <= k else 0 for l in range(1, ORDER + 1)] for k in range(1, ORDER + 1)])
    weighted = acb_mat([[V[k - 1, l - 1] * t**l / l for k in range(1, ORDER + 1)] for l in range(1, ORDER + 1)])
    kernel -= V * weighted
    scalar += (1 - factor * c**2).log()
    p_data.append((d, t, d_power[1:]))

source = []
coefficient = []
for m in range(1, SOURCE_CUTOFF + 1):
    gm = 3 * (xi**m - xi**(2 * m)) / ((1 - p**m) * (1 - q**m)) - q**m / (1 - q**m)
    source.append(gm)
    coefficient.append(coefficients_power(m, c))
    scalar += gm * c**(2 * m) / m
columns = acb_mat([[coefficient[m - 1][k - 1] for m in range(1, SOURCE_CUTOFF + 1)] for k in range(1, ORDER + 1)])
weighted = acb_mat([[source[m - 1] * coefficient[m - 1][k - 1] / m for k in range(1, ORDER + 1)] for m in range(1, SOURCE_CUTOFF + 1)])
kernel += columns * weighted
H = [[kernel[i, j].real for j in range(ORDER)] for i in range(ORDER)]
source_matrix = acb_mat([[source[m - 1] * coefficient[m - 1][k - 1] / m for m in range(1, SOURCE_CUTOFF + 1)] for k in range(1, ORDER + 1)] + [[source[m - 1] * c**m / m for m in range(1, SOURCE_CUTOFF + 1)]])
source_matrix_conjugate = acb_mat([[source_matrix[i, j].conjugate() for j in range(SOURCE_CUTOFF)] for i in range(ORDER + 1)])
c_power = [c**m for m in range(1, SOURCE_CUTOFF + 1)]

# Complete small-factor and convergent source tails, uniformly in radius.
r = abs(c).upper()
s = abs(1 - c**2).upper()
amax = P**(P_CUTOFF + 1)
omitted = amax / (1 - P)
db = r * (1 + amax) / (1 - amax * r**2)
t_per_a = s**2 / (1 - amax * r**2)**2
outer = db + amax * t_per_a / (1 - db)
assert outer < 1
p_operator_tail = omitted * t_per_a / ((1 - db**2) * (1 - outer**2))
p_scalar_tail = omitted * r**2 / (1 - amax * r**2)
p_linear_tail = omitted * r * s / ((1 - amax * r**2) * (1 - db))
p_column_tail = [omitted * t_per_a / (1 - db) * sqrt_k[k - 1] * outer**(k - 1) for k in range(1, ORDER + 1)]
y_height = height.upper()
image_radius = (1 + y_height**2).sqrt()
image_outer = image_radius + y_height


def source_tail(scale, moment=tail0):
    return (3 * (moment(X * scale, SOURCE_CUTOFF) + moment(X**2 * scale, SOURCE_CUTOFF)) / ((1 - P**(SOURCE_CUTOFF + 1)) * (1 - Q**(SOURCE_CUTOFF + 1)))
            + moment(Q * scale, SOURCE_CUTOFF) / (1 - Q**(SOURCE_CUTOFF + 1)))


rem_operator_tail = (image_radius / image_outer)**2 * source_tail(image_outer**2, tail1)
rem_column_tail = 2 * image_radius / image_outer * source_tail(image_outer**2)
rem_linear_tail = 2 * source_tail(r * image_outer) / (SOURCE_CUTOFF + 1)
rem_scalar_tail = source_tail(r**2) / (SOURCE_CUTOFF + 1)
operator_tail = p_operator_tail + rem_operator_tail
scalar_tail = p_scalar_tail + rem_scalar_tail
linear_tail = p_linear_tail + rem_linear_tail
column_tail = [value + rem_column_tail for value in p_column_tail]

# Subtracting any first harmonic leaves the centered support value unchanged.
# These rational binary floats merely normalize the discovery dual slopes.
tau_first = arb(PHYSICAL["tau_full1"])
H_first = [arb(value) for value in PHYSICAL["H_full_row1"]]
uc_first = arb(PHYSICAL["u_c_full"][0])


def analytic_jet(angle):
    """Complete retained analytic basis and two angular derivatives."""
    w = acb(0, angle).exp()
    wjet = [w, acb(0, 1) * w, -w]
    hf = [[acb(0) for _ in range(ORDER)] for _ in range(3)]
    tf = [acb(0) for _ in range(3)]
    for conjugate in (False, True):
        cc = c.conjugate() if conjugate else c
        denominator_c = 1 + cc * w
        log_c = [denominator_c.log(), cc * wjet[1] / denominator_c,
                 cc * wjet[2] / denominator_c - (cc * wjet[1] / denominator_c)**2]
        local_tau = [-value for value in log_c]
        local_h = [[acb(0) for _ in range(ORDER)] for _ in range(3)]
        for d0, t0, d_powers in p_data:
            d = d0.conjugate() if conjugate else d0
            t = t0.conjugate() if conjugate else t0
            denominator = 1 + d * w
            mapped = -d + t * w / denominator
            first = t * wjet[1] / denominator**2
            second = t * (wjet[2] / denominator**2 - 2 * d * wjet[1]**2 / denominator**3)
            power = [acb(1), acb(0), acb(0)]
            for k in range(ORDER):
                power = [power[0] * mapped,
                         power[1] * mapped + power[0] * first,
                         power[2] * mapped + 2 * power[1] * first + power[0] * second]
                constant = d_powers[k].conjugate() if conjugate else d_powers[k]
                local_h[0][k] -= (power[0] - constant) / sqrt_k[k]
                local_h[1][k] -= power[1] / sqrt_k[k]
                local_h[2][k] -= power[2] / sqrt_k[k]
            log_d = [denominator.log(), d * wjet[1] / denominator,
                     d * wjet[2] / denominator - (d * wjet[1] / denominator)**2]
            for derivative in range(3):
                local_tau[derivative] += log_d[derivative] - log_c[derivative]
        mapped = (w + cc) / denominator_c
        first = (1 - cc**2) * wjet[1] / denominator_c**2
        second = (1 - cc**2) * (wjet[2] / denominator_c**2 - 2 * cc * wjet[1]**2 / denominator_c**3)
        power = [acb(1), acb(0), acb(0)]
        differences = []
        for m in range(SOURCE_CUTOFF):
            power = [power[0] * mapped,
                     power[1] * mapped + power[0] * first,
                     power[2] * mapped + 2 * power[1] * first + power[0] * second]
            differences.append([power[0] - (c_power[m].conjugate() if conjugate else c_power[m]), power[1], power[2]])
        matrix = source_matrix_conjugate if conjugate else source_matrix
        remainder = matrix * acb_mat(differences)
        for derivative in range(3):
            for k in range(ORDER):
                hf[derivative][k] += (local_h[derivative][k] + remainder[k, derivative]) / 2
            tf[derivative] += (local_tau[derivative] + remainder[ORDER, derivative]) / 2
    denominator = 1 + a * w
    mapped = (w + a) / denominator
    first = (1 - a**2) * wjet[1] / denominator**2
    second = (1 - a**2) * (wjet[2] / denominator**2 - 2 * a * wjet[1]**2 / denominator**3)
    uf = [acb(0) for _ in range(3)]
    power = [acb(1), acb(0), acb(0)]
    for m in range(1, 16):
        power = [power[0] * mapped,
                 power[1] * mapped + power[0] * first,
                 power[2] * mapped + 2 * power[1] * first + power[0] * second]
        uf[0] += u[m - 1] * (power[0] - a**m) / arb(m).sqrt()
        uf[1] += u[m - 1] * power[1] / arb(m).sqrt()
        uf[2] += u[m - 1] * power[2] / arb(m).sqrt()
    result = [[] for _ in range(3)]
    for derivative in range(3):
        tf[derivative] -= tau_first * wjet[derivative]
        uf[derivative] -= uc_first * wjet[derivative]
    power = acb(1)
    for k in range(1, ORDER + 1):
        power *= w
        if k >= 2:
            monomial = [power, acb(0, k) * power, -k*k*power]
            for derivative in range(3):
                result[derivative].append(hf[derivative][k - 1] - H_first[k - 1] * wjet[derivative] - monomial[derivative] / sqrt_k[k - 1])
    return [(wjet[j], tf[j], uf[j], result[j]) for j in range(3)]


def constraint_correction_jet(wjet):
    """M_b(w)-w, retaining its exact zeros at w=+1 and w=-1."""
    w, first_w, second_w = wjet
    denominator = 1 + constraint_b * w
    derivative_factor = -constraint_b * (2*w + constraint_b*(1+w**2)) / denominator**2
    return [constraint_b * (1-w**2) / denominator,
            derivative_factor * first_w,
            derivative_factor * second_w - 2*constraint_b*(1-constraint_b**2)*first_w**2/denominator**3]


slopes = {row["label"]: row["lambda"] for row in CIRCLE["case"]}
gamma_values = None
if Fraction(REFERENCE_RADIUS) != Fraction(9, 10):
    plateau_discovery = json.loads((BASE / "one-nome-positive-moment-plateau-discovery-54.json").read_text())
    old_plateau = json.loads((BASE / "one-nome-positive-moment-plateau-discovery-53.json").read_text())
    gamma_record = next(row for row in plateau_discovery["case"]+old_plateau["case"] if abs(float(row["radius"]) - float(REFERENCE_RADIUS)) < 1e-12)
    gamma_values = {row["label"]: row["gamma"] for row in gamma_record["case"]}
if REAL_BOUNDARY:
    real_discovery = json.loads((BASE / "one-nome-positive-moment-real-slope-discovery-54.json").read_text())
    gamma_values = {row["label"]: row["gamma"] for row in real_discovery["case"]}
    assert all(im == 0 and re <= 0 for re, im in gamma_values.values())
cases = []
for row in GRID["case"]:
    zeta = acb(*row["zeta"])
    yy = [acb(re, im) for re, im in zip(row["y_real"], row["y_imag"])]
    norm_squared = sum(abs(value)**2 for value in yy)
    H_quadratic = sum(H[i + 1][j + 1] * (yy[i].conjugate() * yy[j]).real for i in range(ORDER - 1) for j in range(ORDER - 1))
    rank_one = sum(uc[k + 1] * yy[k] for k in range(ORDER - 1))
    quadratic = norm_squared - H_quadratic + 6 * abs(rank_one)**2
    sigma = scalar.real - abs(zeta)**2 + 2 * arb(6).sqrt() * B * zeta.real - 6 * B**2
    physical_support_tail = 2 * (linear_tail + sum(abs(yy[k]) * column_tail[k + 1] for k in range(ORDER - 1)))
    constant = sigma + quadratic + scalar_tail + operator_tail * norm_squared + physical_support_tail
    kappa = arb(6).sqrt() * zeta.conjugate() - 6 * B - 6 * rank_one.conjugate()
    restored_first = tau_first + sum(H_first[k + 1] * yy[k].conjugate() for k in range(ORDER - 1)) + kappa * uc_first
    gamma_conjugate = (acb(*slopes[row["label"]]).conjugate() + restored_first if gamma_values is None
                       else acb(*gamma_values[row["label"]]).conjugate())
    cases.append({"label": row["label"], "zeta": row["zeta"], "y_conjugate": [value.conjugate() for value in yy],
                  "kappa": kappa, "restored_first": restored_first, "gamma_conjugate": gamma_conjugate,
                  "constant": constant, "physical_support_tail": physical_support_tail,
                  "max_upper": -math.inf})

print(json.dumps({"stage": "physical_data_ready", "elapsed_seconds": time.monotonic() - START,
                  "radial_interval": [RADIUS_LOW, RADIUS_HIGH], "reference_radius": REFERENCE_RADIUS,
                  "constraint_b_interval": bounds(constraint_b), "height_interval": bounds(height),
                  "localization_clearance_lower": lower_float(localization_clearance),
                  "operator_tail_upper": upper_float(operator_tail), "scalar_tail_upper": upper_float(scalar_tail),
                  "linear_function_tail_upper": upper_float(linear_tail),
                  "largest_support_tail_upper": max(upper_float(case["physical_support_tail"]) for case in cases),
                  "largest_constant_width": max(upper_float(case["constant"].rad()) for case in cases),
                  "largest_H_entry_width": max(upper_float(value.rad()) for row in H for value in row),
                  "largest_source_coefficient_width": max(upper_float(abs(value - value.mid())) for row in coefficient for value in row)}), flush=True)
# A dyadic partition of [0, pi]. Real coefficient symmetry supplies [-pi,0].
stack = [(j, INITIAL_INTERVALS, 0) for j in range(INITIAL_INTERVALS)]
accepted = []
evaluated = 0
maximum_depth = 0
while stack:
    numerator, denominator, depth = stack.pop()
    angle_mid = arb.pi() * (arb(2 * numerator + 1) / (2 * denominator))
    angle_radius = arb.pi() / (2 * denominator)
    angle = arb(angle_mid, angle_radius)
    midpoint_jet = analytic_jet(angle_mid)
    interval_jet = analytic_jet(angle)
    midpoint_constraint = constraint_correction_jet([entry[0] for entry in midpoint_jet])
    # For fixed theta in (0, pi), M_b stays on the upper unit semicircle
    # and its phase decreases with b. Enclose its exact endpoint arc.
    midpoint_w = midpoint_jet[0][0]
    phase_low = ((midpoint_w+b_low)/(1+b_low*midpoint_w)).arg()
    phase_high = ((midpoint_w+b_high)/(1+b_high*midpoint_w)).arg()
    constraint_phase = phase_low.union(phase_high)
    interval_constraint = constraint_correction_jet([entry[0] for entry in interval_jet])
    upper_by_case = []
    all_pass = True
    for case in cases:
        bound = None
        for reflection in (False, True):
            rate_jet = []
            for derivative in range(3):
                w, tf, uf, basis = midpoint_jet[derivative] if derivative < 2 else interval_jet[derivative]
                constraint_value = midpoint_constraint[derivative] if derivative < 2 else interval_constraint[derivative]
                if reflection:
                    sign = -1 if derivative == 1 else 1
                    w, tf, uf = sign*w.conjugate(), sign*tf.conjugate(), sign*uf.conjugate()
                    basis = [sign*value.conjugate() for value in basis]
                    constraint_value = sign*constraint_value.conjugate()
                residual = tf + case["kappa"] * uf + (case["restored_first"]-case["gamma_conjugate"]) * w
                residual += sum(value*y for value, y in zip(basis, case["y_conjugate"]))
                if derivative == 0:
                    full_residual = residual + case["gamma_conjugate"]*w
                    moving_phase = -constraint_phase if reflection else constraint_phase
                    gamma = case["gamma_conjugate"].conjugate()
                    centering_term = -2*abs(gamma)*(moving_phase-gamma.arg()).cos()
                    rate_jet.append(2*full_residual.real+centering_term)
                else:
                    rate_jet.append(2 * (residual - case["gamma_conjugate"] * constraint_value).real)
            rate = case["constant"] + rate_jet[0] + angle_radius*abs(rate_jet[1]) + angle_radius**2*abs(rate_jet[2])/2
            bound = rate if bound is None else bound.union(rate)
        upper_by_case.append(upper_float(bound))
        if not bound < VERTEX_TARGET:
            all_pass = False
    evaluated += 1
    if all_pass:
        accepted.append([numerator, denominator])
        for case, value in zip(cases, upper_by_case):
            case["max_upper"] = max(case["max_upper"], value)
    else:
        assert depth < MAX_DEPTH, (numerator, denominator, depth, max(upper_by_case))
        stack.extend([(2 * numerator, 2 * denominator, depth + 1), (2 * numerator + 1, 2 * denominator, depth + 1)])
        maximum_depth = max(maximum_depth, depth + 1)
    if evaluated % 128 == 0:
        print(json.dumps({"stage": "circle_partition", "evaluated": evaluated, "accepted": len(accepted),
                          "remaining": len(stack), "maximum_depth": maximum_depth,
                          "elapsed_seconds": time.monotonic() - START}), flush=True)

# Verify exact partition coverage and exact rational cell selection.
partition = sorted((Fraction(n, d), Fraction(n + 1, d)) for n, d in accepted)
assert partition[0][0] == 0 and partition[-1][1] == 1
assert all(left[1] == right[0] for left, right in zip(partition, partition[1:]))
expected_cells = []
for i in range(-6, 6):
    for j in range(0, 6):
        x0, x1, y0, y1 = Fraction(i, 2), Fraction(i + 1, 2), Fraction(j, 2), Fraction(j + 1, 2)
        def distance_squared(cx, cy):
            return max(x0 - cx, Fraction(0), cx - x1)**2 + max(y0 - cy, Fraction(0), cy - y1)**2
        if distance_squared(Fraction(0), Fraction(0)) <= 9 and distance_squared(Fraction(121, 100), Fraction(0)) <= Fraction(167, 100)**2:
            expected_cells.append((i, j))
actual_cells = [(int(2 * cell["lower_left"][0]), int(2 * cell["lower_left"][1])) for cell in GRID["grid"]["cell"]]
assert set(actual_cells) == set(expected_cells)
vertex_bounds = {case["label"]: case["max_upper"] for case in cases}
cell_bounds = []
for cell in GRID["grid"]["cell"]:
    value = max(vertex_bounds[label] for label in cell["vertex_label"])
    upper = upper_float(arb(value) + arb(1) / 8)
    assert arb(upper) < VERTEX_TARGET + arb(1)/8
    cell_bounds.append({"lower_left": cell["lower_left"], "rate_upper": upper})

result = {
    "status": "Passed outward complete circle Taylor certificate on a connected radial patch of the constant-height plateau.",
    "profile": "Batch54 earlier plateau: previous profile through .71, smooth join .71-.75, plateau >=.75",
    "radial_interval_exact": [RADIUS_LOW, RADIUS_HIGH], "slope_reference_radius": REFERENCE_RADIUS,
    "constraint_b_interval": bounds(constraint_b), "real_nonpositive_slope_terminal_transfer": REAL_BOUNDARY,
    "radial_upper_endpoint_open": REAL_BOUNDARY, "midpoint_constraint_enclosure": "exact unit-circle phase arc between b endpoints", "precision_bits": ctx.prec, "vertex_target": bounds(VERTEX_TARGET),
    "terminal_derivative_identity": "d_b Re M_b(e^(i theta)) = 2(1-b^2)sin(theta)^2/abs(1+b exp(i theta))^4 >= 0" if REAL_BOUNDARY else None,
    "computation_thread_limit": 1, "moment_order": ORDER,
    "operator_tail_upper": upper_float(operator_tail), "scalar_tail_upper": upper_float(scalar_tail),
    "global_localization_clearance_lower": lower_float(global_localization_clearance),
    "localization_padding": "6/25", "localization_loss": "exp(-36*N^2/625)+exp(-N^2/8)",
    "circle_interval_evaluations": evaluated, "accepted_half_circle_intervals": len(accepted),
    "maximum_subdivision_depth": maximum_depth,
    "half_circle_partition_in_units_of_pi": accepted,
    "vertex": [{"label": case["label"], "zeta": case["zeta"], "rate_upper": case["max_upper"]} for case in cases],
    "cell": cell_bounds, "largest_vertex_rate_upper": max(vertex_bounds.values()),
    "largest_cell_rate_upper": max(cell["rate_upper"] for cell in cell_bounds),
    "elapsed_seconds": time.monotonic() - START,
}
output = BASE / ("one-nome-earlier-plateau-circle-taylor-54-r" + RADIUS_LOW.replace(".", "p") + "-" + RADIUS_HIGH.replace(".", "p") + ".json")
output.write_text(json.dumps(result, indent=2) + "\n")
print(json.dumps({key: result[key] for key in ("status", "radial_interval_exact", "largest_vertex_rate_upper", "largest_cell_rate_upper", "accepted_half_circle_intervals", "elapsed_seconds")}), flush=True)
