# /// script
# requires-python = ">=3.11"
# dependencies = ["python-flint==0.9.0"]
# ///
"""Certify one positive density's full boundary-energy excess.

No stationary solve or finite-rank extrapolation is performed. Orthogonality
reduces the exact full-source energy of the displayed density to C_1 and V_1.
"""

import json
from pathlib import Path

from flint import acb, arb, ctx


def main():
    ctx.prec = 192
    pi = arb.pi()
    imaginary = acb(0, 1)
    beta = pi/arb(15).sqrt()
    tau = acb(-arb(1)/10, arb(1)/(2*arb(15).sqrt()))
    flavor = [
        acb(arb(1)/5),
        acb(arb(3)/10, arb(1)/(2*arb(15).sqrt())),
        acb(arb(3)/10, arb(1)/(2*arb(15).sqrt())),
    ]
    nome = (-2*imaginary*pi/tau).exp()
    direct = [(-2*imaginary*pi*d/tau).exp() for d in flavor]
    dual = [(-2*imaginary*pi*(1-d)/tau).exp() for d in flavor]
    direct_sum = sum(direct, acb(0))
    dual_sum = sum(dual, acb(0))
    c1 = (direct_sum-dual_sum)/(1-nome)
    v1 = (
        sum(((1-d/tau)*aa+(1+(1-d)/tau)*bb
             for d, aa, bb in zip(flavor, direct, dual)), acb(0))
        - 2*nome
    )/(1-nome)
    v1 += (dual_sum-direct_sum)/(2*imaginary*pi*(1-nome))
    v1 += nome*(dual_sum-direct_sum)/(tau*(1-nome)**2)

    attenuation = 1-v1.real
    transfer = -c1.imag
    b = 1/(4*pi)
    a = transfer*b/attenuation
    excess = transfer**2*b**2/(4*attenuation)
    direct_excess = -attenuation*a**2/4+transfer*a*b/2
    assert attenuation > arb("0.98")
    assert attenuation < arb("1.02")
    assert transfer > 0
    assert a > 0
    assert a < arb("0.01")
    assert excess > 0
    assert (excess-direct_excess).contains(0)
    assert arb(1)/2-a > arb("0.49")
    assert 1/(1+a).sqrt() > arb("0.99")

    result = {
        "scope": "Exact full-source zero-regulator continuum energy of one positive reflected density. A separate analytic quantile-and-box argument transfers this witness to the original-regulator physical common cycle. No full-index lower bound is claimed.",
        "precision_bits": ctx.prec,
        "C_1": str(c1),
        "V_1": str(v1),
        "A_1_minus_Re_V_1": str(attenuation),
        "d_minus_Im_C_1": str(transfer),
        "lift_amplitude_b": str(b),
        "fold_amplitude_a": str(a),
        "density_lower_ratio": str(arb(1)/2-a),
        "density_upper_ratio": str(arb(3)/2+a),
        "endpoint_quantile_inward_coefficient_lower": str(
            (1/(1+a).sqrt()).lower()
        ),
        "full_energy_excess_chi": str(excess),
        "triangular_pressure": str(3*beta/2),
        "witness_pressure": str(3*beta/2+excess),
    }
    Path(__file__).with_suffix(".json").write_text(
        json.dumps(result, indent=2)+"\n"
    )
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
