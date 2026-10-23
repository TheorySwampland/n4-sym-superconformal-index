"""Ball-arithmetic winding certificate for the full SU(2) scalar disk.

Run: uv run --with python-flint python <this-file>
All infinite source and pure-vector tails are bounded analytically.
"""

import json
from pathlib import Path
from time import monotonic

from flint import acb, arb, fmpq, ctx


ctx.prec = 128
R = arb(fmpq(2, 7))
p = acb(arb(fmpq(9, 10)), arb(fmpq(-1, 4)))
pr = abs(p)
radius = arb(fmpq(99, 100))
sample_radius = arb(fmpq(11, 10))
bound_radius = arb(fmpq(6, 5))
source_modes = 160
reference_modes = 64
gauge_grid = 512
source_grid = 1024
polynomial_degree = 512


def geometric_log_tail(base, cutoff):
    return base ** (cutoff + 1) / ((cutoff + 1) * (1 - base))


def source_bound(a, cutoff=source_modes):
    """Bound sum_m sup_|w|<=a |t_m(w)|/m, with a rigorous tail."""
    s = R*a
    q = s**3/pr
    total = arb(0)
    power_p = acb(1)
    terms = []
    for m in range(1, cutoff+1):
        power_p *= p
        term = (3*s**m + 3*s**(2*m))/(abs(1-power_p)*(1-q**m))
        term += q**m/(1-q**m)
        term /= m
        terms.append(term)
        total += term
    tail = 3*(geometric_log_tail(s, cutoff)+geometric_log_tail(s*s, cutoff))
    tail /= (1-pr**(cutoff+1))*(1-q**(cutoff+1))
    tail += geometric_log_tail(q, cutoff)/(1-q**(cutoff+1))
    return total+tail, tail, terms


def add_complex_error(value, error):
    rad = error.upper()
    return value + acb(arb(0, rad), arb(0, rad))


def midpoint_float(value):
    return float(value.mid())


def upper_float(value):
    return float(value.upper())


def lower_float(value):
    return float(value.lower())


