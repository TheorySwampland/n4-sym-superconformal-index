#!/usr/bin/env python3
"""Actual Whittaker-operator lower bounds from the single vector p_1**d.

The torus moment is first assembled as an exact integer polynomial in p,
then evaluated using Arb. No monomial Gram matrix or partition basis is used.
"""
import argparse
import collections
import functools
import itertools
import json
import math
import resource
import time
from pathlib import Path
import flint


def sign(tup):
    return (-1)**sum(tup[i]>tup[j] for i in range(len(tup)) for j in range(i+1,len(tup)))


def run(rank, maximum, bits=768):
    started=time.monotonic()
    flint.ctx.prec=bits
    p=flint.acb(-flint.arb(39)/510,-5*flint.arb.pi()/102).exp()
    permutations=[(a,sign(a)) for a in itertools.permutations(range(rank))]
    factorial=math.factorial(rank)

    @functools.lru_cache(None)
    def fourier_integer(m):
        norm=sum(x*x for x in m); terms=collections.Counter()
        for a,sgn in permutations:
            b=tuple((a[i]-m[i])%rank for i in range(rank))
            if len(set(b))<rank:
                continue
            numerator=norm-2*sum(x*y for x,y in zip(m,a))
            assert numerator%(2*rank)==0 and numerator>=0
            terms[numerator//(2*rank)]+=sgn*sign(b)
        return tuple((k,v) for k,v in terms.items() if v)

    @functools.lru_cache(maxsize=32768)
    def neighbors(m):
        targets=collections.Counter({m:rank})
        for i in range(rank):
            for j in range(rank):
                if i!=j:
                    value=list(m);value[i]+=1;value[j]-=1
                    targets[tuple(sorted(value,reverse=True))]+=1
        return tuple(targets.items())

    counts={(0,)*rank:1}
    records=[]
    normalization=flint.arb(1)
    weight=flint.arb(1)
    for degree in range(maximum+1):
        if degree:
            following=collections.defaultdict(int)
            for m,count in counts.items():
                for dest,multiplicity in neighbors(m):
                    following[dest]+=count*multiplicity
            counts=dict(following)
            normalization*=degree*abs(1-p)
            weight*=flint.arb(6)/7
        assert sum(counts.values()) == rank**(2*degree)
        coeff=collections.defaultdict(int)
        for m,count in counts.items():
            for exponent,multiplicity in fourier_integer(m):
                coeff[exponent]+=count*multiplicity
        polynomial=[0]*(max(coeff,default=0)+1)
        for exponent,value in coeff.items():
            assert value%factorial==0
            polynomial[exponent]=value//factorial
        while len(polynomial)>1 and polynomial[-1]==0:
            polynomial.pop()
        if degree<rank:
            expected=[math.factorial(degree)*(-1)**k*math.comb(degree,k) for k in range(degree+1)]
            assert polynomial == expected
        moment=flint.acb_poly(polynomial)(p)
        lower=abs(moment)/normalization
        weighted=weight*lower
        row={'degree':degree,'orbit_state_count':len(counts),'moment_polynomial_degree':len(polynomial)-1,
             'moment_coefficient_max_bits':max(abs(v).bit_length() for v in polynomial),
             'lower_probe_ball':str(lower),'weighted_probe_ball':str(weighted),
             'lower_probe_certified_lower':math.nextafter(float(lower.lower()), -math.inf),
             'weighted_probe_certified_lower':math.nextafter(float(weighted.lower()), -math.inf),
             'weighted_probe_certified_upper':math.nextafter(float(weighted.upper()), math.inf),
             'elapsed_seconds':time.monotonic()-started}
        records.append(row)
        if degree%10==0:
            print(json.dumps({'rank':rank,**row}),flush=True)
    winner=max(records,key=lambda row:row['weighted_probe_certified_lower'])
    return {'rank':rank,'maximum_degree':maximum,'arb_precision_bits':bits,
            'method':'Exact Weyl-orbit root random walk; exact affine Fourier polynomial; Arb evaluation.',
            'case':records,'best_sample':winner,'elapsed_seconds':time.monotonic()-started,
            'max_rss_bytes_macos':resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
            'fourier_cache_size':fourier_integer.cache_info().currsize}


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--rank',type=int,required=True)
    parser.add_argument('--maximum',type=int,required=True)
    parser.add_argument('--bits',type=int,default=768)
    parser.add_argument('--output',type=Path,required=True)
    args=parser.parse_args()
    result=run(args.rank,args.maximum,args.bits)
    args.output.write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({'best_sample':result['best_sample'],'max_rss_bytes_macos':result['max_rss_bytes_macos'],'elapsed_seconds':result['elapsed_seconds']}),flush=True)
