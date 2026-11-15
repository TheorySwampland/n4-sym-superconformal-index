# /// script
# dependencies = ["sympy>=1.13"]
# ///
"""Leading ultraviolet coefficient from the completed KK radial insertion."""
import json

import sympy as s

def square_moment(mu, nu):
    mu, nu = s.Integer(mu), s.Integer(nu)
    return s.simplify(
        s.sqrt(s.pi)*s.gamma(mu/2)*s.gamma(mu/2+nu)*s.gamma(mu/2-nu)
        /(4*s.gamma((1+mu)/2))
    )

# Integral x^4 K_1 K_0 = 2 integral x^3 K_0^2 by integration by parts.
radial = square_moment(4, 1)-4*square_moment(4, 0)+square_moment(6, 0)
temporal = square_moment(6, 1)
assert radial == s.Rational(2, 5)
assert temporal == s.Rational(8, 5)

k, om, ome, gamma, r0 = s.symbols("k om ome gamma r0", positive=True)
kappa3 = s.pi**2/4
p2 = k**2+ome**2
leading_euclidean = s.factor(kappa3*r0**4*(radial/p2-temporal*ome**2/p2**2))
assert leading_euclidean == s.pi**2*r0**4*(k**2-3*ome**2)/(10*p2**2)
fixed_horizon_ratio = s.Integer(75)
fixed_temperature_ratio = fixed_horizon_ratio-60
assert fixed_temperature_ratio == 15
retarded = -s.Rational(3, 2)*s.pi**2*r0**4*(k**2+3*om**2)/(k**2-om**2)**2
vacuum = -s.pi**2*(k**2-om**2)*s.log(k**2-om**2)/8
fifth_insertion = s.limit(s.diff(retarded, om, 5)*k**8, k, s.oo)
fifth_vacuum = s.limit(s.diff(vacuum, om, 5)*k**4, k, s.oo)
assert fifth_insertion == -14040*s.pi**2*r0**4*om
assert fifth_vacuum == -15*s.pi**2*om

# The next thermal power requires the first blackening correction to K itself.
x, v, A, B = s.symbols("x v A B", positive=True)
u = x**2*B
psi = (-(1+v)*x**7*A/10+(2-3*v)*x**6*B/10
       +(1-4*v)*x**5*A/10+(1-4*v)*x**4*B/5)

def derivative(f):
    return s.diff(f, x)-B*s.diff(f, A)+(-A-B/x)*s.diff(f, B)

def radial_operator(f):
    return derivative(derivative(f))-3*derivative(f)/x-(1-3/x**2)*f

assert s.expand(radial_operator(psi)
                -(x**4*B-4*x**5*A+(1+v)*x**6*B)) == 0

def integrate_product(f):
    result = s.Integer(0)
    for (ap, bp, power), coefficient in s.Poly(s.expand(f), A, B, x).terms():
        if (ap, bp) == (2, 0):
            moment = square_moment(power+1, 0)
        elif (ap, bp) == (0, 2):
            moment = square_moment(power+1, 1)
        elif (ap, bp) == (1, 1):
            moment = s.Rational(power, 2)*square_moment(power, 0)
        else:
            raise ValueError((ap, bp, power))
        result += coefficient*moment
    return s.factor(result)

cross = integrate_product(x*(-derivative(u)*derivative(psi)+v*u*psi))
moment_u = integrate_product(x**5*u**2)
classical_q2 = s.factor(cross+v*moment_u)
direct_q2 = integrate_product(
    -90*x**5*derivative(u)**2+(1014-810*v)*x**5*u**2
    -4050*x**3*u**2-48*(1-v)**2*x**7*u**2
)
fixed_horizon_q2 = s.factor(150*cross+direct_q2)
fixed_temperature_q2 = s.factor(fixed_horizon_q2-120*classical_q2)
assert s.simplify(classical_q2+16*(272*v**2-216*v+21)/35) == 0
assert s.simplify(fixed_temperature_q2+96*(125872*v**2-135496*v+44263)/77) == 0

# Coefficient of tau^2 log(tau^2), with the common pi^-2 removed.
log_coefficient = lambda av, bv, cv: s.Rational(5, 2048)*av+s.Rational(1, 256)*bv+s.Rational(1, 128)*cv
classical_log = 2*s.Rational(4, 35)*log_coefficient(272, -216, 21)
gamma_log = 2*s.Rational(24, 77)*log_coefficient(125872, -135496, 44263)
assert classical_log == -s.Rational(1, 280)
assert gamma_log == s.Rational(23775, 308)

print(json.dumps({
    "radial_bessel_moment": str(radial),
    "temporal_bessel_moment": str(temporal),
    "classical_euclidean_stress_term": str(leading_euclidean),
    "gamma_relative_coefficient_fixed_horizon": str(fixed_horizon_ratio),
    "gamma_relative_coefficient_fixed_temperature": str(fixed_temperature_ratio),
    "fixed_temperature_retarded_gamma_coefficient": str(retarded),
    "fifth_derivative_gamma_leading_k8": str(fifth_insertion),
    "fifth_derivative_vacuum_leading_k4": str(fifth_vacuum),
    "first_blackening_profile": str(psi),
    "classical_Q_at_r0_8_over_p6_divided_by_kappa3": str(classical_q2),
    "gamma_Q_fixed_horizon_at_rh_8_over_p6_divided_by_kappa3": str(fixed_horizon_q2),
    "gamma_Q_fixed_temperature_at_r0_8_over_p6_divided_by_kappa3": str(fixed_temperature_q2),
    "classical_z8_log_z_coefficient_divided_by_pi8": str(classical_log),
    "gamma_z8_log_z_coefficient_divided_by_gamma_pi8": str(gamma_log),
    "scope": "Calculated ultraviolet coefficient; uniform radial remainder separate",
}, indent=2))
