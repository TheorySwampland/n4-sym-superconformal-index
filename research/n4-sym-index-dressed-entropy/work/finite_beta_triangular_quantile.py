# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy==2.5.4"]
# ///
"""Diagnostic for the analytic triangular-quantile force and action theorem.

Run with uv run <this-file>. Floating-point values are not interval certificates.
"""

import json
from pathlib import Path

import numpy as np


BETA = np.pi / np.sqrt(15.0)
TAU = -0.1 + 0.5j / np.sqrt(15.0)


def physical_coefficient(delta, count):
    flavor = np.array([
        0.2 + 1j * delta / (2 * np.pi),
        0.3 + 1j * (BETA - delta / 2) / (2 * np.pi),
        0.3 + 1j * (BETA - delta / 2) / (2 * np.pi),
    ])
    q = np.exp(-2j * np.pi / TAU)
    a = np.exp(-2j * np.pi * flavor / TAU)
    b = np.exp(-2j * np.pi * (1 - flavor) / TAU)
    coefficient = []
    for m in range(1, count + 1):
        am, bm, qm = a ** m, b ** m, q ** m
        c = (am.sum() - bm.sum()) / (m * (1 - qm))
        v = (((1 - flavor / TAU) * am
              + (1 + (1 - flavor) / TAU) * bm).sum() - 2 * qm) / (m * (1 - qm))
        v += (bm.sum() - am.sum()) / (2j * np.pi * m * m * (1 - qm))
        v += qm * (bm.sum() - am.sum()) / (TAU * m * (1 - qm) ** 2)
        coefficient.append((m, c, v))
    action = -1j * np.pi * np.prod(flavor) / TAU ** 2
    qabs = abs(q)
    kc = 6 / (1 - qabs)
    kv = (sum(abs(1 - flavor / TAU)) + sum(abs(1 + (1 - flavor) / TAU))
          + 2 + 3 / np.pi) / (1 - qabs)
    kv += 6 * qabs / (abs(TAU) * (1 - qabs) ** 2)
    return coefficient, action, (float(max(max(abs(a)), max(abs(b)))), float(kc), float(kv))


def modular_tail_bound(delta, tilt, modes):
    _, _, (rho, kc, kv) = physical_coefficient(delta, 0)
    ratio = rho * np.exp(4 * np.pi * np.sin(tilt))
    assert ratio < 1
    tail = ratio ** (modes + 1) / (1 - ratio)
    return {
        "force_tail_upper_bound": float((2 * kc + 8 * np.pi * kc + 4 * np.pi * kv) * tail),
        "pair_action_tail_upper_bound": float((2 * kc + kv) * tail / (modes + 1)),
    }


def evaluate(rank, modes=24):
    u = (np.arange(rank) + 0.5) / rank
    s = np.where(u <= 0.5, -1 + np.sqrt(2 * u), 1 - np.sqrt(2 * (1 - u)))
    tilt = rank ** (-1 / 3)
    rotation = np.exp(1j * tilt)
    delta = BETA / rank ** 2
    coefficient, target, _ = physical_coefficient(delta, modes)
    difference = rotation * (s[:, None] - s[None, :])
    np.fill_diagonal(difference, 0.2j)
    force = 2 * np.pi / np.tan(np.pi * difference) + 2j * np.pi * difference
    for m, c, v in coefficient:
        wave = np.exp(2j * np.pi * m * difference)
        odd, even = wave - 1 / wave, wave + 1 / wave
        force += c * odd + 2j * np.pi * m * difference * c * even + 2j * np.pi * m * v * odd
    np.fill_diagonal(force, 0)
    empirical_force = rotation * force.sum(axis=1) / rank

    # Positive differences and Im(z)>0 select the coherent positive-tilt log.
    row, col = np.triu_indices(rank, 1)
    z = rotation * (s[col] - s[row])
    wave = np.exp(2j * np.pi * z)
    log_sine = 0.5j * np.pi - 1j * np.pi * z + np.log1p(-wave)
    kernel = 2 * target - 1j * np.pi / 6 + 1j * np.pi * z ** 2 + 2 * log_sine
    for m, c, v in coefficient:
        wm = wave ** m
        kernel += z * c * (wm - 1 / wm) + v * (wm + 1 / wm)
    action = kernel.sum() / rank ** 2
    return {
        "rank": rank,
        "delta": delta,
        "tilt": tilt,
        "modular_modes": modes,
        "trace_residual": float(abs(s.sum())),
        "maximum_normalized_force": float(abs(empirical_force).max()),
        "force_over_proved_scale": float(abs(empirical_force).max() / (tilt * np.log(rank + 1))),
        "pair_action": [float(action.real), float(action.imag)],
        "target_action": [float(target.real), float(target.imag)],
        "action_error": float(abs(action - target)),
        **modular_tail_bound(delta, tilt, modes),
    }


def main():
    records = [evaluate(n) for n in (64, 128, 256, 512)]
    result = {
        "scope": "Floating-point diagnostic of explicit quantiles; the theorem uses analytic estimates. No stationary solve or contour contribution is asserted.",
        "record": records,
    }
    path = Path(__file__).with_suffix(".json")
    path.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
