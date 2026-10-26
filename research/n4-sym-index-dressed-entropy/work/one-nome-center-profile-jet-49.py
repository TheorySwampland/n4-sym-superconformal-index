"""Arb derivative certificate for the actual center path near r=7/10.

Run: uv run --with python-flint python <this-file>
This is a scalar calculation; no coefficient matrix or physical-factor sum.
"""

import json
import math
from pathlib import Path

from flint import acb, arb, ctx

ctx.prec = 256
theta = arb(13)/10
p = acb(-theta/17,-5*arb.pi()/102).exp()
q = p**50
xi = acb(0,(-theta).exp())
f1 = (3*xi-3*xi**2-p-q+2*p*q)/((1-p)*(1-q))
psi0 = -(1-f1).arg()/2
s = psi0.sin()
kappa = 4*s*s/(arb(49)/100)**2


def upper_float(value):
    return math.nextafter(float(value.upper()),math.inf)


def lower_float(value):
    return math.nextafter(float(value.lower()),-math.inf)


def interval(value):
    return [lower_float(value),upper_float(value)]


def profile_jet(r):
    d = (1-r*r)**2+kappa*r*r
    d_first = 2*r*(kappa-2+2*r*r)
    u = s*(1-r*r)/d.sqrt()
    u_first = -s*kappa*r*(1+r*r)/(d*d.sqrt())
    u_second = -s*kappa*((1+3*r*r)/(d*d.sqrt())
                         -(arb(3)/2)*r*(1+r*r)*d_first/(d*d*d.sqrt()))
    v = (1-u*u).sqrt()
    v_first = -u*u_first/v
    v_second = -u_first*u_first/(v*v*v)-u*u_second/v
    c = acb(r*v,r*u)
    c_first = acb(v+r*v_first,u+r*u_first)
    c_second = acb(2*v_first+r*v_second,2*u_first+r*u_second)
    return c,c_first,c_second


r0 = arb(7)/10
band = arb('0.7','0.0001')
c0,first0,second0 = profile_jet(r0)
_,first_band,second_band = profile_jet(band)
second_norm = abs(second_band)
assert second_norm < 2
result = {
    'status':'Outward Arb exact-profile point jet and uniform second-derivative enclosure.',
    'precision_bits':ctx.prec,
    'physical_radius_interval':['6999/10000','7001/10000'],
    'center_point_arb':{'real':c0.real.str(85),'imaginary':c0.imag.str(85)},
    'center_first_derivative_point_arb':{'real':first0.real.str(85),'imaginary':first0.imag.str(85)},
    'center_second_derivative_point_arb':{'real':second0.real.str(85),'imaginary':second0.imag.str(85)},
    'center_first_derivative_point_real_interval':interval(first0.real),
    'center_first_derivative_point_imaginary_interval':interval(first0.imag),
    'center_first_derivative_band_real_interval':interval(first_band.real),
    'center_first_derivative_band_imaginary_interval':interval(first_band.imag),
    'center_second_derivative_band_real_interval':interval(second_band.real),
    'center_second_derivative_band_imaginary_interval':interval(second_band.imag),
    'center_second_derivative_norm_upper':upper_float(second_norm),
    'center_path_taylor_remainder_coefficient_upper':upper_float(second_norm/2),
    'scope':'For real |h|<=1/10000, c(7/10+h)=c0+c0_first*h+e with |e| bounded by the reported coefficient times h^2.',
}
Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2),flush=True)
