# /// script
# requires-python = ">=3.11"
# dependencies = ["sympy==1.14.0", "python-flint==0.8.0"]
# ///
"""One exact half-frequency branch norm; no frequency or coupling scan."""
import sympy as S
from flint import fmpq,fmpq_poly,fmpz_mat
from pathlib import Path
import json,time,sys
sys.set_int_max_str_digits(0)
L,u,h=S.symbols('L u h');F=S.QQ.frac_field(L)
unit=Path('research/n4-sym-index-dressed-entropy');work=unit/'work';tmp=unit/'tmp'
alg=json.loads((work/'finite-beta-three-minority-accessory-algebra-41.json').read_text())
data=json.loads((work/'finite-beta-three-minority-bloch-polynomial-42.json').read_text())
stamp=time.monotonic();zero=fmpq_poly();one=fmpq_poly([1])
def log(*msg):print(*msg,'seconds',round(time.monotonic()-stamp,2),flush=True)
def up(poly):
 dic=poly.to_dict();out=[fmpq(0)]*(max((j[0] for j in dic),default=-1)+1)
 for j,c in dic.items():out[j[0]]=fmpq(str(c))
 return fmpq_poly(out)
def pair(v):return up(v.numer),up(v.denom)
def monic(p):return p*(1/p[p.degree()])
def lcm(a,b):return monic((a//a.gcd(b))*b)
raw=[];T=one
for name in ('r','q'):
 M=[[pair(F.from_sympy(S.sympify(v))) for v in row] for row in alg['multiplication'][name]];raw.append(M)
 for row in M:
  for n,d in row:T=lcm(T,d)
Nr,Nq=[[[n*(T//d) for n,d in row] for row in M] for M in raw]
def mm(A,B):return [[sum((A[i][k]*B[k][j] for k in range(7) if A[i][k] and B[k][j]),zero) for j in range(7)] for i in range(7)]
T2=T*T;T3=T2*T;Nq2=mm(Nq,Nq)
Ms=[[[T3 if i==j else zero for j in range(7)] for i in range(7)],[[v*T2 for v in row] for row in Nr],[[v*T2 for v in row] for row in Nq],[[v*T for v in row] for row in mm(Nr,Nr)],[[v*T for v in row] for row in mm(Nr,Nq)],[[v*T for v in row] for row in Nq2],mm(Nq2,Nq)]
Texpr=sum(S.Rational(str(c))*L**j for j,c in enumerate(T.coeffs()))
Tf=S.factor_list(Texpr,L)
log('Structure denominator factors',[(S.degree(f,L),e) for f,e in Tf[1]])
co=[[fmpq_poly([fmpq(c) for c in p]) for p in row] for row in data['numerator_coefficients_ascending_s_basis_lambda']]
ph=[sum((co[j][i]*fmpq(1,4**j) for j in range(8)),zero) for i in range(7)]
pk=co[7]
def multiplication(v):return [[sum((v[k]*Ms[k][i][j] for k in range(7) if v[k] and Ms[k][i][j]),zero) for j in range(7)] for i in range(7)]
def determinant(M,label):
 M=[list(row) for row in M];prev=one;sgn=1
 for k in range(6):
  if not M[k][k]:
   j=next(j for j in range(k+1,7) if M[j][k]);M[k],M[j]=M[j],M[k];sgn=-sgn
  pivot=M[k][k]
  for i in range(k+1,7):
   for j in range(k+1,7):
    num=pivot*M[i][j]-M[i][k]*M[k][j]
    val=num//prev;assert val*prev==num
    M[i][j]=val
   M[i][k]=zero
  prev=pivot;log(label,'pivot',k,'degree',pivot.degree())
 return M[6][6]*sgn
MH=multiplication(ph);MK=multiplication(pk)
log('Norm matrices ready','H maxdegree',max(v.degree() for row in MH for v in row),'K maxdegree',max(v.degree() for row in MK for v in row))
NH=determinant(MH,'half');log('Half norm formed',NH.degree())
NK=determinant(MK,'K');log('K norm formed',NK.degree())
common=NH.gcd(NK);num=NH//common;den=NK//common
log('Normalized norm degrees',num.degree(),den.degree(),'cancellation',common.degree())
assert all(not num[j] for j in range(1,num.degree()+1,2))
assert all(not den[j] for j in range(1,den.degree()+1,2))
nu=sum(S.Rational(str(num[j]))*u**(j//2) for j in range(0,num.degree()+1,2))
du=sum(S.Rational(str(den[j]))*u**(j//2) for j in range(0,den.degree()+1,2))
fac=S.factor_list(nu,u);dfac=S.factor_list(du,u)
log('Numerator factor degrees',[(S.degree(p,u),e) for p,e in fac[1]],'denominator factors',[(S.degree(p,u),e) for p,e in dfac[1]])
certificate=[]
for index,(factor,exponent) in enumerate(fac[1]):
 p=S.Poly(factor,u);d=p.degree()
 cay=S.Poly(S.expand(sum(c*(1-h)**j[0]*(1+h)**(d-j[0]) for j,c in p.terms())),h)
 _,cay=cay.clear_denoms();_,cay=cay.primitive()
 if cay.LC()<0:cay=-cay
 aa=[int(c) for c in cay.all_coeffs()];values=[]
 for m in range(1,d+1):
  matrix=fmpz_mat([[aa[2*j-i+1] if 0<=2*j-i+1<=d else 0 for j in range(m)] for i in range(m)])
  values.append(int(matrix.det()))
 signs=[1]+[(v>0)-(v<0) for v in values]
 assert all(signs)
 routh=signs[:2]+[signs[j]*signs[j-1] for j in range(2,d+1)]
 changes=sum(a!=b for a,b in zip(routh,routh[1:]))
 log('Factor',index,'degree',d,'unitdisk roots',changes,'minor signs',signs[1:])
 certificate.append({'factor':str(factor),'multiplicity':int(exponent),'degree':int(d),'Cayley_polynomial':str(cay.as_expr()),'Hurwitz_values':[str(v) for v in values],'Routh_signs':routh,'unit_disk_roots':changes})
record={'batch':42,'frequency':'theta=1/2, s=1/4','physical_dimension':8,'relative_branches':7,'identity':'product_over_seven_relative_cells P_normalized(1/4,lambda)=Norm(P_H(1/4))/Norm(det K)','numerator_u':str(nu),'denominator_u':str(du),'structure_denominator_lambda_factors':[(str(p),int(e)) for p,e in Tf[1]],'numerator_factor_certificate':certificate,'denominator_factors':[(str(p),int(e)) for p,e in dfac[1]],'seconds':time.monotonic()-stamp,'scan_used':False}
(work/'finite-beta-three-minority-half-frequency-42.json').write_text(json.dumps(record,indent=2)+'\n')
log('Half-frequency certificate saved')
