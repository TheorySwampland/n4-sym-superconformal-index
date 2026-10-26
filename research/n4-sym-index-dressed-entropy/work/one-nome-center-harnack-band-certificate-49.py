"""Outward Harnack/covariance certificate on r in [0.6999,0.7001].

Run: uv run --with python-flint python <this-file>.
Reuses the unchanged batch-48 point witness and a fixed rank-one Gram update.
No new matrix sampling, optimizer, or radial scan is used.
"""

import json
import math
from pathlib import Path

from flint import acb, arb, arb_mat, ctx

ctx.prec=256
work=Path(__file__).parent
point=json.loads((work/'one-nome-center-covariance-nystrom-48.json').read_text())
old_certificate=json.loads((work/'one-nome-center-covariance-interval-certificate-48.json').read_text())
base_gram=json.loads((work/'one-nome-center-covariance-gram-48.json').read_text())
update=json.loads((work/'one-nome-center-covariance-gram-49.json').read_text())
profile=json.loads((work/'one-nome-vector-column-tail-interval-49.json').read_text())
J,M=point['J'],point['M']
assert (J,M)==(192,24)
assert profile['profile_center_speed_upper']<1.115
HALF_WIDTH=arb(1)/10000
PATH_LENGTH=arb(223)/2000000
DISK_RADIUS=arb(7)/2000
HARNACK=(DISK_RADIUS-PATH_LENGTH)/(DISK_RADIUS+PATH_LENGTH)
ALPHA=arb(1)/20
TARGET=-arb(1)/10
LINEAR_DERIVATIVE_ORDER=64

def up_float(value):
    return math.nextafter(float(value.upper()),math.inf)

def upper(value):
    return arb(up_float(value))

def diagonal(n,value):
    return arb_mat([[value if i==j else 0 for j in range(n)] for i in range(n)])

def ldl_positive(matrix):
    n=matrix.nrows()
    lower=[[arb(0) for _ in range(n)] for _ in range(n)]
    pivots=[]
    for j in range(n):
        pivot=matrix[j,j]-sum((lower[j][k]**2*pivots[k] for k in range(j)),arb(0))
        assert pivot>0,('LDL pivot',j,str(pivot))
        pivots.append(pivot)
        for i in range(j+1,n):
            lower[i][j]=(matrix[i,j]-sum((lower[i][k]*lower[j][k]*pivots[k]
                                        for k in range(j)),arb(0)))/pivot
    return min(float(value.lower()) for value in pivots)

theta=arb(13)/10
p=acb(-theta/17,-5*arb.pi()/102).exp()
q=p**50
xi=acb(0,(-theta).exp())
P,Q,X=abs(p),abs(q),abs(xi)
f1=(3*xi-3*xi**2-p-q+2*p*q)/((1-p)*(1-q))
psi0=-(1-f1).arg()/2
r0=arb(7)/10
s=psi0.sin()
phase=(s*(1-r0*r0)/((1-r0*r0)**2+(2*r0*s/(arb(49)/100))**2).sqrt()).asin()
c0=acb(r0*phase.cos(),r0*phase.sin())
real_interval=profile['profile_center_real_interval']
imag_interval=profile['profile_center_imaginary_interval']
c=acb(arb(real_interval[0]).union(arb(real_interval[1])),
      arb(imag_interval[0]).union(arb(imag_interval[1])))
rmax=arb(7001)/10000
one_minus_lower=arb(math.nextafter(float(abs(1-c*c).lower()),-math.inf))
assert one_minus_lower>0
one_minus_upper=upper(abs(1-c*c))
circle_height=upper(2*arb(imag_interval[1])/(1-rmax*rmax))
circle_radius=(1+circle_height**2).sqrt()
circle_outer=circle_radius+circle_height
disk_height=2*(c0.imag+DISK_RADIUS)/(1-(r0+DISK_RADIUS)**2)
nesting=(theta/34).sinh()/(5*arb.pi()/204).sin()
assert disk_height<nesting

# Exact Dirichlet norms of powers of M_c depend only on its image circle.
def power_norm(order):
    if order==0:
        return arb(0)
    moment=sum((arb(math.comb(order-1,j)**2)*circle_height**(2*(order-1-j))
                *circle_radius**(2*j+2)/(j+1) for j in range(order)),arb(0))
    return order*moment.sqrt()

nu=[power_norm(m) for m in range(102)]
remaining_derivative=arb(0)
for m in range(1,101):
    gm=3*(xi**m-xi**(2*m))/((1-p**m)*(1-q**m))-q**m/(1-q**m)
    remaining_derivative += 2*abs(gm)*nu[m]*(nu[m-1]+nu[m+1])/one_minus_lower

