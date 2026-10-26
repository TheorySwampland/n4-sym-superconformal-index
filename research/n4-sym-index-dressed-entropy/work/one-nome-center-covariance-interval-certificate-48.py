"""Outward full-shape covariance certificate on an actual center-profile band.

Run: uv run --with python-flint python <this-file>.
Uses the fixed rational Gram, Arb point input, and certified vector-column tail.
No optimization, particle-rank scan, or contour grid is performed here.
"""

import json
import math
from pathlib import Path

from flint import acb, arb, arb_mat, ctx

ctx.prec = 256
work = Path(__file__).parent
point = json.loads((work/'one-nome-center-covariance-nystrom-48.json').read_text())
column = json.loads((work/'one-nome-vector-column-tail-certificate-48.json').read_text())
gram = json.loads((work/'one-nome-center-covariance-gram-48.json').read_text())
J, M = point['J'], point['M']
assert (J,M,point['p_cutoff'],point['source_cutoff']) == (192,24,220,100)
# Each entrywise conversion error is outward. A factor two absorbs the
# floating norm accumulation (all dimensions are < 40000); the absolute
# addition covers squaring any exceptionally tiny entry error.
assert 2*point['F_input_error']+1e-140 < 1e-14
assert 2*point['remaining_input_error']+1e-140 < 1e-14
assert 2*point['tau_input_error']+1e-140 < 1e-14
INPUT_ERROR = arb('1e-14')
PARAMETER_RADIUS = arb('0.001')
RADIAL_HALF_WIDTH = arb('1e-8')
ALPHA = arb('0.05')
RATE_TARGET = arb('-0.15')

def up(value):
    return math.nextafter(float(value.upper()),math.inf)

def diagonal_matrix(n,value):
    return arb_mat([[value if i==j else 0 for j in range(n)] for i in range(n)])

def ldl_positive(matrix,label):
    """Exact-ball LDL factorization: positive ball pivots prove positivity."""
    n=matrix.nrows()
    lower=[[arb(0) for _ in range(n)] for _ in range(n)]
    pivots=[]
    for j in range(n):
        pivot=matrix[j,j]-sum((lower[j][k]**2*pivots[k] for k in range(j)),arb(0))
        assert pivot>0,(label,j,str(pivot))
        pivots.append(pivot)
        lower[j][j]=arb(1)
        for i in range(j+1,n):
            numerator=matrix[i,j]-sum((lower[i][k]*lower[j][k]*pivots[k]
                                      for k in range(j)),arb(0))
            lower[i][j]=numerator/pivot
    return min(float(p.lower()) for p in pivots)

theta=arb(13)/10
p=acb(-theta/17,-5*arb.pi()/102).exp()
q=p**50
xi=acb(0,(-theta).exp())
P,Q,X=abs(p),abs(q),abs(xi)
f1=(3*xi-3*xi**2-p-q+2*p*q)/((1-p)*(1-q))
psi0=-(1-f1).arg()/2
r=arb(7)/10
phase=(psi0.sin()*(1-r*r)/((1-r*r)**2+(2*r*psi0.sin()/(arb(49)/100))**2).sqrt()).asin()
c=acb(r*phase.cos(),r*phase.sin())
rc=r+PARAMETER_RADIUS
control_height=2*(c.imag+PARAMETER_RADIUS)/(1-rc*rc)
nesting=(theta/34).sinh()/(5*arb.pi()/204).sin()
assert control_height<nesting
assert control_height<(theta/2).sinh()
one_minus_c2=abs(1-c*c)
control_one_minus_c2=one_minus_c2+2*r*PARAMETER_RADIUS+PARAMETER_RADIUS**2

factors=[(p**n,-1,False) for n in range(1,221)]
factors += [(q**n,-1,True) for n in range(1,4)]
for power,multiplicity in ((1,3),(2,-3)):
    for b in range(4):
        for a in range(221):
            factors.append((xi**power*p**a*q**b,multiplicity,True))
omitted_p=P**221/(1-P)
omitted_q=Q**4/(1-Q)
omitted_chiral=3*(X+X*X)*(P**221+Q**4)/((1-P)*(1-Q))
omitted_all=omitted_p+omitted_q+omitted_chiral
omitted_remaining=omitted_q+omitted_chiral
a_max=max([P**221,Q**4,X*P**221,X*Q**4],key=lambda a:float(a.mid()))

