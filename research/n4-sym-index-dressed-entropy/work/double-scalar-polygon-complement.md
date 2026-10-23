# Global complement of the attractive polygon saddle

Date: 2026-10-23. The complete attractive polygon integral has an exponentially small complement outside any sufficiently small fixed diagonal tube. The estimate keeps the Gaussian volume of every bulk coordinate. It is uniform on a fixed complex parameter neighborhood of an attractive real point, where the original integral is signed. This supplies the global part of a complex Laplace argument; a local signed asymptotic must still be supplied separately. The deduction awaits independent review.

The physical powered kernel and exact highest-contact current are defined in [polygon pressure](double-scalar-polygon-pressure.md). The argument below applies to that entire marginal, without replacing it by a selected configuration or inserting an anchor Vandermonde.

## Analytic pair family

Fix an attractive real point of the parameter domain in the preceding note and a small complex parameter neighborhood \(\mathcal U\). Let

\[
L_\lambda(\phi)=\log K_\lambda(e^{i\phi}),\qquad
V_\lambda(\phi)=L_\lambda(0)-L_\lambda(\phi),\qquad
A_\lambda=-\frac12L_\lambda''(0).
\tag{1}
\]

Choose the logarithm continuously from the real attractive point. The kernel is nonzero on a common annulus, so \(L\) is even and holomorphic in a common strip. At the real point, the positive Fourier coefficients give

\[
V(\phi)\ge c_0\operatorname{dist}_{\mathbb T}(\phi,0)^2,
\qquad A>0,
\tag{2}
\]

where angles have period \(2\pi\). For example, the first Fourier coefficient gives \(c_0=4b_1/\pi^2\). Continuity on the compact part of the circle away from zero, together with the even Taylor expansion at zero, allows \(\mathcal U\) to be reduced so that

\[
\operatorname{Re}V_\lambda(\phi)
\ge c\operatorname{dist}_{\mathbb T}(\phi,0)^2,
\qquad c>0,
\tag{3}
\]

uniformly in \(\lambda\in\mathcal U\). There are also fixed \(r_0,C>0\) such that for \(0<\rho<r_0\),

\[
\operatorname{Re}V_\lambda(x)
\ge\bigl(\operatorname{Re}A_\lambda-C\rho^2\bigr)x^2
\qquad(|x|\le4\rho).
\tag{4}
\]

The constant in (4) absorbs the uniform quartic remainder. No sign for the imaginary part is assumed.

Define

\[
I_m(\lambda)=\int_{\mathbb T^m}
\exp\!\left[-d\sum_{i<j}V_\lambda(\theta_i-\theta_j)\right]d\mu(\theta),
\qquad
G_m(A)=\sqrt m\,(4\pi d A m)^{-(m-1)/2},
\tag{5}
\]

using the Gaussian branch continued from positive \(A\). The original marginal is \(Z_m=e^{d\binom m2L_\lambda(0)}I_m\).

Let \(\mathcal D_\delta\) be the set of configurations contained in some connected open circle arc of length \(\delta\), with \(0<\delta<\min(\pi/2,r_0)\) fixed. Then, after reducing \(\mathcal U\), there are \(C_\delta,\kappa_\delta>0\) such that

\[
\boxed{
\int_{\mathbb T^m\setminus\mathcal D_\delta}
\left|\exp\!\left[-d\sum_{i<j}V_\lambda(\theta_i-\theta_j)\right]\right|d\mu(\theta)
\le C_\delta e^{-\kappa_\delta m}|G_m(A_\lambda)|.
}
\tag{6}
\]

The proof is below. The loss is exponential in \(m\), relative to the actual complex Gaussian normalization, and remains uniform at fixed complex parameters as \(m\to\infty\).

## Gaussian volume retained at the bulk rank

For positive \(a\), fix one of \(n\) angles at zero and integrate the others over the real line. The complete-graph Laplacian has the anchored determinant \(n^{n-2}\), so

\[
\int_{\mathbb R^{n-1}}
e^{-da\sum_{i<j}(x_i-x_j)^2}
\prod_{i=1}^{n-1}\frac{dx_i}{2\pi}
=G_n(a).
\tag{7}
\]

Set \(n=m-k\) and \(a_\lambda=\operatorname{Re}A_\lambda-C\rho^2>0\). Direct division in (7) gives

\[
\frac{G_n(a_\lambda)}{|G_m(A_\lambda)|}
\le C_1^k m^{k/2}e^{E_\lambda m},
\qquad
E_\lambda=\frac12\log\frac{|A_\lambda|}{a_\lambda},
\tag{8}
\]

uniformly for \(1\le k\le\epsilon m\), with any fixed \(0<\epsilon<1/2\). Indeed, the exact ratio contains the factors

\[
\sqrt{\frac nm}\,(4\pi d|A_\lambda|m)^{k/2}
\left(\frac{|A_\lambda|}{a_\lambda}\right)^{(n-1)/2}
\left(\frac mn\right)^{(n-1)/2},
\]

and the last factor is at most \(e^{k/2}\). This is the only rank change used in the complement estimate.

## Absence of a large core

Choose \(\rho<\delta/8\), to be made smaller below. Call a label \(j\) a core center if at least \((1-\epsilon)m\) angles lie within circle distance \(\rho\) of \(\theta_j\).

