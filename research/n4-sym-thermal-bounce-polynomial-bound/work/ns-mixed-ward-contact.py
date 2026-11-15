# /// script
# dependencies = ["sympy>=1.13"]
# ///
"""New null-bra metric matrix elements entering the full BRST Ward contact.

Oscillator definitions are reused without running the previous source
or matter-null tests. Units k=1, alpha' m^2=4, a0=sqrt(2).
"""
import ast
from fractions import Fraction as F
from itertools import product
from math import factorial
from pathlib import Path
import sympy as s

source=Path(__file__).with_name('ns-connection-descendant.py')
allowed={'add','scale','psi','alpha','current','connection','tensor_state'}
tree=ast.parse(source.read_text())
nodes=[node for node in tree.body if isinstance(node,ast.FunctionDef) and node.name in allowed]
eta=(-1,)+(1,)*9
d={i:(F(1) if i<=4 else F(4,5)) for i in range(1,10)}
vac=((0,)*10,())
ns={'F':F,'eta':eta,'d':d,'vac':vac}
exec(compile(ast.Module(body=nodes,type_ignores=[]),str(source),'exec'),ns)
add,scale,psi,alpha,current,connection,tensor_state=(ns[x] for x in ('add','scale','psi','alpha','current','connection','tensor_state'))
a0=s.sqrt(2);state={vac:s.Integer(1)}

def inner(u,v):
    result=0
    for (bosons,fermions),cu in u.items():
        cv=v.get((bosons,fermions),0)
        weight=1
        for mu,n in enumerate(bosons):weight*=eta[mu]**n*factorial(n)
        for level,mu in fermions:weight*=eta[mu]
        result+=weight*s.conjugate(cu)*cv
    return s.simplify(result)

def boost(u,i):
    return add(alpha(alpha(u,1,i),-1,0),
               scale(alpha(alpha(u,1,0),-1,i),-1),current(u,0,0,i))

def metric_source(u):
    frame={};tidal={}
    for i in range(1,10):
        j=1 if i<=4 else -1
        frame=add(frame,scale(boost(boost(u,i),i),s.Rational(17+3*j,35)))
        tidal=add(tidal,scale(alpha(alpha(u,1,i),-1,i),s.Rational(2*(j+29),35)))
    conn=scale(connection(u),-a0)
    return frame,tidal,conn

for a,b in product(range(1,5),range(5,10)):
    u=tensor_state({(a,b):F(1),(b,a):F(1)})
    triple=psi(psi(psi(state,-1,b),-1,a),-1,0)
    antisymmetric=add(alpha(psi(state,-1,b),-1,a),scale(alpha(psi(state,-1,a),-1,b),-1))
    null=add(triple,scale(antisymmetric,-1/a0))
    frame,tidal,conn=metric_source(u)
    assert inner(null,frame)==0
    value=inner(null,add(frame,tidal,conn))
    assert s.simplify(value-2/(7*a0))==0
    assert s.simplify(-a0*value/2+s.Rational(1,7))==0

relative=tensor_state({(i,i):F(5 if i<=4 else -4) for i in range(1,10)})
null=add(psi(state,-3,0),scale(alpha(psi(state,-1,0),-1,0),-1/a0),
         scale(add(*(alpha(psi(state,-1,i),-1,i) for i in range(1,10))),-1/(3*a0)))
frame,tidal,conn=metric_source(relative)
C=s.Integer(4) # tr_A S=20, C=tr_A S/5.
assert s.simplify(inner(null,conn)-a0*C)==0
assert s.simplify(inner(null,tidal)+4*C/(21*a0))==0
assert s.simplify(inner(null,frame)+16*C/(7*a0))==0
value=inner(null,add(frame,tidal,conn))
assert s.simplify(value+10*C/(21*a0))==0
matter_ward=s.simplify(-3*a0*value/2)
assert matter_ward==s.Rational(20,7)
print('All20 mixed null-bra overlaps: 2/(7 a0), giving BRST matter Ward term -1/7')
print('Relative trace tr_A S=20: BRST matter Ward term',matter_ward)
print('Full Ward identity with vanishing QW matrix element fixes opposite ghost contacts: +1/7 mixed, -20/7 relative')
print('No prior 44/84 source checks or matter-null completion checks rerun')
