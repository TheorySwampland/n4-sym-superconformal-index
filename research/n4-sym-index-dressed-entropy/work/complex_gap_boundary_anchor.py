# /// script
# requires-python = ">=3.11"
# dependencies = ["mpmath==1.3.0"]
# ///
"""Construct the first negative-slit Sturm anchor by deterministic shooting.

Run with:
    uv run complex_gap_boundary_anchor.py --output complex-gap-boundary-anchor.json

The printed precision agreement and Taylor tails are numerical checks, not
interval-arithmetic enclosures.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path
import time

import mpmath as mp


def polynomial_value_derivative(coefficients, z):
    value = coefficients[-1]
    derivative = mp.mpf("0")
    for coefficient in reversed(coefficients[:-1]):
        derivative = derivative * z + value
        value = value * z + coefficient
    tail = mp.fsum(
        abs(coefficients[j] * z**j)
        for j in range(max(0, len(coefficients) - 8), len(coefficients))
    )
    return value, derivative, tail


def right_determinant(mu, r, match=mp.mpf("0.5"), degree=None):
    """Delta_-mu(-r), from analytic endpoint columns matched at x=match."""
    degree = degree or 6 * mp.mp.dps + 40
    left = [mp.mpf("1"), r]
    for n in range(1, degree):
        left.append(
            ((r + (1 - mu) * n * n - mu * n) * left[n]
             + mu * n * (n - 1) * left[n - 1])
            / ((n + 1) ** 2)
        )
    right = [mp.mpf("0"), -1 / (1 + mu)]
    for n in range(1, degree):
        right.append(
            (((1 + 2 * mu) * n * n + r) * right[n]
             - mu * n * (n - 1) * right[n - 1])
            / ((1 + mu) * n * (n + 1))
        )
    y_d, y_d_prime, tail_d = polynomial_value_derivative(left, match)
    y_c, y_c_u_prime, tail_c = polynomial_value_derivative(right, 1 - match)
    factor = match * (1 + mu * match)
    v_d = factor * y_d_prime
    v_c = -factor * y_c_u_prime
    delta = v_c * y_d - y_c * v_d
    return delta, max(tail_d, tail_c)


def trace_three_radius(mu, match=mp.mpf("0.5")):
    kappa = 1 / (4 * mp.pi**2)
    r_zero = (mp.asinh(mp.mpf("0.5")) / mp.pi) ** 2

    def residual(r):
        delta, _ = right_determinant(mu, r, match=match)
        return r * delta**2 - kappa

    r = mp.findroot(
        residual,
        (r_zero, kappa),
        solver="anderson",
        tol=mp.power(10, -mp.mp.dps + 12),
        verify=True,
    )
    if not r_zero < r < kappa:
        raise ArithmeticError("Trace-three radius left its proven bracket.")
    return r


def dirichlet_half_shot(mu, r, step_fraction=mp.mpf("0.5"), degree=None):
    """Shoot v(0)=0, (t+mu)v'(0)=1 to the symmetric logarithmic midpoint."""
    degree = degree or 4 * mp.mp.dps + 40
    initial = [mp.mpf("0"), mp.mpf("1")]
    for n in range(1, degree):
        initial.append(
            (-((1 - mu) * n * n + mu * n + r) * initial[n]
             + mu * (n - 1) ** 2 * initial[n - 1])
            / (n * (n + 1))
        )
    z_start = mp.mpf("0.25")
    value, derivative, max_tail = polynomial_value_derivative(initial, z_start)
    flux = (1 + z_start) * derivative
    center = mu * z_start
    midpoint = mp.sqrt(mu * (1 + mu)) - mu
    phase = mp.atan2(mp.sqrt(r) * value, flux)
    phase_start = phase
    steps = 0
    min_value = value
    max_phase_increment = mp.mpf("0")

    while center < midpoint:
        distance = center + mu
        step = min(step_fraction * center, midpoint - center)
        z = step / distance
        a0 = center * (1 - center) / distance
        b1 = 1 - 2 * center
        a1 = a0 + b1
        a2 = b1 - distance
        coefficients = [value, flux]
        for n in range(degree - 1):
            previous = coefficients[n - 1] if n else mp.mpf("0")
            coefficients.append(
                -(
                    (n + 1) * (n * a1 + a0) * coefficients[n + 1]
                    + (n * (n - 1) * a2 + n * b1 + r) * coefficients[n]
                    - distance * (n - 1) ** 2 * previous
                )
                / (a0 * (n + 2) * (n + 1))
            )
        value, derivative, tail = polynomial_value_derivative(coefficients, z)
        flux = (1 + z) * derivative
        next_phase = mp.atan2(mp.sqrt(r) * value, flux)
        while next_phase < phase - mp.pi:
            next_phase += 2 * mp.pi
        while next_phase > phase + mp.pi:
            next_phase -= 2 * mp.pi
        max_phase_increment = max(max_phase_increment, abs(next_phase - phase))
        phase = next_phase
        center += step
        steps += 1
        max_tail = max(max_tail, tail)
        min_value = min(min_value, value)

    return {
        "value": value,
        "flux": flux,
        "phase": phase,
        "phase_start": phase_start,
        "max_phase_increment": max_phase_increment,
        "nodes_before_midpoint": int(mp.floor(phase / mp.pi)),
        "minimum_sampled_value": min_value,
        "steps": steps,
        "degree": degree,
        "last_eight_term_max": max_tail,
    }


