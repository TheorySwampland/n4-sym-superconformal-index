#!/usr/bin/env python3
"""Full-kernel coherent one-cut endpoint diagnostic, not a cycle certificate.

Resource plan: one BLAS thread, at most 32 even modes and 192 quadrature nodes,
source cutoff 256 and nome-product cutoff 500; working arrays below 200 MB.
"""
import os
os.environ['OPENBLAS_NUM_THREADS']='1'
os.environ['OMP_NUM_THREADS']='1'
os.environ['MKL_NUM_THREADS']='1'
import argparse
import json
import math
import resource
import time
from pathlib import Path
import numpy as np
from scipy.optimize import root


def pair(z):return [float(np.real(z)),float(np.imag(z))]


def regular_cot(z):
    z=np.asarray(z,dtype=complex);small=np.abs(z)<1e-3;out=np.empty_like(z)
    out[small]=-z[small]/6-z[small]**3/360-z[small]**5/15120-z[small]**7/604800
    out[~small]=1/np.tan(z[~small]/2)-2/z[~small]
    return out


def stieltjes(z,degree):
    z=np.asarray(z,dtype=complex);root=np.sqrt(z*z-1);w=z-root
    w=np.where(abs(w)<=1,w,z+root)
    return w[:,None]**degree[None,:]


class CoherentKernel:
    def __init__(self, source_cutoff=256, product_cutoff=500):
        self.p=np.exp(-3.9/51-5j*np.pi/102)
        self.t=.8*np.exp(-1j*np.pi/32)
        self.m=np.arange(1,source_cutoff+1)
        self.alpha=1/np.abs(1-self.p**self.m)
        self.activity=self.alpha*self.t**self.m
        self.q=self.p**np.arange(1,product_cutoff+1)
        self.B=np.sum(self.m*self.activity)
        self.D=np.sum(self.q/(1-self.q)**2)
        self.r1=-1/6+2*self.D
        self.g=self.B-self.D+1/12

    def source(self,z):
        flat=np.asarray(z,dtype=complex).ravel()
        return (np.sin(flat[:,None]*self.m)@self.activity).reshape(np.shape(z))

    def potential(self,z):
        flat=np.asarray(z,dtype=complex).ravel()
        return (2*np.cos(flat[:,None]*self.m)@(self.activity/self.m)).reshape(np.shape(z))

    def regular(self,z):
        z=np.asarray(z,dtype=complex)
        out=regular_cot(z)
        e=np.exp(1j*z);inv=1/e;sine=np.sin(z)
        for start in range(0,len(self.q),32):
            q=self.q[start:start+32].reshape((-1,)+(1,)*z.ndim)
            out+=np.sum(2*q*sine/((1-q*e)*(1-q*inv)),axis=0)
        return out

    def cleared_cubic(self,z,clear=4):
        z=np.asarray(z,dtype=complex);out=regular_cot(z)-self.r1*z
        step=5*np.pi/102-1j*3.9/51
        for ell in range(1,clear+1):
            pole=ell*step
            out+=.5*regular_cot(z-pole)+.5*regular_cot(z+pole)
        e=np.exp(1j*z);inv=1/e;sine=np.sin(z)
        for start in range(clear,len(self.q),32):
            q=self.q[start:start+32].reshape((-1,)+(1,)*z.ndim)
            out+=np.sum(2*q*sine/((1-q*e)*(1-q*inv)),axis=0)
        poles=[sign*ell*step for ell in range(1,clear+1) for sign in [-1,1]]
        return out,poles

    def vector_log(self,z):
        z=np.asarray(z,dtype=complex)
        e=np.exp(1j*z);inv=1/e;out=np.zeros_like(z)
        for start in range(0,len(self.q),32):
            q=self.q[start:start+32].reshape((-1,)+(1,)*z.ndim)
            out+=.5*np.sum(np.log1p(-q*e)+np.log1p(-q*inv),axis=0)
        return out

    def tail_bounds(self,height):
        P=abs(self.p);L=len(self.q);M=len(self.m);r=abs(self.t)*np.exp(height/2)
        pair_tail=2*np.cosh(height)*P**(L+1)/((1-P)*(1-P**(L+1)*np.exp(height))**2)
        source_tail=r**(M+1)/((1-r)*(1-P**(M+1))) if r<1 else np.inf
        return {'pair_force_tail':float(pair_tail),'source_force_tail':float(source_tail)}


