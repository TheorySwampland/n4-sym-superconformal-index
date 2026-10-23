#!/usr/bin/env python3
"""Canonical coherent determinant with complete-source, winding, and roundoff bounds.

Uses one FLINT thread. The scalar planner bounds all omitted terms before any
matrix determinant is evaluated. There is no truncation of the physical source
inside the retained coefficient range.
"""

from __future__ import annotations

import argparse
from fractions import Fraction
import json
import math
from pathlib import Path
import resource
import time

from flint import acb, acb_mat, acb_poly, arb, arb_series, ctx


def rational(value):
    value = Fraction(value)
    return arb(value.numerator) / value.denominator


def upper(value):
    return arb(value.upper())


def lower(value):
    return arb(value.lower())


class Source:
    def __init__(self, nome):
        self.nome = nome
        self.q = upper(abs(nome))
        self.alpha = [arb(0)]
        self.power = acb(1)

    def extend(self, degree):
        while len(self.alpha) <= degree:
            self.power *= self.nome
            self.alpha.append(1 / abs(1 - self.power))

    def log_a_bounds(self, radius, prefix=512):
        self.extend(prefix)
        power = arb(1)
        partial = arb(0)
        for m in range(1, prefix + 1):
            power *= radius
            partial += self.alpha[m] * power / m
        # alpha_m <= 1/(1-q**m); every term in log A is positive.
        tail = radius ** (prefix + 1) / (
            (prefix + 1) * (1 - radius) * (1 - self.q ** (prefix + 1))
        )
        return lower(partial), upper(partial + tail), upper(tail)

    def coefficients(self, rank, count, radius=None, positive_recurrence=False):
        self.extend(count - 1)
        radius = arb(1) if radius is None else radius
        power = arb(1)
        if positive_recurrence:
            weights = [arb(0)]
            for m in range(1, count):
                power *= radius
                weights.append(rank * self.alpha[m] * power)
            coefficients = [arb(1)]
            for n in range(1, count):
                coefficients.append(sum(
                    (weights[m] * coefficients[n - m] for m in range(1, n + 1)),
                    arb(0),
                ) / n)
            return coefficients
        ctx.cap = count
        logarithm = [arb(0)]
        for m in range(1, count):
            power *= radius
            logarithm.append(rank * self.alpha[m] * power / m)
        series = arb_series(logarithm, prec=count).exp()
        return [series[m] for m in range(count)]


