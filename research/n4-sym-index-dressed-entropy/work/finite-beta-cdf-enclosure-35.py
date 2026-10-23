# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy==2.5.4", "python-flint==0.9.0"]
# ///
"""Ball-arithmetic certificate for the represented polynomial CDF transport.

The saved decimal coefficients are exact rational reference data. This does
not assert that they solve the physical equilibrium equation.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import math
import sys
from pathlib import Path

import numpy as np
from flint import acb, arb, ctx

ctx.prec = 100
ctx.threads = 1
HERE = Path(__file__).parent


def upper(value):
    return math.nextafter(float(arb(value).upper()), math.inf)


def lower(value):
    return math.nextafter(float(arb(value).lower()), -math.inf)


def complex_center(value):
    return complex(float(value.real.mid()), float(value.imag.mid()))


def cball(center, radius):
    return acb(arb(center.real, radius), arb(center.imag, radius))


class Density:
    def __init__(self, size=48):
        data = json.loads((HERE / "finite-beta-one-cut-continuation-33.json").read_text(), parse_float=str)
        record = next(row for row in data["target_refinement"] if row["basis_size"] == size)
        self.a = [acb(arb(r), arb(i)) for r, i in record["coefficient"]]
        self.b = acb(arb(record["endpoint"][0]), arb(record["endpoint"][1]))
        self.af = np.array([complex(float(r), float(i)) for r, i in record["coefficient"]])
        self.bf = complex_center(self.b)
        self.size = size
        self.order = 40
        self.gcoef = []
        for n in range(self.order):
            moment = sum((a * ((2*j + 2)**(2*n + 2) - (2*j)**(2*n + 2))
                          for j, a in enumerate(self.a)), acb(0))
            self.gcoef.append(moment * (-1)**n / (2 * math.factorial(2*n + 3)))
        # A uniform, positive-term Taylor remainder on |t| <= 1/4.
        r = arb(1) / 4
        remainder = arb(0)
        n = self.order
        for j, a in enumerate(self.a):
            for degree in [2*j, 2*j+2]:
                if degree == 0:
                    continue
                z = degree * r
                ratio = z*z / ((2*n + 4)*(2*n + 5))
                assert ratio < 1
                remainder += a.abs_upper() * degree**2 * z**(2*n) / (
                    2 * math.factorial(2*n + 3) * (1-ratio)
                )
        self.g_remainder = remainder.upper()

    def mass_numerator(self, t):
        value = self.a[0] * (t/2 - (2*t).sin()/4)
        for j, a in enumerate(self.a[1:], 1):
            n = 2*j
            value += a*((n*t).sin()/n - ((n+2)*t).sin()/(n+2))/2
        return value

    def g(self, t):
        if t.abs_upper() <= arb(1)/4:
            value = acb(0)
            for c in reversed(self.gcoef):
                value = value*t*t+c
            return value + acb(arb(0, self.g_remainder), arb(0, self.g_remainder))
        return self.mass_numerator(t)/t**3

    def density(self, t):
        # sin(t) A(cos(t)) / t, analytic at t=0.
        return sum((a*(2*j+1)*((2*j+1)*t).sinc() for j, a in enumerate(self.a)), acb(0))

    @staticmethod
    def sinc_prime(z):
        if z.abs_upper() <= 2:
            value = acb(0)
            for n in range(32, 0, -1):
                value = value*z*z + arb((-1)**n*2*n)/math.factorial(2*n+1)
            return value*z+acb(arb(0, "1e-70"), arb(0, "1e-70"))
        return (z.cos()-z.sinc())/z

    def density_derivative(self, t):
        return sum((a*(2*j+1)**2*self.sinc_prime((2*j+1)*t)
                    for j, a in enumerate(self.a)), acb(0))

    def fq(self, q, phi):
        t = q*phi
        return q*q*t.sinc()*self.density(t)

    @staticmethod
    def gsc(phi):
        if phi.abs_upper() <= arb(1)/4:
            value = acb(0)
            for n in range(24, -1, -1):
                value = value*phi*phi + arb((-1)**n * 2**(2*n+2))/math.factorial(2*n+3)
            # On |phi|<=1/4, the first omitted term is below 1e-80.
            return value + acb(arb(0, "1e-80"), arb(0, "1e-80"))
        return (phi-(2*phi).sin()/2)/phi**3

    def f(self, q, phi):
        return q**3*self.g(q*phi)-self.gsc(phi)

    def mass_derivative(self, t, order):
        if order == 0:
            return self.mass_numerator(t)
        shift = (order-1)*arb.pi()/2
        return sum((a*((2*j)**(order-1)*((2*j)*t+shift).cos()
                      -(2*j+2)**(order-1)*((2*j+2)*t+shift).cos())/2
                    for j, a in enumerate(self.a)), acb(0))

    def mass_derivative_bound(self, t, order):
        height = t.imag.abs_upper()
        return sum((a.abs_upper()*((2*j)**(order-1)*((2*j)*height).cosh()
                                  +(2*j+2)**(order-1)*((2*j+2)*height).cosh())/2
                    for j, a in enumerate(self.a)), arb(0))

    @staticmethod
    def sc_derivative(phi, order):
        if order == 0:
            return phi-(2*phi).sin()/2
        return (1 if order == 1 else 0)-2**(order-1)*(2*phi+(order-1)*arb.pi()/2).cos()

    def f_fixed_q(self, q, phi):
        """Centered Taylor enclosure avoids interval cancellation of the CDFs."""
        if (q*phi).abs_upper() <= arb(1)/4 and phi.abs_upper() <= arb(1)/4:
            return self.f(q, phi)
        center = phi.mid()
        delta = phi-center
        order = 6
        value = acb(0)
        for n in range(order-1, -1, -1):
            coefficient = (q**n*self.mass_derivative(q*center, n)-self.sc_derivative(center, n))/math.factorial(n)
            value = value*delta+coefficient
        tail = (q.abs_upper()**order*self.mass_derivative_bound(q*phi, order)
                +2**(order-1)*(2*phi.imag.abs_upper()).cosh())
        tail *= delta.abs_upper()**order/math.factorial(order)
        value += acb(arb(0, tail.upper()), arb(0, tail.upper()))
        return value/phi**3

    def approximate_q(self, phi):
        phi = np.asarray(phi, complex)
        q = np.ones_like(phi)
        target = phi-0.5*np.sin(2*phi)
        for _ in range(30):
            t = phi*q
            value = self.af[0]*(t/2-np.sin(2*t)/4)
            density = np.zeros_like(t)
            for j, a in enumerate(self.af):
                if j:
                    n = 2*j
                    value += a*(np.sin(n*t)/n-np.sin((n+2)*t)/(n+2))/2
                density += a*np.sin((2*j+1)*t)
            slope = np.sin(t)*density*phi
            change = (value-target)/slope
            q -= change
            if np.max(abs(change)) < 1e-12:
                break
        return q

    def validate_patch(self, phi, qcenter, radius, density_error=arb(0), endpoint_error=arb(0)):
        q0 = acb(qcenter.real, qcenter.imag)
        inverse = (1/self.fq(q0, phi.mid())).mid()
        residual = (inverse*self.f_fixed_q(q0, phi)).abs_upper()
        contraction = (1-inverse*self.fq(cball(qcenter, radius), phi)).abs_upper()
        uniqueness = (1-inverse*self.fq(cball(qcenter, 2*radius), phi)).abs_upper()
        valid = bool(residual + contraction*radius < radius and uniqueness < 1)
        posterior = residual/(1-contraction) if contraction < 1 else arb("inf")
        root = cball(qcenter, posterior.upper()) if posterior.is_finite() else cball(qcenter, radius)
        theta = root*phi
        derivative = 2*self.b*phi.sinc()/(root*self.density(theta))
        full_theta = cball(qcenter, radius)*phi
        perturbation_coefficient = inverse.abs_upper()*cball(qcenter, radius).abs_upper()**3*full_theta.imag.abs_upper().cosh()**2/3
        epsilon = density_error
        qb = cball(qcenter, radius)
        cosh = full_theta.imag.abs_upper().cosh()
        pert_l = contraction+inverse.abs_upper()*qb.abs_upper()**2*cosh**2*epsilon
        pert_e = residual+perturbation_coefficient*epsilon
        pert_valid = bool(pert_l < 1 and pert_e+pert_l*radius < radius and full_theta.imag.abs_upper().exp() < arb("1.2"))
        pert_post = pert_e/(1-pert_l)
        dq = perturbation_coefficient*epsilon/(1-pert_l)
        transport_error = (self.b.abs_upper()*phi.abs_upper()*dq+endpoint_error)*cosh
        denref = (root*self.density(theta)).abs_lower()
        t_abs = self.density(full_theta).abs_upper()
        t_prime = self.density_derivative(full_theta).abs_upper()
        den_error = dq*(t_abs+cosh*epsilon)+root.abs_upper()*(t_prime*phi.abs_upper()*dq+cosh*epsilon)
        dennew = denref-den_error
        derivative_error = 2*phi.sinc().abs_upper()*(endpoint_error/dennew+self.b.abs_upper()*den_error/(denref*dennew)) if dennew > 0 else arb("inf")
        return {
            "valid": valid,
            "residual": upper(residual),
            "contraction": upper(contraction),
            "uniqueness_contraction": upper(uniqueness),
            "posterior_radius": upper(posterior),
            "transport_derivative_real_lower": lower(derivative.real),
            "transport_derivative_absolute_upper": upper(derivative.abs_upper()),
            "density_domain_radius_upper": upper(theta.imag.abs_upper().exp()),
            "newton_density_domain_radius_upper": upper(full_theta.imag.abs_upper().exp()),
            "density_perturbation_q_lipschitz_upper": upper(perturbation_coefficient/(1-contraction)),
            "perturbation_valid": pert_valid,
            "perturbed_posterior_radius": upper(pert_post),
            "perturbed_contraction": upper(pert_l),
            "transport_sup_difference": upper(transport_error),
            "transport_derivative_sup_difference": upper(derivative_error),
        }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--ellipse", default="1.075")
    parser.add_argument("--real-grid", type=int, default=160)
    parser.add_argument("--imag-grid", type=int, default=16)
    parser.add_argument("--radius", default=".01")
    parser.add_argument("--density-error", default="0.0001")
    parser.add_argument("--endpoint-error", default="0.0001")
    parser.add_argument("--probe", action="store_true")
    args = parser.parse_args()
    density = Density()
    height = arb(args.ellipse).log()
    step_real = arb.pi()/(2*args.real_grid)
    step_imag = 2*height/args.imag_grid
    tc = np.array([float((j+arb(1)/2)*step_real) for j in range(args.real_grid)])
    sc = np.array([float(-height+(j+arb(1)/2)*step_imag) for j in range(args.imag_grid)])
    centers = tc[:, None]+1j*sc[None, :]
    approximate = density.approximate_q(centers)
    radius = arb(args.radius)
    indices = list(np.ndindex(centers.shape))
    if args.probe:
        indices = [(j, k) for j in [0, 1, 5, 15, 40, 80, 120, args.real_grid-1]
                   for k in [0, args.imag_grid//2, args.imag_grid-1]
                   if j < args.real_grid]
    worst = {"residual": 0.0, "contraction": 0.0, "uniqueness_contraction": 0.0,
             "posterior_radius": 0.0, "transport_derivative_absolute_upper": 0.0,
             "density_domain_radius_upper": 0.0, "newton_density_domain_radius_upper": 0.0,
             "density_perturbation_q_lipschitz_upper": 0.0,
             "perturbed_posterior_radius": 0.0, "perturbed_contraction": 0.0,
             "transport_sup_difference": 0.0, "transport_derivative_sup_difference": 0.0}
    derivative_lower = math.inf
    failures = []
    for j, k in indices:
        t = (j+arb(1)/2)*step_real+arb(0, step_real*arb("0.51"))
        s = -height+(k+arb(1)/2)*step_imag+arb(0, step_imag*arb("0.51"))
        row = density.validate_patch(acb(t, s), approximate[j, k], radius,
                                     arb(args.density_error), arb(args.endpoint_error))
        for key in worst:
            worst[key] = max(worst[key], row[key])
        derivative_lower = min(derivative_lower, row["transport_derivative_real_lower"])
        if not row["valid"] or not row["perturbation_valid"]:
            failures.append({"index": [j, k], **row})
        if args.probe:
            print(json.dumps({"index": [j, k], **row}), flush=True)
    separation = max(np.max(abs(np.diff(approximate, axis=0))), np.max(abs(np.diff(approximate, axis=1))))
    central_normalization = bool(density.a[0] == 2)
    for k in [args.imag_grid//2-1, args.imag_grid//2]:
        qcentral = approximate[-1, k]
        central_normalization = central_normalization and bool((acb(qcentral.real, qcentral.imag)-1).abs_upper() < 2*radius)
    glue = True
    adjacency_bound = arb(0)
    for j, k in np.ndindex(centers.shape):
        for dj, dk in [(0, 1), (1, -1), (1, 0), (1, 1)]:
            jj, kk = j+dj, k+dk
            if jj < args.real_grid and 0 <= kk < args.imag_grid:
                left, right = approximate[j, k], approximate[jj, kk]
                distance = (acb(left.real, left.imag)-acb(right.real, right.imag)).abs_upper()
                glue = glue and bool(distance < radius)
                adjacency_bound = arb(max(upper(adjacency_bound), upper(distance)))
    result = {
        "reference": "Exact decimal rational basis48 density and endpoint from batch33 target_refinement.",
        "ellipse": args.ellipse,
        "grid": [args.real_grid, args.imag_grid],
        "newton_radius": args.radius,
        "density_sup_error_on_E1.2": args.density_error,
        "endpoint_error": args.endpoint_error,
        "patches_checked": len(indices),
        "complete_cover": not args.probe,
        "failure_count": len(failures),
        "worst": worst,
        "transport_derivative_real_lower": derivative_lower,
        "adjacent_root_disks_glue_verified": glue,
        "central_root_normalization_verified": central_normalization,
        "perturbed_root_disks_glue_verified": bool(adjacency_bound+arb(worst["perturbed_posterior_radius"]) < radius),
        "adjacent_center_distance_verified_upper": upper(adjacency_bound),
        "adjacent_center_distance_float": float(separation),
        "g_taylor_remainder": str(density.g_remainder),
        "failures": failures[:30],
    }
    print(json.dumps(result), flush=True)
    if not args.probe:
        result["source_sha256"] = hashlib.sha256((HERE / "finite-beta-one-cut-continuation-33.json").read_bytes()).hexdigest()
        result["centers"] = [[[float(z.real), float(z.imag)] for z in row] for row in approximate]
        (HERE / "finite-beta-cdf-enclosure-35.json").write_text(json.dumps(result, indent=2)+"\n")


if __name__ == "__main__":
    main()
