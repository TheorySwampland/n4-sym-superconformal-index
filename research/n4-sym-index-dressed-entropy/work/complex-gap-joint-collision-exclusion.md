# Joint spectral exclusion at the zero and one collisions

Date: 2026-10-20. There are punctured neighborhoods of \(m=0\) and \(m=1\) inside the principal doubly slit domain containing no higher target, with no bound imposed on the accessory parameter. The new input is a long-interval estimate whose error is uniform in both the spectral parameter and the degenerating modulus. The short-period target condition forces the relevant square root into its growing sector, where the complementary determinant is exponentially too large.

This closes the joint large-\(h\) escape left open by [the bounded spectral collision analysis](complex-gap-collision-wave-asymptotic.md). The negative-real slit still contains the previously proved boundary target sequence approaching zero. The new result concerns the interior and does not remove that sequence. It also leaves the large-modulus collision \(m=\infty\) outside its scope. The derivation awaits independent review.

## Statement and input

Write

$$
\mathcal D=\mathbb C\setminus
\bigl((-\infty,0]\cup[1,\infty)\bigr),\qquad
L(m)=2\mathsf K(m),\qquad
L_{\rm c}(m)=2\mathsf K(1-m),
\tag{1}
$$

where \(\mathsf K\) uses the elliptic parameter convention. The higher target equations are

$$
\Delta_m(h)^2=C_m(h)^2,\qquad
hC_m(h)^2=-\kappa,\qquad
\kappa=\frac1{4\pi^2},
\tag{2}
$$
$$
C_m(h)=\Delta_{1-m}(-h).
\tag{3}
$$

**Theorem.** There are \(\delta_0,\delta_1>0\) such that (2) has no solution for any \(h\in\mathbb C\) whenever

$$
m\in\mathcal D,\qquad
0<|m|<\delta_0
\quad\text{or}\quad
0<|1-m|<\delta_1.
\tag{4}
$$

The new [long-interval Bessel theorem](complex-gap-uniform-long-interval-growth.md) supplies constants \(\delta,G,B>0\) with

$$
\boxed{
C_m(g^2)=
\frac{e^{gL_{\rm c}(m)}}{2\pi g}
\bigl(1+E(m,g)\bigr),\qquad
|E(m,g)|\le\frac B{|g|},
}
\tag{5}
$$

for \(0<|m|<\delta\), \(|\arg m|<\pi\), \(|g|\ge G\), and \(|\arg g|\le\pi/8\).

Its uniformity does not follow from the earlier compact-modulus estimate. The companion proof rotates each physical half-interval onto a real ray, subtracts the corresponding inverse-square endpoint potential, and proves a common bound

$$
\int_0^{R_m}
\chi_\nu(x)\,|q_{\nu,m}(x)|\,dx\le M,
\qquad \nu=0,1,
\tag{6}
$$

independent of its length \(R_m\to\infty\), where
\(\chi_1=1\) and \(\chi_0(x)=1+\log(1+1/x)\).
The hyperbolic comparison potential has this integrable remainder, and the elliptic correction contributes \(O(\sqrt{|m|})\).
The weighted Bessel Volterra kernel then has perturbation norm \(O(M/|g|)\).
The endpoint powers \(t^{3/2}\), \(t^{1/2}\) and the canonical identity \(\Delta=-W_t/4\) fix the coefficient in (5).

## Short-period uniformity through zero

The right potential on its short interval is regular as a parameter family through \(m=0\). At zero, \(L(0)=\pi\), the Jacobi functions are trigonometric, and after removing the endpoint inverse-square terms the potential is bounded. Holomorphic dependence and compactness preserve this bound for all \(|m|\le\delta\), after reducing \(\delta\).

Consequently the proof of [the short-interval Bessel estimate](complex-gap-uniform-bessel-growth.md) applies uniformly on this full disk, including its center. There are \(A,R>0\) such that

