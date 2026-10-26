"""Arb fixed-column tail certificate at the actual r=7/10 center profile.

Run: uv run --with python-flint python <this-file>
Only scalar disk moments are evaluated. Floating radius choices select valid
Cauchy contours; all reported bounds are then evaluated outward in Arb.
"""

import cmath
import json
import math
import os
from pathlib import Path

for variable in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS",
                 "VECLIB_MAXIMUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ[variable] = "1"

from flint import acb, arb, ctx

ctx.prec = 256
J = 192
M = 24
P_CUTOFF = 220
RADIUS_SAMPLES = 96
theta = arb(13)/10
p = acb(-theta/17, -5*arb.pi()/102).exp()
q = p**50
xi = acb(0, (-theta).exp())
f1 = (3*xi-3*xi**2-p-q+2*p*q)/((1-p)*(1-q))
psi0 = -(1-f1).arg()/2
r = arb(7)/10
sine = psi0.sin()
phase = (sine*(1-r*r)/((1-r*r)**2+(2*r*sine/(arb(49)/100))**2).sqrt()).asin()
c = acb(r*phase.cos(), r*phase.sin())


def upper_float(value):
    return math.nextafter(float(value.upper()), math.inf)


def midpoint_complex(value):
    return complex(float(value.real.mid()), float(value.imag.mid()))


def approximate_area_bound(d, t, contour_radius, column):
    denominator = 1-contour_radius**2*abs(d)**2
    image_center = abs(-d-contour_radius**2*t*d.conjugate()/denominator)
    image_radius = contour_radius*abs(t)/denominator
    moment = sum(math.comb(column-1,j)**2*image_center**(2*(column-1-j))
                 *image_radius**(2*j+2)/(j+1) for j in range(column))
    return contour_radius**(-J-1)*math.sqrt(column*moment)


def certified_area_bound(d, t, contour_radius, column):
    denominator = 1-contour_radius**2*abs(d)**2
    assert denominator > 0
    image_center = abs(-d-contour_radius**2*t*d.conjugate()/denominator)
    image_radius = contour_radius*abs(t)/denominator
    moment = arb(0)
    for j in range(column):
        moment += (arb(math.comb(column-1,j)**2)*image_center**(2*(column-1-j))
                   *image_radius**(2*j+2)/(j+1))
    return contour_radius**(-J-1)*(column*moment).sqrt()


column_sum = [arb(0) for _ in range(M)]
factor_record = []
for n in range(1,P_CUTOFF+1):
    a = p**n
    d = c*(1-a)/(1-a*c*c)
    t = a*(1-c*c)**2/(1-a*c*c)**2
    d_float = midpoint_complex(d)
    t_float = midpoint_complex(t)
    maximum_radius = min(3.0, (1-1e-6)/abs(d_float))
    candidates = [math.exp(math.log(maximum_radius)*(j+1)/(RADIUS_SAMPLES+1))
                  for j in range(RADIUS_SAMPLES)]
    chosen_radius = []
    factor_bounds = []
    for column in range(1,M+1):
        selected = min(candidates,
                       key=lambda radius:approximate_area_bound(d_float,t_float,radius,column))
        radius_text = format(selected,'.17g')
        contour_radius = arb(radius_text)
        assert contour_radius > 1
        bound = certified_area_bound(d,t,contour_radius,column)
        column_sum[column-1] += bound
        chosen_radius.append(radius_text)
        factor_bounds.append(upper_float(bound))
    factor_record.append({'factor':n,'cauchy_radius':chosen_radius,
                          'column_tail_upper':factor_bounds})
    if n in (1,100,P_CUTOFF):
        print('scalar factor',n,'of',P_CUTOFF,flush=True)

row_tail = sum(value**2 for value in column_sum).sqrt()

# Complete omitted family: operator bound, not a Frobenius-column bound.
# This same epsilon bounds the omitted B_PP compression, and adds directly
# to the retained-family row-tail bound for F = B P_M.
p_modulus = abs(p)
a_max = p_modulus**(P_CUTOFF+1)
parameter_sum = a_max/(1-p_modulus)
d_max = r*(1+a_max)/(1-a_max*r*r)
t_per_a = abs(1-c*c)**2/(1-a_max*r*r)**2
image_radius_per_a = t_per_a/(1-d_max*d_max)
outer_max = d_max+a_max*image_radius_per_a*(1+d_max)
assert outer_max < 1
operator_per_a = image_radius_per_a/(1-outer_max**2)
omitted_operator = operator_per_a*parameter_sum
complete_F_geometric_error = row_tail+omitted_operator

assert row_tail < arb('0.0000081')
assert complete_F_geometric_error < arb('0.00001')
result = {
    'status':'Outward Arb point certificate for all vector-family rows and all omitted physical factors.',
    'precision_bits':ctx.prec,
    'computation_thread_limit':1,
    'physical_radius':'7/10',
    'phase_midpoint':float(phase.mid()),
    'center_real_midpoint':float(c.real.mid()),
    'center_imaginary_midpoint':float(c.imag.mid()),
    'row_cutoff':J,'column_count':M,'physical_factor_cutoff':P_CUTOFF,
    'retained_factor_row_tail_frobenius_upper':upper_float(row_tail),
    'retained_factor_column_tail_upper':[upper_float(value) for value in column_sum],
    'omitted_parameter_sum_upper':upper_float(parameter_sum),
    'omitted_operator_per_parameter_upper':upper_float(operator_per_a),
    'omitted_vector_operator_upper':upper_float(omitted_operator),
    'Bpp_omitted_operator_error_upper':upper_float(omitted_operator),
    'F_geometric_operator_error_upper':upper_float(complete_F_geometric_error),
    'scope':'Exact profile point only; add the finite F0 numerical input error separately. No radial interval is certified.',
    'factor':factor_record,
}
Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps({key:value for key,value in result.items() if key!='factor'},indent=2),flush=True)
