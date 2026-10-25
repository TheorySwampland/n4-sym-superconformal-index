# /// script
# requires-python = ">=3.11"
# dependencies = ["python-flint==0.9.0"]
# ///
"""A geometric postprocessor of the existing exact terminal CDF enclosures."""
import hashlib
import json
from pathlib import Path

from flint import acb,arb,ctx

ctx.prec=128
ctx.threads=1
HERE=Path(__file__).parent
NODES=HERE/"finite-beta-terminal-hessian-node-40.json"
CDF=HERE/"finite-beta-terminal-cdf-40.json"
nodes=json.loads(NODES.read_text())
cdf=json.loads(CDF.read_text())
assert nodes["passed"] and cdf["passed"]
assert nodes["cdf_sha256"]==hashlib.sha256(CDF.read_bytes()).hexdigest()


def parse_complex(value):
    if value.endswith("j"):
        re,im=value.rsplit(" + ",1)
        return acb(arb(re),arb(im[:-1]))
    return acb(arb(value))


points=[parse_complex(row["image"]) for row in nodes["point"]]
xx=[arb(row["x"]) for row in nodes["point"]]
alpha=2*arb.pi()/5
# This floating-point selection only chooses a saved exact interval point.
i=min(range(len(points)),key=lambda k:abs(float(points[k].real.mid())-0.7))
assert 0<i<len(points)-1
theta=points[i]
target=alpha-theta.real
assert target>0 and theta.real>0
j=next(k for k in range(len(points)-1)
       if points[k].real.lower()>target.upper() and points[k+1].real.upper()<target.lower())
derivative_upper=arb(cdf["exact_transport_derivative_absolute_upper"])
derivative_real_lower=arb(cdf["exact_transport_derivative_real_lower"])
width=(xx[j]-xx[j+1]).upper()
star_imaginary_upper=(points[j].imag.upper().max(points[j+1].imag.upper())
                       +derivative_upper*width).upper()
assert theta.imag.upper()<0 and star_imaginary_upper<0
# The shifted positive point and the reflected intermediate point have
# exactly the same argument modulo 2pi, but separated radii.
shifted_radius_lower=(-theta.imag.upper()).exp().lower()
reflected_radius_upper=star_imaginary_upper.exp().upper()
radial_gap=(shifted_radius_lower-reflected_radius_upper).lower()
assert radial_gap>0 and derivative_real_lower>0
result={
    "scope":"Existing interval CDF data certify two unequal-radius transverse points required by the product-contour obstruction.",
    "node_sha256":hashlib.sha256(NODES.read_bytes()).hexdigest(),
    "cdf_sha256":hashlib.sha256(CDF.read_bytes()).hexdigest(),
    "precision_bits":ctx.prec,"threads":1,
    "positive_node_index":i,"positive_angle":str(theta),
    "positive_argument_target_for_reflection":str(target),
    "bracketing_node_indices":[j,j+1],
    "bracketing_real_x":[str(xx[j]),str(xx[j+1])],
    "bracketing_angle":[str(points[j]),str(points[j+1])],
    "intermediate_point_imaginary_upper":str(star_imaginary_upper),
    "shifted_positive_point_radius_lower":str(shifted_radius_lower),
    "reflected_intermediate_point_radius_upper":str(reflected_radius_upper),
    "radial_separation_lower":str(radial_gap),
    "angular_transversality_lower":str(derivative_real_lower),
    "passed":True,
}
(HERE/"finite-beta-terminal-product-contour-obstruction-42.json").write_text(json.dumps(result,indent=2)+"\n")
print(json.dumps(result,indent=2))
