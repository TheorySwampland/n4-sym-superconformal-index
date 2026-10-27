# /// script
# dependencies = ["numpy", "scipy"]
# ///
"""One bounded full-source probe of explicit high-first-moment measures.

The output is discovery only. Singular off-diagonal vector logarithms are
sampled here; any claimed obstruction requires a separate outward lower bound.
"""

import json
import time
from pathlib import Path

import numpy as np
from scipy.special import ive


def main():
    started = time.monotonic()
    grid, vector_head, source_head = 512, 192, 64
    alpha = 0.3209109977740863
    beta = -1.6732632256093569
    drive = 0.4
    theta = -np.pi + 2*np.pi*(np.arange(grid)+0.5)/grid
    delta = theta[:, None]-theta[None, :]
    midpoint = (theta[:, None]+theta[None, :])/2
    sine = np.sin(delta/2)
    mm = np.arange(1, source_head+1)
    pm = np.exp(mm*(-1/17+1j*alpha))
    qm = np.exp(mm*(-50/17+1j*(3*beta-alpha)))
    xm = np.exp(mm*(-1+1j*beta))
    gm = -qm/(1-qm)+(3*xm-3*xm*xm)/((1-pm)*(1-qm))
    records = []
    for kappa in [1.0, 2.0, 4.0, 8.0]:
        rho = np.exp(kappa*(np.cos(theta)-1))/ive(0, kappa)
        mass = rho/grid
        pair_mass = mass[:, None]*mass[None, :]
        r = float(ive(1, kappa)/ive(0, kappa))
        b = drive*r
        hz = b*(np.sin(theta)[:, None]-np.sin(theta)[None, :])
        ez = np.exp(1j*delta-hz)
        quotient = np.divide(np.sinh(b*np.cos(midpoint)*sine), sine,
                             out=b*np.cos(midpoint), where=np.abs(sine)>1e-14)
        haar_increment = .5*np.sum(pair_mass*np.log1p(quotient**2))
        modes = np.arange(1, 256)
        haar_real = -np.sum((ive(modes, kappa)/ive(0, kappa))**2/modes)
        thermal = 0.0
        closest = 1.0
        for n in range(1, vector_head+1):
            value = 1-np.exp(n*(-1/17+1j*alpha))*ez
            magnitude = np.abs(value)
            closest = min(closest, float(np.min(magnitude)))
            thermal += float(np.sum(pair_mass*np.log(magnitude)))
        Am = np.exp(1j*mm[:, None]*theta-mm[:, None]*b*np.sin(theta))@mass
        Bm = np.exp(-1j*mm[:, None]*theta+mm[:, None]*b*np.sin(theta))@mass
        source = float(np.real(np.sum(gm*Am*Bm/mm)))
        energy = float(haar_real+haar_increment+thermal+source)
        p_tail = np.exp(-(vector_head+1)/17+2*b)/((1-np.exp(-1/17))*(1-np.exp(-(vector_head+1)/17+2*b)))
        ratio = np.exp(-1+2*b)
        source_tail = 130*ratio**(source_head+1)/((source_head+1)*(1-ratio))
        record = {"kappa":kappa, "first_moment":r, "shape_height":b,
                  "haar_real":float(haar_real), "haar_increment":float(haar_increment),
                  "p_vector_bath":thermal, "fast_source":source,
                  "sampled_complete_energy":energy, "p_vector_tail_bound_float":float(p_tail),
                  "fast_source_tail_bound_float":float(source_tail),
                  "minimum_sampled_vector_factor":closest}
        records.append(record)
        print(json.dumps(record), flush=True)
    payload = {"status":"floating discovery only; no lower certificate",
               "exact_phase_decimals":{"alpha":"0.3209109977740863", "equal_beta":"-1.6732632256093569"},
               "drive":"2/5", "density":"exp(kappa cos(theta))/(2 pi I0(kappa))",
               "grid":grid, "p_vector_head":vector_head, "fast_source_head":source_head,
               "records":records, "elapsed_seconds":time.monotonic()-started}
    Path(__file__).with_suffix(".json").write_text(json.dumps(payload,indent=2)+"\n")
    print(json.dumps({"seconds":payload["elapsed_seconds"]}),flush=True)


if __name__ == "__main__":
    main()
