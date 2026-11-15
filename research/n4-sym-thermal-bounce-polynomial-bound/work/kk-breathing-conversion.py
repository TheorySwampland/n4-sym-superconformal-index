# /// script
# dependencies = ["sympy>=1.13"]
# ///
"""Exact k=3 singlet field conversion and its thermal tadpole coefficient."""

import json
import sympy as sp

Q = sp.Rational
H2, X, q2, w, gamma = sp.symbols("H2 X q2 w gamma")
K, M = 21, -3

# Sphere average of AF 9907085v2 equation (4.32), divided by <Y^2>.
rhs_pi = (
    30 * (H2 - 10 * X + 9 * q2)
    + Q(13, 50) * 900 * K * q2
    - Q(8, 25) * 900 * K * q2
    - Q(K, 2) * (H2 + 63 * q2)
    - 24 * K * X
    - 40 * K**2 * q2
    - 16 * 900 * q2
    + 64 * 30 * K * q2
)
rhs_t = sp.expand(rhs_pi / 40)
assert rhs_t == Q(39, 80) * H2 - Q(201, 10) * X + Q(13509, 80) * q2

# Bochner identities on R_munu=-4g_munu, with Box q=-3q.
Lq2 = 2 * X - 38 * q2
LX = 2 * H2 - 46 * X
J, L = -Q(711, 160), Q(39, 160)
assert sp.expand(J * Lq2 + L * LX - rhs_t) == 0
Fnu_raw = 4 * (J * q2 + L * X)

# Quadratic coefficient of exp(epsilon L_xi)(g0+epsilon U), sphere trace.
trace_Lxi_U = -15 * X + 9 * K * q2
trace_Lxi2_g = Q(K, 2) * X + (Q(K**2, 2) - 4 * K) * q2
trace_Kg = sp.expand(trace_Lxi_U + trace_Lxi2_g / 2)
assert trace_Kg == (-39 * X + 1029 * q2) / 4
Fnu_compact = sp.expand(Fnu_raw + trace_Kg / 10)
assert Fnu_compact == Q(159, 20) * q2

# Coefficient of R5 in the compact linear block metric.
tr_H_sq_average = 6**2 * 5 - 12 * K + K * (K - 4)
assert tr_H_sq_average == 285
Z2 = Q(9**2, 8) - Q(tr_H_sq_average, 4) + Q(27, 8) - Q(81, 4)
assert Z2 == -78
Fg_compact = -Q(2, 3) * Z2
assert Fg_compact == 52

D = lambda value: -4 * w * sp.diff(value, w)
box_radial = lambda value: 16 * w**2 * ((1 - w) * sp.diff(value, w, 2) - sp.diff(value, w))
nu = Q(15, 32) * gamma * w**2 * (1 + w)
nu_source = sp.factor(box_radial(nu) - 32 * nu)
assert nu_source == -Q(135, 2) * gamma * w**4
Knu = Q(80, 3)
Wnu = sp.factor(-Knu * nu_source / gamma)
assert Wnu == 1800 * w**4

# Metric source inferred from the GKT Einstein metric deformation.
At = -75 * w - 75 * w**2 + 45 * w**3
Ar = 75 * w + 75 * w**2 - 285 * w**3
e = sp.symbols("e")
a0 = (1 + w) / (1 - w)
a = a0 + e * D(At) / 2
b = -a0 + e * D(Ar) / 2
numerators = [D(a) - a + a * (a - b + 3), D(a) - a + a * a - a * b - 3 * b, a - b + 2]
ricci = [sp.simplify(-(1 - w) * (sp.diff(n, e).subs(e, 0) - Ar * n.subs(e, 0))) for n in numerators]
scalar = sp.simplify(ricci[0] + ricci[1] + 3 * ricci[2])
Et, Er, Ex = [sp.factor(value - scalar / 2) for value in ricci]
assert (Et, Er, Ex) == (270 * w**3 * (19 * w - 16), 810 * w**4, -90 * w**3 * (23 * w - 16))
trace_E = sp.factor(Et + Er + 3 * Ex)
assert trace_E == -270 * w**4
assert sp.simplify(D(Er) + a0 * (Er - Et) + 3 * (Er - Ex)) == 0

# Euclidean direct correction is -P5*gamma*delta W. The scalar kinetic
# normalization is 240*P5*<Y^2>; equation (16) uses kappa*gamma/2.
d0_breathing = sp.factor(-Q(2, 240) * Wnu * Fnu_compact / q2)
d0_metric = sp.factor(-Q(2, 240) * trace_E * Fg_compact)
d0_total = sp.factor(d0_breathing + d0_metric)
assert d0_breathing == -Q(477, 4) * w**4
assert d0_metric == 117 * w**4
assert d0_total == -Q(9, 4) * w**4

print(json.dumps({
    "raw_t_source_divided_by_sphere_average": str(rhs_t),
    "raw_t_map": str(J * q2 + L * X),
    "compact_nu_map": str(Fnu_compact),
    "compact_Einstein_metric_map": str(Fg_compact) + " * <Y^2> * q^2 * g_munu",
    "metric_source_mixed_diagonal_t_r_x": [str(Et), str(Er), str(Ex)],
    "breathing_source": str(nu_source),
    "d0_breathing": str(d0_breathing),
    "d0_metric": str(d0_metric),
    "d0_total_conversion": str(d0_total),
    "scope": "Quadratic singlet conversion only; not the full direct superinvariant kernel",
}, indent=2))
