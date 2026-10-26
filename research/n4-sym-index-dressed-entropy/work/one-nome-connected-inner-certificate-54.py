"""Complete connected inner-center certificate at the original source.

Run with uv run --with python-flint --with numpy python <this-file>.
All certified quantities use Arb balls. NumPy only proposes finite spectral
gaps; an Arb LDL factorization proves every gap that enters the output.
One worker, no particle-rank scan or covariance optimization.
"""

import argparse
from decimal import Decimal
import json
import math
import os
from pathlib import Path
import time

for variable in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS",
                 "VECLIB_MAXIMUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ[variable] = "1"

import numpy as np
from flint import acb, acb_mat, arb, arb_mat, ctx

ctx.prec = 512
J = 64
M = 16
P_CUTOFF = 220
SOURCE_CUTOFF = 60
PADDING = arb("0.00001")
COEFFICIENT_RADIUS = arb("1.2")
THETA = arb(13)/10
P_NOME = acb(-THETA/17, -5*arb.pi()/102).exp()
Q_NOME = P_NOME**50
XI = acb(0, (-THETA).exp())
P, Q, X = abs(P_NOME), abs(Q_NOME), abs(XI)
DIRECTION = acb(3, 2)/arb(13).sqrt()
NESTING = (THETA/34).sinh()/(5*arb.pi()/204).sin()
SOURCE_WEIGHT = P/(1-P)+Q/(1-Q)+3*(X+X*X)/((1-P)*(1-Q))
assert SOURCE_WEIGHT < 30
assert NESTING < (THETA/2).sinh()
SQRT_K = [arb(k).sqrt() for k in range(1, J+1)]
BINOMIAL = [[math.comb(k-1, n-1) if n <= k else 0
             for n in range(1, M+1)] for k in range(1, J+1)]
P_FACTORS = [P_NOME**n for n in range(1, P_CUTOFF+1)]
G_SOURCE = [
    3*(XI**m-XI**(2*m))/((1-P_NOME**m)*(1-Q_NOME**m))
    - Q_NOME**m/(1-Q_NOME**m)
    for m in range(1, SOURCE_CUTOFF+1)
]
F_SOURCE = [
    G_SOURCE[m-1]-P_NOME**m/(1-P_NOME**m)
    for m in range(1, SOURCE_CUTOFF+1)
]


def upper(value):
    return math.nextafter(float(value.upper()), math.inf)


def lower(value):
    return math.nextafter(float(value.lower()), -math.inf)


def bounds(value):
    return [lower(value), upper(value)]


def identity(n, diagonal=arb(1)):
    return arb_mat([[diagonal if i == j else arb(0)
                     for j in range(n)] for i in range(n)])


def real_matrix(matrix):
    return arb_mat([[matrix[i, j].real for j in range(matrix.ncols())]
                    for i in range(matrix.nrows())])


def frobenius(matrix):
    return sum((abs(matrix[i, j])**2
                for i in range(matrix.nrows())
                for j in range(matrix.ncols())), arb(0)).sqrt()


def ldl_positive(matrix):
    """Positive outward pivots certify the actual ball matrix is positive."""
    n = matrix.nrows()
    unit = [[arb(0) for _ in range(n)] for _ in range(n)]
    diagonal = []
    for k in range(n):
        # Direct multiplication also handles a zero-centered Arb ball;
        # this python-flint build can return nan for its generic **2 path.
        pivot = matrix[k, k]-sum((unit[k][j]*unit[k][j]*diagonal[j]
                                 for j in range(k)), arb(0))
        if not pivot > 0:
            return None
        diagonal.append(pivot)
        unit[k][k] = arb(1)
        for ell in range(k+1, n):
            value = matrix[ell, k]-sum((unit[ell][j]*unit[k][j]*diagonal[j]
                                       for j in range(k)), arb(0))
            unit[ell][k] = value/pivot
    return min(lower(pivot) for pivot in diagonal)


