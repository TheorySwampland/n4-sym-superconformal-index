"""Exact coefficient check and entropy-scale filter multiplier probe."""

from fractions import Fraction
from math import comb, exp, factorial, lgamma, log
from pathlib import Path
import json


def coefficients(k, j):
    result = [0] * (k + 1)
    for r in range(j + 1):
        for ell in range(r + 1):
            result[k - r + ell] += comb(k, r) * comb(r, ell) * (-1) ** ell
    return result


checked = 0
for k in range(1, 17):
    for j in range(k):
        coeff = coefficients(k, j)
        lower = k - j
        expected = [
            0 if s < lower else (-1) ** (s - lower) * comb(k, s) * comb(s - 1, lower - 1)
            for s in range(k + 1)
        ]
        assert coeff == expected
        ratio = Fraction(-3, 7)
        terms = [
            Fraction(coeff[s] * factorial(k), factorial(k - s)) * ratio ** s
            for s in range(lower, k + 1)
        ]
        assert all(value * (-1) ** lower > 0 for value in terms)
        # The top marked operator coefficient cancels the occupation normalization.
        chi = Fraction(5, 3)
        n = 3
        normalized = Fraction(1, factorial(k)) / chi ** k
        marked = factorial(k) * (chi / n**2) ** k
        assert normalized * marked == Fraction(1, n ** (2 * k))
        checked += 1


def log_comb(n, k):
    return lgamma(n + 1) - lgamma(k + 1) - lgamma(n - k + 1)


rows = []
for n in [8, 16, 32, 64, 128, 256]:
    k = n * n
    j = k // 3
    lower = k - j
    # p=-n/(n+1), a=1, u=(n/(n+1))**2 gives this exact negative ratio.
    ratio_abs = (2 * n + 1) * (n + 1) / n**3
    logs = [
        log_comb(k, s) + log_comb(s - 1, lower - 1)
        + lgamma(k + 1) - lgamma(k - s + 1) + s * log(ratio_abs)
        for s in range(lower, k + 1)
    ]
    peak = max(logs)
    log_total = peak + log(sum(exp(value - peak) for value in logs))
    log_lower = log_comb(k - 1, j) + lgamma(k + 1) + k * log(ratio_abs)
    log_upper = k * log(1 + 2 * k * ratio_abs)
    assert log_lower <= log_total + 1e-7 <= log_upper + 1e-7
    rows.append({
        "N": n, "K": k, "threshold": j,
        "log_multiplier": log_total,
        "ratio_to_K_log_N": log_total / (k * log(n)),
        "leading_term_lower": log_lower,
        "binomial_upper": log_upper,
    })

result = {"exact_cases": checked, "status": "passed", "probe": rows}
destination = Path(__file__).with_suffix(".json")
destination.write_text(json.dumps(result, indent=2) + "\n")
print(json.dumps(result, indent=2))
