"""Finite positive-moment proposals in the pure imaginary reference frame.

Run: uv run --with numpy --with scipy --with cvxpy --with python-flint python
     <this-file> --radius <decimal> [--order <integer>] [--labels <label;...>]
The kappa Toeplitz body imposes the complete rational centering constraint.
All full-circle values are sampled discovery; no outward assertion is made.
"""

import importlib.util
import json
import math
import os
import sys
import time
from fractions import Fraction
from pathlib import Path

for name in ('OPENBLAS_NUM_THREADS', 'OMP_NUM_THREADS', 'MKL_NUM_THREADS',
             'VECLIB_MAXIMUM_THREADS', 'NUMEXPR_NUM_THREADS'):
    os.environ[name] = '1'

import cvxpy as cp
import numpy as np
from flint import acb, arb, ctx
from scipy.optimize import linprog

BASE = Path(__file__).parent
RADIUS = sys.argv[sys.argv.index('--radius') + 1] if '--radius' in sys.argv else '0.65'
ORDER = int(sys.argv[sys.argv.index('--order') + 1]) if '--order' in sys.argv else 24
LABELS = sys.argv[sys.argv.index('--labels') + 1].split(';') if '--labels' in sys.argv else None
REUSE_RADIUS = sys.argv[sys.argv.index("--reuse-radius")+1] if "--reuse-radius" in sys.argv else None
FIXED_GAMMA = "--fixed-gamma" in sys.argv
ANGLE_COUNT = 4096
START = time.monotonic()
ctx.prec = 256
spec = importlib.util.spec_from_file_location('physical55', BASE / 'one_nome_reference_physical_data_55.py')
physical_code = importlib.util.module_from_spec(spec)
spec.loader.exec_module(physical_code)
triangle_spec = importlib.util.spec_from_file_location('triangle55', BASE / 'one-nome-auxiliary-triangle-bound-55.py')
triangle_code = importlib.util.module_from_spec(triangle_spec)
triangle_spec.loader.exec_module(triangle_code)
GRID = json.loads((BASE / 'one-nome-positive-moment-grid-52.json').read_text())['grid']


def complex_mid(value):
    return complex(float(value.real.mid()), float(value.imag.mid()))


def actual_profile(radius_text):
    theta = arb(13) / 10
    p = acb(-theta / 17, -5 * arb.pi() / 102).exp()
    q, xi = p**50, acb(0, (-theta).exp())
    f1 = (3*xi-3*xi**2-p-q+2*p*q)/((1-p)*(1-q))
    phase0 = -(1-f1).arg()/2
    def old_phase(r):
        return (phase0.sin()*(1-r*r)/((1-r*r)**2+(2*r*phase0.sin()/(arb(49)/100))**2).sqrt()).asin()
    rb = arb(9)/10
    y0 = 2*rb*old_phase(rb).sin()/(1-rb*rb)
    r = arb(radius_text)
    phase = old_phase(r)
    if Fraction(radius_text) > Fraction(71,100):
        flat = (y0*(1-r*r)/(2*r)).asin()
        if Fraction(radius_text) >= Fraction(3,4):
            phase = flat
        else:
            t = 25*(r-arb(71)/100)
            blend = (-1/t).exp()/((-1/t).exp()+(-1/(1-t)).exp())
            phase = (1-blend)*phase+blend*flat
    center = acb(r*phase.cos(), r*phase.sin())
    height = 2*center.imag/(1-r*r)
    return center, height, center.atanh().real.tanh()


center, height, a_ball = actual_profile(RADIUS)
block = physical_code.reference_physical_blocks(height, order=ORDER)
c = complex_mid(block['center'])
a = float(a_ball.mid())
u = np.array([float(value.mid()) for value in block['u']])
H = np.array([[float(block['kernel_complex'][i,j].real.mid()) for j in range(ORDER)] for i in range(ORDER)])
H = (H+H.T)/2
A = np.eye(ORDER)-H+6*np.outer(u,u)
tau = np.array([float(value.real.mid()) for value in block['linear_complex']])
scalar = float(block['scalar_complex'].real.mid())
root_modes = np.sqrt(np.arange(1,ORDER+1))
angle = 2*np.pi*np.arange(ANGLE_COUNT)/ANGLE_COUNT
circle = np.exp(1j*angle)
monomial = circle[:,None]**np.arange(1,ORDER+1)[None,:]/root_modes[None,:]
centering = (circle-a)/(1-a*circle)
lp_matrix = np.column_stack([-np.ones(ANGLE_COUNT),-2*centering.real,-2*centering.imag])

