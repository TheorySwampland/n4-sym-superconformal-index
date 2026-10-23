# /// script
# requires-python = ">=3.11"
# dependencies = ["python-flint==0.9.0", "sympy==1.14.0"]
# ///
"""Complete-source lift inverse and exact bare coefficient identities."""

from pathlib import Path
import json
import sympy as sp
from flint import arb, ctx

ctx.prec = 160
pi = arb.pi()
t = pi.exp()/400
kappa_bound = 4*arb("1.02")*t/(1-t)
lift_inverse_bound = 1/(2*pi*(1-kappa_bound))
assert kappa_bound < arb("0.251")
assert lift_inverse_bound < arb("0.213")

# N=2 determinant-one bare coefficient identity, before exponentiation.
w, z = sp.symbols("w z", nonzero=True)
P = (z-w)*(z-1/w)
T_first = sp.factor(w*sp.diff(P, z, 2).subs(z, w)
                    /sp.diff(P, z).subs(z, w)-1)
lift_first = sp.factor(-T_first/2)
assert sp.factor(lift_first+(w*w+1)/(2*(w*w-1))) == 0

# The root-of-unity moment proof is algebraic for every N. Record its
# defining exponent identities, with N and the logarithmic shift integral.
N, shift = sp.symbols("N shift", integer=True)
leading_phase_exponent = sp.expand((-2*N**2)/(2*N))
moment_ratio_phase_exponent = sp.expand(
    -((2*N+shift)**2-(N+shift)**2)/N)
assert leading_phase_exponent == -N
assert sp.expand(moment_ratio_phase_exponent+3*N+2*shift) == 0
# exp(pi*i*(-N))=(-1)^N and exp(pi*i*(-3N-2shift))=(-1)^N
# because N and shift are integers. Distinct q^m for 0<=m<N prove the
# Vandermonde determinant statement in the note without a rank survey.

data = {
    "status": "Outward-rounded source inverse and exact algebraic identities; no triangular stationary solve.",
    "precision_bits": ctx.prec,
    "pair_annulus_log_modulus_width": "pi",
    "geometric_majorant_t": str(t),
    "source_laplacian_Neumann_ratio_upper": str(kappa_bound),
    "complete_lift_inverse_infinity_norm_upper": str(lift_inverse_bound),
    "bare_N2_cotangent_vector_first_component": str(T_first),
    "bare_N2_trace_zero_lift_first_component": str(lift_first),
    "lognormal_leading_phase_in_units_pi_i": str(leading_phase_exponent),
    "lognormal_moment_ratio_phase_in_units_pi_i": str(moment_ratio_phase_exponent),
    "physical_degree_N_moment_polynomial": "w**N - (-1)**N",
    "physical_degree_N_bilinear_moment_norm": "0",
}
Path(__file__).with_suffix(".json").write_text(json.dumps(data, indent=2)+"\n")
print(json.dumps(data, indent=2))
