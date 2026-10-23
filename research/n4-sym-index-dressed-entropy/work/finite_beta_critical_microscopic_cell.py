# /// script
# requires-python = ">=3.11"
# dependencies = ["mpmath==1.3.0"]
# ///
"""Evaluate the exact frozen alternating cell, not a physical stationary solve."""

import json
from pathlib import Path

import mpmath as mp


def evaluate(rank):
    n = mp.mpf(rank)
    z = 2*mp.pi*1j*n
    seed = mp.lambertw(z)
    v = mp.findroot(lambda value: value*(mp.exp(value)+1)-z, seed)
    displacement = 1j*v/(2*mp.pi*n)
    derivative = 2*mp.pi*1j*(v+1)-v*v/n
    direct_derivative = -mp.pi**2*n/mp.cosh(v/2)**2+2*mp.pi*1j
    return {
        "rank": rank,
        "v_real": str(v.real),
        "v_imaginary": str(v.imag),
        "rank_times_displacement_real": str(n*displacement.real),
        "rank_times_displacement_imaginary": str(n*displacement.imag),
        "adjacent_displacement_in_mesh_units": str(2*n*abs(displacement)),
        "equation_residual": str(abs(v*(mp.exp(v)+1)-z)),
        "distance_from_lambert_seed": str(abs(v-seed)),
        "contraction_disk_radius": str(3*abs(seed)/abs(z)),
        "physical_derivative_modulus": str(abs(derivative)),
        "derivative_identity_residual": str(abs(derivative-direct_derivative)),
    }


def main():
    mp.mp.dps = 80
    records = [evaluate(n) for n in (16, 64, 256, 1024, 1000000)]
    data = {
        "status": "High-precision scalar-model diagnostic; no interval certificate or full physical stationary construction.",
        "decimal_precision": mp.mp.dps,
        "record": records,
    }
    Path(__file__).with_suffix(".json").write_text(json.dumps(data, indent=2)+"\n")
    for record in records:
        print(json.dumps(record))


if __name__ == "__main__":
    main()
