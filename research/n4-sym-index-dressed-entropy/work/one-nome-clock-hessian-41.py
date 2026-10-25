"""All-mode clock-Hessian margins and the normalized quadratic saddle factor.

Run with uv run --with python-flint==0.9.0 python <this-file>.
"""

import json
from pathlib import Path
from flint import arb, acb, ctx

ctx.prec = 256
M = 4096


def box(radius):
    return acb(arb(0, radius.upper()), arb(0, radius.upper()))


def compute(theta_text):
    theta = arb(theta_text)
    logp = acb(-theta / 17, -5 * arb.pi() / 102)
    P = (-theta / 17).exp()

    def tail_constant(start):
        return (1 + 3 * P ** (16 * start) + 3 * P ** (33 * start)
                + P ** (49 * start) + 2 * P ** (50 * start)) / (
                    (1 - P**start) * (1 - P ** (50 * start)))

    def U(start):
        return tail_constant(start) * P**start / (1 - P)

    def T(start):
        return tail_constant(start) * P**start * (
            start / (1 - P) + P / (1 - P)**2)

    f = [acb(0)]
    for m in range(1, M + 1):
        pp, qq = (m * logp).exp(), (50 * m * logp).exp()
        xx = acb(0, (-theta).exp())**m
        f.append((3 * xx - 3 * xx**2 - pp - qq + 2 * pp * qq)
                 / ((1 - pp) * (1 - qq)))
    alpha = arb(21) / 100 if theta_text == "1.3" else arb(12) / 100
    first = 2 if theta_text == "1.3" else 1
    assert all(f[m].real < alpha for m in range(first, 33))
    assert tail_constant(33) * P**33 < alpha
    if theta_text == "1.3":
        assert f[1].real > arb(72) / 25
        assert f[1].imag > arb(162) / 25
    A1 = sum(m * abs(f[m]) for m in range(1, M + 1)) + T(M + 1)
    A1_bound = 179 if theta_text == "1.3" else 84
    max_bound = 8 if theta_text == "1.3" else 6
    assert A1 < A1_bound
    assert all(m * abs(f[m]) < max_bound for m in range(1, M + 1))
    assert (M + 1) * tail_constant(M + 1) * P ** (M + 1) < max_bound
    alias256 = 2 * T(128)
    assert alias256 < (arb(43) / 200 if theta_text == "1.3" else arb(1) / 1000)

    logC = sum(f[m] / m for m in range(1, M + 1))
    cartan_tail = U(M + 1) / (M + 1)
    loginf = -logC - sum((1 - f[m]).log() for m in range(1, M + 1))
    infinite = (loginf + box(cartan_tail + 2 * U(M + 1))).exp()
    a = 1 - alpha
    cases = []
    for N in (512, 1024, 2048):
        bucket = [acb(0) for _ in range(N)]
        for m in range(1, M + 1):
            bucket[m % N] += m * f[m]
        logfactor = -logC
        for ell in range(1, M // N + 1):
            logfactor += N * f[N * ell] / ell
        action_tail = N * U(M + 1) / (M // N + 1)
        for k in range(1, N // 2 + 1):
            eig = k * (N - k) + N * (2 * bucket[0] - bucket[k] - bucket[N-k])
            eig += box(2 * N * T(M + 1))
            ratio = eig / (k * (N - k))
            weight = arb(1) / 2 if 2 * k == N else arb(1)
            logfactor -= weight * ratio.log()
        factor = (logfactor + box(cartan_tail + action_tail)).exp()
        start = (N + 1) // 2
        max_delta = 2 * arb(max_bound) / N + 4 * T(start)
        assert max_delta < a / 2
        bound = (4 * arb(A1_bound) / (a * N)
                 + 8 * T(start) * (1 + (arb(N) / 2).log()) / a
                 + 2 * U(start)
                 + N * tail_constant(N) * P**N / (1 - P**N))
        cases.append({
            "rank": N,
            "quadratic_factor": str(factor),
            "ratio_to_infinite_product": str(factor / infinite),
            "proved_log_ratio_bound": str(bound),
            "maximum_mode_perturbation_bound": str(max_delta),
        })
    return {
        "theta": theta_text,
        "source_mode_cutoff": M,
        "first_mode": str(f[1]),
        "all_other_real_mode_bound": str(alpha),
        "weighted_absolute_source_sum": str(A1),
        "rank_256_alias_bound": str(alias256),
        "infinite_quadratic_product": str(infinite),
        "case": cases,
    }


output = {"precision_bits": ctx.prec, "case": [compute("1.3"), compute("2")]}
path = Path(__file__).with_suffix(".json")
path.write_text(json.dumps(output, indent=2) + "\n")
for row in output["case"]:
    print(row["theta"], row["rank_256_alias_bound"], row["infinite_quadratic_product"])
print(path)
