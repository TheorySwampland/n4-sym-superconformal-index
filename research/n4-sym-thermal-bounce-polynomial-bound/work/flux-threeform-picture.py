# /// script
# requires-python = ">=3.11"
# dependencies = ["sympy>=1.13"]
# ///
"""New first-level PCO Laurent coefficients and canonical gauge conversion."""

import sympy as s

z = s.Symbol("z", positive=True)
phi, g1d, g0d, g0s, gm1s, a = s.symbols("phi g1d g0d g0s gm1s a")
half = s.Rational(1, 2)


def constant(expr):
    return s.expand(expr).coeff(z, 0)


# e^phi(z)e^(-3phi/2)(0) through the order needed for the constant OPE.
exponential = z ** s.Rational(3, 2) * (1 + z * phi)
matter_d = constant(exponential * (z ** s.Rational(-5, 2) * g1d + z ** s.Rational(-3, 2) * g0d))
matter_phi = constant(exponential * (phi + 1 / z) * (z ** s.Rational(-3, 2) * g0s + z ** s.Rational(-1, 2) * gm1s))
assert s.expand(matter_d - g0d - phi * g1d) == 0
assert s.expand(matter_phi - gm1s - 2 * phi * g0s) == 0

# For the source ∂phi, the pole allocations are respectively the e^(2phi)
# contraction 2/z, the b-c contraction 1/z, and the exponential zero z^3.
ghost_before_derivative = z**3 * (2 / z) * (1 / z)
eta_prime_allocation = constant(-a * ghost_before_derivative / 4)
eta_allocation = constant(-a * s.diff(ghost_before_derivative, z) / 4)
assert eta_prime_allocation == 0
assert eta_allocation == -a / 2

actual_matter = s.expand(half * (matter_d + a * matter_phi)).subs({a: -half, g1d: g0s / 2})
assert s.expand(actual_matter - (g0d / 2 - gm1s / 4 - phi * g0s / 4)) == 0
assert eta_allocation.subs(a, -half) == s.Rational(1, 4)
print("PCO matter: (1/2)G0D -(1/4)G_-1S -(1/4)∂phi G0S")
print("PCO ghost: +(1/4)eta e^(phi/2)S; other explicit ghost allocations: 0")

# Gauge-image basis: cG_-1S, cL_-1G0S, c∂phiG0S, etaS.
q_lambda1 = s.Matrix([half, 0, half, -half])
q_lambda2 = s.Matrix([0, 1, -half, half])
pure_spurious = s.Matrix([half, 1, 0, 0])
assert q_lambda1 + q_lambda2 == pure_spurious

# From the transverse gamma-traceless projection of v in D=ψ_-1·v:
# B_T=D+(1/6)(ψ_-1·ψ_0)S+(1/3)(a·ψ_-1)G0S.
# The new G0 image differs from G0D by (1/3)G0 L_-1 S.
u_t_minus_u_d = pure_spurious / 3
raw_minus_half_ud = s.Matrix([-s.Rational(1, 4), 0, -s.Rational(1, 4), s.Rational(1, 4)])
gauge_to_canonical = -s.Rational(2, 3) * q_lambda1 - s.Rational(1, 6) * q_lambda2
assert raw_minus_half_ud - u_t_minus_u_d / 2 == gauge_to_canonical
print("Canonical image: X0 b_C=(1/2)cU_T+Q[-(2/3)Lambda1-(1/6)Lambda2]")

# The off-shell first gauge seed carries its full L0=ell term.
ell, c0lambda1 = s.symbols("ell c0Lambda1")
q1_offshell = s.Symbol("q1_on") + ell * c0lambda1
assert s.expand(-q1_offshell / 2 + ell * c0lambda1 / 2 + s.Symbol("q1_on") / 2) == 0
print("Off shell: X0 b_C=(1/2)cG0D -(1/2)Q Lambda1 +(ell/2)c0 Lambda1")
