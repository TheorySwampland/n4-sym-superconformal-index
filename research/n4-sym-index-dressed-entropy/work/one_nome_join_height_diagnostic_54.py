# /// script
# dependencies = ["python-flint==0.9.0", "numpy", "scipy"]
# ///
"""Small discovery probe of the actual join using fixed reference witnesses.

No new moment optimizer or circle certificate is run. Saved plateau slopes
are interpolated as finite proposals. Every printed maximum is sampled.
"""

import importlib.util
import json
import math
import os
from pathlib import Path

for key in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS",
            "VECLIB_MAXIMUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ[key] = "1"

import numpy as np
from flint import acb, arb

BASE = Path(__file__).parent
spec = importlib.util.spec_from_file_location(
    "radial", BASE / "one-nome-positive-moment-radial-discovery-53.py")
radial = importlib.util.module_from_spec(spec)
spec.loader.exec_module(radial)
grid = json.loads((BASE / "one-nome-positive-moment-grid-52.json").read_text())
plateau = json.loads((BASE / "one-nome-positive-moment-plateau-discovery-54.json").read_text())
saved = grid["physical_data"]
a0 = arb(saved["automorphism_a"])
s0 = a0.atanh()
c0 = acb(*saved["center"])
height0 = 2 * c0.imag / (1 - abs(c0)**2)
phase0 = radial.phase0
gamma_left = {row["label"]: complex(*row["gamma"])
              for case in plateau["case"] if case["radius"] == .75
              for row in case["case"]}
gamma_right = {row["label"]: complex(*row["gamma"])
               for case in plateau["case"] if case["radius"] == .8
               for row in case["case"]}


def bilinear_cell(upper):
    candidates = []
    for cell in grid["grid"]["cell"]:
        values = {tuple(int(k) for k in label.split(',')): upper[label]
                  for label in cell["vertex_label"]}
        ix = min(k[0] for k in values)
        iy = min(k[1] for k in values)
        u00, u10 = values[ix, iy], values[ix + 1, iy]
        u01, u11 = values[ix, iy + 1], values[ix + 1, iy + 1]
        aa, bb, cc = u10-u00+.25, u01-u00+.25, u11-u10-u01+u00
        points = [(0., 0.), (1., 0.), (0., 1.), (1., 1.)]
        for ss in (0., 1.):
            points.append((max(0., min(1., 2*(aa+cc*ss))), ss))
        for tt in (0., 1.):
            points.append((tt, max(0., min(1., 2*(bb+cc*tt)))))
        matrix = np.array([[.5, -cc], [-cc, .5]])
        if abs(np.linalg.det(matrix)) > 1e-15:
            tt, ss = np.linalg.solve(matrix, [aa, bb])
            if 0 <= tt <= 1 and 0 <= ss <= 1:
                points.append((float(tt), float(ss)))
        best = max(u00+aa*tt+bb*ss+cc*tt*ss-.25*(tt*tt+ss*ss)
                   for tt, ss in points)
        candidates.append(best)
    return max(candidates)


result = {"status": "Sampled actual-join height diagnostic only; no outward shape-circle or radial proof.",
          "reference_automorphism": str(a0), "case": []}
for rtext, blend in [("0.75", 0.), ("0.775", .5), ("0.8", 1.)]:
    r = arb(rtext)
    old_phase = (phase0.sin()*(1-r*r)
                 / ((1-r*r)**2+(2*r*phase0.sin()/(arb(49)/100))**2).sqrt()).asin()
    flat_phase = (height0*(1-r*r)/(2*r)).asin()
    phase = old_phase*(1-blend)+flat_phase*blend
    c = acb(r*phase.cos(), r*phase.sin())
    height = 2*c.imag/(1-r*r)
    tref = height / ((1+height*height).sqrt()+1)
    cref = (acb(a0)+acb(0,tref))/(1+acb(0,a0*tref))
    rref = abs(cref)
    # physical_at uses phase0 only to select a center. Select the auxiliary
    # phase parameter that gives precisely cref at rref; the physical source
    # p,q,xi and every extraction formula stay unchanged.
    select_sine = ((arb(49)/100)/2 * (1/rref-rref)
                   / (((arb(49)/100)/height)**2-1).sqrt())
    radial.phase0 = select_sine.asin()
    physical, factor_data, coefficient = radial.physical_at(str(rref.mid()))
    tau_fn, h_fn, u_fn, comparison = radial.circle_functions(physical, factor_data, coefficient)
    b = float((s0-c.atanh().real).tanh().mid())
    centering = (radial.circle+b)/(1+b*radial.circle)
    aa = np.array(physical["A"])
    uc = np.array(physical["u_c"])
    rows = []
    for old in grid["case"]:
        label = old["label"]
        zeta = complex(*old["zeta"])
        yy = np.array(old["y_real"])+1j*np.array(old["y_imag"])
        kappa = math.sqrt(6)*zeta.conjugate()-6*physical["B"]-6*np.dot(uc,yy.conjugate())
        first = (physical["tau_full1"]
                 +np.dot(np.array(physical["H_full_row1"])[1:],yy.conjugate())
                 +kappa*physical["u_c_full"][0])
        full = (tau_fn+(h_fn-radial.monomial[:,1:])@yy.conjugate()
                +kappa*u_fn+first*radial.circle)
        gamma = gamma_left[label]*(1-blend)+gamma_right[label]*blend
        scalar = (physical["scalar_real"]-abs(zeta)**2
                  +2*math.sqrt(6)*physical["B"]*zeta.real-6*physical["B"]**2)
        rate = scalar+np.vdot(yy,aa@yy).real+max(2*(full-gamma.conjugate()*centering).real)
        rows.append({"label":label,"gamma":[gamma.real,gamma.imag],"sampled_rate":float(rate)})
    rates = {row["label"]:row["sampled_rate"] for row in rows}
    entry = {"radius":float(rtext),"blend":blend,"height":float(height.mid()),
             "reference_center":[float(cref.real.mid()),float(cref.imag.mid())],
             "b":b,"physical_data":physical,"coefficient_comparison":comparison,
             "vertex":rows,"worst_vertex":max(rates.values()),
             "coarse_cell":max(rates.values())+.125,"bilinear_cell":bilinear_cell(rates)}
    result["case"].append(entry)
    print(json.dumps({key:entry[key] for key in ["radius","height","worst_vertex","coarse_cell","bilinear_cell"]}),flush=True)
    Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2)+'\n')
