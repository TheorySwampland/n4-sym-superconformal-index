#!/usr/bin/env python3
"""Degreewise Rayleigh lower probes using the exact finite Gram reduction.

Power iteration on conjugate(B) G B G avoids a cubic Cholesky factorization.
Each displayed value is a Rayleigh lower probe, not a certified largest norm.
"""
import argparse
import importlib.util
import json
import resource
import time
from pathlib import Path

import flint
import mpmath as mp

source=Path(__file__).with_name('whittaker-finite-gram-33.py')
spec=importlib.util.spec_from_file_location('finite_gram',source)
gram=importlib.util.module_from_spec(spec);spec.loader.exec_module(gram)


def probe(rank,degree,digits,iterations=100):
    started=time.monotonic();p=mp.exp(-mp.mpf('3.9')/51-1j*5*mp.pi/102)
    basis=list(gram.partition(degree,rank));a=gram.activity(p,degree)
    G,accuracy=gram.positive_gram(rank,degree,basis,a,digits)
    B,cache=gram.finite_gram(rank,degree,basis,p)
    def acb_matrix(mat):
        return flint.acb_mat([[flint.acb(mp.nstr(mp.re(mat[i,j]),digits+5),mp.nstr(mp.im(mat[i,j]),digits+5)) for j in range(mat.cols)] for i in range(mat.rows)])
    gg=acb_matrix(G);bb=acb_matrix(B);bc=bb.conjugate();size=len(basis)
    del G,B
    prepared=time.monotonic();x=flint.acb_mat([[1] for _ in range(size)])
    history=[];previous=None;stable=0
    for step in range(iterations):
        gx=gg*x;y=bb*gx;gy=gg*y
        denom=(x.conjugate().transpose()*gx)[0,0].real
        numerator=(y.conjugate().transpose()*gy)[0,0].real
        value=(numerator/denom).sqrt();number=float(value)
        if not mp.isfinite(number):
            raise ArithmeticError('Rayleigh quotient lost precision; increase --dps')
        history.append({'iteration':step,'rayleigh_norm':number})
        relative_change=abs(number/previous-1) if previous else None
        stable=stable+1 if relative_change is not None and relative_change<1e-11 else 0
        if stable>=3:
            break
        z=bc*gy;scale=max(abs(z[i,0]) for i in range(size))
        # Each iterate is a newly chosen test vector. Discarding its propagated
        # enclosure is legitimate for a numerical Rayleigh probe; carrying it
        # through powers of a highly nonnormal similarity makes widths explode.
        z=z/scale
        x=flint.acb_mat([[z[i,0].mid()] for i in range(size)])
        previous=number
    ended=time.monotonic()
    return {'rank':rank,'degree':degree,'dimension':size,'rayleigh_norm_lower_probe':number,
            'weighted_lower_probe':number*(6/7)**degree,'iterations':len(history),
            'final_relative_change':relative_change,'convergence_criterion_reached':stable>=3,
            'gram_minimum_arb_accuracy_bits':accuracy,'fourier_cache_size':cache,
            'timing_seconds':{'gram_and_conversion':prepared-started,'iteration':ended-prepared,'total':ended-started},
            'max_rss_bytes_macos':resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,'history':history}


if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--rank',type=int,required=True)
    parser.add_argument('--degrees',type=int,nargs='+',required=True);parser.add_argument('--dps',type=int,default=70)
    parser.add_argument('--iterations',type=int,default=100);parser.add_argument('--output',type=Path,required=True)
    args=parser.parse_args();mp.mp.dps=args.dps;flint.ctx.dps=args.dps+15;flint.ctx.threads=2
    result={'dps':args.dps,'method':'Rayleigh lower probe via conjugate(B) G B G','case':[]}
    for d in args.degrees:
        row=probe(args.rank,d,args.dps,args.iterations);result['case'].append(row)
        args.output.write_text(json.dumps(result,indent=2)+'\n');print(json.dumps({k:v for k,v in row.items() if k!='history'}),flush=True)
