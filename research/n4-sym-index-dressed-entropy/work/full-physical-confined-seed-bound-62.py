# /// script
# dependencies = ["python-flint==0.9.0"]
# ///
"""One outward scalar certificate for the complete boosted physical seed."""
import json
from flint import arb, acb, ctx

ctx.prec = 192
r = arb(3) / 100
L = 256
M = 96
p = acb(-arb(1) / 17, -arb(1) / 10).exp()
x = acb(-1, arb(17) / 10).exp()
q = x**3 / p
P = (-arb(1) / 17).exp()
Q = (-arb(50) / 17).exp()
X = arb(-1).exp()
B = r.exp()
alpha = r*r / (4 * arb.pi()**2)
haar = (1 + alpha) / (6 * (1 - alpha)**2)

vector_head = arb(0)
min_gap = arb(1)
for n in range(1, L + 1):
    gap = abs(1 - p**n) - P**n * (B - 1)
    assert gap > 0
    if gap < min_gap:
        min_gap = gap
    vector_head += 2 * P**n * B / gap**2
vector_tail = 2*B*P**(L+1) / ((1-P)*(1-B*P**(L+1))**2)

source_head = arb(0)
for m in range(1, M + 1):
    gm = -q**m/(1-q**m) + 3*(x**m-x**(2*m))/((1-p**m)*(1-q**m))
    source_head += 2*m*abs(gm)*B**m

def tail1(z):
    assert z < 1
    return z**(M+1)*((M+1)/(1-z) + z/(1-z)**2)

source_tail = 2*(3*(tail1(X*B)+tail1(X**2*B))
                 / ((1-P**(M+1))*(1-Q**(M+1)))
                 + tail1(Q*B)/(1-Q**(M+1)))
C = haar + vector_head + vector_tail + source_head + source_tail
ell = arb(25)/8
E0 = B*ell**3/6 + C*ell/2
E1 = B*ell**2/2 + C/2
lip_delta = arb(9)/8*(E0+ell*E1)
lip_b = arb(3)/2*E0
lip_base = lip_delta if lip_delta > lip_b else lip_b

tau = 65536
while not (ell**2 / tau < r**2
           and arb(81)*E0/(22*tau) < arb(1)/16
           and arb(24)*lip_base/(11*tau) < arb(1)/2):
    tau *= 2

map_norm = arb(81)*E0/(22*tau)
lip = arb(24)*lip_base/(11*tau)
rho = arb(9)/8
h_deviation = arb(6561)/1700 * map_norm
V_bound = arb(32)/27 * map_norm
flow_speed = (rho+1/rho)/2 * V_bound/(1-h_deviation)
assert flow_speed < rho.log()
actual_pair_radius = 2*arb(3)/2*(rho+1/rho)/2 / arb(tau).sqrt()
nearest_vector_pole = arb(389).sqrt()/170
assert actual_pair_radius < r
result = {
    "precision_bits": ctx.prec,
    "r": str(r), "vector_retained": L, "source_retained": M,
    "minimum_retained_vector_gap": str(min_gap),
    "haar_derivative_bound": str(haar),
    "vector_derivative_head_bound": str(vector_head),
    "vector_derivative_tail_bound": str(vector_tail),
    "source_derivative_head_bound": str(source_head),
    "source_derivative_tail_bound": str(source_tail),
    "complete_regular_derivative_bound_C": str(C),
    "scaled_remainder_bound_M": str(E0),
    "scaled_remainder_derivative_bound_M1": str(E1),
    "certified_tau": tau,
    "fixed_point_image_norm": str(map_norm),
    "fixed_point_Lipschitz_bound": str(lip),
    "density_deviation_on_E9over8": str(h_deviation),
    "mass_transport_flow_speed": str(flow_speed),
    "available_strip_height": str(rho.log()),
    "actual_pair_log_radius_bound": str(actual_pair_radius),
    "nearest_vector_log_pole_radius": str(nearest_vector_pole),
    "status": "All complete-source contraction and positive-flow inequalities passed."
}
print(json.dumps(result, indent=2))
