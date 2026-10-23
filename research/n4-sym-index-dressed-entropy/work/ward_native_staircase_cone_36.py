"""Exact Pieri construction and polynomial matching for endpoint (3,2,1)."""
import json
from pathlib import Path
import sympy as s
h,u=s.symbols('h u')
def qi(n): return sum(h**j for j in range(n))
def qfact(n): return s.prod(qi(j) for j in range(1,n+1))
def cb(n,k): return s.binomial(n,k) if n>=0 and 0<=k<=n else s.Integer(0)
def two_row(a):
    c=1+h; F=qfact(a-2); QK=qi(a-1); k=h**(a-1)
    P=sum((a-1-j)*h**j for j in range(a-1)); Pm=P-QK
    Q=sum((j+1)*h**j for j in range(a-1))
    C=F*((c*QK-k)*Pm+c*QK**2+u*(c*QK*Q+h*k*Pm))
    S=F*k*(2*Pm+c*QK+u*c*Q)
    T=[s.Integer(0)]*3
    for d in range(a-1):
        m=a-d-2
        vals=[d*m*(d+m+2)+cb(m+1,2)+cb(d+1,3)+d,
              s.Rational((d+1)*(d+2)*(3*a-d-3),6),cb(d+3,3)]
        T=[T[i]+vals[i]*h**d for i in range(3)]
    for j in range(a-1):
        d=a-1+j; m=a-j-2
        vals=[cb(m,3),(j+1)*cb(m,2)+2*cb(m+2,3)+1,
              j*m*(j+m+6)+3*cb(j+1,2)+3*j+cb(m+3,3)+cb(m+2,2)+m]
        T=[T[i]+vals[i]*h**d for i in range(3)]
    T[2]+=cb(a,2)*h**(2*a-2)
    R=s.cancel(F*(T[0]+c*u*T[1]+u**2*T[2])/c)
    return tuple(s.expand(v) for v in (C+R+u*S,C+h*R+S))
A32,B32=two_row(3); A42,B42=two_row(4)
e42=(1-u)*(1-h*u**2)/((1-h**3*u**2)*(1-h*u))
e33=(1-h)*(1-u)/((1-h*u)*(1-h**2*u))
e321=(1-h**2)*(1-h**3*u)/((1-h**3*u**2)*(1-h**2*u))
rect=qi(3)*(1+u)
A=s.Poly(s.cancel(((A32+B32)+4*A32-e42*A42-e33*rect*A32)/e321),h,u)
B=s.Poly(s.cancel(((A32+B32)+4*B32-e42*B42-e33*rect*B32)/e321),h,u)
print('A =',A.as_expr())
print('B =',B.as_expr())
print('transpose identity:',s.expand(A.as_expr()-B.as_expr().xreplace({h:u,u:h}))==0)
data={'A':[[list(k),int(v)] for k,v in A.terms()], 'B':[[list(k),int(v)] for k,v in B.terms()]}
Path(__file__).with_suffix('.json').write_text(json.dumps(data,indent=2)+'\n')

# Exact capacitated matching of the two polynomial multiplicity lists.
from collections import deque
Ac={tuple(k):int(v) for k,v in A.terms()}; Bc={tuple(k):int(v) for k,v in B.terms()}
nodes=[('src',)]+[('A',)+k for k in Ac]+[('B',)+k for k in Bc]+[('sink',)]
idx={x:i for i,x in enumerate(nodes)}; graph=[[] for _ in nodes]
def add_edge(v,w,cap):
    f=[w,cap,len(graph[w]),cap]; r=[v,0,len(graph[v]),0]
    graph[v].append(f); graph[w].append(r)
    return f
source=idx[('src',)]; sink=idx[('sink',)]
for k,v in Ac.items(): add_edge(source,idx[('A',)+k],v)
for k,v in Bc.items(): add_edge(idx[('B',)+k],sink,v)
links=[]
for (i,j),v in Ac.items():
    for target,kind,mon in [((i,j),'C',(i,j)),((i+1,j),'R',(i,j)),((i,j-1),'S',(i,j-1))]:
        if target in Bc:
            e=add_edge(idx[('A',i,j)],idx[('B',)+target],sum(Ac.values()))
            links.append((kind,mon,e))
flow=0
while True:
    lev=[-1]*len(nodes); lev[source]=0; queue=deque([source])
    while queue:
        v=queue.popleft()
        for w,cap,_,_ in graph[v]:
            if cap and lev[w]<0: lev[w]=lev[v]+1; queue.append(w)
    if lev[sink]<0: break
    pos=[0]*len(nodes)
    def dfs(v,pushed):
        if v==sink: return pushed
        while pos[v]<len(graph[v]):
            e=graph[v][pos[v]]; w,cap,rev,_=e
            if cap and lev[w]==lev[v]+1:
                d=dfs(w,min(pushed,cap))
                if d:
                    e[1]-=d; graph[w][rev][1]+=d; return d
            pos[v]+=1
        return 0
    while True:
        d=dfs(source,sum(Ac.values()))
        if not d: break
        flow+=d
cone={name:s.Integer(0) for name in ['C','R','S']}
for kind,(i,j),e in links:
    cone[kind]+=(e[3]-e[1])*h**i*u**j
print('matched multiplicity:',flow,'of',sum(Ac.values()))
for name,v in cone.items(): print(name,'=',s.expand(v))
assert flow==sum(Ac.values())==sum(Bc.values())
assert s.expand(A.as_expr()-cone['C']-cone['R']-u*cone['S'])==0
assert s.expand(B.as_expr()-cone['C']-h*cone['R']-cone['S'])==0
data.update({name:[[list(k),int(v)] for k,v in s.Poly(poly,h,u).terms()] for name,poly in cone.items()})
Path(__file__).with_suffix('.json').write_text(json.dumps(data,indent=2)+'\n')
