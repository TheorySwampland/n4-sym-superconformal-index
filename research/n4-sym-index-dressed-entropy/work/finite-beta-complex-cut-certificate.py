#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.11"
# dependencies = ["python-flint>=0.8"]
# ///
"""Certify a normalized complex one-cut critical measure at the physical endpoint.

Run with ``uv run finite-beta-complex-cut-certificate.py``.

This is an Arb certificate for the continuum saddle, not a certificate that this
saddle dominates the complete finite-rank signed integral.  It uses a finite
Chebyshev-U inverse, an explicit infinite-dimensional operator tail, and Rouche's
theorem.  The monomial density bound also verifies the hypothesis of the complex
Moser transport lemma stated below.

Notation: alpha=2*pi/5, w(x)=2*sqrt(1-x*x)/pi and

    r(d) = cot(d/2)/2 + sin(d)/(2*(cos(d)-cos(alpha))) - 1/d.

If H[F](x)=(1/(2*pi))*integral_{-1}^1
(F(x)-F(y))/(x-y)/sqrt(1-y*y) dy, the density on theta=a*x solves

    (I+K_a) f = c*g_a,
    K_a f = H[a*integral r(a*(x-v))*w(v)*f(v) dv],
    g_a = H[a*sin(a*x)].

The integral of w*f is the U_0 coefficient.  The root of that coefficient minus
one therefore fixes the endpoint a.  The force is the exact scalar pair force,
not its Gaussian approximation.

For r(d)=sum_{m>=1} b_m*d**(2*m-1), all b_m are positive, and

    b_m <= C*alpha**(-2*m),  C=pi**2/(25*sin(pi/5)**2).

On even C[-1,1], and also for the output supremum on the complex unit disk,

    ||K_a|| <= kappa(A) = -C/(2*pi)*log(1-4*A*A/alpha**2), |a|<=A.

Indeed the exact positive coefficient majorant is
sum b_m*A**(2*m)*binom(2*m,m)**2/(2*4**m); use the central-binomial bound
binom(2*m,m)<=4**m/sqrt(pi*m).  The coefficient after truncation at m=M is
bounded by C*q**(M+1)/(2*pi*(M+1)*(1-q)), q=4*A*A/alpha**2.

Complex Moser lemma: if f is even, holomorphic near the closed unit disk,
integral w*f=1, and ||f-1||_disk<=epsilon<1/2, put

    G(z) = integral_{-1}^z sqrt(1-u*u)*(f(u)-1) du / sqrt(1-z*z).

Normalization permits integration from the nearer endpoint and gives
|G(z)/(1-z*z)| <= pi*epsilon/4 throughout the unit disk.  The flow
dT/ds=-G(T)/(1+s*(f(T)-1)), T(0,x)=x, fixes both endpoints.  In coordinates
v=atanh(T), |dv/ds|<=pi*epsilon/(4*(1-epsilon))<pi/4.  Thus the flow stays
in the unit disk, is injective, and pushes the positive semicircle measure
onto the critical differential f(z)*w(z) dz on its curved image.  The
certificate below proves epsilon<0.15.  Pair differences have modulus less
than 2*|a|<alpha, so this curve and its local deformation avoid all root poles.
"""

from fractions import Fraction
from math import comb, factorial

from flint import acb, acb_mat, arb, ctx


ctx.dps = 80
ORDER = 40
PI = arb.pi()
ALPHA = 2 * PI / 5
MAJORANT = PI**2 / (25 * (PI / 5).sin() ** 2)
C_BOUND = arb(8)


def binomial(n, k):
    return comb(n, k) if 0 <= k <= n else 0


def kernel_bound(radius):
    q = 4 * radius**2 / ALPHA**2
    return -MAJORANT / (2 * PI) * (1 - q).log()


def kernel_tail(radius):
    q = 4 * radius**2 / ALPHA**2
    return MAJORANT * q ** (ORDER + 1) / (
        2 * PI * (ORDER + 1) * (1 - q)
    )


