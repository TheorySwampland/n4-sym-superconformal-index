# /// script
# dependencies = ["numpy"]
# ///
"""Bounded discovery for one complete-source frozen directional panel.

The saved numbers are not interval certificates. No optimizer, phase scan,
or numerical flow trajectory is used.
"""

import json
import time
from pathlib import Path

import numpy as np


def main():
    started = time.monotonic()
    alpha = 3209109977740863 / 10**16
    beta = -16732632256093569 / 10**16
    p = np.exp(-1 / 17 + 1j * alpha)
    x = np.exp(-1 + 1j * beta)
    q = x**3 / p
    eta = 0.00001
    slope = 0.04
    grid = 8192
    theta = (np.arange(grid) + 0.5) * np.pi / grid
    mm = np.arange(1, 33)
    pp, qq, xx = p**mm, q**mm, x**mm
    gg = -qq / (1 - qq) + (3 * xx - 3 * xx**2) / ((1 - pp) * (1 - qq))
    records = []
    initial = None
    third_envelope = np.zeros(grid)
    for tilt in [-slope, 0.0, slope]:
        z = theta * (1 + 1j * tilt)
        ez = np.exp(1j * z)
        hh = 2 * np.log(2 * np.sin(z / 2))
        h1 = 1 / np.tan(z / 2)
        h2 = -0.5 / np.sin(z / 2) ** 2
        h3 = 0.5 / (np.sin(z / 2) ** 2 * np.tan(z / 2))
        for first in range(1, 513, 16):
            nn = np.arange(first, min(first + 16, 513))
            pn = p**nn[:, None]
            aa, bb = pn * ez, pn / ez
            da, db = 1 - aa, 1 - bb
            hh += (np.log(da) + np.log(db)).sum(axis=0)
            h1 += (1j * (bb / db - aa / da)).sum(axis=0)
            h2 += (aa / da**2 + bb / db**2).sum(axis=0)
            h3 += (1j * (aa * (1 + aa) / da**3 - bb * (1 + bb) / db**3)).sum(axis=0)
        cosine = np.cos(mm[:, None] * z)
        sine = np.sin(mm[:, None] * z)
        hh += (2 * (gg / mm)[:, None] * cosine).sum(axis=0)
        h1 -= (2 * gg[:, None] * sine).sum(axis=0)
        h2 -= (2 * (mm * gg)[:, None] * cosine).sum(axis=0)
        h3 += (2 * (mm**2 * gg)[:, None] * sine).sum(axis=0)
        amp2 = np.exp(2 * hh.real)
        chi = amp2 / (amp2 + eta**2)
        ly, lyy, lyyy = -h1.imag, -h2.real, h3.imag
        ell = 0.5 * np.log(amp2 + eta**2)
        a = chi * ly
        b = chi * lyy + 2 * chi * (1 - chi) * ly**2
        c = chi * lyyy + 6 * chi * (1 - chi) * ly * lyy + 4 * chi * (1 - chi) * (1 - 2 * chi) * ly**3
        third_envelope = np.maximum(third_envelope, np.abs(theta**3 * c))
        index = int(np.argmax(np.abs(theta**3 * c)))
        records.append({"slope": tilt, "sampled_B3": float(np.max(np.abs(theta**3 * c))), "maximizer_theta": float(theta[index])})
        if tilt == 0:
            first_sine = 2 * np.mean(a * np.sin(theta))
            force_amplitude = first_sine / 2
            dissipation = force_amplitude**2 / 2
            curvature = 2 * np.mean(b * np.sin(theta / 2)**2 * (1.25 + 0.5 * np.cos(theta)))
            energy = 0.5 * np.mean(ell * (1 + 0.5 * np.cos(theta)))
            initial = {"eta": eta, "energy": float(energy), "force_amplitude": float(force_amplitude), "dissipation": float(dissipation), "directional_curvature": float(curvature), "Q": float(curvature * dissipation)}
    sampled_B3 = max(item["sampled_B3"] for item in records)
    local_lipschitz = abs(initial["force_amplitude"])
    trial_time = 0.01
    margin = -(initial["Q"] + 0.25 * initial["dissipation"])
    predicted_cost = 0.5 * trial_time * sampled_B3 * local_lipschitz**3
    overlap = 4 / (3 * np.pi) * (1 + 0.5 * np.cos(theta)) + 2 / (5 * np.pi)
    averaged_third = np.mean(third_envelope * (2 * np.sin(theta / 2) / theta)**3 * overlap)
    averaged_cost = 0.5 * trial_time * averaged_third * local_lipschitz**3
    payload = {"status": "bounded floating discovery only; no continuum or interval claim", "initial": initial, "cone_boundary_samples": records, "grid": grid, "vector_head": 512, "fast_head": 32, "trial_time": trial_time, "reference_margin_for_k_one_quarter": margin, "sampled_third_derivative_cost": predicted_cost, "sampled_averaged_third_bound": float(averaged_third), "sampled_averaged_third_cost": float(averaged_cost), "elapsed_seconds": time.monotonic() - started}
    output = Path(__file__).with_suffix('.json')
    if output.exists():
        previous = json.loads(output.read_text())
        payload['previous_discovery'] = previous
    output.write_text(json.dumps(payload, indent=2) + '\n')
    print(json.dumps(payload), flush=True)


if __name__ == '__main__':
    main()
