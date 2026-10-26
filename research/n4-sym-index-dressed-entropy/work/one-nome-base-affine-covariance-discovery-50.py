"""One-point finite affine-constraint covariance discovery at physical r=.9.

Uses the exact hyperbolic transport formula from the root's batch-50 note.
This is a finite diagnostic, not an infinite-mode or interval certificate.
Run: uv run --with python-flint --with numpy --with cvxpy python <this-file>.
"""

import json
import math
import os
from pathlib import Path

for key in ("OPENBLAS_NUM_THREADS","OMP_NUM_THREADS","VECLIB_MAXIMUM_THREADS",
            "MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"):
    os.environ[key]="1"
import cvxpy as cp
import numpy as np
from flint import acb, acb_mat, arb, ctx

ctx.prec=320
J=64
M=24
PCUT=220
SCUT=100
GAP=.1
PENALTY=10.0
work=Path(__file__).parent
old=next(row for row in json.loads((work/'one-nome-profile-covariance-discovery-50.json').read_text())['case']
         if row['radius']==.9)
theta=arb(13)/10
p=acb(-theta/17,-5*arb.pi()/102).exp()
q=p**50
xi=acb(0,(-theta).exp())
f1=(3*xi-3*xi**2-p-q+2*p*q)/((1-p)*(1-q))
psi0=-(1-f1).arg()/2
r=arb(9)/10
phase=(psi0.sin()*(1-r*r)/((1-r*r)**2+(2*r*psi0.sin()/(arb(49)/100))**2).sqrt()).asin()
physical_c=acb(r*phase.cos(),r*phase.sin())
hyperbolic=physical_c.atanh()
a=hyperbolic.real.tanh()
c=acb(0,hyperbolic.imag.tan())
sqrt_k=[arb(k).sqrt() for k in range(1,J+1)]
binomial=[[math.comb(k-1,n-1) if n<=k else 0 for n in range(1,J+1)]
          for k in range(1,J+1)]
cpower=[c**k for k in range(J+1)]
Kp=acb_mat(J,J)
ell=[acb(0) for _ in range(J)]
scalar=(1-c*c).log()
for n in range(1,PCUT+1):
    factor=p**n
    d=c*(1-factor)/(1-factor*c*c)
    t=factor*(1-c*c)**2/(1-factor*c*c)**2
    powers=[(-d)**k for k in range(J+1)]
    V=acb_mat([[sqrt_k[k-1]*binomial[k-1][m-1]*powers[k-m] if m<=k else 0
               for m in range(1,J+1)] for k in range(1,J+1)])
    weighted=acb_mat([[V[l-1,m-1]*t**m/m for l in range(1,J+1)]
                      for m in range(1,J+1)])
    Kp -= V*weighted
    for k in range(1,J+1):
        ell[k-1] -= (-1)**k*(d**k-cpower[k])/sqrt_k[k-1]
    scalar += (1-factor*c*c).log()
    if n in (1,PCUT):
        print('base vector factor',n,flush=True)
coeff=acb_mat(J,SCUT)
weighted=acb_mat(SCUT,J)
linear_weight=acb_mat(SCUT,1)
for m in range(1,SCUT+1):
    gm=3*(xi**m-xi**(2*m))/((1-p**m)*(1-q**m))-q**m/(1-q**m)
    previous=c**m
    current=m*(1-c*c)*previous/c
    for k in range(1,J+1):
        value=sqrt_k[k-1]*current
        coeff[k-1,m-1]=value
        weighted[m-1,k-1]=value*gm/m
        following=((m*(1-c*c)-k*(1+c*c))*current-c*(k-1)*previous)/(c*(k+1))
        previous,current=current,following
    linear_weight[m-1,0]=gm*c**m/m
    scalar += gm*c**(2*m)/m
matrix=Kp+coeff*weighted
rem_linear=coeff*linear_weight
H=np.array([[float(matrix[i,j].real.mid()) for j in range(J)] for i in range(J)])
H=(H+H.T)/2
tau=np.array([float((ell[k-1]+rem_linear[k-1,0]+(-1)**k*cpower[k]/sqrt_k[k-1]).real.mid())
              for k in range(1,J+1)])
