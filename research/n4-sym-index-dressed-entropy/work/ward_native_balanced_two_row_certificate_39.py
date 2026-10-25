"""Exact symbolic identities for the balanced two-row cone, batch 39.

No endpoint filling enumeration or parameter sampling is used. Independent
symbols t=h**m and z=h**(c-1) make the paired geometric sums rational.
"""

import json
from pathlib import Path

import sympy as sp


def main():
    h, u, c, m, t, z, n = sp.symbols("h u c m t z n")
    q = lambda power: (1 - power) / (1 - h)
    checks = {}

    # Pair c and 2n-c, with n=c+m, m>=1, t=h**m, z=h**(c-1).
    ac = c - 1 + q(h * t**2 * z)
    ap = c + 2 * m - 1 + q(h * z)
    bc = t * q(z) + (c + 2 * m) * t * z
    bp = q(t**2 * z) / t + c * t * z
    k0 = 2 + (1 + h) * q(t * z)
    k1 = 2 * t * z + (1 + h) * q(t * z)
    p = 2 * c - 3 + (2 * c + 4 * m - 3) * t + t * z + t**2 * z
    prev = (2 * c - 3) * t**2 * z + (2 * c + 4 * m - 3) * t * z + t + 1
    checks["paired_constant_residual"] = sp.cancel(2 * (ac + t * ap) - k0 * (1 + t) - p) == 0
    checks["paired_u_residual"] = sp.cancel(2 * (bc + t * bp) - k1 * (1 + t) - prev) == 0

    # Central c=n, now z=h**(n-1).
    ac = n - 1 + q(h * z)
    bc = q(z) + n * z
    k0 = 2 + (1 + h) * q(z)
    k1 = 2 * z + (1 + h) * q(z)
    checks["central_constant_residual"] = sp.cancel(2 * ac - k0 - (2 * n - 3 + z)) == 0
    checks["central_u_residual"] = sp.cancel(2 * bc - k1 - (1 + (2 * n - 3) * z)) == 0

    # The averaged gauge has the exact required B-hA difference.
    cavg = (1 + h * u) * q(z) / 2
    savg = (1 + z) / 2
    checks["averaged_difference"] = sp.cancel((1 - h) * cavg + (1 - h * u) * savg - (1 - u * h * z)) == 0
    k_from_gauge = 2 * (1 - u * h * z) + 2 * (1 + h) * (cavg + u * savg)
    checks["averaged_row_residual"] = sp.cancel(k_from_gauge - (k0 + u * k1)) == 0

    # At n=2 the central residual cancels the only denominator 1+h.
    f2 = (1 + h) * (1 + u) * (2 + h + u + 2 * h * u)
    g2 = (1 + h) * (1 + u)
    k2 = 3 + h + u * (1 + 3 * h)
    checks["size_four_base_row"] = sp.cancel((2 * f2 - k2 * g2) / (2 * (1 + h)) - (1 + h) * (1 + u)**2 / 2) == 0

    assert all(checks.values()), checks
    result = {
        "method": "Symbolic rational identities in independent h,u,c,m,t,z,n; no endpoint scan",
        "substitution": "n=c+m, t=h^m, z=h^(c-1) for a mirror pair; z=h^(n-1) at the center",
        "checks": checks,
        "pair_constant_positive_coefficients": ["2c-3", "2c+4m-3", "1", "1"],
        "pair_domain": "c>=2, m>=1",
        "center_constant_positive_coefficients": ["2n-3", "1"],
        "center_domain": "n>=2",
        "scope": "All two-row rectangles (n,n), nearrectangles (n,n-1), and transposes; arbitrary unequal two-row not proved",
    }
    destination = Path(__file__).with_suffix(".json")
    destination.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