def main():
    started = monotonic()
    B_sample, source_tail, source_terms = source_bound(sample_radius)
    B_outer, _, _ = source_bound(bound_radius)
    # Exact N=2 core norm is sum_{j>=0}|p|^{j(j+1)} <= 1/(1-|p|^2).
    reference_norm = 1/(1-pr*pr).sqrt()
    maximum_outer = reference_norm*(3*B_outer).exp()

    weight_coeff = [acb(0) for _ in range(gauge_grid)]
    weight_coeff[0] = acb(1)
    annular_weight_bound = arb(1)
    for k in range(1, reference_modes+1):
        weight = (-1)**k*(p**(k*(k-1)//2)+p**(k*(k+1)//2))/2
        weight_coeff[k] = weight_coeff[-k] = weight
        annular_weight_bound += abs(weight)*(arb(2)**k+arb(2)**(-k))
    gauge_weights = acb.dft(weight_coeff)
    annular_source_bound = sum((term*(1+arb(2)**m+arb(2)**(-m))
                               for m, term in enumerate(source_terms, start=1)), arb(0))

    # Pure-vector Fourier tail is Gaussian in k. The source is bounded on |z|=1.
    reference_tail = 2*pr**(reference_modes*(reference_modes+1)//2)
    reference_tail /= 1-pr**(reference_modes+1)
    error_reference = (3*B_sample).exp()*reference_tail
    error_source = reference_norm*(3*B_sample).exp()*(3*source_tail).expm1()
    error_gauge = 2*annular_weight_bound*annular_source_bound.exp()/(arb(2)**gauge_grid-1)
    error_value = error_reference+error_source+error_gauge
    assert error_value < arb("1e-30")

    p_powers = [p**m for m in range(1, source_modes+1)]
    values = []
    for j in range(source_grid):
        w = sample_radius*acb(arb(fmpq(2*j, source_grid))).exp_pi_i()
        x = R*w
        q = x**3/p
        xm = qm = acb(1)
        coefficients = [acb(0) for _ in range(gauge_grid)]
        constant = acb(0)
        for m, pm in enumerate(p_powers, start=1):
            xm *= x
            qm *= q
            term = (3*xm-3*xm*xm-qm*(1-pm))/((1-pm)*(1-qm)*m)
            coefficients[m] = coefficients[-m] = term
            constant += term
        coefficients[0] = constant
        sampled_source = acb.dft(coefficients)
        value = sum((v.exp()*weight for v, weight in zip(sampled_source, gauge_weights)), acb(0))/gauge_grid
        values.append(add_complex_error(value, error_value))
        if (j+1) % 256 == 0:
            print(json.dumps({"sampled": j+1, "total": source_grid,
                              "seconds": round(monotonic()-started, 2)}), flush=True)

    # DFT gives aliased Taylor coefficients, with the analytic error below.
    transformed = acb.dft(values)
    polynomial = [transformed[k]/(source_grid*sample_radius**k)
                  for k in range(polynomial_degree+1)]
    alias_ratio = sample_radius/bound_radius
    inner_ratio = radius/bound_radius
    error_alias = maximum_outer*alias_ratio**source_grid
    error_alias /= (1-alias_ratio**source_grid)*(1-inner_ratio)
    error_taylor = maximum_outer*inner_ratio**(polynomial_degree+1)/(1-inner_ratio)
    error_analytic = error_alias+error_taylor
    assert error_analytic < arb("1e-20")

    scaled_coefficients = [coefficient*radius**k for k, coefficient in enumerate(polynomial)]
    second_derivative = sum((k*k*abs(coefficient)
                             for k, coefficient in enumerate(scaled_coefficients)), arb(0))

    dense_grid = 2048
    while True:
        dense_coefficients = scaled_coefficients + [acb(0)]*(dense_grid-len(scaled_coefficients))
        # Inverse DFT samples at positive angles; multiply by grid normalization.
        sampled_polynomial = [v*dense_grid for v in acb.dft(dense_coefficients, inverse=True)]
        polygon_distance = None
        angle_sum = arb(0)
        for j, value in enumerate(sampled_polynomial):
            next_value = sampled_polynomial[(j+1) % dense_grid]
            endpoint = min(abs(value).lower(), abs(next_value).lower())
            segment_lower = arb(endpoint)-abs(next_value-value)/2
            if polygon_distance is None or segment_lower.lower() < polygon_distance.lower():
                polygon_distance = segment_lower
            angle_sum += (next_value/value).arg()
        step = 2*arb.pi()/dense_grid
        interpolation_error = second_derivative*step*step/8
        total_curve_error = interpolation_error+error_analytic
        if polygon_distance > total_curve_error:
            break
        dense_grid *= 2
        assert dense_grid <= 131072, "Need a better interpolation bound."

    winding = angle_sum/(2*arb.pi())
    integer = round(midpoint_float(winding))
    assert winding > integer-arb("0.25")
    assert winding < integer+arb("0.25")
    assert integer == 2, winding
    report = {
        "rank": 2,
        "R": "2/7",
        "p": "9/10 - i/4",
        "contour_radius": "99/100",
        "source_modes": source_modes,
        "reference_modes": reference_modes,
        "gauge_grid": gauge_grid,
        "source_grid": source_grid,
        "polynomial_degree": polynomial_degree,
        "dense_grid": dense_grid,
        "ball_precision_bits": ctx.prec,
        "full_index_zero_count": integer,
        "source_bound_at_outer_radius_upper": upper_float(B_outer),
        "sample_value_analytic_error_upper": upper_float(error_value),
        "polynomial_analytic_error_upper": upper_float(error_analytic),
        "polygon_distance_lower": lower_float(polygon_distance),
        "curve_to_polygon_error_upper": upper_float(total_curve_error),
        "winding_interval": str(winding),
        "elapsed_seconds": round(monotonic()-started, 3),
        "claim_scope": "Exact SU(2) only; no growing-rank conclusion.",
    }
    destination = Path(__file__).with_name("global-rank-two-winding-33.json")
    destination.write_text(json.dumps(report, indent=2)+"\n")
    print(json.dumps(report, indent=2), flush=True)


if __name__ == "__main__":
    main()
