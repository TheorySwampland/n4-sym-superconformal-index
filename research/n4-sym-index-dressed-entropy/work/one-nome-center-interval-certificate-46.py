"""Full-mode all-shape center-interval bound.

Run: uv run --with numpy --with mpmath python <this-file>
Interval inputs, analytic factor/compression tails, and a floating linear-algebra
error enclosure are all included. No particle-rank scan or optimization is used.
"""

import json
import math
from pathlib import Path

import mpmath as mp
import numpy as np

mp.mp.dps = 90
mp.iv.dps = 90
iv = mp.iv
UNIT = 2.0**-53
K = 128
LINEAR_K = 48
P_CUTOFF = 150
Q_CUTOFF = 3
CHIRAL_B_CUTOFF = 3
SCALAR_CUTOFF = 100
ADAPTIVE_TAIL = 1.0e-6
DISK_RADIUS = 0.005
INTERVAL_RADIUS = 1.0e-6


def up(x):
    return math.nextafter(float(x.b), math.inf)


def down(x):
    return math.nextafter(float(x.a), -math.inf)


def outward(x):
    return math.nextafter(float(x), math.inf)


def center(z):
    real = (down(z.real) + up(z.real)) / 2
    imag = (down(z.imag) + up(z.imag)) / 2
    value = complex(real, imag)
    error = math.hypot(
        max(abs(real - down(z.real)), abs(up(z.real) - real)),
        max(abs(imag - down(z.imag)), abs(up(z.imag) - imag)),
    )
    relative = error / abs(value) if value else 0.0
    return value, outward(relative)


def gamma(n):
    return n * UNIT / (1 - n * UNIT)


def compression_tail(q, radius, order):
    first = q ** (order + 1) / math.sqrt(1 - q * q)
    second = radius * q**order * math.sqrt(order + 1 - order*q*q) / (1-q*q)
    return outward(2 * min(first, second) * (1 + 1e-12))


theta = iv.mpf(13) / 10
p = iv.exp(iv.mpc(-theta / 17, -5 * iv.pi / 102))
q_nome = p**50
xi = iv.mpc(0, iv.exp(-theta))
c = iv.mpc(iv.mpf(1) / 4, iv.mpf(1) / 6)
r = up(abs(c))
p_abs = up(abs(p))
q_abs = up(abs(q_nome))
xi_abs = up(abs(xi))
c_value, _ = center(c)

# Coefficient multiplying the Dirichlet composition matrix D_{T_A}.
factors = []
for n in range(1, P_CUTOFF + 1):
    factors.append((p**n, -1, f"p:{n}"))
for n in range(1, Q_CUTOFF + 1):
    factors.append((q_nome**n, -1, f"q:{n}"))
for j, coefficient in ((1, 3), (2, -3)):
    for b in range(CHIRAL_B_CUTOFF + 1):
        for a in range(P_CUTOFF + 1):
            factors.append((xi**j * p**a * q_nome**b,
                            coefficient, f"xi{j}:{a}:{b}"))

omitted_sum = (
    p_abs**(P_CUTOFF+1)/(1-p_abs)
    + q_abs**(Q_CUTOFF+1)/(1-q_abs)
    + 3*(xi_abs+xi_abs**2)
      *(p_abs**(P_CUTOFF+1)+q_abs**(CHIRAL_B_CUTOFF+1))
      /((1-p_abs)*(1-q_abs))
)
omitted_max = max(p_abs**(P_CUTOFF+1), q_abs**(Q_CUTOFF+1),
                  xi_abs*p_abs**(P_CUTOFF+1),
                  xi_abs*q_abs**(CHIRAL_B_CUTOFF+1))
omitted_sum = outward(omitted_sum * (1+1e-12))
omitted_max = outward(omitted_max * (1+1e-12))


def small_factor_bound(radius, a_max):
    d_bound = radius*(1+a_max)/(1-a_max*radius**2)
    image_radius_per_a = (1+radius**2)**2 / ((1-a_max*radius**2)**2*(1-d_bound**2))
    outer = d_bound+a_max*image_radius_per_a*(1+d_bound)
    assert outer < 1
    norm_per_a = image_radius_per_a/(1-outer**2)
    linear_per_a = (radius*(1+radius**2)/(1-a_max*radius**2)
                    * math.sqrt(1/(1-outer**2)**2-1))
    return outward(norm_per_a*(1+1e-12)), outward(linear_per_a*(1+1e-12))


