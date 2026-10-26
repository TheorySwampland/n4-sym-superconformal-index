"""Positive Toeplitz-moment QP discovery at actual-profile radius 0.9.

Run: uv run --with python-flint --with numpy --with cvxpy python <file> --order 24
The physical coefficient extraction is reused from batch 50; the J=24 data
are read directly from its existing output. This is discovery, not a
complete source/mode-tail, auxiliary-disk, or outward solver certificate.
"""

import argparse
import json
import math
import os
from pathlib import Path

for key in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "VECLIB_MAXIMUM_THREADS",
            "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ[key] = "1"

import cvxpy as cp
import numpy as np
from flint import acb, acb_mat, arb, ctx

parser = argparse.ArgumentParser()
parser.add_argument("--order", type=int, default=24)
parser.add_argument("--max-alternations", type=int, default=35)
parser.add_argument("--metadata-only", action="store_true")
args = parser.parse_args()
ORDER = args.order
P_CUTOFF = 220
SOURCE_CUTOFF = 100
ctx.prec = 320
work = Path(__file__).parent
theta = arb(13)/10
p = acb(-theta/17, -5*arb.pi()/102).exp()
q = p**50
xi = acb(0, (-theta).exp())
P, Q, X = abs(p), abs(q), abs(xi)
f1 = (3*xi-3*xi**2-p-q+2*p*q)/((1-p)*(1-q))
psi0 = -(1-f1).arg()/2
radius = arb(9)/10
phase = (psi0.sin()*(1-radius*radius)
         /((1-radius*radius)**2+(2*radius*psi0.sin()/(arb(49)/100))**2).sqrt()).asin()
c = acb(radius*phase.cos(), radius*phase.sin())
hyperbolic = c.atanh()
automorphism_a = hyperbolic.real.tanh()
reference_center = acb(0, hyperbolic.imag.tan())
sqrt_k = [arb(k).sqrt() for k in range(1, ORDER+1)]
modes = np.arange(2, ORDER+1)
root_modes = np.sqrt(modes)
u_numerator = [99448633, 2154414, -10207616, 901492, 554717,
               -109245, -11785, 4823, -590, 209, 7, -46, 11, 2, -2]
u = [arb(value)/10**8 for value in u_numerator]


def upper(value):
    return math.nextafter(float(value.upper()), math.inf)


def real_array(matrix):
    result = np.zeros((matrix.nrows(), matrix.ncols()))
    error = arb(0)
    for i in range(matrix.nrows()):
        for j in range(matrix.ncols()):
            value = matrix[i,j].real
            result[i,j] = float(value.mid())
            error += abs(value-arb(result[i,j]))**2
    return result, upper(error.sqrt())


def geometric_weighted_tail(z, n):
    assert z < 1
    return z**(n+1)*((n+1)-n*z)/(1-z)**2