def source_tail(scale, moment):
    """Full sum beyond SOURCE_CUTOFF of |g_m| scale^m times moment(m)."""
    denominator = (1-P**(SOURCE_CUTOFF+1))*(1-Q**(SOURCE_CUTOFF+1))
    return (3*(moment(X*scale)+moment(X*X*scale))/denominator
            + moment(Q*scale)/(1-Q**(SOURCE_CUTOFF+1)))


def tail_zero(z):
    assert 0 <= z < 1
    return z**(SOURCE_CUTOFF+1)/(1-z)


def tail_first(z):
    assert 0 <= z < 1
    n = SOURCE_CUTOFF+1
    return z**n*(n/(1-z)+z/(1-z)**2)


def tail_second(z):
    assert 0 <= z < 1
    n = SOURCE_CUTOFF+1
    return z**n*(n*n/(1-z)+2*n*z/(1-z)**2
                 + z*(1+z)/(1-z)**3)


def image_nu(m, center, radius):
    """Dirichlet norm of the nonconstant part of a power of a disk image."""
    if m == 0:
        return arb(0)
    total = arb(0)
    for j in range(m):
        total += (arb(math.comb(m-1, j)**2)
                  *center**(2*(m-1-j))*radius**(2*j+2)/(j+1))
    return m*total.sqrt()


def image_geometry(c, radius):
    denominator = 1-radius*radius*abs(c)**2
    assert denominator > 0
    center = c-radius*radius*(1-c*c)*c.conjugate()/denominator
    image_radius = radius*abs(1-c*c)/denominator
    return abs(center), image_radius


def factor_geometry(c, factor):
    d = c*(1-factor)/(1-factor*c*c)
    t = factor*(1-c*c)**2/(1-factor*c*c)**2
    return d, t


def vector_row_tail(d, t):
    """Full first-M-column tail, using an admissible rational-map disk."""
    best = None
    for text_radius in ("1.25", "1.5", "1.75", "2", "2.5"):
        radius = arb(text_radius)
        denominator = 1-radius*radius*abs(d)**2
        if not denominator > 0:
            continue
        center = -d-radius*radius*t*d.conjugate()/denominator
        image_radius = radius*abs(t)/denominator
        outer = abs(center)+image_radius
        column_sum = sum((arb(ell)*outer**(2*ell-2)
                          for ell in range(1, M+1)), arb(0))
        candidate = radius**(-J-1)*image_radius*column_sum.sqrt()
        if best is None or upper(candidate) < upper(best):
            best = candidate
    assert best is not None
    return best


def small_vector_tail(c):
    r = abs(c)
    a_max = P**(P_CUTOFF+1)
    omitted = a_max/(1-P)
    d = r*(1+a_max)/(1-a_max*r*r)
    radius_per_a = abs(1-c*c)**2/((1-a_max*r*r)**2*(1-d*d))
    outer = d+a_max*radius_per_a*(1+d)
    assert outer < 1
    operator = omitted*radius_per_a/(1-outer*outer)
    linear = (omitted*r*(1+r*r)/(1-a_max*r*r)
              *(1/(1-outer*outer)**2-1).sqrt())
    return operator, linear


