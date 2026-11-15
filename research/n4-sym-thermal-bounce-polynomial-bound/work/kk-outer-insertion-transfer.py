# /// script
# dependencies = ["sympy"]
# ///
"""New central ground-transform and core scaling of the outer insertion."""
import sympy as s
x, W, ratio, kap = s.symbols('x W ratio kap', positive=True)
w = -x**-4
p = (1+x**4)/x
a = -75*w-165*w**2+501*w**3
b = 75*w+129*w**2+27*w**3
c = 1014*w**2-1720*w**3
d = -4050*w**2+3816*w**3+s.Rational(135,4)*w**4
R = s.expand(d*x+s.diff(p*a,x)/x)
expected = -75/x**3-3600/x**7+2178/x**11+s.Rational(26187,4)/x**15
assert s.expand(R-expected) == 0
print('Ground-transformed scalar insertion:', R)
Q = W*s.sqrt(1+ratio**2)
anchor = s.sqrt(ratio)/(1+ratio**2)**s.Rational(1,4)
terms = [Q*anchor**-9, anchor**-12, Q**-1*anchor**-15, Q**3*anchor**-3]
expected_scaled = [kap**-s.Rational(9,2)*(1+ratio**2)**s.Rational(11,4),
                   kap**-6*(1+ratio**2)**3,
                   kap**-s.Rational(15,2)*(1+ratio**2)**s.Rational(13,4),
                   kap**-s.Rational(3,2)*(1+ratio**2)**s.Rational(9,4)]
for term, expected_term in zip(terms, expected_scaled):
    scaled = (term/W**4).subs(W,(kap/ratio)**s.Rational(3,2))
    assert s.simplify(scaled-expected_term) == 0
print('All four Gamma-normalized outer insertion scales passed.')
