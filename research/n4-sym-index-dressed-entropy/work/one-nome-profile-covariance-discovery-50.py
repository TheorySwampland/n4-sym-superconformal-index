"""Bounded coarse covariance discovery on the actual center profile.

Run: uv run --with python-flint --with numpy --with cvxpy python <this-file>.
Arb encloses the finite physical coefficient blocks. The subsequent SDP is
discovery only: no full-mode upper bound or radial cover is asserted.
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

ctx.prec=256
ORDER=24
P_CUTOFF=220
SOURCE_CUTOFF=100
GAP=0.1
RADII=("0.05","0.1","0.2","0.3","0.36","0.365","0.37","0.4","0.5","0.6","0.8","0.9")
theta=arb(13)/10
p=acb(-theta/17,-5*arb.pi()/102).exp()
q=p**50
xi=acb(0,(-theta).exp())
P,Q,X=abs(p),abs(q),abs(xi)
f1=(3*xi-3*xi**2-p-q+2*p*q)/((1-p)*(1-q))
psi0=-(1-f1).arg()/2
phi=(arb(2)/3).atan()
sqrt_k=[arb(k).sqrt() for k in range(1,ORDER+1)]
binomial=[[math.comb(k-1,n-1) if n<=k else 0 for n in range(1,ORDER+1)]
          for k in range(1,ORDER+1)]

def upper(value):
    return math.nextafter(float(value.upper()),math.inf)

def phase_at(r):
    original=(psi0.sin()*(1-r*r)/((1-r*r)**2
              +(2*r*psi0.sin()/(arb(49)/100))**2).sqrt()).asin()
    # The case list fixes the endpoint branch exactly; an Arb ball for a
    # decimal endpoint cannot prove a non-strict comparison with itself.
    if float(r.mid())<=0.36:
        return phi
    if float(r.mid())>=0.37:
        return original
    t=(r-arb('0.36'))/arb('0.01')
    left=(-1/t).exp()
    right=(-1/(1-t)).exp()
    blend=left/(left+right)
    return (1-blend)*phi+blend*original

def real_array(matrix):
    result=np.zeros((matrix.nrows(),matrix.ncols()))
    error=arb(0)
    for i in range(matrix.nrows()):
        for j in range(matrix.ncols()):
            value=matrix[i,j].real
            result[i,j]=float(value.mid())
            error += abs(value-arb(result[i,j]))**2
    return result,upper(error.sqrt())

def geometric_weighted_tail(z,n):
    assert z<1
    return z**(n+1)*((n+1)-n*z)/(1-z)**2

def coefficients(radius):
    r=arb(radius)
    phase=phase_at(r)
    c=acb(r*phase.cos(),r*phase.sin())
    cpower=[c**k for k in range(ORDER+1)]
    vector=acb_mat(ORDER,ORDER)
    linear_vector=[acb(0) for _ in range(ORDER+1)]
    scalar=(1-c*c).log()
    for factor_index in range(1,P_CUTOFF+1):
        a=p**factor_index
        d=c*(1-a)/(1-a*c*c)
        t=a*(1-c*c)**2/(1-a*c*c)**2
        powers=[(-d)**k for k in range(ORDER+1)]
        V=acb_mat([[sqrt_k[k-1]*binomial[k-1][n-1]*powers[k-n]
                   if n<=k else 0 for n in range(1,ORDER+1)]
                   for k in range(1,ORDER+1)])
        weighted=acb_mat([[V[l-1,n-1]*t**n/n for l in range(1,ORDER+1)]
                          for n in range(1,ORDER+1)])
        vector -= V*weighted
        for k in range(1,ORDER+1):
            linear_vector[k] -= (-1)**k*(d**k-cpower[k])/sqrt_k[k-1]
        scalar += (1-a*c*c).log()
    coeff=acb_mat(ORDER,SOURCE_CUTOFF)
    weighted=acb_mat(SOURCE_CUTOFF,ORDER)
    linear_weight=acb_mat(SOURCE_CUTOFF,1)
    for m in range(1,SOURCE_CUTOFF+1):
        gm=3*(xi**m-xi**(2*m))/((1-p**m)*(1-q**m))-q**m/(1-q**m)
        previous=c**m
        current=m*(1-c*c)*previous/c
        for k in range(1,ORDER+1):
            value=sqrt_k[k-1]*current
            coeff[k-1,m-1]=value
            weighted[m-1,k-1]=value*gm/m
            following=((m*(1-c*c)-k*(1+c*c))*current-c*(k-1)*previous)/(c*(k+1))
            previous,current=current,following
        linear_weight[m-1,0]=gm*c**m/m
        scalar += gm*c**(2*m)/m
    rem=coeff*weighted
    rem_linear=coeff*linear_weight
    H_full,matrix_input_error=real_array(vector+rem)
    tau=[]
    for k in range(2,ORDER+1):
        value=linear_vector[k]+rem_linear[k-1,0]+(-1)**k*cpower[k]/sqrt_k[k-1]
        tau.append(float(value.real.mid()))

    # These errors concern the finite physical block, not its omitted moment
    # space. That separate missing space is why this remains discovery.
    amax=P**(P_CUTOFF+1)
    omitted=P**(P_CUTOFF+1)/(1-P)
    db=r*(1+amax)/(1-amax*r*r)
    radius_per_a=abs(1-c*c)**2/((1-amax*r*r)**2*(1-db*db))
    outer=db+amax*radius_per_a*(1+db)
    vector_error=omitted*radius_per_a/(1-outer*outer)
    height=2*c.imag/(1-r*r)
    image_outer=(1+height*height).sqrt()+height
    E=abs(1-c*c)/(1-r*r)
    rem_error=(E/image_outer)**2*(
        3*(geometric_weighted_tail(X*image_outer**2,SOURCE_CUTOFF)
           +geometric_weighted_tail(X*X*image_outer**2,SOURCE_CUTOFF))
          /((1-P**(SOURCE_CUTOFF+1))*(1-Q**(SOURCE_CUTOFF+1)))
        +geometric_weighted_tail(Q*image_outer**2,SOURCE_CUTOFF)/(1-Q**(SOURCE_CUTOFF+1)))
    H=(H_full[1:,1:]+H_full[1:,1:].T)/2
    return H,np.array(tau),float(scalar.real.mid()),{
        'radius':float(r.mid()),'phase':float(phase.mid()),'height':float(height.mid()),
        'center':[float(c.real.mid()),float(c.imag.mid())],
        'finite_matrix_input_error':matrix_input_error,
        'finite_physical_operator_error':upper(vector_error+rem_error),
    }

H_parameter=cp.Parameter((ORDER-1,ORDER-1),symmetric=True)
tau_parameter=cp.Parameter(ORDER-1)
G=cp.Variable((ORDER,ORDER),symmetric=True)
z=cp.Variable()
q0=cp.sum(cp.multiply(1/np.arange(1,ORDER+1),cp.diag(G)))
eta=cp.hstack([math.sqrt(n)*sum(G[k-1,k+n-1]/math.sqrt(k*(k+n))
                             for k in range(1,ORDER-n+1))
                if n<ORDER else cp.Constant(0.0) for n in range(2,ORDER+1)])
A=np.eye(ORDER-1)-H_parameter+G[1:,1:]
source=tau_parameter+eta
block=cp.bmat([[A,cp.reshape(source,(ORDER-1,1),order='C')],
               [cp.reshape(source,(1,ORDER-1),order='C'),cp.reshape(z,(1,1),order='C')]])
problem=cp.Problem(cp.Minimize(q0+z),[G>>0,A>>GAP*np.eye(ORDER-1),block>>0])
rows=[]
for radius in RADII:
    H,tau,scalar,metadata=coefficients(radius)
    H_parameter.value=H
    tau_parameter.value=tau
    problem.solve(solver='CLARABEL',max_iter=120,tol_gap_abs=2e-9,tol_feas=2e-9,
                  tol_gap_rel=2e-9,warm_start=False)
    assert G.value is not None
    gram=(G.value+G.value.T)/2
    eig,vectors=np.linalg.eigh(gram)
    eta_value=np.array([math.sqrt(n)*sum(gram[k-1,k+n-1]/math.sqrt(k*(k+n))
                       for k in range(1,ORDER-n+1)) for n in range(2,ORDER+1)])
    av=np.eye(ORDER-1)-H+gram[1:,1:]
    sv=tau+eta_value
    cap=float(np.sum(np.diag(gram)/np.arange(1,ORDER+1)))
    quadratic=float(sv@np.linalg.solve(av,sv))
    lead=vectors[:,-1]*math.sqrt(max(0,float(eig[-1])))
    if lead[np.argmax(np.abs(lead))]<0:
        lead=-lead
    row={**metadata,'solver_status':problem.status,'scalar_real':scalar,
         'finite_H_top':float(np.linalg.eigvalsh(H)[-1]),
         'finite_A_gap':float(np.linalg.eigvalsh(av)[0]),'covariance_constant':cap,
         'finite_quadratic':quadratic,'finite_covariance_rate':scalar+cap+quadratic,
         'Gram_eigenvalues':eig[::-1].tolist(),
         'Gram_rank_above_1e-5':int(np.sum(eig>1e-5)),
         'Gram_leading_vector':lead.tolist(),'G':gram.tolist(),'H':H.tolist(),'tau':tau.tolist()}
    rows.append(row)
    Path(__file__).with_suffix('.json').write_text(json.dumps({
        'status':'In-progress finite discovery; no full-mode or interval certificate.',
        'case':rows},indent=2)+'\n')
    print(json.dumps({k:row[k] for k in ('radius','height','finite_H_top','finite_A_gap',
          'finite_covariance_rate','Gram_rank_above_1e-5','solver_status')}),flush=True)
result={'status':'Bounded finite-dimensional discovery on the actual profile; no full-mode pressure upper bound or interval cover.',
        'precision_bits':ctx.prec,'centered_mode_order':ORDER,'p_cutoff':P_CUTOFF,
        'remaining_source_cutoff':SOURCE_CUTOFF,'minimum_gap_requested':GAP,'case':rows}
Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2)+'\n')