def point_data(radius_text, center_value=None):
    started = time.monotonic()
    r = arb(radius_text)
    c = r*DIRECTION if center_value is None else center_value
    cpowers = [c**k for k in range(J+1)]
    vector = acb_mat(J, M)
    vector_linear = [acb(0) for _ in range(J+1)]
    row_tail = arb(0)
    linear_mode_tail = r**(J+1)/((J+1)*(1-r*r)).sqrt()
    for factor in P_FACTORS:
        d, t = factor_geometry(c, factor)
        powers = [acb(1)]
        for _ in range(J):
            powers.append(powers[-1]*(-d))
        left = acb_mat([
            [SQRT_K[k-1]*BINOMIAL[k-1][n-1]*powers[k-n] if n <= k else 0
             for n in range(1, M+1)] for k in range(1, J+1)])
        right = acb_mat([
            [left[ell-1, n-1]*t**n/n for ell in range(1, M+1)]
            for n in range(1, M+1)])
        vector += left*right
        row_tail += vector_row_tail(d, t)
        d_power = acb(1)
        for k in range(1, J+1):
            d_power *= d
            vector_linear[k] -= (-1)**k*(d_power-cpowers[k])/SQRT_K[k-1]
        d_abs = abs(d)
        assert d_abs < 1
        linear_mode_tail += (
            d_abs**(J+1)/((J+1)*(1-d_abs*d_abs)).sqrt()
            + r**(J+1)/((J+1)*(1-r*r)).sqrt())
    for k in range(M):
        vector[k, k] += arb(1)/2
    full_columns = real_matrix(vector)
    block = arb_mat([[full_columns[i, j] for j in range(M)] for i in range(M)])
    omitted_p, omitted_linear_p = small_vector_tail(c)
    assert PADDING > omitted_p
    padded_block = block+identity(M, PADDING)
    block_midpoint = np.array([[float(padded_block[i, j].mid()) for j in range(M)]
                               for i in range(M)])
    proposed_block_gap = float(np.linalg.eigvalsh(block_midpoint)[0])
    block_gap_integer = math.floor(proposed_block_gap*1000000)-1
    assert block_gap_integer > 0, proposed_block_gap
    block_gap = arb(block_gap_integer)/1000000
    block_pivot = ldl_positive(padded_block-identity(M, block_gap))
    assert block_pivot is not None
    inverse_block = padded_block.inv()
    nystrom = full_columns*inverse_block*full_columns.transpose()
    column_error = row_tail+omitted_p
    vector_error = ((2*frobenius(full_columns)*column_error+column_error**2)
                    /block_gap)

    coefficient = acb_mat(J, SOURCE_CUTOFF)
    weighted = acb_mat(SOURCE_CUTOFF, J)
    linear_weight = acb_mat(SOURCE_CUTOFF, 1)
    for m in range(1, SOURCE_CUTOFF+1):
        previous = c**m
        current = m*(1-c*c)*previous/c
        for k in range(1, J+1):
            value = SQRT_K[k-1]*current
            coefficient[k-1, m-1] = value
            weighted[m-1, k-1] = value*G_SOURCE[m-1]/m
            following = ((m*(1-c*c)-k*(1+c*c))*current
                         -c*(k-1)*previous)/(c*(k+1))
            previous, current = current, following
        linear_weight[m-1, 0] = G_SOURCE[m-1]*c**m/m
    remaining = real_matrix(coefficient*weighted)
    remaining_linear = coefficient*linear_weight
    tau = arb_mat([
        [(vector_linear[k]+remaining_linear[k-1, 0]
          +(-1)**k*cpowers[k]/SQRT_K[k-1]).real]
        for k in range(2, J+1)])

    y, a = image_geometry(c, arb(1))
    b = y+a
    y_R, a_R = image_geometry(c, COEFFICIENT_RADIUS)
    b_R = y_R+a_R
    assert X*b*b < 1 and X*b*b_R < 1
    mixed = arb(0)
    linear_weighted = arb(0)
    for m in range(1, SOURCE_CUTOFF+1):
        nu = image_nu(m, y, a)
        nu_R = image_nu(m, y_R, a_R)
        mixed += abs(G_SOURCE[m-1])*nu*nu_R/m
        linear_weighted += abs(G_SOURCE[m-1])*r**m*nu_R/m
    mixed += a*a_R/(b*b_R)*source_tail(b*b_R, tail_first)
    remaining_mode_tail = 2*COEFFICIENT_RADIUS**(-J-1)*mixed
    remaining_source_tail = a*a/(b*b)*source_tail(b*b, tail_first)
    remaining_error = remaining_mode_tail+remaining_source_tail
    linear_weighted += a_R/b_R*source_tail(r*b_R, tail_zero)
    linear_mode_tail += COEFFICIENT_RADIUS**(-J-1)*linear_weighted
    linear_source_tail = a/b*source_tail(r*b, tail_zero)
    linear_error = linear_mode_tail+linear_source_tail+omitted_linear_p

    scalar = (1-c*c).log()
    for m in range(1, SOURCE_CUTOFF+1):
        scalar += F_SOURCE[m-1]*c**(2*m)/m
    scalar_tail = 30*r**(2*SOURCE_CUTOFF+2)/((SOURCE_CUTOFF+1)*(1-r*r))
    scalar_upper = scalar.real+scalar_tail
    metadata = {
        "center_radius": radius_text,
        "point_vector_row_tail_upper": upper(row_tail),
        "point_omitted_p_operator_upper": upper(omitted_p),
        "point_vector_nystrom_error_upper": upper(vector_error),
        "point_remaining_mode_tail_upper": upper(remaining_mode_tail),
        "point_remaining_source_tail_upper": upper(remaining_source_tail),
        "point_linear_error_upper": upper(linear_error),
        "point_scalar_upper": upper(scalar_upper),
        "point_linear_norm_upper": upper(frobenius(tau)),
        "vector_block_LDL_pivot_lower": block_pivot,
        "vector_block_gap_rational": f"{block_gap_integer}/1000000",
        "point_seconds": time.monotonic()-started,
    }
    return {
        "r": r, "c": c, "nystrom": nystrom, "remaining": remaining,
        "vector_error": vector_error, "remaining_error": remaining_error,
        "tau": tau, "linear_error": linear_error, "scalar": scalar_upper,
        "metadata": metadata,
    }


