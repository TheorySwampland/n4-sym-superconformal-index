#!/usr/bin/env python3
"""Certify one complex-activity zero of the formal full-support density.

This certifies the scalar analytic zero only. It does not establish a change
of the contributing contour, a canonical pressure, or an operator asymptotic.
The finite Fourier sum is completed by an explicit infinite-mode bound.
"""
import json
import resource
import time
from pathlib import Path

import flint
import mpmath as mp


def certificate():
    started=time.monotonic();mp.mp.dps=90;flint.ctx.prec=320;flint.ctx.threads=1
    cutoff=160
    p0=mp.exp(-mp.mpf(39)/510-1j*5*mp.pi/102)
    delta=[(1-p0**m)/abs(1-p0**m)-1 for m in range(1,cutoff+1)]
    def finite(t):
        return (1+t)/(1-t)+2*mp.fsum(delta[m-1]*t**m for m in range(1,cutoff+1))
    center=mp.findroot(finite,mp.mpc('-.008279415750712','.557619341588113'))
    center_real=mp.nstr(center.real,80);center_imag=mp.nstr(center.imag,80)
    z=flint.acb(center_real,center_imag)
    p=flint.acb(-flint.arb(39)/510,-5*flint.arb.pi()/102).exp()
    q=(-flint.arb(39)/510).exp()
    T=flint.arb('0.56');radius=flint.arb('1e-30');x=q*T;n=cutoff+1
    f=(1+z)/(1-z);derivative=2/(1-z)**2
    angular=-2*z*(1+z)/(1-z)**3
    for m in range(1,cutoff+1):
        power=p**m;dd=(1-power)/abs(1-power)-1
        f+=2*dd*z**m
        derivative+=2*m*dd*z**(m-1)
        angular-=2*m*m*dd*z**m
    assert abs(z).upper()+radius.upper()<T.lower()
    tail=4*x**n/((1-q**n)*(1-x))
    derivative_tail=4*q**n*T**(n-1)*(n-(n-1)*x)/((1-q**n)*(1-x)**2)
    second_bound=4/(1-T)**3
    rouche_error=abs(f)+tail+second_bound*radius**2/2
    rouche_linear=derivative.abs_lower()*radius
    assert rouche_error.upper()<rouche_linear.lower()
    derivative_lower=derivative.abs_lower()-second_bound*radius-derivative_tail
    assert derivative_lower.lower()>0
    angular_tail=4*x**n/(1-q**n)*(n*n/(1-x)+2*n*x/(1-x)**2+x*(1+x)/(1-x)**3)
    angular_derivative_bound=2*(1+4*T+T*T)/(1-T)**4
    angular_lower=angular.abs_lower()-angular_tail-angular_derivative_bound*radius
    assert angular_lower.lower()>0
    activity=center**2
    return {'claim':'unique scalar density zero in stated disk, with nonzero fugacity derivative and nonzero second angular derivative; no saddle dominance claim',
            'finite_mode_cutoff':cutoff,'arb_bits':flint.ctx.prec,
            'sqrt_activity_center':{'real':center_real,'imag':center_imag},
            'sqrt_activity_disk_radius':'1e-30',
            'activity_center':{'real':mp.nstr(activity.real,45),'imag':mp.nstr(activity.imag,45)},
            'activity_disk_radius_upper':'1.121e-30',
            'activity_abs_approx':mp.nstr(abs(activity),30),'activity_arg_approx':mp.nstr(mp.arg(activity),30),
            'finite_residual_ball':str(abs(f)),'infinite_mode_tail_bound':str(tail),
            'rouche_error_bound':str(rouche_error),'rouche_linear_bound':str(rouche_linear),
            'fugacity_derivative_modulus_lower':str(derivative_lower),
            'second_angular_derivative_modulus_lower':str(angular_lower),
            'elapsed_seconds':time.monotonic()-started,
            'max_rss_bytes_macos':resource.getrusage(resource.RUSAGE_SELF).ru_maxrss}


if __name__=='__main__':
    result=certificate()
    Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,indent=2))
