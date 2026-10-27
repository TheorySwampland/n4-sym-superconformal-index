# /// script
# dependencies = ["python-flint"]
# ///
"""Interval certificate for one complete-source frozen-force time panel.

All integrals are enclosed by interval cell ranges. The ordinary collision
is removed algebraically before evaluating weighted derivatives. No sampled
trajectory, optimizer, or finite grid optimum is used as a certificate.
"""

import argparse
import json
import time
from fractions import Fraction
from pathlib import Path

from flint import acb, arb, ctx


def exact(value):
    value = Fraction(str(value))
    return arb(value.numerator) / value.denominator


def upper(value):
    return abs(value).upper()


def largest(old, value):
    return old.union(upper(value)).upper()


def error_ball(radius):
    return (-radius).union(radius)


def nonnegative_power(value, exponent):
    """Monotone range; generic ball powers can unnecessarily cross zero."""
    lower = value.lower()
    if not lower > 0:
        lower = arb(0)
    return (lower**exponent).union(value.upper()**exponent)


def nonnegative_product(first, second):
    left = first.lower() if first.lower() > 0 else arb(0)
    right = second.lower() if second.lower() > 0 else arb(0)
    return (left * right).union(first.upper() * second.upper())


def complex_error(value, radius):
    error = error_ball(radius)
    return acb(value.real + error, value.imag + error)


