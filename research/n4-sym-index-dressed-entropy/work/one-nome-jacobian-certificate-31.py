"""Exact rational endpoint and Fourier-tail certificate for the physical BA Jacobian.

Run with uv run python <this-file>. No dependency is needed.
"""

from fractions import Fraction as F
import json


def certificate():
    pi_lower = F(157, 50)  # The elementary bound pi > 3.14 suffices.
    endpoint = []
    for theta in [F(13, 10), F(2)]:
        # D=|50*omega+1|^2 and x=2*pi*Im(omega/T)/3=theta/(51*D).
        D_upper = F(529, 10404) + F(625, 289) * theta**2 / pi_lower**2
        x_lower = theta / (51 * D_upper)
        assert x_lower > F(1, 24)
        endpoint.append({"theta": str(theta), "D_upper": str(D_upper), "x_lower": str(x_lower)})

    # exp(-x) <= 1/(1+x) < 24/25 at both endpoints.
    r = F(24, 25)
    A_upper = F(6) / (1 - r**3)
    assert A_upper < 53
    delta_lower = F(1, 31250)
    assert (1 - r)**3 / (1 + r**3) > delta_lower
    N0 = 800
    alias_upper = 53 * (r ** (N0 // 2) + 3 * r**N0) / (1 - r**N0)
    assert alias_upper < delta_lower / 2
    assert 1 + 4 * 53 * r / (1 - r) == 5089
    return {
        "endpoint": endpoint,
        "r_upper": str(r),
        "A_upper": str(A_upper),
        "delta_lower": str(delta_lower),
        "N0": N0,
        "alias_upper_at_N0": str(alias_upper),
        "alias_upper_decimal": float(alias_upper),
        "scaled_eigenvalue_lower": str(delta_lower / 2),
        "scaled_eigenvalue_upper": 5089,
    }


if __name__ == "__main__":
    print(json.dumps(certificate(), indent=2))
