# /// script
# dependencies = ["python-flint==0.9.0"]
# ///
"""Complete fixed-direction rank-one gap over a uniform middle height range.

Only the positive-coefficient imaginary-reference recurrence is used for
finite matrix enclosures. Each accepted height patch is checked by interval
LDL. Global complete source and mode tails cover every patch simultaneously.
"""

import json
import math
import os
import time
from fractions import Fraction
from pathlib import Path

for name in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS",
             "VECLIB_MAXIMUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ[name] = "1"

from flint import acb, acb_mat, arb, ctx

ctx.prec = 256
BASE = Path(__file__).parent
START = time.monotonic()
J = 64
SOURCE_CUTOFF = 100
FINITE_BOUND = arb(39)/100
HEIGHT_LOWER, HEIGHT_UPPER = Fraction(43,100), Fraction(49,100)
MAX_DEPTH = 6
old = json.loads((BASE / "one-nome-chiral-rank-one-certificate-51.json").read_text())
u_numerator = old["fixed_direction_numerator"]
u = [arb(value)/old["fixed_direction_denominator"] for value in u_numerator]
assert len(u) == J
theta = arb(13)/10
p = acb(-theta/17,-5*arb.pi()/102).exp()
q = p**50
xi = acb(0,(-theta).exp())
P,Q,X = abs(p),abs(q),abs(xi)
source = [3*(xi**m-xi**(2*m))/((1-p**m)*(1-q**m))-q**m/(1-q**m)
          for m in range(1,SOURCE_CUTOFF+1)]
sqrt_k = [arb(k).sqrt() for k in range(J+1)]
phase = [acb(1),acb(0,1),acb(-1),acb(0,-1)]


def exact_fraction(value):
    return arb(value.numerator)/value.denominator


def upper(value):
    return math.nextafter(float(value.upper()),math.inf)


def lower(value):
    return math.nextafter(float(value.lower()),-math.inf)


def interval(value):
    return [lower(value),upper(value)]


def reference_t(height):
    return height/((1+height**2).sqrt()+1)


def tail_s1(z,cutoff):
    assert z < 1
    nn = cutoff+1
    return z**nn*(nn/(1-z)+z/(1-z)**2)


def source_tail(scale):
    return (3*(tail_s1(X*scale,SOURCE_CUTOFF)+tail_s1(X**2*scale,SOURCE_CUTOFF))
            /((1-P**(SOURCE_CUTOFF+1))*(1-Q**(SOURCE_CUTOFF+1)))
            +tail_s1(Q*scale,SOURCE_CUTOFF)/(1-Q**(SOURCE_CUTOFF+1)))


def image_norm(m,center,image_radius):
    if m == 0:
        return arb(0)
    return m*sum((arb(math.comb(m-1,j)**2)*center**(2*(m-1-j))
                  *image_radius**(2*j+2)/(j+1) for j in range(m)),arb(0)).sqrt()


# Every norm in the complete remainder increases with the positive height.
y_high = exact_fraction(HEIGHT_UPPER)
t_high = reference_t(y_high)
a_high = (1+y_high**2).sqrt()
b_high = a_high+y_high
coefficient_radius = arb(5)/4
image_center_R = t_high*(1+coefficient_radius**2)/(1-coefficient_radius**2*t_high**2)
image_radius_R = coefficient_radius*(1+t_high**2)/(1-coefficient_radius**2*t_high**2)
b_R = image_center_R+image_radius_R
mixed_scale = b_high*b_R
assert X*mixed_scale < 1
full_source_tail = (a_high/b_high)**2*source_tail(b_high**2)
mixed_norm = sum((abs(source[m-1])*image_norm(m,y_high,a_high)
                  *image_norm(m,image_center_R,image_radius_R)/m
                  for m in range(1,SOURCE_CUTOFF+1)),arb(0))
mixed_norm += a_high*image_radius_R/mixed_scale*source_tail(mixed_scale)
full_mode_tail = 2*coefficient_radius**(-J-1)*mixed_norm
complete_remainder = full_source_tail+full_mode_tail
assert complete_remainder < arb(1)/100
assert arb(1)/2+FINITE_BOUND+complete_remainder < arb(9)/10
print(json.dumps({"stage":"complete_global_tail","source_tail_upper":upper(full_source_tail),
                  "mode_tail_upper":upper(full_mode_tail),"mixed_source_ratio_upper":upper(X*mixed_scale),
                  "elapsed_seconds":time.monotonic()-START}),flush=True)

endpoint_cache = {}


def positive_amplitudes(height):
    """P_mk=[z^k]((z+t)/(1-tz))^m, at one exact height."""
    if height in endpoint_cache:
        return endpoint_cache[height]
    tt = reference_t(exact_fraction(height))
    previous = [arb(1)]+[arb(0)]*J
    rows = []
    for m in range(1,SOURCE_CUTOFF+1):
        row = [tt*previous[0]]
        for k in range(1,J+1):
            row.append(tt*row[k-1]+previous[k-1]+tt*previous[k])
        rows.append(row)
        previous = row
    endpoint_cache[height] = rows
    return rows


