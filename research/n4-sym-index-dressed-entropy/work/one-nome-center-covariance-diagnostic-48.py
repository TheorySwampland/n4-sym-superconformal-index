"""One-point finite covariance-dual diagnostic; not an interval certificate.

Run with uv run --with numpy --with mpmath --with cvxpy python <this-file>.
The point r=0.7 belongs to the actual batch-45/47 phase profile.
All truncation and floating errors here remain uncertified.
"""

import cmath
import json
import math
from pathlib import Path

import cvxpy as cp
import mpmath as mp
import numpy as np

mp.mp.dps = 80
degree = 24
source_cutoff = 1000
radius = 0.7
minimum_gap = 0.1
vector_majorant = True
theta = mp.mpf(13) / 10
p = mp.exp(-theta / 17 - 5j * mp.pi / 102)
xi = 1j * mp.exp(-theta)
f = [None] + [
    (3*xi**m - 3*xi**(2*m) - p**m - p**(50*m) + 2*p**(51*m))
    / ((1-p**m)*(1-p**(50*m)))
    for m in range(1, source_cutoff+1)
]
psi0 = -mp.arg(1-f[1]) / 2
sine = mp.sin(psi0)
r = mp.mpf(7)/10
phase = mp.asin(sine*(1-r*r) / mp.sqrt((1-r*r)**2 + (2*r*sine/(mp.mpf(49)/100))**2))
c = r*mp.exp(1j*phase)
coefficients = np.zeros((source_cutoff, degree+1), complex)
for m in range(1, source_cutoff+1):
    previous = c**m
    current = m*(1-c*c)*previous/c
    coefficients[m-1, :2] = complex(previous), complex(current)
    for k in range(1, degree):
        following = ((m*(1-c*c)-k*(1+c*c))*current-c*(k-1)*previous)/(c*(k+1))
        coefficients[m-1, k+1] = complex(following)
        previous, current = current, following
modes = np.arange(2, degree+1)
weights = np.array([complex(f[m]/m) for m in range(1, source_cutoff+1)])
D = coefficients[:, 2:]*np.sqrt(modes)[None, :]
H = np.real(D.T @ (weights[:, None]*D))
original_H = H.copy()
vector_cap = None
if vector_majorant:
    chiral_weights = np.array([complex(3*(xi**m-xi**(2*m))/
                              ((1-p**m)*(1-p**(50*m)))/m)
                              for m in range(1, source_cutoff+1)])
    H = np.real(D.T @ (chiral_weights[:, None]*D))
    # Deliberately conservative small-q norm bound for the diagnostic.
    # A later witness must enclose this bound with outward arithmetic.
    a = float(abs(p**50))
    rr = float(abs(c))
    db = rr*(1+a)/(1-a*rr*rr)
    rb = a*(1+rr*rr)**2/((1-a*rr*rr)**2*(1-db*db))
    qb = db+rb*(1+db)
    assert qb < 1
    vector_cap = 0.5 + (rb/(1-qb*qb))/(1-a)
    H += vector_cap*np.eye(degree-1)
tau = np.sqrt(modes)*np.real(
    (weights*coefficients[:, 0]) @ coefficients[:, 2:]
    + np.array([(-1)**k*complex(c)**k/k for k in modes])
)
scalar = float(mp.re(mp.log(1-c*c) + sum(f[m]*c**(2*m)/m for m in range(1, source_cutoff+1))))

# G is the covariance multiplier on modes 1,...,degree. Mode 1 has mean
# zero but remains in the pointwise trigonometric polynomial h*G h.
G = cp.Variable((degree, degree), symmetric=True)
z = cp.Variable()
q0 = cp.sum(cp.multiply(1/np.arange(1, degree+1), cp.diag(G)))
eta = []
for n in modes:
    eta.append(math.sqrt(n)*sum(
        G[k-1, k+n-1]/math.sqrt(k*(k+n))
        for k in range(1, degree-n+1)
    ) if n < degree else cp.Constant(0.0))
source = tau + cp.hstack(eta)
A = np.eye(degree-1) - H + G[1:, 1:]
block = cp.bmat([[A, cp.reshape(source, (degree-1, 1), order='C')],
                 [cp.reshape(source, (1, degree-1), order='C'), cp.reshape(z, (1, 1), order='C')]])
problem = cp.Problem(cp.Minimize(q0+z), [G >> 0, A >> minimum_gap*np.eye(degree-1), block >> 0])
problem.solve(solver='CLARABEL', max_iter=150, tol_gap_abs=1e-9, tol_feas=1e-9, tol_gap_rel=1e-9)
assert G.value is not None
gv = (G.value + G.value.T)/2
av = np.eye(degree-1)-H+gv[1:, 1:]
eta_value = np.array([math.sqrt(n)*sum(gv[k-1, k+n-1]/math.sqrt(k*(k+n))
                       for k in range(1, degree-n+1)) for n in modes])
sv = tau + eta_value
cap = float(np.sum(np.diag(gv)/np.arange(1, degree+1)))
finite_rate = scalar + cap + float(sv @ np.linalg.solve(av, sv))
result = {
    'status': 'Uncertified one-point finite diagnostic; no full-mode, arithmetic, or interval enclosure.',
    'radius': radius, 'phase': float(phase), 'height': float(2*r*mp.sin(phase)/(1-r*r)),
    'degree': degree, 'source_cutoff': source_cutoff, 'minimum_gap_requested': minimum_gap,
    'solver_status': problem.status,
    'vector_majorant': vector_majorant, 'vector_cap': vector_cap,
    'original_finite_top_H': float(np.linalg.eigvalsh(original_H)[-1]),
    'scalar_real': scalar, 'finite_top_H': float(np.linalg.eigvalsh(H)[-1]),
    'G_minimum_eigenvalue': float(np.linalg.eigvalsh(gv)[0]),
    'A_minimum_eigenvalue': float(np.linalg.eigvalsh(av)[0]),
    'covariance_constant': cap, 'finite_covariance_rate': finite_rate,
    'G': gv.tolist(), 'H': H.tolist(), 'tau': tau.tolist(), 'eta': eta_value.tolist(),
}
Path(__file__).with_suffix('.json').write_text(json.dumps(result, indent=2)+'\n')
print(json.dumps({k:v for k,v in result.items() if k not in ('G','H','tau','eta')}, indent=2), flush=True)
