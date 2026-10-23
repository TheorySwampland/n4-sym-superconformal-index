"""Certified all-color N=4 short-strip three-string center current.

Run with uv run --with python-flint==0.9.0 python <this-file>.
All special-function tails are enclosed explicitly; the emitted coefficients
are divided by the nonzero common factor defined in the companion note.
"""

from collections import Counter
from flint import acb, acb_poly, acb_mat, arb, ctx
import flint
import json

ctx.prec = 256
L = 50
theta = arb(2)
pi = arb.pi()
twopi_i = acb(0, 2*pi)
omega = (acb(-arb(5)/4, 3*theta/(2*pi)))/51
p = (twopi_i*omega).exp()
q = p**L
Q = abs(q)
zeta = acb(0, 2*pi/3).exp()
chi = zeta**2*p**17
s = arb(3)/25-arb(2)/5*omega
z_s = (twopi_i*s).exp()
theta_calls = 0
max_theta_tail = arb(0)

def error_square(radius):
    return acb(arb(0, radius.upper()), arb(0, radius.upper()))

def theta_q(z, derivative=False):
    global theta_calls, max_theta_tail
    theta_calls += 1
    product = acb(1)
    deriv = acb(0)
    qn = acb(1)
    cutoff = 40
    for n in range(cutoff):
        aa = z*qn
        bb = q*qn/z
        product *= (1-aa)*(1-bb)
        if derivative:
            deriv += -aa/(1-aa)+bb/(1-bb)
        qn *= q
    a_tail = abs(z)*Q**cutoff
    b_tail = Q**(cutoff+1)/abs(z)
    rho = a_tail+b_tail
    assert rho < arb(1)/2
    bound = (a_tail+b_tail)/((1-Q)*(1-rho))
    if bound > max_theta_tail:
        max_theta_tail = bound
    value = product*(1+error_square(bound.exp()-1))
    if derivative:
        return value, deriv+error_square(bound)
    return value

# Gamma(ζ^ell p^k) / Gamma(ζ^ell), entirely finite theta products.
shift = {}
for ell in [1, 2]:
    arr = {0: acb(1)}
    for k in range(0, 66):
        arr[k+1] = arr[k]*theta_q(zeta**ell*p**k)
    for k in range(-1, -50, -1):
        arr[k] = arr[k+1]/theta_q(zeta**ell*p**k)
    shift[ell] = arr

# R_n normalizes the leading Gamma(p^n exp(epsilon)) coefficient by
# (p;p)_infinity/(q;q)_infinity^(2 nu_n+1), nu_n=floor((n-1)/50).
R = {0: acb(-1), 1: acb(1)}
for n in range(2, 51):
    R[n] = R[n-1]*theta_q(p**(n-1))
R[51] = R[50]
for n in range(52, 67):
    R[n] = R[n-1]*theta_q(p**(n-1))
for n in range(-1, -33, -1):
    R[n] = R[n+1]/theta_q(p**n)

A = {}
C = {}
nu_a = {}
nu_c = {}
for k in range(-49, 50):
    na = (16-k)//50
    nc = (16+k)//50
    nu_a[k] = na
    nu_c[k] = nc
    sign = -1 if na % 2 else 1
    A[k] = sign*shift[1][17+k]**3*R[17-k]**3/(shift[2][k]*shift[1][-k])
    C[k] = shift[1][17-k]**3*R[17+k]**3/(shift[1][k]*shift[2][-k])

# The three external base W values factor into one nonzero common factor.
external = []
for r in range(3):
    z = z_s*zeta**(2*r)
    arr = [acb(1)]
    for m in range(49):
        ratio = theta_q(chi/z)**3*theta_q(z/p)/(theta_q(chi*z/p)**3*theta_q(1/z))
        arr.append(arr[-1]*ratio)
        z /= p
    external.append(arr)