def derivative_bound(radius_upper, height_upper=None):
    r = radius_upper
    y = (2*r*DIRECTION.imag/(1-r*r)
         if height_upper is None else height_upper)
    a = (1+y*y).sqrt()
    b = y+a
    nu = [image_nu(m, y, a) for m in range(SOURCE_CUTOFF+2)]
    derivative_rem = sum((
        abs(G_SOURCE[m-1])*nu[m]*(nu[m-1]+nu[m+1])
        for m in range(1, SOURCE_CUTOFF+1)), arb(0))
    derivative_rem += a*a/b**3*(
        (1+b*b)*source_tail(b*b, tail_second)
        +(b*b-1)*source_tail(b*b, tail_first))
    derivative_rem *= 2/(1-r*r)

    derivative_linear = 1/(1-r*r)
    derivative_scalar = 2*r/(1-r*r)
    for m in range(1, SOURCE_CUTOFF+1):
        derivative_linear += abs(F_SOURCE[m-1])*(
            r**(m-1)*nu[m]+r**m*(nu[m-1]+nu[m+1])/(1-r*r))
        derivative_scalar += 2*abs(F_SOURCE[m-1])*r**(2*m-1)
    z = r*b
    # The full physical bound |f_m|<30 bounds every omitted source.
    n = SOURCE_CUTOFF+1
    first = tail_first(z)
    zero = tail_zero(z)
    derivative_linear += 30*a*(
        first/z+((first-zero)/b**2+(first+zero))/(1-r*r))
    derivative_scalar += 60*r**(2*n-1)/(1-r*r)
    return derivative_rem, derivative_linear, derivative_scalar


