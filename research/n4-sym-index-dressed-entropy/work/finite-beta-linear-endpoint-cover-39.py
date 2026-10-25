# /// script
# requires-python = ">=3.11"
# dependencies = ["python-flint==0.9.0"]
# ///
"""Bounded sequential continuation cover; resume successful stored cells."""
import hashlib
import json
import subprocess
import sys
import time
from decimal import Decimal
from pathlib import Path

from flint import arb, ctx

ctx.prec=128
ctx.threads=1
HERE=Path(__file__).parent
ENGINE=HERE/"finite-beta-linear-endpoint-continuation-39.py"
DEST=HERE/"finite-beta-linear-endpoint-39"
DEST.mkdir(exist_ok=True)
SUMMARY=HERE/"finite-beta-linear-endpoint-cover-39.json"
engine_hash=hashlib.sha256(ENGINE.read_bytes()).hexdigest()
geometry_hash=hashlib.sha256((HERE/"finite-beta-endpoint-tube-wide-39.json").read_bytes()).hexdigest()
initial_completion_seconds=None
if any(DEST.glob("*.json")):
    assert SUMMARY.exists(), "Existing cells require their run provenance record"
    prior=json.loads(SUMMARY.read_text())
    assert prior["engine_sha256"] == engine_hash, "Cached cells use a different engine"
    if prior.get("passed"):
        initial_completion_seconds=prior.get("initial_completion_seconds",prior["elapsed_seconds"])
rows=[]
started=time.monotonic()

def visit(left,right,key,depth=0):
    center=(left+right)/2
    half=(right-left)/2
    path=DEST/f"{key}.json"
    if not path.exists():
        command=[sys.executable,str(ENGINE),"--center",str(center),"--half-width",str(half),
                 "--padding","0.000002","--destination",str(path)]
        answer=subprocess.run(command,capture_output=True,text=True)
        if answer.returncode:
            (DEST/f"{key}.log").write_text(answer.stdout+answer.stderr)
            raise RuntimeError(f"Cell {key} failed: {answer.stderr[-1000:]}")
    result=json.loads(path.read_text())
    assert Decimal(result["center_parameter"]) == center
    assert Decimal(result["half_width_parameter"]) == half
    assert Decimal(result["padding"]) == Decimal("0.000002")
    assert result["geometry_sha256"] == geometry_hash
    assert (result["block_size"], result["fft_size"], result["output_size"], result["quadrature_size"]) == (128,512,192,160)
    assert result["precision_bits"] == 128 and result["threads"] == 1
    good=result["passed"] and arb(result["uniform_density_modulus_lower"]) > 0
    if not good and depth < 2:
        visit(left,center,key+"a",depth+1)
        visit(center,right,key+"b",depth+1)
        return
    assert good, (key,result["uniform_defect"],result["uniform_density_modulus_lower"])
    row={"left":str(left),"right":str(right),"file":str(path.relative_to(HERE)),
         "uniform_defect":result["uniform_defect"],"inverse_norm":result["uniform_inverse_norm"],
         "density_modulus_lower":result["uniform_density_modulus_lower"],
         "edge_modulus_lower":result["uniform_edge_modulus_lower"],
         "source_reference":result["source_reference"]}
    rows.append(row)
    SUMMARY.write_text(json.dumps({"status":"validated cover in progress","engine_sha256":engine_hash,
                                  "covered_until":str(right),"rows":rows},indent=2)+"\n")
    print(json.dumps({"cell":key,"covered_until":str(right),"defect":float(arb(row["uniform_defect"]).mid()),
                      "density_margin":float(arb(row["density_modulus_lower"]).mid()),
                      "elapsed_seconds":round(time.monotonic()-started,1)}),flush=True)

for j in range(50):
    visit(Decimal(j)/100,Decimal(j+1)/100,f"a{j:03d}")
for j in range(100):
    visit(Decimal("0.5")+Decimal(j)/200,Decimal("0.5")+Decimal(j+1)/200,f"b{j:03d}")
maximum=arb(0)
inverse=arb(0)
minimum=None
for row in rows:
    maximum=maximum.max(arb(row["uniform_defect"]))
    inverse=inverse.max(arb(row["inverse_norm"]))
    value=arb(row["density_modulus_lower"])
    minimum=value if minimum is None else minimum.min(value)
assert rows[0]["left"] == "0" and Decimal(rows[-1]["right"]) == 1
assert all(Decimal(rows[k]["right"]) == Decimal(rows[k+1]["left"]) for k in range(len(rows)-1))
SUMMARY.write_text(json.dumps({"status":"complete validated linear equilibrium cover",
    "engine_sha256":engine_hash,"interval":["0","1"],"cells":len(rows),"maximum_defect":str(maximum.upper()),
    "maximum_inverse_norm":str(inverse.upper()),"minimum_density_modulus":str(minimum.lower()),
    "geometry_sha256":geometry_hash,"cache_parameters_verified":True,
    "initial_completion_seconds":initial_completion_seconds or round(time.monotonic()-started,1),
    "elapsed_seconds":round(time.monotonic()-started,1),"rows":rows,"passed":True},indent=2)+"\n")
print(json.dumps({"complete":True,"cells":len(rows),"maximum_defect":str(maximum),"minimum_density_modulus":str(minimum)}),flush=True)