class OneCut:
    def __init__(self,kernel,size=24,count=96,clear_poles=4):
        self.kernel=kernel;self.size=size;self.count=count
        self.clear_poles=clear_poles
        self.j=2*np.arange(size)
        self.n=self.j+1
        ax=(np.arange(count)+.5)*np.pi/count
        ay=np.arange(1,count+1)*np.pi/(count+1)
        self.x=np.cos(ax);self.y=np.cos(ay)
        self.C=2/count*np.cos(self.n[:,None]*ax)
        self.weighted_basis=(2/(count+1)*np.sin(ay)**2)[None,:]*np.sin((self.j[:,None]+1)*ay)/np.sin(ay)

    def state(self,a,homotopy=1.):
        delta=a*(self.x[:,None]-self.y[None,:])
        R3,poles=self.kernel.cleared_cubic(delta,self.clear_poles)
        integrated=R3@self.weighted_basis.T
        for pole in poles:
            integrated+=(2/a)*stieltjes(self.x-pole/a,self.n)
        K=self.C@integrated
        argument=a*self.x
        source=2*self.kernel.g*argument+2*homotopy*(self.kernel.source(argument)-self.kernel.B*argument)
        s=self.C@source
        T=np.eye(self.size,dtype=complex)+homotopy*a*K/4
        h=np.r_[1+0j,np.linalg.solve(T[1:,1:],a*s[1:]/4-T[1:,0])]
        endpoint=T[0]@h-a*s[0]/4
        return endpoint,h,float(np.linalg.cond(T[1:,1:])),float(np.linalg.norm(homotopy*a*K/4,np.inf))

    def endpoint(self,initial,homotopy):
        def fun(v):
            a=complex(*v)
            if abs(a)>1 or abs(a.imag)>.2:
                return [100*a.real,100*a.imag]
            value=self.state(a,homotopy)[0]
            return [value.real,value.imag]
        answer=root(fun,[initial.real,initial.imag],tol=1e-10,options={'maxfev':65})
        a=complex(*answer.x);value,h,condition,norm=self.state(a,homotopy)
        return a,h,{'success':bool(answer.success),'message':str(answer.message),'endpoint_residual':float(abs(value)),
                   'linear_condition':condition,'unpreconditioned_pair_operator_inf_norm':norm,'function_evaluations':int(answer.nfev)}

    def residual(self,a,h,count=192,homotopy=1.):
        ax=(np.arange(151)+.237)*np.pi/151;x=np.cos(ax)
        ay=np.arange(1,count+1)*np.pi/(count+1);y=np.cos(ay)
        basis=np.sin((self.j[:,None]+1)*ay)/np.sin(ay)
        weights=2/(count+1)*np.sin(ay)**2*(h@basis)
        delta=a*(x[:,None]-y[None,:])
        cauchy=4/a*(h@np.cos((self.j[:,None]+1)*ax))
        regular,poles=self.kernel.cleared_cubic(delta,self.clear_poles)
        convolution=regular@weights
        for pole in poles:
            convolution+=(2/a)*stieltjes(x-pole/a,self.n)@h
        rhs=2*self.kernel.g*a*x+2*homotopy*(self.kernel.source(a*x)-self.kernel.B*a*x)-homotopy*convolution
        return float(np.max(np.abs(cauchy-rhs))),float(np.max(np.abs(cauchy-rhs))/max(1,np.max(np.abs(rhs))))


def density_factor(psi,h):
    j=2*np.arange(len(h))
    return np.sum(h*np.sin((j+1)*psi)/np.sin(psi))


def cdf(psi,h):
    j=2*np.arange(1,len(h))
    return 1-psi/np.pi+np.sin(2*psi)/(2*np.pi)+np.sum(h[1:]*(-np.sin(j*psi)/j+np.sin((j+2)*psi)/(j+2)))/np.pi


