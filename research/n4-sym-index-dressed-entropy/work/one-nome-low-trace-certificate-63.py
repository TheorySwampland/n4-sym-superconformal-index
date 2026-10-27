# /// script
# dependencies = ["python-flint"]
# ///
"""Outward finite-feature certificate for the full |mu_1| <= 2/5 sector.

Every radius is covered by interval arithmetic. The dual family is explicit;
no optimizer result, sampled maximum, or sampled matrix test is a certificate.
All omitted source modes and Fourier fit errors are bounded analytically.
"""

import argparse
import json
import math
import time
from fractions import Fraction
from pathlib import Path

from flint import acb, arb, arb_mat, ctx


def exact(value):
    value = Fraction(str(value))
    return arb(value.numerator) / value.denominator


def upper(value):
    return abs(value).upper()


def positive_power(value, power):
    lo = value.lower() if value.lower() > 0 else arb(0)
    return (lo**power).union(value.upper()**power)


def lower_minimum(first, second):
    if first < second:
        return first
    if second < first:
        return second
    return first.union(second).lower()


def upper_maximum(first, second):
    if first > second:
        return first
    if second > first:
        return second
    return first.union(second).upper()


def phase_i(power):
    return [acb(1), acb(0, 1), acb(-1), acb(0, -1)][power % 4]


def modified_tail(order, argument):
    """Sum_{j >= order} I_j(x), bounded by a factorial majorant."""
    x = upper(argument)
    ratio = x / (2 * (order + 1))
    if not ratio < 1:
        raise ArithmeticError("Bessel tail ratio must be below one")
    first = (x / 2)**order / math.factorial(order)
    first *= (x*x / (4 * (order + 1))).exp()
    return first / (1 - ratio)


