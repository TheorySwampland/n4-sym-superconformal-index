"""Exact letter bookkeeping and numerical evaluation of the harmonic cap."""
from collections import defaultdict
import json
import math
from pathlib import Path

BASE = Path(__file__).resolve().parent


def add(out, power, value):
    out[power] += value
    if not out[power]:
        del out[power]


def source_row(k):
    """Expand (1-u)[t(r+r^-1-w-u/w)+(u-1)t²]/den."""
    out = defaultdict(int)
    numerator = [
        (1, 0, 1, 0, 1), (1, 0, -1, 0, 1),
        (1, 0, 0, 1, -1), (1, 1, 0, -1, -1),
        (2, 1, 0, 0, 1), (2, 0, 0, 0, -1),
    ]
    for kt, u, r, w, sign in numerator:
        rest = k - kt
        for q in range(rest + 1):
            p = rest - q
            add(out, (u + q, r, w + p - q), sign)
            add(out, (u + q + 1, r, w + p - q), -sign)
    return dict(out)


def displayed_row(k):
    out = defaultdict(int)
    for j in range(k):
        for r in [-1, 1]:
            add(out, (j, r, k - 1 - 2*j), 1)
            add(out, (j+1, r, k - 1 - 2*j), -1)
    for u, w in [(0, k), (k, -k)]:
        add(out, (u+1, 0, w), 1)
        add(out, (u, 0, w), -1)
    for j in range(1, k):
        add(out, (j+1, 0, k-2*j), 1)
        add(out, (j-1, 0, k-2*j), -1)
    return dict(out)


def majorant(n, top):
    out = [1] + [0]*top
    for k in range(1, top+1):
        power = (3*k+1)*(n*n-1)
        m = top//k
        num = [math.comb(power, j) if j <= power else 0
               for j in range(m+1)]
        inv = [math.comb(power+j-1, j) for j in range(m+1)]
        factor = [sum(num[j]*inv[l-j] for j in range(l+1))
                  for l in range(m+1)]
        new = [0]*(top+1)
        for j, x in enumerate(out):
            for l, y in enumerate(factor):
                if j+k*l <= top:
                    new[j+k*l] += x*y
        out = new
    return out


def pressure(beta):
    f = 0.0
    energy = 0.0
    top = math.ceil(45/beta)
    for k in range(1, top+1):
        x = math.exp(-beta*k)
        f += (3*k+1)*(math.log1p(x)-math.log1p(-x))
        energy += 2*k*(3*k+1)*x/(1-x*x)
    return f, energy


def cap(kappa):
    lo, hi = 0.01, 50.0
    while pressure(lo)[1] < kappa:
        lo /= 2
    for _ in range(80):
        beta = (lo+hi)/2
        if pressure(beta)[1] > kappa:
            lo = beta
        else:
            hi = beta
    beta = (lo+hi)/2
    return {"kappa": kappa, "beta": beta,
            "cap": beta*kappa+pressure(beta)[0]}


def main():
    letter_count = 0
    for k in range(1, 21):
        row = source_row(k)
        assert row == displayed_row(k)
        assert sum(v for v in row.values() if v > 0) == 3*k+1
        assert -sum(v for v in row.values() if v < 0) == 3*k+1
        assert max(u for u, _, _ in row) == k+1
        letter_count += 1
    data = json.loads((BASE/"exact-scalar-extension-30.json").read_text())
    cap_count = 0
    for ns, rows in data["numerator"].items():
        bound = majorant(int(ns), max(map(int, rows)))
        for ks, coefficients in rows.items():
            assert sum(map(abs, coefficients)) <= bound[int(ks)]
            cap_count += 1
    answer = {
        "letter_identity_checks": letter_count,
        "balanced_numerator_norm_checks": cap_count,
        "cap_values": [cap(x) for x in [0.01, 1/9, 0.15, 1, 6, 100]],
        "numerical_note": "Floating point illustration; theorem is analytic.",
        "large_kappa_constant": 3*(21*1.2020569031595943/16)**(1/3),
    }
    (BASE/"scalar-harmonic-cap-30.json").write_text(
        json.dumps(answer, indent=2)+"\n")
    print(json.dumps(answer, indent=2))


if __name__ == "__main__":
    main()