# Complete retained output columns, with no output-moment truncation.
raw_H = np.zeros((ANGLE_COUNT,ORDER),complex)
for _, d_ball, t_ball in block['p_factor_data']:
    d, t = complex_mid(d_ball), complex_mid(t_ball)
    mapped = -d+t*circle/(1+d*circle)
    power = np.ones(ANGLE_COUNT,complex)
    constant = 1.+0j
    for k in range(ORDER):
        power *= mapped
        constant *= -d
        raw_H[:,k] -= (power-constant)/root_modes[k]
M = block['source_cutoff']
powers = ((circle+c)/(1+c*circle))[:,None]**np.arange(1,M+1)[None,:]
difference = powers-c**np.arange(1,M+1)[None,:]
coefficient = np.array([[complex_mid(value) for value in row] for row in block['nonvector_coefficient']])
gm = np.array([complex_mid(value) for value in block['nonvector_source']])
fm = np.array([complex_mid(value) for value in block['full_source']])
raw_H += difference @ (coefficient*(gm/np.arange(1,M+1))[:,None])
raw_tau = -np.log(1+c*circle)+difference @ (fm*c**np.arange(1,M+1)/np.arange(1,M+1))
reflection = (-np.arange(ANGLE_COUNT)) % ANGLE_COUNT
H_function = (raw_H+raw_H[reflection].conjugate())/2
tau_function = (raw_tau+raw_tau[reflection].conjugate())/2
u_function = monomial @ u

kappa = cp.Variable(ORDER+1,complex=True)
kk = cp.hstack([1.,kappa])
hmean = 2*a/(1+a*a)
eta = (1+a*a)/(1-a*a)**2
nu = eta*((1+a*a)*kk[1:ORDER+1]-a*(kk[:ORDER]+kk[2:ORDER+2]))
w = cp.multiply(1/root_modes,nu)
toeplitz = cp.bmat([[cp.Constant(1.) if j==k else kappa[j-k-1] if j>k
                    else cp.conj(kappa[k-j-1]) for k in range(ORDER+2)]
                   for j in range(ORDER+2)])
b_parameter = cp.Parameter(ORDER,complex=True)
constraints = [kappa[0]==hmean,toeplitz >> 0]
objective = 2*cp.real(cp.conj(b_parameter)@w)-cp.quad_form(w,cp.psd_wrap(A))
problem = cp.Problem(cp.Maximize(objective),constraints)
physical = {'order':ORDER,'height':float(height.mid()),'reference_center':[c.real,c.imag],
            'actual_center':[float(center.real.mid()),float(center.imag.mid())],
            'a':a,'H':H.tolist(),'tau':tau.tolist(),'scalar_real':scalar,'u':u.tolist(),'A':A.tolist(),
            'p_cutoff':block['p_cutoff'],'source_cutoff':M,
            'full_operator_tail':physical_code.upper(block['tails']['operator_norm']),
            'full_linear_function_tail':physical_code.upper(block['tails']['linear_function_sup_circle']),
            'full_column_function_tail':[physical_code.upper(value) for value in block['tails']['column_function_sup_circle']]}
result = {'status':'Pure imaginary reference kappa-primal and complete retained circle discovery only; no outward proof.',
          'radius_exact':RADIUS,'physical_data':physical,'grid':GRID,'case':[]}
