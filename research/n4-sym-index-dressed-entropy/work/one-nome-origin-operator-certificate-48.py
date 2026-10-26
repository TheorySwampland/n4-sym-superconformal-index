"""Full-mode operator certificate on the constant-phase interval [0, 0.05].

Repairs the batch-47 input-conversion failure by enclosing discarded tiny
Taylor powers and floating underflow in an explicit absolute error budget.
Run: uv run --with numpy --with mpmath python <this-file>
One Taylor witness; no radial or particle-rank scan. Numerical libraries are
restricted to one thread before import.
"""

import json
import os

for variable in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS",
                 "VECLIB_MAXIMUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ[variable] = "1"
import math
from pathlib import Path

import mpmath as mp
import numpy as np

mp.mp.dps = 90
mp.iv.dps = 90
iv = mp.iv
UNIT = 2.0**-53
K = 134
TARGET_ORDER = 128
JET_ORDER = 6
RADIAL_CENTER = 0.025
RADIAL_HALF_WIDTH = 0.025
PARAMETER_RADIUS = 0.15
GLOBAL_RADIUS = 0.05
P_CUTOFF = 150
Q_CUTOFF = 3
CHIRAL_B_CUTOFF = 3
ADAPTIVE_TAIL = 1.0e-16
TINY_POWER_THRESHOLD = 1.0e-200
ABSOLUTE_FACTOR_BUDGET = 1.0e-100
discarded_power_count = 0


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


def power_center(z):
    """Normal inputs use relative errors; tiny inputs use an absolute budget."""
    global discarded_power_count
    if up(abs(z)) <= TINY_POWER_THRESHOLD:
        discarded_power_count += 1
        return 0j, 0.0
    return center(z)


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
direction = iv.mpc(3, 2)/iv.sqrt(iv.mpf(13))
c = direction/40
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

# If |d|, |t| <= 1, every exact V entry is at most sqrt(K)*2^(K-1).
# Dropping a power below eta perturbs V by at most that bound times eta,
# and a diagonal weight by at most eta. The following deliberately loose
# bounds cover the complete V diag(weight) V^T perturbation and subnormal
# operations, including a possible intermediate underflow before another
# multiplication. Their sum is much smaller than the charged factor budget.
coefficient_size_bound = math.sqrt(K)*2.0**(K-1)
tiny_power_matrix_bound = outward(4*K*K*coefficient_size_bound**2*TINY_POWER_THRESHOLD)
floating_underflow_bound = outward(1e3*K**4*coefficient_size_bound**2*np.finfo(float).tiny)
assert tiny_power_matrix_bound+floating_underflow_bound < ABSOLUTE_FACTOR_BUDGET/10

matrix = np.zeros((K, K), complex)
absolute_matrix_sum = np.zeros((K, K))
compression_error = 0.0
point_adaptive_error = 0.0
arithmetic_error = 0.0
maximum_input_relative_error = 0.0
orders = {}
for index, (a_factor, coefficient, label) in enumerate(factors):
    d = c*(1-a_factor)/(1-a_factor*c*c)
    t = a_factor*(1-c*c)**2/(1-a_factor*c*c)**2
    image_radius = up(abs(t)/(1-abs(d)**2))
    image_center = -d-t*iv.mpc(d.real, -d.imag)/(1-abs(d)**2)
    outer = up(abs(image_center)+abs(t)/(1-abs(d)**2))
    assert outer < 1, (label, outer)
    assert up(abs(d)) < 1 and up(abs(t)) < 1, label
    order = K
    while order > 3 and compression_tail(outer, image_radius, order-1)*abs(coefficient) <= ADAPTIVE_TAIL:
        order -= 1
    orders[order] = orders.get(order, 0)+1
    compression_error += abs(coefficient)*compression_tail(outer, image_radius, order)
    if order < K:
        point_adaptive_error += abs(coefficient)*compression_tail(outer, image_radius, order)

    d_powers = []
    t_powers = []
    dv = iv.mpc(1)
    tv = iv.mpc(1)
    for exponent in range(order+1):
        value, relative = power_center(dv)
        d_powers.append(value)
        maximum_input_relative_error = max(maximum_input_relative_error, relative)
        value, relative = power_center(tv)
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
    arithmetic_error += abs(coefficient)*ABSOLUTE_FACTOR_BUDGET
    matrix[:order, :order] += coefficient*component
    absolute_matrix_sum[:order, :order] += abs(coefficient)*np.abs(component)

    if index in (0, 149, len(factors)-1):
        print("factor", index+1, "of", len(factors), "order", order, flush=True)

