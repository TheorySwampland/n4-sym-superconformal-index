#!/usr/bin/env python3
"""Certified rational extension of exact balanced-index scalar rows.

The theorem in exact-projection-probe-30.md supplies deg P=(2N+1)K
for [t^K] I_N(z²,t,t,zt)=P(z)/prod_{d=2}^N(1-z^{2d}).
"""
import json
import math
import time
from pathlib import Path

BASE=Path(__file__).resolve().parent

def denominator(n):
    out={0:1}
    for d in range(2,n+1):
        new=out.copy()
        for l,v in out.items():new[l+2*d]=new.get(l+2*d,0)-v
        out={l:v for l,v in new.items() if v}
    return out

def extend(seed,n,k,known,max_l):
    bound=(2*n+1)*k
    if bound>known:raise ValueError('Insufficient seed for proved numerator-degree bound')
    den=denominator(n)
    p=[sum(v*seed.get((l-d,k),0) for d,v in den.items() if d<=l)
       for l in range(known+1)]
    assert all(v==0 for v in p[bound+1:])
    assert p[bound]==k+1
    out=[]
    for l in range(max_l+1):
        value=(p[l] if l<=bound else 0)
        value-=sum(v*out[l-d] for d,v in den.items() if 0<d<=l)
        out.append(value)
    assert all(out[l]==seed.get((l,k),0) for l in range(min(known,max_l)+1))
    return p[:bound+1],out

def dressed(b):
    if b==0:return {'s':1.,'onset_a':.5,'entropy':0.}
    lo,hi=1.,1.+2*b
    for _ in range(80):
        s=(lo+hi)/2
        if (s*s*s-s)/2<b:lo=s
        else:hi=s
    s=(lo+hi)/2
    return {'s':s,'onset_a':s**3/2,
            'entropy':math.pi/2*(s-1)*math.sqrt((s+1)*(3*s-1))}

def ordinary(a,b):
    if b==0:return 0.
    assert a>b
    c=a-b
    def sheet(q):
        j=b-q;x=c+q;area=2*x*q+q*q-j
        return x*q*q+j*j/2-(x+2*q+.5)*area
    lo,hi=0.,b
    for _ in range(80):
        q=(lo+hi)/2
        if sheet(q)>0:lo=q
        else:hi=q
    q=(lo+hi)/2;j=b-q;x=c+q
    return 2*math.pi*math.sqrt(2*x*q+q*q-j)

def root_order(p,root):
    order=0
    while len(p)>1 and sum(v*root**i for i,v in enumerate(p))==0:
        quotient=[0]*(len(p)-1)
        quotient[-1]=p[-1]
        for i in range(len(quotient)-2,-1,-1):
            quotient[i]=p[i+1]+root*quotient[i+1]
        assert p[0]+root*quotient[0]==0
        p=quotient
        order+=1
    return {'order':order,'deflated_value':sum(v*root**i for i,v in enumerate(p))}

if __name__=='__main__':
    started=time.monotonic()
    data=json.loads((BASE/'exact-balanced-projection-30.json').read_text())
    known=data['parameters']['max_l']
    numerator={}
    check_count=0
    probe=[]
    max_l=600
    for nstr,rows in data['coefficient']['balanced'].items():
        n=int(nstr)
        if n==1:continue
        seed={(l,k):v for l,k,v in rows}
        numerator[nstr]={}
        extended={}
        for k in range(min(data['parameters']['max_k'],known//(2*n+1))+1):
            p,out=extend(seed,n,k,known,max_l)
            numerator[nstr][str(k)]=p
            extended[k]=out
            check_count+=1
        k=round(n*n/9)
        if k not in extended:continue
        for a in [.7,1.,2.,4.,8.]:
            l=round(2*a*n*n)
            if l+2>max_l:continue
            values=extended[k][l-2:l+3]
            peak=max(map(abs,values))
            b=k/(2*n*n)
            probe.append({'n':n,'target_a':a,'l':l,'k':k,'b_rounded':b,
                          'coefficient':extended[k][l],
                          'five_scalar_coefficient':values,
                          'five_scalar_peak':peak,
                          'log1p_peak_over_n2':math.log1p(peak)/(n*n),
                          'dressed_cap_rounded':dressed(b)['entropy'],
                          'ordinary_cap_rounded':ordinary(l/(2*n*n),b)})
    answer={'seed':'exact-balanced-projection-30.json','extension_max_l':max_l,
            'elapsed_seconds':time.monotonic()-started,'complete_rows':check_count,
            'degree_leading_coefficient_check':'degree=(2N+1)K; leading coefficient=K+1',
            'numerator':numerator,'probe':probe,
            'n6_k4_numerator_root_certificate':
                {str(root):root_order(numerator['6']['4'],root) for root in [1,-1]},
            'fixed_ray':{'a':2,'b':1/18,'dressed':dressed(1/18),'ordinary':ordinary(2,1/18)}}
    (BASE/'exact-scalar-extension-30.json').write_text(json.dumps(answer,indent=2)+'\n')
    print(json.dumps({k:v for k,v in answer.items() if k not in ['numerator','probe']},indent=2))
    for row in probe:
        if row['target_a']==2:print(json.dumps(row))
