"""Explore the Haar-retaining chiral bound; no interval certificate is claimed.

Run with ``uv run --with numpy --with scipy python <this-file>``.
"""
import importlib.util
import json
import math
from pathlib import Path
import numpy as np
from scipy.optimize import minimize
spec=importlib.util.spec_from_file_location('eb',Path(__file__).with_name('entropy-bound-scan.py'))
eb=importlib.util.module_from_spec(spec);spec.loader.exec_module(eb)
def fv(t):
 n=np.arange(1, max(2, int(math.ceil(40/t)))+1.)
 x=np.exp(-t*n)
 return np.log1p(x).sum(), -(n*x/(1+x)).sum()
def hc(beta):
 h,g=eb.h_bf(beta)
 if not np.isfinite(h):return h,g
 t=beta[3];z=sum(beta[:3])-t
 ht,dt=fv(t); hz,dz=fv(z)
 g[:3]-=dz;g[3]+=-dt+dz
 return h-ht-hz,g
def upper(alpha):
 alpha=np.asarray(alpha);scale=(1+max(alpha))**(-1/3);b=np.array([1.]*3+[1.5])
 normalization=max(1.,scale*np.abs(alpha).sum())
 def fun(y):
  h,g=hc(scale*y);return (h+np.dot(scale*y,alpha))/normalization,scale*(g+alpha)/normalization
 r=minimize(fun,b,jac=True,method='SLSQP',bounds=[(1e-8/scale,None)]*3+[(1e-4/scale,None)], constraints=[{'type':'ineq','fun':lambda y:sum(y[:3])-y[3]-1e-4/scale,'jac':lambda y:np.array([1.,1.,1.,-1.])}],options={'maxiter':150,'ftol':1e-10})
 return r.fun*normalization,r.x*scale,r.success
def main():
 result=[]
 for a,v in [(4/9,8/9),(4/9,10),(1,0),(10,0),(100,0)]:
  if v==0:
   roots=np.roots([1,-1,0,-2*a]);r=float(roots[np.isreal(roots)].real.max());s=math.pi/2*(r-1)**1.5*math.sqrt(3*r+1)
  else:s=math.pi*math.sqrt(7)/6
  value,beta,ok=upper([a,a,a,v])
  result.append({'label':'exact_plateau' if v else 'equal_core','alpha':[a,a,a,v],'entropy':s,'upper':float(value),'ratio':float(value/s),'beta':beta.tolist(),'success':bool(ok)})
 rng=np.random.default_rng(3030)
 for k in range(320):
  q=10.**rng.uniform(-2,3,size=3)
  if k%3==0:q[0]=-rng.uniform(.01,.95)*min(q[1:])
  K=q[0]*q[1]+q[0]*q[2]+q[1]*q[2];T=np.prod(q)
  if K<=0 or K*K+2*T<=0:continue
  e=rng.uniform(-.999,.999)*math.sqrt(K*K+2*T)
  c=eb.core(q,e)
  if c is None:continue
  b,alpha,s=c;value,beta,ok=upper(alpha)
  row={'label':f'random_{k}','core':b.tolist(),'alpha':alpha.tolist(),'entropy':float(s),'upper':float(value),'ratio':float(value/s),'beta':beta.tolist(),'success':bool(ok)}
  result.append(row)
  if row['ratio']==min(x['ratio'] for x in result):print('best',json.dumps(row),flush=True)
 output=Path(__file__).with_suffix('.json')
 output.write_text(json.dumps(result,indent=2)+'\n')
 print(json.dumps({'count':len(result),'solver_failures':sum(not r['success'] for r in result),'negative_electric_count':sum('core' in r and min(r['core'][:3])<0 for r in result),'negative_spin_count':sum('core' in r and min(r['core'][3:])<0 for r in result),'best':min(result,key=lambda r:r['ratio']),'output':str(output)},indent=2))

if __name__=='__main__':main()