class Kernel:
    def __init__(self, vector_head, fast_head, eta, cone):
        self.eta = eta
        self.cone = cone
        self.pi = arb.pi()
        self.alpha = exact('0.3209109977740863')
        self.beta = exact('-1.6732632256093569')
        self.p_abs = (-arb(1) / 17).exp()
        self.powers = [acb(-arb(n) / 17, n * self.alpha).exp() for n in range(1, vector_head + 1)]
        self.fast = []
        self.first_sources = []
        for m in range(1, fast_head + 1):
            pm = acb(-arb(m) / 17, m * self.alpha).exp()
            qm = acb(-50 * arb(m) / 17, m * (3 * self.beta - self.alpha)).exp()
            xm = acb(-m, m * self.beta).exp()
            gm = -qm / (1 - qm) + (3 * xm - 3 * xm**2) / ((1 - pm) * (1 - qm))
            self.fast.append((m, gm))
            if m <= 2:
                self.first_sources.append(gm - pm / (1 - pm))
        height = cone * self.pi
        p_tail = self.p_abs ** (vector_head + 1)
        ratio = p_tail * height.exp()
        base = 2 * p_tail * height.exp() / (1 - self.p_abs)
        vector_tail = [
            base / (1 - ratio),
            base / (1 - ratio),
            base / (1 - ratio)**2,
            base * (1 + ratio) / (1 - ratio)**3,
        ]
        fast_ratio = (-1 + height).exp()
        n = fast_head + 1
        first = 260 * fast_ratio**n
        fast_tail = [
            first / (n * (1 - fast_ratio)),
            first / (1 - fast_ratio),
            first * (n / (1 - fast_ratio) + fast_ratio / (1 - fast_ratio)**2),
            first * (n**2 / (1 - fast_ratio) + 2*n*fast_ratio / (1 - fast_ratio)**2 + fast_ratio*(1+fast_ratio) / (1-fast_ratio)**3),
        ]
        self.tails = [v + f for v, f in zip(vector_tail, fast_tail)]

    def evaluate(self, x, slope, touches_zero):
        factor = acb(1, slope)
        z = x * factor
        half = z / 2
        sinc = half.sinc()
        cosine = half.cos()
        normal_haar = factor**2 * sinc**2
        normalized_one = 2 * cosine / (factor * sinc)
        normalized_two = -2 / (factor**2 * sinc**2)
        normalized_three = 4 * cosine / (factor**3 * sinc**3)
        ez = (acb(0, 1) * z).exp()
        log_bath = arb(0)
        one, two, three = acb(0), acb(0), acb(0)
        for pn in self.powers:
            aa, bb = pn * ez, pn / ez
            da, db = 1 - aa, 1 - bb
            log_bath += abs(da).log() + abs(db).log()
            one += acb(0, 1) * (bb / db - aa / da)
            two += aa / da**2 + bb / db**2
            three += acb(0, 1) * (aa * (1 + aa) / da**3 - bb * (1 + bb) / db**3)
        for m, gm in self.fast:
            mz = m * z
            cm, sm = mz.cos(), mz.sin()
            log_bath += (2 * gm * cm / m).real
            one -= 2 * gm * sm
            two -= 2 * m * gm * cm
            three += 2 * m**2 * gm * sm
        log_bath += error_ball(self.tails[0])
        one = complex_error(one, self.tails[1])
        two = complex_error(two, self.tails[2])
        three = complex_error(three, self.tails[3])
        normalized_one += x * one
        normalized_two += x**2 * two
        normalized_three += x**3 * three
        regular_amplitude_square = nonnegative_product(nonnegative_power(abs(normal_haar), 2), (2 * log_bath).exp())
        amplitude_square = nonnegative_product(nonnegative_power(x, 4), regular_amplitude_square)
        chi = 1 - self.eta**2 / (amplitude_square + self.eta**2)
        chi = chi.intersection(arb(0).union(arb(1)))
        product = (chi * (1 - chi)).intersection(arb(0).union(arb(1) / 4))
        cubic_limit = 1 / (6 * arb(3).sqrt())
        cubic = (chi * (1 - chi) * (1 - 2 * chi)).intersection((-cubic_limit).union(cubic_limit))
        u, a = normalized_one.real, -normalized_one.imag
        up, b = normalized_two.real, -normalized_two.real
        cross = -normalized_two.imag
        cx, cy = -normalized_three.real, normalized_three.imag
        weighted_second = chi * b + 2 * product * a**2
        weighted_third = chi * cy + 6 * product * a * b + 4 * cubic * a**3
        weighted_mixed = chi * cx + 2 * product * u * b + 4 * product * a * cross + 4 * cubic * u * a**2
        if touches_zero:
            chi_over_x = arb(0).union((x.upper()**3 * upper(regular_amplitude_square) / self.eta**2).upper())
            bracket = (
                2 * (b + 2 * (1 - chi) * a**2)
                + cx + 2 * (1 - chi) * u * b
                + 4 * (1 - chi) * a * cross
                + 4 * (1 - chi) * (1 - 2 * chi) * u * a**2
                + slope * (cy + 6 * (1 - chi) * a * b + 4 * (1 - chi) * (1 - 2 * chi) * a**3)
            )
            second_derivative_in_x = chi_over_x * bracket
        else:
            chi_over_x = chi / x
            second_derivative_in_x = (2 * weighted_second + weighted_mixed + slope * weighted_third) / x
        return {
            'chi': chi, 'product': product, 'amplitude_square': amplitude_square,
            'regular_amplitude_square': regular_amplitude_square,
            'weighted_second': weighted_second, 'weighted_third': weighted_third,
            'weighted_second_derivative': second_derivative_in_x,
            'u': u, 'up': up, 'b': b, 'one': one, 'two': two, 'three': three,
            'chi_over_x': chi_over_x,
        }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--cells', type=int, default=1024)
    parser.add_argument('--slope-cells', type=int, default=4)
    parser.add_argument('--vector', type=int, default=256)
    parser.add_argument('--fast', type=int, default=32)
    parser.add_argument('--output', type=Path, default=Path(__file__).with_suffix('.json'))
    args = parser.parse_args()
    started = time.monotonic()
    ctx.prec = 128
    eta = arb(1) / 100000
    panel_time = arb(3) / 625
    cone = arb(2) / 125
    radius = arb(1) / 10**10
    concavity = arb(1) / 4
    collar = arb(1) / 1000
    kernel = Kernel(args.vector, args.fast, eta, cone)
    pi = kernel.pi
    # Small geometric cells resolve the regularization layer. The remaining
    # interval cells enclose the complete real circle, without sampling gaps.
    edges = [arb(0)]
    edges += [arb(1) / 10**6 * 2**j for j in range(10)]
    edges.append(collar)
    edges += [collar + (pi - collar) * j / args.cells for j in range(1, args.cells + 1)]
    slope_edges = [-cone + 2 * cone * j / args.slope_cells for j in range(args.slope_cells + 1)]
    slopes = [slope_edges[j].union(slope_edges[j+1]) for j in range(args.slope_cells)]
    maxima = {name: arb(0) for name in ['A0', 'A1', 'A2', 'energy_lipschitz', 'B2', 'B2d', 'B3']}
    force_error = arb(0)
    curvature_error = arb(0)
    energy_correction_outside = arb(0)
    averaged_third = arb(0)
    collar_regular_minimum = None
    finite_cells = []

    for index, (left, right) in enumerate(zip(edges, edges[1:])):
        xx = left.union(right)
        width = right - left
        zero = index == 0
        real = kernel.evaluate(xx, arb(0), zero)
        chi, product = real['chi'], real['product']
        a0, a0p, a0pp = -real['one'].imag, -real['two'].imag, -real['three'].imag
        a0_over_x = a0p if zero else a0 / xx
        a_eta = chi * a0
        a_eta_prime = chi * a0p + 2 * product * real['u'] * a0_over_x
        a_eta_second = chi * a0pp + real['chi_over_x'] * (1 - chi) * (
            4 * real['u'] * a0p + 2 * real['up'] * a0_over_x
            + 4 * (1 - 2 * chi) * real['u']**2 * a0_over_x
        )
        maxima['A0'] = largest(maxima['A0'], a_eta)
        maxima['A1'] = largest(maxima['A1'], a_eta_prime)
        maxima['A2'] = largest(maxima['A2'], a_eta_second)
        maxima['energy_lipschitz'] = largest(maxima['energy_lipschitz'], real['chi_over_x'] * real['u'])
        force_error += width * upper((1 - chi) * a0 * xx.sin()) / pi
        weight_factor = arb(5) / 4 + xx.cos() / 2
        sinc_real = acb(xx / 2).sinc().real
        weight_over_x_square = sinc_real**2 * weight_factor / 4
        weight = (xx / 2).sin()**2 * weight_factor
        curvature_error += 2 * width / pi * upper(
            (1 - chi) * upper(weight_over_x_square * real['b'])
            + 2 * product * weight * a0**2
        )
        if index < 11:
            candidate = real['regular_amplitude_square'].sqrt().lower()
            collar_regular_minimum = candidate if collar_regular_minimum is None else collar_regular_minimum.union(candidate).lower()
        else:
            energy_correction_outside += width / (4*pi) * upper(
                (1 + xx.cos()/2) * (1 + eta**2 / real['amplitude_square']).log()
            )
        local_third = arb(0)
        for slope in slopes:
            value = kernel.evaluate(xx, slope, zero)
            maxima['B2'] = largest(maxima['B2'], value['weighted_second'])
            maxima['B2d'] = largest(maxima['B2d'], value['weighted_second_derivative'])
            maxima['B3'] = largest(maxima['B3'], value['weighted_third'])
            local_third = largest(local_third, value['weighted_third'])
        overlap = 4 / (3*pi) * (1 + xx.cos()/2) + 2 / (5*pi)
        contribution = width / pi * upper(local_third * sinc_real**3 * overlap)
        averaged_third += contribution
        finite_cells.append({'left': str(left), 'right': str(right), 'third_upper': str(local_third), 'averaged_contribution_upper': str(contribution)})
        if (index + 1) % 256 == 0:
            print(json.dumps({'cells_completed': index + 1, 'cells_total': len(edges)-1, 'elapsed_seconds': time.monotonic()-started}), flush=True)

    f1, f2 = kernel.first_sources
    trial_energy_unregularized = (f1.real - 1) / 4
    limiting_curvature = arb(5)/4 - 3*f1.real/4 - f2.real/2
    trial_force = f1.imag + error_ball(force_error)
    trial_amplitude = upper(trial_force)
    trial_dissipation = trial_force**2 / 2
    trial_curvature = limiting_curvature + error_ball(curvature_error)
    trial_Q = trial_curvature * trial_dissipation
    assert collar_regular_minimum > 4000, collar_regular_minimum
    collision_correction = 3 / (4*arb(2).sqrt()) * (eta / 4000).sqrt()
    trial_energy_upper = trial_energy_unregularized + collision_correction + energy_correction_outside
    A1, A2 = maxima['A1'], maxima['A2']
    local_lipschitz = trial_amplitude + A2 * radius
    local_force_bound = trial_amplitude + A1 * radius
    dissipation_error = 2 * trial_amplitude * (trial_amplitude + A1) * radius + A1**2 * radius**2
    Q_error = radius * (
        trial_amplitude**2 * (maxima['B2d'] + maxima['B2'])
        + panel_time/2 * maxima['B3'] * trial_amplitude**3
        + (maxima['B2']*local_lipschitz + panel_time/2*maxima['B3']*local_lipschitz**2)*A2
    )
    reference_time_cost = panel_time/2 * trial_amplitude**3 * averaged_third
    margin = -(trial_Q + concavity*trial_dissipation) - reference_time_cost - Q_error - concavity*dissipation_error
    neighborhood_dissipation_lower = trial_dissipation - dissipation_error
    concavity_terminal_upper = (
        trial_energy_upper + maxima['energy_lipschitz']*radius
        - (panel_time + concavity*panel_time**2/2)*neighborhood_dissipation_lower
    )
    # Direct integration of the signed reference curvature is valid even if
    # the optional stronger negative-curvature condition fails.
    terminal_upper = (
        trial_energy_upper + maxima['energy_lipschitz']*radius
        - panel_time*neighborhood_dissipation_lower
        + panel_time**2/2 * (trial_Q + Q_error)
        + panel_time**3/12 * trial_amplitude**3 * averaged_third
    )
    slope_zero = -trial_dissipation + dissipation_error
    slope_end = (
        slope_zero + panel_time*(trial_Q + Q_error)
        + panel_time**2/4*trial_amplitude**3*averaged_third
    )
    # This derivative majorant is convex in time, so its maximum is at an
    # endpoint. A negative maximum certifies descent throughout the panel.
    derivative_upper = slope_zero.union(slope_end).upper()
    checks = {
        'cone_contains_entire_local_panel': bool(panel_time*local_lipschitz < cone),
        'cone_avoids_nonzero_vector_divisor': bool(cone*pi < arb(1)/17),
        'local_force_inside_saturation_identity_region': bool(local_force_bound < 4),
        'global_saturated_cycle_inside_matter_tube': bool(10*panel_time < 1),
        'global_saturated_cycle_avoids_nonzero_vector_divisor': bool(10*panel_time < arb(1)/17),
        'positive_initial_neighborhood_dissipation': bool(neighborhood_dissipation_lower > 0),
        'strict_descent_throughout_frozen_panel': bool(derivative_upper < 0),
        'terminal_local_upper_below_log_two': bool(terminal_upper < arb(2).log()),
    }
    payload = {
        'status': 'certified finite frozen-force panel' if all(checks.values()) else 'interval application incomplete; inspect failed inequalities',
        'scope': 'Wasserstein-one neighborhood of the displayed smooth trial at one physical phase; not a bound for the full index or all phases',
        'precision_bits': ctx.prec, 'real_cells': len(edges)-1, 'slope_cells': args.slope_cells,
        'vector_head': args.vector, 'fast_head': args.fast,
        'phase_exact': {'alpha': '3209109977740863/10000000000000000', 'betas': ['-16732632256093569/10000000000000000']*3},
        'eta_exact': '1/100000', 'time_exact': '3/625', 'cone_exact': '2/125', 'W1_radius_exact': '1/10000000000', 'optional_concavity_k_exact': '1/4',
        'trial_density': '(1+cos(t))/(2*pi)', 'saturation_identity_radius': 4, 'saturation_bound': 5,
        'complete_log_derivative_tails': [str(t) for t in kernel.tails],
        'kernel_bounds': {name: str(value) for name, value in maxima.items()},
        'regular_factor_lower_on_collision_collar': str(collar_regular_minimum),
        'trial_force_error_upper': str(force_error), 'trial_force_enclosure': str(trial_force),
        'trial_dissipation_enclosure': str(trial_dissipation),
        'trial_curvature_error_upper': str(curvature_error), 'trial_curvature_enclosure': str(trial_curvature),
        'trial_Q_enclosure': str(trial_Q),
        'collision_energy_correction_upper': str(collision_correction), 'outside_energy_correction_upper': str(energy_correction_outside),
        'trial_energy_upper_enclosure': str(trial_energy_upper),
        'averaged_third_derivative_upper': str(averaged_third),
        'reference_time_variation_upper': str(reference_time_cost),
        'neighborhood_Q_error_upper': str(Q_error), 'neighborhood_D_error_upper': str(dissipation_error),
        'optional_concavity_margin_enclosure': str(margin),
        'optional_negative_curvature_condition_passed': bool(margin > 0),
        'optional_concavity_terminal_expression': str(concavity_terminal_upper),
        'optional_concavity_expression_scope': 'not a certified upper bound: its required curvature hypothesis failed',
        'energy_derivative_upper_throughout_panel': str(derivative_upper),
        'neighborhood_dissipation_lower_enclosure': str(neighborhood_dissipation_lower),
        'terminal_local_energy_upper_enclosure': str(terminal_upper),
        'checks': checks, 'cell_enclosure': finite_cells,
        'elapsed_seconds': time.monotonic()-started,
    }
    args.output.write_text(json.dumps(payload, indent=2)+'\n')
    print(json.dumps({key: payload[key] for key in ['status', 'trial_dissipation_enclosure', 'trial_curvature_enclosure', 'averaged_third_derivative_upper', 'energy_derivative_upper_throughout_panel', 'terminal_local_energy_upper_enclosure', 'checks', 'elapsed_seconds']}), flush=True)


if __name__ == '__main__':
    main()
