# /// script
# requires-python = ">=3.11"
# dependencies = ["python-flint==0.9.0"]
# ///
"""Full mixed-pair guard for the straight-to-CDF homotopy; no CDF rerun."""
import hashlib
import json
from pathlib import Path

from flint import acb, arb, ctx

ctx.prec = 128
ctx.threads = 1
HERE = Path(__file__).parent
SOURCE = HERE / "finite-beta-terminal-cdf-40.json"
GEOMETRY = HERE / "finite-beta-endpoint-tube-wide-39.json"
data = json.loads(SOURCE.read_text())
assert data["passed"] and data["complete_cover"]
b = acb(arb(".7444828430811031"),arb("-.7302720623697617"))
nr,ni = data["grid"]
height = arb(data["ellipse"]).log()
dr,di = arb.pi()/(2*nr),2*height/ni
imag_radius = arb(0)
for row in data["patch"]:
    j,k = row["index"]
    q = acb(arb(row["q_center"][0],row["posterior_radius"]),
            arb(row["q_center"][1],row["posterior_radius"]))
    phi = acb((j+arb(1)/2)*dr+arb(0,dr*arb(".51")),
              -height+(k+arb(1)/2)*di+arb(0,di*arb(".51")))
    imag_radius = imag_radius.max((q*phi).cos().imag.abs_upper()).max(phi.cos().imag.abs_upper())

beta,gamma = arb.pi()/arb(15).sqrt(),arb.pi()/5
rows = []
for name,pole in [("scalar",acb(2*gamma)),("vector_one",acb(gamma,-beta)),("vector_two",acb(2*gamma,-2*beta))]:
    normalized = (pole/b).imag.abs_lower()-2*imag_radius
    angular = b.abs_lower()*normalized
    assert normalized > 0
    rows.append({"divisor":name,"normalized_imaginary_margin":str(normalized.lower()),
                 "angular_modulus_margin":str(angular.lower())})
derivative_lower = b.real.lower().min(arb(data["exact_transport_derivative_real_lower"]))
assert derivative_lower > 0
assert arb(data["worst"]["density_domain_radius_upper"]) < arb("1.11")
result = {
    "scope":"H_t(x)=(1-t)b x+t chi(x), for all t in [0,1] and x in the filled E1.005; all mixed t,s pairs are guarded.",
    "cdf_sha256":hashlib.sha256(SOURCE.read_bytes()).hexdigest(),
    "geometry_sha256":hashlib.sha256(GEOMETRY.read_bytes()).hexdigest(),
    "precision_bits":ctx.prec,"threads":ctx.threads,
    "normalized_union_imaginary_radius":str(imag_radius.upper()),
    "normalized_homotopy_ellipse":"1.11",
    "angular_derivative_real_lower":str(derivative_lower.lower()),
    "shifted_divisor_guard":rows,
    "smooth_pair_domain":"2 b E1.11, contained in the already certified 2 b E1.45 smooth-product domain",
    "passed":True,
}
(HERE/"finite-beta-terminal-homotopy-40.json").write_text(json.dumps(result,indent=2)+"\n")
print(json.dumps(result,indent=2))
