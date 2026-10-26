"""Outward full-operator rank-one certificate for 0.485 <= y <= 0.49.

Run: uv run --with python-flint python <this-file>
The fixed rational direction is selected by the separate finite discovery
file. Its validity is checked here with Arb LDL, without an eigensolver.
All first and higher Dirichlet modes are included in the operator bound.
"""

import json
import math
import os
from pathlib import Path

for variable in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS",
                 "VECLIB_MAXIMUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ[variable] = "1"

from flint import acb, arb, ctx

ctx.prec = 320
J = 64
SOURCE_CUTOFF = 100
U_DENOMINATOR = 10**8
RANK_ONE_COEFFICIENT = 6
FINITE_BOUND = arb(8)/25
theta = arb(13)/10
p = acb(-theta/17, -5*arb.pi()/102).exp()
q = p**50
xi = acb(0, (-theta).exp())
P, Q, X = abs(p), abs(q), abs(xi)
f1 = (3*xi-3*xi**2-p-q+2*p*q)/((1-p)*(1-q))
profile_initial_phase = -(1-f1).arg()/2
profile_sine = profile_initial_phase.sin()
height_cap = arb(49)/100
actual_radius_start = arb(4)/5
actual_height_start = height_cap/(1+(height_cap/(2*profile_sine))**2
                                  *(1/actual_radius_start-actual_radius_start)**2).sqrt()
assert profile_sine > 0
assert actual_height_start > arb(97)/200
t0 = arb(3)/13
c = acb(0, t0)
y0 = arb(39)/80
y_low, y_high = arb(97)/200, arb(49)/100
t_low = y_low/((1+y_low*y_low).sqrt()+1)
t_high = y_high/((1+y_high*y_high).sqrt()+1)
delta_t = abs(t_high-t0).union(abs(t_low-t0)).upper()
radius = arb(5)/4


def upper_float(value):
    return math.nextafter(float(value.upper()), math.inf)


def lower_float(value):
    return math.nextafter(float(value.lower()), -math.inf)


def bounds(value):
    return [lower_float(value), upper_float(value)]


def tail_s1(z, cutoff):
    """Sum_{m > cutoff} m z^m, with 0 <= z < 1."""
    assert 0 <= z < 1
    n = cutoff+1
    return z**n*(n/(1-z)+z/(1-z)**2)


def tail_s2(z, cutoff):
    """Sum_{m > cutoff} m^2 z^m."""
    assert 0 <= z < 1
    n = cutoff+1
    return z**n*(n*n/(1-z)+2*n*z/(1-z)**2+z*(1+z)/(1-z)**3)


def source_weighted_tail(scale, cutoff, moment):
    """Bound sum_{m>cutoff} |g_m| scale^m times moment(m)."""
    chiral_denominator = (1-P**(cutoff+1))*(1-Q**(cutoff+1))
    q_denominator = 1-Q**(cutoff+1)
    return (3*(moment(X*scale, cutoff)+moment(X*X*scale, cutoff))
            /chiral_denominator+moment(Q*scale, cutoff)/q_denominator)


def image_nu(m, center_modulus, image_radius):
    """Dirichlet norm of the nonconstant part of a disk image's mth power."""
    if m == 0:
        return arb(0)
    moment = arb(0)
    for j in range(m):
        moment += (arb(math.comb(m-1,j)**2)
                   *center_modulus**(2*(m-1-j))*image_radius**(2*j+2)/(j+1))
    return m*moment.sqrt()


discovery_path = Path(__file__).with_name('one-nome-chiral-spectral-discovery-51.json')
discovery = json.loads(discovery_path.read_text())
u_numerator = [round(value*U_DENOMINATOR) for value in discovery['leading_vector']]
assert len(u_numerator) == J
u = [arb(value)/U_DENOMINATOR for value in u_numerator]
u_norm_squared = sum(value*value for value in u)
u_support = max(k+1 for k, value in enumerate(u_numerator) if value)
u_circle_bound = sum(abs(value)/arb(k+1).sqrt() for k, value in enumerate(u))
hs_mean_bound = arb(RANK_ONE_COEFFICIENT).sqrt()*u_circle_bound
hs_disk_radius = arb(3)
hs_outside_rate = (hs_disk_radius-hs_mean_bound)**2
assert hs_mean_bound < hs_disk_radius
assert hs_outside_rate > arb(1)/8
coefficient = []
source = []
for m in range(1, SOURCE_CUTOFF+1):
    previous = c**m
    current = m*(1-c*c)*previous/c
    source.append(3*(xi**m-xi**(2*m))/((1-p**m)*(1-q**m))-q**m/(1-q**m))
    row = []
    for k in range(1, J+1):
        row.append(arb(k).sqrt()*current)
        following = ((m*(1-c*c)-k*(1+c*c))*current
                     -c*(k-1)*previous)/(c*(k+1))
        previous, current = current, following
    coefficient.append(row)

matrix = [[arb(0) for _ in range(J)] for _ in range(J)]
for k in range(J):
    for ell in range(k+1):
        entry = sum((source[m-1]*coefficient[m-1][k]*coefficient[m-1][ell]/m).real
                    for m in range(1, SOURCE_CUTOFF+1))
        matrix[k][ell] = matrix[ell][k] = entry
print('Arb finite matrix complete', J, SOURCE_CUTOFF, flush=True)

