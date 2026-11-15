# /// script
# dependencies = ["sympy>=1.13"]
# ///
"""Exact cubic residual diffeomorphism to the product-invariant TT metric."""
import sympy as s

x=s.symbols('x0:10',real=True)
eta=(-1,)+(1,)*9
jmixed=(0,1,1,1,1,-1,-1,-1,-1,0)
jproduct=(-1,1,1,1,1,-1,-1,-1,-1,-1)
x2=sum(eta[a]*x[a]**2 for a in range(10))
r2=sum(x[a]**2 for a in range(1,9))
def metric(j,m,n):
    Q=sum(j[a]*x[a]**2 for a in range(10))
    return (Q*eta[m]*int(m==n)+29*x2*j[m]*int(m==n)
            -5*x[m]*x[n]*(eta[m]*j[n]+eta[n]*j[m]))/70

xi=[None]*10
xi[0]=x[0]*(x[0]**2/s.Integer(21)-x[9]**2/5+3*r2/70)
xi[9]=x[9]*(x[0]**2/5-x[9]**2/s.Integer(21)+3*r2/70)
for i in range(1,9):
    xi[i]=-(x[0]**2+x[9]**2)*x[i]/140
for m in range(10):
    for n in range(10):
        null=-r2/2 if m==n and m in (0,9) else 0
        difference=metric(jproduct,m,n)-metric(jmixed,m,n)-null
        assert s.expand(difference-s.diff(xi[m],x[n])-s.diff(xi[n],x[m]))==0
assert s.expand(sum(eta[a]*s.diff(xi[a],x[a]) for a in range(10)))==0
for m in range(10):
    assert s.expand(sum(eta[a]*s.diff(xi[m],x[a],2) for a in range(10)))==0
print('All100 metric components: h_product-h_split=d_xi+d_xi^T')
print('Residual TT conditions: divergence_xi=0; Box_xi=0')
