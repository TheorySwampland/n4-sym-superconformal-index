"""Uniform Pieri reduction for the complete (a,2,1) derivative vector."""
import sympy as s
a,h,u,t=s.symbols('a h u t')
L=1-h; c=1+h
def qint_shift(k): return (1-h**k*t)/L
def hook_two(arm,power):
    x=arm*(arm-1)/2; X=x+arm*c
    upper=(1-h**2*power)/L
    P=(arm+1+h-upper)/L
    Q=(upper-h*power*(arm+1+h))/L
    alpha=((X-P)+(X+c-Q)*u+(P-power*X)*u**2+(Q-power*(X+c))*u**3)/L
    qa=(1-power)/L
    w=arm+(arm-h*qa)*u+(qa-arm*power)*u**2-arm*power*u**3
    return alpha,h*alpha+c*w
A,B=hook_two(a,t)
Ap,Bp=hook_two(a+1,h*t)
x=(a+1)*a*(a-1)/6; y=a*(a+1)/2; z=a+1
GA=(1+u+u**2)*((1+u)*x+c*(1+u)*y+c*u*z)
GB=(1+u+u**2)*(h*(1+u)*x+c*(1+u)*y+c*z)
A3=((1-t*u**3)*GA-(1-u**3)*Ap)/L
B3=((1-t*u**3)*GB-(1-u**3)*Bp)/L
ep=(1-u)*(1-t*u**3/h)/((1-t*u**3)*(1-t*u/h))
em=(1-u**2)*(1-t/h)/((1-t*u/h)*(1-h*u**2))
eb=(1-h)*(1-t*u**2)/((1-h*u**2)*(1-t*u**3))
qa=(1-t)/L
# Output normalized by F=[a-2]_h!, rather than Gamma_a.
scale=(1-t/h)/(L*c)
AA=s.cancel(scale*((A+B)+(a+1)*A-ep*qa*Ap-eb*A3)/em)
BB=s.cancel(scale*((A+B)+(a+1)*B-ep*qa*Bp-eb*B3)/em)
Delta=s.factor(BB-h*AA)
print('B-hA, divided by [a-2]_h! =',Delta)
print('A denominator:',s.factor(s.denom(AA)))
print('A u-degree:',s.degree(s.numer(AA),u))
print('B u-degree:',s.degree(s.numer(BB),u))
with open(__file__.replace('.py','.txt'),'w') as out:
    out.write('A/F = '+str(AA)+'\nB/F = '+str(BB)+'\nDelta/F = '+str(Delta)+'\n')