# Exact rational rank-one vector; Arb LDL proves the selected finite bound.
ldl = [[arb(0) for _ in range(J)] for _ in range(J)]
diagonal = []
for k in range(J):
    for ell in range(k):
        entry = -matrix[k][ell]+RANK_ONE_COEFFICIENT*u[k]*u[ell]
        entry -= sum(ldl[k][j]*diagonal[j]*ldl[ell][j] for j in range(ell))
        ldl[k][ell] = entry/diagonal[ell]
    pivot = FINITE_BOUND-matrix[k][k]+RANK_ONE_COEFFICIENT*u[k]*u[k]
    pivot -= sum(ldl[k][j]**2*diagonal[j] for j in range(k))
    assert pivot > 0, (k, pivot)
    diagonal.append(pivot)
    ldl[k][k] = arb(1)
print('LDL positive; minimum pivot', min(lower_float(value) for value in diagonal), flush=True)

# Full source tail at the midpoint, including every omitted moment source.
a0 = (1+y0*y0).sqrt()
b0 = a0+y0
source_tail = a0*a0/(b0*b0)*source_weighted_tail(b0*b0, SOURCE_CUTOFF, tail_s1)

# Complete full-mode compression tail. The weighted coefficient contour
# has radius 5/4. Mixed norms nu_m(1) nu_m(R) converge for every source.
image_radius_R = radius*(1+t0*t0)/(1-radius*radius*t0*t0)
image_center_R = t0*(1+radius*radius)/(1-radius*radius*t0*t0)
b_R = image_center_R+image_radius_R
mixed_scale = b0*b_R
assert X*mixed_scale < 1
mixed_sum = arb(0)
nu_mid = [arb(0)]
for m in range(1, SOURCE_CUTOFF+1):
    nu_mid.append(image_nu(m, y0, a0))
    nu_R = image_nu(m, image_center_R, image_radius_R)
    mixed_sum += abs(source[m-1])*nu_mid[m]*nu_R/m
mixed_sum += (a0*image_radius_R/mixed_scale
              *source_weighted_tail(mixed_scale, SOURCE_CUTOFF, tail_s1))
mode_tail = 2*radius**(-J-1)*mixed_sum

# Complete derivative bound on the pure-imaginary interval. The exact disk
# moments increase with y, so evaluating them at y_high controls the band.
a_high = (1+y_high*y_high).sqrt()
b_high = a_high+y_high
nu_high = [image_nu(m, y_high, a_high) for m in range(SOURCE_CUTOFF+2)]
derivative_sum = sum(abs(source[m-1])*nu_high[m]*(nu_high[m-1]+nu_high[m+1])
                     for m in range(1, SOURCE_CUTOFF+1))
tail_second = source_weighted_tail(b_high*b_high, SOURCE_CUTOFF, tail_s2)
tail_first = source_weighted_tail(b_high*b_high, SOURCE_CUTOFF, tail_s1)
derivative_sum += (a_high*a_high/b_high**3
                   *((1+b_high*b_high)*tail_second+(b_high*b_high-1)*tail_first))
derivative_bound = 2*derivative_sum/(1+t_low*t_low)
variation = delta_t*derivative_bound
total_bound = FINITE_BOUND+source_tail+mode_tail+variation
assert total_bound < arb(2)/5

result = {
    'status':'Outward Arb full-operator certificate, including mode one, all higher modes, and every physical source.',
    'precision_bits':ctx.prec,
    'computation_thread_limit':1,
    'height_interval':['97/200','49/100'],
    'reference_height':'39/80',
    'reference_center':'3*i/13',
    'actual_profile_radius_start':'4/5',
    'actual_profile_height_at_start_interval':bounds(actual_height_start),
    'actual_profile_height_limit':'49/100',
    'actual_profile_coverage':'The height Y/sqrt(1+(Y/(2 sin(psi0)))^2 (1/r-r)^2) increases for 0<r<1. Consequently the certified height interval covers the complete actual psi45=psi47 profile for 4/5<=r<1, after the reference-circle Dirichlet conjugacy.',
    'matrix_order':J,
    'source_cutoff':SOURCE_CUTOFF,
    'coefficient_contour_radius':'5/4',
    'fixed_direction_denominator':U_DENOMINATOR,
    'fixed_direction_numerator':u_numerator,
    'fixed_direction_norm_squared_interval':bounds(u_norm_squared),
    'fixed_direction_support':u_support,
    'circle_function_absolute_upper':upper_float(u_circle_bound),
    'HS_conditional_mean_absolute_upper':upper_float(hs_mean_bound),
    'HS_compact_disk_radius':3,
    'HS_outside_gaussian_rate_lower':lower_float(hs_outside_rate),
    'rank_one_coefficient':RANK_ONE_COEFFICIENT,
    'finite_scalar_bound':'8/25',
    'finite_LDL_pivot_interval':[bounds(value) for value in diagonal],
    'full_source_tail_upper':upper_float(source_tail),
    'full_mode_compression_tail_upper':upper_float(mode_tail),
    'mixed_source_ratio_upper':upper_float(X*mixed_scale),
    'center_interval':[lower_float(t_low),upper_float(t_high)],
    'center_displacement_upper':upper_float(delta_t),
    'full_derivative_norm_upper':upper_float(derivative_bound),
    'uniform_variation_upper':upper_float(variation),
    'full_uniform_scalar_bound_upper':upper_float(total_bound),
    'rounded_scalar_bound':'2/5',
    'conclusion':'H_rem(y) <= (2/5) I + 6 u u^T, uniformly for 97/200 <= y <= 49/100. With Re V_p <= I/2, the full H <= (9/10) I + 6 u u^T and has at most one eigenvalue above 1.',
}
Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps({key:value for key,value in result.items()
                  if key not in ('fixed_direction_numerator','finite_LDL_pivot_interval')},
                 indent=2),flush=True)
