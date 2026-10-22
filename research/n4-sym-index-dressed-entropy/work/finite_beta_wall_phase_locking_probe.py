"""Finite-theta single-axis recursion, including every hard harmonic.

Exploratory numerical probe; this is not a uniform locking certificate.
The default order-six cover has B**6=A, Z=p0, and quotient nome P=p0**6.
"""

import argparse
import json

import mpmath as mp


def convolution(left, right, order):
    out = [mp.mpc(0) for _ in range(order + 1)]
    for j in range(1, order + 1):
        out[j] = sum(left[i] * right[j - i] for i in range(1, j))
    return out


def run(p0_text, digits, packet_q_text):
    mp.mp.dps = digits
    d = 6
    p0 = mp.mpf(p0_text)
    root = mp.exp(2j * mp.pi / d)
    a = mp.exp(-4j * mp.pi / 5)
    center = [mp.mpc(1), mp.sqrt(p0), mp.sqrt(p0) * mp.exp(mp.pi * 1j / d)]
    terms = int(mp.ceil((digits + 15) / (-mp.log10(p0)))) + 3

    def theta_log_derivative(x, degree):
        value = -mp.polylog(1 - degree, x)
        power = p0
        for _ in range(terms):
            value -= mp.polylog(1 - degree, power * x)
            value -= (-1) ** degree * mp.polylog(1 - degree, power / x)
            power *= p0
        return value

    def derivative(x, nu, degree):
        flavor = a * mp.exp(nu / d)
        shifts = [(flavor**2, 1), (1 / flavor, 2), (1 / flavor**2, -1), (flavor, -2)]
        return sum(weight * theta_log_derivative(shift * x, degree + 1) for shift, weight in shifts)

    def table(nu, degree):
        return {
            (aa, bb, ell): derivative(center[aa] / center[bb] / root**ell, nu, degree)
            for aa in range(3)
            for bb in range(3)
            for ell in range(d)
            if aa != bb or ell != 0
        }

    def block(data, harmonic):
        result = mp.matrix(3, 3)
        for (aa, bb, ell), value in data.items():
            result[aa, aa] += value
            result[aa, bb] -= value * root ** (harmonic * ell)
        return result

    def nodal(nu):
        A = a * mp.exp(nu)
        B = a * mp.exp(nu / d)
        return ((B - A) * (B - A**2) / ((A * B - 1) * (A**2 * B - 1))) ** 2 - p0

    seed = mp.findroot(nodal, (mp.sqrt(p0), mp.sqrt(p0) * (1 + 1j)))
    crossing = mp.findroot(lambda nu: mp.det(block(table(nu, 0), 1)), (seed, seed * (1 + mp.mpf('0.001'))))
    packet_q = mp.mpf(packet_q_text)
    quotient_nome = p0**d
    quotient_flavor = a * mp.exp(crossing)

    def theta(x):
        power = mp.mpc(1)
        value = mp.mpc(1)
        for _ in range(terms):
            value *= (1 - power * x) * (1 - quotient_nome * power / x)
            power *= quotient_nome
        return value

    if packet_q:
        def fused_multiplier(x):
            return theta(quotient_flavor**2 * x) * theta(x / quotient_flavor)**2 / (theta(x / quotient_flavor**2) * theta(quotient_flavor * x)**2)

        center[1] *= mp.exp(packet_q)
        fiber_value = fused_multiplier(center[1]**(-d))
        base_third = center[2]
        third_shift = mp.findroot(lambda shift: mp.log(fused_multiplier((center[1] / (base_third * mp.exp(shift)))**d) / fiber_value), packet_q)
        center[2] *= mp.exp(third_shift)
    data = [table(crossing, degree) for degree in range(d - 1)]
    mass = block(data[0], 1)
    # Null vector with first coordinate one, using the two regular lower rows.
    tail = mp.lu_solve(mp.matrix([[mass[i, j] for j in (1, 2)] for i in (1, 2)]), mp.matrix([-mass[i, 0] for i in (1, 2)]))
    vectors = {1: mp.matrix([1, tail[0], tail[1]])}

    def nonlinear(order):
        result = mp.matrix(3, 1)
        for aa, bb, ell in data[0]:
            delta = [mp.mpc(0)] * (order + 1)
            for harmonic, vector in vectors.items():
                if harmonic < order:
                    delta[harmonic] = vector[aa] - root ** (harmonic * ell) * vector[bb]
            power = delta
            for degree in range(2, order + 1):
                power = convolution(power, delta, order)
                result[aa] += data[degree - 1][aa, bb, ell] * power[order] / mp.factorial(degree)
        return result

    hard_inverse = []
    for harmonic in range(2, d - 1):
        matrix = block(data[0], harmonic)
        hard_inverse.append(mp.norm(matrix ** -1, mp.inf))
        vectors[harmonic] = mp.lu_solve(matrix, -nonlinear(harmonic))
    obstruction = nonlinear(d - 1)
    gamma = sum(vectors[1][aa] * obstruction[aa] for aa in range(3))
    probe = mp.mpc('1.3', '0.2')
    log_q1 = mp.mpc(0)
    log_q2 = mp.mpc(0)
    for aa in range(3):
        for ell in range(d):
            point = probe / (center[aa] * root**ell)
            first = vectors[1][aa] * root**ell
            second = vectors[2][aa] * root**(2 * ell)
            log_q1 -= first * theta_log_derivative(point, 1)
            log_q2 += -second * theta_log_derivative(point, 1) + first**2 * theta_log_derivative(point, 2) / 2
    q2_ratio = log_q2 + log_q1**2 / 2
    quotient_center = [point**d for point in center]
    euler_sq = mp.fprod((1 - quotient_nome**j)**2 for j in range(1, terms + 1))

    def q_sections(point):
        quotient_point = point**d
        q0 = mp.fprod(theta(quotient_point / item) for item in quotient_center)
        q1 = d * point * euler_sq / theta(p0) * sum(
            vectors[1][aa] / center[aa] * theta(p0 * quotient_point / quotient_center[aa])
            * mp.fprod(theta(quotient_point / quotient_center[bb]) for bb in range(3) if bb != aa)
            for aa in range(3)
        )
        return q0, q1

    pencil_probe = []
    cover_flavor = a * mp.exp(crossing / d)
    for point in [mp.mpc('1.3', '0.2'), mp.mpc('0.7', '0.1'), mp.mpc('0.01', '0.02')]:
        q0, q1 = q_sections(point)
        deformation = -q0 / q1
        def pencil(shift):
            zero, first = q_sections(shift * point)
            return zero + deformation * first
        left = pencil(cover_flavor**2) * pencil(1 / cover_flavor)**2
        right = pencil(1 / cover_flavor**2) * pencil(cover_flavor)**2
        pencil_probe.append((left + right) / max(abs(left), abs(right)))
    def stringify(value):
        return mp.nstr(value, digits - 10)
    return {
        'p0': p0_text,
        'd': d,
        'digits': digits,
        'packet_q': packet_q_text,
        'theta_product_layers': terms,
        'nodal_crossing': stringify(seed),
        'actual_crossing': stringify(crossing),
        'mass_residual': stringify(mp.norm(mass * vectors[1], mp.inf)),
        'first_locking_gamma': stringify(gamma),
        'gamma_abs': stringify(abs(gamma)),
        'gamma_over_p0': stringify(gamma / p0),
        'hard_inverse_max': stringify(max(hard_inverse)),
        'hard_coefficient_norm': [stringify(mp.norm(vectors[j], mp.inf)) for j in range(1, d - 1)],
        'q2_over_q0_at_probe': stringify(q2_ratio),
        'kernel': [stringify(vectors[1][j]) for j in range(3)],
        'pencil_divisibility_relative_residual': [stringify(value) for value in pencil_probe],
    }


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--p0', default='1e-6')
    parser.add_argument('--digits', type=int, default=60)
    parser.add_argument('--packet-q', default='0')
    args = parser.parse_args()
    print(json.dumps(run(args.p0, args.digits, args.packet_q), indent=2))
