"""Six-start N=8 diagnostic for the full symmetric physical density.

This imports the frozen ordered-density evaluator solely for its exact regular
source, then adds the reverse scalar factor. No global contour homology follows.
"""

import argparse
import importlib.util
import json
import math
from pathlib import Path
import numpy as np

ROOT=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location('ordered',ROOT/'finite-beta-hl-saddle.py')
ordered=importlib.util.module_from_spec(spec)
spec.loader.exec_module(ordered)

class PhysicalDensity(ordered.OrderedDensity):
    def reverse_pair(self,w):
        d=w[self.ii]-w[self.jj]
        y=np.exp(-d)
        force=-(-y/(1-y)+self.t*y/(1-self.t*y))
        hess=-y/(1-y)**2+self.t*y/(1-self.t*y)**2
        action=np.sum(np.log(1-y)-np.log(1-self.t*y))
        return force,hess,action
    def evaluate(self,w,lam=1.):
        f,h,a=super().evaluate(w,lam)
        pf,ph,pa=self.reverse_pair(w)
        np.add.at(f,self.ii,pf)
        np.add.at(f,self.jj,-pf)
        np.add.at(h,(self.ii,self.ii),ph)
        np.add.at(h,(self.jj,self.jj),ph)
        h[self.ii,self.jj]-=ph
        h[self.jj,self.ii]-=ph
        return f,h,a+pa
    def domain(self,w):
        out=super().domain(w)
        d=w[self.ii]-w[self.jj]
        x=np.exp(d)
        out['collision_factor_distance']=float(min(np.min(abs(1-x)),np.min(abs(1-1/x))))
        out['scalar_factor_distance']=float(min(np.min(abs(1-self.t*x)),np.min(abs(1-self.t/x))))
        out['radial_torus_homotopy_crossing_pairs']=int(np.sum(abs(d.real)>self.delta))
        return out
    def legal(self,w,tolerance=1e-9):
        d=self.domain(w)
        return d['source_margin']>tolerance and d['collision_factor_distance']>tolerance and d['scalar_factor_distance']>tolerance
    def direct_mode_force(self,w,modes):
        f,h=super().direct_mode_force(w,modes)
        pf,ph,_=self.reverse_pair(w)
        np.add.at(f,self.ii,pf);np.add.at(f,self.jj,-pf)
        np.add.at(h,(self.ii,self.ii),ph);np.add.at(h,(self.jj,self.jj),ph)
        h[self.ii,self.jj]-=ph;h[self.jj,self.ii]-=ph
        return f,h

def record(d,run):
    w=run['w'];w=w[np.argsort(w.real)]
    f,h,a=d.evaluate(w);hr=d.q.T@h@d.q
    angular=np.linalg.eigvalsh(-hr.real)
    rot=np.linalg.eigvalsh(hr.imag)
    norm=-math.lgamma(d.n+1)-(d.n-1)*np.log(abs(1-d.t))
    out={'n':d.n,'delta':d.delta,'status':run['status'],'w':[[z.real,z.imag] for z in w],
         'force':float(max(abs(f))),'action':[a.real,a.imag],'action_real_per_n2':a.real/d.n**2,
         'physical_normalization_real_per_n2':float(norm/d.n**2),
         'action_with_normalization_real_per_n2':float((a.real+norm)/d.n**2),
         'hessian_condition':float(np.linalg.cond(hr)),'hessian_min_singular':float(np.linalg.svd(hr,compute_uv=False)[-1]),
         'angular_eigenvalues':angular.tolist(),'rotation_45_decay_eigenvalues':rot.tolist(),
         'domain':d.domain(w),'source_tail':d.tail_bound(w),'history':run['history']}
    if run['status']=='converged':
        modes=int(np.ceil(48/d.domain(w)['source_margin']))
        fm,hm=d.direct_mode_force(w,modes)
        out['direct_check']={'modes':modes,'force_difference':float(max(abs(f-fm))),
                             'hessian_difference':float(np.max(abs(h-hm))),**d.tail_bound(w,modes)}
    return out

if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--output',type=Path,required=True)
    args=parser.parse_args()
    rows=json.loads((ROOT/'finite-beta-hl-saddle.json').read_text())
    seed=next(r for r in rows if r['n']==8 and r['delta']>0)
    w0=np.array([complex(*z) for z in seed['w']])
    d=PhysicalDensity(8,seed['delta'])
    starts=[(1.,0.),(.8,0.),(1.2,0.),(1.,.2),(1.,-.2),(.8,.4)]
    out=[]
    for scale,angle in starts:
        w=scale*np.exp(1j*angle)*w0
        run=ordered.newton(d,w,maxiter=80,tol=1e-10,constrained=True)
        r=record(d,run);r['start']={'scale':scale,'angle':angle};out.append(r)
        args.output.write_text(json.dumps(out,indent=2)+'\n')
        print(json.dumps({k:r[k] for k in ['n','status','force','action_real_per_n2','action_with_normalization_real_per_n2','domain','start']}),flush=True)
