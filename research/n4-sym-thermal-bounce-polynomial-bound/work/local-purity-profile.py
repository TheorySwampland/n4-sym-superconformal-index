"""Actual boundary profiles in fractional local-purity norms.

Run: uv run --with mpmath python <file> --a .0625 --dps 140
Only the finite Dirichlet reference covariance is needed.
"""
import argparse
import importlib.util
import json
from pathlib import Path
import time

import mpmath as mp


def run(a_text, dps):
    mp.mp.dps = dps
    start = time.time()
    folder = Path(__file__).resolve().parent
    spec = importlib.util.spec_from_file_location("region", folder / "harmonic-region-spectrum.py")
    region = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(region)
    a = mp.mpf(a_text)
    beta, mass, radius, collar = map(mp.mpf, ["4", "1", "1", ".25"])
    X, P = region.finite_cov(a, radius + collar, radius, beta, mass)
    nus, A, Ai, _ = region.williamson(X, P)
    gap = [1 - 1 / (4 * nu**2) for nu in nus]
    inner = int(mp.nint(radius / a))
    wall = radius + collar + a
    sites = [a * j for j in range(-inner, inner + 1)]
    alpha_values = list(map(mp.mpf, ["0", ".05", ".1", ".15", ".2", ".25"]))
    output = {
        "a": str(a), "dps": dps, "inner_modes": len(nus),
        "beta": str(beta), "mass": str(mass), "radius": str(radius),
        "wall": str(wall), "gap_min": mp.nstr(min(gap), 35), "frequency": [],
    }
    for n in range(5):
        freq = 2 * mp.pi * n / beta
        kappa = mp.sqrt(mass**2 + freq**2)
        eta = 2 * mp.asinh(a * kappa / 2)
        energy = eta / a
        row = {"n": n, "kappa": mp.nstr(kappa, 30), "alpha": {}}
        profiles = [mp.matrix([mp.cosh(energy * x) for x in sites]),
                    mp.matrix([mp.sinh(energy * x) for x in sites])]
        coefficients = [a / mp.sinh(eta) / (mp.exp(2 * wall * energy) + sign)
                        for sign in [1, -1]]
        entries = []
        for profile in profiles:
            pos = Ai * profile
            mom = a * A.T * profile
            entries.append(([pos[j]**2 / nus[j] for j in range(len(nus))],
                            [mom[j]**2 / nus[j] for j in range(len(nus))]))
        for alpha in alpha_values:
            norms = []
            for pos, mom in entries:
                norms.append((mp.fsum(pos[j] * gap[j]**(-2 * alpha) for j in range(len(nus))),
                              mp.fsum(mom[j] * gap[j]**(-2 * alpha) for j in range(len(nus)))))
            # Positive absolute-correction trace at this Matsubara frequency,
            # including both parities and the +/-n degeneracy.
            cost = mp.fsum(coefficients[v] * (norms[v][0] + freq**2 * norms[v][1])
                           for v in range(2)) * (1 if n == 0 else 2) / beta
            row["alpha"][str(alpha)] = {
                "position_even_norm_sq": mp.nstr(norms[0][0], 30),
                "position_odd_norm_sq": mp.nstr(norms[1][0], 30),
                "momentum_even_norm_sq": mp.nstr(norms[0][1], 30),
                "momentum_odd_norm_sq": mp.nstr(norms[1][1], 30),
                "weighted_trace_contribution": mp.nstr(cost, 30),
            }
        output["frequency"].append(row)
        print("frequency", n, {str(alpha): row["alpha"][str(alpha)]["weighted_trace_contribution"]
                               for alpha in alpha_values}, flush=True)
    output["five_frequency_sum"] = {
        str(alpha): mp.nstr(mp.fsum(mp.mpf(row["alpha"][str(alpha)]["weighted_trace_contribution"])
                                   for row in output["frequency"]), 30)
        for alpha in alpha_values
    }
    output["elapsed_seconds"] = time.time() - start
    path = folder.parent / "tmp" / f"local-purity-profile-a{a}.json"
    path.write_text(json.dumps(output, indent=2) + "\n")
    print("summary", output["five_frequency_sum"], flush=True)
    print("saved", path, "elapsed", output["elapsed_seconds"], flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--a", default=".125")
    parser.add_argument("--dps", type=int, default=90)
    args = parser.parse_args()
    run(args.a, args.dps)
