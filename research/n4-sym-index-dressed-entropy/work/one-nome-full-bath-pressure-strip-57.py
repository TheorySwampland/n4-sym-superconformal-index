"""Finite rational arithmetic for the new batch-57 bath and strip bounds.

Run with: uv run python <this-file>
No previous certificate, phase scan, or numerical special function is used.
"""

from fractions import Fraction as F
from math import factorial


def exponential_lower(x, degree):
    return sum((x**j / factorial(j) for j in range(degree + 1)), F(0))


def check(name, condition):
    if not condition:
        raise AssertionError(name)
    print(f"PASS {name}")


P, X, Q = F(89, 100), F(17, 125), F(3, 1000)
check("P^2 upper bound", exponential_lower(F(2, 17), 3) > 1 / P)
check("X^2 upper bound", exponential_lower(F(2), 9) > 1 / X)
check("Q^2 upper bound", exponential_lower(F(100, 17), 18) > 1 / Q)
check("square-root bound", F(9907, 10000) ** 2 < 1 - X**2)
cosine_lower = F(9907, 10000) * (1 - 4 * X**2)
bracket = (cosine_lower - P) / (1 - P**2) - Q / ((1 - P) * (1 - Q))
gap = (1 - X) ** 3 * bracket
check("positive reciprocal-circle bracket", bracket > 0)
check("uniform higher-mode gap greater than 1/15", gap > F(1, 15))
print(f"gap_lower = {gap}")
print(f"gap_margin = {gap - F(1, 15)}")

log12_lower = 2 * (F(1, 2) + F(1, 24) + F(1, 160)) + 4 * (
    F(1, 3) + F(1, 81) + F(1, 1215)
)
check("sqrt(143) upper bound", F(299, 25) ** 2 > 143)
check("sqrt(11/13) lower bound", F(11, 12) ** 2 < F(11, 13))
check("log(12) lower bound", log12_lower > F(62, 25))
pressure_upper = (11 + F(299, 25)) / 60 - log12_lower / 30
check("strip pressure below 3/10", pressure_upper < F(3, 10))
check("explicit strip pressure", pressure_upper == F(874621, 2916000))
check("uniform O(N) coefficient", F(3, 2) + F(41, 30) + F(1083, 4) < 274)
print(f"pressure_upper = {pressure_upper}")
print(f"pressure_margin = {F(3, 10) - pressure_upper}")

# The universal fixed-window proposition permits the optimized gravitational rate.
check("sqrt(265) upper bound", F(16279, 1000) ** 2 > 265)
check("sqrt(45/53) lower bound", F(921, 1000) ** 2 < F(45, 53))
log_ratio_lower = log12_lower + F(26, 487)
universal_upper = (15 + F(16279, 1000)) / 80 - log_ratio_lower / 30
check("universal strip explicit upper bound", universal_upper == F(8704591517, 28401840000))
check("universal strip below certified gravitational rate", universal_upper < F(30682646, 100000000))
check("universal strip O(N) coefficient", F(3, 2) + F(11, 8) + F(1083, 4) < 274)
print(f"universal_pressure_upper = {universal_upper}")

# A new physical point at theta=1: alpha=-pi/6 and beta_j=pi/2.
check("e upper bound", F(8, 3) + F(5, 96) < F(11, 4))
check("X lower bound", F(11, 4) < F(25, 9))
check("X upper bound", exponential_lower(F(1), 5) > F(100, 37))
check("P lower bound", F(17, 16) < F(50, 47))
check("P upper bound", F(18, 17) > F(20, 19))
check("Q lower bound", F(11, 4) ** 3 * F(17, 18) < 20)
check("Q upper bound", exponential_lower(F(50, 17), 8) > F(50, 3))
check("sqrt(3) bracket", F(173, 100) ** 2 < 3 < F(87, 50) ** 2)

p_lo, p_hi = F(47, 50), F(19, 20)
x_lo, x_hi = F(9, 25), F(37, 100)
q_lo, q_hi = F(1, 20), F(3, 50)
s_lo, s_hi = F(173, 100), F(87, 50)
dr_lo = 1 - s_hi * p_hi / 2 - q_hi / 2
dr_hi = 1 - s_lo * p_lo / 2 - q_lo / 2
di_lo = p_lo / 2 + s_lo * q_lo / 2 - x_hi**3
di_hi = p_hi / 2 + s_hi * q_hi / 2 - x_lo**3
a_hi = 1 - 3 * x_lo**2
b_lo = 3 * x_lo - x_hi**3
check("physical denominator positive components", dr_lo > 0 and di_lo > 0)
obstruction = a_hi * dr_hi - b_lo * di_lo + F(7, 5) * (dr_hi**2 + di_hi**2)
check("actual physical Re f1 greater than 12/5", obstruction < 0)
print(f"physical_point_margin = {-obstruction}")
