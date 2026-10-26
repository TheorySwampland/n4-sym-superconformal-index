"""Two finite diagnostic solves with a smaller Gaussian gap; no certificate."""
import json
import math
import os
from pathlib import Path

for key in ("OPENBLAS_NUM_THREADS","OMP_NUM_THREADS","VECLIB_MAXIMUM_THREADS",
            "MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"):
    os.environ[key]="1"
import cvxpy as cp
import numpy as np

work=Path(__file__).parent
discovery=json.loads((work/'one-nome-profile-covariance-discovery-50.json').read_text())
rows=[]
for old in discovery['case']:
    if old['radius'] not in (0.8,0.9):
        continue
    H=np.array(old['H'])
    tau=np.array(old['tau'])
    order=H.shape[0]+1
    G=cp.Variable((order,order),symmetric=True)
    z=cp.Variable()
    q0=cp.sum(cp.multiply(1/np.arange(1,order+1),cp.diag(G)))
    eta=cp.hstack([math.sqrt(n)*sum(G[k-1,k+n-1]/math.sqrt(k*(k+n))
                                  for k in range(1,order-n+1))
                    if n<order else cp.Constant(0.0) for n in range(2,order+1)])
    A=np.eye(order-1)-H+G[1:,1:]
    source=tau+eta
    block=cp.bmat([[A,cp.reshape(source,(order-1,1),order='C')],
                  [cp.reshape(source,(1,order-1),order='C'),cp.reshape(z,(1,1),order='C')]])
    problem=cp.Problem(cp.Minimize(q0+z),[G>>0,A>>.001*np.eye(order-1),block>>0])
    problem.solve(solver='CLARABEL',max_iter=150,tol_gap_abs=2e-9,tol_feas=2e-9,tol_gap_rel=2e-9)
    assert G.value is not None
    gram=(G.value+G.value.T)/2
    av=np.eye(order-1)-H+gram[1:,1:]
    ev=np.array([math.sqrt(n)*sum(gram[k-1,k+n-1]/math.sqrt(k*(k+n))
                                for k in range(1,order-n+1)) for n in range(2,order+1)])
    sv=tau+ev
    cap=float(np.sum(np.diag(gram)/np.arange(1,order+1)))
    quadratic=float(sv@np.linalg.solve(av,sv))
    eig=np.linalg.eigvalsh(gram)
    row={'radius':old['radius'],'gap_requested':.001,'solver_status':problem.status,
         'finite_A_gap':float(np.linalg.eigvalsh(av)[0]),'covariance_constant':cap,
         'finite_quadratic':quadratic,'finite_rate':old['scalar_real']+cap+quadratic,
         'Gram_rank_above_1e-5':int(np.sum(eig>1e-5)),
         'Gram_eigenvalues':eig[::-1].tolist(),'G':gram.tolist()}
    rows.append(row)
    print(json.dumps({k:v for k,v in row.items() if k not in ('G','Gram_eigenvalues')}),flush=True)
Path(__file__).with_suffix('.json').write_text(json.dumps({
    'status':'Finite diagnostic only; omitted moments and interval errors are not enclosed.',
    'case':rows},indent=2)+'\n')