omitted_norm_per_a, omitted_linear_per_a = small_factor_bound(r, omitted_max)
omitted_operator = outward(omitted_sum*omitted_norm_per_a)
omitted_linear = outward(omitted_sum*omitted_linear_per_a)

binomial = np.zeros((K, K))
for k in range(1, K+1):
    for n in range(1, k+1):
        binomial[k-1, n-1] = float(math.comb(k-1, n-1))
sqrt_k = np.sqrt(np.arange(1, K+1, dtype=float))

matrix = np.zeros((K, K), complex)
absolute_matrix_sum = np.zeros((K, K))
compression_error = 0.0
arithmetic_error = 0.0
maximum_input_relative_error = 0.0
orders = {}
linear = [iv.mpc(0) for _ in range(LINEAR_K+1)]
for k in range(2, LINEAR_K+1):
    linear[k] = (-1)**k * c**k/k
linear_tail = r**(LINEAR_K+1)/math.sqrt((LINEAR_K+1)*(1-r*r))

for index, (a_factor, coefficient, label) in enumerate(factors):
    d = c*(1-a_factor)/(1-a_factor*c*c)
    t = a_factor*(1-c*c)**2/(1-a_factor*c*c)**2
    image_radius = up(abs(t)/(1-abs(d)**2))
    image_center = -d-t*iv.mpc(d.real, -d.imag)/(1-abs(d)**2)
    outer = up(abs(image_center)+abs(t)/(1-abs(d)**2))
    assert outer < 1, (label, outer)
    order = K
    while order > 3 and compression_tail(outer, image_radius, order-1)*abs(coefficient) <= ADAPTIVE_TAIL:
        order -= 1
    orders[order] = orders.get(order, 0)+1
    compression_error += abs(coefficient)*compression_tail(outer, image_radius, order)

    d_powers = []
    t_powers = []
    dv = iv.mpc(1)
    tv = iv.mpc(1)
    for exponent in range(order+1):
        value, relative = center(dv)
        d_powers.append(value)
        maximum_input_relative_error = max(maximum_input_relative_error, relative)
        value, relative = center(tv)
        t_powers.append(value)
        maximum_input_relative_error = max(maximum_input_relative_error, relative)
        dv *= -d
        tv *= t
    assert maximum_input_relative_error < 4e-15
    rows = np.arange(order)[:, None]
    columns = np.arange(order)[None, :]
    differences = np.maximum(rows-columns, 0)
    v = sqrt_k[:order, None]*binomial[:order, :order]*np.array(d_powers)[differences]
    weights = np.array(t_powers[1:])/np.arange(1, order+1)
    component = (v*weights[None, :])@v.T
    magnitude_product = (np.abs(v)*np.abs(weights)[None, :])@np.abs(v).T

    # Each V and weight input has relative error <= 1e-14. A complex dot
    # product of length j has componentwise error bounded by gamma(8j+8).
    multiplication_relative = ((1+1e-14)**3-1+gamma(8*order+8))/(1-gamma(8*order+8))
    nonnegative_sum_relative = gamma(4*order+8)
    arithmetic_error += abs(coefficient)*multiplication_relative*float(
        np.max(np.sum(magnitude_product, axis=1)))/(1-nonnegative_sum_relative)
    matrix[:order, :order] += coefficient*component
    absolute_matrix_sum[:order, :order] += abs(coefficient)*np.abs(component)

    # The physical log-factor coefficient is the negative of coefficient.
    for k in range(2, LINEAR_K+1):
        linear[k] += -coefficient*(-1)**(k+1)*(d**k-c**k)/k
    d_abs = up(abs(d))
    linear_tail += abs(coefficient)*(
        d_abs**(LINEAR_K+1)/math.sqrt((LINEAR_K+1)*(1-d_abs*d_abs))
        +r**(LINEAR_K+1)/math.sqrt((LINEAR_K+1)*(1-r*r)))
    if index in (0, 149, len(factors)-1):
        print("factor", index+1, "of", len(factors), "order", order, flush=True)

arithmetic_error += gamma(4*len(factors)+8)*float(np.max(np.sum(absolute_matrix_sum, axis=1)))/(1-gamma(4*len(factors)+8))
arithmetic_error = outward(arithmetic_error*(1+1e-10))
compression_error = outward(compression_error*(1+1e-10))

