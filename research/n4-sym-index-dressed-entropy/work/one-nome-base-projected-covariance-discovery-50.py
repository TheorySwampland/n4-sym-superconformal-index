"""Finite projected affine-constraint solve and Gram transport diagnostics.

Run: uv run --with numpy --with cvxpy --with python-flint python <this-file>.
No infinite-mode or interval certificate is asserted.
"""

import cmath
import json
import math
import os
from pathlib import Path

for key in ("OPENBLAS_NUM_THREADS","OMP_NUM_THREADS","VECLIB_MAXIMUM_THREADS",
            "MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"):
    os.environ[key]="1"
import cvxpy as cp
import numpy as np
from flint import arb,ctx

ctx.prec=320
work=Path(__file__).parent
base=json.loads((work/'one-nome-base-affine-covariance-discovery-50.json').read_text())
H=np.array(base['H'])
tau=np.array(base['tau'])
v=np.array(base['constraint'])
a=base['real_automorphism_parameter']
J=len(tau)
M=24
orthogonal,_=np.linalg.qr(np.column_stack([v,np.eye(J)]),mode='complete')
Q=orthogonal[:,1:]
z0=a*v/(v@v)
G=cp.Variable((M,M),symmetric=True)
z=cp.Variable()
q0=cp.sum(cp.multiply(1/np.arange(1,M+1),cp.diag(G)))
eta=cp.hstack([math.sqrt(n)*sum(G[k-1,k+n-1]/math.sqrt(k*(k+n))
                              for k in range(1,M-n+1))
               if n<M else cp.Constant(0.0) for n in range(1,J+1)])
embedded=cp.bmat([[G,np.zeros((M,J-M))],[np.zeros((J-M,M)),np.zeros((J-M,J-M))]])
A=np.eye(J)-H+embedded
w=tau+eta
projected=Q.T@A@Q
source=Q.T@(w-A@z0)
constant=q0+2*w@z0-z0@A@z0
block=cp.bmat([[projected,cp.reshape(source,(J-1,1),order='C')],
               [cp.reshape(source,(1,J-1),order='C'),cp.reshape(z,(1,1),order='C')]])
problem=cp.Problem(cp.Minimize(constant+z),[G>>0,projected>>.1*np.eye(J-1),block>>0])
problem.solve(solver='CLARABEL',max_iter=150,tol_gap_abs=2e-9,tol_feas=2e-9,tol_gap_rel=2e-9)
assert G.value is not None
gram=(G.value+G.value.T)/2
ev=np.array([math.sqrt(n)*sum(gram[k-1,k+n-1]/math.sqrt(k*(k+n))
                            for k in range(1,M-n+1)) for n in range(1,J+1)])
embedded_value=np.zeros((J,J))
embedded_value[:M,:M]=gram
Av=np.eye(J)-H+embedded_value
wv=tau+ev
Ap=Q.T@Av@Q
sp=Q.T@(wv-Av@z0)
cap=float(np.sum(np.diag(gram)/np.arange(1,M+1)))
rate=base['base_scalar_real']+cap+2*wv@z0-z0@Av@z0+sp@np.linalg.solve(Ap,sp)
eig=np.linalg.eigvalsh(gram)
solve={'physical_radius':.9,'full_moment_order':J,'Gram_order':M,
       'projected_gap_requested':.1,'solver_status':problem.status,
       'projected_gap':float(np.linalg.eigvalsh(Ap)[0]),'finite_rate':float(rate),
       'Gram_rank_above_1e-5':int(np.sum(eig>1e-5)),
       'Gram_eigenvalues':eig[::-1].tolist(),'G':gram.tolist()}
print(json.dumps({k:v for k,v in solve.items() if k not in ('G','Gram_eigenvalues')}),flush=True)

# Transport the leading discovery Gram direction by U_{-a}. This is only a
# comparison of finite candidates, not a transported pressure certificate.
discovery=json.loads((work/'one-nome-profile-covariance-discovery-50.json').read_text())
cases=[row for row in discovery['case'] if row['radius'] in (.5,.6,.8,.9)]
old48=json.loads((work/'one-nome-center-covariance-nystrom-48.json').read_text())
oldgram=json.loads((work/'one-nome-center-covariance-gram-48.json').read_text())
cases.append({'radius':.7,'center':[old48['center_real'],old48['center_imag']],
              'G':(np.array(oldgram['integer_matrix'])/oldgram['denominator']).tolist()})
transport=[]
directions=[]
for row in sorted(cases,key=lambda row:row['radius']):
    physical=complex(*row['center'])
    real_a=math.tanh(cmath.atanh(physical).real)
    parameter=-arb(real_a)
    U=np.zeros((96,M))
    for column in range(1,M+1):
        previous=parameter**column
        current=column*(1-parameter*parameter)*previous/parameter
        for k in range(1,97):
            U[k-1,column-1]=float((arb(k)/column).sqrt()*current)
            following=((column*(1-parameter*parameter)-k*(1+parameter*parameter))*current
                       -parameter*(k-1)*previous)/(parameter*(k+1))
            previous,current=current,following
    eig,vectors=np.linalg.eigh(np.array(row['G']))
    leading=vectors[:,-1]*math.sqrt(eig[-1])
    transported=U@leading
    if transported[0]<0:
        transported=-transported
    normalized=transported/np.linalg.norm(transported)
    directions.append(normalized)
    entry={'radius':row['radius'],'real_a':real_a,'leading_eigenvalue':float(eig[-1]),
           'energy_captured_96':float(transported@transported/eig[-1]),
           'energy_in_first_8':float(transported[:8]@transported[:8]/eig[-1]),
           'energy_in_first_mode':float(transported[0]**2/eig[-1]),
           'normalized_first_12':normalized[:12].tolist()}
    transport.append(entry)
    print('transport',row['radius'],entry['energy_in_first_mode'],entry['energy_in_first_8'],
          entry['energy_captured_96'],flush=True)
alignment=np.array(directions)@np.array(directions).T
result={'status':'Finite projected solve and numerical unitary Gram transport only; no full-mode or interval conclusion.',
        'projected_solve':solve,'transport':transport,'direction_alignment':alignment.tolist()}
Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2)+'\n')
