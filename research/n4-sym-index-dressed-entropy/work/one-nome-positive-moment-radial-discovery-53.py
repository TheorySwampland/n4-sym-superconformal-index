"""Reuse the 52 moment witnesses on the pre-plateau varying-height profile.

Run: uv run --with numpy --with scipy --with python-flint python <this-file>
This combines the existing Arb physical coefficient extraction and complete
analytic-circle discovery formulas. Only the support slope is optimized;
there are no moment QP solves. Circle sampling remains discovery.
"""

import json
import math
import os
from pathlib import Path

for name in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS",
             "VECLIB_MAXIMUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ[name] = "1"

import numpy as np
from flint import acb, acb_mat, arb, ctx
from scipy.optimize import linprog

BASE = Path(__file__).parent
GRID = json.loads((BASE/'one-nome-positive-moment-grid-52.json').read_text())
DIRECTION = json.loads((BASE/'one-nome-chiral-rank-one-certificate-51.json').read_text())
ORDER = GRID['physical_data']['order']
P_CUTOFF = 260
SOURCE_CUTOFF = 100
ANGLE_COUNT = 4096
RADII = ('0.85', '0.875', '0.925', '0.95')
ctx.prec = 320
theta = arb(13)/10
p_ball = acb(-theta/17,-5*arb.pi()/102).exp()
q_ball = p_ball**50
xi_ball = acb(0,(-theta).exp())
P,Q,X = abs(p_ball),abs(q_ball),abs(xi_ball)
f1 = (3*xi_ball-3*xi_ball**2-p_ball-q_ball+2*p_ball*q_ball)/((1-p_ball)*(1-q_ball))
phase0 = -(1-f1).arg()/2
source_ball = [3*(xi_ball**m-xi_ball**(2*m))/((1-p_ball**m)*(1-q_ball**m))
               -q_ball**m/(1-q_ball**m) for m in range(1,SOURCE_CUTOFF+1)]
sqrt_k_ball = [arb(k).sqrt() for k in range(1,ORDER+1)]
u_ball = [arb(n)/DIRECTION['fixed_direction_denominator']
          for n in DIRECTION['fixed_direction_numerator'][:15]]
u = np.array([float(value.mid()) for value in u_ball])
ks = np.arange(1,ORDER+1)
sqrt_k = np.sqrt(ks)
orders = np.arange(1,SOURCE_CUTOFF+1)
angle = 2*np.pi*np.arange(ANGLE_COUNT)/ANGLE_COUNT
circle = np.exp(1j*angle)
monomial = circle[:,None]**ks[None,:]/sqrt_k[None,:]
binomial = [[math.comb(k-1,n-1) if n <= k else 0 for n in range(1,ORDER+1)]
             for k in range(1,ORDER+1)]
lp_matrix = np.column_stack([-np.ones(ANGLE_COUNT),-2*circle.real,-2*circle.imag])


def mid_complex(value):
    return complex(float(value.real.mid()),float(value.imag.mid()))


def upper(value):
    return math.nextafter(float(value.upper()),math.inf)


def lower(value):
    return math.nextafter(float(value.lower()),-math.inf)


def coefficients_power(m,center):
    previous = center**m
    current = m*(1-center**2)*previous/center
    row = []
    for k in range(1,ORDER+1):
        row.append(sqrt_k_ball[k-1]*current)
        following = ((m*(1-center**2)-k*(1+center**2))*current
                     -center*(k-1)*previous)/(center*(k+1))
        previous,current = current,following
    return row


def source_tail(scale,moment=0):
    def geometric(z):
        assert z < 1
        if moment == 0:
            return z**(SOURCE_CUTOFF+1)/(1-z)
        return z**(SOURCE_CUTOFF+1)*((SOURCE_CUTOFF+1)/(1-z)+z/(1-z)**2)
    return (3*(geometric(X*scale)+geometric(X**2*scale))
             /((1-P**(SOURCE_CUTOFF+1))*(1-Q**(SOURCE_CUTOFF+1)))
            +geometric(Q*scale)/(1-Q**(SOURCE_CUTOFF+1)))


