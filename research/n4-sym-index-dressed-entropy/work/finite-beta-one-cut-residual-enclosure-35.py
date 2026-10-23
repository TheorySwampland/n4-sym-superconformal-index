# /// script
# requires-python = ">=3.11"
# dependencies = ["python-flint==0.8.0"]
# ///
"""Arb enclosure of the complete one-cut force residual at a fixed reference.

This certifies a residual, not a Newton inverse or existence of an equilibrium.
All physical Fourier modes are retained through the convergent product.
"""

import json
import os
from decimal import Decimal
from pathlib import Path

os.environ["OMP_NUM_THREADS"] = "1"
os.environ["OPENBLAS_NUM_THREADS"] = "1"

from flint import acb, arb, ctx

ctx.prec = 160
ctx.threads = 1
HERE = Path(__file__).parent
NX, NY, J, CUT = 512, 96, 192, 48
rho, rout, ry, rsm = [arb(x) for x in ("1.2", "1.3", "1.5", "1.55")]
ii = acb(0, 1)
pi = arb.pi()
beta, gamma = pi / arb(15).sqrt(), pi / 5
alpha = 2 * gamma
p = (-beta - ii * gamma).exp()
q = (ii * alpha).exp()
v = p * q**2
c1 = (1-q)*(v-p)*(2-v-p)/(1-p)**2
g = c1-arb(1)/4
bv = gamma-ii*beta
source = json.loads((HERE / "finite-beta-one-cut-continuation-33.json").read_text(), parse_float=Decimal)
ref = next(z for z in source["target_refinement"] if z["basis_size"] == 48)


def zz(pair):
    return acb(arb(str(pair[0])), arb(str(pair[1])))


b = zz(ref["endpoint"])
aa = [zz(z) for z in ref["coefficient"]]
assert aa[0] == 2
ab = b.abs_upper()
ap = p.abs_upper()


def up(x):
    return x.abs_upper() if isinstance(x, acb) else x.upper()


def ellipse(radius):
    return (radius+1/radius)/2, (radius-1/radius)/2


