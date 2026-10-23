# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy"]
# ///
"""Complete benchmark pair kernel for complex one-cut continuation.

The scalar fifth-root channel is kept exact. The analytic bath is evaluated
by a geometrically convergent product; head removes precisely those
Gaussian modes that are instead supplied as leading one-body sources.
"""

from __future__ import annotations

import json
import math
from dataclasses import dataclass

import numpy as np


@dataclass
class BenchmarkPair:
    delta: float = 0.0
    head: int = 1
    product_cutoff: int = 64

    def __post_init__(self) -> None:
        self.beta = math.pi / math.sqrt(15.0)
        self.alpha = 2.0 * math.pi / 5.0
        self.zeta = np.exp(1j * self.alpha)
        self.p = np.exp(-self.beta - 1j * math.pi / 5.0)
        self.q = self.zeta * np.exp(-self.delta)
        self.v = self.p * self.zeta**2 * np.exp(self.delta / 2.0)
        if not (0 <= self.delta < 2 * self.beta):
            raise ValueError("This helper uses the physical collar 0 <= delta < 2 beta.")
        if self.head < 0 or self.product_cutoff < 1:
            raise ValueError("Require head >= 0 and product_cutoff >= 1.")

    def coefficient(self, m):
        """Physical c_m; the factor 1/m is already included."""
        m = np.asarray(m, dtype=int)
        qm_root = self.zeta ** (m % 5)
        one_minus_qm = (1 - qm_root) - qm_root * np.expm1(-self.delta * m)
        pm = self.p**m
        vm_root = self.zeta ** ((2 * m) % 5)
        vm_minus_pm = pm * ((vm_root - 1) + vm_root * np.expm1(self.delta * m / 2))
        vm = pm + vm_minus_pm
        return one_minus_qm * vm_minus_pm * (2 - vm - pm) / (m * (1 - pm) ** 2)

    @staticmethod
    def _log1p(z):
        z = np.asarray(z, dtype=complex)
        series = np.zeros_like(z)
        for k in range(8, 0, -1):
            series = ((-1) ** (k + 1) / k) + z * series
        return np.where(np.abs(z) < 1e-3, z * series, np.log1p(z))

    @staticmethod
    def _factor_pair(u, a, derivative):
        eu = np.exp(1j * u)
        if derivative == 0:
            return BenchmarkPair._log1p(-a * eu) + BenchmarkPair._log1p(-a / eu)
        den = 1 - 2 * a * np.cos(u) + a * a
        if derivative == 1:
            return 2 * a * np.sin(u) / den
        if derivative == 2:
            return 2 * a * np.cos(u) / den - 4 * a * a * np.sin(u) ** 2 / den**2
        raise ValueError("derivative must be 0, 1, or 2")

    def scalar(self, u, derivative=0):
        """log A_q(u) and its first two derivatives; branch anchored at u=0."""
        u = np.asarray(u, dtype=complex)
        small = np.abs(u) < 1e-4
        usafe = np.where(small, 1.0 + 0j, u)
        sinhalf = np.sin(u / 2)
        den = (1 - self.q) ** 2 + 4 * self.q * sinhalf**2
        if derivative == 0:
            sinc = np.sin(usafe / 2) / (usafe / 2)
            log_sinc_squared = np.where(
                small, -u**2 / 12 - u**4 / 1440 - u**6 / 90720, 2 * np.log(sinc)
            )
            return log_sinc_squared - self._log1p(4 * self.q * sinhalf**2 / (1 - self.q) ** 2)
        if derivative == 1:
            rem = 1 / np.tan(usafe / 2) - 2 / usafe
            rem = np.where(small, -u / 6 - u**3 / 360 - u**5 / 15120, rem)
            return rem - 2 * self.q * np.sin(u) / den
        if derivative == 2:
            rem = -0.5 / np.sin(usafe / 2) ** 2 + 2 / usafe**2
            rem = np.where(small, -1 / 6 - u**2 / 120 - u**4 / 3024, rem)
            return rem - 2 * self.q * np.cos(u) / den + 4 * self.q**2 * np.sin(u) ** 2 / den**2
        raise ValueError("derivative must be 0, 1, or 2")

    def _head_pair(self, u, derivative):
        result = np.zeros_like(u, dtype=complex)
        for m in range(1, self.head + 1):
            cm = self.coefficient(m)
            if derivative == 0:
                result += 2 * cm * np.cos(m * u)
            elif derivative == 1:
                result -= 2 * m * cm * np.sin(m * u)
            elif derivative == 2:
                result -= 2 * m * m * cm * np.cos(m * u)
        return result

    def bath_product(self, u, derivative=0):
        """Complete bath after removing modes 1..head; no Fourier-strip limit."""
        u = np.asarray(u, dtype=complex)
        value = np.zeros_like(u, dtype=complex)
        for k in range(self.product_cutoff + 1):
            pk = self.p**k
            value += (k + 1) * (
                self._factor_pair(u, self.v**2 * pk, derivative)
                + 2 * self._factor_pair(u, self.q * self.v * pk, derivative)
                - 2 * self._factor_pair(u, self.v * pk, derivative)
            )
            if k:
                value += 2 * self._factor_pair(u, pk, derivative)
                value -= (k + 1) * self._factor_pair(u, self.q * pk, derivative)
        return value - self._head_pair(u, derivative)

    def bath_fourier(self, u, derivative=0, cutoff=160):
        """Independent Fourier evaluation, valid when |Im u| < beta-delta/2."""
        u = np.asarray(u, dtype=complex)
        value = np.zeros_like(u, dtype=complex)
        for m in range(self.head + 1, cutoff + 1):
            cm = self.coefficient(m)
            if derivative == 0:
                value += 2 * cm * np.cos(m * u)
            elif derivative == 1:
                value -= 2 * m * cm * np.sin(m * u)
            elif derivative == 2:
                value -= 2 * m * m * cm * np.cos(m * u)
            else:
                raise ValueError("derivative must be 0, 1, or 2")
        return value

    def regular(self, u, derivative=0):
        return self.scalar(u, derivative) + self.bath_product(u, derivative)

    def product_tail_bound(self, imag_span):
        """Absolute log/force error from k > product_cutoff."""
        p = abs(self.p)
        z = math.exp(imag_span)
        k = self.product_cutoff
        x = z * p ** (k + 1)
        if x >= 1:
            return {"log_or_first_derivative": math.inf, "second_derivative": math.inf}
        s0 = p ** (k + 1) / (1 - p)
        s1 = p ** (k + 1) * ((k + 2) - (k + 1) * p) / (1 - p) ** 2
        numerator = 2 * z * (2 * s0 + 6 * s1)
        return {
            "log_or_first_derivative": numerator / (1 - x),
            "second_derivative": numerator / (1 - x) ** 2,
        }

    def fourier_tail_bound(self, imag_span, cutoff=160):
        p, v = abs(self.p), abs(self.v)
        ratio = v * math.exp(imag_span)
        if ratio >= 1:
            return {"value": math.inf, "first_derivative": math.inf, "second_derivative": math.inf}
        constant = 4 * (2 + v + p) / (1 - p) ** 2
        power = ratio ** (cutoff + 1)
        return {
            "value": 2 * constant * power / ((cutoff + 1) * (1 - ratio)),
            "first_derivative": 2 * constant * power / (1 - ratio),
            "second_derivative": 2 * constant * power * ((cutoff + 1) - cutoff * ratio) / (1 - ratio) ** 2,
        }

    def divisor_clearance(self, u, cutoff=12):
        """Grid clearance only; continuous cut clearance needs separate control."""
        u = np.asarray(u, dtype=complex)
        eu = np.exp(1j * u)
        families = {
            "scalar_pole": [self.q],
            "bath_pole": [self.v * self.p**k for k in range(cutoff + 1)]
            + [self.q * self.p**k for k in range(1, cutoff + 1)],
            "bath_zero": [self.p**k for k in range(1, cutoff + 1)]
            + [self.v**2 * self.p**k for k in range(cutoff + 1)]
            + [self.q * self.v * self.p**k for k in range(cutoff + 1)],
        }
        return {
            name: min(
                min(float(np.min(np.abs(1 - a * eu))), float(np.min(np.abs(1 - a / eu))))
                for a in factors
            )
            for name, factors in families.items()
        }


def self_check():
    points = np.array([0, 0.2 - 0.1j, 0.7 - 0.3j, 1.0 - 0.45j])
    records = []
    for delta in (0.0, 0.21):
        kernel = BenchmarkPair(delta=delta)
        errors = [
            float(np.max(np.abs(kernel.bath_product(points, j) - kernel.bath_fourier(points, j, 256))))
            for j in range(3)
        ]
        records.append({
            "delta": delta,
            "coefficient_1": [kernel.coefficient(1).real.item(), kernel.coefficient(1).imag.item()],
            "coefficient_2": [kernel.coefficient(2).real.item(), kernel.coefficient(2).imag.item()],
            "product_fourier_error_by_derivative": errors,
            "product_tail_bound_at_span_0_45": kernel.product_tail_bound(0.45),
            "fourier_tail_bound_at_span_0_45": kernel.fourier_tail_bound(0.45, 256),
            "sampled_divisor_clearance": kernel.divisor_clearance(points),
        })
    return {"status": "floating-point identity check; not an interval certificate", "records": records}


if __name__ == "__main__":
    print(json.dumps(self_check(), indent=2))
