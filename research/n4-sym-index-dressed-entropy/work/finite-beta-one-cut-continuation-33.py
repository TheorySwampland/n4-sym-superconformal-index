# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy==2.5.4", "scipy==1.18.1"]
# ///
"""Exact-kernel one-cut continuation from a large real source.

Floating-point branch diagnostics; not a contour participation certificate.
Only product factors, not physical Fourier modes, are truncated.
"""

import argparse
import json
import sys
from functools import cache
from pathlib import Path

sys.dont_write_bytecode = True

import numpy as np
from scipy.optimize import root

import finite_beta_scalar_critical_curve as scalar

HERE = Path(__file__).parent
BETA, ALPHA, ZETA, P = scalar.BETA, scalar.ALPHA, scalar.ZETA, scalar.P


def pair(z):
    return [float(np.real(z)), float(np.imag(z))]


def coefficient(mode, delta=0.0):
    q = ZETA * np.exp(-delta)
    v = P * ZETA**2 * np.exp(delta / 2)
    return (1-q**mode)*(v**mode-P**mode)*(2-v**mode-P**mode)/((1-P**mode)**2*mode)


@cache
def quadrature(size, count):
    angles = np.arange(1, count+1)*np.pi/(count+1)
    nodes = np.cos(angles)
    weights = np.sin(angles)**2/(count+1)
    basis = np.sin((2*np.arange(size)[:, None]+1)*angles)/np.sin(angles)
    return nodes, weights, basis


def stieltjes_power(z, degrees):
    r = np.sqrt(z*z-1)
    v = z-r
    v = np.where(abs(v) <= 1, v, z+r)
    return v[:, None]**degrees[None, :]


class Kernel:
    def __init__(self, delta=0.0, bath=1.0, product_cutoff=64):
        self.delta = float(delta)
        self.bath = float(bath)
        self.cutoff = int(product_cutoff)
        self.q = ZETA*np.exp(-delta)
        self.v = P*ZETA**2*np.exp(delta/2)
        self.head = coefficient(1, delta)
        self.base = np.array([self.v, P, P**2, self.v**2,
                              self.q*self.v, self.q*P, self.q*P**2])
        self.mult = np.array([2., -2., 2., -1., -2., 2., -1.])
        k = np.arange(self.cutoff+1)
        self.ak = (self.base[:, None]*P**k).ravel()
        self.ck = (self.mult[:, None]*(k+1)).ravel()

    def product_derivative(self, z):
        shape = np.shape(z)
        flat = np.asarray(z, complex).ravel()
        result = np.empty_like(flat)
        for start in range(0, len(flat), 1024):
            sl = slice(start, start+1024)
            v = self.ak[:, None]*np.exp(flat[sl])[None, :]
            result[sl] = self.ck@(v/(1-v))
        return result.reshape(shape)

    def product_tail(self, span):
        r, k = abs(P), self.cutoff+1
        rho = max(abs(self.base))*np.exp(span)
        weighted = r**k*((k+1)-k*r)/(1-r)**2
        return float(2*np.sum(abs(self.mult))*rho*weighted/(1-rho*r**k)**2)

    def force_matrix(self, b, x, size, count):
        y, weights, basis = quadrature(size, count)
        d = b*(x[:, None]-y[None, :])
        degree = 2*np.arange(size)+1
        alpha = ALPHA+1j*self.delta
        remainder = scalar.regular_cot(d)
        remainder -= .5/np.tan((d+alpha)/2)+.5/np.tan((d-alpha)/2)
        result = np.asarray((2/b)*np.cos(np.arccos(x[:, None])*degree), complex)
        # Exact Cauchy transform of both nearest scalar poles.
        for pole in [-alpha, alpha]:
            remainder += 1/(d-pole)
            result -= stieltjes_power(x-pole/b, degree)/b
        result += remainder@(basis*weights).T
        if not self.bath:
            return result
        extra = 1j*(self.product_derivative(1j*d)-self.product_derivative(-1j*d))
        extra += 2*self.head*np.sin(d)
        exact = np.zeros_like(result)
        step = np.pi/5-1j*BETA
        # These vector-zero poles have residue two, independently of delta.
        for n in [-2, -1, 1, 2]:
            pole = n*step
            extra -= 2/(d-pole)
            exact += (2/b)*stieltjes_power(x-pole/b, degree)
        return result+self.bath*(extra@(basis*weights).T+exact)

    def state(self, b, size=32, count=None):
        count = 8*size if count is None else count
        x = np.cos((np.arange(size)+.5)*np.pi/(2*size))
        force = self.force_matrix(b, x, size, count)
        linear = np.column_stack((-force[:, 1:], 2*np.sin(b*x)))
        solution = np.linalg.solve(linear, 2*force[:, 0])
        density = np.r_[2+0j, solution[:-1]]
        return solution[-1], density, float(np.linalg.cond(linear))

    def endpoint(self, g, guess, size=32):
        def fun(v):
            difference = self.state(complex(*v), size)[0]-g
            return [difference.real, difference.imag]
        answer = root(fun, [guess.real, guess.imag], tol=1e-10)
        b = complex(*answer.x)
        value, density, condition = self.state(b, size)
        return b, density, condition, float(abs(value-g)), bool(answer.success)

    def residual(self, b, g, density):
        x = np.cos((np.arange(151)+.237)*np.pi/(2*151))
        value = self.force_matrix(b, x, len(density), 16*len(density))@density
        target = 2*g*np.sin(b*x)
        return float(max(abs(value-target))/max(1., max(abs(target))))

    def divisor(self):
        grouped = {}
        for k in range(5):
            for base, mult in zip(self.base, self.mult):
                z = base*P**k
                pole = complex(-np.angle(z), np.log(abs(z)))
                key = (round(pole.real, 12), round(pole.imag, 12))
                grouped[key] = grouped.get(key, 0.)+mult*(k+1)
        out = []
        for key, mult in grouped.items():
            if abs(mult) < 1e-8:
                continue
            z = complex(*key)
            out.append((z, "pole" if mult > 0 else "zero", mult))
        return out


