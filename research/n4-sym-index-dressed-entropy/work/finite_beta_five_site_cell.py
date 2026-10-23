# /// script
# requires-python = ">=3.11"
# dependencies = ["sympy==1.14.0", "python-flint==0.9.0"]
# ///
"""Exact unequal frozen-cell homotopy and an interval cover of its whole path."""

import json
from pathlib import Path

import sympy as sp
from flint import arb, acb, ctx


def symbolic_identity():
    z, lam, u, c, d, e = sp.symbols("z lambda u c d e")
    a_poly = z*z-z+u
    b_poly = z**3+c*z*z+d*z+e
    residual = sp.Poly(sp.expand(
        z*sp.diff(a_poly*b_poly, z, 2)
        -(4-3*lam)*sp.diff(a_poly, z)*b_poly
        -(4+2*lam)*a_poly*sp.diff(b_poly, z)), z)
    coefficient = residual.all_coeffs()
    c_value = (3*lam+4)/(4-2*lam)
    d_value = (-(lam+6)*c_value+6*(lam+1)*u)/(4*lam-6)
    e_value = (2*lam+4)*u*d_value/(4-3*lam)
    substitution = {c: c_value, d: d_value, e: e_value}
    t = lam*lam
    r = 18*t*t-385*t+432
    q = 80545*t*t-180000*t+103680
    p = 144*(t-1)*(t-4)*u*u-4*r*u+9*t*t-340*t+576
    for index in (0, 1, 3):
        assert sp.factor(coefficient[index].subs(substitution)) == 0
    assert sp.factor(coefficient[2].subs(substitution)
                     + p/(4*(lam-2)*(2*lam-3)*(3*lam-4))) == 0
    jacobian = sp.Matrix(coefficient).jacobian([u, c, d, e])
    determinant = sp.factor(jacobian.det().subs(substitution))
    assert sp.factor(determinant-4*(72*(t-1)*(t-4)*u-r)) == 0
    assert sp.rem((determinant/4)**2-q, p, u).factor() == 0
    assert sp.factor(p.subs(u, sp.Rational(1, 4))-180) == 0
    assert sp.factor(p.subs(u, 1)-(81*t*t+480*t-576)) == 0
    return {
        "quadratic_equation": str(p),
        "coefficient_jacobian_determinant": str(determinant),
        "selected_branch_determinant": "-4*sqrt(80545*lambda**4-180000*lambda**2+103680)",
    }


def coefficients(lam):
    t = lam*lam
    r = 18*t*t-385*t+432
    q = 80545*t*t-180000*t+103680
    u = (9*t*t-340*t+576)/(2*(r+q.sqrt()))
    c = (3*lam+4)/(4-2*lam)
    d = (-(lam+6)*c+6*(lam+1)*u)/(4*lam-6)
    e = (2*lam+4)*u*d/(4-3*lam)
    return u, c, d, e


def root_enclosure(lam):
    u, c, d, e = coefficients(lam)
    assert u > arb(1)/4
    assert u < 1
    assert d > 0 and e > 0
    # The cubic has one real root and a conjugate pair on the entire path.
    depressed_p = d-c*c/3
    depressed_q = 2*c*c*c/27-c*d/3+e
    assert depressed_p > 0
    assert depressed_q > 0
    discriminant = depressed_q**2/4+depressed_p**3/27
    cube = (depressed_q/2+discriminant.sqrt()).root(3)
    rho = c/3+cube-depressed_p/(3*cube)
    assert rho > 0
    real_pair = (rho-c)/2
    imaginary_square = e/rho-real_pair**2
    assert imaginary_square > 0
    a_imaginary = (u-arb(1)/4).sqrt()
    b_imaginary = imaginary_square.sqrt()
    return [acb(arb(1)/2, a_imaginary),
            acb(arb(1)/2, -a_imaginary),
            acb(-rho), acb(real_pair, b_imaginary),
            acb(real_pair, -b_imaginary)]


