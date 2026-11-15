# /// script
# dependencies = ["numpy", "scipy"]
# ///
"""Actual central-source diagnostic for the exponentially normalized wall response.

Uses the exact horizon quotient; it does not subtract two large responses.
This is ordinary floating-point convergence evidence, not an error certificate.
"""

import argparse
import cmath
import json
import math
from pathlib import Path

import numpy as np
from scipy.integrate import solve_ivp


def origin_series(x, w, k, sign, count=14):
    q2 = w*w + k*k
    coeff = [1.0]
    for n in range(1, count + 1):
        value = sign*k*k*coeff[n-1]
        if n >= 2:
            value -= (8*(n-2)*(n-1)+3)*coeff[n-2]
        if n >= 3:
            value += sign*q2*coeff[n-3]
        if n >= 4:
            value -= (4*(n-4)*(n-2)+3)*coeff[n-4]
        coeff.append(value/(4*n*n))
    f = sum(c*x**(2*n) for n, c in enumerate(coeff))
    fp = sum(2*n*coeff[n]*x**(2*n-1) for n in range(1, len(coeff)))
    return f, fp


def boundary_pair(x, w, k, sign, count=26):
    q2 = w*w + k*k
    normal = [0.0, 1.0]
    logarithm = [0.0, -sign*q2/2]
    source = [1.0, 0.0]
    for n in range(2, count + 1):
        d = 1+2*n
        aa = 4*n*(n-1)

        def numerator(coeff):
            value = sign*q2*coeff[n-1]
            if n >= 2:
                prev = d-4
                value -= (2*prev*(prev-2)+3)*coeff[n-2]
            if n >= 3:
                value += sign*k*k*coeff[n-3]
            if n >= 4:
                value -= (d-8)**2*coeff[n-4]
            return value

        normal.append(numerator(normal)/aa)
        logarithm.append(numerator(logarithm)/aa)
        value = numerator(source)+(2*d-4)*logarithm[n]
        if n >= 2:
            value += (4*(d-4)-4)*logarithm[n-2]
        if n >= 4:
            value += 2*(d-8)*logarithm[n-4]
        source.append(value/aa)
    logx = math.log(x)
    s = sp = nrm = nrmp = 0.0
    for n in range(count+1):
        d = 1+2*n
        power = x**(-d)
        sc = source[n]+logarithm[n]*logx
        s += sc*power
        sp += (-d*sc+logarithm[n])*power/x
        nrm += normal[n]*power
        nrmp -= d*normal[n]*power/x
    return s, sp, nrm, nrmp


def coefficient(w, k, sign, rtol, radius_factor, count):
    start = min(1e-3, 0.05/(1+math.hypot(w, k)))
    end = max(8.0, radius_factor*(1+math.hypot(w, k)))
    initial = origin_series(start, w, k, sign)

    def rhs(x, y):
        f, fp = y
        xx = x**4
        p = x*(1+xx)
        pp = 1+5*xx
        potential = sign*(k*k*x+w*w*x**5/(1+xx))-3*x**3
        return [fp, (potential*f-pp*fp)/p]

    solved = solve_ivp(rhs, (start, end), initial, method="DOP853",
                       rtol=rtol, atol=rtol*1e-3)
    if not solved.success:
        raise RuntimeError(solved.message)
    s, sp, n, np_ = boundary_pair(end, w, k, sign, count)
    matrix = np.array([[end*s, end**3*n], [end**2*sp, end**4*np_]])
    a, scaled_b = np.linalg.solve(matrix,
                                  [end*solved.y[0, -1], end**2*solved.y[1, -1]])
    return float(a), float(scaled_b*end**2), solved.nfev


def evaluate(w, t, args):
    k = t*w**(1/3)
    a, b, positive_calls = coefficient(w, k, 1, args.rtol, args.radius_factor, args.order)
    am, bm, negative_calls = coefficient(w, k, -1, args.rtol, args.radius_factor, args.order)
    q2 = w*w+k*k
    omega = cmath.exp(1j*math.pi/4)*w
    qh = cmath.exp(-math.pi*omega/2)
    delta = qh*(1j*(bm+am*b/a)+math.pi*q2*am/4)/(a-1j*qh*am)
    odd = -math.pi**2*delta.imag/2
    normalized = odd*math.exp(math.pi*w/math.sqrt(2))/(w*w)
    return dict(W=w, t=t, K=k, a=a, a_minus=am, m_plus=b/a, b_minus=bm,
                odd=odd, normalized_odd=normalized, phase=math.pi*w/(2*math.sqrt(2)),
                positive_calls=positive_calls, negative_calls=negative_calls)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--frequencies", default="8,12,16,24,32,48,64")
    parser.add_argument("--momenta", default="0,1,2")
    parser.add_argument("--rtol", type=float, default=2e-11)
    parser.add_argument("--radius-factor", type=float, default=3.0)
    parser.add_argument("--order", type=int, default=26)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    rows = [evaluate(w, t, args) for t in map(float, args.momenta.split(","))
            for w in map(float, args.frequencies.split(","))]
    result = dict(configuration={k: v for k, v in vars(args).items() if k != "output"},
                  data=rows, former_zero_momentum_candidate=math.pi**3/2,
                  corrected_zero_momentum_limit=math.pi**3/4)
    if args.output:
        args.output.write_text(json.dumps(result, indent=2)+"\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