counts = Counter()
coeff = {}
for i in range(50):
    for j in range(50):
        aa = nu_a[i-j]
        pref = external[0][i]*external[1][j]*A[i-j]
        for k in range(50):
            bb = nu_a[j-k]
            cc = nu_c[i-k]
            key = (aa,bb,cc)
            counts[key] += 1
            if aa+bb+cc != -1:
                continue
            value = pref*external[2][k]*A[j-k]*C[i-k]
            coeff[key] = coeff.get(key, acb(0))+value

# Exact multiplication θ(z;p)=product_(j=0)^49 θ(z p^j;q), also for its log derivative.
theta_p = {}
deriv_p = {}
for ell in range(3):
    z = z_s*zeta**ell
    tt = acb(1)
    dd = acb(0)
    for j in range(50):
        value, derivative = theta_q(z*p**j, True)
        tt *= value
        dd += derivative
    theta_p[ell] = tt
    deriv_p[ell] = dd
u = (theta_p[1]/theta_p[2])**3
v = (theta_p[0]/theta_p[1])**3
U = 3*twopi_i*(deriv_p[1]-deriv_p[2])
V = 3*twopi_i*(deriv_p[0]-deriv_p[1])
resultant = (1+u+u*v)**3-27*u*u*v
assert not resultant.contains(0)

y = acb_poly([0,1])
one = acb_poly([1])
H = acb_poly([])
for (aa,bb,cc), value in coeff.items():
    H += value*y**(3*(aa+1))*(one-y)**(3*(bb+1))
d = [y**3+u, (one-y)**3-v*y**3, one+(one-y)**3*(1/(u*v))]
numerator = H*(-U+(y-one)*V)
family = []
for i in range(3):
    other = one
    for j in range(3):
        if j != i:
            other *= d[j]
    columns = [(other*y**j)%d[i] for j in range(3)]
    matrix = acb_mat([[columns[j][k] for j in range(3)] for k in range(3)])
    rhs_poly = numerator%d[i]
    rhs = acb_mat([[rhs_poly[k]] for k in range(3)])
    solved = matrix.solve(rhs)
    answer = solved[2,0]/d[i][3]
    family.append(answer)
    assert not answer.contains(0)
assert sum(family,acb(0)).contains(0)

# On the rank-one regular HL spectator branch the Hesse tangent relation
# reduces the entire six-sextic family map to evaluation at (-u,-uv,1).
hesse_tangent = (u+u*v-2)*U+(2*u*v-u-1)*V
assert hesse_tangent.contains(0)
effective = sum((val*(-u)**(aa+1)*(-u*v)**(bb+1)
                 for (aa,bb,cc),val in coeff.items()),acb(0))
assert not effective.contains(0)
speed = U/(2*u*v-u-1)
table = [9*u*v*(u-1)/resultant,
         9*u*(v-1)/resultant,
         -9*u*(u*v-1)/resultant]
for computed, entry in zip(family,table):
    assert (computed-speed*effective*entry).contains(0)

out = {
    'python_flint_version': flint.__version__,
    'precision_bits': ctx.prec,
    'theta': '2',
    'center': '3/25 - (2/5) omega',
    'theta_cutoff': 40,
    'theta_calls': theta_calls,
    'max_log_tail_bound': str(max_theta_tail),
    'color_counts': {str(k): val for k,val in sorted(counts.items())},
    'leading_coefficients_normalized': {str(k): str(val) for k,val in sorted(coeff.items())},
    'u': str(u), 'v': str(v), 'U':str(U), 'V':str(V),
    'resultant':str(resultant),
    'family_center_anomaly_normalized': [str(val) for val in family],
    'family_sum': str(sum(family,acb(0))),
    'hesse_tangent': str(hesse_tangent),
    'effective_quadratic_at_minus_u_minus_uv_one': str(effective),
    'hesse_speed': str(speed),
    'universal_family_table_matches': True,
    'all_family_intervals_exclude_zero': all(not val.contains(0) for val in family),
}
print(json.dumps(out,indent=2))