arithmetic_error += gamma(4*len(factors)+8)*float(np.max(np.sum(absolute_matrix_sum, axis=1)))/(1-gamma(4*len(factors)+8))
arithmetic_error += gamma(8)*float(np.max(np.sum(np.abs(matrix), axis=1)))/(1-gamma(8))
matrix = (matrix+matrix.T)/2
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

# Uniform tail on the entire complex disk |c| <= 1/20. The actual factor
# phase is retained in |1-A|, so this bound is sharper than using 1+|A|.
uniform_tail = 0.0
uniform_max_q = 0.0
for a_factor, coefficient, _ in factors:
    a_abs = up(abs(a_factor))
    difference = up(abs(1-a_factor))
    d_bound = GLOBAL_RADIUS*difference/(1-a_abs*GLOBAL_RADIUS**2)
    t_bound = a_abs*(1+GLOBAL_RADIUS**2)**2/(1-a_abs*GLOBAL_RADIUS**2)**2
    radius_bound = t_bound/(1-d_bound*d_bound)
    outer_bound = d_bound+radius_bound*(1+d_bound)
    outer_bound = outward(outer_bound*(1+1e-12))
    assert outer_bound < 1
    uniform_max_q = max(uniform_max_q, outer_bound)
    uniform_tail += abs(coefficient)*compression_tail(outer_bound, radius_bound, TARGET_ORDER)
uniform_tail = outward(uniform_tail*(1+1e-10))
uniform_omitted_per_a, _ = small_factor_bound(GLOBAL_RADIUS, omitted_max)
uniform_omitted = outward(omitted_sum*uniform_omitted_per_a)

# Analytic operator norm on |c-c0| <= .15. This lies inside |c| <= .175,
# whose entire circle-height range is strictly below the nesting threshold.
control_r = outward(RADIAL_CENTER+PARAMETER_RADIUS)
control_height = outward(2*control_r/(1-control_r*control_r))
nesting_lower = down((iv.exp(theta/34)-iv.exp(-theta/34))/(2*iv.sin(5*iv.pi/204)))
assert control_height < nesting_lower
control_norm = 0.0
for a_factor, coefficient, _ in factors:
    a_abs = up(abs(a_factor))
    d_bound = control_r*up(abs(1-a_factor))/(1-a_abs*control_r**2)
    t_bound = a_abs*(1+control_r**2)**2/(1-a_abs*control_r**2)**2
    bound = 1.0
    if d_bound < 1:
        radius_bound = t_bound/(1-d_bound*d_bound)
        outer_bound = d_bound+radius_bound*(1+d_bound)
        if outer_bound < 1:
            bound = min(1.0, radius_bound/(1-outer_bound*outer_bound))
    control_norm += abs(coefficient)*bound
control_omitted_per_a, _ = small_factor_bound(control_r, omitted_max)
control_norm = outward((control_norm+omitted_sum*control_omitted_per_a)*(1+1e-10))

weights_a = np.sqrt(np.arange(1, K)*np.arange(2, K+1))


def commutator(z):
    left = np.zeros_like(z)
    right = np.zeros_like(z)
    left[:-1, :] += weights_a[:, None]*z[1:, :]
    left[1:, :] -= weights_a[:, None]*z[:-1, :]
    right[:, 1:] += z[:, :-1]*weights_a[None, :]
    right[:, :-1] -= z[:, 1:]*weights_a[None, :]
    return left-right


def symmetric_norm_bound(z):
    """Enclose the norm using reconstruction and orthogonality residuals."""
    values, vectors = np.linalg.eigh(z)
    reconstruction = (vectors*values[None, :])@vectors.T
    residual = z-reconstruction
    orthogonal_residual = vectors.T@vectors-np.eye(z.shape[0])
    absolute_reconstruction = (np.abs(vectors)*np.abs(values)[None, :])@np.abs(vectors).T
    absolute_orthogonal = np.abs(vectors).T@np.abs(vectors)
    residual_bound = float(np.max(np.sum(np.abs(residual), axis=1)))
    orthogonal_bound = float(np.max(np.sum(np.abs(orthogonal_residual), axis=1)))
    residual_bound += gamma(8*K+16)*float(np.max(np.sum(absolute_reconstruction, axis=1)))
    orthogonal_bound += gamma(8*K+16)*float(np.max(np.sum(absolute_orthogonal, axis=1)))
    residual_bound = outward(residual_bound*(1+1e-10))
    orthogonal_bound = outward(orthogonal_bound*(1+1e-10))
    return outward(max(abs(float(values[0])), abs(float(values[-1])))*(1+orthogonal_bound)+residual_bound)