def physical_coefficients():
    if ORDER == 24:
        old = next(row for row in json.loads(
            (work/'one-nome-profile-covariance-discovery-50.json').read_text())['case']
                   if row['radius'] == .9)
        first_row = [acb(0) for _ in range(ORDER)]
        first_source = -c
        for factor_index in range(1,P_CUTOFF+1):
            factor = p**factor_index
            d = c*(1-factor)/(1-factor*c*c)
            t = factor*(1-c*c)**2/(1-factor*c*c)**2
            for k in range(1,ORDER+1):
                first_row[k-1] -= sqrt_k[k-1]*t*(-d)**(k-1)
            first_source += d-c
        for m in range(1,SOURCE_CUTOFF+1):
            gm = 3*(xi**m-xi**(2*m))/((1-p**m)*(1-q**m))-q**m/(1-q**m)
            previous = c**m
            current = m*(1-c*c)*previous/c
            v1 = current
            first_source += gm*c**m*v1/m
            for k in range(1,ORDER+1):
                first_row[k-1] += gm*v1*sqrt_k[k-1]*current/m
                following = ((m*(1-c*c)-k*(1+c*c))*current
                             -c*(k-1)*previous)/(c*(k+1))
                previous,current = current,following
        return np.array(old['H']), np.array(old['tau']), old['scalar_real'], {
            'coefficient_source':'Existing batch-50 J=24 actual-r=0.9 output; no recertification run.',
            'finite_matrix_input_error':old['finite_matrix_input_error'],
            'finite_physical_operator_error':old['finite_physical_operator_error'],
            'H_full_row1':[float(value.real.mid()) for value in first_row],
            'tau_full1':float(first_source.real.mid()),
        }
    # Reuse the physical-factor/source extraction of the batch-50 script.
    binomial = [[math.comb(k-1,n-1) if n <= k else 0
                 for n in range(1,ORDER+1)] for k in range(1,ORDER+1)]
    cpower = [c**k for k in range(ORDER+1)]
    vector = acb_mat(ORDER, ORDER)
    linear_vector = [acb(0) for _ in range(ORDER+1)]
    scalar = (1-c*c).log()
    for factor_index in range(1, P_CUTOFF+1):
        factor = p**factor_index
        d = c*(1-factor)/(1-factor*c*c)
        t = factor*(1-c*c)**2/(1-factor*c*c)**2
        powers = [(-d)**k for k in range(ORDER+1)]
        v = acb_mat([[sqrt_k[k-1]*binomial[k-1][n-1]*powers[k-n]
                      if n <= k else 0 for n in range(1,ORDER+1)]
                     for k in range(1,ORDER+1)])
        weighted = acb_mat([[v[ell-1,n-1]*t**n/n for ell in range(1,ORDER+1)]
                            for n in range(1,ORDER+1)])
        vector -= v*weighted
        for k in range(1,ORDER+1):
            linear_vector[k] -= (-1)**k*(d**k-cpower[k])/sqrt_k[k-1]
        scalar += (1-factor*c*c).log()
    coefficient = acb_mat(ORDER, SOURCE_CUTOFF)
    weighted = acb_mat(SOURCE_CUTOFF, ORDER)
    linear_weight = acb_mat(SOURCE_CUTOFF, 1)
    for m in range(1, SOURCE_CUTOFF+1):
        gm = 3*(xi**m-xi**(2*m))/((1-p**m)*(1-q**m))-q**m/(1-q**m)
        previous = c**m
        current = m*(1-c*c)*previous/c
        for k in range(1,ORDER+1):
            value = sqrt_k[k-1]*current
            coefficient[k-1,m-1] = value
            weighted[m-1,k-1] = value*gm/m
            following = ((m*(1-c*c)-k*(1+c*c))*current
                         -c*(k-1)*previous)/(c*(k+1))
            previous, current = current, following
        linear_weight[m-1,0] = gm*c**m/m
        scalar += gm*c**(2*m)/m
    rem_linear = coefficient*linear_weight
    h_full, input_error = real_array(vector+coefficient*weighted)
    tau = np.array([float((linear_vector[k]+rem_linear[k-1,0]
                           +(-1)**k*cpower[k]/sqrt_k[k-1]).real.mid())
                    for k in range(2,ORDER+1)])
    amax = P**(P_CUTOFF+1)
    omitted = amax/(1-P)
    db = radius*(1+amax)/(1-amax*radius*radius)
    radius_per_a = abs(1-c*c)**2/((1-amax*radius*radius)**2*(1-db*db))
    outer = db+amax*radius_per_a*(1+db)
    vector_error = omitted*radius_per_a/(1-outer*outer)
    height = 2*c.imag/(1-radius*radius)
    image_outer = (1+height*height).sqrt()+height
    image_radius = abs(1-c*c)/(1-radius*radius)
    rem_error = (image_radius/image_outer)**2*(
        3*(geometric_weighted_tail(X*image_outer**2,SOURCE_CUTOFF)
           +geometric_weighted_tail(X*X*image_outer**2,SOURCE_CUTOFF))
          /((1-P**(SOURCE_CUTOFF+1))*(1-Q**(SOURCE_CUTOFF+1)))
        +geometric_weighted_tail(Q*image_outer**2,SOURCE_CUTOFF)
          /(1-Q**(SOURCE_CUTOFF+1)))
    h = (h_full[1:,1:]+h_full[1:,1:].T)/2
    return h, tau, float(scalar.real.mid()), {
        'coefficient_source':'Batch-50 physical extraction at the new requested moment order.',
        'finite_matrix_input_error':input_error,
        'finite_physical_operator_error':upper(vector_error+rem_error),
        'H_full_row1':h_full[0].tolist(),
        'tau_full1':float((linear_vector[1]+rem_linear[0,0]-c).real.mid()),
    }


