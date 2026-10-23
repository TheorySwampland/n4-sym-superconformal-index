#!/usr/bin/env python3
"""Bounded inverse-CDF diagnostic with exact finite pole subtraction.

The analytic remainder bound is rigorous; ODE trajectories are exploratory
floating-point output, not interval existence or dominance certificates.
"""
import os
os.environ['OPENBLAS_NUM_THREADS']='1'
os.environ['OMP_NUM_THREADS']='1'
os.environ['MKL_NUM_THREADS']='1'
import json
import resource
import time
from pathlib import Path
import mpmath as mp
import numpy as np
from scipy.integrate import solve_ivp


def pair(z):
    return [float(np.real(z)), float(np.imag(z))]


class ContinuedCDF:
    def __init__(self, depth=6, cutoff=256):
        mp.mp.dps=100
        p=mp.exp(-mp.mpf(39)/510-5j*mp.pi/102)
        t=mp.mpf(4)/5*mp.exp(-1j*mp.pi/32)
        beta=[mp.binomial(2*k,k)/mp.mpf(4)**k for k in range(depth+1)]
        delta=[mp.mpf(1)]+[beta[k]-beta[k-1] for k in range(1,depth+1)]
        atom=[(p**a*mp.conj(p)**b,delta[a]*beta[b])
              for a in range(depth+1) for b in range(depth+1-a)]
        remainder=[]
        for m in range(1,cutoff+1):
            omega=(1-p**m)/abs(1-p**m)
            remainder.append(complex(omega-sum(w*z**m for z,w in atom)))
        self.p=complex(p);self.t=complex(t);self.depth=depth;self.cutoff=cutoff
        self.zeta=np.array([complex(z) for z,w in atom])
        self.weight=np.array([float(w) for z,w in atom])
        self.coef=np.array([0j]+remainder)

    def f(self,z):
        z=np.asarray(z,dtype=complex)
        v=z[...,None]*self.zeta
        return np.sum(self.weight*v/(1-v),axis=-1)+np.polynomial.polynomial.polyval(z,self.coef)

    def H(self,u):
        return 1+self.f(self.t*u)+self.f(self.t/u)

    def bound(self,u):
        radius=abs(self.p)**(self.depth+1)*abs(self.t)*max(abs(u),1/abs(u))
        if radius>=1:return float('inf')
        return 4*radius**(self.cutoff+1)/((1-abs(self.p)**(self.cutoff+1))*(1-radius))

    def log_T_path(self,u):
        u=np.asarray(u)
        value=np.log(abs(u))+1j*np.unwrap(np.angle(u))
        for inverse,sign in [(False,1),(True,-1)]:
            z=self.t/u if inverse else self.t*u
            factors=1-z[:,None]*self.zeta
            logs=np.log(abs(factors))+1j*np.unwrap(np.angle(factors),axis=0)
            poly=np.polynomial.polynomial.polyval(z,self.coef/np.maximum(1,np.arange(len(self.coef))))
            value+=sign*(-logs@self.weight+poly)
        return value-value[0]


def run():
    started=time.monotonic();kernel=ContinuedCDF()
    def rhs(s,u):return 1j*u/kernel.H(u)
    def critical(s,u):return abs(kernel.H(u[0]))-.002
    def boundary(s,u):return min(abs(u[0])-.52,1.92-abs(u[0]))
    critical.terminal=True;boundary.terminal=True
    solution=solve_ivp(rhs,(0,2*np.pi),[1+0j],method='DOP853',rtol=2e-11,atol=2e-12,
                       max_step=.015,events=(critical,boundary),dense_output=True)
    s=np.linspace(0,solution.t[-1],1001)
    u=solution.sol(s)[0]
    log_t=kernel.log_T_path(u)
    data={'scope':'floating-point inverse-CDF continuation; no interval ODE or equilibrium dominance certificate',
          'depth':kernel.depth,'cutoff':kernel.cutoff,'threads':1,
          'success':bool(solution.success),'status':int(solution.status),'message':solution.message,
          'terminal_parameter':float(solution.t[-1]),'terminal_point':pair(u[-1]),
          'critical_events':solution.t_events[0].tolist(),'boundary_events':solution.t_events[1].tolist(),
          'minimum_H_modulus':float(min(abs(kernel.H(u)))),
          'minimum_U_modulus':float(min(abs(u))),'maximum_U_modulus':float(max(abs(u))),
          'maximum_complete_H_tail_bound':float(max(kernel.bound(z) for z in u)),
          'maximum_CDF_residual':float(max(abs(log_t-1j*s))),
          'halfway_point':pair(solution.sol(np.pi)[0]) if solution.t[-1]>=np.pi else None,
          'sample':[{'s':float(si),'U':pair(ui),'H':pair(hi)} for si,ui,hi in zip(s[::10],u[::10],kernel.H(u[::10]))],
          'elapsed_seconds':time.monotonic()-started,
          'max_rss_bytes_macos':resource.getrusage(resource.RUSAGE_SELF).ru_maxrss}
    Path(__file__).with_suffix('.json').write_text(json.dumps(data,indent=2,allow_nan=False)+'\n')
    print(json.dumps({k:v for k,v in data.items() if k!='sample'},indent=2))


if __name__=='__main__':run()
