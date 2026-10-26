"""Arb point input and finite covariance candidate at the actual r=7/10 profile.

This discovery run is not a full-operator or interval certificate.
Run: uv run --with python-flint --with numpy python <this-file>.
"""

import json
import math
from pathlib import Path

import numpy as np
from flint import acb, acb_mat, arb, ctx

ctx.prec = 512
J = 192
M = 24
GRAM_ORDER = 24
P_CUTOFF = 220
SOURCE_CUTOFF = 100
GAP = 0.1
BPP_PADDING = 1e-5
seed_path = Path(__file__).with_name('one-nome-center-covariance-gram-48.json')
seed_record = json.loads(seed_path.read_text())
seed_gram = np.array(seed_record['integer_matrix'],dtype=float)/seed_record['denominator']
theta = arb(13)/10
p = acb(-theta/17, -5*arb.pi()/102).exp()
q = p**50
xi = acb(0, (-theta).exp())
f1 = (3*xi-3*xi**2-p-q+2*p*q)/((1-p)*(1-q))
psi0 = -(1-f1).arg()/2
r = arb(7)/10
sine = psi0.sin()
phase = (sine*(1-r*r)/((1-r*r)**2+(2*r*sine/(arb(49)/100))**2).sqrt()).asin()
c = acb(r*phase.cos(), r*phase.sin())
sqrt_k = [arb(k).sqrt() for k in range(1, J+1)]
binomials = [[math.comb(k-1, n-1) if n <= k else 0
              for n in range(1, M+1)] for k in range(1, J+1)]

def real_array(matrix):
    out = np.zeros((matrix.nrows(), matrix.ncols()))
    error = np.zeros_like(out)
    for i in range(matrix.nrows()):
        for j in range(matrix.ncols()):
            value = matrix[i,j].real
            out[i,j] = float(value.mid())
            error[i,j] = math.nextafter(float(abs(value-arb(out[i,j])).upper()), math.inf)
    return out, float(np.linalg.norm(error, 'fro'))*(1+1e-12)

# Only M columns are needed for the positive vector-family remainder.
vector_columns = acb_mat(J, M)
for factor_index in range(1, P_CUTOFF+1):
    a = p**factor_index
    d = c*(1-a)/(1-a*c*c)
    t = a*(1-c*c)**2/(1-a*c*c)**2
    powers = [acb(1)]
    for k in range(J):
        powers.append(powers[-1]*(-d))
    left = acb_mat([[sqrt_k[k-1]*binomials[k-1][n-1]*powers[k-n] if n<=k else 0
                    for n in range(1,M+1)] for k in range(1,J+1)])
    right = acb_mat([[left[l-1,n-1]*t**n/n for l in range(1,M+1)]
                     for n in range(1,M+1)])
    vector_columns += left*right
    if factor_index in (1, 100, P_CUTOFF):
        print('vector factor', factor_index, 'of', P_CUTOFF, flush=True)
for k in range(M):
    vector_columns[k,k] += arb(1)/2
F, F_input_error = real_array(vector_columns)
Bpp = (F[:M,:]+F[:M,:].T)/2
L = np.linalg.inv(Bpp+BPP_PADDING*np.eye(M))
nystrom = F@L@F.T

# The chiral and q-vector source has a geometrically convergent original
# source expansion at this circle height. Every entry is evaluated in Arb.
coeff = acb_mat(J, SOURCE_CUTOFF)
weighted = acb_mat(SOURCE_CUTOFF, J)
for m in range(1,SOURCE_CUTOFF+1):
    previous = c**m
    current = m*(1-c*c)*previous/c
    f_rem = 3*(xi**m-xi**(2*m))/((1-p**m)*(1-q**m))-q**m/(1-q**m)
    for k in range(1,J+1):
        value = sqrt_k[k-1]*current
        coeff[k-1,m-1] = value
        weighted[m-1,k-1] = value*f_rem/m
        following = ((m*(1-c*c)-k*(1+c*c))*current-c*(k-1)*previous)/(c*(k+1))
        previous,current = current,following