# (1-c^2) K'(c) = [A,K(c)] gives Taylor coefficients without a new
# coefficient solve at any radial point. The six buffer modes make every
# retained coefficient through order six exact before numerical enclosure.
phase_value, _ = center(direction)
previous = np.zeros_like(matrix)
current = matrix
previous_error = 0.0
current_error = arithmetic_error+point_adaptive_error
weighted_error = current_error
variation_bound = 0.0
jet_bounds = []
for n in range(JET_ORDER):
    numerator = commutator(current)+2*c_value*n*current+(n-1)*previous
    following = numerator/((1-c_value*c_value)*(n+1))
    coefficient_norm = max(float(np.max(np.sum(np.abs(current), axis=0))),
                           float(np.max(np.sum(np.abs(current), axis=1))))
    preceding_norm = max(float(np.max(np.sum(np.abs(previous), axis=0))),
                         float(np.max(np.sum(np.abs(previous), axis=1))))
    scale = ((4*K+2*r*n)*coefficient_norm+max(0,n-1)*preceding_norm)/((1-r*r)*(n+1))
    following_error = (((4*K+2*r*n)*current_error+max(0,n-1)*previous_error)
                       /((1-r*r)*(n+1))+1e-12*scale)
    real_coefficient = np.real(phase_value**(n+1)*following[1:TARGET_ORDER, 1:TARGET_ORDER])
    real_coefficient = (real_coefficient+real_coefficient.T)/2
    norm_coefficient = symmetric_norm_bound(real_coefficient)
    term = norm_coefficient*RADIAL_HALF_WIDTH**(n+1)
    variation_bound += term
    weighted_error += following_error*RADIAL_HALF_WIDTH**(n+1)
    jet_bounds.append({'order':n+1, 'coefficient_norm_upper':norm_coefficient,
                       'weighted_norm_upper':term})
    previous, current = current, following
    previous_error, current_error = current_error, following_error

ratio = RADIAL_HALF_WIDTH/PARAMETER_RADIUS
analytic_remainder = outward(control_norm*ratio**(JET_ORDER+1)/(1-ratio)*(1+1e-12))
uniform_beta = outward(finite_top+variation_bound+weighted_error+analytic_remainder+uniform_tail+uniform_omitted)
assert uniform_beta < 0.35
result = {
    'status':'Successful outward full-mode interval enclosure with absolute tiny-power and underflow budgets; one Taylor matrix witness, no radial scan.',
    'computation_thread_limit':1,
    'radial_interval':[0.0,GLOBAL_RADIUS],
    'constant_phase':'atan(2/3)',
    'matrix_order':K,
    'retained_mode':TARGET_ORDER,
    'jet_order':JET_ORDER,
    'physical_factor_count':len(factors),
    'tiny_power_threshold':TINY_POWER_THRESHOLD,
    'discarded_tiny_power_count':discarded_power_count,
    'tiny_power_matrix_bound_per_factor':tiny_power_matrix_bound,
    'floating_underflow_bound_per_factor':floating_underflow_bound,
    'absolute_error_budget_per_factor':ABSOLUTE_FACTOR_BUDGET,
    'maximum_relative_error_of_retained_power':maximum_input_relative_error,
    'reference_finite_top_upper':finite_top,
    'point_arithmetic_error':arithmetic_error,
    'point_adaptive_error':point_adaptive_error,
    'finite_jet_variation_upper':variation_bound,
    'weighted_jet_arithmetic_error':weighted_error,
    'complex_control_radius':PARAMETER_RADIUS,
    'complex_control_height_upper':control_height,
    'complex_control_operator_norm_upper':control_norm,
    'analytic_jet_remainder':analytic_remainder,
    'uniform_factor_outer_radius_upper':uniform_max_q,
    'uniform_full_compression_tail':uniform_tail,
    'uniform_omitted_physical_factor_bound':uniform_omitted,
    'uniform_hermitian_operator_upper':uniform_beta,
    'rounded_uniform_hermitian_operator_upper':0.35,
    'all_shape_rate_from_47_scalar_linear_lemma':'E_c(rho) <= -(18/5) r^2 for 0 <= r <= 1/20',
    'jet':jet_bounds,
}
Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2),flush=True)
