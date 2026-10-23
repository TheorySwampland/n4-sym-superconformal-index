"""Certified full SU(3) winding by the exact cubic Fourier contraction.

Run: uv run --with python-flint python <this-file>
The imported rank-two helper supplies the same exact rational physical slice.
"""

import json
from pathlib import Path
from time import monotonic

from flint import acb, arb, fmpq, ctx

from global_rank_two_winding_33 import (
    R, p, pr, source_bound, add_complex_error,
    midpoint_float, upper_float, lower_float,
)


ctx.prec = 128
radius = arb(fmpq(99, 100))
sample_radius = arb(fmpq(11, 10))
bound_radius = arb(fmpq(9, 5))
source_modes = 160
reference_modes = 64
gauge_grid = 256
source_grid = 512
polynomial_degree = 256


def pochhammer(value, cutoff=1200):
    partial = acb(1)
    # Independent binary powers avoid rectangular-ball wrapping from repeatedly
    # multiplying a complex number with |Re value|+|Im value|>1.
    for m in range(1, cutoff+1):
        partial *= 1-value**m
    r = abs(value)
    tail = r**(cutoff+1)/((1-r)*(1-r**(cutoff+1)))
    return partial*acb(arb(0, tail.upper()), arb(0, tail.upper())).exp()


def main():
    started = monotonic()
    B_sample, source_tail, source_terms = source_bound(sample_radius, source_modes)
    B_outer, _, _ = source_bound(bound_radius, source_modes)
    P = pochhammer(p)
    prefactor = 4/(3*P)
    # Euler product dominates the N=3 core generating function.
    real_P = pochhammer(acb(pr*pr))
    reference_norm = 1/real_P.real.sqrt()
    maximum_outer = reference_norm*(8*B_outer).exp()

    weight_coeff = [acb(0) for _ in range(gauge_grid)]
    weight_coeff[0] = acb(1)
    weight_l1 = arb(1)
    annulus = arb(fmpq(21, 40)).exp()
    annular_weight_one = annular_weight_two = arb(1)
    for k in range(1, reference_modes+1):
        weight = (-1)**k*(p**(k*(k-1)//2)+p**(k*(k+1)//2))/2
        weight_coeff[k] = weight_coeff[-k] = weight
        weight_l1 += 2*abs(weight)
        annular_weight_one += abs(weight)*(annulus**k+annulus**(-k))
        annular_weight_two += abs(weight)*(annulus**(2*k)+annulus**(-2*k))
    gauge_weights = acb.dft(weight_coeff)
    annular_source = sum((term*(2+2*(annulus**m+annulus**(-m))
                                      +annulus**(2*m)+annulus**(-2*m))
                          for m, term in enumerate(source_terms, start=1)), arb(0))

    reference_tail = 2*pr**(reference_modes*(reference_modes+1)//2)
    reference_tail /= 1-pr**(reference_modes+1)
    error_reference = abs(prefactor)*(8*B_sample).exp()
    error_reference *= 3*reference_tail*(weight_l1+reference_tail)**2
    error_source = reference_norm*(8*B_sample).exp()*(8*source_tail).expm1()
    alias = 2/(annulus**gauge_grid-1)
    error_gauge = abs(prefactor)*annular_source.exp()*annular_weight_one**2*annular_weight_two
    error_gauge *= 2*alias+alias*alias
    error_value = error_reference+error_source+error_gauge
    assert error_value < arb("1e-8"), error_value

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
            coefficients[m % gauge_grid] += term
            coefficients[(-m) % gauge_grid] += term
            constant += term
        sampled_source = acb.dft(coefficients)
        sampled_kernel = [v.exp()*weight for v, weight in zip(sampled_source, gauge_weights)]
        kernel_coefficients = [v/gauge_grid for v in acb.dft(sampled_kernel)]
        value = prefactor*(2*constant).exp()*sum((v**3 for v in kernel_coefficients), acb(0))
        values.append(add_complex_error(value, error_value))
        if (j+1) % 128 == 0:
            print(json.dumps({"sampled": j+1, "total": source_grid,
                              "seconds": round(monotonic()-started, 2)}), flush=True)

    transformed = acb.dft(values)
    polynomial = [transformed[k]/(source_grid*sample_radius**k)
                  for k in range(polynomial_degree+1)]
    alias_ratio = sample_radius/bound_radius
    inner_ratio = radius/bound_radius
    error_alias = maximum_outer*alias_ratio**source_grid
    error_alias /= (1-alias_ratio**source_grid)*(1-inner_ratio)
    error_taylor = maximum_outer*inner_ratio**(polynomial_degree+1)/(1-inner_ratio)
    error_analytic = error_alias+error_taylor
    assert error_analytic < arb("1e-15"), error_analytic

    scaled_coefficients = [coefficient*radius**k for k, coefficient in enumerate(polynomial)]
    second_derivative = sum((k*k*abs(coefficient)
                             for k, coefficient in enumerate(scaled_coefficients)), arb(0))
    dense_grid = 2048
    while True:
        dense_coefficients = scaled_coefficients+[acb(0)]*(dense_grid-len(scaled_coefficients))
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
        total_curve_error = second_derivative*step*step/8+error_analytic
        if polygon_distance > total_curve_error:
            break
        dense_grid *= 2
        assert dense_grid <= 131072

    winding = angle_sum/(2*arb.pi())
    integer = round(midpoint_float(winding))
    assert winding > integer-arb("0.25")
    assert winding < integer+arb("0.25")
    assert integer == 0, winding
    report = {
        "rank": 3,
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
        "sample_value_analytic_error_upper": upper_float(error_value),
        "polynomial_analytic_error_upper": upper_float(error_analytic),
        "polygon_distance_lower": lower_float(polygon_distance),
        "curve_to_polygon_error_upper": upper_float(total_curve_error),
        "winding_interval": str(winding),
        "elapsed_seconds": round(monotonic()-started, 3),
        "claim_scope": "Exact SU(3) only; comparison with rank two proves no rank monotonicity here.",
    }
    destination = Path(__file__).with_name("global-rank-three-winding-33.json")
    destination.write_text(json.dumps(report, indent=2)+"\n")
    print(json.dumps(report, indent=2), flush=True)


if __name__ == "__main__":
    main()