def quadratic_tail(z,sign):
    """sum_{m>=101} m(m+sign) z^m, with sign in {-1,1}."""
    assert z<1
    n=101
    return z**n*(n*(n+sign)/(1-z)+(2*n+sign)*z/(1-z)**2
                  +z*(1+z)/(1-z)**3)

def derivative_tail(z):
    return quadratic_tail(z,-1)/circle_outer**3+quadratic_tail(z,1)/circle_outer

remaining_derivative += 2*circle_radius**2/one_minus_lower*(
    3*(derivative_tail(X*circle_outer**2)+derivative_tail(X*X*circle_outer**2))
      /((1-P**101)*(1-Q**101))
    +derivative_tail(Q*circle_outer**2)/(1-Q**101))
remaining_derivative=upper(remaining_derivative)

# Complete derivative of the linear vector. The O(A) formulas prevent
# interval dependency from assigning a non-decaying error to small factors.
factors=[(p**n,-1) for n in range(1,221)]
factors += [(q**n,-1) for n in range(1,4)]
for power,multiplicity in ((1,3),(2,-3)):
    for b in range(4):
        for a in range(221):
            factors.append((xi**power*p**a*q**b,multiplicity))
cpower=[acb(1)]
for k in range(LINEAR_DERIVATIVE_ORDER):
    cpower.append(cpower[-1]*c)
linear_derivative=[acb(0) for _ in range(LINEAR_DERIVATIVE_ORDER+1)]
for k in range(2,LINEAR_DERIVATIVE_ORDER+1):
    linear_derivative[k]=(-1)**k*arb(k).sqrt()*cpower[k-1]

def derivative_power_tail(radius):
    order=LINEAR_DERIVATIVE_ORDER
    return (radius**(2*order)*((order+1)-order*radius*radius)/(1-radius*radius)**2).sqrt()

linear_derivative_tail=derivative_power_tail(rmax)
for a,multiplicity in factors:
    d=c*(1-a)/(1-a*c*c)
    difference=-c*a*(1-c*c)/(1-a*c*c)
    derivative_minus_one=a*(-1+3*c*c-a*c*c*(1+c*c))/(1-a*c*c)**2
    ratio_difference=-a*(1-c*c)/(1-a*c*c)
    ratio_log=ratio_difference.log1p()
    for n in range(LINEAR_DERIVATIVE_ORDER):
        k=n+1
        if k>=2:
            dpower=d**n
            power_difference=cpower[n]*(n*ratio_log).expm1()
            linear_derivative[k] += (multiplicity*(-1)**k*arb(k).sqrt()
                                      *(dpower*derivative_minus_one+power_difference))
    da=upper(abs(d))
    assert da<1
    linear_derivative_tail += abs(multiplicity)*(
        abs(1+derivative_minus_one)*derivative_power_tail(da)+derivative_power_tail(rmax))
linear_derivative_bound=sum((upper(abs(linear_derivative[k]))**2
                             for k in range(2,LINEAR_DERIVATIVE_ORDER+1)),arb(0)).sqrt()

omitted_sum=(P**221/(1-P)+Q**4/(1-Q)
             +3*(X+X*X)*(P**221+Q**4)/((1-P)*(1-Q)))
a_max=upper(max([P**221,Q**4,X*P**221,X*Q**4],key=lambda a:float(a.mid())))
d_small=rmax*(1+a_max)/(1-a_max*rmax*rmax)
assert d_small<1
difference_per_a=rmax*one_minus_upper/(1-a_max*rmax*rmax)
derivative_difference_per_a=(1+3*rmax*rmax+a_max*rmax*rmax*(1+rmax*rmax))/(1-a_max*rmax*rmax)**2
small_derivative=(derivative_difference_per_a*(1/(1-d_small*d_small)**2-1).sqrt()
                  +difference_per_a*(2*(1+2*d_small*d_small)/(1-d_small*d_small)**4).sqrt())
linear_derivative_bound=upper(linear_derivative_bound+linear_derivative_tail+omitted_sum*small_derivative)

# Point linear error from the unchanged 48 truncation, with every omitted
# physical factor. The retained k>192 tail is negligible but included.
point_linear_tail=(r0**(2*(J+1))/((J+1)*(1-r0*r0))).sqrt()
for a,multiplicity in factors:
    d0=c0*(1-a)/(1-a*c0*c0)
    da=abs(d0)
    point_linear_tail += abs(multiplicity)*(da**(J+1)/((J+1)*(1-da*da)).sqrt()
                          +r0**(J+1)/((J+1)*(1-r0*r0)).sqrt())
