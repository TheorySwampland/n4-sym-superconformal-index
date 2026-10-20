# /// script
# requires-python = ">=3.11"
# dependencies = ["mpmath==1.3.0"]
# ///
"""Elliptic candidate from the exact spectral flow; not a spectrum theorem.

The calculation contains no finite-N spectral data or fitted constants. It
compares the resulting action and moment with the existing independent
critical-curve calculation, without changing that calculation or its output.
"""

import json
from pathlib import Path

import mpmath as mp


def pair(value):
    return [mp.nstr(mp.re(value), 40), mp.nstr(mp.im(value), 40)]


class Candidate:
    def __init__(self, precision, terms):
        mp.mp.dps = precision
        self.terms = terms
        self.alpha = 2 * mp.pi / 5
        self.zeta = mp.exp(1j * self.alpha)
        self.beta = mp.pi / mp.sqrt(15)
        self.a = 2 - 2 * mp.cos(self.alpha)
        p = mp.exp(-self.beta - 1j * mp.pi / 5)
        self.g = (1 - self.zeta) * (
            1 - (1 - p * self.zeta**2) ** 2 / (1 - p) ** 2
        )

        # log F(r) = sum_d (2 - 2 cos(d alpha))/d * r^d/(1-r^d).
        log_coefficient = [mp.mpf(0)] * (terms + 1)
        for d in range(1, terms + 1):
            coefficient = (2 - 2 * mp.cos(d * self.alpha)) / d
            for n in range(d, terms + 1, d):
                log_coefficient[n] += coefficient
        self.coefficient = [mp.mpf(1)]
        for n in range(1, terms + 1):
            self.coefficient.append(
                sum(
                    k * log_coefficient[k] * self.coefficient[n - k]
                    for k in range(1, n + 1)
                )
                / n
            )
        self.derivative = [
            k * self.coefficient[k] for k in range(1, terms + 1)
        ]
        self.integral = [mp.mpf(0)] * (2 * terms + 1)
        for k in range(1, terms + 1):
            for ell in range(1, terms + 1):
                self.integral[k + ell] += (
                    k * ell * self.coefficient[k] * self.coefficient[ell]
                    / (k + ell)
                )

    def f(self, r):
        return mp.polyval(self.coefficient[::-1], r)

    def df(self, r):
        return mp.polyval(self.derivative[::-1], r)

    def integral_value(self, r):
        return mp.polyval(self.integral[::-1], r)

    def product(self, r):
        return mp.fprod(
            (1 - self.zeta * r**k)
            * (1 - r**k / self.zeta)
            / (1 - r**k) ** 2
            for k in range(1, self.terms + 1)
        )

    def solve(self, y, guess=None):
        y = mp.mpf(str(y))
        c = mp.sqrt(y * self.g)
        if guess is None:
            guess = -1 / (2 * self.a * c)
        r = mp.findroot(
            lambda value: -2 * c * value * self.df(value) - 1,
            (guess, guess * mp.mpf("1.001")),
        )
        f = self.f(r)
        integral = self.integral_value(r)
        edge = 2 * c * f + mp.log(r)
        action = 2 * c * f + mp.log(r) / 2 + 2 * c * c * integral
        moment = f + 2 * c * integral
        return {
            "y": y,
            "c": c,
            "r": r,
            "edge": edge,
            "action": action,
            "moment": moment,
            "normalization_residual": abs(-2 * c * r * self.df(r) - 1),
            "product_series_difference": abs(f - self.product(r)),
        }


def serialize(row):
    return {
        "y": mp.nstr(row["y"], 20),
        "c": pair(row["c"]),
        "local_ratio": pair(row["r"]),
        "local_ratio_modulus": mp.nstr(abs(row["r"]), 40),
        "predicted_rank_N_log_eigenvalue_over_N": pair(row["edge"]),
        "predicted_log_top_N_product_over_N_squared": pair(row["action"]),
        "predicted_scalar_first_moment": pair(row["moment"]),
        "normalization_residual": mp.nstr(row["normalization_residual"], 8),
        "product_series_difference": mp.nstr(row["product_series_difference"], 8),
    }


def main():
    sample_y = [".25", ".6", "1", "2", "4", "6.6"]
    low = Candidate(40, 140)
    low_sample = [low.solve(y) for y in sample_y]
    high = Candidate(65, 220)
    sample = [high.solve(y) for y in sample_y]
    for row, lower in zip(sample, low_sample, strict=True):
        row["resolution_difference"] = max(
            abs(row[key] - lower[key])
            for key in ["r", "edge", "action", "moment"]
        )

    # Follow the same root continuously through the pressure-relevant band.
    grid = []
    guess = None
    for j in range(61):
        y = mp.mpf("6.6") * (mp.mpf(".6") / mp.mpf("6.6")) ** (mp.mpf(j) / 60)
        row = high.solve(y, guess)
        grid.append(row)
        guess = row["r"]

    comparison = []
    source = Path(__file__).with_name("finite_beta_scalar_critical_curve.json")
    if source.exists():
        previous = json.loads(source.read_text())
        for row in sample:
            matching = [
                item for item in previous["sample"]
                if abs(float(item["y"]) - float(row["y"])) < 1e-12
            ]
            if not matching:
                continue
            old = matching[0]
            old_action = next(
                item["real_action"] for item in old["action_resolution"]
                if item["quadrature"] == 512
            )
            old_moment = mp.mpc(*old["first_moment"])
            comparison.append({
                "y": mp.nstr(row["y"], 10),
                "real_action_difference_from_independent_q512": mp.nstr(
                    mp.re(row["action"]) - old_action, 20
                ),
                "first_moment_difference_from_independent_curve": mp.nstr(
                    abs(row["moment"] - old_moment), 20
                ),
            })

    output = {
        "status": (
            "Conditional continuum candidate and floating-point mechanism check. "
            "No assertion of actual finite-N spectral convergence or cancellation control."
        ),
        "mpmath": mp.__version__,
        "precision": 65,
        "series_terms": 220,
        "comparison_precision": 40,
        "comparison_terms": 140,
        "maximum_resolution_difference": mp.nstr(
            max(row["resolution_difference"] for row in sample), 10
        ),
        "sample": [serialize(row) for row in sample],
        "independent_critical_curve_comparison": comparison,
        "physical_band_grid": {
            "point_count": len(grid),
            "minimum_real_edge_exponent": mp.nstr(
                min(mp.re(row["edge"]) for row in grid), 30
            ),
            "maximum_local_ratio_modulus": mp.nstr(
                max(abs(row["r"]) for row in grid), 30
            ),
            "maximum_normalization_residual": mp.nstr(
                max(row["normalization_residual"] for row in grid), 10
            ),
            "row": [serialize(row) for row in grid],
        },
    }
    destination = Path(__file__).with_suffix(".json")
    destination.write_text(json.dumps(output, indent=2) + "\n")
    print(json.dumps({
        "output": str(destination),
        "maximum_resolution_difference": output["maximum_resolution_difference"],
        "comparison": comparison,
        "physical_band": {
            key: value for key, value in output["physical_band_grid"].items()
            if key != "row"
        },
    }, indent=2))


if __name__ == "__main__":
    main()
