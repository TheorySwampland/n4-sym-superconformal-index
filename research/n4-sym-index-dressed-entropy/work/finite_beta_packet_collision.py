#!/usr/bin/env python3
"""Actual N=6 horizontal packet collision: local Bethe coefficients.

Run: uv run --with python-flint python this-file.py
The root is located by inverse wp and enclosed by an Arb Rouche estimate.
Every infinite theta/gamma tail in the certificate is bounded explicitly.
"""
from __future__ import annotations

import json
from flint import acb, arb, ctx


def locate_root():
    tau = acb(-arb(1)/5, 1/arb(15).sqrt())
    alpha = acb(arb(1)/5, BETA/(72*PI))
    g2, g3 = tau.elliptic_invariants()
    xa = alpha.elliptic_p(tau)
    ya_squared = 4*xa**3-g2*xa-g3
    tangent_numerator = 6*xa**2-g2/2
    x0 = xa-ya_squared/tangent_numerator
    q0 = x0.elliptic_inv_p(tau)
    root = acb(0, 1)*PI*q0
    return root.real.mid().str(100, radius=False), root.imag.mid().str(100, radius=False)


ctx.prec = 384
TERMS = 340
PI = arb.pi()
BETA = PI/arb(15).sqrt()
P = acb(-BETA, -PI/5).exp()
T = acb(-BETA/36, 2*PI/5).exp()
V = P*acb(BETA/72, 4*PI/5).exp()
RHO = abs(P)


def disk_error(z, radius):
    error = arb(0, radius.upper())
    return z + acb(error, error)


def theta(z):
    result, pk = acb(1), acb(1)
    for _ in range(TERMS):
        result *= (1-pk*z)*(1-pk*P/z)
        pk *= P
    modulus = abs(z)
    maximum = max((RHO**TERMS*modulus).upper(),
                  (RHO**(TERMS+1)/modulus).upper())
    tail = (RHO**TERMS*(modulus+RHO/modulus)
            / ((1-RHO)*(1-maximum)))
    return disk_error(result, abs(result)*(tail.exp()-1))


def theta_log_jet(z):
    """First, second and third derivatives with respect to log(z)."""
    result = [acb(0), acb(0), acb(0)]
    pk = acb(1)
    for _ in range(TERMS):
        a, b = pk*z, pk*P/z
        result[0] += -a/(1-a) + b/(1-b)
        result[1] += -a/(1-a)**2 - b/(1-b)**2
        result[2] += -a*(1+a)/(1-a)**3 + b*(1+b)/(1-b)**3
        pk *= P
    modulus = abs(z)
    maximum = max((RHO**TERMS*modulus).upper(),
                  (RHO**(TERMS+1)/modulus).upper())
    total = RHO**TERMS*(modulus+RHO/modulus)/(1-RHO)
    bounds = [total/(1-maximum), total/(1-maximum)**2,
              total*(1+maximum)/(1-maximum)**3]
    return [disk_error(z, error) for z, error in zip(result, bounds)]


def multiplier(x):
    return -x*theta(T*x)/theta(T/x)*(theta(V*x)/theta(V/x))**2


def derivative_jet(x):
    left_t, right_t = theta_log_jet(T*x), theta_log_jet(T/x)
    left_v, right_v = theta_log_jet(V*x), theta_log_jet(V/x)
    return [
        (1 if order == 0 else 0)
        + left_t[order] + (-1)**order*right_t[order]
        + 2*(left_v[order] + (-1)**order*right_v[order])
        for order in range(3)
    ]


def gamma_log(z):
    result, pk = acb(0), acb(1)
    for j in range(TERMS):
        result += (j+1)*((1-pk*P*P/z).log()-(1-pk*z).log())
        pk *= P
    modulus = abs(z)
    maximum = max((RHO**TERMS*modulus).upper(),
                  (RHO**(TERMS+2)/modulus).upper())
    tail = ((modulus+RHO*RHO/modulus)*RHO**TERMS
            *((TERMS+1)-TERMS*RHO)
            / ((1-RHO)**2*(1-maximum)))
    return disk_error(result, tail)


def weight(x):
    return (gamma_log(T*x)+gamma_log(T/x)
            + 2*gamma_log(V*x)+2*gamma_log(V/x)
            - gamma_log(x)-gamma_log(1/x)).exp()