def cover_interval(index, depth):
    denominator = 2**depth
    lam = arb(arb(2*index+1)/(2*denominator), arb(1)/(2*denominator))
    root = root_enclosure(lam)
    jacobian = [[acb(0) for _ in range(5)] for _ in range(5)]
    minimum_sine_square = None
    for i in range(5):
        assert abs(root[i]) > 0
        for j in range(i):
            difference = root[i]-root[j]
            sine_square = abs(difference)**2/(4*abs(root[i]*root[j]))
            assert sine_square > arb(1)/3
            if minimum_sine_square is None or sine_square.lower() < minimum_sine_square:
                minimum_sine_square = sine_square.lower()
            weight = (8*arb.pi()**2/25)*root[i]*root[j]/difference**2
            jacobian[i][i] += weight
            jacobian[j][j] += weight
            jacobian[i][j] -= weight
            jacobian[j][i] -= weight
    # The polynomial-coefficient/root-coordinate determinant identity avoids
    # cancellation in an interval evaluation of the four-by-four cofactor.
    u, c, d, e = coefficients(lam)
    t = lam*lam
    q = 80545*t*t-180000*t+103680
    resultant = abs(root[0]**3+c*root[0]**2+d*root[0]+e)**2
    determinant = 20*u*e*q.sqrt()*(2*arb.pi()/5)**8/resultant
    determinant_lower = determinant.lower()
    assert determinant_lower > 0
    row_bound = max(sum(abs(value) for value in row).upper() for row in jacobian)
    inverse_bound = row_bound**3/determinant_lower
    assert inverse_bound < 3, (str(lam), str(inverse_bound))
    return {
        "index": index,
        "depth": depth,
        "sine_square_lower": minimum_sine_square,
        "determinant_modulus_lower": determinant_lower,
        "jacobian_row_sum_upper": row_bound,
        "inverse_two_norm_upper": inverse_bound.upper(),
    }


def main():
    symbolic = symbolic_identity()
    ctx.prec = 160
    pending = [(j, 5) for j in range(32)]
    accepted = []
    while pending:
        index, depth = pending.pop()
        try:
            record = cover_interval(index, depth)
        except (AssertionError, ValueError, ZeroDivisionError):
            if depth >= 16:
                raise
            pending.extend([(2*index, depth+1), (2*index+1, depth+1)])
        else:
            accepted.append(record)
    # The dyadic leaves partition [0,1]; this is an interval proof, not a grid.
    common_depth = max(record["depth"] for record in accepted)
    assert sum(2**(common_depth-record["depth"]) for record in accepted) == 2**common_depth
    endpoints = []
    for lam in (arb(0), arb(1)):
        roots = root_enclosure(lam)
        endpoints.append({"coupling": str(lam), "root": [str(value) for value in roots]})
    data = {
        "status": "Exact five-site frozen-cell branch and a rigorous interval cover of all real coupling in [0,1]; no full-rank matching or cycle claim.",
        "precision_bits": ctx.prec,
        "symbolic": symbolic,
        "accepted_interval_count": len(accepted),
        "maximum_dyadic_depth": common_depth,
        "sine_square_uniform_lower": str(min(item["sine_square_lower"] for item in accepted)),
        "determinant_modulus_uniform_lower": str(min(item["determinant_modulus_lower"] for item in accepted)),
        "jacobian_row_sum_uniform_upper": str(max(item["jacobian_row_sum_upper"] for item in accepted)),
        "inverse_two_norm_uniform_upper": str(max(item["inverse_two_norm_upper"] for item in accepted)),
        "claimed_sine_square_lower": "1/3",
        "claimed_trace_zero_inverse_two_norm_upper": "3",
        "endpoint": endpoints,
        "dyadic_cover": [[item["index"], item["depth"]] for item in accepted],
    }
    Path(__file__).with_suffix(".json").write_text(json.dumps(data, indent=2)+"\n")
    print(json.dumps({key: value for key, value in data.items()
                      if key not in ("dyadic_cover", "endpoint")}, indent=2))


if __name__ == "__main__":
    main()