def small_bounds(radius,one_minus_square,largest):
    db=radius*(1+largest)/(1-largest*radius*radius)
    radius_per_a=one_minus_square**2/((1-largest*radius*radius)**2*(1-db*db))
    outer=db+largest*radius_per_a*(1+db)
    assert outer<1
    operator_per_a=radius_per_a/(1-outer*outer)
    difference_per_a=radius*one_minus_square/(1-largest*radius*radius)
    linear_per_a=difference_per_a*(1/(1-outer*outer)**2-1).sqrt()
    return operator_per_a,linear_per_a

point_op_per_a,point_linear_per_a=small_bounds(r,one_minus_c2,a_max)
control_op_per_a,control_linear_per_a=small_bounds(rc,control_one_minus_c2,a_max)
remaining_compression=arb(0)
linear_tail=(r**(2*(J+1))/((J+1)*(1-r*r))).sqrt()
MK=arb(0)
ML=(-(1-rc*rc).log()-rc*rc).sqrt()
for a,multiplicity,is_remaining in factors:
    aa=abs(a)
    d=c*(1-a)/(1-a*c*c)
    t=a*(1-c*c)**2/(1-a*c*c)**2
    da=abs(d)
    image_radius=abs(t)/(1-da*da)
    image_center=-d-t*d.conjugate()/(1-da*da)
    outer=abs(image_center)+image_radius
    assert outer<1
    if is_remaining:
        first=outer**(J+1)/(1-outer*outer).sqrt()
        second=image_radius*outer**J*(J+1-J*outer*outer).sqrt()/(1-outer*outer)
        chosen=first if float(first.mid())<float(second.mid()) else second
        remaining_compression += 2*abs(multiplicity)*chosen
    linear_tail += abs(multiplicity)*(
        da**(J+1)/((J+1)*(1-da*da)).sqrt()
        + r**(J+1)/((J+1)*(1-r*r)).sqrt())

    # The control disk is nested, so every factor has operator norm <=1.
    db=rc*abs(1-a)/(1-aa*rc*rc)
    tb=aa*control_one_minus_c2**2/(1-aa*rc*rc)**2
    norm_bound=arb(1)
    if db<1:
        rb=tb/(1-db*db)
        qb=db+rb*(1+db)
        if qb<1:
            alternative=rb/(1-qb*qb)
            if alternative<1:
                norm_bound=alternative
    MK += abs(multiplicity)*norm_bound

    derivative_bound=abs(1-a)*(1+aa*rc*rc)/(1-aa*rc*rc)**2
    d_control=da+PARAMETER_RADIUS*derivative_bound
    assert d_control<1
    norm_d=(-(1-d_control*d_control).log()-d_control*d_control).sqrt()
    norm_c=(-(1-rc*rc).log()-rc*rc).sqrt()
    bound_one=norm_d+norm_c
    max_d=d_control if float(d_control.mid())>float(rc.mid()) else rc
    difference=rc*aa*control_one_minus_c2/(1-aa*rc*rc)
    bound_two=difference*(1/(1-max_d*max_d)**2-1).sqrt()
    selected=bound_one if float(bound_one.mid())<float(bound_two.mid()) else bound_two
    ML += abs(multiplicity)*selected
remaining_compression += omitted_remaining*point_op_per_a
linear_error=linear_tail+omitted_all*point_linear_per_a+INPUT_ERROR
MK += omitted_all*control_op_per_a
ML += omitted_all*control_linear_per_a
MS=-31*(1-rc*rc).log()

# The finite remaining matrix used the first 100 original source modes.
height=2*c.imag/(1-r*r)
circle_outer=(1+height*height).sqrt()+height
dirichlet_M=one_minus_c2/(1-r*r)
def weighted_geometric_tail(u,n):
    assert u<1
    return u**(n+1)*((n+1)-n*u)/(1-u)**2
source_tail=(dirichlet_M/circle_outer)**2*(
    3*(weighted_geometric_tail(X*circle_outer**2,100)
       +weighted_geometric_tail(X*X*circle_outer**2,100))/((1-P**101)*(1-Q**101))
    +weighted_geometric_tail(Q*circle_outer**2,100)/(1-Q**101))

