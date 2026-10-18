#!/usr/bin/env python3
"""Exploratory exact ordered Hall--Littlewood density saddle search.

Run with uv run --with numpy --with scipy python <this-file> [...].
The regular source is evaluated after summing every Fourier mode analytically;
only its rapidly convergent auxiliary product index is truncated.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path

import numpy as np
from scipy.linalg import helmert


class OrderedDensity:
    def __init__(self, n: int, delta: float, cutoff: int = 64):
        self.n, self.delta, self.cutoff = n, delta, cutoff
        self.beta = np.pi / np.sqrt(15.0)
        self.logp = -self.beta - 1j * np.pi / 5
        self.p = np.exp(self.logp)
        self.t = np.exp(-delta + 2j * np.pi / 5)
        self.b = np.exp(self.logp + 4j * np.pi / 5 + delta / 2)
        self.a = np.array(
            [self.b, self.p, self.p**2, self.b**2,
             self.t * self.b, self.t * self.p, self.t * self.p**2]
        )
        self.coeff = np.array([2., -2., 2., -1., -2., 2., -1.])
        k = np.arange(cutoff + 1)
        self.ak = self.a[:, None] * self.p**k[None, :]
        self.ck = self.coeff[:, None] * (k + 1)[None, :]
        self.ii, self.jj = np.triu_indices(n, 1)
        self.q = helmert(n, full=False).T
        self.adiag = self.source(np.array([0j]))[0][0]

    def source(self, d):
        u = self.ak[:, :, None] * np.exp(d)[None, None, :]
        c = self.ck[:, :, None]
        den = 1 - u
        return (
            np.sum(-c * np.log1p(-u), axis=(0, 1)),
            np.sum(c * u / den, axis=(0, 1)),
            np.sum(c * u / den**2, axis=(0, 1)),
        )

    def domain(self, w):
        return {
            "min_order_gap": float(np.min(np.diff(w.real))),
            "span": float(np.ptp(w.real)),
            "source_margin": float(self.beta - self.delta / 2 - np.ptp(w.real)),
        }

    def legal(self, w, tolerance=1e-10):
        data = self.domain(w)
        return data["min_order_gap"] > tolerance and data["source_margin"] > tolerance

    def evaluate(self, w, lam=1.0):
        d = w[self.ii] - w[self.jj]
        x = np.exp(d)
        hp = -x / (1 - x) + self.t * x / (1 - self.t * x)
        hpp = -x / (1 - x)**2 + self.t * x / (1 - self.t * x)**2
        ap, fp, kp = self.source(d)
        am, fm, km = self.source(-d)
        pairforce = hp + lam * (fp - fm)
        pairhess = hpp + lam * (kp + km)
        force = np.zeros(self.n, dtype=complex)
        np.add.at(force, self.ii, pairforce)
        np.add.at(force, self.jj, -pairforce)
        hess = np.zeros((self.n, self.n), dtype=complex)
        np.add.at(hess, (self.ii, self.ii), pairhess)
        np.add.at(hess, (self.jj, self.jj), pairhess)
        hess[self.ii, self.jj] = -pairhess
        hess[self.jj, self.ii] = -pairhess
        action = np.sum(np.log1p(-x) - np.log1p(-self.t * x))
        action += lam * (np.sum(ap + am) + (self.n - 1) * self.adiag)
        return force, hess, action

    def direct_mode_force(self, w, modes):
        """Stable direct Fourier force; do not form huge exp(m*w) separately."""
        d = w[self.ii] - w[self.jj]
        m = np.arange(1, modes + 1)
        den = (1 - self.p**m)**2
        loga = np.log(self.a)
        pairforce = np.zeros(len(d), complex)
        pairhess = np.zeros(len(d), complex)
        for base, c in zip(loga, self.coeff):
            ep = np.exp(m[:, None] * (base + d)[None, :])
            em = np.exp(m[:, None] * (base - d)[None, :])
            pairforce += c * np.sum((ep - em) / den[:, None], axis=0)
            pairhess += c * np.sum(m[:, None] * (ep + em) / den[:, None], axis=0)
        x = np.exp(d)
        pairforce += -x / (1 - x) + self.t * x / (1 - self.t * x)
        pairhess += -x / (1 - x)**2 + self.t * x / (1 - self.t * x)**2
        force = np.zeros(self.n, complex)
        hess = np.zeros((self.n, self.n), complex)
        np.add.at(force, self.ii, pairforce)
        np.add.at(force, self.jj, -pairforce)
        np.add.at(hess, (self.ii, self.ii), pairhess)
        np.add.at(hess, (self.jj, self.jj), pairhess)
        hess[self.ii, self.jj] = -pairhess
        hess[self.jj, self.ii] = -pairhess
        return force, hess

    def tail_bound(self, w, modes=None):
        margin = self.domain(w)["source_margin"]
        r = np.exp(-self.beta)
        rho = np.exp(-margin)
        k = self.cutoff + 1
        weighted = r**k * ((k + 1) - k * r) / (1 - r)**2
        csum = np.sum(np.abs(self.coeff))
        d0 = 1 - rho * r**k
        out = {
            "product_force_tail_bound": float(2 * (self.n - 1) * csum * rho * weighted / d0),
            "product_hessian_infinity_tail_bound": float(4 * (self.n - 1) * csum * rho * weighted / d0**2),
        }
        if modes is not None and margin > 0:
            den = (1 - r**(modes + 1))**2
            sum0 = rho**(modes + 1) / (1 - rho)
            sum1 = rho**(modes + 1) * ((modes + 1) - modes * rho) / (1 - rho)**2
            out["mode_force_tail_bound"] = float(2 * (self.n - 1) * csum * sum0 / den)
            out["mode_hessian_infinity_tail_bound"] = float(4 * (self.n - 1) * csum * sum1 / den)
        return out

    def rotated_patch(self, w, hr):
        """A simple local descent plane and a conservative analytic variation bound.

        The plane is w=w_*+exp(i*pi/4)*Q*xi. The source/product bounds are
        analytic, but the eigenvalue input is ordinary floating-point data.
        This is not an interval-certified Morse neighborhood.
        """
        eigenvalues = np.linalg.eigvalsh(hr.imag)
        if eigenvalues[0] <= 0:
            return {"decay_eigenvalues": eigenvalues.tolist(), "positive": False}
        domain = self.domain(w)
        initial_radius = min(domain["min_order_gap"], domain["source_margin"]) / (4*np.sqrt(2))
        d = w[self.ii] - w[self.jj]
        inflation = np.exp(np.sqrt(2)*initial_radius)
        x = np.exp(d.real)*inflation
        tx = abs(self.t)*x
        bound = x*(1+x)/(1-x)**3 + tx*(1+tx)/(1-tx)**3
        for sign in (1, -1):
            v = abs(self.ak)[:, :, None]*np.exp(sign*d.real)[None, None, :]*inflation
            bound += np.sum(abs(self.ck)[:, :, None]*v*(1+v)/(1-v)**3, axis=(0,1))
        rho = np.exp(-domain["source_margin"])*inflation
        r = abs(self.p)
        k = self.cutoff+1
        weighted = r**k*((k+1)-k*r)/(1-r)**2
        u = rho*r**k
        bound += 2*np.sum(abs(self.coeff))*rho*weighted*(1+u)/(1-u)**3
        rows = np.zeros(self.n)
        np.add.at(rows, self.ii, bound)
        np.add.at(rows, self.jj, bound)
        maxrow = np.max(rows)
        radius = min(initial_radius, .99*eigenvalues[0]/(4*np.sqrt(2)*maxrow))
        return {
            "positive": True,
            "tangent_multiplier": "exp(i*pi/4)",
            "decay_eigenvalues": eigenvalues.tolist(),
            "legal_euclidean_xi_radius": min(domain["min_order_gap"], domain["source_margin"]),
            "third_derivative_max_row_bound": float(maxrow),
            "conservative_descent_xi_radius": float(radius),
            "hessian_variation_bound_on_radius": float(2*np.sqrt(2)*radius*maxrow),
            "qualification": "Analytic derivative bounds with floating-point eigenvalue input; not interval certified.",
        }


def newton(density, initial, lam=1., maxiter=100, tol=1e-10, constrained=True):
    w = np.array(initial, complex)
    w -= np.mean(w)
    history = []
    status = "iteration_limit"
    for iteration in range(maxiter):
        f, h, action = density.evaluate(w, lam)
        norm = np.max(np.abs(f))
        fr = density.q.T @ f
        hr = density.q.T @ h @ density.q
        cond = np.linalg.cond(hr)
        record = {"iteration": iteration, "force": float(norm), "condition": float(cond),
                  "action_real_per_n2": float(action.real / density.n**2), **density.domain(w)}
        history.append(record)
        if norm < tol:
            status = "converged"
            break
        try:
            step = density.q @ np.linalg.solve(hr, -fr)
        except np.linalg.LinAlgError:
            status = "singular_hessian"
            break
        if np.max(np.abs(step)) > 2:
            step *= 2 / np.max(np.abs(step))
        accepted = False
        for backtrack in range(40):
            scale = 0.5**backtrack
            trial = w + scale * step
            trial -= np.mean(trial)
            if constrained and not density.legal(trial):
                continue
            ff, _, _ = density.evaluate(trial, lam)
            nn = np.max(np.abs(ff))
            if np.isfinite(nn) and nn < norm * (1 - 1e-4 * scale):
                w = trial
                accepted = True
                record["step_scale"] = scale
                break
        if not accepted:
            status = "line_search_failed"
            break
        if np.max(np.abs(scale * step)) < 1e-13:
            status = "step_stalled"
            break
    return {"status": status, "w": w, "history": history, "lambda": lam}


def serialize_run(density, run, direct=False):
    w = run["w"]
    f, h, action = density.evaluate(w, run["lambda"])
    hr = density.q.T @ h @ density.q
    angular = -np.linalg.eigvalsh(hr.real)
    full_real_hessian = np.block([[hr.real, -hr.imag], [-hr.imag, -hr.real]])
    full_eigenvalues = np.linalg.eigvalsh(full_real_hessian)
    x = np.exp(w[density.ii]-w[density.jj])
    scalar_action = np.sum(np.log1p(-x)-np.log1p(-density.t*x))
    prefactor = None if density.delta == 0 and density.n >= 5 else float(-np.sum(np.log(np.abs(1-density.t**np.arange(2,density.n+1))))/density.n**2)
    result = {
        "n": density.n, "delta": density.delta, "cutoff": density.cutoff,
        "status": run["status"], "lambda": run["lambda"],
        "w": [[float(z.real), float(z.imag)] for z in w],
        "force_max": float(np.max(np.abs(f))),
        "hessian_condition": float(np.linalg.cond(hr)),
        "hessian_min_singular": float(np.linalg.svd(hr, compute_uv=False)[-1]),
        "action": [float(action.real), float(action.imag)],
        "action_real_per_n2": float(action.real / density.n**2),
        "prefactor_real_per_n2": prefactor,
        "scalar_action_real_per_n2": float(scalar_action.real/density.n**2),
        "source_action_real_per_n2": float((action-scalar_action).real/density.n**2),
        "angular_hessian_eigenvalues": angular.tolist(),
        "angular_inertia_negative_positive": [int(np.sum(angular<0)),int(np.sum(angular>0))],
        "full_real_hessian_inertia_negative_positive": [int(np.sum(full_eigenvalues<0)),int(np.sum(full_eigenvalues>0))],
        "domain": density.domain(w), "tail": density.tail_bound(w),
        "history": run["history"],
    }
    if density.legal(w):
        result["rotated_patch"] = density.rotated_patch(w, hr)
    if direct and density.legal(w):
        margin = result["domain"]["source_margin"]
        modes = int(np.ceil(48 / margin))
        fm, hm = density.direct_mode_force(w, modes)
        result["direct_mode_check"] = {
            "modes": modes,
            "force_difference": float(np.max(np.abs(fm - f))),
            "hessian_difference": float(np.max(np.abs(hm - h))),
            **density.tail_bound(w, modes),
        }
    return result


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--n", type=int, nargs="+", default=[8,16])
    ap.add_argument("--delta-scale", type=float, default=1.)
    ap.add_argument("--cutoff", type=int, default=64)
    ap.add_argument("--iterations", type=int, default=100)
    ap.add_argument("--output", type=Path, required=True)
    ap.add_argument("--unconstrained", action="store_true")
    ap.add_argument("--grid", action="store_true", help="Try sixteen initial widths and angles.")
    ap.add_argument("--continue-to-root", action="store_true", help="Continue a converged point to delta/10 and delta=0.")
    args = ap.parse_args()
    results = []
    for n in args.n:
        beta = np.pi / np.sqrt(15.)
        den = OrderedDensity(n, args.delta_scale * beta / n**2, args.cutoff)
        rho = (n-1)/2 - np.arange(n)
        starts = [(s,a) for s in [1.,.8,.5,.25] for a in [1.,0.,-1.,2.]] if args.grid else [(1.,1.)]
        first_converged = None
        for scale, angle in starts:
            initial = scale * (-beta - 1j*angle*np.pi/5) * rho/n
            run = newton(den, initial, maxiter=args.iterations, constrained=not args.unconstrained)
            record = serialize_run(den, run, direct=run["status"] == "converged")
            record["initial"] = {"scale": scale, "angle": angle}
            results.append(record)
            if first_converged is None and run["status"] == "converged":
                first_converged = run["w"]
            args.output.write_text(json.dumps(results, indent=2)+"\n")
            print(json.dumps({k: record[k] for k in ["n","delta","status","force_max","action_real_per_n2","domain","initial"]}), flush=True)
        if args.continue_to_root and first_converged is not None:
            last = first_converged
            for factor in [.1,0.]:
                den_cont = OrderedDensity(n, factor*den.delta, args.cutoff)
                run = newton(den_cont, last, maxiter=args.iterations, constrained=not args.unconstrained)
                record = serialize_run(den_cont, run, direct=run["status"] == "converged")
                record["initial"] = {"continuation_factor": factor}
                results.append(record)
                args.output.write_text(json.dumps(results, indent=2)+"\n")
                print(json.dumps({k: record[k] for k in ["n","delta","status","force_max","action_real_per_n2","domain","initial"]}), flush=True)
                last = run["w"]


if __name__ == "__main__":
    main()
