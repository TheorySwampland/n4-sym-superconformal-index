"""Certified full SU(2), SU(3), SU(4) periods from signed Fourier contraction.

Run: uv run --with python-flint==0.9.0 python <this-file>
All physical gamma modes are retained through explicit analytic tail bounds.
"""

import json
from math import factorial
from pathlib import Path

from flint import acb, acb_mat, arb, ctx


ctx.prec = 256
GRID = 512
CUTOFF = 96


def error_square(radius):
    return acb(arb(0, radius.upper()), arb(0, radius.upper()))


def fft(values, sign):
    """Unnormalized radix-two transform, exponent sign*2*pi*i*j*k/n."""
    result = list(values)
    size = len(result)
    j = 0
    for i in range(1, size):
        bit = size >> 1
        while j & bit:
            j ^= bit
            bit >>= 1
        j ^= bit
        if i < j:
            result[i], result[j] = result[j], result[i]
    length = 2
    while length <= size:
        root = acb(0, sign * 2 * arb.pi() / length).exp()
        for start in range(0, size, length):
            power = acb(1)
            for offset in range(length // 2):
                left = result[start + offset]
                right = power * result[start + offset + length // 2]
                result[start + offset] = left + right
                result[start + offset + length // 2] = left - right
                power *= root
        length *= 2
    return result


def case(theta_text):
    theta = arb(theta_text)
    pi = arb.pi()
    p = acb(-theta / 17, -5 * pi / 102).exp()
    q = p**50
    xi = acb(0, (-theta).exp())
    P, Q, r = (-theta / 17).exp(), (-50 * theta / 17).exp(), (-theta).exp()
    s = 4 * theta / 5

    mode_cutoff = 1
    while P ** (mode_cutoff + 1) > arb(2) ** -300:
        mode_cutoff += 1
    log_coeff = [acb(0) for _ in range(GRID)]
    log_cartan = acb(0)
    pochhammer = acb(1)
    chiral_bound = arb(0)
    log_p = acb(-theta / 17, -5 * pi / 102)
    chiral_cutoff = 1000
    for m in range(1, mode_cutoff + 1):
        # Direct exponentials avoid rectangular-ball wrapping in long powers.
        pp, qq, xx = (m * log_p).exp(), (50 * m * log_p).exp(), xi**m
        f = 1 - (1 - xx) ** 3 / ((1 - pp) * (1 - qq))
        coefficient = f / m
        log_cartan += coefficient
        log_coeff[m % GRID] += coefficient
        log_coeff[-m % GRID] += coefficient
        pochhammer *= 1 - pp
        if m <= chiral_cutoff:
            chiral_bound += 3 * abs(xx - xx**2) * (
                (s * m).exp() + (-s * m).exp()
            ) / (m * abs(1 - pp) * abs(1 - qq))

    m0 = mode_cutoff + 1
    gamma_log_tail = (
        P**m0 / (1 - P)
        + Q**m0 / (1 - Q)
        + 2 * (P * Q) ** m0 / (1 - P * Q)
        + 3 * r**m0 / (1 - r)
        + 3 * r ** (2 * m0) / (1 - r**2)
    ) / (m0 * (1 - P**m0) * (1 - Q**m0))
    cartan = (log_cartan + error_square(gamma_log_tail)).exp()
    poch_tail = P**m0 / ((1 - P) * (1 - P**m0))
    pochhammer *= 1 + error_square(poch_tail.expm1())

    c0 = chiral_cutoff + 1
    u, v = r * s.exp(), r**2 * s.exp()
    chiral_bound += 6 * (u**c0 / (1 - u) + v**c0 / (1 - v)) / (
        c0 * (1 - P**c0) * (1 - Q**c0)
    )
    gaussian_cutoff = 200
    gaussian = sum(
        (P ** (j * (j - 1) // 2)) * (s * j).exp()
        for j in range(-gaussian_cutoff, gaussian_cutoff + 1)
    )
    j0 = gaussian_cutoff + 1
    gaussian += P ** (j0 * (j0 - 1) // 2) * (s * j0).exp() / (
        1 - P**j0 * s.exp()
    )
    gaussian += P ** (j0 * (j0 + 1) // 2) * (-s * j0).exp() / (
        1 - P ** (j0 + 1) * (-s).exp()
    )
    vector_bound = (1 + (-s).exp()) * gaussian / abs(pochhammer)
    strip_bound = vector_bound * (2 * s.exp() * Q / (1 - Q) + chiral_bound).exp()

    log_values = fft(log_coeff, +1)
    values = []
    for j, log_value in enumerate(log_values):
        x = acb(0, 2 * pi * j / GRID).exp()
        haar = (1 - x) * (1 - 1 / x)
        values.append(haar * (log_value + error_square(2 * gamma_log_tail)).exp())
    discrete = [value / GRID for value in fft(values, -1)]
    coefficients = []
    for k in range(2 * CUTOFF + 1):
        alias = 2 * strip_bound * (-s * (GRID - k)).exp() / (1 - (-s * GRID).exp())
        coefficient = discrete[0] if k == 0 else (discrete[k] + discrete[-k]) / 2
        coefficients.append(coefficient + error_square(alias))

    ratio = (-3 * s).exp()
    tail3 = 2 * strip_bound**3 * ratio ** (CUTOFF + 1) / (1 - ratio)
    j2 = coefficients[0]
    j3 = coefficients[0] ** 3 + 2 * sum(value**3 for value in coefficients[1:CUTOFF + 1])
    j3 += error_square(tail3)

    indices = list(range(-CUTOFF, CUTOFF + 1))
    matrix = acb_mat([
        [coefficients[abs(a - b)] * coefficients[abs(b)] for b in indices]
        for a in indices
    ])
    square = matrix * matrix
    j4 = sum(square[i, j] * matrix[j, i] for i in range(len(indices)) for j in range(len(indices)))
    start = CUTOFF + 1
    shell_tail = ratio**start * (
        24 * (
            start**2 / (1 - ratio)
            + 2 * start * ratio / (1 - ratio) ** 2
            + ratio * (1 + ratio) / (1 - ratio) ** 3
        )
        + 2 / (1 - ratio)
    )
    tail4 = strip_bound**6 * shell_tail
    j4 += error_square(tail4)

    period = []
    for rank, raw in ((2, j2), (3, j3), (4, j4)):
        physical = cartan ** (rank - 1) * raw / factorial(rank)
        period.append({
            "rank": rank,
            "unprefactored_period": str(raw),
            "physical_index": str(physical),
            "physical_modulus": str(abs(physical)),
            "normalized_log_modulus": str(abs(physical).log() / rank**2),
            "excludes_zero": bool(abs(physical) > 0),
        })
    return {
        "theta": theta_text,
        "precision_bits": ctx.prec,
        "grid": GRID,
        "charge_cutoff": CUTOFF,
        "physical_mode_cutoff": mode_cutoff,
        "physical_log_tail": str(gamma_log_tail),
        "strip_width": str(s),
        "strip_bound": str(strip_bound),
        "log_strip_bound": str(strip_bound.log()),
        "rank_three_tail_bound": str(tail3),
        "rank_four_tail_bound": str(tail4),
        "cartan_factor": str(cartan),
        "first_fourier_coefficient": [str(value) for value in coefficients[:17]],
        "period": period,
    }


output = {"case": []}
for theta in ("1.3", "2"):
    result = case(theta)
    output["case"].append(result)
    print(theta, result["log_strip_bound"], flush=True)
    for period in result["period"]:
        print(period["rank"], period["physical_index"], period["normalized_log_modulus"], flush=True)
destination = Path(__file__).with_suffix(".json")
destination.write_text(json.dumps(output, indent=2) + "\n")
print(destination)