def plan(rank, source, activity, damping, relative_error, radii):
    radius = upper(abs(activity).sqrt())
    norm_radius = abs(activity) / damping
    if not norm_radius < 1:
        raise ValueError("The coherent normalization radius must be below one.")
    norm_log_lo, norm_log_hi, norm_log_tail = source.log_a_bounds(norm_radius)
    norm_lo = lower((rank * rank * norm_log_lo).exp())
    norm_hi = upper((rank * rank * norm_log_hi).exp())
    target = norm_lo * relative_error
    candidates = []
    for r_fraction in radii:
        r = rational(r_fraction)
        if not radius < r < 1:
            continue
        _, log_a_hi, _ = source.log_a_bounds(r)
        a = upper(radius / r)
        source_bound = upper((2 * rank * log_a_hi).exp() / (1 - a * a))
        q = source.q

        # Uniform bound for every matrix entry on the auxiliary unit circle.
        theta_cutoff = 24
        theta = arb(1)
        for k in range(1, theta_cutoff + 1):
            theta += 2 * a ** (rank * k) * q ** (rank * k * (k - 1) // 2)
        first = theta_cutoff + 1
        theta += 2 * a ** (rank * first) * q ** (rank * first * (first - 1) // 2) / (
            1 - a**rank * q ** (rank * first)
        )
        matrix_bound = upper(source_bound * a ** (1 - rank) * theta)
        perturbation_factor = upper(
            arb(rank) ** (arb(rank) / 2 + 1) * matrix_bound ** (rank - 1)
        )

        winding = None
        for k_cutoff in range(1, 161):
            winding = upper(
                2 * source_bound * a ** (1 - rank)
                * a ** (rank * (k_cutoff + 1))
                * q ** (rank * k_cutoff * (k_cutoff + 1) // 2)
                / (1 - a**rank * q ** (rank * (k_cutoff + 1)))
            )
            if (perturbation_factor * winding).upper() < (target / 4).lower():
                break
        else:
            continue

        log_needed = upper((4 * perturbation_factor * matrix_bound / target).log())
        j_real = upper(log_needed / (-2 * a.log()))
        source_terms = max(1, math.ceil(float(j_real.upper())) + 2)
        source_tail = upper(matrix_bound * a ** (2 * source_terms))
        total_error = upper(perturbation_factor * (source_tail + winding))
        assert total_error.upper() < target.lower()
        ell_max = rank * k_cutoff + rank - 1
        sample_count = rank * k_cutoff + 1
        cost = (
            ell_max * source_terms
            + sample_count * rank * rank * (2 * k_cutoff + 1)
            + sample_count * rank**3
        )
        candidates.append({
            "source_radius_fraction": str(r_fraction),
            "source_radius": str(r),
            "source_terms": source_terms,
            "winding_cutoff": k_cutoff,
            "moment_maximum_index": ell_max,
            "coefficient_count": source_terms + ell_max,
            "auxiliary_sample_count": sample_count,
            "estimated_scalar_operation_count": cost,
            "positive_recurrence_product_count": (
                (source_terms + ell_max) * (source_terms + ell_max - 1) // 2
            ),
            "entry_bound": matrix_bound,
            "entry_source_tail": source_tail,
            "entry_winding_tail": winding,
            "determinant_tail": total_error,
            "normalization_lower": norm_lo,
            "normalization_upper": norm_hi,
            "normalization_log_tail": norm_log_tail,
            "normalization_radius": norm_radius,
        })
    if not candidates:
        raise ValueError("No supplied source radius produced a feasible tail plan.")
    return min(candidates, key=lambda row: row["estimated_scalar_operation_count"])


def serialize_plan(planned):
    return {
        key: (str(value) if isinstance(value, arb) else value)
        for key, value in planned.items()
    }


def canonical(rank, source, activity, planned, reference=None):
    construction_start = time.monotonic()
    source_terms = planned["source_terms"]
    k_cutoff = planned["winding_cutoff"]
    ell_max = planned["moment_maximum_index"]
    sample_count = planned["auxiliary_sample_count"]
    radius = abs(activity).sqrt()
    coefficients = source.coefficients(
        rank, planned["coefficient_count"], radius=radius,
        positive_recurrence=True,
    )
    t = activity.sqrt()
    phase = activity / (radius * radius)
    t_phase = t / radius
    t_power = acb(1)
    moments = []
    for ell in range(ell_max + 1):
        polynomial = acb_poly([
            coefficients[n] * coefficients[n + ell]
            for n in range(source_terms)
        ])
        moments.append(t_power * polynomial(phase))
        t_power *= t_phase

    nome_powers = {}
    entries = []
    for i in range(rank):
        row = []
        for j in range(rank):
            terms = []
            for k in range(-k_cutoff, k_cutoff + 1):
                ell = rank * k + j - i
                exponent = rank * k * (k - 1) // 2 + j * k
                assert exponent >= 0
                if exponent not in nome_powers:
                    nome_powers[exponent] = source.nome**exponent
                terms.append(nome_powers[exponent] * moments[abs(ell)])
            row.append(terms)
        entries.append(row)
    construction_seconds = time.monotonic() - construction_start

    determinant_sum = acb(0)
    determinant_absolute_sum = arb(0)
    for sample in range(sample_count):
        y = acb(0, 2 * arb.pi() * sample / sample_count).exp()
        powers = [y ** (-k_cutoff)]
        for _ in range(2 * k_cutoff):
            powers.append(powers[-1] * y)
        matrix = acb_mat([
            [
                sum(
                    (coefficient * y_power for coefficient, y_power in zip(entries[i][j], powers)),
                    acb(0),
                )
                for j in range(rank)
            ]
            for i in range(rank)
        ])
        value = matrix.det()
        determinant_sum += value
        determinant_absolute_sum += abs(value)
    approximate = determinant_sum / sample_count
    tail = planned["determinant_tail"]
    lower_modulus = max(
        arb(0), lower(abs(approximate)) - tail,
        key=lambda value: float(value.lower()),
    )
    upper_modulus = upper(abs(approximate)) + tail
    probe_lower = lower(lower_modulus / planned["normalization_upper"])
    probe_upper = upper(upper_modulus / planned["normalization_lower"])
    # Rectangular enclosure of a disk of radius tail about the computed ball.
    error_ball = arb(0, tail)
    enclosed = approximate + acb(error_ball, error_ball)
    result = {
        "canonical_truncated_ball": str(approximate),
        "canonical_full_enclosure": str(enclosed),
        "canonical_modulus_lower": str(lower_modulus),
        "canonical_modulus_upper": str(upper_modulus),
        "damped_probe_lower": str(probe_lower),
        "damped_probe_upper": str(probe_upper),
        "damped_probe_lower_float": (
            math.nextafter(float(probe_lower.lower()), -math.inf) if probe_lower > 0 else 0.0
        ),
        "damped_probe_upper_float": (
            math.nextafter(float(probe_upper.upper()), math.inf)
            if math.isfinite(float(probe_upper.upper())) else None
        ),
        "quadratic_log_probe_lower": (
            str(probe_lower.log() / (rank * rank)) if probe_lower > 0 else None
        ),
        "auxiliary_average_absolute_determinant": str(
            determinant_absolute_sum / sample_count
        ),
        "construction_seconds": construction_seconds,
        "evaluation_seconds": time.monotonic() - construction_start,
        "coefficient_scaling": "c_n * |t|^n; moments evaluated at u/|u|",
        "coefficient_algorithm": "positive recurrence; no inverse-series interval propagation",
    }
    if reference is not None:
        difference = abs(approximate - reference)
        result["hall_exact_canonical"] = str(reference)
        result["hall_identity_error_bound"] = str(difference)
        assert difference.upper() < tail.lower()
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--rank", type=int, required=True)
    parser.add_argument("--activity-real", default="-16/25")
    parser.add_argument("--activity-imag", default="0")
    parser.add_argument("--activity-radius")
    parser.add_argument("--phase-turn", default="0")
    parser.add_argument("--damping", default="6/7")
    parser.add_argument("--relative-tail", default="1/100")
    parser.add_argument("--radii", nargs="+", default=["9/10", "93/100", "19/20", "97/100", "49/50"])
    parser.add_argument("--bits", type=int, default=512)
    parser.add_argument("--hall", action="store_true")
    parser.add_argument("--plan-only", action="store_true")
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    started = time.monotonic()
    ctx.prec = args.bits
    ctx.threads = 1
    nome = acb(0) if args.hall else acb(-arb(39) / 510, -5 * arb.pi() / 102).exp()
    source = Source(nome)
    if args.activity_radius is None:
        activity = acb(rational(args.activity_real), rational(args.activity_imag))
    else:
        activity = rational(args.activity_radius) * acb(
            0, 2 * arb.pi() * rational(args.phase_turn)
        ).exp()
    damping = rational(args.damping)
    planned = plan(
        args.rank, source, activity, damping,
        rational(args.relative_tail), args.radii,
    )
    result = {
        "method": "Canonical affine determinant with exact auxiliary projection and complete-source tail bounds",
        "rank": args.rank,
        "activity": str(activity),
        "activity_radius_specification": args.activity_radius,
        "activity_phase_turn_specification": args.phase_turn if args.activity_radius is not None else None,
        "nome": str(nome),
        "damping": str(damping),
        "arb_bits": args.bits,
        "threads": 1,
        "hall_case": args.hall,
        "plan": serialize_plan(planned),
    }
    if not args.plan_only:
        exact = (1 - activity) ** (-args.rank * args.rank) if args.hall else None
        result.update(canonical(args.rank, source, activity, planned, reference=exact))
    result["elapsed_seconds"] = time.monotonic() - started
    result["max_rss_bytes_macos"] = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    args.output.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2), flush=True)


if __name__ == "__main__":
    main()
