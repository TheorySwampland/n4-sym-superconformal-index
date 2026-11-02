# /// script
# requires-python = ">=3.11"
# dependencies = ["sympy>=1.13"]
# ///
"""Derive native NS superghost kernels for a stubbed cubic string vertex.

Run with ``uv run cubic-superghost-kernel.py``.

The three symmetric Mobius local coordinates are equations (3.38)--(3.40)
of Erler--Konopka--Sachs, arXiv:1704.01210.  Put u=q*xi, v=q*eta,
q=exp(-stub_length).  A separated picture-changing insertion is placed at
y=exp(+/-i*pi/3), the two-point orbit of the puncture-permutation group.

The native beta-gamma covariance follows directly from the bosonization
conventions in Cho--Collier--Yin, arXiv:1811.00032, equations (2.2)--(2.3),
with three picture -1 vacua at 0,1,infinity and delta(beta(y))=exp(phi(y)):

    G(z,w) = -H(w) / ((z-w)*H(z)), H(z)=z*(z-1)/(z-y).

After conformal pullback, multiplication by xi/eta removes the local
picture-vacuum factors.  On the diagonal, adding 1/(xi-eta) subtracts
the corresponding vacuum contraction.  The resulting kernel is q times
the rational function printed below.  Its Taylor coefficient multiplying
xi**(r-1/2)*eta**(t-1/2) bounds normalized beta-gamma oscillator pairs,
where r,t are positive half-integers.  Fixed spin-lift phases do not alter
the absolute estimates.

For |xi|,|eta| <= R, s=q*R<1, every regular block has magnitude <= q*B(s).
The displayed B(s) follows from triangle inequalities on the exact
rational kernels and |y|=1, |y-2|=|y+1|=|2*y-1|=sqrt(3).
The 3-by-3 block matrix then obeys

    ||D_tau N D_tau||_HS <= 3*s*B(s)*rho/(1-rho**2),
    rho=exp(tau)/R < 1.

This is a coefficient-norm estimate for the cubic flat-background NS
superghost vertex.  It is not a positive physical inner product or an
all-multiplicity/RR-background estimate.

The final output also records a simpler extension with two FIXED massless
RR inputs at 0 and 1, and only the NS output leg at infinity expanded.
Its pictures are (-1/2,-1/2,-1), so there is no PCO.  The background
factor is H(z)=sqrt(z*(z-1)); in the output local coordinate, the regular
kernel divided by q is

    -(u+v)/(sqrt(9-u*u)*(sqrt(9-u*u)+sqrt(9-v*v))).

The square roots equal 3 at the origin.  On |u|,|v|<=s<3 this kernel has
magnitude <=s/(9-s*s).  No Ramond zero-mode sum is used: the inputs are
fixed, and the output superghost modes are positive half-integers.

For two fixed NSNS inputs and one output, q=1 is also controlled.  The
same-leg kernel K[0,0] has rank at most two.  At y=exp(i*pi/3), put
a=i/sqrt(3).  Then K=f(u)+b(u)*g(v), where f=u/(u*u-9), b=1/(u*u-9),
and g=(v+9*a)/(1+a*v).  The coefficient vectors f and b have opposite
parity, so their weighted Gram matrix is diagonal.  This yields the
explicit two-by-two squared-singular-value matrix printed at the end.
Its norm is below one for the positive weight tau=log(6/5)/2, including
a complex PCO neighborhood of radius 1/100.  This single-output estimate
does not require applying an inverse stub field map.
"""

import math

import sympy as sp


def regular_kernel() -> list[list[sp.Expr]]:
    """Return each pulled-back regular kernel divided by q."""
    u, v, y = sp.symbols("u v y")
    coordinate = (
        lambda z: 2 * z / (z + 3),
        lambda z: (3 - z) / (3 + z),
        lambda z: (z + 3) / (2 * z),
    )
    # Square roots of derivatives with respect to u, before the q factor.
    spin_lift = (
        lambda z: sp.sqrt(6) / (z + 3),
        lambda z: sp.I * sp.sqrt(6) / (z + 3),
        lambda z: sp.I * sp.sqrt(sp.Rational(3, 2)) / z,
    )

    def background_factor(z: sp.Expr) -> sp.Expr:
        return z * (z - 1) / (z - y)

    result = []
    for i in range(3):
        row = []
        for j in range(3):
            z, w = coordinate[i](u), coordinate[j](v)
            value = (
                -(u / v)
                * spin_lift[i](u) ** 3
                / spin_lift[j](v)
                * background_factor(w)
                / background_factor(z)
                / (z - w)
            )
            if i == j:
                value += 1 / (u - v)
            row.append(sp.factor(value))
        result.append(row)
    return result


def kernel_bound(s: float) -> tuple[float, float]:
    """Return the off-diagonal and diagonal majorants for 0<s<1."""
    if not 0 < s < 1:
        raise ValueError("The enlarged local disks require 0 < s < 1.")
    root_three = math.sqrt(3)
    cross = 2 * (9 + s * s) * (3 + root_three * s) / (
        (9 - s * s) * (3 - root_three * s) * (3 - 2 * s - s * s)
    )
    diagonal = (root_three * (s * s + 9) + 6 * s) / (
        (9 - s * s) * (3 - root_three * s)
    )
    return cross, diagonal


