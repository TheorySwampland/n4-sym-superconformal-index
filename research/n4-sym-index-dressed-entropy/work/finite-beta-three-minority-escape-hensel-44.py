# /// script
# requires-python = ">=3.11"
# dependencies = ["python-flint==0.8.0", "sympy==1.14.0"]
# ///
"""Lift the known escaping endpoint factor through three coupling orders."""
from pathlib import Path
import json,math,sympy as S
from flint import fmpq,fmpq_poly
w=Path('research/n4-sym-index-dressed-entropy/work')
d=json.loads((w/'finite-beta-three-minority-whole-frequency-norm-42.json').read_text())
N=[[fmpq(c) for c in row] for row in d['coefficients_ascending_s_u']]
Ns=[fmpq_poly([sum((row[j]*math.comb(j,b) for j in range(b,len(row))),fmpq(0)) for row in N]) for b in range(4)]
E0=fmpq_poly([0,1])
for m in (3,5):
 for j in range(1,m):E0*=fmpq_poly([j*(j+1),1])
Q0=Ns[0]//E0;assert Q0*E0==Ns[0]
g=E0.gcd(Q0)
print('Endpoint gcd degree',g.degree(),'factor degrees',E0.degree(),Q0.degree())
s=S.Symbol('s')
def sy(p):return sum(S.Rational(str(c))*s**j for j,c in enumerate(p.coeffs()))
if g.degree()!=0:raise AssertionError(str(g))
inv=S.invert(sy(Q0),sy(E0),s);invp=fmpq_poly([fmpq(str(S.Poly(inv,s).nth(j))) for j in range(E0.degree())])
assert ((Q0*invp)%E0)==1
Es=[E0];Qs=[Q0]
for b in range(1,4):
 residual=Ns[b]-sum((Es[j]*Qs[b-j] for j in range(1,b)),fmpq_poly())
 Eb=(residual*invp)%E0
 Qb=(residual-Eb*Q0)//E0;assert Qb*E0+Eb*Q0==residual
 Es.append(Eb);Qs.append(Qb)
 print('u order',b,'s degree',Eb.degree(),'polynomial',S.factor(sy(Eb)))
record={'batch':44,'input':'finite-beta-three-minority-whole-frequency-norm-42.json','method':'Exact Hensel factor lifting at u=1 using coprime known escaping endpoint factor','endpoint_factor':str(sy(E0)),'endpoint_complement_gcd':'1','coefficients_ascending_v_s':[[str(c) for c in p.coeffs()] for p in Es]}
(w/'finite-beta-three-minority-escape-hensel-44.json').write_text(json.dumps(record,indent=2)+'\n')
