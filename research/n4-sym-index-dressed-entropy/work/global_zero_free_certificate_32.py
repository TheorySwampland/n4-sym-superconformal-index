"""Exact rational certificate for the batch-32 confined scalar disk.

Run with uv run python <this-file>. No finite-rank zero computation is used.
"""

from fractions import Fraction as Q
from math import factorial


def exp_negative_interval(x, order=60):
    partial = sum((x**j / factorial(j) for j in range(order + 1)), Q(0))
    next_term = x ** (order + 1) / factorial(order + 1)
    upper = partial + next_term / (1 - x / (order + 2))
    return 1 / upper, 1 / partial


def atan_interval(x, order=40):
    partial = sum(((-1) ** j * x ** (2 * j + 1) / (2 * j + 1)
                   for j in range(order + 1)), Q(0))
    next_term = (-1) ** (order + 1) * x ** (2 * order + 3) / (2 * order + 3)
    return min(partial, partial + next_term), max(partial, partial + next_term)


def asin_upper(x):
    # For k>=1, the binomial coefficient in (1-x^2)^(-1/2) is <=1/2.
    # Integrate and use 2k+1>=3 to sum the resulting geometric tail.
    return x + x**3 / (6 * (1 - x*x))


def main():
    r_lo, r_hi = exp_negative_interval(Q(5, 4))
    _, R_hi = exp_negative_interval(Q(31, 25))
    num_lo = 1 - 3*r_hi**2 - 3*r_hi**4 + r_lo**6
    num_hi = 1 - 3*r_lo**2 - 3*r_lo**4 + r_hi**6
    den_lo = 3*r_lo*(1-r_hi**4)
    den_hi = 3*r_hi*(1-r_lo**4)
    k_lo, k_hi = 2*num_lo/den_hi, 2*num_hi/den_lo
    assert 0 < k_lo < k_hi < Q(43, 25)
    assert Q(43, 25)**2 < 3
    assert R_hi < Q(29, 100)

    a_lo, a_hi = atan_interval(Q(1, 5))
    b_lo, b_hi = atan_interval(Q(1, 239))
    pi_lo, pi_hi = 16*a_lo - 4*b_hi, 16*a_hi - 4*b_lo
    assert pi_lo > Q(157, 50)

    P_lo = Q(999, 1000)  # e^(-1/1000)>1-1/1000
    scalar_inner = Q(29, 100) * Q(59, 100)
    angular_inner = scalar_inner**3/P_lo
    first_angle_extra = 3*asin_upper(scalar_inner)+asin_upper(angular_inner)
    assert first_angle_extra < Q(157, 300) < pi_lo/6

    scalar_second = Q(29, 100)**2
    angular_second = Q(29, 100)**6/P_lo**2
    higher_angle_extra = 3*asin_upper(scalar_second)+asin_upper(angular_second)
    assert higher_angle_extra < Q(1, 2) < pi_lo/6

    print({
        "k_lower": float(k_lo),
        "k_upper": float(k_hi),
        "R_upper": float(R_hi),
        "first_mode_angle_beyond_pi_over_3_upper": float(first_angle_extra),
        "higher_mode_angle_beyond_pi_over_3_upper": float(higher_angle_extra),
        "pi_over_6_lower": float(pi_lo/6),
        "certified_eventual_zero_free_radius": 0.59,
        "all_assertions": "passed",
    })


if __name__ == "__main__":
    main()
