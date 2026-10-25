"""Finite positive-density diagnostic for the full conformal-center action.

Run with uv run --with mpmath --with numpy --with scipy python <this-file>.
No interval certificate or rank extrapolation is asserted by this script.
"""
import cmath
import json
import math
from pathlib import Path
import mpmath as mp
import numpy as np
from scipy.optimize import minimize

mp.mp.dps = 75
THETA = 1.3
SOURCE_CUTOFF = 1200
DEGREE = 24
GRID_HALF = 32
p = cmath.exp(-THETA / 17 - 5j * math.pi / 102)
xi = 1j * math.exp(-THETA)
ms = np.arange(1, SOURCE_CUTOFF + 1)
f = np.array([(3 * xi**m - 3 * xi**(2*m) - p**m - p**(50*m) + 2*p**(51*m)) /
              ((1-p**m)*(1-p**(50*m))) for m in ms])
ks = np.arange(2, DEGREE + 1)
angles = np.arange(GRID_HALF + 1) * math.pi / GRID_HALF
fejer = (1-ks[:, None]/(DEGREE+1))*np.cos(ks[:, None]*angles[None, :])
map_y = fejer / np.sqrt(ks)[:, None]
constraints = np.vstack([np.ones(GRID_HALF + 1), np.cos(angles)])


def matrix_at(radius, height):
    psi = math.asin(height*(1-radius*radius)/(2*radius))
    c = mp.mpc(radius*math.cos(psi), radius*math.sin(psi))
    C = np.zeros((SOURCE_CUTOFF, DEGREE + 1), dtype=complex)
    for m in range(1, SOURCE_CUTOFF + 1):
        previous = c**m
        current = m*(1-c*c)*previous/c
        C[m-1, 0], C[m-1, 1] = complex(previous), complex(current)
        for k in range(1, DEGREE):
            following = ((m*(1-c*c)-k*(1+c*c))*current-c*(k-1)*previous)/(c*(k+1))
            C[m-1, k+1] = complex(following)
            previous, current = current, following
    D = C[:, 2:] * np.sqrt(ks)[None, :]
    H = np.real(D.T @ ((f/ms)[:, None]*D))
    linear = np.sqrt(ks)*np.real((f*C[:, 0]/ms)@C[:, 2:] +
                np.array([(-1)**k*complex(c)**k/k for k in ks]))
    constant = (cmath.log(1-complex(c)**2) + sum(f[m-1]*complex(c)**(2*m)/m
                                             for m in range(1, SOURCE_CUTOFF+1))).real
    return psi, H, linear, constant


def solve(radius, height):
    psi, H, linear, constant = matrix_at(radius, height)
    Q = map_y.T@(H-np.eye(DEGREE-1))@map_y
    ell = map_y.T@linear
    def objective(weights):
        return -(constant+2*ell@weights+weights@Q@weights)
    def gradient(weights):
        return -2*(ell+Q@weights)
    rng = np.random.default_rng(4500)
    starts = [np.ones(GRID_HALF+1)/(GRID_HALF+1)]
    for _ in range(5):
        weights = rng.random(GRID_HALF+1)
        weights += weights[::-1]
        starts.append(weights/weights.sum())
    best = None
    for initial in starts:
        fit = minimize(objective, initial, jac=gradient, method='SLSQP',
                       bounds=[(0,1)]*(GRID_HALF+1),
                       constraints={'type':'eq','fun':lambda w:constraints@w-np.array([1.,0.]),
                                    'jac':lambda w:constraints},
                       options={'ftol':2e-12,'maxiter':800})
        if best is None or fit.fun < best.fun:
            best = fit
    weights = np.maximum(best.x, 0)
    return {'radius':radius, 'circle_height':height, 'phase':psi,
            'largest_quadratic_eigenvalue':float(np.linalg.eigvalsh(H)[-1]),
            'uniform_shape_action':constant, 'positive_density_action':float(-best.fun),
            'solver_success':bool(best.success), 'constraint_residual':(constraints@weights-np.array([1.,0.])).tolist(),
            'fejer_weights':weights.tolist(), 'moments':(fejer@weights).tolist()}

rows = []
for radius, height in ((.5,.3),(.7,.2),(.7,.3),(.7,.4),(.7,.49),(.9,.3),(.9,.49)):
    row = solve(radius,height)
    rows.append(row)
    print(radius,height,row['largest_quadratic_eigenvalue'],row['positive_density_action'],row['solver_success'], flush=True)
result = {'status':'Uncertified finite positive-density diagnostic, all physical source modes retained to a declared cutoff.',
          'theta':THETA, 'source_cutoff':SOURCE_CUTOFF, 'fejer_degree':DEGREE,
          'fejer_angle_grid_half':GRID_HALF, 'case':rows}
Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2)+'\n')
