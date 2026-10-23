#!/usr/bin/env python3
"""Exact finite-matrix reduction of the actual rank-two Whittaker D_2 norm.

G comes from the positive power-sum reproducing kernel; B is the normalized
finite Whittaker monomial Gram from Jacobi's triple product.  ||D_2||=||L^T B L||,
where G=L L^T.  No partition-space truncation is made.
"""
import argparse
import json
import resource
import time
from pathlib import Path
import mpmath as mp
import numpy as np
import scipy.linalg as la


def activity_coefficients(p,maximum):
    alpha=[mp.mpf(0)]+[1/abs(1-p**m) for m in range(1,maximum+1)]
    coeff=[mp.mpf(1)]
    for n in range(1,maximum+1):
        coeff.append(mp.fsum(alpha[m]*coeff[n-m] for m in range(1,n+1))/n)
    return coeff


def gram_result(degree,p,coeff):
    started=time.monotonic();size=degree//2+1
    G=mp.matrix(size);B=mp.matrix(size)
    weight=[(-1)**n*(p**(n*(n-1)//2)+p**(n*(n+1)//2))/2
            for n in range(degree+1)]
    for k in range(size):
        for l in range(k+1):
            G[k,l]=G[l,k]=mp.fsum(coeff[a]*coeff[k-a]*coeff[l-a]*coeff[degree-k-l+a]
                                  for a in range(min(k,l)+1))
            left={k,degree-k};right={l,degree-l}
            B[k,l]=B[l,k]=mp.fsum(weight[abs(i-j)] for i in left for j in right)
    L=mp.cholesky(G)
    reduced=L.T*B*L
    reduced64=np.array([[complex(reduced[i,j]) for j in range(size)] for i in range(size)])
    singular=la.svdvals(reduced64)
    norm=float(singular[0])
    residual_matrix=G-L*L.T
    residual=max(abs(value) for value in residual_matrix)
    return {'degree':degree,'dimension':size,'norm':norm,'log_norm':float(np.log(norm)),
            'degree_root':float(norm**(1/degree)) if degree else None,
            'largest_reduced_entry':float(np.max(np.abs(reduced64))),
            'cholesky_absolute_residual':mp.nstr(residual,12),
            'smallest_singular_value':float(singular[-1]),
            'rank_one_norm_same_degree':mp.nstr(coeff[degree],25),
            'elapsed_seconds':time.monotonic()-started}

if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--degrees',type=int,nargs='+',default=[6,12,18,24,30,40,60,80,100])
    parser.add_argument('--dps',type=int,default=70)
    parser.add_argument('--output',type=Path,default=Path(__file__).with_suffix('.json'))
    args=parser.parse_args()
    mp.mp.dps=args.dps
    p=mp.exp(-mp.mpf('3.9')/51-1j*5*mp.pi/102)
    coeff=activity_coefficients(p,max(args.degrees))
    result={'theta':'1.3','L':50,'dps':args.dps,'backend':mp.libmp.BACKEND,
            'p':{'real':mp.nstr(p.real,50),'imag':mp.nstr(p.imag,50)},
            'norm_metric':'z_nu product_m |1-p^m|',
            'operator':'actual length cutoff with bottom norm 1/(p;p)_(lambda_2)',
            'case':[]}
    for degree in args.degrees:
        case=gram_result(degree,p,coeff)
        result['case'].append(case)
        result['max_rss_bytes_macos']=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
        args.output.write_text(json.dumps(result,indent=2)+'\n')
        print(json.dumps(case),flush=True)