point_d_small=r0*(1+a_max)/(1-a_max*r0*r0)
point_linear_per_a=r0*abs(1-c0*c0)/(1-a_max*r0*r0)*(1/(1-point_d_small**2)**2-1).sqrt()
point_linear_error=point_linear_tail+omitted_sum*point_linear_per_a+arb('1e-14')
linear_error=upper(point_linear_error+linear_derivative_bound*PATH_LENGTH)

scalar=(1-c0*c0).log()
scalar_derivative=-2*c/(1-c*c)
for m in range(1,101):
    fm=(3*xi**m-3*xi**(2*m)-p**m-q**m+2*p**m*q**m)/((1-p**m)*(1-q**m))
    scalar += fm*c0**(2*m)/m
    scalar_derivative += 2*fm*c**(2*m-1)
scalar_tail=30*r0**202/(101*(1-r0*r0))
scalar_derivative_bound=upper(abs(scalar_derivative)+60*rmax**201/(1-rmax*rmax))
scalar_variation=scalar_derivative_bound*PATH_LENGTH

operator_error=upper(arb(old_certificate['point_operator_error_upper'])
                     +remaining_derivative*PATH_LENGTH)
print('uniform derivative bound',json.dumps({'remaining':up_float(remaining_derivative),
      'linear':up_float(linear_derivative_bound),'scalar':up_float(scalar_derivative_bound),
      'operator_error':up_float(operator_error),'linear_error':up_float(linear_error)}),flush=True)

F=arb_mat(point['F'])
Bpp=arb_mat([[(F[i,j]+F[j,i])/2 for j in range(M)] for i in range(M)])
N=F*(Bpp+diagonal(M,arb('1e-5'))).inv()*F.transpose()
N=(N+N.transpose())/2
R=arb_mat(point['remaining'])
R=(R+R.transpose())/2
G=arb_mat([[arb(value)/base_gram['denominator'] for value in row]
           for row in base_gram['integer_matrix']])
u=[arb(value)/update['direction_denominator'] for value in update['direction_integer']]
weight=arb(update['weight_numerator'])/update['weight_denominator']
assert weight>0
for i in range(M):
    for j in range(M):
        G[i,j] += weight*u[i]*u[j]
q0=sum((G[k-1,k-1]/k for k in range(1,M+1)),arb(0))
eta=[arb(n).sqrt()*sum((G[k-1,k+n-1]/arb(k*(k+n)).sqrt()
                       for k in range(1,M-n+1)),arb(0)) for n in range(2,J+1)]
A=arb_mat([[(arb('0.5')-operator_error if i==j else arb(0))
             -R[i+1,j+1]+HARNACK*N[i+1,j+1]
             +(G[i+1,j+1] if i<M-1 and j<M-1 else arb(0))
             for j in range(J-1)] for i in range(J-1)])
assert arb('0.5')-operator_error>ALPHA
pivot=ldl_positive(A-diagonal(J-1,ALPHA))
source=arb_mat([[arb(point['tau'][i])+eta[i]] for i in range(J-1)])
quadratic=(source.transpose()*A.solve(source))[0,0]
assert quadratic>0
source_rate=(quadratic.sqrt()+linear_error/ALPHA.sqrt())**2
rate=scalar.real+scalar_tail+scalar_variation+q0+source_rate
assert rate<TARGET,str(rate)

result={
 'status':'Successful outward full-mode covariance certificate on the actual profile interval [0.6999,0.7001].',
 'precision_bits':ctx.prec,'radial_center':'7/10','radial_half_width':'1/10000',
 'rate_claim':'-1/10','rate_upper':up_float(rate),'gaussian_gap_lower':'1/20',
 'harnack_disk_radius':'7/2000','path_length_upper':'223/2000000','harnack_factor':'6777/7223',
 'harnack_disk_height_upper':up_float(disk_height),
 'nesting_threshold_lower':math.nextafter(float(nesting.lower()),-math.inf),
 'remaining_kernel_derivative_upper':up_float(remaining_derivative),
 'complete_linear_derivative_upper':up_float(linear_derivative_bound),
 'complete_scalar_derivative_upper':up_float(scalar_derivative_bound),
 'total_operator_error_upper':up_float(operator_error),'complete_linear_error_upper':up_float(linear_error),
 'scalar_variation_upper':up_float(scalar_variation),'covariance_constant_upper':up_float(q0),
 'finite_quadratic_upper':up_float(quadratic),'complete_source_rate_upper':up_float(source_rate),
 'positive_LDL_pivot_lower':pivot,
 'linear_derivative_mode_cutoff':LINEAR_DERIVATIVE_ORDER,
 'scope':'Every centered complex moment and every physical source mode; unchanged 48 point certificate is reused, no numerical grid replaces the interval.',
}
Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2),flush=True)