$$
\boxed{
\left|
g\Delta_m(g^2)-\frac{\sin(L(m)g)}{\pi}
\right|
\le\frac A{|g|}
e^{|\operatorname{Im}(L(m)g)|},
}
\tag{7}
$$

for \(|m|\le\delta\) and \(|g|\ge R\), in every direction of \(g\). This use of the short potential does not require the complementary period to stay bounded.

## Target phase localization

At a target with \(h=g^2\), both determinant moduli satisfy

$$
|g\Delta_m(g^2)|=|gC_m(g^2)|=\frac1{2\pi}.
\tag{8}
$$

Let \(v=|\operatorname{Im}(L(m)g)|\). Equations (7)–(8) give

$$
\sinh v\le|\sin(L(m)g)|
\le\frac12+\frac{\pi A}{|g|}e^v.
\tag{9}
$$

For \(|g|\ge4\pi A\),

$$
\frac{e^v-e^{-v}}2\le\frac12+\frac{e^v}4,
\qquad
e^v\le2+2e^{-v}\le4.
$$

Thus every sufficiently large target satisfies the uniform bound

$$
\boxed{|\operatorname{Im}(L(m)g)|\le\log4.}
\tag{10}
$$

Change the sign of \(g\), if necessary, so that
\(\operatorname{Re}(L(m)g)\ge0\).
Since \(L(m)\to\pi\), (10) implies

$$
|\arg g|\le\frac\pi8
\tag{11}
$$

for all sufficiently small \(|m|\) and all sufficiently large \(|g|\), with thresholds independent of each other. More explicitly, \(L(m)\) lies in a fixed small sector about the positive real axis, while the imaginary part of \(L(m)g\) is bounded and its modulus grows linearly with \(|g|\).

This localization uses the prescribed target amplitude, not just the location of zeros of \(\Delta_m\).

## Exclusion of the joint escape at zero

The complementary period has

$$
L_{\rm c}(m)=\log\frac{16}{m}
+O(m\log m).
\tag{12}
$$

On the principal slit domain its argument tends uniformly to zero as \(m\to0\). Reduce \(\delta\) so that
\(|\arg L_{\rm c}(m)|\le\pi/8\).
For the target sign choice (11),

$$
\operatorname{Re}(gL_{\rm c}(m))
\ge\frac1{\sqrt2}|g|\,|L_{\rm c}(m)|.
\tag{13}
$$

Increase a single fixed threshold \(G_0\) so that (7), (10), (11), and (5) all apply for \(|g|\ge G_0\), and so that \(B/|g|\le1/2\).
The long-interval estimate gives

$$
|C_m(g^2)|
\ge
\frac{e^{\operatorname{Re}(gL_{\rm c}(m))}}
{4\pi|g|}.
\tag{14}
$$

For sufficiently small \(|m|\), the numerator exceeds \(2\), uniformly for \(|g|\ge G_0\), by (13). This contradicts (8). Therefore one fixed punctured neighborhood of zero excludes every target with \(|h|\ge G_0^2\).

