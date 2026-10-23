#!/usr/bin/env python3
"""Degreewise complex Whittaker D_N in a positive power-sum Hilbert norm.

The finite operator is length cutoff times 1/(p;p)_{lambda_N}.
Whittaker basis is constructed by bilinear LDL in dominance-ordered Schurs.
"""
import argparse
import importlib.util
import json
import math
import resource
import time
from pathlib import Path
import numpy as np
import scipy.linalg as la

BASE=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location('packet_character',BASE/'normalized-packet-character-31.py')
characters=importlib.util.module_from_spec(spec);spec.loader.exec_module(characters)


def ldl_no_pivot(matrix):
    work=matrix.copy();n=len(work);lower=np.eye(n,dtype=complex);diagonal=np.zeros(n,dtype=complex)
    for j in range(n):
        diagonal[j]=work[j,j]
        if j+1<n:
            col=work[j+1:,j]/diagonal[j]
            lower[j+1:,j]=col
            work[j+1:,j+1:]-=diagonal[j]*np.outer(col,col)
    return lower,diagonal


def degree_result(degree,p,metric='absolute',max_rank=None):
    started=time.monotonic()
    shapes=sorted(characters.partitions(degree,degree));size=len(shapes)
    z=np.array([characters.centralizer(shape) for shape in shapes],dtype=float)
    table=np.array([[characters.character(shape,cycle) for cycle in shapes] for shape in shapes],dtype=float)
    U=table/np.sqrt(z)[None,:]
    gram_diag=np.array([np.prod([1-p**m for m in shape]) for shape in shapes],dtype=complex)
    B=(U*gram_diag[None,:])@U.T
    lower,norm_computed=ldl_no_pivot(B)
    qpoch=[1+0j]
    for j in range(1,degree+1):qpoch.append(qpoch[-1]*(1-p**j))
    norm_exact=np.array([np.prod([qpoch[shape[i]-(shape[i+1] if i+1<len(shape) else 0)]
                                 for i in range(len(shape))]) for shape in shapes],dtype=complex)
    schur=la.solve_triangular(lower,np.eye(size,dtype=complex),lower=True,unit_diagonal=True)
    if metric=='absolute':positive=np.abs(gram_diag)
    elif metric=='hall':positive=np.ones(size)
    elif metric=='radial':positive=np.array([np.prod([1-abs(p)**m for m in shape]) for shape in shapes])
    else:raise ValueError(metric)
    # Columns are Whittaker basis vectors in orthonormal power coordinates.
    V=(schur@U*np.sqrt(positive)[None,:]).T
    J=gram_diag/positive
    all_operator=(V/norm_exact[None,:])@V.T*J[None,:]
    identity_error=la.norm(all_operator-np.eye(size),ord=2)
    rank_list=list(range(1,min(degree,max_rank if max_rank else degree)+1))
    norm_result=[]
    for rank in rank_list:
        selected=np.array([len(shape)<=rank for shape in shapes])
        eigenvalues=np.array([1/qpoch[shape[rank-1]] if len(shape)==rank else 1
                              for shape in shapes if len(shape)<=rank],dtype=complex)
        vectors=V[:,selected]
        # Keep J explicitly for general metrics; J is unitary in absolute metric.
        weights=eigenvalues/norm_exact[selected]
        if metric=='absolute':
            _,R=la.qr(vectors,mode='economic')
            reduced=(R*weights[None,:])@R.T
            operator_norm=la.svdvals(reduced)[0]
        else:
            operator=(vectors*weights[None,:])@vectors.T*J[None,:]
            operator_norm=la.svdvals(operator)[0]
        norm_result.append({'rank':rank,'norm':float(operator_norm),
                            'log_norm':float(np.log(operator_norm)),
                            'degree_root':float(operator_norm**(1/degree)),
                            'range_dimension':int(selected.sum()),
                            'bottom_factor_max_modulus':float(np.max(np.abs(eigenvalues)))})
    return {'degree':degree,'dimension':size,'metric':metric,
            'elapsed_seconds':time.monotonic()-started,
            'orthogonal_character_error':float(la.norm(U@U.T-np.eye(size),ord=np.inf)),
            'ldl_norm_relative_error':float(np.max(np.abs(norm_computed/norm_exact-1))),
            'full_identity_operator_error':float(identity_error),
            'power_gram_abs_condition':float(np.max(np.abs(gram_diag))/np.min(np.abs(gram_diag))),
            'rank':norm_result}

if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--degrees',type=int,nargs='+',default=list(range(1,19)))
    parser.add_argument('--theta',type=float,default=1.3)
    parser.add_argument('--metric',choices=['absolute','hall','radial'],default='absolute')
    parser.add_argument('--max-rank',type=int)
    parser.add_argument('--output',type=Path,default=Path(__file__).with_suffix('.json'))
    args=parser.parse_args()
    p=np.exp(-3*args.theta/51-1j*5*np.pi/102)
    result={'theta':args.theta,'L':50,'p':{'real':float(p.real),'imag':float(p.imag)},
            'arithmetic':'complex128; finite-degree norm estimates with explicit bilinear residual checks',
            'case':[]}
    for d in args.degrees:
        case=degree_result(d,p,args.metric,args.max_rank)
        result['case'].append(case)
        result['max_rss_bytes_macos']=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
        args.output.write_text(json.dumps(result,indent=2)+'\n')
        print(json.dumps(case),flush=True)