If there is no core center, each angle has at least \(\epsilon m\) other angles at distance at least \(\rho\). Hence (3) gives

\[
d\sum_{i<j}\operatorname{Re}V_\lambda(\theta_i-\theta_j)
\ge\frac{dc\epsilon\rho^2}{2}m^2.
\tag{9}
\]

The normalized measure of this whole region is at most one. Its contribution divided by \(|G_m(A_\lambda)|\) is therefore bounded by

\[
\exp[-c_2m^2+O(m\log m)],
\tag{10}
\]

uniformly on the compact parameter neighborhood. In particular it is smaller than the right side of (6) for all sufficiently large \(m\).

## Core and outlier decomposition

Suppose a core center exists. Sum over at most \(m\) choices of that center and use common rotation to fix \(\theta_j=0\). Define the bulk to consist of every angle in \([-2\rho,2\rho]\); let its size be \(n=m-k\). The outlier set has \(k\le\epsilon m\) labels. The inner core of radius \(\rho\) contains at least \((1-\epsilon)m\) labels and lies in the bulk.

For an outlier with principal angle \(y\), circle distance to each inner-core angle is at least \(|y|-\rho\ge|y|/2\). Its interaction with that inner core therefore supplies at least \(bm y^2\), where

\[
b=\frac{dc(1-\epsilon)}4>0.
\tag{11}
\]

On the complement of \(\mathcal D_\delta\), at least one angle has \(|y|\ge\delta/2\); otherwise all angles would lie in an arc of length \(\delta\). That angle is an outlier because \(2\rho<\delta/2\). Thus \(k\ge1\), and the complete bulk–outlier interaction contains the lower bound

\[
bm\sum_{i\in O}|y_i|^2
\ge bm\left[\frac{\delta^2}4+4\rho^2(k-1)\right].
\tag{12}
\]

All other discarded pairs have nonnegative real loss by (3). Retain every bulk–bulk pair. Its angle differences have size at most \(4\rho\), so (4) applies. Extend only the bulk integral to \(\mathbb R^{n-1}\), bound each outlier measure by one, and retain its loss (12). For each chosen outlier label set the resulting bound is

\[
G_{m-k}(a_\lambda)
\exp\!\left[-\frac{b\delta^2m}4-4b\rho^2m(k-1)\right].
\tag{13}
\]

The geometric conditions defining the inner core may be dropped after this bound is made. Their only use was the pointwise inequality (12). No conditional core partition function is divided out.

There are at most \(\binom{m-1}{k}\) outlier label sets for a fixed center. Equations (8) and (13) therefore bound this whole region, relative to \(|G_m(A_\lambda)|\), by

\[
m\,e^{(E_\lambda-b\delta^2/4)m}
\sum_{k\ge1}\binom{m-1}{k}(C_1\sqrt m)^k
e^{-4b\rho^2m(k-1)}.
\tag{14}
\]

The sum in (14) is at most \(C_3m^{3/2}\) for all sufficiently large \(m\). To see this, put \(x=C_1\sqrt m\,e^{-4b\rho^2m}\), extend the finite sum through all \(k\le m-1\), and use

\[
e^{4b\rho^2m}\bigl[(1+x)^{m-1}-1\bigr]
\le C_1m^{3/2}e^{mx}.
\tag{15}
\]

Since \(mx\to0\), the assertion follows. In particular the combinatorial sum costs only a polynomial on this scale; every additional outlier has a fixed \(m\)-linear penalty.

## Choice of the fixed parameter neighborhood

At the attractive real base point, \(|A|=\operatorname{Re}A=A>0\), so

\[
E=\frac12\log\frac A{A-C\rho^2}=O(\rho^2).
\tag{16}
\]

Choose \(\rho\) small enough, independently of rank, that this is below \(b\delta^2/16\). Then choose the complex neighborhood small enough that (3)–(4) remain uniform and

\[
E_\lambda\le\frac{b\delta^2}8.
\tag{17}
\]

This order matters: the inner-core radius can be much smaller than the fixed outer tube. Combining (14)–(17) gives

\[
C_4m^{5/2}e^{-b\delta^2m/8}
\le C_5e^{-b\delta^2m/16}.
\tag{18}
\]

Together with (10), this proves (6), after increasing its constant for finitely many small ranks.

The term \(E_\lambda m\) explicitly includes the discrepancy between the Gaussian modulus and its signed normalization. At nonreal \(A\), omitting that term would not justify a fixed complex neighborhood. Here the fixed-tube outlier penalty absorbs it.

## Use in the signed saddle problem

Multiplying (6) by \(e^{d\binom m2\operatorname{Re}L_\lambda(0)}\) gives the required bound for the original powered-kernel marginal outside \(\mathcal D_\delta\). Consequently a nonzero local asymptotic of size

\[
e^{d\binom m2L_\lambda(0)}G_m(A_\lambda)
\times\text{a nonzero bounded factor}
\]

cannot be canceled by that complement at large rank. Establishing the local signed factor requires retaining the quartic correction and its growing-dimensional tail, or an equivalent contour argument. Equation (6) supplies neither that local asymptotic by itself nor cancellation against other Laurent coefficients in the full scalar-wall current.
