"""Fixed-reference witness discovery on the constant-height outer plateau.

Run: uv run --with numpy --with scipy --with python-flint python <this-file>
The physical basis and 37 trial vectors stay at the old r=.9 reference.
Only the real disk-automorphism centering function changes. No QP is solved.
"""

import importlib.util
import json
import math
import os
from pathlib import Path

for name in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS",
             "VECLIB_MAXIMUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ[name] = "1"

import numpy as np
from flint import acb, arb
from scipy.optimize import linprog

BASE = Path(__file__).parent
spec = importlib.util.spec_from_file_location(
    'radial_discovery_53',BASE/'one-nome-positive-moment-radial-discovery-53.py')
radial_code = importlib.util.module_from_spec(spec)
spec.loader.exec_module(radial_code)
GRID = json.loads((BASE/'one-nome-positive-moment-grid-52.json').read_text())
PHYSICAL = GRID['physical_data']
ORDER = PHYSICAL['order']
RADII = ('0.75','0.8','0.825','0.975','0.99','0.999','0.9999')
r0 = arb(9)/10
phase0 = radial_code.phase0
reference_phase = (phase0.sin()*(1-r0**2)
                   /((1-r0**2)**2+(2*r0*phase0.sin()/(arb(49)/100))**2).sqrt()).asin()
c0 = acb(r0*reference_phase.cos(),r0*reference_phase.sin())
height = 2*c0.imag/(1-r0**2)
s0 = c0.atanh().real
factor_data = []
for n in range(1,radial_code.P_CUTOFF+1):
    factor = radial_code.p_ball**n
    d = c0*(1-factor)/(1-factor*c0**2)
    t = factor*(1-c0**2)**2/(1-factor*c0**2)**2
    factor_data.append((radial_code.mid_complex(d),radial_code.mid_complex(t)))
coefficient = np.array([
    [radial_code.mid_complex(value) for value in radial_code.coefficients_power(m,c0)]
    for m in range(1,radial_code.SOURCE_CUTOFF+1)])
tau_function,H_function,u_function,comparison = radial_code.circle_functions(
    PHYSICAL,factor_data,coefficient)
A = np.array(PHYSICAL['A'])
uc = np.array(PHYSICAL['u_c'])
B = PHYSICAL['B']
circle = radial_code.circle
angles = radial_code.angle
base_rows = []
full_residual = []
for old in GRID['case']:
    zeta = complex(*old['zeta'])
    y0 = np.array(old['y_real'])+1j*np.array(old['y_imag'])
    kappa = math.sqrt(6)*zeta.conjugate()-6*B-6*np.dot(uc,y0.conjugate())
    first_harmonic = (PHYSICAL['tau_full1']
                      +np.dot(np.array(PHYSICAL['H_full_row1'])[1:],y0.conjugate())
                      +kappa*PHYSICAL['u_c_full'][0])
    normalized_residual = (tau_function
                           +(H_function-radial_code.monomial[:,1:])@y0.conjugate()
                           +kappa*u_function)
    full_residual.append(normalized_residual+first_harmonic*circle)
    sigma = (PHYSICAL['scalar_real']-abs(zeta)**2
             +2*math.sqrt(6)*B*zeta.real-6*B*B)
    quadratic = float(np.vdot(y0,A@y0).real)
    base_rows.append({
        'label':old['label'],'zeta':old['zeta'],
        'y_real':old['y_real'],'y_imag':old['y_imag'],
        'kappa':[kappa.real,kappa.imag],
        'restored_first_harmonic':[first_harmonic.real,first_harmonic.imag],
        'base_scalar':float(sigma),'base_quadratic':quadratic,
    })
full_residual = np.column_stack(full_residual)
print('fixed reference basis ready',len(base_rows),'witnesses',comparison,flush=True)

saved=json.loads((BASE/'one-nome-positive-moment-plateau-discovery-54.json').read_text())
output={'status':'Sampled circle discovery with exact floating parameter-arc maximization; no outward certificate.',
        'profile':'Batch54 earlier plateau from r=3/4; new smooth join r=.71 to .75','case':[]}
def bp(rt):
    r=arb(rt);sy=height*(1-r*r)/(2*r)
    cc=acb(r*(1-sy*sy).sqrt(),r*sy)
    return float((s0-cc.atanh().real).tanh().mid())
for lo,hi,ref in [('0.75','0.8','0.75'),('0.75','0.775','0.75'),('0.775','0.8','0.8')]:
    slopes=next(row for row in saved['case'] if row['radius_exact']==ref)['case']
    slopes={row['label']:complex(*row['gamma']) for row in slopes}
    bmin,bmax=bp(hi),bp(lo)
    phi1=np.angle((circle+bmin)/(1+bmin*circle));phi2=np.angle((circle+bmax)/(1+bmax*circle))
    L=np.minimum(phi1,phi2);H=np.maximum(phi1,phi2)
    rates=[]
    for j,old in enumerate(base_rows):
        gamma=slopes[old['label']];q=np.angle(gamma)
        cosmin=np.minimum(np.cos(L-q),np.cos(H-q))
        critical=np.ceil((L-q-np.pi)/(2*np.pi)) <= np.floor((H-q-np.pi)/(2*np.pi))
        cosmin=np.where(critical,-1.,cosmin)
        rate=old['base_scalar']+old['base_quadratic']+np.max(2*full_residual[:,j].real-2*abs(gamma)*cosmin)
        rates.append({'label':old['label'],'rate':float(rate),'gamma':[gamma.real,gamma.imag]})
    worst=max(rates,key=lambda row:row['rate'])
    row={'radial_interval':[lo,hi],'slope_reference':ref,'parameter_interval':[bmin,bmax],
         'worst_label':worst['label'],'worst_vertex':worst['rate'],'worst_cell':worst['rate']+1/8,'vertex':rates}
    output['case'].append(row)
    print(json.dumps({k:v for k,v in row.items() if k!='vertex'}),flush=True)
Path(__file__).with_suffix('.json').write_text(json.dumps(output,indent=2)+'\n')
