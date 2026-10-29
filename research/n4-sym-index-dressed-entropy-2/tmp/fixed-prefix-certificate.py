"""One exact-rational interval certificate; no parameter scan.

Profile: b=3/5, c=7/100; fixed graph epsilon=1/10, native t=1/4.
Certifies the COMPLETE physical source minus the coupled-boundary
Dirichlet lower bound. This is a relaxation obstruction, not the true
full scalar energy or a signed-current lower bound.
"""
from fractions import Fraction
from math import comb, factorial, isqrt

DIGITS = 70
SCALE = 10 ** DIGITS

def ceildiv(a, b):
    return -((-a) // b)

class I:
    def __init__(self, lo, hi=None):
        self.lo = int(lo)
        self.hi = int(lo if hi is None else hi)
        assert self.lo <= self.hi

    @staticmethod
    def rat(n, d=1):
        q = Fraction(n, d)
        return I((q.numerator * SCALE) // q.denominator,
                 ceildiv(q.numerator * SCALE, q.denominator))

    @staticmethod
    def coerce(x):
        return x if isinstance(x, I) else I.rat(x)

    def __add__(self, other):
        o = I.coerce(other)
        return I(self.lo + o.lo, self.hi + o.hi)
    __radd__ = __add__

    def __neg__(self):
        return I(-self.hi, -self.lo)

    def __sub__(self, other):
        return self + (-I.coerce(other))

    def __rsub__(self, other):
        return I.coerce(other) + (-self)

    def __mul__(self, other):
        o = I.coerce(other)
        products = (self.lo*o.lo, self.lo*o.hi,
                    self.hi*o.lo, self.hi*o.hi)
        return I(min(products)//SCALE, ceildiv(max(products), SCALE))
    __rmul__ = __mul__

    def reciprocal(self):
        assert not (self.lo <= 0 <= self.hi)
        if self.hi < 0:
            return -((-self).reciprocal())
        return I(SCALE*SCALE//self.hi,
                 ceildiv(SCALE*SCALE, self.lo))

    def __truediv__(self, other):
        return self * I.coerce(other).reciprocal()

    def __rtruediv__(self, other):
        return I.coerce(other) * self.reciprocal()

    def __pow__(self, k):
        assert k >= 0
        a, out = self, I.rat(1)
        while k:
            if k & 1:
                out = out*a
            a = a*a
            k //= 2
        return out

    def square(self):
        if self.lo <= 0 <= self.hi:
            return I(0, ceildiv(max(self.lo*self.lo,
                                   self.hi*self.hi), SCALE))
        return self*self

    def expand(self, radius):
        return I(self.lo-radius.hi, self.hi+radius.hi)

    def decimal(self, places=15):
        scale = 10**places
        lo = self.lo*scale//SCALE
        hi = ceildiv(self.hi*scale, SCALE)
        def f(n):
            sign = "-" if n < 0 else ""
            n = abs(n)
            return f"{sign}{n//scale}.{n%scale:0{places}d}"
        return "["+f(lo)+", "+f(hi)+"]"

class C:
    def __init__(self, re=0, im=0):
        self.re = I.coerce(re)
        self.im = I.coerce(im)

    @staticmethod
    def coerce(x):
        return x if isinstance(x, C) else C(x)

    def __add__(self, other):
        o = C.coerce(other)
        return C(self.re+o.re, self.im+o.im)
    __radd__ = __add__

    def __neg__(self):
        return C(-self.re, -self.im)

    def __sub__(self, other):
        return self + (-C.coerce(other))

    def __rsub__(self, other):
        return C.coerce(other) + (-self)

    def __mul__(self, other):
        o = C.coerce(other)
        return C(self.re*o.re-self.im*o.im,
                 self.re*o.im+self.im*o.re)
    __rmul__ = __mul__

    def reciprocal(self):
        den = self.re.square()+self.im.square()
        assert den.lo > 0
        return C(self.re/den, -self.im/den)

    def __truediv__(self, other):
        return self*C.coerce(other).reciprocal()

    def __pow__(self, k):
        assert k >= 0
        out, a = C(1), self
        while k:
            if k & 1:
                out = out*a
            a = a*a
            k //= 2
        return out

def exp_interval(x, degree=100):
    x = I.coerce(x)
    assert x.lo >= 0 and x.hi < (degree+2)*SCALE
    term = I.rat(1)
    total = term
    for k in range(1, degree+1):
        term = term*x/k
        total = total+term
    next_term = term*x/(degree+1)
    tail = next_term/(1-x/(degree+2))
    return I(total.lo, (total+tail).hi)

def atan_reciprocal(q, degree):
    exact = sum((Fraction((-1)**k, (2*k+1)*q**(2*k+1))
                 for k in range(degree+1)), Fraction(0))
    following = Fraction((-1)**(degree+1),
                         (2*degree+3)*q**(2*degree+3))
    a, b = sorted((exact, exact+following))
    return I(a.numerator*SCALE//a.denominator,
             ceildiv(b.numerator*SCALE, b.denominator))

PI = 16*atan_reciprocal(5, 36)-4*atan_reciprocal(239, 12)
sqrt_lo = isqrt(2*SCALE*SCALE)
SQRT2 = I(sqrt_lo, sqrt_lo+1)
assert sqrt_lo*sqrt_lo <= 2*SCALE*SCALE < (sqrt_lo+1)**2

B = I.rat(3, 5)
C2 = I.rat(7, 100)
EPS = I.rat(1, 10)
T = I.rat(1, 4)
M = 40
J = 50

SLACK = 1-4/PI*(SQRT2*B-C2)
assert SLACK.lo > 0
assert (2*B-4*C2*SQRT2).lo > 0

moment_cache = {}
def fourier(k):
    k = abs(k)
    if k in moment_cache:
        return moment_cache[k]
    if k == 0:
        val = I.rat(1)
    elif k == 1:
        val = B
    elif k == 2:
        val = C2
    elif k % 4:
        val = I.rat(0)
    else:
        n = k//4
        val = (4/PI)*((-1)**(n+1))*(
            SQRT2*B/(16*n*n-1)-C2/(4*n*n-1))
    moment_cache[k] = val
    return val

assert exp_interval(4).hi < 55*SCALE

def graph_moment(m):
    re, im = I.rat(0), I.rat(0)
    lam = m*EPS
    coefficient = I.rat(1)
    for j in range(J+1):
        inner = sum(((-1)**a*comb(j, a)*fourier(m+j-2*a)
                     for a in range(j+1)), I.rat(0))
        value = coefficient*inner
        phase = j % 4
        if phase == 0:
            re = re+value
        elif phase == 1:
            im = im-value
        elif phase == 2:
            re = re-value
        else:
            im = im+value
        coefficient = coefficient*lam/(2*(j+1))
    remainder = 55*(lam**(J+1))/factorial(J+1)
    return C(re.expand(remainder), im.expand(remainder))

I_POWERS = [C(1), C(0,1), C(-1), C(0,-1)]
h = SQRT2/2
P_PHASES = [C(1), C(h,-h), C(0,-1), C(-h,-h),
            C(-1), C(-h,h), C(0,1), C(h,h)]

def physical_g(m):
    tm = T**m
    um = I_POWERS[m % 4]*tm
    pm = P_PHASES[m % 8]*tm
    return (1-I_POWERS[m % 4])*(1-(1-um)**2/(1-pm)**2)

source = I.rat(0)
energy = I.rat(0)
first = None
for m in range(1, M+1):
    z = graph_moment(m)
    if m == 1:
        first = z
    gm = physical_g(m)
    source = source+(gm*z*z).re/m
    cm = [0,1,2,1][m % 4]
    if cm:
        ex = exp_interval(2*m*EPS)
        energy = energy+I.rat(cm,m)*(
            2*z.re.square()/(ex+1)+
            2*z.im.square()/(ex-1))

# Twice integration by parts on the fixed piecewise-C2 density proves
# |T_m| <= 6 exp(m epsilon)/m^2. The full coupled-boundary tail is:
energy_tail = 36/(I.rat(M)**4*(
    1-exp_interval(2*(M+1)*EPS).reciprocal()))

source_ratio = T*exp_interval(2*EPS)
source_tail = 16*(source_ratio**(M+1))/(
    (M+1)*(1-source_ratio))

relaxation = source-energy
lower = I(relaxation.lo-source_tail.hi-energy_tail.hi,
          relaxation.hi+source_tail.hi)
assert lower.lo > I.rat(299,10000).hi
assert first.re.lo > first.im.hi > 0
assert physical_g(1).re.lo > 0

print("profile_slack =", SLACK.decimal())
print("T1_real =", first.re.decimal())
print("T1_imag =", first.im.decimal())
print("source_head =", source.decimal())
print("coupled_boundary_energy_head =", energy.decimal())
print("complete_energy_tail_upper =", energy_tail.decimal())
print("complete_source_tail_upper =", source_tail.decimal())
print("complete_relaxation_interval =", lower.decimal())
print("CERTIFIED: relaxation > 299/10000 > 27/1000")
