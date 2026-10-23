#!/usr/bin/env python3
"""High-precision exact-index Fourier quadrature at the L=50 BA test point.

Truncation/alias error estimates are analytic majorants evaluated with mpmath.
They do not include formal interval bounds for floating-point arithmetic.
"""
import argparse
import json
import time
from pathlib import Path
import mpmath as mp


def fft(values,inverse=False):
    out=list(values);n=len(out);j=0
    for i in range(1,n):
        bit=n>>1
        while j&bit:j^=bit;bit>>=1
        j^=bit
        if i<j:out[i],out[j]=out[j],out[i]
    length=2
    while length<=n:
        root=mp.exp((2 if inverse else -2)*mp.pi*1j/length)
        half=length//2
        powers=[mp.mpc(1)]
        for _ in range(1,half):powers.append(powers[-1]*root)
        for start in range(0,n,length):
            for k in range(half):
                u=out[start+k];v=out[start+k+half]*powers[k]
                out[start+k]=u+v;out[start+k+half]=u-v
        length*=2
    if inverse:out=[v/n for v in out]
    return out


def geometric_log_tail(radius,m):
    return radius**(m+1)/((m+1)*(1-radius))


def run(theta_string,grid,cutoff,dps,rank4_band=0):
    mp.mp.dps=dps
    started=time.monotonic();theta=mp.mpf(theta_string);L=50
    eps=3*theta/(L+1);tilt=5*mp.pi/(6*theta)
    x=1j*mp.exp(-theta);p=mp.exp(-eps*(1+1j*tilt));q=p**L
    rx=abs(x);rp=abs(p);rq=abs(q);delta=eps/2
    f=[];h=[];xp=pp=qp=mp.mpc(1)
    for m in range(1,cutoff+1):
        xp*=x;pp*=p;qp*=q
        f.append(3*(xp-xp*xp)/((1-pp)*(1-qp))-pp/(1-pp)-qp/(1-qp))
        X=rx**m;P=rp**m;Q=rq**m
        h.append(3*(X+X*X)/((1-P)*(1-Q))+P/(1-P)+Q/(1-Q))
    dp=1-rp**(cutoff+1);dq=1-rq**(cutoff+1)
    def tail(shift=0):
        ed=mp.exp(shift)
        return (3*(geometric_log_tail(rx*ed,cutoff)+geometric_log_tail(rx*rx*ed,cutoff))/(dp*dq)
                +geometric_log_tail(rp*ed,cutoff)/dp+geometric_log_tail(rq*ed,cutoff)/dq)
    tail_a=tail()
    A=mp.fsum(f[m-1]/m for m in range(1,cutoff+1))
    log_b0=mp.log(4)+mp.fsum(2*h[m-1]/m for m in range(1,cutoff+1))+2*tail_a
    log_bd=(mp.log(2+2*mp.cosh(delta))
            +mp.fsum(2*h[m-1]*mp.cosh(m*delta)/m for m in range(1,cutoff+1))
            +tail(delta)+tail(-delta))
    b0=mp.exp(log_b0);bd=mp.exp(log_bd);r=mp.exp(-delta)
    logcoeff=[mp.mpc(0)]*grid
    for m,value in enumerate(f,1):logcoeff[m]=logcoeff[grid-m]=value/m
    logvalues=fft(logcoeff)
    values=[(2-2*mp.cos(2*mp.pi*j/grid))*mp.exp(v) for j,v in enumerate(logvalues)]
    coeff=fft(values,inverse=True)
    # Exact kernel has W_n=W_-n. Average tiny arithmetic asymmetry.
    for j in range(1,grid//2):
        coeff[j]=coeff[grid-j]=(coeff[j]+coeff[grid-j])/2
    uniform_log_error=b0*mp.expm1(2*tail_a)
    alias_l1=2*bd*r**(grid//2)/(1-r)
    coefficient_l1_error=alias_l1+grid*uniform_log_error
    alias_zero=2*bd*r**grid/(1-r**grid)
    w0_error=alias_zero+uniform_log_error
    peak=max(map(abs,coeff));s1=mp.fsum(map(abs,coeff))
    s3=mp.fsum(c**3 for c in coeff)
    outside_cubic=2*bd**3*r**(3*grid//2)/(1-r**3)
    s3_error=3*(peak+coefficient_l1_error)**2*coefficient_l1_error+outside_cubic
    values_n={2:mp.exp(A)*coeff[0]/2,3:mp.exp(2*A)*s3/6}
    errors_n={
        2:abs(mp.exp(A))/2*(mp.exp(tail_a)*w0_error+abs(coeff[0])*mp.expm1(tail_a)),
        3:abs(mp.exp(2*A))/6*(mp.exp(2*tail_a)*s3_error+abs(s3)*mp.expm1(2*tail_a))}
    details={}
    if rank4_band:
        T=rank4_band
        w=[coeff[abs(j)] for j in range(-T,T+1)]
        def wn(j):return w[j+T]
        s4=mp.mpc(0)
        for a in range(T+1):
            products={d:wn(d)*wn(a-d) for d in range(max(-T,a-T),min(T,a+T)+1)}
            block=mp.mpc(0)
            for b in range(max(-T,-T-a),min(T,T-a)+1):
                lo=max(-T,a-T,-b-T);hi=min(T,a+T,-b+T)
                inner=mp.fsum(products[d]*wn(b+d) for d in range(lo,hi+1))
                block+=wn(a)*wn(b)*wn(a+b)*inner
            s4+=(1 if a==0 else 2)*block
        observed_tail=mp.fsum(abs(coeff[j]) for j in range(T+1,grid-T))
        tail_l1=observed_tail+2*alias_l1+grid*uniform_log_error
        # Removing any one of six edges costs at most tail_l1*S1^5.
        # The same l1 inequality bounds all coefficient perturbations.
        true_l1=s1+coefficient_l1_error+alias_l1
        s4_error=6*(tail_l1+coefficient_l1_error)*(true_l1+coefficient_l1_error)**5
        values_n[4]=mp.exp(3*A)*s4/24
        errors_n[4]=abs(mp.exp(3*A))/24*(mp.exp(3*tail_a)*s4_error+abs(s4)*mp.expm1(3*tail_a))
        details={'band':T,'tail_l1_bound':mp.nstr(tail_l1,20),'sum_six_edge':complex_record(s4),
                 'six_edge_error_bound':mp.nstr(s4_error,20)}
    return {'theta':theta_string,'L':L,'grid':grid,'letter_cutoff':cutoff,'dps':dps,
            'elapsed_seconds':time.monotonic()-started,'p':complex_record(p),'q':complex_record(q),
            'A':complex_record(A),'log_pair_majorant_real':mp.nstr(log_b0,25),
            'log_pair_majorant_strip':mp.nstr(log_bd,25),'strip_delta':mp.nstr(delta,25),
            'A_tail_bound':mp.nstr(tail_a,20),'alias_l1_bound':mp.nstr(alias_l1,20),
            'coefficient_l1':mp.nstr(s1,25),'coefficient_peak':mp.nstr(peak,25),
            'W0':complex_record(coeff[0]),'sum_Wn_cubed':complex_record(s3),
            'rank4':details,
            'integral':{str(n):{'value':complex_record(value),
                               'log_abs_over_n2':mp.nstr(mp.log(abs(value))/(n*n),50),
                               'analytic_truncation_alias_error_bound':mp.nstr(errors_n[n],20)}
                        for n,value in values_n.items()}}


def complex_record(value):
    return {'real':mp.nstr(mp.re(value),65),'imag':mp.nstr(mp.im(value),65)}

if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--grid',type=int,default=8192)
    parser.add_argument('--cutoff',type=int,default=3000)
    parser.add_argument('--dps',type=int,default=90)
    parser.add_argument('--rank4-band',type=int,default=64)
    parser.add_argument('--output',type=Path,default=Path(__file__).with_suffix('.json'))
    args=parser.parse_args()
    assert args.cutoff<args.grid//2
    results=[]
    for theta in ['1.3','2']:
        result=run(theta,args.grid,args.cutoff,args.dps,args.rank4_band)
        results.append(result)
        print(json.dumps(result),flush=True)
        args.output.write_text(json.dumps(results,indent=2)+'\n')
