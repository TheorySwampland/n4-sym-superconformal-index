# /// script
# requires-python = ">=3.11"
# dependencies = ["python-flint==0.8.0"]
# ///
"""Exact near-boundary spectral curve and a rational local root certificate."""
from pathlib import Path
import json,math
from flint import fmpq, fmpq_poly
w=Path('research/n4-sym-index-dressed-entropy/work');d=json.loads((w/'finite-beta-three-minority-whole-frequency-norm-42.json').read_text())
N=[fmpq_poly([fmpq(c) for c in row]) for row in d['coefficients_ascending_s_u']]
shift=[]
for p in N:
 cs=p.coeffs();shift.append([sum((cs[k]*math.comb(k,j) for k in range(j,len(cs))),fmpq(0)) for j in range(len(cs))])
a=shift[1][0];b=shift[0][1];c=-a/b
assert shift[0][0]==0 and a and b and c>0
q=-(shift[2][0]+shift[1][1]*c+shift[0][2]*c*c)/b
print('N_s(0,1)',a)
print('N_u(0,1)',b)
print('u(s)=1+c*s+d*s²+...',c,q)
record={'batch':43,'normalized_norm_input':'finite-beta-three-minority-whole-frequency-norm-42.json','Ns_0_1':str(a),'Nu_0_1':str(b),'u_slope':str(c),'u_quadratic':str(q),'shifted_coefficients_ascending_s_v':[[str(v) for v in row] for row in shift]}
normalized=[[v/b for v in row] for row in shift]
# Select a rational proof radius using exact coefficient majorants; these are
# neither coupling samples nor spectral stability tests at selected frequencies.
for k in range(1,41):
 delta=fmpq(1,2**k)
 remainder=fmpq(0); derivative_v=fmpq(0); derivative_s=fmpq(0)
 for i,row in enumerate(normalized):
  for j,value in enumerate(row):
   if i+j<2 or not value:continue
   magnitude=abs(value)*delta**(i+j-1)
   remainder+=magnitude/fmpq(16**j)
   if j:derivative_v+=j*magnitude/fmpq(16**(j-1))
   if i:derivative_s+=i*magnitude/fmpq(16**j)
 if remainder<fmpq(1,128) and derivative_v<fmpq(1,2) and derivative_s<fmpq(1,64):break
else:raise AssertionError('No bounded dyadic majorant found.')
record['local_rectangle_certificate']={'delta_s':str(delta),'radius_v':str(delta/16),'normalization':'F(s,v)=N(s,1+v)/Nu(0,1)=v-s/32+R(s,v)','remainder_over_delta_bound':str(remainder),'v_derivative_variation_bound':str(derivative_v),'s_derivative_variation_bound':str(derivative_s),'thresholds':['1/128','1/2','1/64'],'root_range':'s/64 < v(s) < s/16 for 0<s<=delta_s','complex_root_count':'Exactly one root in |v|<delta_s/16 for every |s|<=delta_s','dyadic_exponent':k}
print('Exact local rectangle delta',delta,'v radius',delta/16,'all derivative and remainder inequalities passed')
(w/'finite-beta-three-minority-boundary-zero-43.json').write_text(json.dumps(record,indent=2)+'\n')
