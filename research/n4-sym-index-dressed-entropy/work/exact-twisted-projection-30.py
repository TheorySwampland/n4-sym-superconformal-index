#!/usr/bin/env python3
"""Exact bivariate SU(N) index via symmetric-group characters.

x1=z, x2=x3=t, y=phase*t, phase=+1 or -1.
The coefficient z^L t^K is sum phase^a4 c_N(L,a2,a3,a4)
with a2+a3+a4=K. No floating-point arithmetic enters coefficients.
"""
import argparse
import functools
import json
import math
import resource
import time
from pathlib import Path

@functools.lru_cache(None)
def partitions(n, cap=None):
    if n == 0:
        return ((),)
    cap = min(n, cap if cap is not None else n)
    return tuple((k,) + tail for k in range(cap, 0, -1)
                 for tail in partitions(n-k, k))

@functools.lru_cache(None)
def hooks(shape, m):
    length = len(shape)
    beta = tuple(shape[i] + length-1-i for i in range(length))
    occupied = set(beta)
    result = []
    for b in beta:
        target = b-m
        if target < 0 or target in occupied:
            continue
        height = sum(target < x < b for x in beta)
        new_beta = sorted((occupied - {b}) | {target}, reverse=True)
        new_shape = tuple(x-(length-1-i) for i,x in enumerate(new_beta)
                          if x > length-1-i)
        result.append((new_shape, (-1)**height))
    return tuple(result)

@functools.lru_cache(maxsize=750000)
def character(shape, cycles):
    if not cycles:
        return int(not shape)
    if not shape:
        return 0
    if len(shape) == 1:
        return 1
    return sum(sign*character(smaller, cycles[1:])
               for smaller,sign in hooks(shape, cycles[0]))

def centralizer(cycles):
    out = 1
    for m in set(cycles):
        c = cycles.count(m)
        out *= m**c * math.factorial(c)
    return out

def multiply(a,b,max_l,max_k):
    c={}
    for (l,k),x in a.items():
        for (ll,kk),y in b.items():
            pos=(l+ll,k+kk)
            if pos[0]<=max_l and pos[1]<=max_k:
                c[pos]=c.get(pos,0)+x*y
    return {p:x for p,x in c.items() if x}