def abelian():
    result = acb(0)
    for j in range(1, TERMS):
        result += 2*(1-P**j).log()
    result = disk_error(result, 2*RHO**TERMS/((1-RHO)*(1-RHO**TERMS)))
    return (result+gamma_log(T)+2*gamma_log(V)).exp()


def inverse_action(matrix, vector):
    a, b, c, d = matrix
    determinant = a*d-b*c
    assert determinant.abs_lower() > 0
    return ((d*vector[0]-b*vector[1])/determinant,
            (-c*vector[0]+a*vector[1])/determinant), determinant


def main():
    real, imag = locate_root()
    center = acb(arb(real), arb(imag))
    radius = arb("1e-45")
    box = disk_error(center, radius)
    c0, cbox = center.exp(), box.exp()
    r0 = multiplier(c0)*multiplier(-c0)
    rbox = multiplier(cbox)*multiplier(-cbox)
    dc0, dt0 = derivative_jet(c0), derivative_jet(-c0)
    dc, dt = derivative_jet(cbox), derivative_jet(-cbox)
    first = r0*(dc0[0]+dt0[0])
    second_bound = abs(rbox*((dc[0]+dt[0])**2+dc[1]+dt[1])).upper()
    residual_bound = abs(r0+1).upper()
    linear_lower = first.abs_lower()*radius
    nonlinear_upper = residual_bound+second_bound*radius**2/2
    assert nonlinear_upper < linear_lower
    assert second_bound*radius < first.abs_lower()

    da, db = derivative_jet(acb(1)), derivative_jet(acb(-1))
    a, b, c, d = da[0], db[0], dc[0], dt[0]
    h, s, j = c+d, dc[1]+dt[1], dc[1]-dt[1]
    # h=-2(a+b) follows from the exact effective ordered-fiber branch.
    relation = h+2*(a+b)
    assert relation.contains(0)
    matrix = [4*b+h, d-c, 2*(d-c), 2*(h+b)]
    displacement, determinant = inverse_action(matrix, [s/2, -j])
    alpha = (4*da[2]+db[2])/3 + (dc[2]+dt[2])/6
    beta = db[2]
    mean_relation = alpha+beta-s*s/(2*h)
    assert mean_relation.contains(0)
    nu = alpha-beta-s*displacement[0]+j*displacement[1]
    assert h.abs_lower() > 0
    assert nu.abs_lower() > 0
    c1 = -2*nu*determinant/(h*h)
    unit = 16*abelian()**4*weight(acb(-1))**5*(weight(cbox)*weight(-cbox))**4
    assert unit.abs_lower() > 0
    output = {
        "qualification": "Arb enclosures with explicit infinite-product tails; actual N=6, horizontal k=2.",
        "precision_bits": ctx.prec,
        "product_terms": TERMS,
        "root_center_log_c": [real, imag],
        "root_disk_radius": str(radius),
        "rouche_residual_upper": str(residual_bound),
        "rouche_linear_lower": str(linear_lower),
        "rouche_nonlinear_upper": str(nonlinear_upper),
        "d0_D_at_1": str(a),
        "d1_D_at_minus_1": str(b),
        "dc_D_at_c": str(c),
        "dt_D_at_minus_c": str(d),
        "h": str(h),
        "h_modulus_lower": str(h.abs_lower()),
        "even_antisymmetric_matrix": list(map(str, matrix)),
        "even_antisymmetric_determinant": str(determinant),
        "even_antisymmetric_determinant_modulus_lower": str(determinant.abs_lower()),
        "even_mean_determinant_product": str(h*determinant),
        "quadratic_L_coefficient_nu": str(nu),
        "quadratic_L_coefficient_nu_modulus_lower": str(nu.abs_lower()),
        "odd_ideal_unit_mu": str(nu/2),
        "fourier_determinant_c1_from_local_jet": str(c1),
        "source_unit_U_at_collision": str(unit),
        "source_unit_U_modulus_lower": str(unit.abs_lower()),
        "exact_relation_enclosure": str(relation),
        "mean_quadratic_relation_enclosure": str(mean_relation),
    }
    print(json.dumps(output, indent=2))


if __name__ == "__main__":
    main()
