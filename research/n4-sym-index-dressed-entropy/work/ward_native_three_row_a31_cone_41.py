"""Uniform positive cone for (a,3,1), a>=3, with exact proof artifacts.

The arm is symbolic.  Finite checks are only the bases of the proved
coefficient-region partition and its two small normalization boundaries.
"""

from math import factorial
from pathlib import Path
import json

import sympy as s

from ward_native_cone_potential_39 import serializable, solve as cone_solve


ROOT = Path(__file__).resolve().parent
d, h, t, u, x, m = s.symbols("d h t u x m")
DOMAIN = s.QQ.frac_field(h)


def clean(poly):
    return sum(s.cancel(c) * d**e[0]
               for e, c in s.Poly(s.expand(poly), d).terms())


def add(*sequences):
    out = {}
    for sequence in sequences:
        for mode, value in sequence.items():
            out[mode] = out.get(mode, 0) + value
    return {mode: clean(value) for mode, value in out.items() if value != 0}


def shift(sequence, amount):
    return {mode: clean(h**(mode * amount) * value.subs(d, d + amount))
            for mode, value in sequence.items()}


def multiply_qinteger(sequence):
    """Multiply a sequence by [d+1]_h, retaining t=h^d symbolically."""
    return add({mode: value / (1-h) for mode, value in sequence.items()},
               {mode+1: -h * value / (1-h)
                for mode, value in sequence.items()})


def at_zero(sequence):
    return s.cancel(sum(value.subs(d, 0) for value in sequence.values()))


def solve_sequence(forcing, j, initial):
    """Solve f_d-h^j f_(d-1)=forcing_d as an exponential-polynomial."""
    out = {}
    for mode, value in forcing.items():
        remainder = clean(value)
        degree = s.degree(remainder, d)
        if degree is s.S.NegativeInfinity:
            continue
        particular = 0
        ratio = h**(j-mode)
        for power in range(int(degree), -1, -1):
            coefficient = s.Poly(remainder, d).coeff_monomial(d**power)
            exponent = power if mode != j else power+1
            multiplier = (s.cancel(coefficient / (1-ratio)) if mode != j
                          else s.cancel(coefficient / (power+1)))
            term = multiplier * d**exponent
            particular += term
            remainder = clean(remainder - term + ratio * term.subs(d, d-1))
        assert s.cancel(remainder) == 0
        out[mode] = clean(particular)
    out[j] = clean(out.get(j, 0) + initial - at_zero(out))
    assert s.cancel(at_zero(out)-initial) == 0
    return out


def two_row_sequence():
    """V_(b+d,b)/([b]! [d]!), for the four necessary lower-row sizes."""
    vectors = [{0: [{0: 1/(1+h)}, {0: h/(1+h)}]}]
    for b in range(1, 5):
        previous = vectors[-1]
        current = {}
        for j in range(b+1):
            entries = []
            for component in range(2):
                old = add(previous.get(j, [{}, {}])[component],
                          previous.get(j-1, [{}, {}])[component])
                forcing = multiply_qinteger(shift(old, 1))
                if b == 1:
                    initial = int((component == 0 and j == 1)
                                  or (component == 1 and j == 0))
                else:
                    initial = at_zero(shift(old, 1))
                entries.append(solve_sequence(forcing, j, initial))
            current[j] = entries
        vectors.append(current)
        print(f"Exact two-row sequence b={b} derived.", flush=True)
    return vectors


def polynomial(value):
    return s.Poly(value, d, t, u, domain=DOMAIN)


def two_row_expression(vectors, b, component, amount=0):
    return s.Add(*(u**j * t**mode * value
                   for j, entries in vectors[b].items()
                   for mode, value in shift(entries[component], amount).items()))


def derive_vector(vectors):
    """Native one-box Pieri, divided by [d]!/(1+h), a=d+3."""
    X3 = [polynomial(two_row_expression(vectors, 3, e)) for e in range(2)]
    X4 = [polynomial(two_row_expression(vectors, 4, e)) for e in range(2)]

    def shifted(value, amount):
        return polynomial(value.as_expr().subs(
            {d: d+amount, t: h**amount*t}, simultaneous=True))

    F = X3[0] + X3[1]
    common = polynomial((1-h**3*t*u**2)*(1-h**3*u)*(1-t*u))
    first = polynomial((1-u)*(1-t*u**2)*(1-h*t)/(1-h)*(1-h**3*u))
    second = polynomial((1-u)*(1-h)*(1+h+h**2+h**3)*(1-h**3*t*u**2))
    mixed_divisor = polynomial((1-t*u)*(1-h**3*t*u))
    result = []
    for component in range(2):
        numerator = ((polynomial(d+5)*X3[component]+F)*common
                     - first*shifted(X3[component], 1)
                     - second*shifted(X4[component], -1))
        quotient = numerator.exquo(mixed_divisor)
        value = quotient * polynomial((1+h)**2/(1-h))
        assert value.degree_list() == (4, 3, 5)
        result.append(value)
    print("Complete mixed Pieri denominator canceled exactly.", flush=True)
    return result, X3


