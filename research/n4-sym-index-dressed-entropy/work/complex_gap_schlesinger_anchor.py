"""Directed Schlesinger continuation from an actual negative-slit Sturm anchor."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

import numpy as np
from scipy.integrate import solve_ivp


def pair(z):
    return [float(np.real(z)), float(np.imag(z))]


def zvalue(z):
    if isinstance(z, list):
        return complex(*z)
    return complex(z)


def modulus(w):
    if w.real >= 0:
        return 1 / (1 + np.exp(-w))
    ew = np.exp(w)
    return ew / (1 + ew)


def comm(a, b):
    x, y, z = a
    u, v, t = b
    return np.array([y * t - v * z, 2 * (x * v - u * y), 2 * (z * u - t * x)])


def trace_product(a, b):
    return 2 * a[0] * b[0] + a[1] * b[2] + a[2] * b[1]


class Continuation:
    def __init__(self, mu, h, rtol=2e-11, atol=2e-13, max_step=0.04, full=False):
        self.mu, self.h = float(mu), complex(h)
        self.w0 = complex(np.log(self.mu / (1 + self.mu)), -np.pi)
        self.rtol, self.atol, self.max_step = rtol, atol, max_step
        self.full = full
        root = np.sqrt(-self.h)
        self.initial = np.array([root, root, 0, 0], dtype=complex)
        if full:
            self.initial = np.r_[self.initial, [0, 1, 0, 0, -1, 0]]

    def rhs(self, w, state):
        m = modulus(w)
        a, b, u, _ = state[:4]
        x, y = -a * a, b * b
        sigma = (m - 1) * x + m * y
        result = [m * b * u, (m - 1) * a * u, a * b, -sigma]
        if self.full:
            a0, a1 = state[4:7], state[7:10]
            am = np.array([0, 0, self.h]) - a0 - a1
            result.extend((1 - m) * comm(am, a0))
            result.extend(-m * comm(am, a1))
        base_size = 10 if self.full else 4
        if len(state) > base_size:
            result.append(a * b / u - sigma)
        return np.asarray(result, dtype=complex)

    def segment(self, start, end, state, samples=None):
        delta = end - start
        if abs(delta) == 0:
            vals = np.tile(state[:, None], (1, len(samples))) if samples is not None else state
            return vals, {"nfev": 0, "success": True}
        sol = solve_ivp(
            lambda s, y: delta * self.rhs(start + delta * s, y),
            [0, 1], state, method="DOP853", rtol=self.rtol, atol=self.atol,
            max_step=min(1.0, self.max_step / abs(delta)),
            dense_output=samples is not None,
        )
        if not sol.success:
            raise RuntimeError(f"Continuation failed at {start + delta * sol.t[-1]}: {sol.message}")
        vals = sol.sol(samples) if samples is not None else sol.y[:, -1]
        return vals, {"nfev": int(sol.nfev), "success": True}

    def path(self, points, state=None, start=None):
        state = self.initial.copy() if state is None else state.copy()
        current = self.w0 if start is None else start
        total = 0
        for point in points:
            state, info = self.segment(current, point, state)
            total += info["nfev"]
            current = point
        return state, {"nfev": total, "end": pair(current)}

    def evaluate(self, w):
        # Enter the principal strip vertically, then move inside a fixed lower corridor.
        corridor = self.w0.imag + 0.12
        return self.path([self.w0.real + 1j * corridor, w.real + 1j * corridor, w])

    def diagnostics(self, w, state):
        a, b, u = state[:3]
        x, y, z = -a * a, b * b, 2 * a * b * u
        m = modulus(w)
        sigma = (m - 1) * x + m * y
        gram = z * z - 4 * x * y * (x + y)
        scale = 1 + abs(z) ** 2 + 4 * abs(x * y * (x + y))
        out = {
            "w": pair(w), "m": pair(m), "X": pair(x), "Y": pair(y), "Z": pair(z),
            "lift_a": pair(a), "lift_b": pair(b), "lift_u": pair(u),
            "sigma": pair(sigma), "h_candidate": pair(-sigma),
            "sigma_prime": pair(-u * u), "log_tau": pair(state[3]),
            "gram_relative_defect": float(abs(gram) / scale),
            "lift_constraint_relative_defect": float(abs(a*a - b*b - u*u) /
                                                      (1 + abs(a*a) + abs(b*b) + abs(u*u))),
            "trace_state_norm": float(max(abs(x), abs(y), abs(z))),
        }
        if self.full:
            a0, a1 = state[4:7], state[7:10]
            am = np.array([0, 0, self.h]) - a0 - a1
            trace_vals = np.array([trace_product(am, a0), trace_product(am, a1),
                                   trace_product(am, comm(a0, a1))])
            nil = [abs(a[0] ** 2 + a[1] * a[2]) for a in [a0, a1, am]]
            out.update({
                "residue_trace_relative_disagreement": float(
                    np.linalg.norm(trace_vals - [x, y, z]) / (1 + np.linalg.norm([x, y, z]))),
                "nilpotent_defect": [float(v) for v in nil],
                "residue_norm": float(max(np.max(np.abs(a)) for a in [a0, a1, am])),
                "opposite_pair_norm": float(np.linalg.norm(a0 + a1)),
                "residue_A0": [pair(t) for t in a0],
                "residue_A1": [pair(t) for t in a1],
            })
        return out

    def contour(self, corners, samples=32):
        start = corners[0]
        state, initial_info = self.evaluate(start)
        state = np.r_[state, 0j]
        initial = state.copy()
        nodes, values = [start], [state.copy()]
        nfev = initial_info["nfev"]
        for end in corners[1:] + [start]:
            begin = nodes[-1]
            loc = np.linspace(0, 1, samples + 1)
            vals, info = self.segment(begin, end, state, loc)
            nfev += info["nfev"]
            for j in range(1, samples + 1):
                nodes.append(begin + (end - begin) * loc[j])
                values.append(vals[:, j].copy())
            state = vals[:, -1]
        vals = np.array(values)
        sigma_prime = -vals[:, 2] ** 2
        detector = vals[:, 2]
        phase_f = np.angle(sigma_prime[1:] / sigma_prime[:-1])
        phase_z = np.angle(detector[1:] / detector[:-1])
        return {
            "corners_w": [pair(v) for v in corners], "samples_per_edge": samples,
            "winding_sigma_prime": float(np.sum(phase_f) / (2 * np.pi)),
            "winding_lift_u": float(np.sum(phase_z) / (2 * np.pi)),
            "max_sigma_prime_phase_step": float(np.max(np.abs(phase_f))),
            "max_u_phase_step": float(np.max(np.abs(phase_z))),
            "log_tau_increment_over_2pii": pair((state[3] - initial[3]) / (2j * np.pi)),
            "contact_counter_integral_over_2pii": pair((state[-1] - initial[-1]) / (2j * np.pi)),
            "contact_counter_winding_plus_tau": pair(
                np.sum(phase_z) / (2 * np.pi) + (state[3] - initial[3]) / (2j * np.pi)),
            "closure_relative": float(np.linalg.norm(state[:3] - initial[:3]) /
                                      (1 + np.linalg.norm(initial[:3]))),
            "min_abs_sigma_prime": float(np.min(np.abs(sigma_prime))),
            "min_abs_u": float(np.min(np.abs(detector))),
            "max_lift_state_norm": float(np.max(np.abs(vals[:, :3]))),
            "nfev": nfev,
            "node_storage_stride": 16,
            "node": [dict(self.diagnostics(w, value)) for j, (w, value) in enumerate(zip(nodes, values))
                     if j % 16 == 0 or j == len(nodes) - 1],
        }

    def newton(self, seed, iterations=12):
        w = complex(seed)
        history = []
        for _ in range(iterations):
            state, _ = self.evaluate(w)
            rhs = self.rhs(w, state)
            delta = state[2] / rhs[2]
            history.append({**self.diagnostics(w, state), "newton_step": pair(delta)})
            if abs(delta) < 1e-10:
                break
            if abs(delta) > 0.7:
                delta *= 0.7 / abs(delta)
            w -= delta
            if abs(w.imag) >= np.pi:
                return {"status": "left_principal_strip", "history": history}
        state, _ = self.evaluate(w)
        return {"status": "finished", "point": self.diagnostics(w, state), "history": history}

    def grid(self, bounds, shape):
        u0, u1, v0, v1 = bounds
        nu, nv = shape
        us, vs = np.linspace(u0, u1, nu), np.linspace(v0, v1, nv)
        first = complex(u0, v0)
        initial, _ = self.evaluate(first)
        left, _ = self.segment(first, complex(u0, v1), initial, np.linspace(0, 1, nv))
        rows, candidate_cells, failed_rows = [], [], []
        for j, v in enumerate(vs):
            try:
                row, _ = self.segment(complex(u0, v), complex(u1, v), left[:, j],
                                      np.linspace(0, 1, nu))
                rows.append(row)
            except RuntimeError as exc:
                failed_rows.append({"row": j, "message": str(exc)})
                rows.append(None)
        for j in range(nv - 1):
            if rows[j] is None or rows[j + 1] is None:
                continue
            for i in range(nu - 1):
                vals = np.array([rows[j][:, i], rows[j][:, i + 1],
                                 rows[j + 1][:, i + 1], rows[j + 1][:, i]])
                f = -vals[:, 2] ** 2
                z = vals[:, 2]
                wf = np.sum(np.angle(np.roll(f, -1) / f)) / (2 * np.pi)
                wz = np.sum(np.angle(np.roll(z, -1) / z)) / (2 * np.pi)
                if abs(wf) > 0.4 or abs(wz) > 0.4:
                    candidate_cells.append({
                        "bounds": [float(us[i]), float(us[i + 1]), float(vs[j]), float(vs[j + 1])],
                        "coarse_winding_sigma_prime": float(wf), "coarse_winding_lift_u": float(wz),
                    })
        return {
            "bounds": bounds, "shape": shape, "failed_rows": failed_rows,
            "candidate_cells": candidate_cells,
            "samples": [
                self.diagnostics(complex(u, v), rows[j][:, i])
                for j, v in enumerate(vs) if rows[j] is not None
                for i, u in enumerate(us)
            ],
        }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--mu", required=True)
    parser.add_argument("--h", required=True)
    parser.add_argument("--rtol", type=float, default=2e-11)
    parser.add_argument("--atol", type=float, default=2e-13)
    parser.add_argument("--max-step", type=float, default=0.04)
    parser.add_argument("--full", action="store_true")
    parser.add_argument("--output")
    sub = parser.add_subparsers(dest="mode", required=True)
    ev = sub.add_parser("evaluate")
    ev.add_argument("u", type=float)
    ev.add_argument("v", type=float)
    gr = sub.add_parser("grid")
    gr.add_argument("bounds", nargs=4, type=float)
    gr.add_argument("--shape", nargs=2, type=int, default=[41, 41])
    co = sub.add_parser("contour")
    co.add_argument("bounds", nargs=4, type=float)
    co.add_argument("--samples", type=int, default=48)
    ne = sub.add_parser("newton")
    ne.add_argument("u", type=float)
    ne.add_argument("v", type=float)
    args = parser.parse_args()
    task = Continuation(args.mu, args.h, args.rtol, args.atol, args.max_step, args.full)
    if args.mode == "evaluate":
        w = complex(args.u, args.v)
        state, info = task.evaluate(w)
        result = {"point": task.diagnostics(w, state), **info}
    elif args.mode == "grid":
        result = task.grid(args.bounds, args.shape)
    elif args.mode == "contour":
        u0, u1, v0, v1 = args.bounds
        result = task.contour([complex(u0, v0), complex(u1, v0),
                               complex(u1, v1), complex(u0, v1)], args.samples)
    else:
        result = task.newton(complex(args.u, args.v))
    result = {
        "anchor_mu": args.mu, "anchor_h": args.h, "rtol": args.rtol,
        "atol": args.atol, "max_step_w": args.max_step,
        "full_residue_check": args.full, "result": result,
    }
    output = json.dumps(result, indent=2, allow_nan=False)
    if args.output:
        Path(args.output).write_text(output + "\n")
        print(json.dumps({"output": args.output, "mode": args.mode,
                          "summary": {k: v for k, v in result["result"].items()
                                      if k not in {"node", "samples", "history"}}}, indent=2))
    else:
        print(output)


if __name__ == "__main__":
    main()
