# /// script
# dependencies = ["sympy>=1.13"]
# ///
"""Finite Hadamard-cutoff change for holomorphic puncture coordinate jets.

New boundary calculation only. Existing full four-point matrices are
read as data; no worldsheet contraction is rerun.
"""
from pathlib import Path
import json
import sympy as s
u,a,abar,b,bbar=s.symbols('u a abar b bbar',nonzero=True)
A=(a*u+abar/u)/2
B=(b*u**2+bbar/u**2)/2-(a*u-abar/u)**2/8
# w=z+a z²+b z³. On |w|=epsilon, r=epsilon-A epsilon²+(2A²-B)epsilon³.
finite_inverse_square=s.expand(-A**2+2*B)
constant=lambda expression:s.expand(expression).coeff(u,0)
assert constant(finite_inverse_square)==0
assert constant(2*A/u)==a
assert constant(2*A*u)==abar
w=s.symbols('w')
z=w-a*w**2+(2*a**2-b)*w**3
oneform_m2=s.series(s.diff(z,w)/z**2,w,0,1).removeO()
oneform_m1=s.series(s.diff(z,w)/z,w,0,2).removeO()
assert s.expand(oneform_m2).coeff(w,-1)==0
assert s.expand(oneform_m2).coeff(w,0)==a**2-b
assert s.expand(oneform_m1).coeff(w,-1)==1

saved=json.loads(Path(__file__).with_name('full-nsns-four-point.json').read_text())
matrices={key:s.Matrix([[s.sympify(x) for x in row] for row in saved[key]])
          for key in ('44_kernel_matrix','84_kernel_matrix','44_84_kernel_matrix','BB_kernel_matrix')}
matrices['RR_kernel_matrix']=s.Matrix([
 [s.Rational(256,9),-2,s.Rational(-14,9),2],[-2,128,0,-16],
 [s.Rational(-14,9),0,s.Rational(256,9),-2],[2,-16,-2,32]])
coefficients={}
for name,M in matrices.items():
 # At infinity use u=1/z and the full density Jacobian |u|^-4.
 values=(M[2,1],M[1,2],M[0,1]+M[0,3],M[1,0]+M[3,0])
 assert all(s.simplify(x)==0 for x in values)
 coefficients[name]=dict(zip(('zero_C_m2_m1','zero_C_m1_m2',
                              'infinity_C_m2_m1','infinity_C_m1_m2'),map(str,values)))
print(json.dumps({'finite_boundary_coefficient_C_m2_m2':str(constant(finite_inverse_square)),
 'finite_boundary_coefficient_C_m2_m1':str(constant(2*A/u)),
 'finite_boundary_coefficient_C_m1_m2':str(constant(2*A*u)),
 'overall_measure_factor':'2*pi',
 'third_jet_dependence':'none for p,q >= -2 and a1=1',
 'actual_full_kernel_coefficient':coefficients},indent=2))
