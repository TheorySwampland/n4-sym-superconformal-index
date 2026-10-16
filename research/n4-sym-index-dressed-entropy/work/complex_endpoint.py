"""Small-charge comparison for the exactly solvable first truncation.

Run with: uv run --with mpmath python work/complex_endpoint.py
The higher-cutoff and full-model formulas are analytic, not inferred here.
"""

import json
from pathlib import Path

import mpmath as mp


mp.mp.dps = 70


def data(beta):
    a = 1 - 2 * mp.sinh(beta) ** 3 / mp.cosh(3 * beta / 2) ** 2
    t = 1 + mp.j * mp.sqrt(1 / a - 1)
    rho = 1 / (2 * a * t)
    free = 1 / (2 * t) + mp.log(t) / 2 - mp.mpf("0.5")
    a_prime = mp.diff(
        lambda z: 1 - 2 * mp.sinh(z) ** 3 / mp.cosh(3 * z / 2) ** 2,
        beta,
    )
    charge = -a_prime * rho**2
    gap = 2 * mp.asin(mp.sqrt(1 - t))
    g = 1 / t
    probe = 2 * mp.sqrt(g * (g - 1)) - mp.acosh(2 * g - 1)
    return free, charge, gap, probe


def pair(z):
    return [mp.nstr(mp.re(z), 30), mp.nstr(mp.im(z), 30)]


result = []
for b_text in ["0.05", "0.02", "0.01", "0.004"]:
    b = mp.mpf(b_text)
    charge = 3 * b**2 / 2
    beta0 = b + mp.j * mp.sqrt(2) * b ** mp.mpf("2.5")
    beta = mp.findroot(lambda z: data(z)[1] - charge, (beta0, beta0 * mp.mpf("1.001")))
    free, _, gap, probe = data(beta)
    result.append(
        {
            "b": b_text,
            "beta": pair(beta),
            "imag_beta_over_b_5_2": mp.nstr(mp.im(beta) / b ** mp.mpf("2.5"), 25),
            "gap_over_b_3_4": pair(gap / b ** mp.mpf("0.75")),
            "probe_over_b_9_4": pair(probe / b ** mp.mpf("2.25")),
            "free_subleading_ratio": pair(
                (free + beta**3 / 2) / beta ** mp.mpf("4.5")
            ),
        }
    )

out = {
    "scope": "Exact p=1 algebraic branch, positive imaginary beta, real positive charge",
    "expected_limits": {
        "imag_beta_over_b_5_2": mp.nstr(mp.sqrt(2), 25),
        "gap_over_b_3_4": pair(2 * 2 ** mp.mpf("0.25") * mp.exp(-mp.j * mp.pi / 4)),
        "probe_over_b_9_4": pair(4 * 2 ** mp.mpf("0.75") / 3 * mp.exp(-3 * mp.j * mp.pi / 4)),
        "free_subleading_ratio": pair(2 * mp.j * mp.sqrt(2) / 3),
    },
    "sample": result,
}
output_path = Path(__file__).with_name("complex_endpoint_result.json")
output_path.write_text(json.dumps(out, indent=2) + "\n")
print(json.dumps(out, indent=2))