output = BASE/('one-nome-reference-kappa-discovery-55-r'+RADIUS.replace('.','p')+'-j'+str(ORDER)+'.json')
reuse = None
if REUSE_RADIUS is not None:
    reuse_data = json.loads((BASE/('one-nome-reference-kappa-discovery-55-r'+REUSE_RADIUS.replace('.','p')+'-j'+str(ORDER)+'.json')).read_text())
    reuse = {row['label']:row for row in reuse_data['case']}
    output = BASE/('one-nome-reference-reuse-discovery-55-r'+RADIUS.replace('.','p')+'-from'+REUSE_RADIUS.replace('.','p')+'-j'+str(ORDER)+'.json')
    result['reuse_radius'] = REUSE_RADIUS
    result['fixed_gamma'] = FIXED_GAMMA
if output.exists():
    previous = json.loads(output.read_text())
    assert previous['radius_exact'] == RADIUS and previous['physical_data']['order'] == ORDER
    result['case'] = previous['case']
print(json.dumps({'stage':'physical_data_ready','radius':RADIUS,'height':physical['height'],'a':a,
                  'order':ORDER,'finite_stable_gap':float(np.linalg.eigvalsh(A)[0]),
                  'elapsed_seconds':time.monotonic()-START}),flush=True)
for vertex in GRID['vertex']:
    label = vertex['label']
    if any(row['label'] == label for row in result['case']):
        continue
    if LABELS is not None and label not in LABELS:
        continue
    zeta = complex(*vertex['zeta'])
    b = tau+math.sqrt(6)*zeta*u
    b_parameter.value = b
    if reuse is None:
        problem.solve(solver='CLARABEL',max_iter=200,tol_gap_abs=1e-9,tol_feas=1e-9,tol_gap_rel=1e-9,warm_start=True)
        assert w.value is not None,(label,problem.status)
        ww = np.asarray(w.value).copy()
        solver_status = problem.status
    else:
        ww = np.array(reuse[label]['y_real'])+1j*np.array(reuse[label]['y_imag'])
        solver_status = 'Fixed reused finite trial; no QP'
    kcoef = math.sqrt(6)*zeta.conjugate()-6*np.dot(u,ww.conjugate())
    residual = tau_function+(H_function-monomial)@ww.conjugate()+kcoef*u_function
    if FIXED_GAMMA:
        assert reuse is not None
        gr,gi = reuse[label]['gamma']
        support = float(np.max(2*(residual-complex(gr,gi).conjugate()*centering).real))
    else:
        fit = linprog([1.,0.,0.],A_ub=lp_matrix,b_ub=-2*residual.real,bounds=[(None,None)]*3,
                      method='highs',options={'threads':1})
        assert fit.success,(label,fit.message)
        support,gr,gi = fit.x
    sigma = scalar-abs(zeta)**2
    quadratic = float(np.vdot(ww,A@ww).real)
    finite_action = sigma+2*np.vdot(b,ww).real-quadratic
    complete_indicator = sigma+quadratic+support
    row = {'label':label,'zeta':vertex['zeta'],'y_real':ww.real.tolist(),'y_imag':ww.imag.tolist(),
           'gamma':[float(gr),float(gi)],'finite_action':float(finite_action),
           'sampled_complete_rate':float(complete_indicator),'sampled_support':float(support),
           'scalar':sigma,'quadratic':quadratic,'solver_status':solver_status,
           'elapsed_seconds':time.monotonic()-START}
    result['case'].append(row)
    output.write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({key:row[key] for key in ['label','zeta','solver_status','finite_action','sampled_complete_rate','elapsed_seconds']}),flush=True)
if len(result['case']) == len(GRID['vertex']):
    values = {row['label']:Fraction(row['sampled_complete_rate']) for row in result['case']}
    bound,cells = triangle_code.cover_maximum(values,GRID['cell'])
    result['sampled_triangle_cell'] = float(bound)
    result['sampled_triangle_cell_exact'] = str(bound)
    result['sampled_worst_vertex'] = max(float(value) for value in values.values())
    output.write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({'stage':'grid_finished','sampled_triangle_cell':float(bound),
                      'sampled_worst_vertex':result['sampled_worst_vertex'],'elapsed_seconds':time.monotonic()-START}),flush=True)