def panel_certificate(point, half_width_text, control_radius_text,
                      displacement_upper=None, radius_upper=None,
                      height_upper=None):
    h = arb(half_width_text)
    displacement = h if displacement_upper is None else displacement_upper
    control_radius = arb(control_radius_text)
    r, c = point["r"], point["c"]
    assert 0 < displacement < control_radius
    control_height = 2*(c.imag+control_radius)/(1-(r+control_radius)**2)
    if not control_height < NESTING:
        return None
    theta = (control_radius-displacement)/(control_radius+displacement)
    derivative_rem, derivative_linear, derivative_scalar = derivative_bound(
        r+h if radius_upper is None else radius_upper, height_upper)
    epsilon = (theta*point["vector_error"]+point["remaining_error"]
               +displacement*derivative_rem)
    scalar_tail_gap = arb(1)/2-epsilon
    if not scalar_tail_gap > 0:
        return None
    full = (identity(J, scalar_tail_gap)+theta*point["nystrom"]
            -point["remaining"])
    finite = arb_mat([[full[i, j] for j in range(1, J)] for i in range(1, J)])
    midpoint = np.array([[float(finite[i, j].mid()) for j in range(J-1)]
                         for i in range(J-1)])
    proposed = min(float(np.linalg.eigvalsh(midpoint)[0]),
                   lower(scalar_tail_gap))
    gap_integer = math.floor(proposed*1000)-1
    if gap_integer < 10:
        return None
    gap = arb(gap_integer)/1000
    pivot = ldl_positive(finite-identity(J-1, gap))
    if pivot is None:
        return None
    solved = finite.solve(point["tau"])
    quadratic = (point["tau"].transpose()*solved)[0, 0]
    assert quadratic >= 0
    delta_tau = point["linear_error"]+displacement*derivative_linear
    resolvent = (quadratic.sqrt()+delta_tau/gap.sqrt())**2
    scalar = point["scalar"]+displacement*derivative_scalar
    rate = scalar+resolvent
    return {
        "radial_center": point["metadata"]["center_radius"],
        "radial_half_width": half_width_text,
        "path_displacement_upper": upper(displacement),
        "complex_control_radius": control_radius_text,
        "complex_control_height_upper": upper(control_height),
        "Harnack_factor_lower": lower(theta),
        "remaining_derivative_upper": upper(derivative_rem),
        "linear_derivative_upper": upper(derivative_linear),
        "scalar_derivative_upper": upper(derivative_scalar),
        "complete_upper_operator_error": upper(epsilon),
        "scalar_infinite_tail_gap_lower": lower(scalar_tail_gap),
        "complete_gap_rational": f"{gap_integer}/1000",
        "finite_LDL_pivot_lower": pivot,
        "finite_resolvent_quadratic_upper": upper(quadratic),
        "complete_source_error_upper": upper(delta_tau),
        "complete_resolvent_upper": upper(resolvent),
        "complete_scalar_upper": upper(scalar),
        "complete_rate_upper": upper(rate),
        "negative": bool(rate < 0),
    }