def density(z):
    # Even Chebyshev-U polynomial, including its normalization a_0=2.
    u0, u1 = acb(1), 2*z
    answer = aa[0]
    for n in range(2, 2*len(aa)-1):
        u0, u1 = u1, 2*z*u1-u0
        if n % 2 == 0:
            answer += aa[n//2]*u1
    return answer


def norm_a(radius):
    return sum(a.abs_upper()*(2*j+1)*radius**(2*j) for j, a in enumerate(aa))


def rzero(z):
    return 1/(z/2).tan()-2/z


# Grouped product: the two pure-p ladders telescope to exponent two.
bases = [(v*v, 1, -6, 2), (q*v, 2, -5, 1),
         (q*p*p, 1, 0, 2), (v, -2, -3, 1), (q*p, -2, -1, 1)]
factors = [(p**n, 2) for n in range(3, CUT+1)]
for base, exponent, _, _ in bases:
    factors.extend((base*p**k, exponent*(k+1)) for k in range(CUT+1))


def smooth(d):
    result = rzero(d)-(rzero(d+alpha)+rzero(d-alpha))/2
    for n in (1, 2):
        result += rzero(d-n*bv)+rzero(d+n*bv)
    ep = (ii*d).exp()
    em = 1/ep
    for a, exponent in factors:
        rp, rm = a*ep, a*em
        result -= ii*exponent*(rp/(1-rp)-rm/(1-rm))
    return result+2*c1*d.sin()


asm, bsm = ellipse(rsm)
dabs = 2*ab*asm
yspan = 2*((b.imag.abs_upper()*asm)**2+(b.real.abs_upper()*bsm)**2).sqrt()
ey = yspan.exp()


def zero_bound(radius):
    assert radius < 2*pi
    return radius/(6*(1-(radius/(2*pi))**2))


def factor_majorant(a, angle, depth):
    """Bound a exp(id)/(1-a exp(id)) on 2 b E_rsm.

    The same bound covers -d. If the geometric bound is unavailable,
    a rectangular separation from every logarithmic divisor is used.
    """
    radial = a.abs_upper()*ey
    candidates = []
    if radial < 1:
        candidates.append(radial/(1-radial))
    if radial < arb("0.9"):
        return candidates[0]
    distances = []
    for lift in range(-2, 3):
        z0 = (angle*gamma+2*pi*lift-ii*depth*beta)/(2*b)
        dx = (z0.real.abs_lower()-asm).lower()
        dy = (z0.imag.abs_lower()-bsm).lower()
        dx = dx if dx > 0 else arb(0)
        dy = dy if dy > 0 else arb(0)
        distances.append(2*b.abs_lower()*(dx*dx+dy*dy).sqrt())
    # All remaining translates are farther than the enclosing Euclidean disk.
    outside = 6*pi-abs(angle)*gamma-depth*beta-dabs
    if outside > 0:
        distances.append(outside)
        dmin = min(distances, key=lambda z: float(z.mid()))
        if dmin > 0:
            candidates.append((pi/2)*((yspan+depth*beta)/2).exp()/dmin)
    assert candidates, (angle, depth)
    return min(candidates, key=lambda z: float(z.mid()))


def product_tail(span, cutoff):
    ex = span.exp()
    first = ap**(cutoff+1)
    assert ex*first < 1
    out = 4*ex*first/((1-ap)*(1-ex*first))
    weighted = first*((cutoff+2)-(cutoff+1)*ap)/(1-ap)**2
    for base, exponent, _, _ in bases:
        z = base.abs_upper()*ex
        assert z*first < 1
        out += 2*abs(exponent)*z*weighted/(1-z*first)
    return out


msm = zero_bound(dabs)+zero_bound(dabs+alpha)
for n in (1, 2):
    msm += 2*zero_bound(dabs+n*bv.abs_upper())
msm += 2*c1.abs_upper()*yspan.cosh()
for n in range(3, 21):
    msm += 4*factor_majorant(p**n, n, n)
for base, exponent, angle, depth in bases:
    for k in range(21):
        msm += 2*abs(exponent)*(k+1)*factor_majorant(base*p**k, angle+k, depth+k)
msm += product_tail(yspan, 20)
msm = msm.upper()
tail = product_tail(yspan, CUT).upper()
ma_real, ma_quad = norm_a(arb(1)), norm_a(ry)
quad_error = (ab/2)*2*msm*ma_quad*ry**(-2*NY)/(1-1/ry)
product_error = ab*ma_real*tail/4
sample_error = (quad_error+product_error).upper()

# Every subtracted Cauchy transform is on its physical branch throughout E_rout.
_, bout = ellipse(rout)
poles = [(alpha, -1), (-alpha, -1)] + [(n*bv, 2) for n in (-2, -1, 1, 2)]
for pole, _ in poles:
    assert (pole/b).imag.abs_lower() > bout

aout, bout = ellipse(rout)
mf = sum(a.abs_upper()*rout**(2*j+1) for j, a in enumerate(aa))
mf += 5*sum(a.abs_upper() for a in aa)
mf += ab*msm*ma_real/4
mf += (b*g).abs_upper()*(b.imag.abs_upper()*aout+b.real.abs_upper()*bout).cosh()
mf = mf.upper()

nodes, weighted_density = [], []
for k in range(1, NY+1):
    theta = pi*k/(NY+1)
    y = theta.cos()
    nodes.append(y)
    weighted_density.append(theta.sin()**2*density(y)/(NY+1))


def residual(x, w):
    # Principal Hilbert term, multiplied by b/2.
    value = sum(a*(w**(2*j+1)+w**(-(2*j+1)))/2 for j, a in enumerate(aa))
    for pole, residue in poles:
        z = x-pole/b
        root = (z*z-1).sqrt()
        small = z-root
        if not small.abs_upper() < 1:
            small = z+root
        assert small.abs_upper() < 1
        sq = small*small
        power = small
        cauchy = acb(0)
        for a in aa:
            cauchy += a*power
            power *= sq
        value += (arb(residue)/2)*cauchy
    value += (b/2)*sum(wd*smooth(b*(x-y)) for y, wd in zip(nodes, weighted_density))
    return value-b*g*(b*x).sin()


def main():
    print("Certified analytic bound", msm, "force majorant", mf, "sample error", sample_error, flush=True)
    samples = []
    for k in range(NX):
        w = rho*(ii*2*pi*k/NX).exp()
        samples.append(residual((w+1/w)/2, w))
        if (k+1) % 16 == 0:
            print("sample", k+1, "of", NX, flush=True)
    fourier = acb.dft(samples)
    finite_norm = sum((2*fourier[2*j+1]/(NX*rho)).abs_upper() for j in range(J))
    rplus, rminus = rho/rout, 1/(rho*rout)
    alias = 2*J*mf/rho*(rplus**(NX+1)/(1-rplus**NX)
                             +rminus**(NX-(2*J-1))/(1-rminus**NX))
    analytic_tail = (2*mf/rout)*rplus**(2*J)/(1-rplus**2)
    error_norm = 2*J*sample_error/rho
    bound = (finite_norm+alias+analytic_tail+error_norm).upper()
    record = {
        "status": "certified residual only; equilibrium existence not established",
        "precision_bits": ctx.prec, "fft_size": NX, "quadrature_size": NY,
        "retained_odd_coefficients": J, "product_cutoff": CUT,
        "reference_basis": 48, "coefficient_weight_radius": "6/5",
        "outer_ellipse_radius": "13/10", "quadrature_ellipse_radius": "3/2",
        "smooth_kernel_ellipse_radius": "31/20",
        "smooth_kernel_majorant": str(msm), "force_majorant": str(mf),
        "sample_error": str(sample_error), "computed_finite_norm": str(finite_norm),
        "alias_bound": str(alias), "analytic_tail": str(analytic_tail),
        "residual_bound": str(bound),
        "residual_below_1e_minus_4": bool(bound < arb("0.0001")),
    }
    (HERE / "finite-beta-one-cut-residual-enclosure-35.json").write_text(json.dumps(record, indent=2)+"\n")
    print(json.dumps(record, indent=2), flush=True)


if __name__ == "__main__":
    main()
