"""Coarse positive-moment QP grid on the localized auxiliary domain.

Run: uv run --with numpy --with cvxpy python <this-file>
One inner solve per vertex, with warm starts. All half-unit squares meeting
both rational disks are included; reflection covers the lower half-plane.
The output supplies candidate witnesses, not outward support certificates.
"""

import json
import math
import os
from fractions import Fraction
from pathlib import Path

for key in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "VECLIB_MAXIMUM_THREADS",
            "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ[key] = "1"

import cvxpy as cp
import numpy as np

work = Path(__file__).parent
source = json.loads((work/'one-nome-positive-moment-discovery-52.json').read_text())
physical = source['physical_data']
order = physical['order']
tau = np.array(physical['tau'])
u_c = np.array(physical['u_c'])
B = physical['B']
scalar = physical['scalar_real']
A = np.array(physical['A'])
modes = np.arange(2,order+1)
root_modes = np.sqrt(modes)
step = Fraction(1,2)
disk_center = Fraction(121,100)
disk_radius = Fraction(167,100)
global_radius = Fraction(3)


def squared_distance_to_interval(point, low, high):
    distance = max(low-point, Fraction(0), point-high)
    return distance*distance


def squared_distance_to_cell(center, i, j):
    return (squared_distance_to_interval(center, i*step, (i+1)*step)
            +squared_distance_to_interval(Fraction(0), j*step, (j+1)*step))


def key(vertex):
    return f'{vertex[0]},{vertex[1]}'


cells = []
vertices = set()
for j in range(math.ceil(disk_radius/step)):
    for i in range(math.floor((disk_center-disk_radius)/step),
                   math.ceil((disk_center+disk_radius)/step)):
        if (squared_distance_to_cell(disk_center,i,j) <= disk_radius*disk_radius
                and squared_distance_to_cell(Fraction(0),i,j) <= global_radius*global_radius):
            cell_vertices = [(i,j),(i+1,j),(i,j+1),(i+1,j+1)]
            vertices.update(cell_vertices)
            cells.append({'lower_left':[float(i*step),float(j*step)],
                          'vertex_label':[key(vertex) for vertex in cell_vertices]})
vertices = sorted(vertices,key=lambda vertex:(vertex[1],
                  vertex[0] if vertex[1]%2 == 0 else -vertex[0]))
print('rational cover',len(cells),'cells',len(vertices),'vertices',flush=True)

moments = cp.Variable(order,complex=True)
y_expression = cp.multiply(1/root_modes,moments[1:])
b_parameter = cp.Parameter(order-1,complex=True)
toeplitz = cp.bmat([[cp.Constant(1.) if j == k
                    else moments[j-k-1] if j > k
                    else cp.conj(moments[k-j-1])
                    for k in range(order+1)] for j in range(order+1)])
centering = moments[0] == 0
positive = toeplitz >> 0
objective = (2*cp.real(cp.conj(b_parameter)@y_expression)
             -cp.quad_form(y_expression,cp.psd_wrap(A)))
problem = cp.Problem(cp.Maximize(objective),[centering,positive])
output = {
    'status':'Coarse finite positive-moment QP discovery on an exact rational auxiliary cover; complete support bounds remain separate.',
    'computation_thread_limit':1,
    'physical_data':physical,
    'grid':{
        'spacing':'1/2',
        'localized_cover_disk_center':'121/100',
        'localized_cover_disk_radius':'167/100',
        'global_disk_radius':'3',
        'localization_padding':'1/4',
        'conditional_gaussian_loss_bound':'exp(-N^2/16)',
        'geometry':'Every upper-half half-unit square whose exact rational distance to each disk is no larger than that disk radius is retained, including boundary cells. This includes all squares intersecting the disk intersection.',
        'reflection':'The physical H, tau and transported u are real, so complex conjugation gives the lower-half-plane witnesses.',
        'cell_convexity_penalty':'1/8',
        'cell_count':len(cells),'vertex_count':len(vertices),
        'cell':cells,
        'vertex':[{'label':key(vertex),'zeta':[float(vertex[0]*step),float(vertex[1]*step)]}
                  for vertex in vertices],
    },
    'case':[],
}
output_path = Path(__file__).with_suffix('.json')
for index,vertex in enumerate(vertices):
    zeta = complex(float(vertex[0]*step),float(vertex[1]*step))
    b = tau+math.sqrt(6)*zeta*u_c-6*B*u_c
    sigma = scalar-abs(zeta)**2+2*math.sqrt(6)*(zeta.conjugate()*B).real-6*B*B
    b_parameter.value = b
    problem.solve(solver='CLARABEL',max_iter=150,tol_gap_abs=3e-9,
                  tol_feas=3e-9,tol_gap_rel=3e-9,warm_start=True)
    assert moments.value is not None,(key(vertex),problem.status)
    moment = np.asarray(moments.value).copy()
    y = moment[1:]/root_modes
    action = sigma+2*np.vdot(b,y).real-np.vdot(y,A@y).real
    gradient = b-A@y
    centering_dual = complex(centering.dual_value)
    row = {
        'label':key(vertex),'zeta':[zeta.real,zeta.imag],
        'finite_action':float(action),'solver_status':problem.status,
        'y_real':y.real.tolist(),'y_imag':y.imag.tolist(),
        'centering_dual':[centering_dual.real,centering_dual.imag],
        'gradient_real':gradient.real.tolist(),'gradient_imag':gradient.imag.tolist(),
        'centering_residual':float(abs(moment[0])),
        'toeplitz_minimum_eigenvalue':float(np.linalg.eigvalsh(np.asarray(toeplitz.value))[0]),
    }
    output['case'].append(row)
    output_path.write_text(json.dumps(output,indent=2)+'\n')
    print('vertex',index+1,'of',len(vertices),key(vertex),'action',float(action),
          problem.status,flush=True)

rates = {row['label']:row['finite_action'] for row in output['case']}
for cell in cells:
    cell['finite_convex_cell_indicator'] = max(rates[label] for label in cell['vertex_label'])+1/8
output['largest_finite_vertex_action'] = max(rates.values())
output['largest_finite_cell_indicator'] = max(cell['finite_convex_cell_indicator'] for cell in cells)
output['scope'] = ('Every listed inner QP was evaluated once. Finite solver output is discovery only. '
                   'The cell indicators omit the complete analytic support-circle corrections and '
                   'outward finite arithmetic; they are not full physical pressure bounds.')
output_path.write_text(json.dumps(output,indent=2)+'\n')
print('grid complete',output['largest_finite_vertex_action'],
      output['largest_finite_cell_indicator'],flush=True)
