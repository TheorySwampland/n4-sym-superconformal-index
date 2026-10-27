"""Outward actual-profile support certificate with combined height Taylor bounds.

Run: uv run --with python-flint python <this-file> --rlo <decimal>
     --rhi <decimal> [--witness-radius <decimal>] [--vertex-target <rate>]
The full height and real-automorphism boxes are enclosed before the circle
partition. Every source/output tail is retained; the finite vectors are proposals.
"""

import importlib.util
import json
import math
import os
import sys
import time
from fractions import Fraction
from pathlib import Path

for name in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS',
             'VECLIB_MAXIMUM_THREADS','NUMEXPR_NUM_THREADS'):
    os.environ[name] = '1'

from flint import acb, arb, ctx

BASE = Path(__file__).parent
RLOW = sys.argv[sys.argv.index('--rlo')+1]
RHIGH = sys.argv[sys.argv.index('--rhi')+1]
WITNESS_RADIUS = sys.argv[sys.argv.index('--witness-radius')+1] if '--witness-radius' in sys.argv else '0.65'
TARGET_TEXT = sys.argv[sys.argv.index('--vertex-target')+1] if '--vertex-target' in sys.argv else '-0.1875'
ctx.prec = 256
TARGET = arb(TARGET_TEXT)
START = time.monotonic()
INITIAL = 32
MAX_DEPTH = 12
witness_path = BASE/('one-nome-reference-kappa-discovery-55-r'+WITNESS_RADIUS.replace('.','p')+'-j24.json')
DISCOVERY = json.loads(witness_path.read_text())
ORDER = DISCOVERY['physical_data']['order']
GRID = DISCOVERY['grid']
assert len(DISCOVERY['case']) == 37
assert Fraction(3,5) <= Fraction(RLOW) < Fraction(RHIGH) <= Fraction(3,4)
spec = importlib.util.spec_from_file_location('physical55',BASE/'one_nome_reference_physical_data_55.py')
physical_code = importlib.util.module_from_spec(spec)
spec.loader.exec_module(physical_code)
triangle_spec = importlib.util.spec_from_file_location('triangle55',BASE/'one-nome-auxiliary-triangle-bound-55.py')
triangle_code = importlib.util.module_from_spec(triangle_spec)
triangle_spec.loader.exec_module(triangle_code)


def upper(value):
    return math.nextafter(float(value.upper()),math.inf)


def lower(value):
    return math.nextafter(float(value.lower()),-math.inf)


def bounds(value):
    return [lower(value),upper(value)]


# Whole-profile enclosure, without assuming the join's height is monotone.
theta = arb(13)/10
p = acb(-theta/17,-5*arb.pi()/102).exp()
q,xi = p**50,acb(0,(-theta).exp())
f1 = (3*xi-3*xi**2-p-q+2*p*q)/((1-p)*(1-q))
phase0 = -(1-f1).arg()/2
cap = arb(49)/100


def old_height(r):
    return cap/(1+(cap*(1/r-r)/(2*phase0.sin()))**2).sqrt()


def smooth_step_at(radius_text):
    fraction = Fraction(radius_text)
    if fraction <= Fraction(71,100):
        return arb(0)
    if fraction >= Fraction(3,4):
        return arb(1)
    t = 25*(arb(radius_text)-arb(71)/100)
    return (-1/t).exp()/((-1/t).exp()+(-1/(1-t)).exp())


rlo,rhi = arb(RLOW),arb(RHIGH)
height0 = old_height(arb(9)/10)
if Fraction(RHIGH) <= Fraction(71,100):
    height = old_height(rlo).union(old_height(rhi))
else:
    assert old_height(rhi) < height0
    chi_low = smooth_step_at(RLOW)
    # Concavity of sine bounds the phase blend below its height blend.
    height_low = (1-chi_low)*old_height(rlo)+chi_low*height0
    chi_high = smooth_step_at(RHIGH)
    k_min = 2*rlo/(1-rlo*rlo)
    k_max = 2*rhi/(1-rhi*rhi)
    phase_difference = (height0-old_height(rlo))/(k_min*(1-(height0/k_min)**2).sqrt())
    interpolation_error = k_max*phase_difference**2/8
    height_upper = (1-chi_high)*old_height(rhi)+chi_high*height0+interpolation_error
    if height0 < height_upper:
        height_upper = height0
    height = height_low.union(height_upper)