The remaining disk \(|h|\le G_0^2\) is excluded in a possibly smaller punctured neighborhood by [the bounded spectral collision theorem](complex-gap-collision-wave-asymptotic.md#interior-exclusion-and-boundary-spacing), whose upper-lip factor is pinned to the slit by [the energy identity](complex-gap-collision-energy-pinning.md).
Intersecting these two neighborhoods proves the \(m=0\) part of (4).

## Exclusion at one

Put \(\epsilon=1-m\) and \(h=-k^2\). Equations (2)–(3) imply

$$
C_m(h)=\Delta_\epsilon(k^2),\qquad
|k\Delta_\epsilon(k^2)|=\frac1{2\pi},
\tag{15}
$$
$$
\Delta_m(h)=\Delta_{1-\epsilon}(-k^2)
=C_\epsilon(k^2),\qquad
|kC_\epsilon(k^2)|=\frac1{2\pi}.
\tag{16}
$$

The signed short equation is now
\(k^2\Delta_\epsilon(k^2)^2=\kappa\), but the phase localization (9) uses only its modulus. Hence (10)–(14) apply unchanged with \((m,g)\) replaced by \((\epsilon,k)\). They exclude every sufficiently large \(|h|\), uniformly as \(m\to1\).

The prior [bounded spectral exclusion at one](complex-gap-collision-wave-asymptotic.md#bounded-target-exclusion-at-one) handles the remaining bounded disk. This proves the other part of (4).

## Uniform overlap with the Gamma wave

The long-interval theorem also gives a concrete growing-\(g\) range for the actual Gamma coefficient

$$
A(g)=\frac{\Gamma(1+2g)^2}{2\Gamma(1+g)^4}
\tag{17}
$$

from the earlier two-wave collision formula. Fix \(0<a<b<\infty\), and consider

$$
\operatorname{Re}g\to+\infty,\qquad
a\le|\operatorname{Im}g|\le b,\qquad
|g|\le |m|^{-1/2}.
\tag{18}
$$

This range includes \(|g|\le c\log(1/|m|)\) for each fixed \(c\), and stays away from the resonances of the individual Gamma coefficients.
Stirling's formula gives, uniformly in this horizontal region,

$$
A(g)=\frac{16^g}{2\pi g}
\left(1+O(|g|^{-1})\right).
\tag{19}
$$

This is a direct application of [DLMF 5.11.3](https://dlmf.nist.gov/5.11.E3).
Equation (12) and (18) imply

$$
e^{gL_{\rm c}(m)}
=\left(\frac{16}{m}\right)^g
\left(1+O\!\left(|g||m||\log m|\right)\right).
\tag{20}
$$

The Gamma reflection identity also gives the exact relation

$$
A(g)A(-g)=\frac{\tan^2(\pi g)}{4\pi^2g^2}.
\tag{21}
$$

It follows from [DLMF 5.5.3](https://dlmf.nist.gov/5.5.E3) and the Gamma recurrence. In (18), \(\tan(\pi g)\) is uniformly bounded, so
\(A(-g)m^g/[A(g)m^{-g}]\)
is exponentially small as \(\operatorname{Re}g\to+\infty\), uniformly for small principal \(m\).
Combining (5) and (19)–(21) yields

$$
\boxed{
\frac{C_m(g^2)}
{A(g)m^{-g}+A(-g)m^g}
=1+O_{a,b}\!\left(
\frac1{|g|}
+|g||m||\log m|
\right).
}
\tag{22}
$$

Thus the original Gamma wave is retained, with a relative error tending to zero throughout the power window (18). This is stronger than a fixed-compact-\(g\) continuation.

For the putative large target branches within this window, the signed short equation and (7) sharpen (10) to

$$
L(m)g=n\pi\pm i\,\operatorname{arsinh}(1/2)
+O(|g|^{-1}).
\tag{23}
$$

Since \(L(m)=\pi+O(m)\) and \(|m||g|\to0\) in (18), their imaginary parts tend to
\(\pm\gamma\), where
\(\gamma=\operatorname{arsinh}(1/2)/\pi\).
They therefore lie in a region of the form (18), for example with \(a<\gamma<b\).
Formula (22) is an extension of the actual target-channel coefficient, not a replacement by an unrelated exponential model. The contradiction (14) already covers the spectral scales beyond this window.

## Boundary sequence and remaining scope

The slit sequence has \(g\to i\gamma\), not \(\operatorname{Re}g\to+\infty\), and remains governed by the two comparable waves of the bounded spectral analysis. Its exact amplitude saturation at \(|\arg m|=\pi\), its upper and lower marked characters, and its logarithmic spacing are unchanged.

The theorem removes interior target accumulation at both finite collision points. The remaining global question concerns the possible isolated targets away from these neighborhoods and escape at \(m=\infty\), subject to the separate [large-modulus scale obstruction](complex-gap-infinite-modulus-scale.md) and any subsequent refinements.