def physical_at(radius_text):
    radius = arb(radius_text)
    phase = (phase0.sin()*(1-radius**2)
             /((1-radius**2)**2+(2*radius*phase0.sin()/(arb(49)/100))**2).sqrt()).asin()
    c_ball = acb(radius*phase.cos(),radius*phase.sin())
    a_ball = c_ball.atanh().real.tanh()
    B_ball = sum(u_ball[k-1]*a_ball**k/arb(k).sqrt() for k in range(1,16))
    uc_ball = [arb(0) for _ in range(ORDER)]
    for m in range(1,16):
        row = coefficients_power(m,a_ball)
        for k in range(ORDER):
            uc_ball[k] += u_ball[m-1]*row[k]/arb(m).sqrt()
    c_power = [c_ball**k for k in range(ORDER+1)]
    matrix = acb_mat(ORDER,ORDER)
    linear = [(-1)**k*c_power[k]/sqrt_k_ball[k-1] for k in range(1,ORDER+1)]
    scalar = (1-c_ball**2).log()
    factor_data = []
    for n in range(1,P_CUTOFF+1):
        factor = p_ball**n
        d = c_ball*(1-factor)/(1-factor*c_ball**2)
        t = factor*(1-c_ball**2)**2/(1-factor*c_ball**2)**2
        powers = [(-d)**k for k in range(ORDER+1)]
        v = acb_mat([[sqrt_k_ball[k-1]*binomial[k-1][j-1]*powers[k-j]
                      if j <= k else 0 for j in range(1,ORDER+1)]
                     for k in range(1,ORDER+1)])
        weighted = acb_mat([[v[k-1,j-1]*t**j/j for k in range(1,ORDER+1)]
                            for j in range(1,ORDER+1)])
        matrix -= v*weighted
        for k in range(1,ORDER+1):
            linear[k-1] -= (-1)**k*(d**k-c_power[k])/sqrt_k_ball[k-1]
        scalar += (1-factor*c_ball**2).log()
        factor_data.append((mid_complex(d),mid_complex(t)))
    coefficient_ball = [coefficients_power(m,c_ball) for m in range(1,SOURCE_CUTOFF+1)]
    columns = acb_mat([[coefficient_ball[m-1][k-1] for m in range(1,SOURCE_CUTOFF+1)]
                       for k in range(1,ORDER+1)])
    weighted = acb_mat([[source_ball[m-1]*coefficient_ball[m-1][k-1]/m
                         for k in range(1,ORDER+1)] for m in range(1,SOURCE_CUTOFF+1)])
    matrix += columns*weighted
    for m in range(1,SOURCE_CUTOFF+1):
        scalar += source_ball[m-1]*c_ball**(2*m)/m
        for k in range(ORDER):
            linear[k] += source_ball[m-1]*c_ball**m*coefficient_ball[m-1][k]/m
    H_full = np.array([[float(matrix[k,j].real.mid()) for j in range(ORDER)]
                       for k in range(ORDER)])
    H_full = (H_full+H_full.T)/2
    tau_full = np.array([float(value.real.mid()) for value in linear])
    uc_full = np.array([float(value.mid()) for value in uc_ball])
    H = H_full[1:,1:]
    uc = uc_full[1:]
    A = np.eye(ORDER-1)-H+6*np.outer(uc,uc)
    matrix_input = sum(abs(matrix[k,j].real-arb(H_full[k,j]))**2
                       for k in range(ORDER) for j in range(ORDER)).sqrt()
    uc_input = sum(abs(value-arb(mid))**2 for value,mid in zip(uc_ball,uc_full)).sqrt()
    tau_input = sum(abs(value.real-arb(mid))**2 for value,mid in zip(linear,tau_full)).sqrt()
    r = abs(c_ball).upper()
    s = abs(1-c_ball**2).upper()
    amax = P**(P_CUTOFF+1)
    omitted = amax/(1-P)
    db = r*(1+amax)/(1-amax*r*r)
    t_per_a = s*s/(1-amax*r*r)**2
    outer = db+amax*t_per_a/(1-db)
    assert outer < 1
    height = 2*c_ball.imag/(1-radius**2)
    image_radius = (1+height**2).sqrt()
    image_outer = image_radius+height
    operator_tail = (omitted*t_per_a/((1-db*db)*(1-outer*outer))
                     +(image_radius/image_outer)**2*source_tail(image_outer**2,1))
    scalar_tail = omitted*r*r/(1-amax*r*r)+source_tail(r*r)/(SOURCE_CUTOFF+1)
    linear_function_tail = (omitted*r*s/((1-amax*r*r)*(1-db))
                            +2*source_tail(r*image_outer)/(SOURCE_CUTOFF+1))
    column_function_tail = [
        omitted*t_per_a/(1-db)*sqrt_k_ball[k-1]*outer**(k-1)
        +2*image_radius/image_outer*source_tail(image_outer**2)
        for k in range(1,ORDER+1)]
    mean_center = arb(6).sqrt()*u_ball[0]*a_ball/(1+a_ball*a_ball)
    mean_radius = abs(mean_center)+arb(6).sqrt()*sum(
        abs(u_ball[k-1])/arb(k).sqrt() for k in range(2,16))
    localization_clearance = arb(167)/100-abs(mean_center-arb(121)/100)-mean_radius
    physical = {
        'order':ORDER,'physical_radius':float(radius.mid()),
        'center':[float(c_ball.real.mid()),float(c_ball.imag.mid())],
        'physical_phase':float(phase.mid()),'circle_height':float(height.mid()),
        'automorphism_a':float(a_ball.mid()),'B':float(B_ball.mid()),
        'B_interval':[lower(B_ball),upper(B_ball)],
        'H':H.tolist(),'tau':tau_full[1:].tolist(),
        'scalar_real':float(scalar.real.mid()),'u_c':uc.tolist(),'u_c_full':uc_full.tolist(),
        'H_full_row1':H_full[0].tolist(),'tau_full1':float(tau_full[0]),
        'A':A.tolist(),'finite_stable_gap':float(np.linalg.eigvalsh(A)[0]),
        'finite_matrix_input_error':upper(matrix_input),
        'finite_physical_operator_error':upper(operator_tail),
        'tau_full_input_error_norm':upper(tau_input),
        'u_c_full_input_error_norm':upper(uc_input),
        'scalar_complete_interval':[lower(scalar.real-scalar_tail),upper(scalar.real+scalar_tail)],
        'scalar_complete_omitted_source_error':upper(scalar_tail),
        'linear_function_omitted_source_error':upper(linear_function_tail),
        'column_function_omitted_source_error':[upper(value) for value in column_function_tail],
        'localization_clearance_lower':lower(localization_clearance),
        'p_factor_cutoff':P_CUTOFF,'source_cutoff':SOURCE_CUTOFF,'precision_bits':ctx.prec,
    }
    coefficient = np.array([[mid_complex(value) for value in row] for row in coefficient_ball])
    return physical,factor_data,coefficient


