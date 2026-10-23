#!/usr/bin/env python3
"""Certified actual-D lower probe from the coherent vector at X=(1,...,1).

The finite polynomial is formed and autocorrelated using exact integer
Kronecker multiplication. An independent Arb logarithmic-metric comparison
transfers its lower bound from the dyadic kernel to the specified metric.
"""
import argparse
import collections
import importlib.util
import itertools
import json
import math
import resource
import time
from pathlib import Path
import flint

spec=importlib.util.spec_from_file_location('positive_transfer',Path(__file__).with_name('whittaker-positive-gram-transfer-33.py'))
transfer=importlib.util.module_from_spec(spec);spec.loader.exec_module(transfer)


def sign(tup):
    return (-1)**sum(tup[i]>tup[j] for i in range(len(tup)) for j in range(i+1,len(tup)))


def root_vectors(degree,rank):
    yield (0,)*rank
    for total in range(1,degree+1):
        parts={k:[p for p in transfer.partitions(total,k) if p[-1]>0] for k in range(1,rank)}
        for left in range(1,rank):
            for right in range(1,rank-left+1):
                for plus in parts[left]:
                    for minus in parts[right]:
                        yield plus+(0,)*(rank-left-right)+tuple(-x for x in reversed(minus))


def probe(rank,degree,dyadic_bits,arb_bits):
    started=time.monotonic();flint.ctx.prec=arb_bits
    b,scale=transfer.activity(degree,dyadic_bits)
    p=flint.acb(-flint.arb(39)/510,-5*flint.arb.pi()/102).exp()
    powers=[scale**n for n in range(degree+1)];c=[0];epsilon=flint.arb(0)
    for n in range(1,degree+1):
        c.append(n*b[n]*powers[n-1]-sum(c[m]*b[n-m]*powers[n-m-1] for m in range(1,n)))
        assert c[n]>0
        ratio=(flint.arb(c[n])/flint.arb(powers[n]))*abs(1-p**n)
        error=abs(ratio.log())/n
        if error.upper()>epsilon.upper():epsilon=error
    a_poly=flint.fmpz_poly(b)
    Bpoly=a_poly**rank
    B=[int(Bpoly[k]) for k in range(degree+1)]
    H=int((a_poly**(rank*rank))[degree])
    radix=2*degree+1
    weights=[radix**i for i in range(rank-1)]
    coefficients=[0]*(degree*weights[-1]+1)
    for comp in transfer.compositions(degree,rank):
        exponent=sum(comp[i]*weights[i] for i in range(rank-1))
        coefficients[exponent]=math.prod(B[k] for k in comp)
    finite=flint.fmpz_poly(coefficients)
    correlation=finite*flint.fmpz_poly(coefficients[::-1])
    construction_time=time.monotonic()-started
    permutations=[(a,sign(a)) for a in itertools.permutations(range(rank))]
    factorial=math.factorial(rank)
    moment=collections.defaultdict(int);state_count=0
    for m in root_vectors(degree,rank):
        state_count+=1
        index=degree*weights[-1]+sum(m[i]*weights[i] for i in range(rank-1))
        autocoefficient=int(correlation[index])
        if not autocoefficient:continue
        orbit=factorial//math.prod(math.factorial(v) for v in collections.Counter(m).values())
        prefactor=orbit*autocoefficient
        norm=sum(x*x for x in m)
        for a,sgn in permutations:
            residues=tuple((a[i]-m[i])%rank for i in range(rank))
            if len(set(residues))<rank:continue
            exponent=(norm-2*sum(m[i]*a[i] for i in range(rank)))//(2*rank)
            moment[exponent]+=prefactor*sgn*sign(residues)
    polynomial=[0]*(max(moment,default=0)+1)
    for exponent,value in moment.items():polynomial[exponent]=value
    value=flint.acb_poly(polynomial)(p)
    denominator=flint.arb(factorial*H*scale**(rank*rank))
    # Using an upper bound on epsilon makes this a certified norm lower probe.
    correction=(degree*flint.arb(epsilon.upper())).exp()
    norm_probe=abs(value)/(denominator*correction)
    weighted=norm_probe*(flint.arb(6)/7)**degree
    return {'rank':rank,'degree':degree,'dyadic_bits':dyadic_bits,'arb_bits':arb_bits,
            'root_orbit_count':state_count,'autocorrelation_polynomial_degree':correlation.degree(),
            'moment_polynomial_degree':len(polynomial)-1,
            'maximum_log_metric_ratio_per_degree':str(epsilon),
            'norm_lower_probe_ball':str(norm_probe),'weighted_lower_probe_ball':str(weighted),
            'norm_certified_lower':math.nextafter(float(norm_probe.lower()),-math.inf),
            'weighted_certified_lower':math.nextafter(float(weighted.lower()),-math.inf),
            'weighted_probe_upper':math.nextafter(float(weighted.upper()),math.inf),
            'construction_seconds':construction_time,'elapsed_seconds':time.monotonic()-started,
            'max_rss_bytes_macos':resource.getrusage(resource.RUSAGE_SELF).ru_maxrss}


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--rank',type=int,required=True)
    parser.add_argument('--degrees',type=int,nargs='+',required=True)
    parser.add_argument('--dyadic-bits',type=int,default=112)
    parser.add_argument('--arb-bits',type=int,default=768)
    parser.add_argument('--output',type=Path,required=True)
    args=parser.parse_args();result={'method':'Coherent vector X=1^N with exact integer autocorrelation and certified metric comparison','case':[]}
    for degree in args.degrees:
        row=probe(args.rank,degree,args.dyadic_bits,args.arb_bits)
        result['case'].append(row);args.output.write_text(json.dumps(result,indent=2)+'\n')
        print(json.dumps({key:row[key] for key in ['rank','degree','norm_certified_lower','weighted_certified_lower','construction_seconds','elapsed_seconds','max_rss_bytes_macos']}),flush=True)