assert height > arb(43)/100 and height < arb(49)/100
ratio_low = (1+rlo*rlo)/((1-rlo*rlo)*(1+height.upper()**2).sqrt())
ratio_high = (1+rhi*rhi)/((1-rhi*rhi)*(1+height.lower()**2).sqrt())
a_low,a_high = (ratio_low.acosh()/2).tanh(),(ratio_high.acosh()/2).tanh()
a_box = a_low.union(a_high)
b_low,b_high = -a_high,-a_low
b_box = b_low.union(b_high)
height_data,height_derivative = physical_code.support_t_derivative(height,order=ORDER)
midpoint_t = height_data['reference_t'].mid()
midpoint_height = 2*midpoint_t/(1-midpoint_t**2)
height_taylor_radius = abs(height_data['reference_t']-midpoint_t).upper()
block,analytic_jet = physical_code.support_basis(midpoint_height,order=ORDER)
wide_block = physical_code.reference_physical_blocks(height,order=ORDER)
u = block['u']
clearance = arb(288)/100-arb(6).sqrt()*sum(abs(u[k])/arb(k+1).sqrt() for k in range(ORDER))
assert clearance > arb(6)/25
assert arb(6).sqrt()*u[0] > arb(242)/100
tail = wide_block['tails']
cases = []
for row in DISCOVERY['case']:
    yy = [acb(re,im) for re,im in zip(row['y_real'],row['y_imag'])]
    zeta = acb(*row['zeta'])
    norm_squared = sum(abs(value)**2 for value in yy)
    rank_one = sum(u[k]*yy[k] for k in range(ORDER))
    hquad = sum(block['kernel_complex'][i,j].real*(yy[i].conjugate()*yy[j]).real
                for i in range(ORDER) for j in range(ORDER))
    quadratic = norm_squared-hquad+6*abs(rank_one)**2
    vector_tail = sum(abs(yy[k])*tail['vector_column_function_sup_circle'][k] for k in range(ORDER))
    support_tail = 2*(tail['linear_function_sup_circle']+vector_tail
                      +norm_squared.sqrt()*tail['nonvector_column_function_norm'])
    constant = (block['scalar_complex'].real-abs(zeta)**2+quadratic
                +tail['scalar_absolute']+tail['operator_norm']*norm_squared+support_tail)
    gamma = acb(*row['gamma'])
    constant_t = height_data['scalar_t_complex'].real-sum(
        height_data['kernel_t_complex'][i,j].real*(yy[i].conjugate()*yy[j]).real
        for i in range(ORDER) for j in range(ORDER))
    cases.append({'label':row['label'],'zeta':row['zeta'],'y_conjugate':[value.conjugate() for value in yy],
                  'kappa':arb(6).sqrt()*zeta.conjugate()-6*rank_one.conjugate(),
                  'gamma':gamma,'gamma_conjugate':gamma.conjugate(),'constant':constant,
                  'support_tail':support_tail,'constant_t':constant_t,'max_upper':-math.inf})


def constraint_jet(wjet):
    w,first,second = wjet
    denominator = 1+b_box*w
    scale = 1-b_box*b_box
    return [(w+b_box)/denominator,
            scale*first/denominator**2,
            scale*(second/denominator**2-2*b_box*first**2/denominator**3)]


print(json.dumps({'stage':'physical_box_ready','radii':[RLOW,RHIGH],'height_interval':bounds(height),
                  'a_interval':bounds(a_box),'b_interval':bounds(b_box),
                  'largest_constant_radius':max(upper(case['constant'].rad()) for case in cases),
                  'height_taylor_radius':upper(height_taylor_radius),
                  'largest_constant_t_radius':max(upper(case['constant_t'].rad()) for case in cases),
                  'largest_support_tail':max(upper(case['support_tail']) for case in cases),
                  'operator_tail':upper(tail['operator_norm']),'elapsed_seconds':time.monotonic()-START}),flush=True)
