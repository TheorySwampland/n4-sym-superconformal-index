# /// script
# dependencies = ["sympy>=1.13"]
# ///
"""Exact matter-null completions of the new NS connection source.

Only the oscillator algebra definitions are reused from the preceding
source calculation; its completed 44/84 source tests are not rerun.
"""
import ast
from fractions import Fraction as F
from itertools import product
from math import factorial
from pathlib import Path
import sympy as s

source=Path(__file__).with_name('ns-connection-descendant.py')
tree=ast.parse(source.read_text())
allowed={'add','scale','psi','alpha','G'}
nodes=[node for node in tree.body if isinstance(node,ast.FunctionDef) and node.name in allowed]
namespace={'F':F,'eta':(-1,)+(1,)*9}
exec(compile(ast.Module(body=nodes,type_ignores=[]),str(source),'exec'),namespace)
add,scale,psi,alpha,G=(namespace[name] for name in ('add','scale','psi','alpha','G'))
eta=namespace['eta'];vac=((0,)*10,())
state={vac:s.Integer(1)}
a0=s.sqrt(2)

def cleaned(v):
    return {key:s.simplify(value) for key,value in v.items() if s.simplify(value)!=0}

def norm(v):
    value=0
    for (bosons,fermions),coefficient in v.items():
        weight=1
        for mu,n in enumerate(bosons):weight*=eta[mu]**n*factorial(n)
        for level,mu in fermions:weight*=eta[mu]
        value+=weight*s.conjugate(coefficient)*coefficient
    return s.simplify(value)

time_vector=psi(state,-3,0)
time_tensor=alpha(psi(state,-1,0),-1,0)
spatial_trace=add(*(alpha(psi(state,-1,i),-1,i) for i in range(1,10)))
relative=cleaned(add(time_vector,scale(time_tensor,-1/a0),scale(spatial_trace,-1/(3*a0))))
assert cleaned(G(relative,1,a0))=={}
assert cleaned(G(relative,3,a0))=={}
assert norm(relative)==0
Lminus_vac=scale(alpha(state,-1,0),-a0)
relative_desc=scale(add(G(state,-3,a0),scale(G(Lminus_vac,-1,a0),2)),-1/(3*a0))
assert cleaned(relative_desc)==relative

for i,j in product(range(1,5),range(5,10)):
    twoform=psi(psi(state,-1,j),-1,i)
    triple=psi(twoform,-1,0)
    antisymmetric=add(alpha(psi(state,-1,j),-1,i),
                      scale(alpha(psi(state,-1,i),-1,j),-1))
    mixed=cleaned(add(triple,scale(antisymmetric,-1/a0)))
    assert cleaned(G(mixed,1,a0))=={}
    assert cleaned(G(mixed,3,a0))=={}
    assert norm(mixed)==0
    assert cleaned(scale(G(twoform,-1,a0),-1/a0))==mixed

print('Relative-trace completion: G1/2=G3/2=0, Lorentz norm=0')
print('Relative completion equals -(G_-3/2+2 G_-1/2 L_-1)|p>/(3 a0)')
print('All20 mixed completions: G1/2=G3/2=0, Lorentz norm=0')
print('Mixed completion equals -G_-1/2(psi_i psi_j|p>)/a0')
print('Only matter-null completion established; full BRST ghost image is not asserted')
