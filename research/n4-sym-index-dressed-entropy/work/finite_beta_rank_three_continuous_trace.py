#!/usr/bin/env python3
"""Numerical complete rank-three period and its four order-three sectors.

Run: uv run --with mpmath python finite_beta_rank_three_continuous_trace.py
This reproduces a floating-point calculation; it is not interval certification.
"""
from __future__ import annotations
import json
import mpmath as mp


def fft(values, sign):
    a = list(values)
    n = len(a)
    j = 0
    for i in range(1, n):
        bit = n >> 1
        while j & bit:
            j ^= bit
            bit >>= 1
        j ^= bit
        if i < j:
            a[i], a[j] = a[j], a[i]
    length = 2
    while length <= n:
        root = mp.exp(sign * 2j * mp.pi / length)
        for start in range(0, n, length):
            power = mp.mpc(1)
            for j in range(start, start + length // 2):
                left, right = a[j], power * a[j + length // 2]
                a[j], a[j + length // 2] = left + right, left - right
                power *= root
        length *= 2
    return a


def encode(z):
    return [mp.nstr(mp.re(z), 42), mp.nstr(mp.im(z), 42)]


def main():
    mp.mp.dps = 45
    beta = mp.pi / mp.sqrt(15)
    delta = beta / 9
    tau = -mp.mpf(1) / 10 + 1j / (2 * mp.sqrt(15))
    p = mp.exp(2j * mp.pi * tau)
    t = mp.exp(-delta + 2j * mp.pi / 5)
    v = p * mp.exp(4j * mp.pi / 5 + delta / 2)

    def log_gamma(z):
        return sum((k + 1) * (mp.log(1 - p**(k + 2) / z)
                    - mp.log(1 - p**k * z)) for k in range(145))

    def weight(x):
        return mp.exp(log_gamma(t*x) + log_gamma(t/x)
                      + 2*log_gamma(v*x) + 2*log_gamma(v/x)
                      - log_gamma(x) - log_gamma(1/x))

    def multiplier(x):
        return weight(p*x) / weight(x)

    def derivative(x):
        return mp.diff(lambda u: mp.log(multiplier(x*mp.exp(u))), 0)

    abelian = mp.exp(2 * sum(mp.log(1-p**k) for k in range(1, 145))
                     + log_gamma(t) + 2*log_gamma(v))
    sector = []
    for label, omega in [("1", 1), ("tau", tau),
                         ("tau+1", tau+1), ("tau+2", tau+2)]:
        x = mp.exp(2j * mp.pi * omega / 3)
        y = x*x
        d1, d2, d12 = derivative(x), derivative(y), derivative(x/y)
        determinant = (d1+d12)*(d2+d12)-d12*d12
        value = abelian**2 * weight(x)*weight(y)*weight(x/y)/(3*determinant)
        sector.append({"label": label, "value": value, "determinant": determinant})
    sector_sum = sum(row["value"] for row in sector)

    # Match the completed high-precision refinement: retain the 45-digit
    # parameters and sector values, then use 60-digit Fourier arithmetic.
    mp.mp.dps = 60
    grid = []
    for size in [256, 512, 1024, 2048]:
        coefficient = [mp.mpc(0) for _ in range(size)]
        for m in range(1, 1401):
            a = (t**m+2*v**m-(p*p/t)**m-2*(p*p/v)**m
                 -2*p**m+2*(p*p)**m)/(m*(1-p**m)**2)
            coefficient[m % size] += a
            coefficient[-m % size] += a
        logarithm = fft(coefficient, 1)
        samples = [4*mp.sin(mp.pi*j/size)**2*mp.exp(logarithm[j])
                   for j in range(size)]
        samples[0] = mp.mpc(0)
        fourier = fft(samples, -1)
        period = abelian**2/6 * sum((a/size)**3 for a in fourier)
        grid.append({"size": size, "period": encode(period),
                     "remainder": encode(period-sector_sum)})
    print(json.dumps({
        "qualification": "Numerical convergence, not interval certification.",
        "parameter_decimal_precision": 45,
        "fourier_decimal_precision": 60,
        "gamma_product_terms": 145,
        "log_fourier_modes": 1400,
        "abelian": encode(abelian),
        "sector": [{"label": row["label"], "value": encode(row["value"]),
                    "determinant": encode(row["determinant"])} for row in sector],
        "sector_sum": encode(sector_sum), "grid": grid,
    }, indent=2))


if __name__ == "__main__":
    main()