def layer(value, j):
    return s.Add(*(coefficient*d**pd*t**pt
                   for (pd, pt, pu), coefficient in value.terms() if pu == j))


def rho(value, degree_offset=7):
    return s.cancel(t**3*h**degree_offset*value.subs(
        {h: 1/h, t: 1/t}, simultaneous=True))


def gauge(A, B):
    AA = [layer(A, j) for j in range(6)]
    DD = [layer(B-h*A, j) for j in range(6)]
    S0 = s.cancel(DD[0])
    S1 = s.cancel((h+h**3+h**2*t)*S0)
    middle = s.cancel(2*h**2*t*S0)
    SS = [S0, S1, s.cancel(middle+rho(middle)), rho(S1), rho(S0)]
    CC = [s.S.Zero] + [s.cancel((DD[j]-SS[j]+h*SS[j-1])/(1-h))
                           for j in range(1, 5)] + [s.S.Zero]
    RR = [s.cancel(AA[j]-CC[j]-(SS[j-1] if j else 0)) for j in range(6)]
    assert s.cancel(DD[5]+h*SS[4]) == 0
    assert s.cancel(CC[4]-rho(CC[1])) == 0
    assert s.cancel(CC[3]-rho(CC[2])) == 0
    for j in range(3):
        assert s.cancel(RR[5-j]-rho(RR[j], 6)) == 0
    fullC = sum(value*u**j for j, value in enumerate(CC))
    fullR = sum(value*u**j for j, value in enumerate(RR))
    fullS = sum(value*u**j for j, value in enumerate(SS))
    assert polynomial(fullC+fullR+u*fullS) == A
    assert polynomial(fullC+h*fullR+fullS) == B
    return SS, CC, RR


def binomial_polynomial(value, order):
    return s.prod(value-j for j in range(order))/factorial(order)


def prepare(value):
    numerator, denominator = s.fraction(value)
    constant, factors = s.factor_list(denominator)
    r = e = 0
    for factor, power in factors:
        if factor == h-1:
            r = power
        elif factor == h:
            e = power
        else:
            raise AssertionError(factor)
    grouped = {}
    for (pd, pt, ph), coefficient in s.Poly(numerator, d, t, h).terms():
        key = (pt, ph-e)
        grouped[key] = grouped.get(key, 0)+coefficient*d**pd
    return constant*(-1)**r, r, e, grouped, numerator, denominator


