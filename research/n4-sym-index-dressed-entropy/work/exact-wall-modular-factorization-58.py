"""Light pointwise check of the exact complete-pair modular identity.

This checks a meromorphic identity at finitely many points. It is not a
quadrature, an all-rank pressure computation, or an interval certificate.
Run with: uv run --with mpmath python <this file>
"""

import json
from pathlib import Path

import mpmath as mp


mp.mp.dps = 90
sigma = (-33 + 4j * mp.sqrt(17)) / 2722
tau = 50 * sigma + mp.mpf("0.5")
delta = 17 * sigma + mp.mpf("0.5")
p = mp.exp(2j * mp.pi * sigma)
q = -(p**50)
r = mp.exp(2j * mp.pi * sigma / tau)
t = mp.exp(-8 * mp.pi * mp.sqrt(17))
phi = -1j * mp.pi * delta**3 / (sigma * tau)


def theta(z, nome):
    return mp.qp(z, nome) * mp.qp(nome / z, nome)


def physical_pair(u):
    z = mp.exp(2j * mp.pi * u)
    a = theta(z, p) * theta(1 / z, q)
    d = mp.fprod(theta(p**k * z, q) * theta(p**k / z, q) for k in range(34))
    return a**4 / d**3


def dual_pair(u):
    z = mp.exp(2j * mp.pi * u / tau)
    v = mp.exp(2j * mp.pi * u / sigma)
    interaction = mp.fprod(
        theta(r**k * z, r**100) * theta(r**k / z, r**100)
        for k in range(34, 67)
    ) / mp.fprod(
        theta(r**k * z, r**100) * theta(r**k / z, r**100)
        for k in range(1, 34)
    )
    cauchy = theta(v, t**2) * theta(1 / v, t**2) / (
        theta(t * v, t**2) * theta(t / v, t**2)
    )
    return mp.exp(2 * phi) * interaction * cauchy


points = [
    mp.mpf("0.013"),
    mp.mpf("0.1"),
    mp.mpf("0.499"),
    mp.mpf("0.501"),
    mp.mpc("0.17", "0.003"),
]
checks = []
for u in points:
    lhs = physical_pair(u)
    rhs = dual_pair(u)
    checks.append(
        {
            "u": str(u),
            "relative_discrepancy": mp.nstr(abs(rhs / lhs - 1), 20),
            "log_abs_physical_pair": mp.nstr(mp.log(abs(lhs)), 30),
        }
    )

result = {
    "kind": "non-certified pointwise identity diagnostic; no rank limit",
    "decimal_precision": mp.mp.dps,
    "gravity_phi_real": mp.nstr(mp.re(phi), 50),
    "gravity_phi_imaginary": mp.nstr(mp.im(phi), 50),
    "dual_small_nome_t": mp.nstr(t, 50),
    "arithmetic_discrepancy": {
        "r1122_equals_t2": mp.nstr(abs(r**1122 / t**2 - 1), 20),
        "cubic_difference": mp.nstr(
            abs(delta * (1 - 2 * delta) / (sigma * tau) - 8j * mp.sqrt(17)), 20
        ),
    },
    "point": checks,
}
destination = Path(__file__).with_suffix(".json")
destination.write_text(json.dumps(result, indent=2) + "\n")
print(json.dumps(result, indent=2))
