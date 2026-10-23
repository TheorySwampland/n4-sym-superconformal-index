"""Exact arm-generating functions for the (a,2,1) derivative vector.

This sums the uniform symbolic formula; it does not sample arm lengths or
truncate a formal coefficient series.
"""

from pathlib import Path
import json

import sympy as s


ROOT = Path(__file__).resolve().parent
a, h, u, t, z, x = s.symbols("a h u t z x")
variables = {str(v): v for v in (a, h, u, t, z, x)}
lines = (ROOT / "ward_native_augmented_hook_symbolic_36.txt").read_text().splitlines()
values = [s.sympify(line.split(" = ", 1)[1], locals=variables) for line in lines[:2]]


def arm_sum(expr: s.Expr, start: int) -> s.Expr:
    """Sum expr(a,h,u,h**a)*z**(a-start), exactly for a>=start."""
    numerator, denominator = s.fraction(s.cancel(expr))
    assert not denominator.has(a, t)
    kernel = 1 / (1 - x)
    powers = [kernel]
    for degree in range(1, 4):
        powers.append(s.cancel(x * s.diff(powers[-1], x) + start * powers[-1]))
    total = 0
    for (power_a, power_t), coefficient in s.Poly(numerator, a, t).terms():
        total += coefficient * h ** (start * power_t) * powers[power_a].subs(x, h**power_t * z)
    return s.cancel(total / denominator)


result = {}
for start in (4,):
    for label, value in zip(("A", "B"), values):
        # This equals the derivative vector divided by [a-2]_h!/(1+h).
        summed = arm_sum((1 + h) * value, start)
        numerator, denominator = s.fraction(summed)
        polynomial = s.Poly(numerator, h, u, z)
        result[f"{label}_{start}"] = {
            "expression": str(summed),
            "denominator": str(s.factor(denominator)),
            "numerator_terms": len(polynomial.terms()),
            "negative_numerator_terms": sum(1 for _, coefficient in polynomial.terms() if coefficient < 0),
            "degrees": {str(v): polynomial.degree(v) for v in (h, u, z)},
        }
        print(label, start, result[f"{label}_{start}"]["denominator"],
              result[f"{label}_{start}"]["numerator_terms"],
              result[f"{label}_{start}"]["negative_numerator_terms"],
              result[f"{label}_{start}"]["degrees"])

(ROOT / "ward_native_augmented_hook_arm_36.json").write_text(json.dumps(result, indent=2) + "\n")