h = matrix.real[1:, 1:]
eigenvalues, eigenvectors = np.linalg.eigh(h)
reconstruction = (eigenvectors*eigenvalues[None, :])@eigenvectors.T
orthogonality = eigenvectors.T@eigenvectors-np.eye(K-1)
residual_bound = np.max(np.sum(np.abs(h-reconstruction), axis=1))
orthogonality_bound = np.max(np.sum(np.abs(orthogonality), axis=1))
residual_bound += gamma(8*K+16)*np.max(np.sum(np.abs(eigenvectors)@np.diag(np.abs(eigenvalues))@np.abs(eigenvectors).T, axis=1))
orthogonality_bound += gamma(8*K+16)*np.max(np.sum(np.abs(eigenvectors).T@np.abs(eigenvectors), axis=1))
residual_bound = outward(float(residual_bound)*(1+1e-10))
orthogonality_bound = outward(float(orthogonality_bound)*(1+1e-10))
finite_top = outward(float(eigenvalues[-1])*(1+orthogonality_bound)+residual_bound)
point_beta = outward(finite_top+arithmetic_error+compression_error+omitted_operator)

linear_square = iv.mpf(0)
for k in range(2, LINEAR_K+1):
    linear_square += k*linear[k].real**2
point_linear_norm = outward(up(iv.sqrt(linear_square))+linear_tail+omitted_linear)

f_values = []
scalar = iv.log(1-c*c)
for m in range(1, SCALAR_CUTOFF+1):
    fm = (3*xi**m-3*xi**(2*m)-p**m-q_nome**m+2*(p*q_nome)**m)/((1-p**m)*(1-q_nome**m))
    f_values.append(fm)
    scalar += fm*c**(2*m)/m
f_coarse = 10/((1-p_abs)*(1-q_abs))
scalar_tail = f_coarse*(p_abs*r*r)**(SCALAR_CUTOFF+1)/((SCALAR_CUTOFF+1)*(1-p_abs*r*r))
point_scalar_upper = outward(up(scalar.real)+scalar_tail)
print("point", finite_top, arithmetic_error, compression_error, point_beta,
      point_linear_norm, point_scalar_upper, flush=True)

# Analytic continuation on a complex c-disk controls a genuine real interval.
disk_r = outward(r+DISK_RADIUS)
disk_y = outward(2*(abs(c_value.imag)+DISK_RADIUS)/(1-disk_r*disk_r))
nesting_lower = down((iv.exp(theta/34)-iv.exp(-theta/34))/(2*iv.sin(5*iv.pi/204)))
assert disk_y < nesting_lower
assert 2*math.asinh(disk_y) < 1.3
disk_operator_bound = 0.0
for a_factor, coefficient, _ in factors:
    a_abs = up(abs(a_factor))
    d_bound = disk_r*(1+a_abs)/(1-a_abs*disk_r*disk_r)
    component_bound = 1.0
    if d_bound < 1:
        image_bound = a_abs*(1+disk_r*disk_r)**2/((1-a_abs*disk_r*disk_r)**2*(1-d_bound*d_bound))
        outer_bound = d_bound+image_bound*(1+d_bound)
        if outer_bound < 1:
            component_bound = min(1.0, image_bound/(1-outer_bound*outer_bound))
    disk_operator_bound += abs(coefficient)*component_bound
disk_omitted_per_a, _ = small_factor_bound(disk_r, omitted_max)
disk_operator_bound = outward((disk_operator_bound+omitted_sum*disk_omitted_per_a)*(1+1e-10))


def source_bound(argument):
    value = sum(up(abs(fm))*argument**m/m for m, fm in enumerate(f_values, 1))
    ratio = p_abs*argument
    value += f_coarse*ratio**(SCALAR_CUTOFF+1)/((SCALAR_CUTOFF+1)*(1-ratio))
    return outward(value*(1+1e-12))


