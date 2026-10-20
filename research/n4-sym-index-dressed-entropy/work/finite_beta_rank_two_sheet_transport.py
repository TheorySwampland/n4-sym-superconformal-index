"""Track the two unknown sheets of the physical degree-three Bethe map.

Run with:
    uv run --with mpmath python <this-file> [--steps 4096] [--output <path>]

The calculation is exploratory high-precision continuation, not interval
certification. The known physical sheet is factored out of the exact cubic.
"""

import argparse
import json
from pathlib import Path

import mpmath as mp


def text_complex(value, digits=35):
    return {"real": mp.nstr(mp.re(value), digits), "imag": mp.nstr(mp.im(value), digits)}


class PhysicalCubic:
    def __init__(self, delta):
        self.beta = mp.pi / mp.sqrt(15)
        self.L = -self.beta - mp.pi * 1j / 5
        self.omega = 2 * mp.pi * 1j / self.L
        self.tau = -self.omega
        self.q = mp.exp(2 * mp.pi * 1j * self.tau)
        self.coefficients = [
            (n, self.q**n / (1 - self.q**n)) for n in range(1, 16)
        ]
        e4 = 1 + 240 * sum(n**3 * c for n, c in self.coefficients)
        e6 = 1 - 504 * sum(n**5 * c for n, c in self.coefficients)
        self.g2 = 4 * mp.pi**4 * e4 / 3
        self.g3 = 8 * mp.pi**6 * e6 / 27
        self.delta = delta
        self.A = (-delta / 2 - 4j * mp.pi / 5) / self.L
        self.XA, self.YA = self.point(self.A)
        self.slope = (6 * self.XA**2 - self.g2 / 2) / self.YA
        self.intercept = self.YA - self.slope * self.XA

    def reduce(self, u):
        u -= mp.nint(mp.im(u) / mp.im(self.tau)) * self.tau
        return u - mp.nint(mp.re(u))

    def point(self, u):
        u = self.reduce(u)
        sin = mp.sin(mp.pi * u)
        cos = mp.cos(mp.pi * u)
        x = mp.pi**2 / sin**2 - mp.pi**2 / 3
        x += 8 * mp.pi**2 * sum(
            n * c * (1 - mp.cos(2 * mp.pi * n * u))
            for n, c in self.coefficients
        )
        y = -2 * mp.pi**3 * cos / sin**3
        y += 16 * mp.pi**3 * sum(
            n**2 * c * mp.sin(2 * mp.pi * n * u)
            for n, c in self.coefficients
        )
        return x, y

    def multiplier(self, u):
        x, y = self.point(u)
        tangent = self.slope * x + self.intercept
        return (tangent - y) / (tangent + y)

    def unknown_discriminant(self, u):
        x, y = self.point(u)
        tangent = self.slope * x + self.intercept
        k = (tangent - y) / (tangent + y)
        c = (1 - k) / (1 + k)
        b2 = x - c**2 * self.slope**2 / 4
        b1 = (
            x**2
            - c**2 * self.slope**2 * x / 4
            - self.g2 / 4
            - c**2 * self.slope * self.intercept / 2
        )
        return b2**2 - 4 * b1, k, b2

    def branch_value(self):
        m = self.slope
        b = self.intercept
        a = self.XA
        c1 = 6 * b + 2 * m * a
        c0 = m * self.g2 / 2 + 6 * b * a + 2 * m * a**2
        radical = mp.sqrt(c1**2 - 8 * m * c0)
        result = []
        for x in [(-c1 + radical) / (4 * m), (-c1 - radical) / (4 * m)]:
            y = mp.sqrt(4 * x**3 - self.g2 * x - self.g3)
            tangent = m * x + b
            k = (tangent - y) / (tangent + y)
            if abs(k) > 1:
                k = 1 / k
            result.append(k)
        return result


def winding(values):
    angle = 0
    largest = 0
    for previous, current in zip(values, values[1:]):
        increment = mp.arg(current / previous)
        angle += increment
        largest = max(largest, abs(increment))
    return angle / (2 * mp.pi), largest


def transport(model, steps, radius_fraction):
    # A radial displacement avoids the algebraic k=-1 chart pole. It stays
    # outside the nearest physical Bethe zero when 0 < fraction < 1/2.
    logarithmic_radius = -model.delta * radius_fraction
    data = [
        model.unknown_discriminant(
            logarithmic_radius / model.L
            + model.omega * (mp.mpf("0.5") + mp.mpf(j) / steps)
        )
        for j in range(steps + 1)
    ]
    discriminants = [entry[0] for entry in data]
    multipliers = [entry[1] for entry in data]
    dw, max_dstep = winding(discriminants)
    kw, max_kstep = winding(multipliers)
    inside = model.branch_value()
    branch_winding = []
    for k in inside:
        wi, jump = winding([value - k for value in multipliers])
        wo, outside_jump = winding([value - 1 / k for value in multipliers])
        branch_winding.append(
            {
                "inside": text_complex(k),
                "inside_modulus": mp.nstr(abs(k), 25),
                "physical_image_winding_inside": mp.nstr(wi, 25),
                "physical_image_winding_reciprocal": mp.nstr(wo, 25),
                "largest_argument_step_inside": mp.nstr(jump, 15),
                "largest_argument_step_reciprocal": mp.nstr(outside_jump, 15),
            }
        )
    return {
        "delta": mp.nstr(model.delta, 25),
        "steps": steps,
        "radius_fraction": mp.nstr(radius_fraction, 15),
        "known_sheet": "physical A half-period",
        "unknown_sheet_discriminant_winding": mp.nstr(dw, 25),
        "unknown_sheets_exchange": int(mp.nint(dw)) % 2 == 1,
        "physical_multiplier_winding": mp.nstr(kw, 25),
        "largest_discriminant_argument_step": mp.nstr(max_dstep, 15),
        "largest_multiplier_argument_step": mp.nstr(max_kstep, 15),
        "minimum_unknown_discriminant_modulus": mp.nstr(
            min(abs(v) for v in discriminants), 25
        ),
        "branch_value": branch_winding,
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--delta", nargs="+", default=["0.01"])
    parser.add_argument("--steps", type=int, default=4096)
    parser.add_argument("--precision", type=int, default=70)
    parser.add_argument("--radius-fraction", default="0.125")
    parser.add_argument("--output")
    args = parser.parse_args()
    mp.mp.dps = args.precision
    result = {
        "status": "exploratory, not interval-certified",
        "precision": args.precision,
        "result": [
            transport(
                PhysicalCubic(mp.mpf(delta)),
                args.steps,
                mp.mpf(args.radius_fraction),
            )
            for delta in args.delta
        ],
    }
    body = json.dumps(result, indent=2) + "\n"
    if args.output:
        Path(args.output).write_text(body)
    print(body)


if __name__ == "__main__":
    main()
