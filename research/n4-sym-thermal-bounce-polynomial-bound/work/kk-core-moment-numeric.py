# /// script
# dependencies = ["numpy", "scipy"]
# ///
"""Diagnostic quadrature of the regular-parameter core moment M1.

This computes canonical quartic-oscillator Wronskians.  It never inserts the
singular raw Gamma perturbation into a Friedrichs operator.  Numerical
convergence is diagnostic and is not an interval certificate.
"""

import argparse
import json
import math
import time
from functools import lru_cache
from pathlib import Path

import numpy as np
from scipy.integrate import solve_ivp
from scipy.special import roots_legendre


def asymptotic_data(t, energy, quadratic, index, order):
    """Canonical log G and G'/G, with zero constant in the WKB primitive."""
    coeff = []
    for n in range(order + 1):
        square = sum(coeff[i] * coeff[n - 2 - i] for i in range(n - 1))
        derivative = -(n - 3) * coeff[n - 3] if n >= 3 else 0
        target = quadratic if n == 0 else -energy if n == 2 else 0
        if n == 4:
            target = index * index - 0.25
        coeff.append((square + derivative - target - (2 if n == 1 else 0)) / 2)
    riccati = -t * t + sum(c * t ** (-n) for n, c in enumerate(coeff))
    log_g = -t**3 / 3 + coeff[0] * t + coeff[1] * math.log(t)
    log_g += sum(coeff[n] * t ** (1 - n) / (1 - n) for n in range(2, order + 1))
    return complex(riccati), complex(log_g)


def frobenius_data(t, energy, quadratic, index, order=18):
    """u=t^(1/2+index) h(t), h(0)=1, analytic in the signed index."""
    coeff = [1.0 + 0j]
    for n in range(1, order + 1):
        rhs = -energy * coeff[n - 1]
        if n >= 2:
            rhs += quadratic * coeff[n - 2]
        if n >= 3:
            rhs += coeff[n - 3]
        coeff.append(rhs / (4 * n * (n + index)))
    h = sum(c * t ** (2 * n) for n, c in enumerate(coeff))
    hp = sum(2 * n * coeff[n] * t ** (2 * n - 1) for n in range(1, len(coeff)))
    return complex(h), complex(hp)


