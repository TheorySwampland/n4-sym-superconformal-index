#!/usr/bin/env python3
"""Exact full-bath normalized native packets from source-marked Haar moments.

S_Nr=(h;h)_inf^-1 sum_lambda f_lambda/z_lambda H_N(lambda union 1^r),
f_m=(q^m+u^m-q^mu^m-h^m)/(1-h^m).
This checks S_Nr/(1-h)^(2r), with no source factorial.
"""
import argparse
import functools
import hashlib
import json
import math
import resource
import time
from pathlib import Path

@functools.lru_cache(None)
def partitions(n,cap):
    if not n:return ((),)
    return tuple((j,)+tail for j in range(min(n,cap),0,-1)
                 for tail in partitions(n-j,j))

@functools.lru_cache(None)
def bounded_shapes(n,slots,cap):
    if not n:return ((),)
    if not slots:return ()
    return tuple((j,)+tail for j in range(min(n,cap),(n+slots-1)//slots-1,-1)
                 for tail in bounded_shapes(n-j,slots-1,j))

@functools.lru_cache(None)
def hooks(shape,m):
    length=len(shape);beta=tuple(v+length-1-i for i,v in enumerate(shape));occupied=set(beta)
    answer=[]
    for b in beta:
        target=b-m
        if target<0 or target in occupied:continue
        height=sum(target<x<b for x in beta)
        updated=sorted((occupied-{b})|{target},reverse=True)
        smaller=tuple(x-(length-1-i) for i,x in enumerate(updated) if x>length-1-i)
        answer.append((smaller,(-1)**height))
    return tuple(answer)

@functools.lru_cache(None)
def dimension(shape):
    denominator=1
    for i,row in enumerate(shape):
        for j in range(row):
            denominator*=row-j+sum(v>j for v in shape[i+1:])
    return math.factorial(sum(shape))//denominator

@functools.lru_cache(maxsize=700000)
def character(shape,cycles):
    if not cycles:return int(not shape)
    if cycles[0]==1:return dimension(shape)
    if len(shape)==1:return 1
    return sum(sign*character(smaller,cycles[1:]) for smaller,sign in hooks(shape,cycles[0]))

@functools.lru_cache(maxsize=100000)
def moments(cycles,max_rank):
    buckets=[0]*(max_rank+1)
    n=sum(cycles)
    if not n:return (1,)*max_rank
    for shape in bounded_shapes(n,max_rank,n):
        chi=character(shape,cycles)
        buckets[len(shape)]+=chi*chi
    running=0;out=[]
    for rank in range(1,max_rank+1):
        running+=buckets[rank];out.append(running)
    return tuple(out)

def centralizer(cycles):
    value=1
    for m in set(cycles):
        k=cycles.count(m);value*=m**k*math.factorial(k)
    return value

def multiply(left,right,bounds):
    result={}
    for a,x in left.items():
        for b,y in right.items():
            key=(a[0]+b[0],a[1]+b[1],a[2]+b[2])
            if all(key[i]<=bounds[i] for i in range(3)):
                result[key]=result.get(key,0)+x*y
    return {k:v for k,v in result.items() if v}

def letter(m,bounds):
    numerator={(m,0,0):1,(0,m,0):1,(m,m,0):-1,(0,0,m):-1}
    return multiply(numerator,{(0,0,j*m):1 for j in range(bounds[2]//m+1)},bounds)

def scalar_normalizer(hmax,source):
    result=[0]*(hmax+1);result[0]=1
    for m in range(1,hmax+1):
        for k in range(m,hmax+1):result[k]+=result[k-m]
    for _ in range(2*source):
        for k in range(1,hmax+1):result[k]+=result[k-1]
    return result

def compute(ranks,sources,bounds):
    started=time.monotonic();maximum=sum(bounds);den=math.factorial(maximum)
    maxrank=max(ranks);maxcycle=max(bounds)
    accum={(rank,source):{} for rank in ranks for source in sources}
    polys={():{(0,0,0):1}}
    letters={m:letter(m,bounds) for m in range(1,maxcycle+1)}
    used=0
    for degree in range(maximum+1):
        for cycles in partitions(degree,maxcycle):
            if cycles:
                poly=multiply(letters[cycles[0]],polys[cycles[1:]],bounds)
                polys[cycles]=poly
            else:poly=polys[()]
            if not poly:continue
            used+=1;scale=den//centralizer(cycles)
            for source in sources:
                hs=moments(cycles+(1,)*source,maxrank)
                for rank in ranks:
                    weight=scale*hs[rank-1];target=accum[rank,source]
                    for pos,value in poly.items():target[pos]=target.get(pos,0)+weight*value
        if degree%2==0 or degree==maximum:
            print(json.dumps({'degree':degree,'seconds':time.monotonic()-started,'partitions_used':used,
                              'character_cache':character.cache_info()._asdict(),
                              'rss_bytes_macos':resource.getrusage(resource.RUSAGE_SELF).ru_maxrss}),flush=True)
    cases=[]
    for (rank,source),raw in accum.items():
        assert all(v%den==0 for v in raw.values())
        raw={p:v//den for p,v in raw.items()}
        normalizer=scalar_normalizer(bounds[2],source)
        rows=[]
        for q in range(bounds[0]+1):
            for u in range(bounds[1]+1):
                for h in range(bounds[2]+1):
                    value=sum(normalizer[j]*raw.get((q,u,h-j),0) for j in range(h+1))
                    rows.append([q,u,h,value])
        assert rows[0][3]==moments((1,)*source,maxrank)[rank-1]
        lookup={(q,u,h):v for q,u,h,v in rows}
        assert all(lookup[q,u,h]==lookup[u,q,h]
                   for q in range(min(bounds[:2])+1) for u in range(min(bounds[:2])+1)
                   for h in range(bounds[2]+1))
        negatives=[r for r in rows if r[3]<0]
        case={'rank':rank,'source_degree':source,'coefficient_count':len(rows),
              'negative_count':len(negatives),'first_negative':negatives[:20],
              'minimum':min(r[3] for r in rows),'maximum':max(r[3] for r in rows),
              'coefficient_sha256':hashlib.sha256(json.dumps(rows,separators=(',',':')).encode()).hexdigest(),
              'coefficient':rows}
        cases.append(case)
        if negatives:print(json.dumps({'NEGATIVE':case}),flush=True)
    return {'normalization':'F_Nr=(h;h)_infinity^-1 (1-h)^(-2r) Haar[X1^r PE[f Xm]]',
            'method':'Full Haar character sum with r additional fixed points; no independent bath cutoff.',
            'bounds_q_u_h':bounds,'ranks':ranks,'source_degrees':sources,
            'elapsed_seconds':time.monotonic()-started,'max_rss_bytes_macos':resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
            'partitions_used':used,'case':cases}

if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--ranks',type=int,nargs='+',default=[4,5,6])
    parser.add_argument('--sources',type=int,nargs='+',default=[1,2,4,8,12])
    parser.add_argument('--bounds',type=int,nargs=3,default=[6,3,6])
    parser.add_argument('--output',type=Path,default=Path(__file__).with_suffix('.json'))
    args=parser.parse_args()
    result=compute(args.ranks,args.sources,args.bounds)
    args.output.write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({k:v for k,v in result.items() if k!='case'}),flush=True)
    print(json.dumps([{k:v for k,v in case.items() if k!='coefficient'} for case in result['case']]),flush=True)