def diagnose(kernel, g, b, density, condition, residual, label):
    size = len(density)
    dg = (kernel.state(b+1e-5, size)[0]-kernel.state(b-1e-5, size)[0])/2e-5
    edge = np.dot(density, 2*np.arange(size)+1)
    moment = scalar.first_moment(b, density)
    data = {
        "label": label, "g": pair(g), "endpoint": pair(b),
        "basis_size": size, "linear_condition": condition,
        "endpoint_equation_residual": residual,
        "independent_force_residual": kernel.residual(b, g, density),
        "dg_db": pair(dg), "edge_density_factor": pair(edge),
        "first_moment": pair(moment),
        "outer_stationarity_residual": pair(g-kernel.head*moment),
        "coefficient": [pair(z) for z in density],
    }
    try:
        curve, geometry = scalar.critical_curve(b, density, count=161)
        difference = curve[:, None]-curve[None, :]
        qpole = ALPHA+1j*kernel.delta
        geometry["sampled_scalar_pole_distance"] = float(np.min(abs(difference-qpole)))
        div = []
        if kernel.bath:
            for z, kind, order in kernel.divisor():
                distance = float(np.min(abs(difference-z)))
                div.append({"divisor": pair(z), "type": kind,
                            "net_product_multiplicity": order, "sampled_distance": distance})
            div.sort(key=lambda item: item["sampled_distance"])
        data["positive_mass_curve"] = geometry
        data["nearest_product_divisor"] = div[:6]
        data["imaginary_span"] = float(np.ptp(curve.imag))
        data["product_force_tail_bound"] = kernel.product_tail(float(np.ptp(curve.imag)))
        data["curve"] = [pair(z) for z in curve]
    except Exception as error:
        data["mass_curve_failure"] = str(error)
    return data