def circle_functions(physical,factor_data,coefficient):
    c = complex(*physical['center'])
    a = physical['automorphism_a']
    source = np.array([mid_complex(value) for value in source_ball])
    tau_function = np.zeros(ANGLE_COUNT,complex)
    H_function = np.zeros((ANGLE_COUNT,ORDER),complex)
    for conjugate in (False,True):
        cc = c.conjugate() if conjugate else c
        gg = source.conjugate() if conjugate else source
        vv = coefficient.conjugate() if conjugate else coefficient
        local_tau = -np.log(1+cc*circle)
        local_H = np.zeros_like(H_function)
        for d,t in factor_data:
            if conjugate:
                d,t = d.conjugate(),t.conjugate()
            mapped = -d+t*circle/(1+d*circle)
            local_H -= (mapped[:,None]**ks[None,:]-(-d)**ks[None,:])/sqrt_k[None,:]
            local_tau += np.log(1+d*circle)-np.log(1+cc*circle)
        mapped = (circle+cc)/(1+cc*circle)
        differences = mapped[:,None]**orders[None,:]-cc**orders[None,:]
        local_H += (differences*(gg/orders)[None,:])@vv
        local_tau += differences@(gg*cc**orders/orders)
        H_function += local_H/2
        tau_function += local_tau/2
    mapped = (circle+a)/(1+a*circle)
    u_function = (mapped[:,None]**np.arange(1,16)[None,:]
                  -a**np.arange(1,16)[None,:])@(u/np.sqrt(np.arange(1,16)))
    tau_function -= physical['tau_full1']*circle
    H_function -= circle[:,None]*np.array(physical['H_full_row1'])[None,:]
    u_function -= physical['u_c_full'][0]*circle
    H_function = H_function[:,1:]
    retained = np.arange(2,ORDER+1)
    recovered_H = np.fft.fft(H_function,axis=0)[retained]/ANGLE_COUNT*np.sqrt(retained)[:,None]
    recovered_tau = np.fft.fft(tau_function)[retained]/ANGLE_COUNT*np.sqrt(retained)
    recovered_uc = np.fft.fft(u_function)[retained]/ANGLE_COUNT*np.sqrt(retained)
    comparison = {
        'H_max_absolute_difference':float(np.max(np.abs(recovered_H-np.array(physical['H'])))),
        'tau_max_absolute_difference':float(np.max(np.abs(recovered_tau-np.array(physical['tau'])))),
        'uc_max_absolute_difference':float(np.max(np.abs(recovered_uc-np.array(physical['u_c'])))),
    }
    return tau_function,H_function,u_function,comparison


