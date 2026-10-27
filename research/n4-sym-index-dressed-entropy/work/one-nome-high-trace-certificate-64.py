# /// script
# dependencies = ["python-flint"]
# ///
"""Outward complete-energy lower bound for one high-trace trial measure.

The slow vector Green kernel is bounded above by a finite heat head, an
analytic Gaussian lattice tail, and a contact-safe heat comparison error.
This certifies an obstruction to a uniform modulus bound on the fixed graph;
it is not an index lower bound or a statement about every contour.
"""

import json
import math
import time
from fractions import Fraction
from pathlib import Path

from flint import acb, arb, ctx


def exact(value):
    rational = Fraction(str(value))
    return arb(rational.numerator)/rational.denominator


def modified_tail(order, x):
    """A positive majorant for sum_{j >= order} I_j(x)."""
    return ((x/2)**order/math.factorial(order)
            *(x*x/(4*(order+1))).exp()/(1-x/(2*(order+1))))


def main():
    ctx.prec = 160
    started = time.monotonic()
    pi, ell = arb.pi(), arb(1)/17
    alpha = exact("0.3209109977740863")
    beta = exact("-1.6732632256093569")
    kappa, drive, heat = arb(2), arb(2)/5, arb(1)/2500
    cutoff, m_box, n_box = arb(30000), 174, 10
    source_head, density_head, haar_head = 64, 24, 32
    i0 = kappa.bessel_i(0)
    moments = [kappa.bessel_i(k)/i0 for k in range(haar_head+1)]
    r, b = moments[1], drive*moments[1]
    density_sup = kappa.exp()/(2*pi*i0)
    contact_count = 10
    assert 2*b/ell < contact_count and 2*b/ell > contact_count-1
    assert cutoff.sqrt() < m_box
    assert ((ell*ell+alpha*alpha)*cutoff).sqrt()/(2*pi) < n_box

    haar_sum = sum((moments[k]**2/k for k in range(1, haar_head+1)), arb(0))
    haar_tail = (modified_tail(haar_head+1, kappa)/i0)**2/(haar_head+1)
    half_haar_lower = -(haar_sum+haar_tail)/2
    variance_term = b*b*(1-moments[2])/(4*ell)

    source_sum = arb(0)
    source_records = []
    for m in range(1, source_head+1):
        pm = acb(-arb(m)/17, m*alpha).exp()
        qm = acb(-50*arb(m)/17, m*(3*beta-alpha)).exp()
        xm = acb(-m, m*beta).exp()
        gm = -qm/(1-qm)+(3*xm-3*xm*xm)/((1-pm)*(1-qm))
        radius = (kappa*kappa+m*m*b*b).sqrt()
        Am = (acb(kappa, -m*b)/radius)**m*radius.bessel_i(m)/i0
        term = (gm*Am*Am/m).real
        source_sum += term
        source_records.append({"m":m, "complete_fast_coefficient":str(gm),
                               "trial_mean":str(Am), "energy_term":str(term)})
    ratio = (-1+2*b).exp()
    source_tail = 130*ratio**(source_head+1)/((source_head+1)*(1-ratio))

    moment_error = 2*modified_tail(density_head+1, kappa)/i0
    square_error = 2*moment_error+moment_error*moment_error
    green_head = arb(0)
    green_records = []
    for m in range(m_box+1):
        for n in range(-n_box, n_box+1):
            if m == 0 and n <= 0:
                continue
            ky = (2*pi*n-m*alpha)/ell
            lam = m*m+ky*ky
            if lam > cutoff:
                continue
            if not lam < cutoff:
                raise ArithmeticError("Spectral cutoff meets an interval boundary")
            argument = ky*b
            orders = {abs(k-m) for k in range(-density_head, density_head+1)}
            js = {j:argument.bessel_j(j) for j in orders}
            mean = arb(0)
            for k in range(-density_head, density_head+1):
                order = k-m
                value = js[abs(order)]*((-1)**(-order) if order < 0 else 1)
                mean += moments[abs(k)]*value
            weight = (-heat*lam).exp()/(ell*lam)
            term = 2*weight*(mean*mean+square_error)
            green_head += term
            green_records.append({"m":m, "n":n, "lambda":str(lam),
                                  "mean_approximation":str(mean),
                                  "full_opposite_pair_upper":str(term)})
    half_heat = heat/2
    theta_bound = (1+(pi/half_heat).sqrt())*(1+ell/(2*(pi*half_heat).sqrt()))
    green_tail = (-heat*cutoff/2).exp()*theta_bound/(ell*cutoff)
    # The -heat/ell term from the Green identity is retained explicitly.
    heat_bias = (2*pi.sqrt()*density_sup*(2*contact_count+1)*heat.sqrt()
                 +(2*pi*density_sup-1)*heat/ell)
    green_upper = green_head+green_tail+heat_bias
    lower = half_haar_lower+variance_term+ell/24+source_sum-source_tail-green_upper/2
    checks = {
        "first_moment_exceeds_two_fifths": bool(r > arb(2)/5),
        "graph_stays_in_matter_tube": bool(2*drive < 1),
        "energy_exceeds_three_quarters": bool(lower > arb(3)/4),
        "spectral_ellipse_inside_box": bool(cutoff.sqrt() < m_box and
                ((ell*ell+alpha*alpha)*cutoff).sqrt()/(2*pi) < n_box),
        "heat_contact_count_valid": bool(2*b/ell < contact_count),
    }
    payload = {
        "status":"outward complete-source trial-energy lower certificate" if all(checks.values()) else "certificate threshold not established",
        "scope":"One exact displayed-decimal phase and the fixed a=2/5 global graph. This is a measure-energy obstruction, not a signed-index lower bound or a claim about all contours.",
        "precision_bits":ctx.prec, "alpha":"0.3209109977740863", "equal_beta":"-1.6732632256093569",
        "trial_density":"exp(2 cos(t))/(2 pi I0(2))", "drive":"2/5",
        "first_moment":str(r), "shape_height":str(b), "density_supremum":str(density_sup),
        "heat_time":"1/2500", "spectral_cutoff":30000,
        "spectral_rectangle":{"m_max":m_box,"n_abs_max":n_box},
        "opposite_frequency_pairs":len(green_records), "contact_lattice_count":contact_count,
        "fast_source_head":source_head, "density_fourier_head":density_head,
        "haar_fourier_head":haar_head,
        "half_haar_lower":str(half_haar_lower), "haar_tail_bound":str(haar_tail),
        "variance_term":str(variance_term), "green_constant":str(ell/24),
        "fast_source_sum":str(source_sum), "fast_source_tail":str(source_tail),
        "density_moment_error":str(moment_error), "green_heat_head_upper":str(green_head),
        "green_lattice_tail_upper":str(green_tail), "green_heat_bias_upper":str(heat_bias),
        "complete_green_energy_upper":str(green_upper),
        "complete_energy_lower_enclosure":str(lower), "complete_energy_lower_endpoint":str(lower.lower()),
        "checks":checks, "source_records":source_records, "green_records":green_records,
        "elapsed_seconds":time.monotonic()-started,
    }
    Path(__file__).with_suffix(".json").write_text(json.dumps(payload,indent=2)+"\n")
    print(json.dumps({key:payload[key] for key in ["status","first_moment",
        "opposite_frequency_pairs","complete_energy_lower_endpoint","green_heat_bias_upper",
        "green_lattice_tail_upper","checks","elapsed_seconds"]}),flush=True)
    if not all(checks.values()):
        raise SystemExit(1)


if __name__ == "__main__":
    main()
