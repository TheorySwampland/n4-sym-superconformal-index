# /// script
# dependencies = ["python-flint"]
# ///
"""Outward certificate for the complete-source global-curvature obstruction.

This certifies a lower floor for the upper variational functional from batch
60, not a lower bound for the index. No optimization or flow is run. The full
physical source is retained, with a geometric all-mode tail.
"""

import json
import time
from fractions import Fraction
from pathlib import Path

from flint import acb, arb, ctx


def exact(value):
    value = Fraction(str(value))
    return arb(value.numerator) / value.denominator


def main():
    started = time.monotonic()
    ctx.prec = 192
    cutoff = 1024
    alpha_text = "0.3209109977740863"
    beta_text = "-1.6732632256093569"
    alpha, beta = exact(alpha_text), exact(beta_text)
    p_abs = (-arb(1) / 17).exp()
    exp_minus_one = arb(-1).exp()
    point = arb(1) / 20
    log_amplitude_head = (4 * (point / 2).sin() ** 2).log()
    vertical_log_curvature_head = 1 / (2 * (point / 2).sin() ** 2)
    square_head = arb(0)
    first_source = None
    second_source = None

    for mode in range(1, cutoff + 1):
        # Evaluate the exact exponents directly. Repeated rectangular complex
        # interval multiplication would accumulate unnecessary wrapping error.
        nome_power = acb(-arb(mode) / 17, mode * alpha).exp()
        q_power = acb(-50 * arb(mode) / 17, mode * (3 * beta - alpha)).exp()
        chiral_power = [acb(-mode, mode * beta).exp() for _ in range(3)]
        pair_sum = (
            chiral_power[0] * chiral_power[1]
            + chiral_power[0] * chiral_power[2]
            + chiral_power[1] * chiral_power[2]
        )
        # Algebraically equal to 1-prod_j(1-x_j^m)/((1-p^m)(1-q^m)).
        # This form avoids subtracting nearly equal unit terms at large m.
        source = (
            -nome_power / (1 - nome_power)
            - q_power / (1 - q_power)
            + (sum(chiral_power, acb(0)) - pair_sum)
            / ((1 - nome_power) * (1 - q_power))
        )
        if mode == 1:
            first_source = source
        if mode == 2:
            second_source = source
        square_head += source.imag ** 2
        log_amplitude_head += 2 * source.real * (mode * point).cos() / mode
        vertical_log_curvature_head += 2 * mode * source.real * (mode * point).cos()

    # The established complete fast-source bound is |g_m| <= 130 exp(-m),
    # where f_m = -p^m/(1-p^m) + g_m, uniformly in all four phases.
    first_tail = cutoff + 1
    p_tail = p_abs ** first_tail
    fast_tail = exp_minus_one ** first_tail
    source_absolute_tail = (
        p_tail / ((1 - p_abs) * (1 - p_tail))
        + 130 * fast_tail / (1 - exp_minus_one)
    )
    log_amplitude_tail = 2 * source_absolute_tail / first_tail
    square_tail = (
        2 * p_tail ** 2 / ((1 - p_tail) ** 2 * (1 - p_abs ** 2))
        + 2 * 130 ** 2 * fast_tail ** 2 / (1 - exp_minus_one ** 2)
    )
    vertical_log_curvature_tail = 2 * (
        p_tail * (first_tail - cutoff * p_abs)
        / ((1 - p_abs) ** 2 * (1 - p_tail))
        + 130 * fast_tail * (first_tail - cutoff * exp_minus_one)
        / (1 - exp_minus_one) ** 2
    )
    square_upper = square_head + square_tail
    log_amplitude = log_amplitude_head + log_amplitude_tail.union(-log_amplitude_tail)
    amplitude = log_amplitude.exp()
    trial_energy = (first_source.real - 1) / 4
    eta_split = arb(4)
    curvature_lower = (1 + amplitude ** 2 / eta_split ** 2).log() / point ** 2
    vertical_log_curvature = (
        vertical_log_curvature_head
        + vertical_log_curvature_tail.union(-vertical_log_curvature_tail)
    )
    vertical_curvature_lower = (
        amplitude ** 2 / (amplitude ** 2 + eta_split ** 2)
        * vertical_log_curvature
    )
    # Covers even the sharpened global coefficient c <= 1/(2 C2).
    direct_small_eta_floor = trial_energy - square_upper / (4 * curvature_lower)
    vertical_small_eta_floor = trial_energy - square_upper / (4 * vertical_curvature_lower)

    rational_energy = arb(359) / 500
    rational_square = arb(18)
    rational_amplitude = arb(11)
    rational_curvature = arb(800)
    amplitude_curvature = 400 * (arb(137) / 16).log()
    rational_small_eta_floor = rational_energy - rational_square / (4 * rational_curvature)
    universal_floor = arb(2).log()
    comparison_upper = arb(306827) / 10 ** 6
    # For this smooth trial the ordinary collision singularity cancels in
    # the squared-force-difference directional curvature. All higher source
    # modes vanish in this particular integral; they remain in every bound
    # above and are not truncated from the physical model.
    initial_directional_limit = (
        arb(5) / 4 - 3 * first_source.real / 4 - second_source.real / 2
    )
    initial_dissipation_limit = first_source.imag ** 2 / 2
    initial_dissipation_derivative_limit = (
        -2 * initial_directional_limit * initial_dissipation_limit
    )
    checks = {
        "trial_energy_above_359_over_500": bool(trial_energy > rational_energy),
        "source_square_below_18": bool(square_upper < rational_square),
        "pair_amplitude_at_one_twentieth_above_11": bool(amplitude > rational_amplitude),
        "required_global_curvature_above_800": bool(amplitude_curvature > rational_curvature),
        "required_global_vertical_curvature_above_250": bool(vertical_curvature_lower > 250),
        "small_eta_floor_above_seven_tenths": bool(rational_small_eta_floor > arb(7) / 10),
        "log_two_below_seven_tenths": bool(universal_floor < arb(7) / 10),
        "log_two_above_gravitational_comparison_upper": bool(universal_floor > comparison_upper),
        "initial_directional_curvature_limit_below_minus_one": bool(initial_directional_limit < -1),
    }
    assert all(checks.values()), checks
    payload = {
        "status": "outward certificate: every single-global-curvature certificate has variational upper floor at least log(2)",
        "scope": "not a lower bound for the signed index and not a restriction on all collective cycles or multistep certificates",
        "precision_bits": ctx.prec,
        "source_cutoff": cutoff,
        "phase_exact_decimal": {"alpha": alpha_text, "betas": [beta_text] * 3},
        "point_exact": "1/20",
        "regularization_split_exact": "4",
        "smooth_trial_density": "(1+cos(t))/(2*pi)",
        "large_regularization_trial": "one atom, whose surrogate dissipation is zero",
        "first_source": str(first_source),
        "second_source": str(second_source),
        "initial_directional_curvature_limit_enclosure": str(initial_directional_limit),
        "initial_dissipation_limit_enclosure": str(initial_dissipation_limit),
        "initial_dissipation_derivative_limit_enclosure": str(initial_dissipation_derivative_limit),
        "directional_limit_scope": "eta tends to zero on the initial real circle for the displayed smooth trial; no quantitative positive-eta interval or finite flow panel is certified",
        "trial_energy_enclosure": str(trial_energy),
        "source_imaginary_square_head_enclosure": str(square_head),
        "source_imaginary_square_tail_upper_enclosure": str(square_tail),
        "source_imaginary_square_upper_enclosure": str(square_upper),
        "log_pair_amplitude_head_enclosure": str(log_amplitude_head),
        "log_pair_amplitude_tail_upper_enclosure": str(log_amplitude_tail),
        "log_pair_amplitude_enclosure": str(log_amplitude),
        "pair_amplitude_enclosure": str(amplitude),
        "global_curvature_lower_enclosure": str(curvature_lower),
        "vertical_log_curvature_tail_upper_enclosure": str(vertical_log_curvature_tail),
        "vertical_log_curvature_enclosure": str(vertical_log_curvature),
        "global_vertical_curvature_lower_enclosure": str(vertical_curvature_lower),
        "small_regularization_direct_floor_enclosure": str(direct_small_eta_floor),
        "small_regularization_vertical_floor_enclosure": str(vertical_small_eta_floor),
        "rational_small_regularization_floor_exact": "5699/8000",
        "universal_variational_floor_exact": "log(2)",
        "universal_variational_floor_enclosure": str(universal_floor),
        "gravitational_comparison_upper_exact": "306827/1000000",
        "certified_gap_enclosure": str(universal_floor - comparison_upper),
        "checks": checks,
        "elapsed_seconds": time.monotonic() - started,
    }
    output = Path(__file__).with_suffix(".json")
    output.write_text(json.dumps(payload, indent=2) + "\n")
    print(json.dumps({
        "status": payload["status"],
        "trial_energy": str(trial_energy),
        "source_square_upper": str(square_upper),
        "pair_amplitude": str(amplitude),
        "required_global_curvature_lower": str(curvature_lower),
        "required_global_vertical_curvature_lower": str(vertical_curvature_lower),
        "small_eta_floor": str(direct_small_eta_floor),
        "small_eta_vertical_floor": str(vertical_small_eta_floor),
        "universal_floor": str(universal_floor),
        "gap": payload["certified_gap_enclosure"],
        "initial_directional_curvature_limit": str(initial_directional_limit),
        "initial_dissipation_derivative_limit": str(initial_dissipation_derivative_limit),
        "all_checks_passed": all(checks.values()),
        "seconds": payload["elapsed_seconds"],
        "output": str(output),
    }), flush=True)


if __name__ == "__main__":
    main()