def main():
    output = {
        'status':'Floating complete-circle radial witness reuse; no outward circle or radial-interval pressure certificate.',
        'profile_scope':'Original batch-47/45 varying-height outer profile, before the batch-53 constant-height plateau change.',
        'computation_thread_limit':1,'angle_count':ANGLE_COUNT,
        'p_factor_cutoff':P_CUTOFF,'source_cutoff':SOURCE_CUTOFF,
        'grid':GRID['grid'],'case':[],
    }
    output_path = Path(__file__).with_suffix('.json')
    for radius_text in RADII:
        print('new physical midpoint',radius_text,flush=True)
        physical,factor_data,coefficient = physical_at(radius_text)
        tau_function,H_function,u_function,comparison = circle_functions(physical,factor_data,coefficient)
        A = np.array(physical['A'])
        uc = np.array(physical['u_c'])
        B = physical['B']
        radial = {'radius':float(radius_text),'radius_exact':radius_text,
                  'physical_data':physical,'coefficient_comparison':comparison,'case':[]}
        output['case'].append(radial)
        for old_row in GRID['case']:
            zeta = complex(*old_row['zeta'])
            y0 = np.array(old_row['y_real'])+1j*np.array(old_row['y_imag'])
            residual = (tau_function+(H_function-monomial[:,1:])@y0.conjugate()
                        +(math.sqrt(6)*zeta.conjugate()-6*B-6*np.dot(uc,y0.conjugate()))*u_function)
            fit = linprog([1.,0.,0.],A_ub=lp_matrix,b_ub=-2*residual.real,
                          bounds=[(None,None)]*3,method='highs',options={'threads':1})
            assert fit.success,(radius_text,old_row['label'],fit.message)
            support,lambda_real,lambda_imag = fit.x
            sigma = (physical['scalar_real']-abs(zeta)**2
                     +2*math.sqrt(6)*B*zeta.real-6*B*B)
            quadratic = float(np.vdot(y0,A@y0).real)
            finite_source = np.array(physical['tau'])+(math.sqrt(6)*zeta-6*B)*uc
            finite_trial = sigma+2*np.vdot(finite_source,y0).real-quadratic
            values = 2*residual.real-2*(lambda_real*circle.real+lambda_imag*circle.imag)
            row = {
                'label':old_row['label'],'zeta':old_row['zeta'],
                'y_real':old_row['y_real'],'y_imag':old_row['y_imag'],
                'lambda':[float(lambda_real),float(lambda_imag)],
                'sampled_complete_rate':float(sigma+quadratic+support),
                'sampled_complete_support':float(support),'finite_quadratic':quadratic,
                'scalar':float(sigma),'finite_trial_action':float(finite_trial),
                'maximum_angle':float(angle[np.argmax(values)]),
                'witness_source':'Unchanged batch-52 J24 grid vector; only lambda reoptimized.',
            }
            radial['case'].append(row)
        rates = {row['label']:row['sampled_complete_rate'] for row in radial['case']}
        radial['cell'] = [{
            'lower_left':cell['lower_left'],'vertex_label':cell['vertex_label'],
            'sampled_complete_cell_indicator':max(rates[label] for label in cell['vertex_label'])+1/8,
        } for cell in GRID['grid']['cell']]
        worst = max(radial['case'],key=lambda row:row['sampled_complete_rate'])
        worst_cell = max(radial['cell'],key=lambda row:row['sampled_complete_cell_indicator'])
        radial['worst_vertex_label'] = worst['label']
        radial['worst_vertex_rate'] = worst['sampled_complete_rate']
        radial['worst_cell_lower_left'] = worst_cell['lower_left']
        radial['worst_cell_rate'] = worst_cell['sampled_complete_cell_indicator']
        output_path.write_text(json.dumps(output,indent=2)+'\n')
        print(json.dumps({
            'radius':float(radius_text),'worst_vertex_label':worst['label'],
            'worst_vertex_rate':radial['worst_vertex_rate'],
            'worst_cell_rate':radial['worst_cell_rate'],
            'localization_clearance_lower':physical['localization_clearance_lower'],
            'coefficient_comparison':comparison,
        }),flush=True)

    output['scope'] = ('The 37 moment vectors are unchanged at all four new radii. '
                       'Full analytic circle generating functions were sampled and only the support slope was optimized. '
                       'Finite coefficient input/source bounds are recorded, but sampled circle maxima and variation '
                       'between radii remain unproved. No moment QP was rerun and the old r=.9 point was not repeated.')
    output_path.write_text(json.dumps(output,indent=2)+'\n')


if __name__ == "__main__":
    main()
