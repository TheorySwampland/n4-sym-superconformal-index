# /// script
# dependencies = ["sympy>=1.13"]
# ///
"""Full ghost-mode expansion of the first-massive NS type-II seed.

[gamma_r,beta_s]=delta_(r+s), {b_m,c_n}=delta_(m+n).
Q_super=t gamma G, with t=-1/2 in the CCY/local-Y dictionary used here.
Matter positive-mode data are imported algebraic inputs, not rechecked.
"""
import sympy as s

t=s.symbols('t',nonzero=True)
vac=((),(),(),'V')

def clean(v):
    return {key:s.simplify(value) for key,value in v.items() if s.simplify(value)!=0}

def add(*items):
    out={}
    for item in items:
        for key,value in item.items():out[key]=out.get(key,0)+value
    return clean(out)

def scale(v,a):return clean({key:a*value for key,value in v.items()})

def ghost(v,kind,index):
    out={}
    for (bc,be,ga,mat),value in v.items():
        bc=list(bc);be=list(be);ga=list(ga)
        factor=1
        if kind in ('c','b'):
            creation=(kind=='c' and index<=1) or (kind=='b' and index<=-2)
            if creation:
                label=(kind,index)
                if label in bc:continue
                order=lambda x:(int(x[0]=='b'),-x[1])
                position=sum(order(x)<order(label) for x in bc)
                factor=(-1)**position;bc.insert(position,label)
            else:
                label=('b' if kind=='c' else 'c',-index)
                if label not in bc:continue
                position=bc.index(label);factor=(-1)**position;bc.pop(position)
        elif kind in ('be','ga'):
            if index<0:
                dest=be if kind=='be' else ga
                dest.append(index);dest.sort()
            else:
                dest=ga if kind=='be' else be
                target=-index
                if target not in dest:continue
                factor=dest.count(target)*(-1 if kind=='be' else 1)
                dest.remove(target)
        key=(tuple(bc),tuple(be),tuple(ga),mat)
        out[key]=out.get(key,0)+factor*value
    return clean(out)

def word(v,ops):
    for kind,index in reversed(ops):v=ghost(v,kind,index)
    return v

def matter_G(v,r2):
    labels={('V',-1):'G1V',('V',-3):'G3V',('LV',-1):'G1LV',('chi',-1):'Gchi'}
    out={}
    for (bc,be,ga,mat),value in v.items():
        key=(bc,be,ga,labels[mat,r2])
        out[key]=out.get(key,0)+(-1)**len(bc)*value
    return clean(out)

def omega(mat):return ghost({((),(),(),mat):s.Integer(1)},'c',1)

def q_omega(mat,h=None):
    base=-1 if h is None else h
    if mat=='V':return scale(ghost(omega(mat),'c',0),base-s.Rational(1,2))
    if mat=='LV':
        return add(scale(ghost(omega(mat),'c',0),base+s.Rational(1,2)),
                   scale(ghost(omega('V'),'c',-1),2*base),
                   scale(ghost(omega('G1V'),'ga',-1),-t))
    if mat=='chi':return scale(ghost(omega(mat),'c',0),h-s.Rational(1,2))
    raise ValueError(mat)

def q_commute_factor(kind,r2,v):
    r=s.Rational(r2,2)
    out={}
    if kind=='be':
        out=scale(matter_G(v,r2),t)
        for n in range(-2,3):
            out=add(out,scale(word(v,[('c',-n),('be',2*n+r2)]),s.Rational(n,2)-r))
        for u2 in (-1,1):
            out=add(out,scale(word(v,[('ga',-u2),('b',(r2+u2)//2)]),-2*t*t))
    else:
        for n in range(-2,3):
            out=add(out,scale(word(v,[('c',-n),('ga',2*n+r2)]),-s.Rational(3*n,2)-r))
    return out

def q_seed(ops,mat='V',h=None):
    out=word(q_omega(mat,h),ops)
    for position,(kind,r2) in enumerate(ops):
        tail=word(omega(mat),ops[position+1:])
        term=q_commute_factor(kind,r2,tail)
        out=add(out,word(term,ops[:position]))
    return clean(out)

A=q_seed([('be',-3)])
B=q_seed([('be',-1)],'LV')
X=q_seed([('be',-1),('be',-1),('ga',-1)])
candidate=add(A,scale(B,2))
corrected=add(candidate,scale(X,-1))
pure=scale(add(omega('G3V'),scale(omega('G1LV'),2)),-t)
assert corrected==pure

remainder=add(scale(word({vac:1},[('c',1),('c',-1),('be',-1)]),2),
              scale(ghost({vac:1},'ga',-1),-2*t*t),
              scale(word(omega('G1V'),[('be',-1),('ga',-1)]),-2*t))
assert X==remainder
assert candidate==add(pure,remainder)

h=s.symbols('h')
typeI=q_seed([('be',-1)],'chi',h)
expected_I=add(scale(omega('Gchi'),-t),
               scale(word({((),(),(),'chi'):1},[('c',1),('c',0),('be',-1)]),-h))
assert typeI==expected_I

ell=s.symbols('ell')
offA=q_seed([('be',-3)],h=-1+ell)
offB=q_seed([('be',-1)],'LV',h=-1+ell)
offX=q_seed([('be',-1),('be',-1),('ga',-1)],h=-1+ell)
offcorrected=add(offA,scale(offB,2),scale(offX,-1))
seed=add(word(omega('V'),[('be',-3)]),scale(word(omega('LV'),[('be',-1)]),2),
         scale(word(omega('V'),[('be',-1),('be',-1),('ga',-1)]),-1))
offremainder=scale(add(ghost(seed,'c',0),scale(word(omega('V'),[('c',-1),('be',-1)]),4)),ell)
assert offcorrected==add(pure,offremainder)

def show(v):
    return {str(key):str(s.simplify(value.subs(t,-s.Rational(1,2)))) for key,value in v.items()}

print('Candidate seed Q image:',show(candidate))
print('Q(c1 beta_-1/2^2 gamma_-1/2 V):',show(X))
print('Corrected seed Q image:',show(corrected))
print('Type-I off-shell check: -t c1 Gchi -h c1 c0 beta_-1/2 chi')
print('Exact ghost cancellation holds for symbolic t; CCY t=-1/2')
print('Off-shell corrected seed: pure matter plus ell*(c0 Lambda+4 c_-1 beta_-1/2 c1 V)')