def evaluate_log_length(length, step_fraction=mp.mpf("0.5"), match=mp.mpf("0.5")):
    mu = 1 / mp.expm1(length)
    r = trace_three_radius(mu, match=match)
    shot = dirichlet_half_shot(mu, r, step_fraction=step_fraction)
    return mu, r, shot


def deterministic_bracket(dps=35):
    with mp.workdps(dps):
        kappa = 1 / (4 * mp.pi**2)
        length = mp.log1p(2 / kappa)
        samples = []
        last_length = length
        last_flux = None
        for _ in range(80):
            mu, r, shot = evaluate_log_length(length)
            samples.append({
                "L": mp.nstr(length, 24),
                "mu": mp.nstr(mu, 18),
                "r": mp.nstr(r, 18),
                "midpoint_flux": mp.nstr(shot["flux"], 18),
                "midpoint_phase_over_pi": mp.nstr(shot["phase"] / mp.pi, 18),
                "nodes_before_midpoint": shot["nodes_before_midpoint"],
            })
            if shot["nodes_before_midpoint"] != 0:
                raise ArithmeticError("Deterministic scan crossed a node before its first bracket.")
            if shot["flux"] < 0:
                if last_flux is None or last_flux <= 0:
                    raise ArithmeticError("Missing positive side of first bracket.")
                return (mp.nstr(last_length, 34), mp.nstr(length, 34)), samples
            last_length = length
            last_flux = shot["flux"]
            length += 1
    raise ArithmeticError("The fixed deterministic scan did not find a bracket.")


def refine_anchor(bracket, dps, step_fraction, match):
    with mp.workdps(dps):
        lo, hi = map(mp.mpf, bracket)
        step_fraction = mp.mpf(step_fraction)
        match = mp.mpf(match)
        calls = 0

        def residual(length):
            nonlocal calls
            calls += 1
            return evaluate_log_length(length, step_fraction, match)[2]["flux"]

        length = mp.findroot(
            residual,
            (lo, hi),
            solver="anderson",
            tol=mp.power(10, -dps + 14),
            maxsteps=60,
            verify=True,
        )
        if not lo < length < hi:
            raise ArithmeticError("Refined anchor left the deterministic first bracket.")
        mu, r, shot = evaluate_log_length(length, step_fraction, match)
        delta, delta_tail = right_determinant(mu, r, match=match)
        kappa = 1 / (4 * mp.pi**2)
        q_lower_m_lip = (1 + mp.j * mp.sqrt(mu)) / (1 - mp.j * mp.sqrt(mu))
        digits = dps - 8

        def s(value):
            return mp.nstr(value, digits)

        return {
            "dps": dps,
            "step_fraction": s(step_fraction),
            "right_match": s(match),
            "root_calls": calls,
            "L": s(length),
            "mu": s(mu),
            "m": s(-mu),
            "r": s(r),
            "h": s(-r),
            "Delta": s(delta),
            "R": s(-delta),
            "C_lower_lip": s(-delta),
            "S_lower_lip": {"real": "0", "imag": s(1 / (2 * mp.pi))},
            "q_lower_m_lip": {
                "real": s(mp.re(q_lower_m_lip)),
                "imag": s(mp.im(q_lower_m_lip)),
            },
            "midpoint_value": s(shot["value"]),
            "midpoint_flux_residual": s(shot["flux"]),
            "trace_three_residual": s(r * delta**2 - kappa),
            "midpoint_phase_error": s(shot["phase"] - mp.pi / 2),
            "nodes_before_midpoint": shot["nodes_before_midpoint"],
            "minimum_sampled_value": s(shot["minimum_sampled_value"]),
            "max_phase_increment": s(shot["max_phase_increment"]),
            "taylor_steps": shot["steps"],
            "taylor_degree": shot["degree"],
            "dirichlet_tail_indicator": s(shot["last_eight_term_max"]),
            "right_tail_indicator": s(delta_tail),
        }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    started = time.monotonic()
    bracket, samples = deterministic_bracket()
    print("Deterministic first bracket:", bracket, flush=True)
    runs = []
    for dps, fraction, match in [(55, "0.5", "0.5"), (90, "0.35", "0.4")]:
        result = refine_anchor(bracket, dps, fraction, match)
        runs.append(result)
        print(
            f"dps={dps}: m={result['m']}, h={result['h']}, "
            f"flux={result['midpoint_flux_residual']}",
            flush=True,
        )
    with mp.workdps(100):
        comparison = {
            "absolute_mu_difference": mp.nstr(abs(mp.mpf(runs[0]["mu"]) - mp.mpf(runs[1]["mu"])), 40),
            "relative_mu_difference": mp.nstr(abs(mp.mpf(runs[0]["mu"]) / mp.mpf(runs[1]["mu"]) - 1), 40),
            "absolute_h_difference": mp.nstr(abs(mp.mpf(runs[0]["h"]) - mp.mpf(runs[1]["h"])), 40),
            "absolute_L_difference": mp.nstr(abs(mp.mpf(runs[0]["L"]) - mp.mpf(runs[1]["L"])), 40),
        }
    output = {
        "description": "First negative-slit Sturm anchor; lower lip has character (3,1,2).",
        "method": "Deterministic monotone first bracket, Frobenius/Taylor continuation, symmetric midpoint flux zero.",
        "numerical_status": "Precision and mesh/matching-point refinement checked; not an interval-arithmetic enclosure.",
        "bracket_L": list(bracket),
        "scan": samples,
        "runs": runs,
        "comparison": comparison,
        "elapsed_seconds": time.monotonic() - started,
    }
    args.output.write_text(json.dumps(output, indent=2) + "\n")
    print("Wrote", args.output, flush=True)


if __name__ == "__main__":
    main()
