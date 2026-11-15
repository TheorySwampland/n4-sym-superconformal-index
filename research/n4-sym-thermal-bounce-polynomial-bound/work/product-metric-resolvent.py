# /// script
# dependencies = ["sympy>=1.13"]
# ///
"""Historical retained-subset calculation: excludes the connection mode in same-chirality-connection.md.

Full invariant raw-metric source and exact first-order-gap response."""
import json
from pathlib import Path
import sympy as s

root=Path(__file__).parent
data=json.loads((root/'rr-enlarged-flux.json').read_text())
dn=[x['dimension'] for x in data['NS_channel']]
dr=[x['dimension'] for x in data['RR_channel']]
L=s.Matrix(data['coupling_numerator_L'])
FNR=s.diag(*[s.Rational(1,x) for x in dn])*L
FRN=s.diag(*[s.Rational(1,x) for x in dr])*L.T
V=s.zeros(15)
V[:9,9:]=FNR
V[9:,:9]=FRN
G=s.diag(*[s.Rational(x,128) for x in dn+dr])
assert G*V==V.T*G

CA=[8,0,3,0,3,4,4,3,0]
CS=[0,10,4,0,0,4,4,6,6]
NA=[2,0,1,s.Rational(10,9),3,2,2,1,0]
degree=[2]*4+[3]*5
ns=[]
for j in range(9):
    nA=NA[j];nS=degree[j]-nA
    current=2*(CA[j]-CS[j])
    frame=2*(s.Rational(4,7)*nA+s.Rational(2,5)*nS)
    tidal=s.Rational(12,7)*nA+s.Rational(8,5)*nS if j<4 else 0
    ns.append(s.factor(current+frame+tidal))
expected=[s.Rational(152,7),-s.Rational(76,5),s.Rational(114,35),s.Rational(1672,315),
          s.Rational(66,7),s.Rational(108,35),s.Rational(108,35),-s.Rational(114,35),-s.Rational(48,5)]
assert ns==expected
c70=s.Matrix(data['C70_NS_multiplier'])
gn=s.diag(*[s.Rational(x,128) for x in dn])
coupling_CB=(c70.T*gn*s.Matrix(ns))[0]
assert coupling_CB==s.Rational(2599,36)

u=s.ones(15,1) # sqrt(2) times the plus bright state in weighted coordinates.
P=u*(u.T*G)/2
assert P*P==P
assert V*u==8*u
inverse=(2*s.eye(15)-V/4+P).inv()
rr_eq=[s.Rational(232,21)]*2+[-s.Rational(328,45)]*2+[s.Rational(8216,2835)]*2
answer={'NS_metric_multiplier_over_k':[str(x) for x in ns],
        'CB_metric_times_sqrt70_over_k':str(coupling_CB),
        'state_coordinate_convention':'delta u_plus=k/(sqrt(2)*m*f) times listed multiplier vector; channel metric diag(d)/128'}
for label,rr in (('equation',rr_eq),('canonical',[x+s.Rational(26,7) for x in rr_eq])):
    source=s.Matrix(ns+rr)
    mean=s.factor((u.T*G*source)[0]/2)
    transverse=source-mean*u
    response=inverse*transverse
    assert u.T*G*response==s.zeros(1)
    assert (2*s.eye(15)-V/4)*response==transverse
    norm=s.factor((response.T*G*response)[0]/2)
    feedback=s.factor((transverse.T*G*response)[0]/2)
    answer[label]={'metric_bright_expectation_over_k':str(mean),
                   'response_multiplier':[str(x) for x in response],
                   'response_norm_squared_coefficient_of_k2_over_m2f2':str(norm),
                   'formal_feedback_over_k2_mf':str(feedback)}
assert answer['equation']['metric_bright_expectation_over_k']=='2383/9072'
assert answer['canonical']['metric_bright_expectation_over_k']=='19231/9072'
(root/'product-metric-resolvent.json').write_text(json.dumps(answer,indent=2)+'\n')
print(json.dumps({k:v for k,v in answer.items() if k!='state_coordinate_convention'},indent=2))