class CanonicalConnection:
    def __init__(self, outer=8.0, order=24, rtol=2e-11, eta_step=0.02, b_step=0.02):
        self.outer = outer
        self.order = order
        self.rtol = rtol
        self.eta_step = eta_step
        self.b_step = b_step
        self.calls = 0

    @lru_cache(maxsize=32768)
    def log_wronskian(self, energy, quadratic, index):
        self.calls += 1
        match = 1.0
        start = 0.001
        y0 = frobenius_data(start, energy, quadratic, index)

        def regular_rhs(t, y):
            return [y[1], -(1 + 2 * index) / t * y[1]
                    + (t**4 + quadratic * t*t - energy) * y[0]]

        regular = solve_ivp(regular_rhs, (start, match), y0, method="DOP853",
                            rtol=self.rtol, atol=self.rtol * 1e-2)
        if not regular.success:
            raise RuntimeError(regular.message)
        h, hp = regular.y[:, -1]
        u = match ** (0.5 + index) * h
        up = match ** (0.5 + index) * (hp + (0.5 + index) * h / match)

        def inward_rhs(t, y):
            potential = t**4 + quadratic*t*t + (index*index - 0.25)/(t*t) - energy
            return [potential - y[0]*y[0], y[0]]

        y_outer = asymptotic_data(self.outer, energy, quadratic, index, self.order)
        inward = solve_ivp(inward_rhs, (self.outer, match), y_outer, method="DOP853",
                           rtol=self.rtol, atol=self.rtol * 1e-2)
        if not inward.success:
            raise RuntimeError(inward.message)
        riccati, log_g = inward.y[:, -1]
        return log_g + np.log(u * riccati - up)

    def multiplier(self, s, b=0.0, eta=0.0):
        """R on kappa=e^(-i*pi/3)*sqrt(s), using the exact rotated TQ relation."""
        energy = -s
        index = 3 * eta
        omega = np.exp(1j * np.pi / 3)
        denominator = self.log_wronskian(complex(energy), complex(b), complex(index))
        lower = self.log_wronskian(complex(omega**(-2) * energy),
                                   complex(omega**(-4) * b), complex(index))
        upper = self.log_wronskian(complex(omega**2 * energy),
                                   complex(omega**4 * b), complex(index))
        # j=-1 has upper-half-plane energy at E=-s and carries exp(-i*pi*eta).
        # W is unnormalized: rotated b-dependent zero-energy factors must stay.
        value = -(np.exp(-1j*np.pi*eta + lower - denominator)
                  + np.exp(1j*np.pi*eta + upper - denominator))
        if abs(value.imag) > 1e-7 * max(1.0, abs(value.real)):
            raise RuntimeError(f"Reality defect: {s=}, {b=}, {eta=}, {value=}")
        return float(value.real)

    def parameter_data(self, s):
        base = self.multiplier(s)
        b = self.b_step
        coarse_b = (self.multiplier(s, b=b) - self.multiplier(s, b=-b)) / (2*b)
        fine_b = (self.multiplier(s, b=b/2) - self.multiplier(s, b=-b/2)) / b
        db = (4*fine_b - coarse_b) / 3
        h = self.eta_step

        def eta_coefficient(step):
            return ((self.multiplier(s, eta=step) + self.multiplier(s, eta=-step))/2
                    - base) / (step*step)

        coarse_eta = eta_coefficient(h)
        fine_eta = eta_coefficient(h/2)
        deta2 = (4*fine_eta - coarse_eta) / 3
        return base, db, deta2, abs(fine_b - coarse_b), abs(fine_eta - coarse_eta)

    def moment_integrand(self, t):
        s = t*t
        base, db, deta2, err_b, err_eta = self.parameter_data(s)
        c0 = (8057/62914560)*s**5 - (2451437/9830400)*s*s
        c2 = -(8057/62914560)*s**6 + (40723/163840)*s**3 - 5905/1536
        momentum = (8057/5242880)*s**4 - (39113/38400)*s
        parts = np.array([4*s*c0*db, momentum*base, (4/9)*s*c2*deta2])
        return parts, np.array([err_b, err_eta]), (base, db, deta2)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--nodes", type=int, default=48)
    parser.add_argument("--lower", type=float, default=0.0)
    parser.add_argument("--cutoff", type=float, default=10.0)
    parser.add_argument("--outer", type=float, default=8.0)
    parser.add_argument("--order", type=int, default=24)
    parser.add_argument("--rtol", type=float, default=2e-11)
    parser.add_argument("--eta-step", type=float, default=0.02)
    parser.add_argument("--b-step", type=float, default=0.02)
    parser.add_argument("--sample", action="store_true")
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    started = time.monotonic()
    model = CanonicalConnection(args.outer, args.order, args.rtol, args.eta_step, args.b_step)
    result = {"configuration": {k: v for k, v in vars(args).items() if k != "output"}}
    if args.sample:
        rows = []
        for s in [0.0, 0.001, 0.1, 1.0, 4.0, 9.0, 25.0, 64.0]:
            data = model.parameter_data(s)
            rows.append({"s": s, "R": data[0], "d_b_R": data[1], "d_eta2_R": data[2],
                         "step_difference": list(data[3:])})
        result["sample"] = rows
        result["zero_momentum_F"] = -(4/9)*(-5905/1536)*rows[0]["d_eta2_R"]
        result["zero_momentum_exact"] = 5905*math.pi**2/3456
    else:
        roots, weights = roots_legendre(args.nodes)
        width = args.cutoff - args.lower
        if width <= 0:
            raise ValueError("cutoff must exceed lower endpoint")
        nodes = args.lower + (roots + 1)*width/2
        weights = weights*width/2
        parts = np.zeros(3)
        step_differences = np.zeros(2)
        classical = 0.0
        rows = []
        for t, weight in zip(nodes, weights):
            values, diagnostic, family = model.moment_integrand(float(t))
            parts += weight*values
            step_differences += weight*diagnostic
            classical -= weight*t*t*family[0]
            rows.append({"t": float(t), "integrand": float(sum(values)),
                         "part": list(map(float, values)),
                         "R": family[0], "d_b_R": family[1], "d_eta2_R": family[2]})
        result.update(moment=float(sum(parts)), part=list(map(float, parts)),
                      classical_moment=float(classical),
                      integrated_unweighted_step_difference=list(map(float, step_differences)),
                      quadrature=rows)
    result["wronskian_evaluations"] = model.calls
    result["elapsed_seconds"] = time.monotonic() - started
    if args.output:
        args.output.write_text(json.dumps(result, indent=2) + "\n")
    compact = {k: v for k, v in result.items() if k != "quadrature"}
    print(json.dumps(compact, indent=2))


if __name__ == "__main__":
    main()