disk_scalar_bound = outward(-math.log(1-disk_r*disk_r)+source_bound(disk_r*disk_r))
u_radius = 1.1
linear_argument = outward(disk_r*(u_radius+disk_r)/(1-disk_r*u_radius))
assert p_abs*linear_argument < 1
linear_function_bound = -math.log(1-disk_r*u_radius)+source_bound(linear_argument)
q_cauchy = u_radius**-2
disk_linear_bound = outward(linear_function_bound*math.sqrt(q_cauchy*q_cauchy*(2-q_cauchy)/(1-q_cauchy)**2)*(1+1e-12))
variation_ratio = outward(INTERVAL_RADIUS/(DISK_RADIUS-INTERVAL_RADIUS))
interval_beta = outward(point_beta+disk_operator_bound*variation_ratio)
interval_linear_norm = outward(point_linear_norm+disk_linear_bound*variation_ratio)
interval_scalar_upper = outward(point_scalar_upper+disk_scalar_bound*variation_ratio)
pressure_upper = outward(interval_scalar_upper+interval_linear_norm**2/(1-interval_beta))
assert interval_beta < 1

# A smooth local phase plateau in the global batch-45 cycle.
f1 = f_values[0]
phase_ratio = (f1.real-1)/abs(1-f1)
base_sine = iv.sqrt((1+phase_ratio)/2)
base_cosine = iv.sqrt((1-phase_ratio)/2)
assert up(base_sine) < 0.81 and down(base_cosine) > 0.58
radius_exact = iv.sqrt(iv.mpf(13))/12
base_point_sine = (base_sine*(1-radius_exact**2)
                  /iv.sqrt((1-radius_exact**2)**2
                           +(2*radius_exact*base_sine/(iv.mpf(49)/100))**2))
plateau_sine = 2/iv.sqrt(iv.mpf(13))
assert down(base_point_sine) > up(iv.sin(iv.mpf(574)/1000))
assert up(base_point_sine) < down(iv.sin(iv.mpf(577)/1000))
assert down(plateau_sine) > up(iv.sin(iv.mpf(588)/1000))
assert up(plateau_sine) < down(iv.sin(iv.mpf(589)/1000))
patch_support_radius = 1e-4
patch_height = outward(2*(r+patch_support_radius)*up(plateau_sine)
                       /(1-(r+patch_support_radius)**2)*(1+1e-12))
assert patch_height < 0.49
patch_jacobian = outward(1+32+8*(r+patch_support_radius)*0.02
                         /(patch_support_radius-INTERVAL_RADIUS))
assert patch_jacobian < 600

result = {
    "status": "Analytic full-mode enclosure with interval inputs and explicit floating linear-algebra error bounds.",
    "theta": 1.3,
    "center": {"real": "1/4", "imaginary": "1/6", "radius": r,
               "phase": math.atan2(2, 3), "radius_half_width": INTERVAL_RADIUS,
               "complex_control_disk_radius": DISK_RADIUS},
    "cutoff": {"moment_order": K, "linear_order": LINEAR_K, "p_factor": P_CUTOFF,
               "q_factor": Q_CUTOFF, "chiral_b": CHIRAL_B_CUTOFF,
               "scalar_source": SCALAR_CUTOFF, "factor_count": len(factors)},
    "factor_order_count": orders,
    "maximum_interval_input_relative_error": maximum_input_relative_error,
    "finite_hermitian_top": finite_top,
    "matrix_arithmetic_error": arithmetic_error,
    "full_compression_error": compression_error,
    "omitted_factor_operator_error": omitted_operator,
    "point_operator_upper": point_beta,
    "point_linear_norm_upper": point_linear_norm,
    "point_scalar_real_upper": point_scalar_upper,
    "control_disk_height_upper": disk_y,
    "control_disk_operator_norm_upper": disk_operator_bound,
    "control_disk_linear_norm_upper": disk_linear_bound,
    "control_disk_scalar_norm_upper": disk_scalar_bound,
    "interval_operator_upper": interval_beta,
    "interval_linear_norm_upper": interval_linear_norm,
    "interval_scalar_real_upper": interval_scalar_upper,
    "all_shape_pressure_upper": pressure_upper,
    "eigen_reconstruction_residual_upper": residual_bound,
    "eigen_orthogonality_residual_upper": orthogonality_bound,
    "phase_patch": {"support_radius_half_width": patch_support_radius,
                    "plateau_radius_half_width": INTERVAL_RADIUS,
                    "base_phase_derivative_bound": 32,
                    "phase_difference_bound_on_support": 0.02,
                    "plateau_circle_height_upper": patch_height,
                    "global_jacobian_upper": 600},
}
Path(__file__).with_suffix(".json").write_text(json.dumps(result, indent=2)+"\n")
print(json.dumps(result, indent=2), flush=True)
