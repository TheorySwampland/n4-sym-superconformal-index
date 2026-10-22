# /// script
# requires-python = ">=3.11"
# dependencies = ["python-flint==0.9.0"]
# ///
"""Certified compatibility projection for the actual two-mode tail homotopy."""

from pathlib import Path
import json

from flint import acb, arb, ctx


ctx.prec = 128
I = acb(0, 1)
BETA = arb.pi() / arb(15).sqrt()
L = acb(-BETA, -arb.pi() / 5)
P = L.exp()
ZETA = (2 * arb.pi() * I / 5).exp()


def parameter(delta):
    return ZETA * (-delta).exp(), P * ZETA**2 * (delta / 2).exp()


def coupling(mode, t, v):
    return (1-t**mode)*(v**mode-P**mode)*(2-v**mode-P**mode)/(mode*(1-P**mode)**2)


def coupling_derivative(mode, t, v):
    tm, vm, pm = t**mode, v**mode, P**mode
    numerator = (vm-pm)*(2-vm-pm)
    return (tm*numerator+(1-tm)*vm*(1-vm))/(1-pm)**2


def triangular_moment(mode):
    return (2*(mode*L/2).sinh()/(mode*L))**2


def scalar_force_times_coordinate(d, t):
    # d*F_scalar(d), analytically continued through d=0 using sinhc.
    z = L*d/2
    x = (L*d).exp()
    return 2*z.cosh()/(I*z).sinc() + d*L*(t*x/(1-t*x)-t/x/(1-t/x))


def projection(delta):
    t, v = parameter(delta)
    tol = arb("1e-25")
    first = acb.integral(
        lambda d, analytic: (2-acb(3)*d/2)*scalar_force_times_coordinate(d, t),
        0, 1, rel_tol=tol, abs_tol=tol,
    )
    second = acb.integral(
        lambda d, analytic: (2-d)**2*scalar_force_times_coordinate(d, t)/(2*d),
        1, 2, rel_tol=tol, abs_tol=tol,
    )
    source = sum(
        (2*coupling(m, t, v)*triangular_moment(m)*((m*L).cosh()-1)
         for m in [1, 2]), acb(0),
    )
    return first+second, source, first+second+source


def uniform_projection_derivative(interval_count=256):
    # Enclose every delta in [0, 0.01] and integrate a pointwise interval
    # enclosure on each dyadic subinterval. This is a validated Riemann bound,
    # not a floating-point quadrature error estimate.
    delta = acb(arb("0.005", "0.005"))
    t, v = parameter(delta)
    scalar = acb(0)
    for section in [0, 1]:
        for j in range(interval_count):
            d = acb(arb(section)+(arb(2*j+1)/(2*interval_count)))
            d += acb(arb(0, arb(1)/(2*interval_count)))
            x = (L*d).exp()
            derivative = L*(-t*x/(1-t*x)**2+t/x/(1-t/x)**2)
            weight = 2*d-acb(3)*d*d/2 if section == 0 else (2-d)**2/2
            scalar += weight*derivative/interval_count
    source = sum(
        (2*coupling_derivative(m, t, v)*triangular_moment(m)*((m*L).cosh()-1)
         for m in [1, 2]), acb(0),
    )
    return scalar+source


def main():
    scalar, source, total = projection(acb(0))
    derivative = uniform_projection_derivative()
    derivative_bound = abs(derivative).upper()
    assert derivative_bound < 2
    uniform_imaginary_lower_bound = (total.imag-arb("0.01")*derivative_bound).lower()
    assert uniform_imaginary_lower_bound > arb("1.13")
    assert BETA/100 < arb("0.01")

    small = arb(1)/400
    assert (-arb.pi()*arb(15).sqrt()/2).exp() < small
    assert (15*BETA/32).exp() < 2
    assert (15*BETA/16).exp() < 3
    q = small**5
    radii = [small, 2*small**2, 2*small**2,
             3*small**4, small**3, small**3]
    offconstant_norm = 2*sum((r/(1-r) for r in radii), arb(0))/(1-q)
    assert offconstant_norm < arb("0.006")

    data = {
        "status": "Arb enclosures of explicit formulas; no signed integral asymptotic.",
        "precision_bits": ctx.prec,
        "beta": str(BETA),
        "scalar_projection": str(scalar),
        "two_mode_projection": str(source),
        "complete_forcing_projection_at_zero_regulator": str(total),
        "projection_derivative_enclosure_on_delta_0_to_0_01": str(derivative),
        "projection_derivative_modulus_upper_bound": str(derivative_bound),
        "uniform_projection_imaginary_lower_bound": str(uniform_imaginary_lower_bound),
        "uniform_physical_rank_threshold": 10,
        "derivative_riemann_subintervals_per_unit_interval": 256,
        "folded_inverse_offconstant_kernel_norm_bound": str(offconstant_norm),
        "folded_inverse_operator_norm_bound": str(1/(1-offconstant_norm)),
    }
    destination = Path(__file__).with_suffix(".json")
    destination.write_text(json.dumps(data, indent=2)+"\n")
    print(json.dumps(data, indent=2))


if __name__ == "__main__":
    main()