def curve_points(a,h,x):
    out=[];derivative=[];errors=[]
    for xx in x:
        target=1-np.arccos(xx)/np.pi+np.sin(2*np.arccos(xx))/(2*np.pi)
        psi=complex(np.arccos(xx))
        for iteration in range(60):
            value=cdf(psi,h)-target
            slope=-2/np.pi*np.sin(psi)**2*density_factor(psi,h)
            step=value/slope
            if abs(step)>.15:step*=.15/abs(step)
            psi-=step
            if abs(step)<2e-14:break
        error=abs(cdf(psi,h)-target)
        if error>1e-10:raise ValueError(f'CDF inversion residual {error}')
        s=np.cos(psi);H=density_factor(psi,h)
        out.append(a*s);derivative.append(a*np.sqrt(1-xx*xx)/(np.sin(psi)*H));errors.append(error)
    return np.asarray(out),np.asarray(derivative),max(errors)


def diagnose(kernel,a,h,count=96):
    theta=np.arange(1,count+1)*np.pi/(count+1);x=np.cos(theta);weight=2/(count+1)*np.sin(theta)**2
    curve,derivative,cdf_error=curve_points(a,h,x)
    delta=curve[:,None]-curve[None,:];reference=x[:,None]-x[None,:]
    ratio=np.empty_like(delta);off=~np.eye(count,dtype=bool)
    ratio[off]=delta[off]/reference[off];np.fill_diagonal(ratio,derivative)
    sine=np.ones_like(delta);sine[off]=2*np.sin(delta[off]/2)/delta[off]
    regular_log=np.log(ratio)+np.log(sine)+kernel.vector_log(delta)
    action=weight@kernel.potential(curve)+weight@regular_log@weight-np.log(2)-.25
    nearest=[]
    step=5*np.pi/102-1j*3.9/51
    for ell in range(1,7):
        pole=ell*step
        nearest.append({'ell':ell,'pole':pair(pole),'sampled_pair_distance':float(np.min(abs(delta-pole)))})
    height=float(np.ptp(curve.imag));singleheight=float(np.max(abs(curve.imag)))
    return {'cdf_residual':float(cdf_error),'action':pair(action),'real_action':float(action.real),
            'curve':list(map(pair,curve)),'minimum_transport_derivative_modulus':float(np.min(abs(derivative))),
            'maximum_transport_derivative_modulus':float(np.max(abs(derivative))),
            'imaginary_span':height,'maximum_imaginary_height':singleheight,
            'source_series_ratio':float(abs(kernel.t)*np.exp(singleheight)),
            'nearest_vector_divisor':nearest,'tail_bound':kernel.tail_bounds(height)}


if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--output',type=Path,default=Path(__file__).with_suffix('.json'))
    parser.add_argument('--size',type=int,default=24);parser.add_argument('--count',type=int,default=96)
    parser.add_argument('--clear-poles',type=int,default=4)
    args=parser.parse_args();started=time.monotonic();kernel=CoherentKernel();model=OneCut(kernel,args.size,args.count,args.clear_poles)
    a=np.sqrt(2/kernel.g)
    if a.real<0:a=-a
    result={'status':'Continuum floating-point diagnostic; no contour participation or interval certificate.',
            'p':pair(kernel.p),'t':pair(kernel.t),'quadratic_seed_g':pair(kernel.g),'gaussian_endpoint':pair(a),
            'source_cutoff':len(kernel.m),'nome_product_cutoff':len(kernel.q),'cleared_pole_pair_count':args.clear_poles,'stages':[]}
    for homotopy in np.linspace(0,1,11):
        a,h,details=model.endpoint(a,float(homotopy))
        record={'homotopy':float(homotopy),'endpoint':pair(a),'coefficient':list(map(pair,h)),**details}
        result['stages'].append(record);args.output.write_text(json.dumps(result,indent=2)+'\n')
        print(json.dumps({key:value for key,value in record.items() if key!='coefficient'}),flush=True)
        if not details['success'] or details['endpoint_residual']>1e-7:break
    if result['stages'][-1]['homotopy']==1 and result['stages'][-1]['endpoint_residual']<1e-7:
        absolute,relative=model.residual(a,h)
        result['independent_force_residual']={'absolute':absolute,'relative':relative}
        try:result['positive_mass_geometry']=diagnose(kernel,a,h)
        except Exception as error:result['geometry_failure']=str(error)
    result['elapsed_seconds']=time.monotonic()-started
    result['max_rss_bytes_macos']=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    args.output.write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({key:result[key] for key in ['elapsed_seconds','max_rss_bytes_macos']}),flush=True)
