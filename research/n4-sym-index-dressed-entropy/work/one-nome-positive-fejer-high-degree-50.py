"""Degree-48 positive-centered-density discovery at actual-profile r=0.9.

Run: uv run --with numpy --with scipy python <this-file>
All circle angles are allowed. Values are discovery lower tests, not upper
bounds or certificates. One numerical thread; no particle-rank calculation.
"""

import cmath
import json
import math
import os
from pathlib import Path

for variable in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS",
                 "VECLIB_MAXIMUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ[variable] = "1"

import numpy as np
from scipy.optimize import minimize

DEGREE = 48
ANGLE_COUNT = 96
P_CUTOFF = 150
THETA = 1.3
p = cmath.exp(-THETA/17-5j*math.pi/102)
q = p**50
xi = 1j*math.exp(-THETA)
f1 = (3*xi-3*xi**2-p-q+2*p*q)/((1-p)*(1-q))
phase0 = -cmath.phase(1-f1)/2
constant_phase = math.atan2(2,3)
angles = 2*math.pi*np.arange(ANGLE_COUNT)/ANGLE_COUNT
ks = np.arange(2,DEGREE+1)
moment_map = (1-ks[:,None]/(DEGREE+1))*np.exp(1j*ks[:,None]*angles[None,:])
map_y = moment_map/np.sqrt(ks)[:,None]
constraints = np.vstack([np.ones(ANGLE_COUNT),np.cos(angles),np.sin(angles)])
binomial = np.zeros((DEGREE,DEGREE))
for k in range(1,DEGREE+1):
    for n in range(1,k+1):
        binomial[k-1,n-1] = math.comb(k-1,n-1)
row_indices = np.arange(DEGREE)[:,None]
column_indices = np.arange(DEGREE)[None,:]
power_indices = np.maximum(row_indices-column_indices,0)
sqrt_modes = np.sqrt(np.arange(1,DEGREE+1))
factors = [(p**n,-1) for n in range(1,P_CUTOFF+1)]
factors += [(q**n,-1) for n in range(1,4)]
factors += [(xi**power*p**a*q**b,multiplicity)
            for power,multiplicity in ((1,3),(2,-3))
            for b in range(4) for a in range(P_CUTOFF+1)]


def phase_at(radius):
    boundary = math.asin(math.sin(phase0)*(1-radius*radius)
                         /math.sqrt((1-radius*radius)**2
                         +(2*radius*math.sin(phase0)/.49)**2))
    if radius <= .36:
        return constant_phase
    if radius >= .37:
        return boundary
    t = (radius-.36)/.01
    step = math.exp(-1/t)/(math.exp(-1/t)+math.exp(-1/(1-t)))
    return (1-step)*constant_phase+step*boundary


def coefficients(radius):
    phase = phase_at(radius)
    c = radius*cmath.exp(1j*phase)
    quadratic = np.zeros((DEGREE,DEGREE),complex)
    cpowers = c**np.arange(DEGREE+1)
    linear = (-1.)**np.arange(DEGREE+1)*cpowers
    for a,multiplicity in factors:
        d = c*(1-a)/(1-a*c*c)
        t = a*(1-c*c)**2/(1-a*c*c)**2
        dpowers = (-d)**np.arange(DEGREE)
        v = sqrt_modes[:,None]*binomial*dpowers[power_indices]
        weights = t**np.arange(1,DEGREE+1)/np.arange(1,DEGREE+1)
        quadratic += multiplicity*((v*weights[None,:])@v.T)
        linear += multiplicity*(-1.)**np.arange(DEGREE+1)*(d**np.arange(DEGREE+1)-cpowers)
    h = np.real(quadratic[1:,1:])
    tau = np.real(linear[2:])/np.sqrt(ks)
    scalar = cmath.log(1-c*c)
    for m in range(1,101):
        fm = (3*xi**m-3*xi**(2*m)-p**m-q**m+2*(p*q)**m)/((1-p**m)*(1-q**m))
        scalar += fm*c**(2*m)/m
    return phase,c,h,tau,scalar.real


def solve(radius):
    phase,c,h,tau,scalar = coefficients(radius)
    q_weight = np.real(map_y.conjugate().T@(h-np.eye(DEGREE-1))@map_y)
    ell = np.real(map_y).T@tau
    def value(weights):
        return scalar+2*ell@weights+weights@q_weight@weights
    def objective(weights):
        return -value(weights)
    def gradient(weights):
        return -2*(ell+q_weight@weights)
    uniform = np.full(ANGLE_COUNT,1/ANGLE_COUNT)
    old_data = json.loads(Path(__file__).with_name('one-nome-positive-fejer-search-50.json').read_text())
    old = next(row for row in old_data['case'] if row['radius'] == .9)
    old_weights = np.array(old['weights'])
    old_moments = np.array(old['moments_real'])+1j*np.array(old['moments_imaginary'])
    sample_density = (1+2*np.real(np.exp(-1j*angles[:,None]*np.arange(2,25)[None,:])@old_moments))/ANGLE_COUNT
    sample_density = np.maximum(sample_density,0)
    sample_density /= sample_density.sum()
    starts = [uniform,old_weights,sample_density]
    weights = .02*uniform
    weights[[11,11+ANGLE_COUNT//2]] += .49
    starts.append(weights)
    for shift in (7,19):
        weights = .02*uniform
        weights[[(shift+j*ANGLE_COUNT//3)%ANGLE_COUNT for j in range(3)]] += .98/3
        starts.append(weights)
    best = None
    attempts = []
    for initial in starts:
        fit = minimize(objective,initial,jac=gradient,method='SLSQP',
                       bounds=[(0,1)]*ANGLE_COUNT,
                       constraints={'type':'eq','fun':lambda w:constraints@w-np.array([1.,0.,0.]),
                                    'jac':lambda w:constraints},
                       options={'ftol':5e-12,'maxiter':600})
        residual = float(np.max(np.abs(constraints@fit.x-np.array([1.,0.,0.]))))
        attempts.append({'action':float(-fit.fun),'success':bool(fit.success),
                         'constraint_residual':residual,'minimum_weight':float(min(fit.x))})
        if best is None or fit.fun < best.fun:
            best = fit
    moments = moment_map@best.x
    return {'radius':radius,'phase':phase,'center_real':c.real,'center_imaginary':c.imag,
            'circle_height':2*c.imag/(1-radius*radius),'scalar_real':scalar,
            'computed_positive_density_action':float(-best.fun),'solver_success':bool(best.success),
            'constraint_residual':(constraints@best.x-np.array([1.,0.,0.])).tolist(),
            'minimum_weight':float(min(best.x)),'weights':best.x.tolist(),
            'moments_real':moments.real.tolist(),'moments_imaginary':moments.imag.tolist(),
            'attempt':attempts}


rows = []
for radius in (.9,):
    result = solve(radius)
    rows.append(result)
    print(radius,result['phase'],result['computed_positive_density_action'],
          result['solver_success'],max(abs(x) for x in result['constraint_residual']),flush=True)
    Path(__file__).with_suffix('.json').write_text(json.dumps({
        'status':'Uncertified degree-48 positive Fejer-density discovery, seeded from degree 24; never a global upper bound.',
        'degree':DEGREE,'angle_count':ANGLE_COUNT,'p_cutoff':P_CUTOFF,
        'physical_factor_count':len(factors),'case':rows},indent=2)+'\n')
    if result['solver_success'] and result['computed_positive_density_action'] > .01:
        break
