import cmath
import itertools
import math
import numpy as np


def partition(n, cap=None):
    if n == 0:
        yield ()
        return
    for a in range(min(n, cap or n), 0, -1):
        for tail in partition(n-a, a):
            yield (a,)+tail


def composition(n):
    if not n:
        yield ()
    for a in range(1,n+1):
        for tail in composition(n-a):
            yield (a,)+tail


def box(lam):
    return [(i,j) for j,a in enumerate(lam) for i in range(a)]


def corner(lam):
    b=set(box(lam))
    rem=[(i,j) for i,j in b if (i+1,j) not in b and (i,j+1) not in b]
    add=[]
    for j in range(len(lam)+1):
        i=lam[j] if j<len(lam) else 0
        if j==0 or i<lam[j-1]:
            add.append((i,j))
    return add,rem


def content(s,t,u):
    return t**s[0]*u**s[1]


def residue(lam,a,t,u):
    add,rem=corner(lam)
    x=content(a,t,u)
    top=(1-1/x)*(1-1/(t*u*x))
    for b in rem:
        y=content(b,t,u)
        top*= (1-t*u*y/x)*(1-y/x)
    bot=1
    for b in add:
        y=content(b,t,u)
        if b!=a:
            bot*=1-y/x
        bot*=1-y/(t*u*x)
    return top/bot


def cluster(lam,t,u):
    c=(1-t*u)/((1-t)*(1-u))
    e=1
    prod=1-t*u
    b=box(lam)
    for i,j in b:
        arm=lam[j]-i-1
        leg=sum(a>i for a in lam)-j-1
        e*=(1-t**(arm+1)*u**(-leg))*(1-t**(-arm)*u**(leg+1))
        if i or j:
            x=t**i*u**j
            prod*=(1-1/x)*(1-t*u*x)
    return prod/(c**len(b)*e)


def W(x,t,u):
    return (1-x)*(1-t*u*x)/((1-t*x)*(1-u*x))


def source(v):
    p=sum(v)
    q=sum(1/z for z in v)
    p2=sum(z*z for z in v)
    q2=sum(1/(z*z) for z in v)
    return 1+0.17*p*q+0.03*p2*q2


def integrate(lams,t,u,h,grid,packed=True):
    sizes=[sum(l) for l in lams]
    n=sum(sizes)
    k=len(lams)
    if packed:
        prev=0
        radii=[]
        for ell in sizes:
            radii.append(math.exp(-h*(prev+ell/2-n/2)/n))
            prev+=ell
    else:
        radii=[1]*k
    if k==1:
        centers=[radii[0]]
    else:
        angles=np.arange(grid)*2*np.pi/grid
        phase=np.exp(1j*angles)
        meshes=np.meshgrid(*([phase]*(k-1)),indexing='ij')
        centers=[radii[0]]+[r*z for r,z in zip(radii[1:],meshes)]
    clusters=[[v*content(b,t,u) for b in box(lam)] for v,lam in zip(centers,lams)]
    values=[v for cl in clusters for v in cl]
    f=source(values)
    for a in range(k):
        for b in range(a+1,k):
            for x in clusters[a]:
                for y in clusters[b]:
                    f=f*W(x/y,t,u)*W(y/x,t,u)
    return np.mean(f)


def main():
    t=.983*cmath.exp(.73j)
    u=.977*cmath.exp(.51j)
    maxerr=0.
    for n in range(1,7):
        for lam in partition(n):
            for a in corner(lam)[0]:
                new=list(lam)
                i,j=a
                if j==len(new): new.append(1)
                else: new[j]+=1
                old=cluster(lam,t,u)*residue(lam,a,t,u)
                direct=cluster(tuple(new),t,u)
                maxerr=max(maxerr,abs(old-direct)/max(1,abs(direct)))
    print('corner/hook weight relative error',maxerr)
    c=(1-t*u)/((1-t)*(1-u))
    maxrank=9
    basic=[1+0j]
    dressed=[1+0j]
    exact=[1+0j]
    key=-(1-t)*(1-u)*(1+1/(t*u))
    sums=[0j]
    moments=[0j]
    pure_error=0.
    first_error=0.
    for n in range(1,maxrank+1):
        weights=[]
        marked=[]
        for lam in partition(n):
            weight=cluster(lam,t,u)
            values=[content(s,t,u) for s in box(lam)]
            d=sum(values)*sum(1/x for x in values)
            weights.append(weight)
            marked.append(weight*(1+key*d))
        sums.append(sum(weights))
        moments.append(sum(marked))
        basic.append(sum(sums[k]*basic[n-k] for k in range(1,n+1))/n)
        dressed.append(sum(moments[k]*dressed[n-k] for k in range(1,n+1))/n)
        exact.append(sum((1-(t*u)**k)/((1-t**k)*(1-u**k))*exact[n-k] for k in range(1,n+1))/n)
        first_exact=c*sum((t*u)**(r-1)*exact[n-r] for r in range(1,n+1))
        first_group=c**n*(dressed[n]-basic[n])/key
        pure_error=max(pure_error,abs(c**n*basic[n]-exact[n])/max(1,abs(exact[n])))
        first_error=max(first_error,abs(first_group-first_exact)/max(1,abs(first_exact)))
    print('pure grand coefficient relative error through rank',maxrank,pure_error)
    print('first trace insertion relative error through rank',maxrank,first_error)
    h=.6
    for n in [2,3]:
        original=c**n/math.factorial(n)*integrate([(1,)]*n,t,u,h,2048,packed=False)
        terms=[]
        for sizes in composition(n):
            denom=1
            rem=n
            for ell in sizes:
                denom*=rem
                rem-=ell
            for lams in itertools.product(*(list(partition(ell)) for ell in sizes)):
                coeff=c**n/denom
                for lam in lams:
                    coeff*=cluster(lam,t,u)
                terms.append(coeff*integrate(lams,t,u,h,256))
        grouped=sum(terms)
        print('rank',n,'original',original,'grouped',grouped,'relative error',abs(original-grouped)/max(1,abs(original)))


if __name__=='__main__':
    main()
