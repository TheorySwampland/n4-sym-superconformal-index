# /// script
# dependencies = ["python-flint==0.9.0", "numpy", "scipy"]
# ///
"""Fixed-witness discovery on the actual batch54 middle profile.

No moment optimizer or outward certificate is run. Only centering slopes
are optimized by finite circle LPs. Every maximum is sampled discovery.
"""

import importlib.util
import json
import math
import os
from pathlib import Path
from fractions import Fraction

for key in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS",
            "VECLIB_MAXIMUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ[key] = "1"

import numpy as np
from flint import acb, arb
from scipy.optimize import linprog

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


result={"status":"Actual psi54 middle-profile sampled support discovery; no outward circle or parameter certificate.",
        "reference_automorphism":str(a0),"profile":"psi54 preserved through .71, smooth join .71-.75, plateau >=.75",
        "case":[]}
output_path=Path(__file__).with_suffix('.json')
if output_path.exists():result=json.loads(output_path.read_text())
original_phase=phase0
for rtext in ('0.6','0.65','0.675','0.71','0.72','0.73','0.74'):
    if any(row['radius_exact']==rtext for row in result['case']):continue
    r=arb(rtext)
    old_phase=(original_phase.sin()*(1-r*r)
               /((1-r*r)**2+(2*r*original_phase.sin()/(arb(49)/100))**2).sqrt()).asin()
    flat_phase=(height0*(1-r*r)/(2*r)).asin()
    tt=25*(r-arb(71)/100)
    if Fraction(rtext)<=Fraction(71,100):blend=arb(0)
    elif Fraction(rtext)>=Fraction(3,4):blend=arb(1)
    else:blend=(-1/tt).exp()/((-1/tt).exp()+(-1/(1-tt)).exp())
    phase=old_phase*(1-blend)+flat_phase*blend
    c=acb(r*phase.cos(),r*phase.sin())
    height=2*c.imag/(1-r*r)
    tref=height/((1+height*height).sqrt()+1)
    cref=(acb(a0)+acb(0,tref))/(1+acb(0,a0*tref))
    rref=abs(cref)
    select_sine=((arb(49)/100)/2*(1/rref-rref)
                 /(((arb(49)/100)/height)**2-1).sqrt())
    radial.phase0=select_sine.asin()
    physical,factor_data,coefficient=radial.physical_at(str(rref.mid()))
    tau_fn,h_fn,u_fn,comparison=radial.circle_functions(physical,factor_data,coefficient)
    b=float((s0-c.atanh().real).tanh().mid())
    centering=(radial.circle+b)/(1+b*radial.circle)
    lp_matrix=np.column_stack([-np.ones(radial.ANGLE_COUNT),-2*centering.real,-2*centering.imag])
    aa=np.array(physical['A']);uc=np.array(physical['u_c']);rows=[]
    for old in grid['case']:
        label=old['label'];zeta=complex(*old['zeta'])
        yy=np.array(old['y_real'])+1j*np.array(old['y_imag'])
        kappa=math.sqrt(6)*zeta.conjugate()-6*physical['B']-6*np.dot(uc,yy.conjugate())
        first=(physical['tau_full1']+np.dot(np.array(physical['H_full_row1'])[1:],yy.conjugate())
               +kappa*physical['u_c_full'][0])
        full=(tau_fn+(h_fn-radial.monomial[:,1:])@yy.conjugate()+kappa*u_fn+first*radial.circle)
        fit=linprog([1.,0.,0.],A_ub=lp_matrix,b_ub=-2*full.real,bounds=[(None,None)]*3,
                    method='highs',options={'threads':1})
        assert fit.success,(rtext,label,fit.message)
        support,gr,gi=fit.x;gamma=complex(gr,gi)
        scalar=(physical['scalar_real']-abs(zeta)**2+2*math.sqrt(6)*physical['B']*zeta.real-6*physical['B']**2)
        quadratic=float(np.vdot(yy,aa@yy).real)
        rate=scalar+quadratic+support
        rows.append({'label':label,'zeta':old['zeta'],'y_real':old['y_real'],'y_imag':old['y_imag'],
                     'gamma':[float(gr),float(gi)],'sampled_rate':float(rate),
                     'sampled_support':float(support),'scalar':float(scalar),'quadratic':quadratic})
    rates={row['label']:row['sampled_rate'] for row in rows}
    entry={'radius':float(rtext),'radius_exact':rtext,'blend':float(blend.mid()),'height':float(height.mid()),
           'center':[float(c.real.mid()),float(c.imag.mid())],
           'reference_center':[float(cref.real.mid()),float(cref.imag.mid())],
           'b':b,'physical_data':physical,'coefficient_comparison':comparison,'vertex':rows,
           'worst_vertex':max(rates.values()),'coarse_cell':max(rates.values())+.125,
           'bilinear_cell':bilinear_cell(rates)}
    result['case'].append(entry)
    print(json.dumps({key:entry[key] for key in ['radius','blend','height','b','worst_vertex','coarse_cell','bilinear_cell']}),flush=True)
    Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2)+'\n')

triangle_spec = importlib.util.spec_from_file_location(
    'triangle55', BASE / 'one-nome-auxiliary-triangle-bound-55.py')
triangle_code = importlib.util.module_from_spec(triangle_spec)
triangle_spec.loader.exec_module(triangle_code)
for row in result['case']:
    value, _ = triangle_code.cover_maximum(
        {entry['label']: Fraction(entry['sampled_rate']) for entry in row['vertex']},
        grid['grid']['cell'])
    row['triangle_cell'] = float(value)
    row['triangle_cell_exact_sampled'] = str(value)
result['triangle_scope'] = (
    'Exact rational optimization of the Holder envelope of sampled vertex '
    'indicators; these are not certified physical upper bounds.')
output_path.write_text(json.dumps(result, indent=2) + '\n')