transported = [arb(0) for _ in range(ORDER)]
for ell, value in enumerate(u, start=1):
    previous = automorphism_a**ell
    current = ell*(1-automorphism_a**2)*previous/automorphism_a
    for k in range(1,ORDER+1):
        transported[k-1] += value*sqrt_k[k-1]*current/arb(ell).sqrt()
        following = ((ell*(1-automorphism_a**2)-k*(1+automorphism_a**2))*current
                     -automorphism_a*(k-1)*previous)/(automorphism_a*(k+1))
        previous, current = current, following
u_c_full = np.array([float(value.mid()) for value in transported])
u_c = u_c_full[1:]
u_beta_arb = sum(value*automorphism_a**k/arb(k).sqrt()
                 for k,value in enumerate(u,start=1))
u_beta = float(u_beta_arb.mid())
h, tau, scalar, coefficient_metadata = physical_coefficients()
scalar_enclosure = (1-c*c).log()
for n in range(1,P_CUTOFF+1):
    scalar_enclosure += (1-p**n*c*c).log()
for m in range(1,SOURCE_CUTOFF+1):
    gm = 3*(xi**m-xi**(2*m))/((1-p**m)*(1-q**m))-q**m/(1-q**m)
    scalar_enclosure += gm*c**(2*m)/m
scalar_vector_tail = (radius**2*P**(P_CUTOFF+1)
                      /((1-P)*(1-radius**2*P**(P_CUTOFF+1))))
source_start = SOURCE_CUTOFF+1
scalar_remaining_tail = (
    3*((X*radius**2)**source_start/(1-X*radius**2)
       +(X**2*radius**2)**source_start/(1-X**2*radius**2))
      /((1-P**source_start)*(1-Q**source_start))
    +(Q*radius**2)**source_start/((1-Q*radius**2)*(1-Q**source_start))
    )/source_start
scalar_tail = scalar_vector_tail+scalar_remaining_tail
transport_input_errors = [abs(value-arb(float_value)) for value,float_value
                          in zip(transported,u_c_full)]
coefficient_metadata.update({
    'scalar_input_error':upper(abs(scalar_enclosure.real-arb(scalar))),
    'scalar_complete_omitted_source_error':upper(scalar_tail),
    'scalar_complete_interval':[
        math.nextafter(float((scalar_enclosure.real-scalar_tail).lower()),-math.inf),
        upper(scalar_enclosure.real+scalar_tail)],
    'u_c_input_error_norm':upper(sum(error**2 for error in transport_input_errors[1:]).sqrt()),
    'u_c_full_input_error_norm':upper(sum(error**2 for error in transport_input_errors).sqrt()),
    'B_interval':[math.nextafter(float(u_beta_arb.lower()),-math.inf),upper(u_beta_arb)],
    'B_input_error':upper(abs(u_beta_arb-arb(u_beta))),
})
q_c = h-6*np.outer(u_c,u_c)
a_c = np.eye(ORDER-1)-q_c
a_c = (a_c+a_c.T)/2
gap = float(np.linalg.eigvalsh(a_c)[0])
assert gap > .099
print('coefficient block', ORDER, 'stable finite gap', gap, 'u_beta', u_beta, flush=True)