scalar_value=float(scalar.real.mid())
avalue=float(a.mid())
constraint=np.array([math.sqrt(k)*(1-avalue**2)*avalue**(k-1) for k in range(1,J+1)])
poisson=np.array([avalue**k/math.sqrt(k) for k in range(1,J+1)])
scalar_check=scalar_value+2*tau@poisson+poisson@(H-np.eye(J))@poisson

G=cp.Variable((M,M),symmetric=True)
z=cp.Variable()
multiplier=cp.Variable()
q0=cp.sum(cp.multiply(1/np.arange(1,M+1),cp.diag(G)))
eta=cp.hstack([math.sqrt(n)*sum(G[k-1,k+n-1]/math.sqrt(k*(k+n))
                              for k in range(1,M-n+1))
               if n<M else cp.Constant(0.0) for n in range(1,J+1)])
embedded=cp.bmat([[G,np.zeros((M,J-M))],[np.zeros((J-M,M)),np.zeros((J-M,J-M))]])
A=np.eye(J)-H+embedded+PENALTY*np.outer(constraint,constraint)
source=tau+eta+multiplier*constraint
block=cp.bmat([[A,cp.reshape(source,(J,1),order='C')],
               [cp.reshape(source,(1,J),order='C'),cp.reshape(z,(1,1),order='C')]])
problem=cp.Problem(cp.Minimize(q0+PENALTY*avalue**2+z-2*multiplier*avalue),
                   [G>>0,A>>GAP*np.eye(J),block>>0])
problem.solve(solver='CLARABEL',max_iter=150,tol_gap_abs=2e-9,tol_feas=2e-9,tol_gap_rel=2e-9)
assert G.value is not None
gram=(G.value+G.value.T)/2
eta_value=np.array([math.sqrt(n)*sum(gram[k-1,k+n-1]/math.sqrt(k*(k+n))
                                   for k in range(1,M-n+1)) for n in range(1,J+1)])
embedded_value=np.zeros((J,J))
embedded_value[:M,:M]=gram
Avalue=np.eye(J)-H+embedded_value+PENALTY*np.outer(constraint,constraint)
w=tau+eta_value
Ainvw=np.linalg.solve(Avalue,w)
Ainvv=np.linalg.solve(Avalue,constraint)
quadratic=float(w@Ainvw-(avalue-constraint@Ainvw)**2/(constraint@Ainvv))
cap=float(np.sum(np.diag(gram)/np.arange(1,M+1)))
rate=scalar_value+cap+PENALTY*avalue**2+quadratic
eig=np.linalg.eigvalsh(gram)
result={
 'status':'Finite affine-constraint discovery only; full operator, constraint tail and interval errors are not certified.',
 'physical_radius':.9,'base_center_imaginary':float(c.imag.mid()),'real_automorphism_parameter':avalue,
 'full_moment_order':J,'Gram_order':M,'gap_requested':GAP,'constraint_penalty':PENALTY,
 'solver_status':problem.status,'finite_A_gap':float(np.linalg.eigvalsh(Avalue)[0]),
 'finite_rate':rate,'base_scalar_real':scalar_value,'covariance_constant':cap,
 'constrained_quadratic_plus_penalty':PENALTY*avalue**2+quadratic,
 'Gram_rank_above_1e-5':int(np.sum(eig>1e-5)),'Gram_eigenvalues':eig[::-1].tolist(),
 'constraint_tail_norm':float((a**(2*J)*((J+1)-J*a*a)).sqrt().mid()),
 'uniform_shape_transport_scalar':float(scalar_check),
 'old_finite_scalar':old['scalar_real'],'transport_check_difference':float(scalar_check-old['scalar_real']),
 'G':gram.tolist(),'H':H.tolist(),'tau':tau.tolist(),'constraint':constraint.tolist(),
}
Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps({k:v for k,v in result.items() if k not in ('G','H','tau','constraint','Gram_eigenvalues')},
                 indent=2),flush=True)
