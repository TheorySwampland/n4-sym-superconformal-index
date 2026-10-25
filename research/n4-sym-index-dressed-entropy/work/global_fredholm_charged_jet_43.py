"""Certify complete far-sector jets from the exact charged Hilbert-Schmidt norm."""

from fractions import Fraction as F
from pathlib import Path
import json

from global_fredholm_reverse_profile_40 import mul, sub, norm2, sqrt_upper


def log_upper(value, terms=20):
    assert value >= 1
    ratio = (value - 1) / (value + 1)
    partial = 2 * sum(
        (ratio ** (2 * j + 1) / (2 * j + 1) for j in range(terms)), F(0)
    )
    tail = 2 * ratio ** (2 * terms + 1) / ((2 * terms + 1) * (1 - ratio**2))
    return partial + tail


def main():
    one = F(1), F(0)
    p = F(9, 10), -F(1, 4)
    s_lower, s_upper = F(93, 100), F(187, 200)
    assert s_lower**2 < norm2(p) < s_upper**2
    radius, physical_radius = F(1, 500), F(2, 7)
    forward_spectral = F(4, 3)
    reverse_spectral = forward_spectral * radius
    a, b = F(7, 40), F(32, 1575)
    assert 0 < a < 1 and 0 < b < 1
    assert a * b == forward_spectral * reverse_spectral == F(4, 1125)

    cutoff = 64
    pk = one
    finite_product = F(1)
    source_ceilings = []
    alpha_margins, beta_margins = [], []
    for k in range(1, cutoff + 1):
        pk = mul(pk, p)
        p_difference_squared = norm2(sub(one, pk))
        residual_upper = sqrt_upper(p_difference_squared) * (
            (1 + (radius**3 / s_lower) ** k) / (1 - radius**k) ** 3 - 1
        )
        source_upper = pk[0] + residual_upper + (a**k + b**k) / 2
        assert source_upper < 1
        source_ceilings.append(source_upper)
        finite_product /= 1 - max(F(0), source_upper)

        # The old small-circle forward/reverse conditions at these same parameters.
        if k <= 6:
            alpha_margin = forward_spectral**k - residual_upper / radius**k
            eta_upper = p_difference_squared / s_lower**k
            beta_margin = forward_spectral**k - residual_upper - eta_upper
            assert alpha_margin > 0 and beta_margin > 0
            alpha_margins.append(float(alpha_margin))
            beta_margins.append(float(beta_margin))

    alpha_tail_upper = (
        2 * (3 + (radius**2 / s_lower) ** 7) / (1 - radius**7) ** 3
    )
    assert alpha_tail_upper < forward_spectral**7
    beta_tail_ratio = (
        4 * (1 / (s_lower * forward_spectral)) ** 7
        + 2 / (1 - radius**7) ** 3
        * (3 * (radius / forward_spectral) ** 7
           + (radius**3 / (s_lower * forward_spectral)) ** 7)
    )
    assert beta_tail_ratio < 1

    first = cutoff + 1
    physical_q_bound = radius**3 / s_lower
    residual_constant = 2 / (1 - radius**first) ** 3
    positive_tail = (
        s_upper**first / (1 - s_upper)
        + residual_constant * (
            3 * radius**first / (1 - radius)
            + physical_q_bound**first / (1 - physical_q_bound)
        )
        + (a**first / (1 - a) + b**first / (1 - b)) / 2
    )
    assert positive_tail < 1
    partition_product_upper = finite_product / (1 - positive_tail)
    assert partition_product_upper < 2**18

    charge_argument = forward_spectral * physical_radius / a
    surplus_argument = physical_radius / radius
    assert charge_argument == F(320, 147)
    assert surplus_argument == F(1000, 7)
    charge_log_upper = log_upper(charge_argument)
    # 1000/7 = 128 * (125/112); avoid a slowly converging logarithm series.
    surplus_log_upper = 7 * log_upper(F(2), 16) + log_upper(F(125, 112), 8)
    assert charge_log_upper < F(779, 1000)
    assert surplus_log_upper < F(2481, 500)
    log_s_upper = -sum((F(51, 400) ** k / (2 * k) for k in range(1, 7)), F(0))
    assert log_s_upper < -F(3409, 50000)
    lower_aspect = F(43, 2)
    rate = (
        -F(3409, 50000) * lower_aspect**2
        + F(779, 1000) * lower_aspect
        + F(2481, 500) * (24 - lower_aspect)
    )
    assert rate == -F(472541, 200000) < -2
    assert F(779, 1000) < F(2481, 500)
    assert 1 / (1 - radius / physical_radius) == F(1000, 993) < 2
    assert 3 * 2**37 < 2**39

    result = {
        "status": "passed; every assertion uses exact rational arithmetic",
        "nome": "9/10-i/4",
        "auxiliary_physical_radius": str(radius),
        "physical_disk_radius": str(physical_radius),
        "forward_spectral_bound": str(forward_spectral),
        "reverse_spectral_bound": str(reverse_spectral),
        "charged_cauchy_radii": {"a": str(a), "b": str(b), "product": str(a * b)},
        "source_ceilings_modes_1_to_6": [float(v) for v in source_ceilings[:6]],
        "finite_partition_product_upper": float(finite_product),
        "complete_positive_tail_upper": float(positive_tail),
        "complete_partition_product_upper": float(partition_product_upper),
        "uniform_unitary_partition_bound": "2^18",
        "forward_margins_modes_1_to_6": alpha_margins,
        "reverse_margins_modes_1_to_6": beta_margins,
        "forward_tail_upper": float(alpha_tail_upper),
        "reverse_tail_ratio_upper": float(beta_tail_ratio),
        "charge_log_upper": float(charge_log_upper),
        "surplus_log_upper": float(surplus_log_upper),
        "jet_area_rate_before_rounding": str(rate),
        "sector_interval": "ceil(43N/2) <= m <= 24N",
        "complete_jet_degree": "24N^2",
        "individual_coefficient_norm_bound": "2^37 exp(-2N^2)",
        "entire_removed_window_bound": "2^39 N exp(-2N^2), uniformly on |x|<=2/7",
        "scope": "Actual full-self sectors on an auxiliary disk and every retained physical coefficient in the specified macroscopic sector window; no full physical-sector-tail or entropy theorem.",
    }
    destination = Path(__file__).with_name("global-fredholm-charged-jet-43.json")
    destination.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