def single_letter(max_l,max_k,m,phase):
    if phase == 'balanced':
        # x1=z², x2=x3=t, p=q=zt.
        numerator={(2*m,0):1,(0,m):2,(2*m,m):-2,
                   (0,2*m):-1,(m,m):-2,(2*m,2*m):2}
        den={(a*m,a*m):a+1 for a in range(min(max_l,max_k)//m+1)}
        return multiply(numerator,den,max_l,max_k)
    # Compute the rational numerator and denominator directly.
    sign=phase**m
    numerator={(m,0):1,(0,m):2-sign,(m,m):-2-sign,(0,2*m):-1,(m,2*m):2}
    # Original numerator: z+2t-2zt-t²-p-q+2pq.
    # Here p=sign*t and q=sign*z*t, so pq=z*t².
    den={}
    for a in range(max_k//m+1):
        for b in range(min(max_l,max_k)//m+1):
            if (a+b)*m<=max_k:
                den[(b*m,(a+b)*m)]=sign**(a+b)
    return multiply(numerator,den,max_l,max_k)

def divide_by_unit(numer,denom,max_l,max_k):
    out={}
    for degree in range(max_l+max_k+1):
        for l in range(max_l+1):
            k=degree-l
            if not 0<=k<=max_k:
                continue
            value=numer.get((l,k),0)
            for (dl,dk),x in denom.items():
                if (dl or dk) and dl<=l and dk<=k:
                    value-=x*out.get((l-dl,k-dk),0)
            if value:
                out[(l,k)]=value
    return out

def compute(max_l,max_k,max_n,phases):
    started=time.monotonic()
    balanced=phases==['balanced']
    max_degree=(max_l//2 if balanced else max_l)+max_k
    common_den=math.factorial(max_degree)
    accum={phase:[{(0,0):common_den} for _ in range(max_n)] for phase in phases}
    letters={phase:{m:single_letter(max_l,max_k,m,phase)
                    for m in range(1,max_degree+1)} for phase in phases}
    poly_cache={phase:{():{(0,0):1}} for phase in phases}
    checks=0
    for degree in range(1,max_degree+1):
        shapes=[shape for shape in partitions(degree) if len(shape)<=max_n]
        for cycles in partitions(degree):
            z=centralizer(cycles)
            buckets=[0]*(max_n+1)
            for shape in shapes:
                chi=character(shape,cycles)
                buckets[len(shape)]+=chi*chi
            moments=[]
            running=0
            for n in range(1,max_n+1):
                running+=buckets[n]
                moments.append(running)
                if n>=degree:
                    assert running==z
                    checks+=1
            for phase in phases:
                tail=cycles[1:]
                product=multiply(letters[phase][cycles[0]],poly_cache[phase][tail],max_l,max_k)
                poly_cache[phase][cycles]=product
                for n,moment in enumerate(moments):
                    multiplier=(common_den//z)*moment
                    dest=accum[phase][n]
                    for pos,value in product.items():
                        dest[pos]=dest.get(pos,0)+multiplier*value
        if degree%2==0 or degree==max_degree:
            print(json.dumps({'degree':degree,'seconds':round(time.monotonic()-started,3),
                              'character_cache':character.cache_info()._asdict(),
                              'rss_bytes_macos':resource.getrusage(resource.RUSAGE_SELF).ru_maxrss}),flush=True)
    answer={}
    for phase in phases:
        u=[]
        for numer in accum[phase]:
            assert all(v%common_den==0 for v in numer.values())
            u.append({p:v//common_den for p,v in numer.items() if v})
        su=[divide_by_unit(numer,u[0],max_l,max_k) for numer in u]
        assert su[0]=={(0,0):1}
        for n,series in enumerate(su,1):
            # Exact half-BPS scalar sector 1/prod_{d=2}^N(1-z^d).
            scalar=[0]*(max_l+1)
            scalar[0]=1
            for d in range(2,n+1):
                if balanced:d*=2
                for l in range(d,max_l+1):scalar[l]+=scalar[l-d]
            assert [series.get((l,0),0) for l in range(max_l+1)]==scalar
            if max_k and phase in ['balanced',-1]:
                covariant={}
                for j in range(1,n):
                    terms=({2*j:2,2*j+1:-2,2*j+2:-2,2*j+3:2}
                           if balanced else {j:3,j+1:-2,j+2:-1})
                    for degree,value in terms.items():
                        covariant[degree]=covariant.get(degree,0)+value
                expected=[sum(v*scalar[l-d] for d,v in covariant.items() if d<=l)
                          for l in range(max_l+1)]
                assert expected==[series.get((l,1),0) for l in range(max_l+1)]
        answer[str(phase)]={str(n):[[l,k,v] for (l,k),v in sorted(series.items())]
                            for n,series in enumerate(su,1)}
    return {'parameters':{'max_l':max_l,'max_k':max_k,'max_n':max_n,'phases':phases},
            'elapsed_seconds':time.monotonic()-started,
            'max_rss_bytes_macos':resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
            'stable_character_checks':checks,'coefficient':answer}

if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--max-l',type=int,default=16)
    parser.add_argument('--max-k',type=int,default=6)
    parser.add_argument('--max-n',type=int,default=6)
    parser.add_argument('--output',type=Path,default=Path(__file__).with_suffix('.json'))
    parser.add_argument('--balanced',action='store_true')
    args=parser.parse_args()
    result=compute(args.max_l,args.max_k,args.max_n,['balanced'] if args.balanced else [1,-1])
    args.output.write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({k:v for k,v in result.items() if k!='coefficient'}),flush=True)