stack = [(j,INITIAL,0) for j in range(INITIAL)]
accepted = []
evaluated = 0
max_depth = 0
while stack:
    n,d,depth = stack.pop()
    mid = arb.pi()*arb(2*n+1)/(2*d)
    half = arb.pi()/(2*d)
    mid_jet = analytic_jet(mid)
    arc_jet = analytic_jet(arb(mid,half))
    tau_t,columns_t = height_derivative(arb(mid,half))
    mid_constraint = constraint_jet([entry[0] for entry in mid_jet])
    arc_constraint = constraint_jet([entry[0] for entry in arc_jet])
    wmid = mid_jet[0][0]
    phase_left = ((wmid+b_low)/(1+b_low*wmid)).arg()
    phase_right = ((wmid+b_high)/(1+b_high*wmid)).arg()
    phase = phase_left.union(phase_right)
    upper_by_case = []
    all_pass = True
    for case in cases:
        bound = None
        for reflected in (False,True):
            rate_jet = []
            for derivative in range(3):
                w,tf,uf,basis = mid_jet[derivative] if derivative < 2 else arc_jet[derivative]
                constraint = mid_constraint[derivative] if derivative < 2 else arc_constraint[derivative]
                if reflected:
                    sign = -1 if derivative == 1 else 1
                    tf,uf = sign*tf.conjugate(),sign*uf.conjugate()
                    basis = [sign*value.conjugate() for value in basis]
                    constraint = sign*constraint.conjugate()
                residual = tf+case['kappa']*uf+sum(value*y for value,y in zip(basis,case['y_conjugate']))
                if derivative == 0:
                    moving_phase = -phase if reflected else phase
                    gamma = case['gamma']
                    centering = arb(0) if gamma == 0 else -2*abs(gamma)*(moving_phase-gamma.arg()).cos()
                    rate_jet.append(2*residual.real+centering)
                else:
                    rate_jet.append(2*(residual-case['gamma_conjugate']*constraint).real)
            local_tau_t = tau_t.conjugate() if reflected else tau_t
            local_columns_t = [value.conjugate() for value in columns_t] if reflected else columns_t
            physical_t = case['constant_t']+2*(local_tau_t+sum(
                value*y for value,y in zip(local_columns_t,case['y_conjugate']))).real
            rate = (case['constant']+rate_jet[0]+half*abs(rate_jet[1])
                    +half*half*abs(rate_jet[2])/2+height_taylor_radius*abs(physical_t))
            bound = rate if bound is None else bound.union(rate)
        upper_by_case.append(upper(bound))
        if not bound < TARGET:
            all_pass = False
    evaluated += 1
    if all_pass:
        accepted.append([n,d])
        for case,value in zip(cases,upper_by_case):
            case['max_upper'] = max(case['max_upper'],value)
    else:
        assert depth < MAX_DEPTH,(n,d,depth,max(upper_by_case),cases[upper_by_case.index(max(upper_by_case))]['label'])
        stack.extend([(2*n,2*d,depth+1),(2*n+1,2*d,depth+1)])
        max_depth = max(max_depth,depth+1)
    if evaluated % 128 == 0:
        print(json.dumps({'stage':'circle_partition','evaluated':evaluated,'accepted':len(accepted),
                          'remaining':len(stack),'maximum_depth':max_depth,
                          'elapsed_seconds':time.monotonic()-START}),flush=True)
partition = sorted((Fraction(n,d),Fraction(n+1,d)) for n,d in accepted)
assert partition[0][0] == 0 and partition[-1][1] == 1
assert all(left[1] == right[0] for left,right in zip(partition,partition[1:]))
vertex_upper = {case['label']:case['max_upper'] for case in cases}
cells = []
for cell in GRID['cell']:
    rate = upper(arb(max(vertex_upper[label] for label in cell['vertex_label']))+arb(1)/8)
    assert arb(rate) < TARGET+arb(1)/8
    cells.append({'lower_left':cell['lower_left'],'rate_upper':rate})
triangle_upper,_ = triangle_code.cover_maximum({label:Fraction(value) for label,value in vertex_upper.items()},GRID['cell'])
result = {'status':'Passed outward complete actual-profile support certificate in the pure imaginary reference frame.',
          'radial_interval_exact':[RLOW,RHIGH],'profile':'psi54, unchanged',
          'certificate_script':Path(__file__).name,
          'height_enclosure_method':'Combined retained first t derivative plus uniform complete value tails',
          'height_taylor_midpoint_t':bounds(midpoint_t),
          'height_taylor_radius_upper':upper(height_taylor_radius),
          'witness_file':witness_path.name,'reference_witness_radius':WITNESS_RADIUS,
          'height_interval':bounds(height),'a_interval':bounds(a_box),'b_interval':bounds(b_box),
          'moment_order':ORDER,'precision_bits':ctx.prec,'computation_thread_limit':1,
          'p_factor_cutoff':block['p_cutoff'],'source_cutoff':block['source_cutoff'],
          'stable_gap':'1/10 throughout Y in [43/100,49/100]',
          'operator_tail_upper':upper(tail['operator_norm']),
          'largest_support_tail_upper':max(upper(case['support_tail']) for case in cases),
          'global_localization_clearance_lower':lower(clearance),'localization_padding':'6/25',
          'vertex_target':bounds(TARGET),'half_circle_partition_in_units_of_pi':accepted,
          'accepted_half_circle_intervals':len(accepted),'circle_interval_evaluations':evaluated,
          'maximum_subdivision_depth':max_depth,
          'vertex':[{'label':case['label'],'zeta':case['zeta'],'rate_upper':case['max_upper']} for case in cases],
          'cell':cells,'largest_vertex_rate_upper':max(vertex_upper.values()),
          'largest_cell_rate_upper':max(cell['rate_upper'] for cell in cells),
          'exact_triangle_rate_upper':str(triangle_upper),'elapsed_seconds':time.monotonic()-START}
output = BASE/('one-nome-reference-middle-circle-55-r'+RLOW.replace('.','p')+'-'+RHIGH.replace('.','p')+'.json')
output.write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps({key:result[key] for key in ['status','radial_interval_exact','largest_vertex_rate_upper',
                  'largest_cell_rate_upper','accepted_half_circle_intervals','elapsed_seconds']}),flush=True)
