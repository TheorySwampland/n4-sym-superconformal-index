# /// script
# requires-python = ">=3.11"
# dependencies = ["python-flint==0.9.0"]
# ///
"""Certify Gaussian integrability at every original finite-rank regulator.

For beta = pi/sqrt(15), gamma = pi/5, p = exp(-beta-i*gamma),
and v = exp(-beta+delta/2+3*i*gamma), certify Re(a_m) < 0.92
for all integers m >= 1 and all delta in [0,beta/4], where
a_m = 1 - (1-v**m)**2/(1-p**m)**2.

The two low modes use outward interval arithmetic on a covering partition.
All higher modes use one monotone geometric majorant, including the tail.
Run with uv run <this-file>.
"""

import json
from pathlib import Path

from flint import acb, arb, ctx


def main() -> None:
    ctx.prec = 192
    panels = 1024
    beta = arb.pi()/arb(15).sqrt()
    gamma = arb.pi()/5
    p = acb(-beta, -gamma).exp()
    thresholds = {1: arb("0.919"), 2: arb("-0.45")}
    upper = {1: arb(-100), 2: arb(-100)}
    lower_gap = {1: arb(100), 2: arb(100)}

    # d = delta/beta; these exact dyadic balls cover [0,1/4].
    radius = arb(1)/(8*panels)
    for j in range(panels):
        midpoint = arb(2*j+1)/(8*panels)
        d = arb(midpoint, radius)
        v = acb(-beta*(1-d/2), 3*gamma).exp()
        for m in (1, 2):
            gap = ((1-v**m)/(1-p**m))**2
            a_real = 1-gap.real
            assert a_real < thresholds[m], (m, j, a_real)
            upper[m] = max(upper[m], a_real.upper())
            lower_gap[m] = min(lower_gap[m], gap.real.lower())

    # |a_m| <= (V^m+R^m)(2+V^m+R^m)/(1-R^m)^2.
    # R=e^-beta and V=e^(-7 beta/8) are below one, so this decreases
    # with integer m >= 3. It therefore controls the infinite tail.
    r = (-beta).exp()
    v_max = (-7*beta/8).exp()
    s3 = r**3+v_max**3
    tail_majorant = s3*(2+s3)/(1-r**3)**2
    assert 0 < r < 1
    assert 0 < v_max < 1
    assert tail_majorant < arb("0.55")
    assert min(lower_gap.values()) > arb("0.08")

    endpoint = acb(-7*beta/8, 3*gamma).exp()
    endpoint_a1 = 1-((1-endpoint)/(1-p))**2
    result = {
        "scope": "Uniform in delta in [0,beta/4] and every integer m >= 1; includes the original delta_N=beta/N^2 for every N>=2.",
        "precision_bits": ctx.prec,
        "covering_panels": panels,
        "delta_over_beta_interval": "[0,1/4]",
        "low_mode_Re_a_upper": {str(m): str(upper[m]) for m in (1, 2)},
        "low_mode_Re_1_minus_a_lower": {
            str(m): str(lower_gap[m]) for m in (1, 2)
        },
        "m_ge_3_modulus_majorant": str(tail_majorant),
        "uniform_Re_a_bound": "Re a_m < 0.92",
        "uniform_accretivity_gap": "Re(1-a_m) > 0.08",
        "Re_a1_at_delta_beta_over_4": str(endpoint_a1.real),
        "analytic_tail_majorant": "(V^m+R^m)(2+V^m+R^m)/(1-R^m)^2, R=exp(-beta), V=exp(-7 beta/8)",
    }
    output = Path(__file__).with_suffix(".json")
    output.write_text(json.dumps(result, indent=2)+"\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
