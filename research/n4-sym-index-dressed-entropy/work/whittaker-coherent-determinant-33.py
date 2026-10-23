#!/usr/bin/env python3
"""Low-memory certified coherent lower probe via an affine determinant.

The determinant has only N rows. Its two formal variables are encoded with
no carry, and the charge variable is truncated after every multiplication.
"""
import argparse
import importlib.util
import json
import math
import resource
import time
from pathlib import Path
import flint

spec=importlib.util.spec_from_file_location('transfer',Path(__file__).with_name('whittaker-positive-gram-transfer-33.py'))
transfer=importlib.util.module_from_spec(spec);spec.loader.exec_module(transfer)


def probe(rank,degree,dyadic_bits=112,arb_bits=768):
    started=time.monotonic();flint.ctx.prec=arb_bits
    b,scale=transfer.activity(degree,dyadic_bits)
    p=flint.acb(-flint.arb(39)/510,-5*flint.arb.pi()/102).exp()
    powers=[scale**n for n in range(degree+1)];c=[0];epsilon=flint.arb(0)
    for n in range(1,degree+1):
        c.append(n*b[n]*powers[n-1]-sum(c[m]*b[n-m]*powers[n-m-1] for m in range(1,n)))
        assert c[n]>0
        error=abs(((flint.arb(c[n])/flint.arb(powers[n]))*abs(1-p**n)).log())/n
        if error.upper()>epsilon.upper():epsilon=error
    apoly=flint.fmpz_poly(b);Bpoly=apoly**rank
    B=[flint.arb(int(Bpoly[k]))/flint.arb(scale**rank) for k in range(degree+1)]
    coherent_norm=flint.arb(int((apoly**(rank*rank))[degree]))/flint.arb(scale**(rank*rank))
    H=[[B[n+h]*B[n] for n in range(degree-h+1)] for h in range(degree+1)]
    K=(degree+rank-1)//rank
    radix=2*rank*K+1
    limit=(degree+1)*radix
    ppowers={0:flint.acb(1)}
    entries=[]
    for a in range(rank):
        row=[]
        for column in range(rank):
            coeff=[0]*limit
            for k in range(-K,K+1):
                ell=rank*k+column-a
                if abs(ell)>degree:continue
                exponent=rank*k*(k-1)//2+column*k
                assert exponent>=0
                if exponent not in ppowers:ppowers[exponent]=p**exponent
                scalar=ppowers[exponent]
                shift=max(-ell,0)
                for n,hvalue in enumerate(H[abs(ell)]):
                    index=(shift+n)*radix+k+K
                    coeff[index]=scalar*hvalue
            row.append(flint.acb_poly(coeff))
        entries.append(row)
    build_time=time.monotonic()-started
    determinant={0:flint.acb_poly([1])}
    for mask in range(1,1<<rank):
        row=mask.bit_count()-1
        columns=[j for j in range(rank) if mask>>j&1]
        value=flint.acb_poly([])
        for position,column in enumerate(columns):
            summand=(determinant[mask^(1<<column)]*entries[row][column]).truncate(limit)
            value=value+summand if (row+position)%2==0 else value-summand
        determinant[mask]=value
    moment=determinant[(1<<rank)-1][degree*radix+rank*K]
    correction=(degree*flint.arb(epsilon.upper())).exp()
    lower=abs(moment)/(coherent_norm*correction)
    weighted=lower*(flint.arb(6)/7)**degree
    return {'rank':rank,'degree':degree,'dyadic_bits':dyadic_bits,'arb_bits':arb_bits,
            'affine_shift_bound':K,'encoding_radix':radix,'maximum_retained_poly_length':limit,
            'maximum_log_metric_ratio_per_degree':str(epsilon),
            'norm_lower_probe_ball':str(lower),'weighted_lower_probe_ball':str(weighted),
            'norm_certified_lower':math.nextafter(float(lower.lower()),-math.inf),
            'weighted_certified_lower':math.nextafter(float(weighted.lower()),-math.inf),
            'weighted_probe_upper':math.nextafter(float(weighted.upper()),math.inf),
            'construction_seconds':build_time,'elapsed_seconds':time.monotonic()-started,
            'max_rss_bytes_macos':resource.getrusage(resource.RUSAGE_SELF).ru_maxrss}


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--rank',type=int,required=True)
    parser.add_argument('--degrees',type=int,nargs='+',required=True)
    parser.add_argument('--dyadic-bits',type=int,default=112)
    parser.add_argument('--arb-bits',type=int,default=768)
    parser.add_argument('--output',type=Path,required=True)
    args=parser.parse_args();result={'method':'Affine N-row determinant, exact finite charge cutoff, dyadic metric certificate, Arb evaluation','case':[]}
    for d in args.degrees:
        row=probe(args.rank,d,args.dyadic_bits,args.arb_bits)
        result['case'].append(row);args.output.write_text(json.dumps(result,indent=2)+'\n')
        print(json.dumps({key:row[key] for key in ['rank','degree','norm_certified_lower','weighted_certified_lower','construction_seconds','elapsed_seconds','max_rss_bytes_macos']}),flush=True)
