# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy==2.5.4", "python-flint==0.9.0"]
# ///
"""Certified kernel geometry and analytic bounds after represented transport."""

from __future__ import annotations

import argparse
from decimal import Decimal
from functools import cache
import hashlib
import importlib.util
import json
import math
import time
from pathlib import Path

import numpy as np
from flint import acb, arb, arb_mat, ctx

HERE = Path(__file__).parent
spec = importlib.util.spec_from_file_location("cdf35", HERE / "finite-beta-cdf-enclosure-35.py")
cdf = importlib.util.module_from_spec(spec)
spec.loader.exec_module(cdf)
ctx.prec = 110
ctx.threads = 1


class Transport:
    def __init__(self):
        self.density = cdf.Density()
        self.certificate = json.loads((HERE / "finite-beta-cdf-enclosure-35.json").read_text())
        c = self.certificate
        assert c["complete_cover"] and c["failure_count"] == 0
        assert c["adjacent_root_disks_glue_verified"]
        assert c["ellipse"] == "1.075" and Decimal(c["newton_radius"]) == Decimal(".01")
        assert c["central_root_normalization_verified"]
        assert c["source_sha256"] == hashlib.sha256((HERE / "finite-beta-one-cut-continuation-33.json").read_bytes()).hexdigest()
        assert c["transport_derivative_real_lower"] > 0.4368
        assert c["worst"]["transport_derivative_absolute_upper"] < 2.171
        self.height = arb("1.075").log()
        self.lower_derivative = arb("0.4368")
        self.upper_derivative = arb("2.171")
        self.derivative_point = {}

    @cache
    def point(self, numerator, denominator, sign_height):
        phi = acb(arb.pi()*numerator/denominator, sign_height*self.height)
        guess = self.density.approximate_q(cdf.complex_center(phi))
        q = acb(float(guess.real), float(guess.imag))
        for _ in range(5):
            q = (q-self.density.f(q, phi)/self.density.fq(q, phi)).mid()
        radius = arb("1e-22")
        qb = q+acb(arb(0, radius), arb(0, radius))
        inverse = (1/self.density.fq(q, phi.mid())).mid()
        residual = (inverse*self.density.f_fixed_q(q, phi)).abs_upper()
        contraction = (1-inverse*self.density.fq(qb, phi)).abs_upper()
        assert residual+contraction*radius < radius
        # Identify the root with the already certified global branch.
        ni, nj = self.certificate["grid"]
        i = min(ni-1, max(0, int(2*ni*numerator/denominator)))
        j = nj-1 if sign_height > 0 else (0 if sign_height < 0 else nj//2)
        qc = self.certificate["centers"][i][j]
        assert (q-acb(qc[0], qc[1])).abs_upper()+radius < arb("0.02")
        chi = self.density.b*(qb*phi).cos()
        self.derivative_point[numerator, denominator, sign_height] = 2*self.density.b*phi.sinc()/(qb*self.density.density(qb*phi))
        return phi.cos(), chi

    @cache
    def arc(self, level, index, sign_height, sign_space=1):
        # An arc has theta in [index*pi/(2n),(index+1)*pi/(2n)].
        n = 2**level
        z, chi = self.point(2*index+1, 4*n, sign_height)
        radius_z = self.height.cosh()*arb.pi()/(4*n)
        radius_chi = self.upper_derivative*radius_z
        z = z+acb(arb(0, radius_z), arb(0, radius_z))
        chi = chi+acb(arb(0, radius_chi), arb(0, radius_chi))
        return sign_space*z, sign_space*chi


class Kernel:
    def __init__(self, tail_modes=112):
        self.pi = arb.pi()
        self.beta = self.pi/arb(15).sqrt()
        self.alpha = 2*self.pi/5
        self.zeta = acb(0, self.alpha).exp()
        self.p = acb(-self.beta, -self.pi/5).exp()
        self.zeros = [acb((1-2*r)*self.pi/5, -self.beta) for r in range(4)]
        self.factors = [self.p*self.zeta**r for r in range(4)]
        self.weights = [2, -2, -2, 2]
        self.tail_modes = tail_modes
        self.head = (1-self.zeta)*(1-(1-self.p*self.zeta**2)**2/(1-self.p)**2)
        self.coefficient = []
        for m in range(1, tail_modes+1):
            w = self.zeta**(m % 5)
            r = self.p**m
            c = (1-w)*r*r*(4*w*w-3-w**4+2*r*(1-w*w))/(m*(1-r)**2)
            self.coefficient.append(2*c-(2*self.head if m == 1 else 0))
        self.sinc_constant = [(z/2).sinc().log(analytic=True) for z in self.zeros]
        self.log_constant = [(1-a).log(analytic=True) for a in self.factors]

    def fourier_tail(self, span):
        p = self.p.abs_upper()
        q = p*p*arb(span).exp()
        assert q < 1
        constant = 2*(8+4*p)/(1-p)**2
        m = self.tail_modes
        return 2*constant*q**(m+1)/((m+1)*(1-q))

    @staticmethod
    def log_sinc(z):
        return acb(z).sinc().log(analytic=True)

    def value(self, d):
        # The separate geometry certificate justifies these logarithms on the
        # full biellipse. Ball boxes touching a cut return non-finite values.
        a = self.alpha
        value = 2*self.log_sinc(d/2)
        value -= (1-d/a).log(analytic=True)+(1+d/a).log(analytic=True)
        value -= self.log_sinc((a+d)/2)+self.log_sinc((a-d)/2)-2*self.log_sinc(a/2)
        for zero, weight, sc, lc in zip(self.zeros, self.weights, self.sinc_constant, self.log_constant):
            pair = (1-d/zero).log(analytic=True)+(1+d/zero).log(analytic=True)
            pair += self.log_sinc((d-zero)/2)+self.log_sinc((d+zero)/2)-2*sc+2*lc
            value += weight*pair
        for m, coefficient in enumerate(self.coefficient, 1):
            if m % 5:
                value += coefficient*(m*d).cos()
        return value

    def derivative(self, d):
        sinhalf = (d/2).sin()
        scalar_denominator = 1-sinhalf*sinhalf/(self.alpha/2).sin()**2
        value = cdf.Density.sinc_prime(d/2)/(d/2).sinc()
        value += d.sin()/(2*(self.alpha/2).sin()**2*scalar_denominator)
        cosine, sine = d.cos(), d.sin()
        for a, weight in zip(self.factors, self.weights):
            value += weight*2*a*sine/(1-2*a*cosine+a*a)
        for m, coefficient in enumerate(self.coefficient, 1):
            if m % 5:
                value -= m*coefficient*(m*d).sin()
        return value

    def derivative_tail(self, span):
        p = self.p.abs_upper()
        q = p*p*arb(span).exp()
        constant = 2*(8+4*p)/(1-p)**2
        return 2*constant*q**(self.tail_modes+1)/(1-q)

    def real_value(self, d):
        cosine = d.cos()
        value = 2*abs((d/2).sinc()).log()
        value -= abs(1-(d/2).sin()**2/(self.alpha/2).sin()**2).log()
        for a, weight in zip(self.factors, self.weights):
            value += weight*abs(1-2*a*cosine+a*a).log()
        previous, current = acb(1), cosine
        for m, coefficient in enumerate(self.coefficient, 1):
            if m % 5:
                value += (coefficient*current).real
            previous, current = current, 2*cosine*current-previous
        return value


def geometry(transport, level):
    kernel = Kernel()
    arcs = [(level, j, sign, 1) for sign in [-1, 1] for j in range(2**level)]
    boxes = [transport.arc(*arc)[1] for arc in arcs]
    points = np.array([cdf.complex_center(z) for z in boxes])
    angles = np.linspace(0, 2*np.pi, 8192, endpoint=False)
    normal_grid = np.exp(-1j*angles)
    result = []
    divisors = [("scalar", acb(kernel.alpha)), *[(f"first_product_{r}", z) for r, z in enumerate(kernel.zeros)]]
    for name, divisor in divisors:
        target = cdf.complex_center(divisor)/2
        objective = (normal_grid*target).real-np.max(abs((normal_grid[:, None]*points[None, :]).real), axis=1)
        chosen = int(np.argmax(objective))
        angle = arb(float(angles[chosen]))
        normal = acb(0, -angle).exp()
        projection = (normal*divisor/2).real
        margins = [projection-(normal*z).real.abs_upper() for z in boxes]
        passed = all(margin > 0 for margin in margins)
        result.append({"divisor": name, "normal_angle_exact_float": float(angles[chosen]),
                       "separation_verified": passed,
                       "half_difference_separation_lower": min(cdf.lower(v) for v in margins)})
    imag_upper = max(cdf.upper(z.imag.abs_upper()) for z in boxes)
    real_upper = max(cdf.upper(z.real.abs_upper()) for z in boxes)
    return {"ellipse": "1.075", "half_arc_count_per_sign": 2**level,
            "separation": result, "image_imaginary_absolute_upper": imag_upper,
            "image_real_absolute_upper": real_upper,
            "higher_product_ratio_upper": cdf.upper(kernel.p.abs_upper()**2*arb(2*imag_upper).exp()),
            "all_divisors_separated": all(row["separation_verified"] for row in result)}


def analytic_bound(transport, geometry_record, max_level=13):
    assert geometry_record["all_divisors_separated"]
    buffer = arb("0.00017")
    assert arb(min(row["half_difference_separation_lower"] for row in geometry_record["separation"])) > buffer
    kernel = Kernel()
    span = 2*(arb(geometry_record["image_imaginary_absolute_upper"])+buffer)
    tail = kernel.fourier_tail(span)
    dtail = kernel.derivative_tail(span)
    # This covers reference transports and any transport in the certified
    # perturbation ball ||delta chi|| <= 0.00017, ||delta chi'|| <= 0.00045.
    derivative_lower = arb("0.4368")-arb("0.00045")
    derivative_upper = arb("2.171")+arb("0.00045")
    log_radial = max(cdf.upper(-derivative_lower.log()), cdf.upper(derivative_upper.log()))
    log_angle = (derivative_lower/derivative_upper).acos()
    divided_log_bound = 2*(arb(log_radial)**2+log_angle**2).sqrt()
    assert divided_log_bound < arb("3.25")
    bound_target = arb("6.75")
    derivative_target = arb("200")
    start = time.monotonic()
    stack = [(3, i, 3, j, h, s) for i in range(8) for j in range(8)
             for h in [-1, 1] for s in [-1, 1]]
    accepted = evaluations = 0
    largest = 3
    max_bound = max_derivative = 0.0
    failures = []

    def buffered_arc(level, index, height, sign):
        _, chi = transport.arc(level, index, height, sign)
        return chi+acb(arb(0, buffer), arb(0, buffer))

    while stack:
        l1, i, l2, j, h2, s2 = stack.pop()
        z = buffered_arc(l1, i, 1, 1)
        w = buffered_arc(l2, j, h2, s2)
        zs = buffered_arc(l1, i, -1, 1).conjugate()
        ws = buffered_arc(l2, j, -h2, s2).conjugate()
        difference, reflected_difference = z-w, zs-ws
        value = (kernel.value(difference)+kernel.value(reflected_difference.conjugate()).conjugate())/2
        derivative = kernel.derivative(difference)
        reflected_derivative = kernel.derivative(reflected_difference.conjugate())
        evaluations += 1
        finite = value.is_finite() and derivative.is_finite() and reflected_derivative.is_finite()
        bound = value.abs_upper()+tail if finite else arb("inf")
        dbound = arb(max(cdf.upper(derivative.abs_upper()+dtail), cdf.upper(reflected_derivative.abs_upper()+dtail))) if finite else arb("inf")
        if bound < bound_target and dbound < derivative_target:
            accepted += 1
            max_bound = max(max_bound, cdf.upper(bound))
            max_derivative = max(max_derivative, cdf.upper(dbound))
        elif min(l1, l2) >= max_level:
            failures.append({"cell": [l1, i, l2, j, h2, s2],
                             "kernel_bound": cdf.upper(bound), "derivative_bound": cdf.upper(dbound)})
            break
        elif l1 <= l2:
            stack.extend([(l1+1, 2*i+a, l2, j, h2, s2) for a in [0, 1]])
            largest = max(largest, l1+1)
        else:
            stack.extend([(l1, i, l2+1, 2*j+a, h2, s2) for a in [0, 1]])
            largest = max(largest, l2+1)
        if evaluations % 2000 == 0:
            print(json.dumps({"progress": "analytic boundary enclosure", "evaluations": evaluations,
                              "accepted": accepted, "pending": len(stack), "largest_level": largest,
                              "elapsed_seconds": round(time.monotonic()-start, 2)}), flush=True)
    return {
        "complete_boundary_cover": not failures and not stack,
        "transport_sup_buffer": "0.00017", "transport_derivative_sup_buffer": "0.00045",
        "divided_log_bound_upper": cdf.upper(divided_log_bound),
        "regular_pair_bound_upper": max_bound, "complete_real_kernel_bound_upper": max_bound+cdf.upper(divided_log_bound),
        "pair_derivative_bound_upper": max_derivative,
        "fourier_product_tail_upper": cdf.upper(tail), "derivative_tail_upper": cdf.upper(dtail),
        "accepted_cells": accepted, "evaluations": evaluations, "largest_level": largest,
        "failures": failures, "elapsed_seconds": round(time.monotonic()-start, 2),
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--level", type=int, default=8)
    parser.add_argument("--bound", action="store_true")
    args = parser.parse_args()
    transport = Transport()
    result = geometry(transport, args.level)
    print(json.dumps(result), flush=True)
    if args.bound:
        result["analytic_bound"] = analytic_bound(transport, result)
        print(json.dumps(result["analytic_bound"]), flush=True)
    (HERE / "finite-beta-kernel-enclosure-35.json").write_text(json.dumps(result, indent=2)+"\n")


if __name__ == "__main__":
    main()
