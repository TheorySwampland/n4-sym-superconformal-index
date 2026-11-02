"""Arbitrary-precision covariance and Gaussian Rényi-domain diagnostics.

Run with uv run --with mpmath python <file> --a .0625 --beta 4 --delta .25 --dps 140.
The Dirichlet wall lies one lattice spacing beyond the outermost retained site.
Numerical quadrature and eigensolutions are not interval-certified.
"""
import argparse,json,time
from pathlib import Path
import mpmath as mp


def diag(v):return mp.diag(list(v))
def sym(A):return (A+A.T)/2

def finite_cov(a, radius, inner, beta,mass=mp.mpf(1)):
    L=int(mp.nint(radius/a)); J=int(mp.nint(inner/a)); n=2*L+1
    sites=list(range(L-J+1,L+J+2)); modes=list(range(1,n+1))
    U=mp.matrix([[mp.sqrt(mp.mpf(2)/(n+1))*mp.sin(mp.pi*i*j/(n+1)) for j in modes] for i in sites])
    omega=[mp.sqrt((mass*a)**2+4*mp.sin(mp.pi*j/(2*(n+1)))**2) for j in modes]
    therm=[mp.coth(beta*w/(2*a)) for w in omega]
    return sym(U*diag([t/(2*w) for t,w in zip(therm,omega)])*U.T),sym(U*diag([t*w/2 for t,w in zip(therm,omega)])*U.T)

def infinite_cov(a,inner,beta,mass=mp.mpf(1)):
    J=int(mp.nint(inner/a)); n=2*J+1; mu=mass*a
    points=sorted(set([mp.mpf(0),mu/4,mu,4*mu,mp.mpf(1),mp.pi]))
    points=[p for p in points if 0<=p<=mp.pi]
    coeff=[]
    for k in range(n+1):
      def f(theta):
        w=mp.sqrt(mu**2+4*mp.sin(theta/2)**2)
        return mp.cos(k*theta)*mp.coth(beta*w/(2*a))/w/(2*mp.pi)
      coeff.append(mp.quad(f,points))
    pc=[(mu**2+2)*coeff[k]-coeff[abs(k-1)]-coeff[k+1] for k in range(n)]
    return mp.matrix([[coeff[abs(i-j)] for j in range(n)] for i in range(n)]),mp.matrix([[pc[abs(i-j)] for j in range(n)] for i in range(n)])

def williamson(X,P):
    ev,U=mp.eigsy(X); h=U*diag([mp.sqrt(v) for v in ev])*U.T; hi=U*diag([1/mp.sqrt(v) for v in ev])*U.T
    ev,Z=mp.eigsy(sym(h*P*h)); nu=[mp.sqrt(v) for v in ev]
    A=h*Z*diag([1/mp.sqrt(v) for v in nu]); Ai=diag([mp.sqrt(v) for v in nu])*Z.T*hi
    return nu,A,Ai,h

def power_cov(nu,A,Ai,p):
    nup=[mp.coth(p*mp.log((v+mp.mpf('.5'))/(v-mp.mpf('.5')))/2)/2 for v in nu]
    return A*diag(nup)*A.T,Ai.T*diag(nup)*Ai,nup

def logtr(nu,q):
    return -mp.fsum([mp.log((v+mp.mpf('.5'))**q-(v-mp.mpf('.5'))**q) for v in nu])