F=arb_mat(point['F'])
Bpp=arb_mat([[(F[i,j]+F[j,i])/2 for j in range(M)] for i in range(M)])
omitted_Bpp=arb(column['Bpp_omitted_operator_error_upper'])+INPUT_ERROR
assert omitted_Bpp<arb('1e-5')
D=Bpp+diagonal_matrix(M,arb('1e-5'))
d_pivot=ldl_positive(D-diagonal_matrix(M,arb('0.013')),'D lower bound')
f_pivot=ldl_positive(diagonal_matrix(M,10)-F.transpose()*F,'F norm upper bound')
L=D.inv()
N=F*L*F.transpose()
epsilon_F=arb(column['F_geometric_operator_error_upper'])+INPUT_ERROR
nystrom_error=(2*arb(10).sqrt()*epsilon_F+epsilon_F**2)/(arb('0.013'))
point_operator_error=nystrom_error+remaining_compression+source_tail+INPUT_ERROR

delta_c=33*RADIAL_HALF_WIDTH
assert delta_c<PARAMETER_RADIUS
variation_ratio=delta_c/(PARAMETER_RADIUS-delta_c)
operator_variation=MK*variation_ratio
linear_variation=ML*variation_ratio
scalar_variation=MS*variation_ratio
operator_error=point_operator_error+operator_variation
linear_error += linear_variation
print('scalar error budget',json.dumps({'MK':up(MK),'ML':up(ML),'point_operator_error':up(point_operator_error),
      'operator_variation':up(operator_variation),'linear_error':up(linear_error)}),flush=True)

G=arb_mat([[arb(value)/gram['denominator'] for value in row] for row in gram['integer_matrix']])
g_pivot=ldl_positive(G,'rational Gram')
q0=sum((G[k-1,k-1]/k for k in range(1,M+1)),arb(0))
eta=[arb(n).sqrt()*sum((G[k-1,k+n-1]/arb(k*(k+n)).sqrt()
                       for k in range(1,M-n+1)),arb(0)) for n in range(2,J+1)]
R=arb_mat(point['remaining'])
A=arb_mat([[(arb('0.5')-operator_error if i==j else arb(0))
             -R[i+1,j+1]+N[i+1,j+1]
             +(G[i+1,j+1] if i<M-1 and j<M-1 else arb(0))
             for j in range(J-1)] for i in range(J-1)])
assert arb('0.5')-operator_error>ALPHA
a_pivot=ldl_positive(A-diagonal_matrix(J-1,ALPHA),'full interval Gaussian gap')
s=arb_mat([[arb(point['tau'][i])+eta[i]] for i in range(J-1)])
solution=A.solve(s)
quadratic=(s.transpose()*solution)[0,0]
assert quadratic>=0
source_rate=(quadratic.sqrt()+linear_error/ALPHA.sqrt())**2
scalar=(1-c*c).log()
for m in range(1,101):
    fm=(3*xi**m-3*xi**(2*m)-p**m-q**m+2*p**m*q**m)/((1-p**m)*(1-q**m))
    scalar += fm*c**(2*m)/m
scalar_tail=30*r**202/(101*(1-r*r))
rate=scalar.real+scalar_tail+scalar_variation+q0+source_rate
assert rate<RATE_TARGET,str(rate)

result={
 'status':'Successful outward full-mode all-shape certificate on a nonzero interval of the actual phase profile.',
 'precision_bits':ctx.prec,'physical_theta':'13/10','radial_center':'7/10',
 'radial_half_width':'1e-8','rate_claim':'-3/20','rate_upper':up(rate),
 'gaussian_gap_lower':'1/20','row_cutoff':J,'vector_column_count':M,
 'gram_denominator':gram['denominator'],'control_disk_radius':'1/1000',
 'control_height_upper':up(control_height),'nesting_threshold_lower':float(nesting.lower()),
 'control_operator_norm_upper':up(MK),'control_linear_norm_upper':up(ML),'control_scalar_norm_upper':up(MS),
 'epsilon_F_upper':up(epsilon_F),'Bpp_error_upper':up(omitted_Bpp),
 'nystrom_operator_error_upper':up(nystrom_error),'remaining_compression_error_upper':up(remaining_compression),
 'remaining_source_tail_upper':up(source_tail),'point_operator_error_upper':up(point_operator_error),
 'operator_variation_upper':up(operator_variation),'total_operator_error_upper':up(operator_error),
 'linear_error_upper':up(linear_error),'scalar_variation_upper':up(scalar_variation),
 'covariance_constant_upper':up(q0),'finite_quadratic_upper':up(quadratic),
 'complete_source_rate_upper':up(source_rate),
 'positive_ldl_pivot_lower':{'Gram':g_pivot,'D_minus_013I':d_pivot,'10I_minus_FtF':f_pivot,'A_minus_005I':a_pivot},
 'scope':'Every complex centered moment and every physical source mode; actual trace-class quadratic operator is used in the Gaussian prefactor.',
}
Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2),flush=True)
