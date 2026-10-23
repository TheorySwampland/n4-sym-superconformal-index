#!/usr/bin/env python3
"""Rouche disk-chain certificate for nonclosure of the neutral CDF germ.

Floating-point integration proposes centers only. Arb validates every root
disk, every connecting phase interval, all logarithm branches, and the
complete infinite-mode remainder independently of the ODE error estimate.
"""
import os
os.environ['OPENBLAS_NUM_THREADS']='1'
os.environ['OMP_NUM_THREADS']='1'
os.environ['MKL_NUM_THREADS']='1'
import importlib.util
import json
import math
import resource
import time
from pathlib import Path
import numpy as np
from scipy.integrate import solve_ivp
from flint import arb, acb, ctx


def point(z):
    return acb(arb(repr(float(np.real(z)))),arb(repr(float(np.imag(z)))))


def poly(z,coef):
    value=acb(0)
    for c in reversed(coef):value=value*z+c
    return value


def certify(steps=1024):
    started=time.monotonic();ctx.prec=192;ctx.threads=1
    source=Path(__file__).with_name('whittaker-cdf-inverse-36.py')
    spec=importlib.util.spec_from_file_location('cdf_diagnostic',source)
    module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
    diagnostic=module.ContinuedCDF()
    result=solve_ivp(lambda s,u:1j*u/diagnostic.H(u),(0,2*np.pi),[1+0j],method='DOP853',
                     rtol=2e-12,atol=2e-13,max_step=.01,dense_output=True)
    assert result.success
    samples=result.sol(np.linspace(0,2*np.pi,2*steps+1))[0]
    center=[point(z) for z in samples]
    radius=arb('0.0015');small=arb('0.00000001')
    level_radius=arb('0.001');robust_node_radius=arb('0.00075')
    p=acb(-arb(39)/510,-5*arb.pi()/102).exp()
    t=arb(4)/5*acb(0,-arb.pi()/32).exp();q=abs(p)
    depth=6;cutoff=256
    beta=[arb(math.comb(2*k,k))/4**k for k in range(depth+1)]
    delta=[arb(1)]+[beta[k]-beta[k-1] for k in range(1,depth+1)]
    atom=[(p**a*p.conjugate()**b,delta[a]*beta[b])
          for a in range(depth+1) for b in range(depth+1-a)]
    pole=[t*z for z,w in atom];weight=[w for z,w in atom]
    coef=[acb(0)]
    for m in range(1,cutoff+1):
        pm=p**m
        coef.append((1-pm)/abs(1-pm)-sum((w*z**m for z,w in atom),acb(0)))
    logcoef=[acb(0)]+[coef[m]/m for m in range(1,cutoff+1)]

    # A fixed branch cut for each logarithm avoids the entire disk chain.
    rotations=[]
    for inv in (False,True):
        z=diagnostic.t/samples if inv else diagnostic.t*samples
        factors=1-z[:,None]*diagnostic.zeta
        angles=np.unwrap(np.angle(factors),axis=0)
        middle=(angles.min(axis=0)+angles.max(axis=0))/2
        rotations.append([acb(0,-arb(repr(float(v)))).exp() for v in middle])
    constants=[[((1-a)*rotation).log() for a,rotation in zip(pole,rot)] for rot in rotations]

    minimum_pole_outer=[arb('1e10') for a in pole]
    minimum_pole_inner=[arb('1e10') for a in pole]
    umin=arb('1e10');umax=arb(0);branch_margin=arb('1e10');u_log_margin=arb('1e10')
    for c in center:
        assert (c.real-radius).lower()>0
        if (c.real-radius).lower()<u_log_margin.lower():u_log_margin=c.real-radius
        lo=abs(c)-radius;hi=abs(c)+radius
        if lo.lower()<umin.lower():umin=lo
        if hi.upper()>umax.upper():umax=hi
        for j,a in enumerate(pole):
            d=abs(1-a*c)-abs(a)*radius
            e=abs(c-a)-radius
            if d.lower()<minimum_pole_outer[j].lower():minimum_pole_outer[j]=d
            if e.lower()<minimum_pole_inner[j].lower():minimum_pole_inner[j]=e
            for inv in (False,True):
                v=(1-a/c if inv else 1-a*c)*rotations[int(inv)][j]
                uncertainty=abs(a)*radius/(abs(c)*(abs(c)-radius)) if inv else abs(a)*radius
                real_clearance=v.real-uncertainty
                imag_clearance=abs(v.imag)-uncertainty
                margin=real_clearance if real_clearance.lower()>imag_clearance.lower() else imag_clearance
                assert margin.lower()>0,('log branch',j,inv)
                if margin.lower()<branch_margin.lower():branch_margin=margin
    assert umin.lower()>0
    assert all(d.lower()>0 for d in minimum_pole_outer+minimum_pole_inner)

    Hbound=arb(1);Hpbound=arb(0)
    for a,w,d,e in zip(pole,weight,minimum_pole_outer,minimum_pole_inner):
        Hbound+=abs(w)*(abs(a)*umax/d+abs(a)/e)
        Hpbound+=abs(w)*(abs(a)/d**2+abs(a)/e**2)
    for m in range(1,cutoff+1):
        v=abs(coef[m])*abs(t)**m
        Hbound+=v*(umax**m+umin**(-m))
        Hpbound+=m*v*(umax**(m-1)+umin**(-m-1))
    radial=umax if umax.upper()>(1/umin).upper() else 1/umin
    ratio=q**(depth+1)*abs(t)*radial
    assert ratio.upper()<1
    Htail=4*ratio**(cutoff+1)/((1-q**(cutoff+1))*(1-ratio))
    Ftail=Htail/(cutoff+1)
    Hptail=4*ratio**(cutoff+1)*((cutoff+1)-cutoff*ratio)/(
        umin*(1-q**(cutoff+1))*(1-ratio)**2)
    second=(Hpbound+Hptail)/umin+(Hbound+Htail)/umin**2

    def values(c):
        f=c.log();h=acb(1)
        for j,(a,w) in enumerate(zip(pole,weight)):
            f-=w*(((1-a*c)*rotations[0][j]).log()-constants[0][j])
            f+=w*(((1-a/c)*rotations[1][j]).log()-constants[1][j])
            h+=w*(a*c/(1-a*c)+a/(c-a))
        f+=poly(t*c,logcoef)-poly(t/c,logcoef)
        h+=poly(t*c,coef)+poly(t/c,coef)
        return f,h/c

    nodal_margin=arb('1e10');interval_margin=arb('1e10');containment_margin=arb('1e10')
    robust_margin=arb('1e10');robust_containment=arb('1e10')
    maximum_residual=arb(0);minimum_slope=arb('1e10')
    for i,c in enumerate(center):
        f,slope=values(c);phase=arb.pi()*i/steps
        residual=abs(f-acb(0,phase))+Ftail
        slope_lower=abs(slope)-Htail/abs(c)
        r=small if i%2==0 else radius
        error=residual+second*r*r/2
        if i%2:error+=arb.pi()/steps
        margin=slope_lower*r-error
        assert margin.lower()>0,('Rouche',i,str(margin))
        robust_radius=radius if i%2 else robust_node_radius
        robust_error=residual+level_radius+second*robust_radius**2/2
        if i%2:robust_error+=arb.pi()/steps
        robust_test=slope_lower*robust_radius-robust_error
        assert robust_test.lower()>0,('robust Rouche',i,str(robust_test))
        if robust_test.lower()<robust_margin.lower():robust_margin=robust_test
        if residual.upper()>maximum_residual.upper():maximum_residual=residual
        if slope_lower.lower()<minimum_slope.lower():minimum_slope=slope_lower
        if i%2:
            if margin.lower()<interval_margin.lower():interval_margin=margin
            for j in (i-1,i+1):
                contain=radius-abs(center[j]-c)-small
                assert contain.lower()>0,('containment',i,j)
                if contain.lower()<containment_margin.lower():containment_margin=contain
                robust_contain=radius-abs(center[j]-c)-robust_node_radius
                assert robust_contain.lower()>0,('robust containment',i,j)
                if robust_contain.lower()<robust_containment.lower():robust_containment=robust_contain
        elif margin.lower()<nodal_margin.lower():nodal_margin=margin

    separation=abs(center[-1]-1)-small
    assert separation.lower()>arb('0.43')
    data={'claim':'The analytic inverse-CDF germ starting at U=1 does not close after neutral phase 2*pi.',
          'limitation':'Excludes a closed degree-one inverse contour through U=1. Does not exclude a gapped saddle, a different inverse branch, or another charge sector.',
          'method':'Uniform Rouche disks on each phase interval, linked by unique nodal roots; every omitted mode has a geometric tail.',
          'steps':steps,'arb_bits':ctx.prec,'threads':ctx.threads,'nome_depth':depth,'remainder_cutoff':cutoff,
          'interval_disk_radius':str(radius),'nodal_root_radius':str(small),
          'minimum_log_U_branch_clearance':str(u_log_margin),
          'minimum_log_branch_clearance':str(branch_margin),'global_second_derivative_bound':str(second),
          'full_CDF_tail_bound':str(Ftail),'full_H_tail_bound':str(Htail),
          'maximum_nodal_or_midpoint_equation_residual':str(maximum_residual),
          'minimum_derivative_modulus':str(minimum_slope),
          'minimum_nodal_Rouche_margin':str(nodal_margin),'minimum_interval_Rouche_margin':str(interval_margin),
          'minimum_nodal_disk_containment_margin':str(containment_margin),
          'terminal_root_center':[str(center[-1].real),str(center[-1].imag)],
          'terminal_root_distance_from_one_lower':str(separation),
          'uniform_complex_log_level_radius':str(level_radius),
          'robust_nodal_root_radius':str(robust_node_radius),
          'minimum_robust_Rouche_margin':str(robust_margin),
          'minimum_robust_nodal_disk_containment_margin':str(robust_containment),
          'robust_terminal_to_initial_root_separation':str(abs(center[-1]-1)-2*robust_node_radius),
          'centered_neutral_gauge_covered_for_N_at_least':39,
          'elapsed_seconds':time.monotonic()-started,'max_rss_bytes_macos':resource.getrusage(resource.RUSAGE_SELF).ru_maxrss}
    Path(__file__).with_suffix('.json').write_text(json.dumps(data,indent=2)+'\n')
    print(json.dumps(data,indent=2))


if __name__=='__main__':certify()