def pco_neighborhood_bound(s: float, pco_radius: float) -> tuple[float, float]:
    """Majorize the same kernels for |y-exp(+/-i*pi/3)| <= pco_radius.

    This retains a common contraction bound while differentiating the PCO
    position.  Each holomorphic position derivative is then controlled by
    Cauchy's estimate on this additional disk.
    """
    linear = math.sqrt(3) + 2 * pco_radius
    denominator = 3 * (1 - pco_radius) - s * linear
    if not 0 < s < 1 or denominator <= 0:
        raise ValueError("The requested disks do not retain the stated separation.")
    cross = 2 * (9 + s * s) * (3 * (1 + pco_radius) + s * linear) / (
        (9 - s * s) * denominator * (3 - 2 * s - s * s)
    )
    diagonal = (linear * (s * s + 9) + 6 * (1 + pco_radius) * s) / (
        (9 - s * s) * denominator
    )
    return cross, diagonal


def unstubbed_output_gram(x: sp.Expr) -> sp.Matrix:
    """Squared-singular-value matrix for q=1, x=exp(2*tau)<3."""
    denominator = 81 - x * x
    return sp.Matrix(
        [
            [x * x, sp.sqrt(27 * x**3)],
            [sp.sqrt(27 * x**3), x * (81 + 21 * x) / (3 - x)],
        ]
    ) / denominator


def unstubbed_pco_eigenvalue_bound(x: float, pco_radius: float) -> float:
    """Uniform bound when |y-exp(+/-i*pi/3)|<=pco_radius."""
    magnitude = 1 / math.sqrt(3) + 2 * pco_radius / (3 * (1 - pco_radius))
    denominator = 81 - x * x
    h11 = x * x / denominator
    h22 = x / denominator * (
        81 * magnitude**2
        + (1 + 9 * magnitude**2) ** 2 * x / (1 - magnitude**2 * x)
    )
    h12 = 9 * magnitude * x**1.5 / denominator
    return (h11 + h22 + math.sqrt((h11 - h22) ** 2 + 4 * h12 * h12)) / 2


def main() -> None:
    for i, row in enumerate(regular_kernel()):
        for j, value in enumerate(row):
            print(f"K[{i},{j}]/q = {value}")

    q, radius, tau = 1 / 8, 2, math.log(6 / 5)
    s = q * radius
    cross, diagonal = kernel_bound(s)
    rho = math.exp(tau) / radius
    hs_bound = 3 * s * max(cross, diagonal) * rho / (1 - rho * rho)
    print(f"q={q}, R={radius}, tau=log(6/5), s={s}")
    print(f"B_cross={cross:.15f}, B_diagonal={diagonal:.15f}")
    print(f"Weighted beta-gamma matrix Hilbert--Schmidt bound: {hs_bound:.15f}")
    pco_radius = 1 / 20
    cross, diagonal = pco_neighborhood_bound(s, pco_radius)
    hs_bound = 3 * s * max(cross, diagonal) * rho / (1 - rho * rho)
    print(f"For |y-exp(+/-i*pi/3)| <= {pco_radius}:")
    print(f"B_cross={cross:.15f}, B_diagonal={diagonal:.15f}")
    print(f"Uniform weighted Hilbert--Schmidt bound: {hs_bound:.15f}")

    # Fixed RR inputs allow output analyticity up to the punctures at
    # u=+/-3.  Boundaries of the other local disks are not singularities.
    rr_radius, rr_tau, rr_sigma = 8, math.log(4), math.log(2)
    rr_s, rr_rho = q * rr_radius, math.exp(rr_tau) / rr_radius
    rr_hs = rr_s**2 / (9 - rr_s**2) * rr_rho / (1 - rr_rho**2)
    # Both chiralities: determinant bound exp(kappa^2/(1-kappa^2)).
    rr_gaussian_log_bound = rr_hs**2 / (1 - rr_hs**2)
    # sqrt(Z) <= 4*exp(8/21) for four positive-half-integer oscillator
    # families and the weight gap tau-sigma=log(2).
    rr_l1_bound = 4 * math.exp(8 / 21 + rr_gaussian_log_bound)
    print("Fixed RR inputs, NS output: K/q=-(u+v)/(A(u)*(A(u)+A(v)))")
    print("A(u)=sqrt(9-u*u), A(0)=3")
    print(f"q={q}, R={rr_radius}, tau={rr_tau}, sigma={rr_sigma}")
    print(f"One-chirality weighted Hilbert--Schmidt bound: {rr_hs:.15f}")
    print(f"Closed normalized superghost weighted l1 bound: {rr_l1_bound:.15f}")

    x_exact = sp.Rational(6, 5)
    gram = unstubbed_output_gram(x_exact)
    eigenvalue = (301 + sp.sqrt(86761)) / 663
    print("Unstubbed single NSNS output: q=1, tau=log(6/5)/2")
    print(f"Squared-singular-value matrix: {gram}")
    print(f"Largest squared singular value: {eigenvalue}")
    print(f"Operator norm: {float(sp.sqrt(eigenvalue)):.15f}")
    neighborhood_eigenvalue = unstubbed_pco_eigenvalue_bound(6 / 5, 1 / 100)
    print(f"For PCO radius 1/100, squared norm <= {neighborhood_eigenvalue:.15f}")
    print(f"Uniform operator norm <= {math.sqrt(neighborhood_eigenvalue):.15f}")
    print("Unstubbed fixed RR inputs, NS output: R=sqrt(3), tau=log(6/5)/2")
    print(f"Weighted beta-gamma HS bound: sqrt(10)/6 = {math.sqrt(10)/6:.15f}")


if __name__ == "__main__":
    main()