moments = cp.Variable(ORDER, complex=True)
y_expression = cp.multiply(1/root_modes, moments[1:])
b_parameter = cp.Parameter(ORDER-1, complex=True)
toeplitz = cp.bmat([[cp.Constant(1.0) if j == k
                    else moments[j-k-1] if j > k
                    else cp.conj(moments[k-j-1])
                    for k in range(ORDER+1)] for j in range(ORDER+1)])
centering_constraint = moments[0] == 0
positive_constraint = toeplitz >> 0
objective = (2*cp.real(cp.conj(b_parameter)@y_expression)
             -cp.quad_form(y_expression, cp.psd_wrap(a_c)))
problem = cp.Problem(cp.Maximize(objective), [centering_constraint,positive_constraint])


def source_at(zeta):
    return tau+math.sqrt(6)*zeta*u_c-6*u_beta*u_c


def scalar_at(zeta):
    return (scalar-abs(zeta)**2+2*math.sqrt(6)*(zeta.conjugate()*u_beta).real
            -6*u_beta*u_beta)


def solve_inner(zeta):
    b_parameter.value = source_at(zeta)
    problem.solve(solver='CLARABEL',max_iter=150,
                  tol_gap_abs=2e-9,tol_feas=2e-9,tol_gap_rel=2e-9,
                  warm_start=True)
    assert moments.value is not None, problem.status
    moment = np.asarray(moments.value).copy()
    y_value = moment[1:]/root_modes
    b = source_at(zeta)
    value = scalar_at(zeta)+2*np.vdot(b,y_value).real-np.vdot(y_value,a_c@y_value).real
    return {
        'zeta':complex(zeta),'moment':moment,'y':y_value,'value':float(value),
        'status':problem.status,
        'centering_dual':complex(centering_constraint.dual_value),
        'PSD_dual':np.asarray(positive_constraint.dual_value).copy(),
        'toeplitz_minimum_eigenvalue':float(np.linalg.eigvalsh(
            np.asarray(toeplitz.value))[0]),
        'centering_residual':float(abs(moment[0])),
        'gradient':b-a_c@y_value,
    }


def serialize_complex(value):
    return {'real':np.asarray(value).real.tolist(),
            'imaginary':np.asarray(value).imag.tolist()}


def circle_support_witness(gradient):
    count = 4096
    angles = 2*math.pi*np.arange(count)/count
    ell = 2*np.real(np.exp(1j*angles[:,None]*modes[None,:])
                    @(np.conjugate(gradient)/root_modes))
    slope = cp.Variable(2)
    support = cp.Variable()
    constraint = (support+2*np.cos(angles)*slope[0]
                  +2*np.sin(angles)*slope[1] >= ell)
    witness_problem = cp.Problem(cp.Minimize(support),[constraint])
    witness_problem.solve(solver='CLARABEL',max_iter=150,tol_gap_abs=1e-10,
                          tol_feas=1e-10,tol_gap_rel=1e-10)
    assert slope.value is not None
    lambda_value = complex(slope.value[0],slope.value[1])
    residual = ell-2*np.real(lambda_value.conjugate()*np.exp(1j*angles))
    return {'lambda':serialize_complex(lambda_value),
            'sampled_support_upper_candidate':float(max(residual)),
            'sample_count':count,
            'largest_sample_angle':float(angles[np.argmax(residual)]),
            'solver_status':witness_problem.status}


output_path = Path(__file__).with_suffix('.json')
previous_run = []
if output_path.exists():
    old_output = json.loads(output_path.read_text())
    previous_run = old_output.get('previous_run',[])
    previous_run.append({'physical_data':old_output['physical_data'],
                         'case':old_output['case']})
