"""Certify the sign of a critical Gaussian microcell value with Arb balls.

Run:
    uv run --with python-flint python finite-beta-microcell-sector-certificate.py

The default point is K=9 and a_i=i/K^2. All phase arguments are exact
rationals before certified acb evaluation. The finite-center identity and
colored mixed discriminant are equations (10)--(13) of the companion note.
"""

import argparse
import json
import math
import time

from flint import acb, acb_mat, ctx, fmpq
import flint


def single_offset_value(k: int) -> acb:
    """Evaluate a=(0,...,0,1/(2K)) using one distinct matrix color."""
    epsilon = k % 2
    denominator = 4 * k * k
    order = 2 * denominator
    roots = [acb(fmpq(index, denominator)).exp_pi_i() for index in range(order)]
    total = acb(0)
    for p in range(k * k):
        # For odd K these nodes have M_0=0 exactly and contribute zero.
        if epsilon and p % k == 0 and k > 1:
            continue
        t = 2 * p + epsilon - 1
        matrices = []
        for color in range(2):
            moments = {}
            for n in range(-k + 1, k):
                moment = acb(0)
                for r in range(-k, k):
                    h = 2 * r + color
                    exponent = (k * h * h + 4 * k * n * h + 2 * t * h) % order
                    moment += roots[exponent]
                moments[n] = moment / k
            matrices.append(
                acb_mat([[moments[j - ell] for ell in range(k)] for j in range(k)])
            )
        if k == 1:
            mixed = matrices[1][0, 0]
        else:
            product = matrices[0].inv() * matrices[1]
            trace = sum((product[j, j] for j in range(k)), acb(0))
            mixed = matrices[0].det() * trace / k
        phase = fmpq(t * t, 4 * k * k) - fmpq(1, 4) - fmpq(k * k - 1, 12)
        total += acb(phase).exp_pi_i() * mixed
    return total / k


def certify(population: int, precision: int, include_single_offset: bool) -> dict:
    ctx.prec = precision
    k = population
    epsilon = k % 2
    root_denominator = k**3
    root_order = 2 * root_denominator
    roots = [
        acb(fmpq(index, root_denominator)).exp_pi_i()
        for index in range(root_order)
    ]
    total = acb(0)
    started = time.monotonic()

    for p in range(k * k):
        # xi_p = t/(2K), u=(Kr+i)/K^2, all exactly rational.
        t = 2 * p + epsilon - k + 1
        matrices = []
        for color in range(k):
            moments = {}
            for n in range(-k + 1, k):
                moment = acb(0)
                for r in range(-k, k):
                    numerator = k * r + color
                    exponent = (
                        numerator * numerator + (2 * n * k + t) * numerator
                    ) % root_order
                    moment += roots[exponent]
                moments[n] = moment / k
            matrices.append(
                acb_mat([[moments[j - ell] for ell in range(k)] for j in range(k)])
            )

        # Inclusion-exclusion extracts [t_1 ... t_K] det(sum_i t_i M_i).
        coefficient = acb(0)
        subset_matrix = acb_mat(k, k)
        previous_gray = 0
        for index in range(1, 1 << k):
            gray = index ^ (index >> 1)
            changed = gray ^ previous_gray
            color = changed.bit_length() - 1
            if gray & changed:
                subset_matrix += matrices[color]
            else:
                subset_matrix -= matrices[color]
            determinant = subset_matrix.det()
            if (k - gray.bit_count()) % 2:
                coefficient -= determinant
            else:
                coefficient += determinant
            previous_gray = gray

        phase = (
            fmpq(t * t, 4 * k * k)
            - fmpq(1, 4)
            - fmpq(k * k - 1, 12)
        )
        total += acb(phase).exp_pi_i() * coefficient

    normalized = total / (k * math.factorial(k))
    result = {
        "population": k,
        "offset": "a_i=i/K^2 for i=0,...,K-1",
        "precision_bits": precision,
        "python_flint_version": flint.__version__,
        "root_order": root_order,
        "center_node_count": k * k,
        "determinant_count": k * k * ((1 << k) - 1),
        "Q_over_tau_real_ball": normalized.real.str(50),
        "Q_over_tau_imag_ball": normalized.imag.str(50),
        "strictly_negative_real_part_certified": bool(normalized.real < 0),
        "elapsed_seconds": time.monotonic() - started,
    }
    if include_single_offset:
        single = single_offset_value(k)
        orientation = single.real * normalized.imag - single.imag * normalized.real
        origin_in_triangle = (
            single.real > 0
            and single.imag < 0
            and normalized.real < 0
            and normalized.imag > 0
            and orientation < 0
        )
        result.update(
            {
                "single_offset": "a=(0,...,0,1/(2K))",
                "single_Q_over_tau_real_ball": single.real.str(50),
                "single_Q_over_tau_imag_ball": single.imag.str(50),
                "orientation_ball": orientation.str(50),
                "origin_strictly_inside_anchor_single_ramp_triangle_certified": bool(
                    origin_in_triangle
                ),
            }
        )
    return result


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--population", type=int, default=9)
    parser.add_argument("--precision", type=int, default=256)
    parser.add_argument("--include-single-offset", action="store_true")
    args = parser.parse_args()
    if args.population < 1 or args.precision < 64:
        parser.error("population must be positive and precision must be at least 64")
    result = certify(args.population, args.precision, args.include_single_offset)
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