def scalar_boundary():
    kernel = Kernel(bath=0)
    rows = []
    for gap in [0.1, .03, .01, .003, .001, .0003, .0001, .00003, .00001, 0.0]:
        b = ALPHA/2-gap
        resolution = []
        for size in [32, 64, 96, 128]:
            g, density, condition = kernel.state(b, size)
            derivative = None
            if gap > 1e-5:
                h = min(1e-5, gap/5)
                derivative = (kernel.state(b+h, size)[0]-kernel.state(b-h, size)[0])/(2*h)
            item = {
                "basis_size": size, "g": pair(g),
                "edge_density_factor": pair(np.dot(density, 2*np.arange(size)+1)),
                "linear_condition": condition,
                "independent_force_residual": kernel.residual(b, g, density),
                "dg_db": None if derivative is None else pair(derivative),
                "last_four_coefficients": [pair(z) for z in density[-4:]],
            }
            resolution.append(item)
            if size >= 64 and item["independent_force_residual"] < 1e-10:
                break
        row = {"endpoint": b, "distance_to_scalar_endpoint_collision": 2*gap,
               "resolution": resolution}
        rows.append(row)
        print(json.dumps(row), flush=True)
    return {"status": "Floating-point scalar real-branch endpoint limit, not an interval certificate.",
            "rows": rows}


def continuation():
    target = coefficient(1)-.25
    g0 = 50+0j
    scalar_kernel = Kernel(bath=0)
    b, density, condition, error, _ = scalar_kernel.endpoint(g0, np.sqrt(2/g0), 24)
    stages = []
    stages.append(diagnose(scalar_kernel, g0, b, density, condition, error, "scalar start"))
    for bath in [.2, .4, .6, .8, 1.]:
        kernel = Kernel(bath=bath)
        b, density, condition, error, _ = kernel.endpoint(g0, b, 24)
        row = diagnose(kernel, g0, b, density, condition, error, f"bath={bath}")
        stages.append(row)
        print(json.dumps({k:v for k,v in row.items() if k not in ["curve","coefficient"]}), flush=True)
    kernel = Kernel()
    # A specified logarithmic path from the large real source to c1-1/4.
    for t in np.linspace(0, 1, 25)[1:]:
        g = g0*np.exp(t*np.log(target/g0))
        b, density, condition, error, _ = kernel.endpoint(g, b, 24)
        row = diagnose(kernel, g, b, density, condition, error, f"source t={t:.8f}")
        row["path_parameter"] = float(t)
        stages.append(row)
        print(json.dumps({k:v for k,v in row.items() if k not in ["curve","coefficient"]}), flush=True)
        if error > 1e-7 or row["independent_force_residual"] > 1e-6 or "mass_curve_failure" in row:
            return {"status":"Continuation interrupted by a numerical diagnostic.",
                    "target":pair(target), "stages":stages}
    refinement = []
    for size in [32, 48, 64]:
        b, density, condition, error, _ = kernel.endpoint(target, b, size)
        row = diagnose(kernel, target, b, density, condition, error, f"target size={size}")
        refinement.append(row)
        print(json.dumps({k:v for k,v in row.items() if k not in ["curve","coefficient"]}), flush=True)
    collar = []
    for n in [10, 20, 50, 100]:
        regulated = Kernel(delta=BETA/n**2)
        bn, dn, cn, en, _ = regulated.endpoint(target, b, 32)
        row = diagnose(regulated, target, bn, dn, cn, en, f"collar N={n}")
        row["rank"] = n
        row["delta"] = BETA/n**2
        collar.append(row)
        print(json.dumps({k:v for k,v in row.items() if k not in ["curve","coefficient"]}), flush=True)
    return {"status":"Floating-point continuation, not interval validated or a unitary-cycle theorem.",
            "target":pair(target), "path":"g(t)=50 exp[t Log((c1-1/4)/50)] after bath coupling0→1 atg50",
            "product_cutoff":64, "stages":stages, "target_refinement":refinement,
            "original_collar":collar}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("mode", choices=["scalar", "continue"])
    args = parser.parse_args()
    result = scalar_boundary() if args.mode == "scalar" else continuation()
    name = "finite-beta-scalar-endpoint-boundary-33.json" if args.mode == "scalar" else "finite-beta-one-cut-continuation-33.json"
    destination = HERE/name
    destination.write_text(json.dumps(result, indent=2)+"\n")
    print(json.dumps({"saved": destination.name}), flush=True)


if __name__ == "__main__":
    main()
