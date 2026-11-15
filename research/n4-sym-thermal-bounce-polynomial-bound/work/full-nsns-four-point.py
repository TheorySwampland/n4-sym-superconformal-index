# /// script
# dependencies = ["sympy>=1.13"]
# ///
"""Full-source 44 kernel and assembly of the normalized NSNS scalar block.

Uses the established exact scalar projector weight, evaluates its new
full-Freund--Rubin Clifford trace, and combines the independently derived
full84 and already known full44/84 cross kernel. No mixed baseline is run.
"""
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import json
import sympy as sp

reflection={i:(-1 if i<=4 else 1) for i in range(1,10)}
def weight(j,b,l,d):
 return F(reflection[l]*reflection[d],44)*(F(95,36)*(j==l and b==d)
      +F(85,324)*(j==b and l==d)-F(1,9)*(j==d and b==l))
def trace4(j,b,d,l):
 return 16*((j==b and d==l)-(j==d and b==l)+(j==l and b==d))

# Ksum=Kplus+Kminus=-sqrt(2)*m*A. Each trace below is divided by m².
a=bcoef=ccoef=dcoef=F(0)
for j,b,l,d in product(range(1,10),repeat=4):
 w=weight(j,b,l,d)
 if not w:continue
 a+=w*(j==b and l==d)*32
 bcoef+=w*(j==b and l==d)*16
 ccoef+=w*(j==b and l==d)*16
 dcoef+=w*F(1,2)*reflection[j]*reflection[b]*trace4(j,b,d,l)
assert (a,bcoef,ccoef,dcoef)==(32,16,16,44)

# f=(1,1/z,1/z²,1/(z-1)); the signs follow x/z=-1/(z-1).
M44=sp.zeros(4)
M44[1,1]=sp.Rational(dcoef);M44[3,3]=sp.Rational(a)
M44[3,1]=-sp.Rational(bcoef);M44[1,3]=-sp.Rational(ccoef)
# Exact full84 trace written as four holomorphic squares; no Clifford rerun.
v=[sp.Matrix(x) for x in ([1,-2,1,0],[-1,0,1,0],[1,2,1,0],[-1,4,1,-8])]
c=[10,sp.Rational(45,2),9,sp.Rational(1,2)]
M84=sum((ci*vi*vi.T for ci,vi in zip(c,v)),sp.zeros(4))
M44_84=sp.zeros(4);M44_84[1,1]=4*sp.sqrt(231)

# Finite part divided by pi*m² for the stated round three-disc prescription.
def finite(M):return 2*(-M[0,3]-M[3,0]+M[2,3]+M[3,2])
assert finite(M44)==0 and finite(M84)==-32 and finite(M44_84)==0
residue_massive=sp.Matrix([[44,4*sp.sqrt(231)],[4*sp.sqrt(231),84]])
residue_collision=32*sp.eye(2)
change=sp.Matrix([[sp.sqrt(11),sp.sqrt(21)],[sp.sqrt(21),-sp.sqrt(11)]])/sp.sqrt(32)
finite_original=sp.diag(0,-32)
finite_BD=sp.simplify(change*finite_original*change.T)
assert finite_BD==sp.Matrix([[-21,sp.sqrt(231)],[sp.sqrt(231),-11]])
assert sp.simplify(change*residue_massive*change.T)==sp.diag(128,0)
M_BB=sp.simplify(sp.Rational(11,32)*M44+sp.Rational(21,32)*M84
                  +sp.sqrt(231)*M44_84/16)
assert finite(M_BB)==-21
out={
 'source':'Ksum=Kplus+Kminus; unitGamma0A kernel is one half',
 'basis':['1','1/z','1/z^2','1/(z-1)'],
 '44_x_polynomial_coefficients':list(map(str,(a,bcoef,ccoef,dcoef))),
 '44_kernel_matrix':[[str(x) for x in row] for row in M44.tolist()],
 '84_kernel_matrix':[[str(x) for x in row] for row in M84.tolist()],
 '44_84_kernel_matrix':[[str(x) for x in row] for row in M44_84.tolist()],
 'BB_kernel_matrix':[[str(x) for x in row] for row in M_BB.tolist()],
 'massive_residue_matrix_divided_by_m_squared':[[str(x) for x in row] for row in residue_massive.tolist()],
 'collision_residue_matrix_divided_by_m_squared':[[str(x) for x in row] for row in residue_collision.tolist()],
 'round_finite_part_divided_by_pi_m_squared':[[str(x) for x in row] for row in finite_original.tolist()],
 'round_finite_part_BD_divided_by_pi_m_squared':[[str(x) for x in row] for row in finite_BD.tolist()],
 'scope':'Reduced full-source matrix in the specified round prescription; common physical SFT conversion retained separately',
}
print(json.dumps(out,indent=2))
Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
