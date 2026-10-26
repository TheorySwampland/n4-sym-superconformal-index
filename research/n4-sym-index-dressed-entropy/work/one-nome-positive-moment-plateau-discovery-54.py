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

output = {
    'status':'Floating fixed-reference support discovery on the constant-height plateau; no outward circle or b-interval certificate.',
    'computation_thread_limit':1,
    'reference_radius':'9/10',
    'reference_height_interval':[radial_code.lower(height),radial_code.upper(height)],
    'reference_hyperbolic_real_interval':[radial_code.lower(s0),radial_code.upper(s0)],
    'base_physical_data':PHYSICAL,'base_case':base_rows,'grid':GRID['grid'],
    'coefficient_comparison':comparison,
    'angle_count':radial_code.ANGLE_COUNT,'p_factor_cutoff':radial_code.P_CUTOFF,
    'source_cutoff':radial_code.SOURCE_CUTOFF,
    'centering_formula':'M_b(w)=(w+b)/(1+b*w), b=tanh(s0-Re(atanh(c_plateau(r))))',
    'case':[],
}
output_path = Path(__file__).with_suffix('.json')
for radius_text in RADII:
    radius = arb(radius_text)
    phase_sine = height*(1-radius**2)/(2*radius)
    c = acb(radius*(1-phase_sine**2).sqrt(),radius*phase_sine)
    s = c.atanh().real
    b_ball = (s0-s).tanh()
    b = float(b_ball.mid())
    centering = (circle+b)/(1+b*circle)
    lp_matrix = np.column_stack([-np.ones(radial_code.ANGLE_COUNT),
                                -2*centering.real,-2*centering.imag])
    radial = {
        'radius':float(radius_text),'radius_exact':radius_text,
        'actual_profile_plateau':float(radius_text)>=0.8,
        'interpretation':'Actual constant-height plateau' if float(radius_text)>=0.8 else 'Hypothetical constant-height diagnostic; actual join height varies',
        'plateau_center':[float(c.real.mid()),float(c.imag.mid())],
        'plateau_phase':float(phase_sine.asin().mid()),
        'hyperbolic_real':float(s.mid()),'b':b,
        'b_interval':[radial_code.lower(b_ball),radial_code.upper(b_ball)],'case':[],
    }
    for index,old in enumerate(base_rows):
        fit = linprog([1.,0.,0.],A_ub=lp_matrix,b_ub=-2*full_residual[:,index].real,
                      bounds=[(None,None)]*3,method='highs',options={'threads':1})
        assert fit.success,(radius_text,old['label'],fit.message)
        support,gamma_real,gamma_imag = fit.x
        rate = old['base_scalar']+old['base_quadratic']+support
        values = (2*full_residual[:,index].real
                  -2*(gamma_real*centering.real+gamma_imag*centering.imag))
        radial['case'].append({
            'label':old['label'],'zeta':old['zeta'],
            'y_real':old['y_real'],'y_imag':old['y_imag'],
            'gamma':[float(gamma_real),float(gamma_imag)],
            'sampled_complete_support':float(support),
            'sampled_complete_rate':float(rate),
            'base_scalar':old['base_scalar'],'base_quadratic':old['base_quadratic'],
            'maximum_angle':float(angles[np.argmax(values)]),
        })
    rates = {row['label']:row['sampled_complete_rate'] for row in radial['case']}
    radial['cell'] = [{
        'lower_left':cell['lower_left'],'vertex_label':cell['vertex_label'],
        'sampled_complete_cell_indicator':max(rates[label] for label in cell['vertex_label'])+1/8,
    } for cell in GRID['grid']['cell']]
    worst = max(radial['case'],key=lambda row:row['sampled_complete_rate'])
    radial['worst_vertex_label'] = worst['label']
    radial['worst_vertex_rate'] = worst['sampled_complete_rate']
    radial['worst_cell_rate'] = max(cell['sampled_complete_cell_indicator']
                                  for cell in radial['cell'])
    output['case'].append(radial)
    output_path.write_text(json.dumps(output,indent=2)+'\n')
    print(json.dumps({
        'radius':float(radius_text),'b':b,'worst_vertex_label':worst['label'],
        'worst_vertex_rate':radial['worst_vertex_rate'],
        'worst_cell_rate':radial['worst_cell_rate'],
    }),flush=True)

output['scope'] = ('All physical coefficients, finite trial vectors, auxiliary variables, scalar terms, '
                   'and finite quadratic terms are fixed at the existing r=.9 base. '
                   'Only the exact real-automorphism centering function changes with the plateau radius, '
                   'and only gamma is optimized. The nonpositive affine penalty is discarded as directed '
                   'by the fixed-reference comparison. Circle sampling and variation between the sampled radii '
                   'remain discovery; no QP or new physical matrix extraction was performed.')
output_path.write_text(json.dumps(output,indent=2)+'\n')
