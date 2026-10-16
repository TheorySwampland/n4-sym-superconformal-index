"""Probe the full repeated-p1 Ward diagonal near q = u = i.

Run with uv run --with mpmath python <this-file> [options].
The spectral projector identity sum is printed to diagnose lost precision.
"""

import argparse
import json
import mpmath as mp


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--degree', type=int, default=20)
    parser.add_argument('--epsilon', type=str, default='0.01')
    parser.add_argument('--precision', type=int, default=100)
    parser.add_argument('--rho', type=str, default='0.25')
    args = parser.parse_args()
    mp.mp.dps = args.precision
    eps = mp.mpf(args.epsilon)
    q = mp.j * (1 - eps)
    u = mp.j * (1 - 2 * eps)
    t = 1 / u
    chi = (1 - q) / (1 - t)
    rho = mp.mpf(args.rho)
    phases = [mp.exp(mp.j * mp.pi * k / 4) for k in range(8)]
    xis = [rho * phase for phase in phases]
    qp = [q**k for k in range(args.degree + 2)]
    tp = [t**k for k in range(args.degree + 2)]
    up = [u**k for k in range(args.degree + 2)]
    prev = {(): mp.mpc(1)}
    for d in range(1, args.degree + 1):
        coeff = {}
        for nu, value in prev.items():
            for j in range(len(nu) + 1):
                nj = nu[j] if j < len(nu) else 0
                if j and nu[j - 1] == nj:
                    continue
                lam = list(nu)
                if j == len(nu):
                    lam.append(1)
                else:
                    lam[j] += 1
                weight = mp.mpc(1)
                for i in range(j):
                    gap, distance = nu[i] - nj, j - i
                    weight *= ((1 - qp[gap] * tp[distance - 1])
                               * (1 - qp[gap - 1] * tp[distance + 1])
                               / ((1 - qp[gap] * tp[distance])
                                  * (1 - qp[gap - 1] * tp[distance])))
                key = tuple(lam)
                coeff[key] = coeff.get(key, mp.mpc(0)) + value * weight
        total = mp.mpc(0)
        absolute = mp.mpf(0)
        diagonals = [mp.mpc(0) for _ in xis]
        for lam, value in coeff.items():
            b = mp.mpc(1)
            eigen = [mp.mpc(1) for _ in xis]
            for i, row in enumerate(lam):
                for j in range(row):
                    arm = row - j - 1
                    leg = sum(1 for k in range(i + 1, len(lam)) if lam[k] > j)
                    b *= ((1 - qp[arm] * tp[leg + 1])
                          / (1 - qp[arm + 1] * tp[leg]))
                    cell = qp[j] * up[i]
                    for k, xi in enumerate(xis):
                        eigen[k] *= (1 - xi * cell) / (1 - xi * q * u * cell)
            weight = value**2 / (b * mp.factorial(d) * chi**d)
            total += weight
            absolute += abs(weight)
            for k in range(len(xis)):
                diagonals[k] += weight * eigen[k]
        maximum = max(abs(x) for x in diagonals)
        print(json.dumps({
            'd': d,
            'partitions': len(coeff),
            'identity_error': mp.nstr(abs(total - 1), 8),
            'projector_mass_log': mp.nstr(mp.log(absolute), 12),
            'max_diagonal_log': mp.nstr(mp.log(maximum), 12),
            'max_phase': max(range(len(xis)), key=lambda k: abs(diagonals[k])),
            'diagonal_real_xi': [mp.nstr(mp.re(diagonals[0]), 15), mp.nstr(mp.im(diagonals[0]), 15)]
        }), flush=True)
        prev = coeff


if __name__ == '__main__':
    main()
