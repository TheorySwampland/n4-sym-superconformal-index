"""Arb certificate for the complete Whittaker norm lower-bound constants.

Run with uv run --with python-flint python <this-file>.
The operator theorem is proved in the companion Markdown note; this script
certifies only its scalar constants, including all omitted source modes.
"""

import json

from flint import acb, arb, ctx


def constants(theta_text, cutoff=800):
    theta = arb(theta_text)
    radius = (-theta / 17).exp()
    p = acb(-theta / 17, -5 * arb.pi() / 102).exp()
    z = acb(1)
    rate = arb(0)
    logarithmic_factor = arb(0)
    for m in range(1, cutoff + 1):
        z *= p
        w = 1 - z
        g = abs(w)
        # This nonnegative form avoids cancellation in the small-nome tail.
        rate += w.imag**2 / (m * g**2 * (g + w.real))
        logarithmic_factor += (z / w).real / m

    first_tail_radius = radius ** (cutoff + 1)
    rate_tail = first_tail_radius**2 / (
        2 * (cutoff + 1) * (1 - radius**2) * (1 - first_tail_radius)**3
    )
    factor_tail = first_tail_radius / (
        (cutoff + 1) * (1 - radius) * (1 - first_tail_radius)
    )
    rate += arb(0, rate_tail)
    logarithmic_factor += arb(0, factor_tail)
    assert rate > 0
    if theta_text == "1.3":
        assert arb("4.242762879045808") < rate < arb("4.242762879045810")
    else:
        assert arb("2.601067744821301") < rate < arb("2.601067744821303")
    return {
        "theta": theta_text,
        "cutoff": cutoff,
        "quadratic_rate": str(rate),
        "minus_log_pochhammer_modulus": str(logarithmic_factor),
        "rank_one_lower_bound": str((rate + logarithmic_factor).exp()),
        "rank_two_lower_bound": str((4 * rate + logarithmic_factor).exp()),
        "rate_tail_bound": str(rate_tail),
        "logarithmic_factor_tail_bound": str(factor_tail),
    }


if __name__ == "__main__":
    ctx.dps = 80
    print(json.dumps([constants("1.3"), constants("2")], indent=2))
