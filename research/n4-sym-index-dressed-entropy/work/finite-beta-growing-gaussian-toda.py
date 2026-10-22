#!/usr/bin/env python3
# /// script
# dependencies = ["python-flint>=0.8"]
# ///
"""Check growing-rank scalar weights and source-order scale constants.

This does not recompute first-mode canonical values.  Their frozen saved
enclosures are used only to display the effect of the exact scalar factor
and the formal Gaussian saddle prefactor.  The saddle action is numerical.
"""

from __future__ import annotations

import json
import math
from pathlib import Path

from flint import acb, arb, ctx


def text(value, digits=32):
    return value.str(digits, radius=True)


def parameters(n=None):
    beta = arb.pi()/arb(15).sqrt()
    root = acb(0, 2*arb.pi()/5).exp()
    p = acb(-beta, -arb.pi()/5).exp()
    delta = arb(0) if n is None else beta/n**2
    q = root*(-delta).exp()
    v = p*root**2*(delta/2).exp()
    gamma = (1-q)*(1-(1-v)**2/(1-p)**2)
    return beta, root, delta, q, gamma


def scalar_product(q, n):
    product = acb(1)
    values = [product]
    for j in range(1, n+1):
        product *= 1-q**j
        values.append(product)
    return values


def weight_check(n, s):
    _, root, delta, q, _ = parameters(n)
    m, r = divmod(n, 5)
    j = (2*m)//5
    k = 5*j+s
    ell = n-k
    carry = int(s > r)
    u = r-s+5*carry
    prefix = scalar_product(root, 4)
    product = scalar_product(q, n)
    actual = q**(-k*ell)*product[n]/(product[k]*product[ell])
    factorial_ratio = arb(math.comb(m, j))
    if carry:
        factorial_ratio *= m-j
    predicted = (root**(-k*ell)*prefix[r]/(prefix[s]*prefix[u])
                 * (25*delta)**carry*factorial_ratio
                 * (delta*k*ell/2).exp())
    relative = actual/predicted-1
    return {
        "rank": n, "split_rank": k, "rank_residue": r,
        "split_residue": s, "carry": carry,
        "relative_difference": text(relative),
        "n_times_absolute_relative_difference": text(n*abs(relative)),
    }


def main():
    ctx.prec = 384
    beta, root, _, _, gamma = parameters()
    size = abs(gamma)
    rate = lambda cutoff: cutoff*(1+(size/cutoff).log())
    result = {
        "bits": ctx.prec,
        "beta": text(beta), "gamma0": text(gamma),
        "absolute_gamma0": text(size),
        "e_times_absolute_gamma0": text(arb(1).exp()*size),
        "low_order_rate_at_half": text(rate(arb(1)/2)),
        "low_order_rate_at_seven_twentieths": text(rate(arb(7)/20)),
        "high_order_rate_at_eleven": text(rate(arb(11))),
        "weight_check": [weight_check(n, s)
                         for n in (200, 202, 400, 402) for s in range(5)],
    }
    source = Path(__file__).with_name("finite-beta-first-mode-average.json")
    frozen = json.loads(source.read_text())
    saddle_action = arb("1.621933770118411")
    diagnostic = []
    for record in frozen:
        n = record["rank"]
        _, _, delta, q, _ = parameters(n)
        m, r = divmod(n, 5)
        prefix = scalar_product(root, r)[r]
        exact_log = abs(scalar_product(q, n)[n]).log()
        leading_log = (abs(prefix).log()+m*(25*delta).log()
                       +arb(m+1).lgamma()-delta*n**2/4)
        log_value = n**2*arb(record["normalized_log_absolute_per_n2"])
        residual = log_value-exact_log-arb(n).log()-n**2*saddle_action
        diagnostic.append({
            "rank": n, "exact_scalar_log_absolute": text(exact_log),
            "leading_scalar_log_absolute": text(leading_log),
            "difference_from_uniform_scalar_approximation": text(exact_log-leading_log),
            "after_scalar_and_gaussian_prefactor_rate": text(
                (log_value-exact_log-arb(n).log())/n**2),
            "residual_using_numerical_saddle_action": text(residual),
        })
    result["frozen_value_diagnostic"] = diagnostic
    result["saddle_action_status"] = (
        "1.621933770118411 is the previously computed numerical scalar saddle "
        "action, not an interval-certified pressure. Diagnostic intervals "
        "include arithmetic rounding but not error in that numerical input.")
    output = Path(__file__).with_suffix(".json")
    output.write_text(json.dumps(result, indent=2)+"\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
