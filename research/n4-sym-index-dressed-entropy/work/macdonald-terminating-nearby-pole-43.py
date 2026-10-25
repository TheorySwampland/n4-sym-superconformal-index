"""One exact rank-two check of the new adjacent scalar-pole residue."""

import json
from pathlib import Path
import sympy as sp

r, p, v = sp.symbols("r p v")


def kernel(x):
    return (1-x)*(1-p*x)/((1-v*x)*(1-v*x/p))


integrand = sp.factor(kernel(r)*kernel(1/r)/r)
constant_term = sp.factor(
    sp.limit(r*integrand, r, 0)
    + sp.limit((r-v)*integrand, r, v)
    + sp.limit((r-v/p)*integrand, r, v/p)
)
abelian = (1-p)/((1-v)*(1-v/p))
index = sp.factor(abelian**2*constant_term/2)
residue = sp.factor(sp.limit((1-v**2/p)*index, p, v**2))
predicted = v**3*(1+v+v**2)
assert sp.factor(residue-predicted) == 0
result = {
    "rank": 2,
    "depth": 1,
    "index": str(index),
    "residue": str(residue),
    "predicted": str(predicted),
    "status": "passed",
}
Path(__file__).with_suffix(".json").write_text(json.dumps(result, indent=2)+"\n")
print(json.dumps(result, indent=2))
