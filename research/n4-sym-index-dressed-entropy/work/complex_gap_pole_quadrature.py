"""Pole-subtracted quadrature for the mass-normalized complex gap operator.

The double poles nearest the straight integration arc are integrated analytically
in the inner variable. The remaining analytic kernel is retained through a
uniformly convergent Hurwitz-zeta series, rather than dropped.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path

import numpy as np
from scipy.linalg import solve
from scipy.optimize import root
from scipy.special import roots_legendre, zeta

from complex_gap_fredholm import GapEquation


def pair(value: complex) -> list[float]:
    return [float(value.real), float(value.imag)]


class PoleGapEquation:
    def __init__(self, modes: int, order: int = 32, panel_scale: float = 3.0,
                 subtractions: int = 0, tail_terms: int = 64):
        self.degree = 2 * np.arange(modes)
        self.order = order
        self.panel_scale = panel_scale
        self.subtractions = subtractions
        self.tail_terms = tail_terms
        self.gauss_node, self.gauss_weight = roots_legendre(order)
        self.last_diagnostic = {}

    def nodes(self, a: complex, count: int) -> tuple[np.ndarray, np.ndarray]:
        # Integrate in theta, which removes the endpoint square root.
        # Keep a base oscillatory resolution plus geometric refinement around
        # every shifted branch endpoint x = +/-1 +/- 2im/a.
        panels = max(8, int(np.ceil(4 * len(self.degree) / self.order * self.panel_scale)))
        point = list(np.linspace(0, np.pi, panels + 1))
        for m in range(1, count + 1):
            shift = 2j * m / a
            for sign in [-1, 1]:
                for endpoint in [-1, 1]:
                    location = sign * shift + endpoint
                    if -1 < location.real < 1:
                        center = np.arccos(location.real)
                        width = max(1e-9, abs(location.imag) / np.sqrt(1-location.real**2))
                        for scale in [0, 0.5, 1, 2, 4, 8, 16, 32, 64]:
                            for direction in [-1, 1]:
                                item = center + direction * scale * width
                                if 0 < item < np.pi:
                                    point.append(item)
        point = np.unique(point)
        lo, hi = point[:-1], point[1:]
        theta = ((hi-lo)[:, None] * self.gauss_node[None, :]
                 + (hi+lo)[:, None]) / 2
        weight = (hi-lo)[:, None] * self.gauss_weight[None, :] / 2
        return theta.ravel(), weight.ravel()

    def matrix(self, a: complex) -> np.ndarray:
        if a.real <= 0:
            raise ValueError("The implementation uses the regular right half-plane prescription.")
        count = self.subtractions or int(np.ceil(abs(a))) + 3
        radius_ratio = (abs(a)/(count+1))**2
        if radius_ratio >= 1:
            raise ValueError("More pole subtractions are needed for the convergent tail series.")
        theta, weight = self.nodes(a, count)
        x = np.cos(theta)
        outer = weight[:, None] * np.sin(theta[:, None]) * np.sin(
            np.outer(theta, self.degree + 1))
        matrix = np.zeros((len(self.degree), len(self.degree)), dtype=complex)
        # Even parity means the two pole contributions coincide exactly.
        for m in range(1, count + 1):
            z = x - 2j * m / a
            radical = np.sqrt(z-1) * np.sqrt(z+1)
            ratio = 1 / (z+radical)
            inner = (np.pi * (self.degree[None, :]+1)
                     * ratio[:, None] ** (self.degree[None, :]+1)
                     / radical[:, None])
            coefficient = (m*m+2) / (4*np.pi**2)
            matrix -= 4 * coefficient / (np.pi*a*a) * (outer.T @ inner)
        # The tail has Taylor radius 2(count+1). A polynomial of degree 2K
        # projects identically to zero outside the first K+1 even modes.
        terms = self.tail_terms
        size = min(len(self.degree), terms+1)
        quadrature = 2*terms + 12
        angle = np.pi*np.arange(1, quadrature+1)/(quadrature+1)
        node = np.cos(angle)
        w = np.pi/(quadrature+1)*np.sin(angle)**2
        basis = np.sin(np.outer(angle, self.degree[:size]+1))/np.sin(angle[:, None])
        wb = w[:, None]*basis
        tail_coefficient = np.empty(terms+1)
        tail_coefficient[0] = (1/24-1/(16*np.pi**2)
                              -sum((m*m+2)/(8*np.pi**2*m*m)
                                   for m in range(1, count+1)))
        # Use s/[2(count+1)] to avoid multiplying very small coefficients
        # by very large powers of s. Hurwitz zeta is evaluated before scaling.
        for k in range(1, terms+1):
            tail_coefficient[k] = ((-1)**k*(2*k+1)/(8*np.pi**2)
                * (count+1)**(2.*k)
                * (zeta(2*k, count+1)+2*zeta(2*k+2, count+1)))
        t = (a*(node[:, None]-node[None, :])/(2*(count+1)))**2
        regular = np.polynomial.polynomial.polyval(t, tail_coefficient)
        matrix[:size, :size] += 2/np.pi*(wb.T@regular@wb)
        asymmetry = float(np.max(np.abs(matrix-matrix.T)))
        tail_bound = ((1+2/(count+1)**2)/(8*np.pi**2)
                      * radius_ratio**(terms+1)
                      * ((2*terms+3+3*(count+1))/(1-radius_ratio)
                         + 2*radius_ratio/(1-radius_ratio)**2))
        self.last_diagnostic = {
            "subtractions": count, "outer_nodes": len(theta),
            "tail_terms": terms, "tail_max_argument": float(radius_ratio),
            "uniform_kernel_tail_bound": float(tail_bound),
            "matrix_asymmetry": asymmetry,
        }
        return matrix

    def system(self, a: complex) -> np.ndarray:
        return np.eye(len(self.degree)) + 2*np.pi*a*a/(self.degree[:, None]+1)*self.matrix(a)

    def coefficient(self, a: complex) -> tuple[np.ndarray, np.ndarray]:
        operator = self.system(a)
        d = np.ones(len(self.degree), dtype=complex)
        d[1:] = solve(operator[1:, 1:], -operator[1:, 0])
        return d, operator

    def edge(self, a: complex) -> complex:
        d, _ = self.coefficient(a)
        return np.dot(self.degree+1, d)

    def evaluate(self, a: complex) -> dict:
        d, operator = self.coefficient(a)
        edge = np.dot(self.degree+1, d)
        intercept = 16/(np.pi**3*a*a)*(operator[0]@d)
        singular = np.linalg.svd(operator[1:, 1:], compute_uv=False)
        return {
            "gap": pair(a), "edge_function": pair(edge), "intercept": pair(intercept),
            "last_coefficient": pair(d[-1]),
            "weighted_last_ten": float(np.sum(np.abs((self.degree[-10:]+1)*d[-10:]))),
            "coefficient_l1": float(np.sum(np.abs((self.degree+1)*d))),
            "condition": float(singular[0]/singular[-1]),
            "smallest_singular_value": float(singular[-1]),
            "equation_residual": float(np.max(np.abs(operator[1:]@d))),
            **self.last_diagnostic,
        }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--modes", type=int, default=96)
    parser.add_argument("--order", type=int, default=32)
    parser.add_argument("--panel-scale", type=float, default=3)
    parser.add_argument("--subtractions", type=int, default=0)
    parser.add_argument("--tail-terms", type=int, default=64)
    parser.add_argument("--gap", default="0.05+3j")
    parser.add_argument("--root", action="store_true")
    parser.add_argument("--direct-quadrature", type=int, default=0)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    eq = PoleGapEquation(args.modes, args.order, args.panel_scale,
                         args.subtractions, args.tail_terms)
    result = {"modes": args.modes, "order": args.order, "panel_scale": args.panel_scale,
              "sample": []}
    for value in args.gap.split(","):
        a = complex(value)
        item = eq.evaluate(a)
        if args.direct_quadrature:
            direct = GapEquation(args.modes, args.direct_quadrature)
            item["direct_quadrature"] = direct.evaluate(a)
            item["matrix_difference"] = float(np.max(np.abs(eq.matrix(a)-direct.matrix(a))))
        result["sample"].append(item)
    if args.root:
        initial = complex(args.gap.split(",")[0])
        def target(p):
            if p[0] <= 0:
                return [1e6, 1e6]
            return pair(eq.edge(complex(*p)))
        found = root(target, [initial.real, initial.imag], tol=1e-10)
        result["root"] = {"solver_success": bool(found.success),
                          "solver_message": found.message, "evaluations": int(found.nfev),
                          **eq.evaluate(complex(*found.x))}
    if args.output:
        args.output.write_text(json.dumps(result, indent=2)+"\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