def choose_control_radius(point):
    # The decimal is merely a proposal; panel_certificate checks nesting.
    r = float(point["r"].mid())
    ci = float(point["c"].imag.mid())
    ynest = lower(NESTING)
    discriminant = 1+ynest*ynest+2*ynest*(r-ci)
    maximum = (-1-ynest*r+math.sqrt(discriminant))/ynest
    return format(0.95*maximum, ".14g")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--probe", type=str)
    parser.add_argument("--start", type=str, default="0.05")
    parser.add_argument("--stop", type=str, default="0.36")
    parser.add_argument("--resume", action="store_true")
    args = parser.parse_args()
    if args.probe:
        point = point_data(args.probe)
        control = choose_control_radius(point)
        results = []
        for h in ("0.00025", "0.0005", "0.001", "0.002", "0.004"):
            panel = panel_certificate(point, h, control)
            results.append(panel)
        record = {
            "status": "New54 point and interval assessments; not a connected cover.",
            "point": point["metadata"], "panel": results,
        }
        output = Path(__file__).with_name("one-nome-inner-point-assessment-54.json")
        output.write_text(json.dumps(record, indent=2)+"\n")
        print(json.dumps(record, indent=2), flush=True)
        return
    assert args.start == "0.05" and args.stop == "0.36"
    output = Path(__file__).with_suffix(".json")
    endpoint_path = Path(__file__).with_name("one-nome-inner-point-assessment-54.json")
    endpoint_record = json.loads(endpoint_path.read_text())
    assert endpoint_record["point"]["center_radius"] == "0.36"
    endpoint = next(row for row in endpoint_record["panel"]
                    if row and row["radial_half_width"] == "0.001")
    assert endpoint["negative"] and endpoint["complete_rate_upper"] < -0.27
    endpoint = {**endpoint_record["point"], **endpoint,
                "left": "0.359", "right": "0.36",
                "proof_input": endpoint_path.name,
                "quadratic_rate_lower": lower(
                    -arb(endpoint["complete_rate_upper"])/arb("0.36")**2)}
    rows = []
    if args.resume and output.exists():
        previous = json.loads(output.read_text())
        assert previous["configuration"] == {
            "precision_bits": ctx.prec, "rows": J, "vector_columns": M,
            "p_cutoff": P_CUTOFF, "remaining_source_cutoff": SOURCE_CUTOFF,
            "coefficient_radius": "1.2", "phase": "atan(2/3)",
        }
        rows = previous["cell"]
    left = Decimal(rows[-1]["right"]) if rows else Decimal("0.05")
    target = Decimal("0.359")
    started = time.monotonic()

    def write_result(status):
        rate = min([row["quadratic_rate_lower"] for row in rows]
                   +[endpoint["quadratic_rate_lower"]])
        gap = min([float(row["complete_gap_rational"].split('/')[0])/1000
                   for row in rows]+[0.362])
        record = {
            "status": status,
            "configuration": {
                "precision_bits": ctx.prec, "rows": J, "vector_columns": M,
                "p_cutoff": P_CUTOFF, "remaining_source_cutoff": SOURCE_CUTOFF,
                "coefficient_radius": "1.2", "phase": "atan(2/3)",
            },
            "computation_thread_limit": 1,
            "physical_source": "theta=13/10; p=exp(-13/170-5*pi*i/102); q=p^50; xi=i*exp(-13/10)",
            "requested_interval": ["0.05", "0.36"],
            "new_connected_part": ["0.05", str(left)],
            "cell_count": len(rows)+1,
            "minimum_quadratic_rate_lower": rate,
            "minimum_complete_gap_lower": gap,
            "new_point_seconds_total": sum(row["point_seconds"] for row in rows),
            "current_process_seconds": time.monotonic()-started,
            "endpoint_reuse": endpoint,
            "cell": rows,
            "scope": "Every cell bounds the complete operator, full resolvent source, and scalar, with the original coarea measure. No finite-matrix diagnostic substitutes for infinite tails.",
        }
        output.write_text(json.dumps(record, indent=2)+"\n")
        return record

    while left < target:
        right = min(left+Decimal("0.002"), target)
        midpoint = (left+right)/2
        half_width = (right-left)/2
        point = point_data(str(midpoint))
        control = choose_control_radius(point)
        panel = panel_certificate(point, str(half_width), control)
        if panel is None or not panel["negative"]:
            print(json.dumps({"failed_interval": [str(left), str(right)],
                              "point": point["metadata"], "panel": panel}, indent=2), flush=True)
            write_result("Incomplete connected cover: a displayed cell did not certify.")
            raise AssertionError("The connected cover is incomplete.")
        row = {**point["metadata"], **panel, "left": str(left), "right": str(right),
               "quadratic_rate_lower": lower(
                   -arb(panel["complete_rate_upper"])/arb(str(right))**2)}
        rows.append(row)
        left = right
        write_result("In progress: all displayed cells certified; connected target not yet complete.")
        if len(rows) % 10 == 0 or left == target:
            print(json.dumps({"certified_through": str(left), "new_cells": len(rows),
                              "cell_rate_upper": row["complete_rate_upper"],
                              "cell_quadratic_rate_lower": row["quadratic_rate_lower"],
                              "seconds": time.monotonic()-started}), flush=True)
    assert rows[0]["left"] == "0.05" and rows[-1]["right"] == endpoint["left"]
    for previous, following in zip(rows, rows[1:]):
        assert previous["right"] == following["left"]
    final = write_result("Successful outward complete-operator connected interval certificate on [0.05,0.36].")
    assert final["minimum_quadratic_rate_lower"] > 2
    final["rounded_quadratic_rate"] = "Re S + tau^*(I-H)^(-1) tau <= -2 r^2 throughout [1/20,9/25]."
    final["rounded_complete_gap"] = "I-H >= (1/3) I throughout [1/20,9/25]."
    assert final["minimum_complete_gap_lower"] > 1/3
    output.write_text(json.dumps(final, indent=2)+"\n")
    print(json.dumps({key: value for key, value in final.items()
                      if key not in ("cell", "endpoint_reuse")}, indent=2), flush=True)


if __name__ == "__main__":
    main()