class Certificate:
    def __init__(self):
        self.drive = arb(2) / 5
        self.radius = arb(2) / 5
        self.sigma = arb(9999) / 10000
        self.heat = arb(1) / 10000
        self.ell = arb(1) / 17
        self.head, self.cutoff, self.potential_cutoff = 16, 24, 96
        self.alpha = exact("0.3209109977740863")
        self.beta = exact("-1.6732632256093569")
        self.dimension = 2 * (self.cutoff - 1)
        self.scales = {k: (self.sigma**k / (2*k)).sqrt()
                       for k in range(2, self.cutoff + 1)}
        family_path = Path(__file__).with_name("one-nome-hybrid-sector-family-63.json")
        self.family_text = json.loads(family_path.read_text(), parse_float=str)["reference_moments"]
        self.family = [exact(value) for value in self.family_text]
        self.source = []
        H = [[arb(0) for _ in range(4*self.head)] for _ in range(4*self.head)]
        for m in range(1, self.head + 1):
            pm = acb(-arb(m)/17, m*self.alpha).exp()
            qm = acb(-50*arb(m)/17, m*(3*self.beta-self.alpha)).exp()
            xm = acb(-m, m*self.beta).exp()
            gm = -qm/(1-qm) + (3*xm-3*xm*xm)/((1-pm)*(1-qm))
            self.source.append(gm)
            c, d = gm.real/(2*m), gm.imag/(2*m)
            block = [[0, 0, c, -d], [0, 0, -d, -c],
                     [c, -d, 0, 0], [-d, -c, 0, 0]]
            for i in range(4):
                for j in range(4):
                    H[4*(m-1)+i][4*(m-1)+j] = arb(block[i][j])
        self.H = arb_mat(H)
        self.identity = arb_mat([[int(i == j) for j in range(self.dimension)]
                                 for i in range(self.dimension)])
        self.green = []
        for m in range(1, 13):
            ky = -17*self.alpha*m
            lam = m*m + ky*ky
            weight = 17*(-self.heat*lam).exp()/lam
            self.green.append((m, ky, weight))

    def fit(self, r):
        b = self.drive*r
        B = [[arb(0) for _ in range(self.dimension)] for _ in range(4*self.head)]
        cvec = [[arb(0)] for _ in range(4*self.head)]
        error = arb(0)
        for m in range(1, self.head + 1):
            x = m*b
            # I_n is nonnegative and increasing on x >= 0.
            low = x.lower() if x.lower() > 0 else arb(0)
            high = x.upper()
            iv = [low.bessel_i(n).union(high.bessel_i(n))
                  for n in range(self.cutoff+m+1)]
            plus = [phase_i(k-m)*iv[abs(k-m)]
                    for k in range(-self.cutoff, self.cutoff+1)]
            for sign, coefficients in enumerate([plus, plus[::-1]]):
                row = 4*(m-1)+2*sign
                constant = coefficients[self.cutoff]
                cosine = coefficients[self.cutoff+1]+coefficients[self.cutoff-1]
                value = constant + cosine*r
                cvec[row][0], cvec[row+1][0] = value.real, value.imag
                for k in range(2, self.cutoff+1):
                    cc = (coefficients[self.cutoff+k]+coefficients[self.cutoff-k])/self.scales[k]
                    ss = acb(0, 1)*(coefficients[self.cutoff+k]-coefficients[self.cutoff-k])/self.scales[k]
                    B[row][2*(k-2)], B[row][2*(k-2)+1] = cc.real, ss.real
                    B[row+1][2*(k-2)], B[row+1][2*(k-2)+1] = cc.imag, ss.imag
            residual = modified_tail(self.cutoff+1-m, x) + modified_tail(self.cutoff+1+m, x)
            error += abs(self.source[m-1])/m*(2*x.exp()*residual+residual*residual)
        B, c = arb_mat(B), arb_mat(cvec)
        BtH = B.transpose()*self.H
        A = self.identity-BtH*B
        linear = BtH*c
        constant = (c.transpose()*self.H*c)[0, 0]
        margins = []
        for i in range(self.dimension):
            value = A[i, i]
            for j in range(self.dimension):
                if i != j:
                    value -= abs(A[i, j])
            margins.append(value.lower())
        margin = margins[0]
        for value in margins[1:]:
            margin = lower_minimum(margin, value)
        return A, linear, constant, error, margin

    def panel(self, left, right):
        r = exact(left).union(exact(right))
        b = self.drive*r
        A, linear, c0, fit_error, margin = self.fit(r)
        moments = [arb(1), r]
        for k, value in enumerate(self.family, 2):
            moments.append(value*positive_power(r/self.radius, k))
        z = arb_mat([[self.scales[k]*moments[k] if parity == 0 else arb(0)]
                     for k in range(2, self.cutoff+1) for parity in range(2)])
        direction = linear-A*z
        zAz = (z.transpose()*A*z)[0, 0]
        coefficients = [arb(0) for _ in range(self.potential_cutoff+1)]
        coefficients[0] += 17*b*b/4
        coefficients[2] -= 17*b*b/4
        for k in range(2, self.cutoff+1):
            coefficients[k] += 2*direction[2*(k-2), 0]*self.scales[k]
        green_square, potential_tail = arb(0), arb(0)
        for m, ky, weight in self.green:
            argument = ky*b
            js = [argument.bessel_j(n) for n in range(self.potential_cutoff+m+1)]

            def J(n):
                return js[n] if n >= 0 else ((-1)**(-n))*js[-n]

            v = J(-m)
            for k in range(1, self.cutoff+1):
                v += moments[k]*(J(k-m)+J(-k-m))
            green_square += weight*v*v
            coefficients[0] -= 2*weight*v*J(-m)
            for k in range(1, self.potential_cutoff+1):
                coefficients[k] -= 2*weight*v*(J(k-m)+J(-k-m))
            potential_tail += 2*weight*abs(v)*(
                modified_tail(self.potential_cutoff+1-m, argument)
                + modified_tail(self.potential_cutoff+1+m, argument))
        # Reflection makes the full potential even exactly: all sine terms
        # vanish algebraically, including the complete source quadratic form.
        ratio = (-1+2*b).exp()
        source_tail = 130*ratio**(self.head+1)/((self.head+1)*(1-ratio))
        constant = (self.ell/24 + b*b*(1+r*r)/8 - self.sigma.log()/4
                    + self.heat/(2*self.ell) - self.sigma*r*r/2
                    + c0 + source_tail + fit_error)
        high_modes = sum((abs(value) for value in coefficients[2:]), arb(0))
        bound = (constant+zAz+green_square+coefficients[1]*r
                 + coefficients[0]+high_modes+potential_tail)
        return {
            "left": str(left), "right": str(right),
            "upper_enclosure": str(bound), "upper_endpoint": str(bound.upper()),
            "gershgorin_lower": str(margin),
            "source_tail": str(source_tail), "fit_error": str(fit_error),
            "potential_fourier_tail": str(potential_tail),
            "potential_high_mode_absolute_sum": str(high_modes),
            "psd_certified": bool(margin > 0),
            "rate_below_3_over_10": bool(bound < arb(3)/10),
        }, bound, margin


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--panels", type=int, default=80)
    parser.add_argument("--max-depth", type=int, default=6)
    parser.add_argument("--precision", type=int, default=160)
    args = parser.parse_args()
    ctx.prec = args.precision
    started = time.monotonic()
    certificate = Certificate()
    queue = [(Fraction(2*i, 5*args.panels), Fraction(2*(i+1), 5*args.panels), 0)
             for i in range(args.panels)][::-1]
    records, failed = [], []
    maximum, minimum = None, None
    evaluations = 0
    while queue:
        left, right, depth = queue.pop()
        record, bound, margin = certificate.panel(left, right)
        evaluations += 1
        if record["psd_certified"] and record["rate_below_3_over_10"]:
            record["subdivision_depth"] = depth
            records.append(record)
            maximum = bound.upper() if maximum is None else upper_maximum(maximum, bound.upper())
            minimum = margin if minimum is None else lower_minimum(minimum, margin)
        elif depth < args.max_depth:
            middle = (left+right)/2
            queue.extend([(middle, right, depth+1), (left, middle, depth+1)])
        else:
            record["subdivision_depth"] = depth
            failed.append(record)
        if evaluations % 20 == 0:
            print(json.dumps({"evaluations": evaluations, "accepted": len(records),
                              "pending": len(queue), "failed": len(failed),
                              "maximum_accepted_upper": str(maximum),
                              "seconds": time.monotonic()-started}), flush=True)
    records.sort(key=lambda row: Fraction(row["left"]))
    coverage = bool(records) and Fraction(records[0]["left"]) == 0
    coverage = coverage and Fraction(records[-1]["right"]) == Fraction(2, 5)
    coverage = coverage and all(Fraction(a["right"]) == Fraction(b["left"])
                                for a, b in zip(records, records[1:]))
    payload = {
        "status": "outward interval certificate" if coverage and not failed else "incomplete interval cover",
        "scope": "The actual canonical phase, complete-source globally deformed cycle, sector |mu_1| <= 2/5 only; no exterior or all-phase estimate.",
        "precision_bits": args.precision,
        "alpha": "0.3209109977740863", "equal_beta": "-1.6732632256093569",
        "ell_p": "1/17", "drive": "2/5", "sector_radius": "2/5",
        "haar_abel_parameter": "9999/10000", "green_heat_time": "1/10000",
        "fast_source_head": certificate.head, "fourier_fit_cutoff": certificate.cutoff,
        "potential_fourier_cutoff": certificate.potential_cutoff,
        "green_features": [{"m": m, "n": 0, "ky": str(ky), "weight": str(weight)}
                           for m, ky, weight in certificate.green],
        "dual_reference_moments_as_exact_decimals": certificate.family_text,
        "initial_panels": args.panels, "evaluations": evaluations,
        "accepted_panels": len(records), "maximum_rate_upper": str(maximum),
        "minimum_gershgorin_lower": str(minimum), "full_radius_cover": coverage,
        "all_panels_below_3_over_10": coverage and not failed,
        "failed_panels": failed, "records": records,
        "elapsed_seconds": time.monotonic()-started,
    }
    output = Path(__file__).with_suffix(".json")
    output.write_text(json.dumps(payload, indent=2)+"\n")
    print(json.dumps({key: payload[key] for key in ["status", "accepted_panels",
                     "maximum_rate_upper", "minimum_gershgorin_lower",
                     "full_radius_cover", "elapsed_seconds"]}), flush=True)
    if not coverage or failed:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