def prove_primitive(name, value, boundary=14):
    constant, r, e, grouped, numerator, denominator = prepare(value)
    floor = 2*boundary+3
    assert all(abs(offset) <= boundary for mode, offset in grouped)
    assert all(0 <= mode <= 3 for mode, offset in grouped)

    # Complete h=1 cancellation, before selecting any integer arm.
    for order in range(r):
        total = sum(coefficient*binomial_polynomial(mode*d+offset+e, order)
                    for (mode, offset), coefficient in grouped.items())
        assert s.expand(total) == 0

    # Lower support and the full upper support, uniformly for d>=2.
    upper_offset = 6 if name.startswith("R") else 7
    for (mode, offset), coefficient in grouped.items():
        assert 2*mode+offset >= 0
        assert 2*(3-mode)+upper_offset-offset+r >= 0

    regions = []

    def coefficient_region(level, offset=None, bulk=False):
        geometric_degree = level*d+(boundary+1+x if bulk else offset)
        total = 0
        for (mode, shift_h), coefficient in grouped.items():
            active = (mode <= level if bulk else
                      mode < level or (mode == level and shift_h <= offset))
            # Verify the complete active-shift condition over the cell.
            margin = geometric_degree-mode*d-shift_h
            substitution = floor-1+x+m if bulk else floor+m
            check = margin if active else -margin-1
            check = s.Poly(s.expand(check.subs(d, substitution)), x, m)
            assert all(c >= 0 for c in check.coeffs())
            if active:
                total += coefficient*binomial_polynomial(margin+r-1, r-1)
        substitution = floor-1+x+m if bulk else floor+m
        result = s.Poly(s.expand(total.subs(d, substitution)/constant), x, m)
        assert all(c >= 0 for c in result.coeffs()), (name, level, offset)
        regions.append({"level": level, "offset": offset, "bulk": bulk,
                        "gap_substitution": str(substitution),
                        "degree_substitution": str(geometric_degree.subs(d, substitution)),
                        "coefficient_polynomial": str(result.as_expr())})

    for level in range(4):
        low = 0 if level == 0 else -boundary
        high = 7 if level == 3 else boundary
        for offset in range(low, high+1):
            coefficient_region(level, offset)
        if level < 3:
            coefficient_region(level, bulk=True)
    assert len(regions) == 98

    # Necessary finite bases joining the uniform cells, not a sampled inference.
    bases = {}
    for gap in range(2, floor):
        result = s.Poly(s.cancel(value.subs({d: gap, t: h**gap})), h)
        assert all(c >= 0 for c in result.coeffs()), (name, gap)
        assert result.degree() <= 3*gap+upper_offset
        bases[str(gap)] = [str(result.nth(j)) for j in range(result.degree()+1)]
    print(f"{name}: {len(regions)} uniform regions and {len(bases)} bases proved.", flush=True)
    return {"expression": str(value), "numerator": str(numerator),
            "denominator": str(s.factor(denominator)),
            "h1_cancellation_order": r, "support_proved": True,
            "uniform_gap_floor": floor, "regions": regions, "bases": bases}


def sparse(value):
    return {monomial: int(coefficient)
            for monomial, coefficient in s.Poly(value, h, u).terms()}


def small_boundary(SS, CC, RR, X3):
    # a=4: restore the actual factor [1]!/[2]=1/(1+h).
    a4 = {}
    for name, entries in (("S", SS), ("C", CC), ("R", RR)):
        output = []
        for value in entries:
            result = s.Poly(s.cancel(value.subs({d: 1, t: h})/(1+h)), h)
            assert all(c >= 0 for c in result.coeffs())
            output.append(str(result.as_expr()))
        a4[name] = output

    # a=3: the direct one-box Pieri boundary has no (3,4) branch.
    factor = (1+h)*(1+h+h**2)
    V33 = [s.cancel(factor*entry.as_expr().subs({d: 0, t: 1})) for entry in X3]
    V43 = [s.cancel(factor*entry.as_expr().subs({d: 1, t: h})) for entry in X3]
    F33 = sum(V33)
    V331 = [s.cancel(((1-h**3*u**2)*(5*old+F33)-(1-u**2)*new)/(1-h**3))
            for old, new in zip(V33, V43)]
    result = cone_solve(*(sparse(value) for value in V331))
    assert result["feasible"]
    print("The a=3 and a=4 normalization boundaries are complete.", flush=True)
    return {"a4": a4,
            "a3": {"A": str(V331[0]), "B": str(V331[1]),
                   "derivation": "Direct one-box Pieri from (3,3)",
                   "cone": serializable(result)}}


def main():
    vectors = two_row_sequence()
    (A, B), X3 = derive_vector(vectors)
    SS, CC, RR = gauge(A, B)
    primitives = {"S0": SS[0], "C1": CC[1], "C2": CC[2],
                  "R0": RR[0], "R1": RR[1], "R2": RR[2]}
    proof = {name: prove_primitive(name, value) for name, value in primitives.items()}
    boundary = small_boundary(SS, CC, RR, X3)
    output = {
        "family": "(a,3,1), a>=3, and transposes",
        "substitution": "d=a-3, t=h^d",
        "normalization": "V_(a,3,1) divided by [d]_h!/(1+h), d>=2",
        "vector": {"A": str(A.as_expr()), "B": str(B.as_expr())},
        "gauge": {"S": [str(v) for v in SS],
                  "C": [str(v) for v in CC], "R": [str(v) for v in RR]},
        "polynomial_vector_and_reciprocity_identities": True,
        "primitive": proof, "small_boundary": boundary,
        "uniform_regions": 588, "base_gap_interval": [2, 30],
        "method": "Exact symbolic recurrences, Pieri cancellation, complete coefficient regions, and necessary finite bases",
    }
    destination = ROOT / "ward_native_three_row_a31_cone_41.json"
    destination.write_text(json.dumps(output, indent=2)+"\n")
    print(f"Saved complete certificate: {destination.name}", flush=True)


if __name__ == "__main__":
    main()