def forcing_bound(radius):
    return radius**2 * radius.cosh() / 2


def forcing_tail(radius):
    # |U_(n-1)(z)| <= (1+sqrt(2))**n on |z|<=1, and
    # |J_n(a)| <= (A/2)**n * exp(A*A/4) / n!.
    n = 2 * ORDER + 1
    t = radius * (1 + arb(2).sqrt()) / 2
    return radius * (radius**2 / 4).exp() * t**n / (
        factorial(n) * (1 - t / (n + 1))
    )


def density_bound(radius):
    return C_BOUND * forcing_bound(radius) / (1 - kernel_bound(radius))


def truncation_error(radius):
    kappa = kernel_bound(radius)
    tail_g = forcing_tail(radius)
    finite_density = C_BOUND * (forcing_bound(radius) + tail_g) / (1 - kappa)
    return (C_BOUND * tail_g + kernel_tail(radius) * finite_density) / (
        1 - kappa
    )


def finite_inverse(endpoint, field):
    kernel = acb_mat(ORDER, ORDER)
    derivative = acb_mat(ORDER, ORDER)

    for m in range(1, ORDER + 1):
        exponent = arb(2 * m)
        coefficient = (
            exponent.zeta(arb(1) / 5)
            + exponent.zeta(arb(4) / 5)
            - 2 * exponent.zeta()
        ) / (2 * PI) ** (2 * m)

        # Exact rational matrix of H[integral (x-v)^(2*m-1) w(v) f(v)dv]
        # in the even Chebyshev-U basis.  Its entries are nonnegative.
        rational_matrix = {}
        for h in range(m):
            p = m - 1 - h
            for i in range(p + 1):
                left = Fraction(binomial(2 * p + 1, p - i), 2 ** (2 * p + 1))
                left *= binomial(2 * m - 1, 2 * h)
                for j in range(h + 1):
                    moment = Fraction(
                        binomial(2 * h, h - j) - binomial(2 * h, h - j - 1),
                        4**h,
                    )
                    key = (i, j)
                    rational_matrix[key] = rational_matrix.get(key, 0) + left * moment

        for (i, j), rational in rational_matrix.items():
            term = (
                arb(rational.numerator)
                / rational.denominator
                * coefficient
                * endpoint ** (2 * m)
            )
            kernel[i, j] += term
            derivative[i, j] += term * (2 * m) / endpoint

    forcing = acb_mat(ORDER, 1)
    forcing_derivative = acb_mat(ORDER, 1)
    identity = acb_mat(ORDER, ORDER)
    for i in range(ORDER):
        n = 2 * i + 1
        identity[i, i] = 1
        forcing[i, 0] = field * endpoint * (-1) ** i * endpoint.bessel_j(n)
        forcing_derivative[i, 0] = field * (-1) ** i * (
            endpoint.bessel_j(n)
            + endpoint * (endpoint.bessel_j(n - 1) - endpoint.bessel_j(n + 1)) / 2
        )

    density = (identity + kernel).solve(forcing)
    density_derivative = (identity + kernel).solve(
        forcing_derivative - derivative * density
    )
    return density, density_derivative


def disk_deviation(density):
    # Convert the finite U polynomial to monomials before taking absolute values.
    coefficient = [acb(0) for _ in range(ORDER)]
    for i in range(ORDER):
        for j in range(i + 1):
            coefficient[i - j] += (
                density[i, 0] * (-1) ** j * binomial(2 * i - j, j) * 4 ** (i - j)
            )
    coefficient[0] -= 1
    return sum(abs(value) for value in coefficient)


def require_less(label, lhs, rhs):
    if not lhs < rhs:
        raise AssertionError(f"{label}: could not prove {lhs} < {rhs}")