def solve(a,beta,delta,dps,threshold=False):
    mp.mp.dps=dps; a=mp.mpf(a); beta=mp.mpf(beta); delta=mp.mpf(delta); r=mp.mpf(1)
    start=time.time(); Xs,Ps=finite_cov(a,r+delta,r,beta); Xr,Pr=infinite_cov(a,r,beta)
    print('covariance_done',time.time()-start,flush=True)
    ns,As,Ais,hs=williamson(Xs,Ps); nr,Ar,Air,hr=williamson(Xr,Pr)
    hybrid=mp.eigsy(sym(4*hs*Pr*hs-mp.eye(len(ns))),eigvals_only=True)
    out=dict(a=str(a),beta=str(beta),delta=str(delta),n=len(ns),dps=dps,hybrid_min=mp.nstr(hybrid[0],30),purity_min_sigma=mp.nstr(ns[0]-mp.mpf('.5'),30),purity_min_rho=mp.nstr(nr[0]-mp.mpf('.5'),30),orders={})
    rawx=sym(Ais*Xr*Ais.T-diag(ns)); rawp=sym(As.T*Pr*As-diag(ns))
    for q in map(mp.mpf,['1.05','1.1','1.25','1.5','2']):
      gamma=(q-1)/q; nsg=[mp.coth(gamma*mp.log((v+mp.mpf('.5'))/(v-mp.mpf('.5')))/2)/2 for v in ns]
      W=diag([1/mp.sqrt(v-w) for v,w in zip(nsg,ns)])
      sx=mp.eigsy(sym(W*rawx*W),eigvals_only=True); sp=mp.eigsy(sym(W*rawp*W),eigvals_only=True)
      Xrq,Prq,nrq=power_cov(nr,Ar,Air,q); _,_,nsq=power_cov(ns,As,Ais,q); _,_,nse=power_cov(ns,As,Ais,q-1)
      wp=diag([1/mp.sqrt(v-w) for v,w in zip(nse,nsq)])
      Bx=sym(mp.eye(len(ns))-wp*(Ais*Xrq*Ais.T-diag(nsq))*wp)
      Bp=sym(mp.eye(len(ns))-wp*(As.T*Prq*As-diag(nsq))*wp)
      ex=mp.eigsy(Bx,eigvals_only=True); ep=mp.eigsy(Bp,eigvals_only=True)
      row=dict(sandwich_domain_max=mp.nstr(max(sx[-1],sp[-1]),25),sandwich_domain_trace_norm=mp.nstr(mp.fsum(abs(v) for v in sx)+mp.fsum(abs(v) for v in sp),25),petz_domain_min=mp.nstr(min(ex[0],ep[0]),25))
      if min(ex[0],ep[0])>0:
        logQ=logtr(nr,q)-logtr(ns,q)-mp.fsum(mp.log(v) for v in ex)/2-mp.fsum(mp.log(v) for v in ep)/2
        row['D_petz']=mp.nstr(logQ/(q-1),25)
      out['orders'][str(q)]=row
      print(str(q),row,flush=True)
    if threshold:
      lower=mp.mpf('1.25');upper=mp.mpf('1.5');bracket=[]
      for _ in range(13):
        q=(lower+upper)/2
        Xq,Pq,_=power_cov(nr,Ar,Air,q)
        _,_,nq=power_cov(ns,As,Ais,q)
        _,_,ne=power_cov(ns,As,Ais,q-1)
        W=diag([1/mp.sqrt(v-z) for v,z in zip(ne,nq)])
        ex=mp.eigsy(sym(mp.eye(len(ns))-W*(Ais*Xq*Ais.T-diag(nq))*W),eigvals_only=True)
        ep=mp.eigsy(sym(mp.eye(len(ns))-W*(As.T*Pq*As-diag(nq))*W),eigvals_only=True)
        value=min(ex[0],ep[0])
        bracket.append(dict(q=str(q),domain_min=mp.nstr(value,35)))
        if value>0:lower=q
        else:upper=q
      out['petz_threshold']=dict(lower=str(lower),upper=str(upper),iteration=bracket)
    out['elapsed']=time.time()-start
    print(json.dumps(out,indent=2),flush=True)
    path=Path(f'research/n4-sym-thermal-bounce-polynomial-bound/tmp/harmonic-region-mp-a{a}-b{beta}-d{delta}.json')
    path.parent.mkdir(parents=True,exist_ok=True)
    with path.open('w') as f:json.dump(out,f,indent=2)

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--a',default='.125');p.add_argument('--beta',default='4');p.add_argument('--delta',default='.25');p.add_argument('--dps',type=int,default=90);p.add_argument('--threshold',action='store_true');s=p.parse_args();solve(s.a,s.beta,s.delta,s.dps,s.threshold)