physical_data = {
    'order':ORDER,'precision_bits':ctx.prec,
    'center':[float(c.real.mid()),float(c.imag.mid())],
    'physical_phase':float(phase.mid()),
    'reference_center_imaginary':float(reference_center.imag.mid()),
    'automorphism_a':float(automorphism_a.mid()),
    'B':u_beta,'u_c':u_c.tolist(),'u_c_full':u_c_full.tolist(),
    'scalar_real':scalar,'H':h.tolist(),'tau':tau.tolist(),
    'Q':q_c.tolist(),'A':a_c.tolist(),'finite_stable_gap':gap,
    'source_cutoff':SOURCE_CUTOFF,'p_factor_cutoff':P_CUTOFF,
    **coefficient_metadata,
}
if args.metadata_only:
    existing = json.loads(output_path.read_text())
    assert existing['physical_data']['order'] == ORDER
    existing['physical_data'].update(physical_data)
    for row in existing['case']:
        row['block_ascent_converged'] = row['history'][-1]['auxiliary_change'] < 2e-7
    output_path.write_text(json.dumps(existing,indent=2)+'\n')
    print(json.dumps(coefficient_metadata,indent=2),flush=True)
    raise SystemExit(0)
output = {
    'status':'Uncertified finite Toeplitz-moment and auxiliary block-ascent discovery; no complete auxiliary-disk upper bound.',
    'physical_radius':.9,'computation_thread_limit':1,
    'physical_data':physical_data,'case':[],'previous_run':previous_run,
}
starts = [('transported_uniform',complex(math.sqrt(6)*u_beta)),
          ('opposite_real',complex(-2)),
          ('imaginary',complex(0,2))]
for label,initial in starts:
    zeta = initial
    history = []
    fit = None
    for iteration in range(args.max_alternations):
        fit = solve_inner(zeta)
        proposed = math.sqrt(6)*(u_beta+np.vdot(u_c,fit['y']))
        if abs(proposed) > 3:
            proposed *= 3/abs(proposed)
        change = abs(proposed-zeta)
        history.append({'iteration':iteration,'zeta':serialize_complex(zeta),
                        'action':fit['value'],'auxiliary_change':float(change),
                        'solver_status':fit['status']})
        if iteration == 0 or change < 2e-7 or iteration+1 == args.max_alternations:
            print('start',label,'iteration',iteration,'action',fit['value'],
                  'zeta',zeta,'change',change,flush=True)
        if change < 2e-7:
            break
        zeta = proposed
    witness = circle_support_witness(fit['gradient'])
    rate_from_sampled_witness = (scalar_at(fit['zeta'])
        +np.vdot(fit['y'],a_c@fit['y']).real
        +witness['sampled_support_upper_candidate'])
    row = {
        'label':label,'finite_action':fit['value'],
        'block_ascent_converged':history[-1]['auxiliary_change'] < 2e-7,
        'zeta':[fit['zeta'].real,fit['zeta'].imag],
        'solver_status':fit['status'],
        'toeplitz_minimum_eigenvalue':fit['toeplitz_minimum_eigenvalue'],
        'centering_residual':fit['centering_residual'],
        'moments':serialize_complex(fit['moment']),
        'y_real':fit['y'].real.tolist(),'y_imag':fit['y'].imag.tolist(),
        'gradient':serialize_complex(fit['gradient']),
        'centering_dual':[fit['centering_dual'].real,fit['centering_dual'].imag],
        'PSD_dual':serialize_complex(fit['PSD_dual']),
        'support_witness':witness,
        'sampled_support_rate_candidate':float(rate_from_sampled_witness),
        'history':history,
    }
    output['case'].append(row)
    output_path.write_text(json.dumps(output,indent=2)+'\n')
    print('completed',label,'action',fit['value'],
          'sampled support candidate',rate_from_sampled_witness,flush=True)

output['largest_discovered_action'] = max(row['finite_action'] for row in output['case'])
output['scope'] = ('The finite inner QP is solved numerically with full Toeplitz positivity and m1=0. '
                 'Outer block ascent finds candidate stationary points only. '
                 'Sampled circle witnesses, finite solver arithmetic, and omitted moment/source tails '
                 'are not outward certificates.')
output_path.write_text(json.dumps(output,indent=2)+'\n')
print('final discovery',ORDER,output['largest_discovered_action'],flush=True)