remaining, remaining_input_error = real_array(coeff*weighted)
H = (0.5*np.eye(J)+remaining-nystrom)[1:,1:]
H = (H+H.T)/2

# Complete linear coefficients use physical logarithmic factors.
cpowers = [c**k for k in range(J+1)]
linear = [acb(0) for _ in range(J+1)]
factors = [(p**n,-1) for n in range(1,P_CUTOFF+1)]
factors += [(q**n,-1) for n in range(1,4)]
for power, multiplicity in ((1,3),(2,-3)):
    for b in range(4):
        for a in range(P_CUTOFF+1):
            factors.append((xi**power*p**a*q**b,multiplicity))
for a,multiplicity in factors:
    d = c*(1-a)/(1-a*c*c)
    dpower = acb(1)
    for k in range(1,J+1):
        dpower *= d
        linear[k] += multiplicity*(dpower-cpowers[k])
tau = []
tau_input_error = 0.0
for k in range(2,J+1):
    value = ((linear[k]+cpowers[k])*(-1)**k/sqrt_k[k-1]).real
    midpoint = float(value.mid())
    tau.append(midpoint)
    tau_input_error += float(abs(value-arb(midpoint)).upper())**2
tau = np.array(tau)
tau_input_error = math.sqrt(tau_input_error)*(1+1e-12)
scalar = (1-c*c).log()
for m in range(1,SOURCE_CUTOFF+1):
    fm = (3*xi**m-3*xi**(2*m)-p**m-q**m+2*p**m*q**m)/((1-p**m)*(1-q**m))
    scalar += fm*c**(2*m)/m
scalar_real = float(scalar.real.mid())

# Reproduction uses the fixed rational witness; discovery is not repeated.
gv = seed_gram
solver_status = 'fixed rational Gram; no optimization'
cv = np.zeros((J-1,J-1))
cv[:GRAM_ORDER-1,:GRAM_ORDER-1] = gv[1:,1:]
av = np.eye(J-1)-H+cv
eta_value = np.array([math.sqrt(n)*sum(gv[k-1,k+n-1]/math.sqrt(k*(k+n))
                                     for k in range(1,GRAM_ORDER-n+1))
                      for n in range(2,J+1)])
sv = tau+eta_value
cap = float(np.sum(np.diag(gv)/np.arange(1,GRAM_ORDER+1)))
rate = scalar_real+cap+float(sv@np.linalg.solve(av,sv))
result = {
 'status':'Arb finite point input and uncertified covariance candidate; no full tail or interval enclosure yet.',
 'precision_bits':ctx.prec,'radius':0.7,'phase':float(phase.mid()),
 'center_real':float(c.real.mid()),'center_imag':float(c.imag.mid()),
 'J':J,'M':M,'gram_order':GRAM_ORDER,'p_cutoff':P_CUTOFF,'source_cutoff':SOURCE_CUTOFF,
 'Bpp_padding':BPP_PADDING,
 'F_input_error':F_input_error,'remaining_input_error':remaining_input_error,'tau_input_error':tau_input_error,
 'Bpp_minimum_eigenvalue':float(np.linalg.eigvalsh(Bpp)[0]),'F_norm':float(np.linalg.norm(F,2)),
 'scalar_real':scalar_real,'covariance_constant':cap,'finite_rate':rate,
 'G_minimum_eigenvalue':float(np.linalg.eigvalsh(gv)[0]),
 'A_minimum_eigenvalue':float(np.linalg.eigvalsh(av)[0]),'solver_status':solver_status,
 'G':gv.tolist(),'H':H.tolist(),'tau':tau.tolist(),'F':F.tolist(),'Bpp':Bpp.tolist(),
 'remaining':remaining.tolist(),
}
Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps({k:v for k,v in result.items() if k not in ('G','H','tau','F','Bpp','remaining')},indent=2),flush=True)