def main():
    zeta = acb(0, 2 * PI / 5).exp()
    p = (-PI / arb(15).sqrt() - acb(0, PI / 5)).exp()
    g1 = (1 - zeta) * (1 - ((1 - p * zeta**2) / (1 - p)) ** 2)
    field = 4 * g1.sqrt()
    center = acb(arb("0.5475612181896424"), arb("-0.0700987012403368"))
    root_radius = arb("0.0001")
    local_radius = arb("0.553")
    derivative_radius = arb("0.0079")
    derivative_outer_radius = arb("0.56")
    outer_radius = arb("0.6")
    cauchy_radius = arb("0.0479")

    require_less("field bound", abs(field), C_BOUND)
    require_less("local endpoint disk", abs(center) + root_radius, local_radius)
    require_less(
        "derivative Cauchy disk", abs(center) + derivative_radius, derivative_outer_radius
    )
    require_less("outer Cauchy disk", abs(center) + cauchy_radius, outer_radius)
    require_less("operator contraction", kernel_bound(outer_radius), arb("0.442"))

    density, density_derivative = finite_inverse(center, field)
    finite_residual = density[0, 0] - 1
    finite_slope = density_derivative[0, 0]
    local_error = truncation_error(local_radius)
    derivative_error = truncation_error(derivative_outer_radius) / derivative_radius
    residual_bound = abs(finite_residual) + local_error
    slope_lower = finite_slope.real - derivative_error
    function_bound = 1 + density_bound(outer_radius)
    ratio = root_radius / cauchy_radius
    remainder_bound = function_bound * ratio**2 / (1 - ratio)
    linear_lower = slope_lower * root_radius

    require_less("endpoint residual", residual_bound, arb("0.0000015"))
    require_less("slope lower bound", arb("2.83"), slope_lower)
    require_less("Rouche inequality", residual_bound + remainder_bound, linear_lower)

    finite_disk_deviation = disk_deviation(density)
    parameter_variation = density_bound(outer_radius) * root_radius / (
        cauchy_radius - root_radius
    )
    full_disk_deviation = finite_disk_deviation + local_error + parameter_variation
    epsilon = arb("0.15")
    require_less("normalized density disk bound", full_disk_deviation, epsilon)
    moser_speed = PI * epsilon / (4 * (1 - epsilon))
    require_less("Moser strip bound", moser_speed, PI / 4)
    endpoint_angle = (
        (abs(center.imag) + root_radius) / (center.real - root_radius)
    ).atan()
    tangent_angle = endpoint_angle + moser_speed + epsilon.asin()
    require_less("radial graph tangent", tangent_angle, PI / 2)
    endpoint_real_bound = center.real + root_radius
    require_less("radial graph endpoint", endpoint_real_bound, ALPHA / 2)
    pole_clearance = ALPHA - 2 * (abs(center) + root_radius)
    require_less("pair-pole clearance", arb("0.151"), pole_clearance)

    print("PASS: physical endpoint field:", field)
    print("PASS: unique endpoint in disk centered at", center, "with radius", root_radius)
    print("finite endpoint residual:", finite_residual)
    print("finite endpoint derivative:", finite_slope)
    print("full residual bound:", residual_bound)
    print("Rouche remainder bound:", remainder_bound)
    print("Rouche linear lower bound:", linear_lower)
    print("finite density deviation on the complex unit disk:", finite_disk_deviation)
    print("full normalized density deviation on the complex unit disk:", full_disk_deviation)
    print("PASS: real-mass Moser curve exists; hyperbolic-coordinate speed <=", moser_speed)
    print("PASS: radial graph; absolute tangent angle <=", tangent_angle)
    print("PASS: radial graph endpoint real part <=", endpoint_real_bound, "< alpha/2")
    print("PASS: pair-pole clearance >", pole_clearance)
    print("This certifies a continuum critical curve, not dominance of the complete signed integral.")


if __name__ == "__main__":
    main()
