"""Exact rational bound for the full physical Fredholm-sector estimate."""

from fractions import Fraction as F
import json
from pathlib import Path


def main():
    r = F(2, 7)
    nome_lower = F(93, 100)
    nome_upper = F(15, 16)
    gap_upper = F(27, 100)
    rho = F(1, 2)
    q_upper = r**3 / nome_lower
    cutoff = 30

    # The physical nome is 9/10-i/4. All inequalities are rational.
    nome_squared = F(9, 10) ** 2 + F(1, 4) ** 2
    gap_squared = F(1, 10) ** 2 + F(1, 4) ** 2
    assert nome_lower**2 < nome_squared < nome_upper**2
    assert gap_squared < gap_upper**2
    assert q_upper < r < rho < nome_lower

    # a_k=((1+q_upper^k)/(1-r^k)^3)-1 <= A r^k.
    envelope = ((1 + q_upper) / (1 - r) ** 3 - 1) / r
    residual_prefix = sum(
        gap_upper
        * ((1 + q_upper**k) / (1 - r**k) ** 3 - 1)
        * (2 + rho**k + rho ** (-k))
        for k in range(1, cutoff + 1)
    )
    residual_tail = gap_upper * envelope * (
        2 * r ** (cutoff + 1) / (1 - r)
        + (r * rho) ** (cutoff + 1) / (1 - r * rho)
        + (r / rho) ** (cutoff + 1) / (1 - r / rho)
    )
    ratio = rho / nome_lower
    cross_bound = gap_upper**2 * ratio / (1 - ratio) ** 2
    total = residual_prefix + residual_tail + cross_bound
    assert total < F(10, 3)

    result = {
        "exact_rational_assertions_passed": True,
        "physical_nome_squared": str(nome_squared),
        "physical_gap_squared": str(gap_squared),
        "source_radius": str(r),
        "contour_ratio": str(rho),
        "mode_cutoff": cutoff,
        "residual_prefix": float(residual_prefix),
        "residual_tail_upper": float(residual_tail),
        "cross_upper": float(cross_bound),
        "quadratic_exponent_upper": float(total),
        "rational_comparison": "quadratic exponent < 10/3",
        "sector_bound": "|G_N^(m)| <= 2^128 * 2^(-m*N) * exp((10/3)*m^2)",
        "controlled_sector_range": "1 <= m <= floor(N/10)",
        "limitation": "No bound on the summed tail m > N/10 is asserted.",
    }
    output = Path(__file__).with_name("global-fredholm-sector-certificate-35.json")
    output.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