def matrix_on_patch(lo,hi):
    low,high = positive_amplitudes(lo),positive_amplitudes(hi)
    vectors = [[sqrt_k[k]*low[m-1][k].union(high[m-1][k])*phase[(m-k)%4]
                for k in range(1,J+1)] for m in range(1,SOURCE_CUTOFF+1)]
    columns = acb_mat([[vectors[m][k] for m in range(SOURCE_CUTOFF)] for k in range(J)])
    weighted = acb_mat([[source[m]*vectors[m][k]/(m+1) for k in range(J)]
                        for m in range(SOURCE_CUTOFF)])
    kernel = columns*weighted
    return [[kernel[k,ell].real for ell in range(J)] for k in range(J)]


def ldl_certificate(matrix):
    ll = [[arb(0) for _ in range(J)] for _ in range(J)]
    dd = []
    for k in range(J):
        for ell in range(k):
            entry = -matrix[k][ell]+6*u[k]*u[ell]
            entry -= sum((ll[k][j]*dd[j]*ll[ell][j] for j in range(ell)),arb(0))
            ll[k][ell] = entry/dd[ell]
        pivot = FINITE_BOUND-matrix[k][k]+6*u[k]**2
        pivot -= sum((ll[k][j]**2*dd[j] for j in range(k)),arb(0))
        if not pivot > 0:
            return None,{"first_unproved_pivot":k,"pivot_interval":interval(pivot)}
        dd.append(pivot)
        ll[k][k] = arb(1)
    return [interval(value) for value in dd],None


stack = [(HEIGHT_LOWER,HEIGHT_UPPER,0)]
accepted,unproved = [],[]
while stack:
    lo,hi,depth = stack.pop()
    pivots,failure = ldl_certificate(matrix_on_patch(lo,hi))
    if pivots is not None:
        row = {"height_interval_exact":[str(lo),str(hi)],"depth":depth,
               "finite_LDL_pivot_interval":pivots,
               "smallest_pivot_lower":min(pair[0] for pair in pivots)}
        accepted.append(row)
        print(json.dumps({"stage":"accepted_height_patch","height_interval_exact":row["height_interval_exact"],
                          "smallest_pivot_lower":row["smallest_pivot_lower"],
                          "elapsed_seconds":time.monotonic()-START}),flush=True)
    else:
        unproved.append({"height_interval_exact":[str(lo),str(hi)],"depth":depth,**failure})
        assert depth < MAX_DEPTH,unproved[-1]
        midpoint = (lo+hi)/2
        stack.extend([(midpoint,hi,depth+1),(lo,midpoint,depth+1)])

accepted.sort(key=lambda row:Fraction(row["height_interval_exact"][0]))
assert Fraction(accepted[0]["height_interval_exact"][0]) == HEIGHT_LOWER
assert Fraction(accepted[-1]["height_interval_exact"][1]) == HEIGHT_UPPER
assert all(Fraction(left["height_interval_exact"][1]) == Fraction(right["height_interval_exact"][0])
           for left,right in zip(accepted,accepted[1:]))

# The established old profile agrees with psi54 below the earlier join.
f1 = 1-(1-xi)**3/((1-p)*(1-q))
sine = (-(1-f1).arg()/2).sin()
r_start = arb(9)/20
height_at_start = (arb(49)/100)/(1+((arb(49)/100)/(2*sine))**2*(1/r_start-r_start)**2).sqrt()
assert height_at_start > exact_fraction(HEIGHT_LOWER)
result = {
    "status":"Passed complete fixed-direction rank-one gap on the full middle reference-height interval",
    "height_interval_exact":[str(HEIGHT_LOWER),str(HEIGHT_UPPER)],
    "precision_bits":ctx.prec,"computation_thread_limit":1,
    "matrix_order":J,"source_cutoff":SOURCE_CUTOFF,
    "coefficient_formula":"C_mk(i*t)=i^(m-k) P_mk(t); P_mk=t P_m,k-1+P_m-1,k-1+t P_m-1,k",
    "fixed_direction_denominator":old["fixed_direction_denominator"],
    "fixed_direction_numerator":u_numerator,"rank_one_coefficient":6,
    "finite_remainder_bound":"39/100",
    "full_source_tail_upper":upper(full_source_tail),
    "full_mode_compression_tail_upper":upper(full_mode_tail),
    "mixed_source_ratio_upper":upper(X*mixed_scale),
    "full_operator_upper":upper(arb(1)/2+FINITE_BOUND+complete_remainder),
    "rounded_full_operator_upper":"9/10","uniform_stable_gap":"1/10",
    "actual_profile_radius_start":"9/20","actual_profile_height_at_start_interval":interval(height_at_start),
    "accepted_height_patch":accepted,"unproved_parent_box":unproved,
    "elapsed_seconds":time.monotonic()-START,
    "scope":"All physical sources and all moment modes, including mode one; actual psi54 middle r>=9/20 has height in the certified range. No negative support rate is asserted.",
}
Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps({key:result[key] for key in ["status","height_interval_exact","full_operator_upper",
                 "uniform_stable_gap","actual_profile_height_at_start_interval","elapsed_seconds"]},indent=2),flush=True)
