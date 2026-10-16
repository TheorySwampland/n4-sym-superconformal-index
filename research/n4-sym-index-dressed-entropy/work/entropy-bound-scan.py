"""Numerically optimize the rigorous, infinite Fock entropy majorant.

Run with ``uv run --with numpy --with scipy python <this-file>``.
Numerical quadrature and optimization here are not interval certified.
The scan uses known regular cores, not a numerical dressed-entropy optimizer.
"""
import json
import math
from pathlib import Path
import numpy as np
from scipy.optimize import minimize

PAIRS = [(0,1),(0,2),(1,2)]

def h_bf(beta, cutoff=32.):
    """Evaluate the series and its gradient after exact scalar-tail subtraction."""
    w=np.asarray(beta[:3]); t=beta[3]; z=sum(w)-t
    if min(*w,t,z)<=0:
        return np.inf, np.zeros(4)
    xx=np.exp(-w)
    h=-np.log1p(-xx).sum()
    grad=np.zeros(4); grad[:3]=-xx/(-np.expm1(-w))
    for i,j in PAIRS:
        a=xx[i]*xx[j]
        h+=np.log1p(a)
        grad[i]-=a/(1+a); grad[j]-=a/(1+a)
    m=np.arange(1, int(np.ceil(cutoff/min(t,z)))+1.)
    signs=2*(m%2)-1
    x=np.exp(-m[:,None]*w)
    p=np.exp(-m*t); q=np.exp(-m*z)
    op=-np.expm1(-m*t); oq=-np.expm1(-m*z)
    dinv=1/(op*oq); residual=dinv-1
    S=x.sum(axis=1)
    T=x[:,0]*x[:,1]+x[:,0]*x[:,2]+x[:,1]*x[:,2]
    ST=S+signs*T
    h+=np.sum((ST*residual+signs*(p/op+q/oq))/m)
    qpart=q*(ST*dinv/oq+signs/oq**2)
    for i in range(3):
        pair=x[:,i]*(S-x[:,i])
        grad[i]+=np.sum(-(x[:,i]+signs*pair)*residual-qpart)
    grad[3]=np.sum(ST*dinv*(q/oq-p/op)+signs*(-p/op**2+q/oq**2))
    return h,grad

def upper(alpha):
    """Minimize in a restricted chamber; returned value is not certified."""
    alpha=np.asarray(alpha)
    scale=(1+max(alpha))**(-1/3)
    b=np.array([1.]*3+[1.5])
    normalization=max(1.,scale*np.abs(alpha).sum())
    def objective(y):
        beta=scale*y
        h,g=h_bf(beta)
        return (h+np.dot(beta,alpha))/normalization,scale*(g+alpha)/normalization
    result=minimize(objective,b,jac=True,method='SLSQP',bounds=[(1e-7/scale,None)]*3+[(1e-3/scale,None)],
        constraints=[{'type':'ineq','fun':lambda z:sum(z[:3])-z[3]-1e-3/scale,
        'jac':lambda z:np.array([1.,1.,1.,-1.])}],
        options={'maxiter':150,'ftol':1e-10})
    return {'upper':float(result.fun)*normalization,'beta':(scale*result.x).tolist(),'success':bool(result.success),'message':result.message}

def core(q,e=0.):
    q=np.asarray(q); Q=q.sum(); K=q[0]*q[1]+q[0]*q[2]+q[1]*q[2]; T=np.prod(q); H=Q+.5
    disc=H*H+2*H*K-2*T+e*e
    if disc<0:return
    j=-H+math.sqrt(disc)
    A=K-j
    b=np.r_[q,j+e,j-e]
    if A<=0 or H<=0 or min(b[i]+b[k] for i in range(5) for k in range(i+1,5))<0:return
    alpha=np.r_[q+j-e,2*e]
    return b,alpha,2*math.pi*math.sqrt(A)

def compare(label,b,alpha,entropy):
    result=upper(alpha)
    result.update({'label':label,'core':np.asarray(b).tolist(),'alpha':np.asarray(alpha).tolist(),'entropy':entropy,'ratio':result['upper']/entropy})
    return result

def main():
    result=[]
    for s in [1.001,1.01,1.1,1.5,2,3,5,10,30,100]:
        q=(s*s-1)/4; B=2*q*s; a=s**3/2
        b=[q+s/2,q,q,q*(2*s-1),q*(2*s-1)]
        r=compare(f'plateau_s={s}',b,[a,B,B,0],2*math.pi*math.sqrt(q*(3*q+1-s)))
        result.append(r)
    rng=np.random.default_rng(8191)
    for k in range(100):
        q=10.**rng.uniform(-2,3,size=3)
        # Bias half toward anisotropy; feasible spin differences retained.
        if k%4==0:q[0]=-rng.uniform(0,.9)*min(q[1:])
        base=core(q)
        if base is None:continue
        e=rng.uniform(-.95,.95)*base[0][3] if k%2 else 0
        c=core(q,e)
        if c is None:continue
        r=compare(f'random_{k}',*c)
        result.append(r)
    output=Path(__file__).with_suffix('.json')
    with output.open('w') as f:json.dump(result,f,indent=2)
    print(json.dumps({'points':len(result),'solver_failures':sum(not r['success'] for r in result),
        'minimum_ratio_point':min(result,key=lambda r:r['ratio']),'output':str(output)},indent=2))

if __name__=='__main__':main()
