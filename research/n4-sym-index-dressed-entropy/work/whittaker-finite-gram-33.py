#!/usr/bin/env python3
"""Finite-variable Gram reduction for the actual complex Whittaker D_N.

The positive Cauchy Gram is evaluated by arbitrary-precision polynomial
convolution, and the finite Whittaker Gram by the affine Weyl denominator.
No stable partition-space matrix or floating Whittaker change of basis is used.
"""
import argparse
import collections
import itertools
import json
import math
import resource
import time
from functools import lru_cache
from pathlib import Path

import flint
import mpmath as mp
import numpy as np
import scipy.linalg as la


def partition(n, length, ceiling=None):
    if length == 0:
        if n == 0:
            yield ()
        return
    for first in range(min(n, n if ceiling is None else ceiling), -1, -1):
        if n-first > (length-1)*first:
            continue
        for rest in partition(n-first, length-1, first):
            yield (first,)+rest


def composition(n, length):
    if length == 1:
        yield (n,)
        return
    for first in range(n+1):
        for rest in composition(n-first, length-1):
            yield (first,)+rest


def sign(tup):
    return (-1)**sum(tup[i]>tup[j] for i in range(len(tup)) for j in range(i+1,len(tup)))


def activity(p, maximum):
    alpha=[mp.mpf(0)]+[1/abs(1-p**m) for m in range(1,maximum+1)]
    a=[mp.mpf(1)]
    for n in range(1,maximum+1):
        a.append(mp.fsum(alpha[m]*a[n-m] for m in range(1,n+1))/n)
    return a


def positive_gram(rank, degree, basis, a, digits):
    radix=degree+1
    weights=[radix**j for j in range(rank-1)]
    aa=[flint.arb(mp.nstr(x,digits+8)) for x in a]
    polys=[]
    for n in range(degree+1):
        coef=[flint.arb(0)]*(n*weights[-1]+1)
        for comp in composition(n,rank):
            exponent=sum(x*y for x,y in zip(comp,weights))
            value=flint.arb(1)
            for k in comp:
                value*=aa[k]
            coef[exponent]=value
        polys.append(flint.arb_poly(coef))
    index=[sum(x*y for x,y in zip(lam,weights)) for lam in basis]
    G=mp.matrix(len(basis));accuracy=10**9
    for i,lam in enumerate(basis):
        product=flint.arb_poly([1])
        for part,count in collections.Counter(lam).items():
            product*=polys[part]**count
        for j in range(i+1):
            entry=product[index[j]]
            accuracy=min(accuracy,entry.rel_accuracy_bits())
            G[i,j]=G[j,i]=mp.mpf(entry.str(digits+3,radius=False))
    return G,accuracy


def finite_gram(rank, degree, basis, p):
    permutations=[(a,sign(a)) for a in itertools.permutations(range(rank))]
    factorial=math.factorial(rank)

    @lru_cache(None)
    def fourier_polynomial(m):
        norm=sum(x*x for x in m);terms=collections.Counter()
        for a,sgn in permutations:
            b=tuple((a[i]-m[i])%rank for i in range(rank))
            if len(set(b))<rank:
                continue
            numerator=norm-2*sum(x*y for x,y in zip(m,a))
            assert numerator%(2*rank)==0 and numerator>=0
            terms[numerator//(2*rank)]+=sgn*sign(b)
        return tuple((k,v) for k,v in terms.items() if v)

    @lru_cache(None)
    def ppower(k):
        return p**k

    @lru_cache(None)
    def fourier(m):
        return mp.fsum(v*ppower(k) for k,v in fourier_polynomial(m))/factorial

    orbits=[list(set(itertools.permutations(lam))) for lam in basis]
    B=mp.matrix(len(basis))
    for i,lam in enumerate(basis):
        for j in range(i+1):
            value=len(orbits[i])*mp.fsum(fourier(tuple(sorted((x-y for x,y in zip(lam,mu)),reverse=True))) for mu in orbits[j])
            B[i,j]=B[j,i]=value
    return B,fourier.cache_info().currsize


def norm_case(rank,degree,p,digits):
    started=time.monotonic();basis=list(partition(degree,rank));a=activity(p,degree)
    G,accuracy=positive_gram(rank,degree,basis,a,digits);positive_time=time.monotonic()
    B,cache_size=finite_gram(rank,degree,basis,p);finite_time=time.monotonic()
    L=mp.cholesky(G);chol_time=time.monotonic()
    def as_acb(mat):
        return flint.acb_mat([[flint.acb(mp.nstr(mp.re(mat[i,j]),digits+5),mp.nstr(mp.im(mat[i,j]),digits+5)) for j in range(mat.cols)] for i in range(mat.rows)])
    aa=as_acb(L);bb=as_acb(B);reduced=aa.transpose()*bb*aa
    reduced64=np.array([[complex(reduced[i,j]) for j in range(len(basis))] for i in range(len(basis))])
    singular=la.svdvals(reduced64);norm=float(singular[0]);ended=time.monotonic()
    return {'rank':rank,'degree':degree,'dimension':len(basis),'norm':norm,
            'log_norm':float(np.log(norm)),'weighted_by_6_over_7':norm*(6/7)**degree,
            'degree_root':norm**(1/degree) if degree else None,
            'smallest_singular_value':float(singular[-1]),
            'gram_minimum_arb_accuracy_bits':accuracy,'fourier_cache_size':cache_size,
            'timing_seconds':{'positive_gram':positive_time-started,'finite_gram':finite_time-positive_time,'cholesky':chol_time-finite_time,'reduction_svd':ended-chol_time,'total':ended-started},
            'max_rss_bytes_macos':resource.getrusage(resource.RUSAGE_SELF).ru_maxrss}


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--rank',type=int,required=True)
    parser.add_argument('--degrees',type=int,nargs='+',required=True)
    parser.add_argument('--dps',type=int,default=70)
    parser.add_argument('--real-nome')
    parser.add_argument('--output',type=Path,default=Path(__file__).with_suffix('.json'))
    args=parser.parse_args();mp.mp.dps=args.dps;flint.ctx.dps=args.dps+15;flint.ctx.threads=2
    p=mp.mpf(args.real_nome) if args.real_nome else mp.exp(-mp.mpf('3.9')/51-1j*5*mp.pi/102)
    result={'rank':args.rank,'dps':args.dps,'p':{'real':mp.nstr(mp.re(p),50),'imag':mp.nstr(mp.im(p),50)},'method':'finite monomial Cauchy Gram and affine Weyl density Fourier coefficients','case':[]}
    for d in args.degrees:
        row=norm_case(args.rank,d,p,args.dps)
        if args.real_nome:
            expected=1/mp.fprod(1-p**j for j in range(1,d//args.rank+1));row['real_nome_expected']=mp.nstr(expected,30);row['real_nome_relative_error']=float(abs(row['norm']/expected-1))
        result['case'].append(row);args.output.write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(row),flush=True)
