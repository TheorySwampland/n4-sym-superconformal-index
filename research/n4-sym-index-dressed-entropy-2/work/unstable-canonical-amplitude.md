# Unstable canonical amplitude

Date: 2026-10-28. Ninth analytic batch. Status: **the requested full signed amplitude and quadratic pressure on the specified unstable quarter-root family remain unevaluated**. This note records the exact target and the quantitative gaps encountered by the integrated canonical routes. It contains no new confinement theorem, signed pressure lower bound, or coefficient consequence.

The full unit entry and current report at `40b26b1` were reread. The Markdown style skill remains in use. Work stayed in this unit; no shared-report edit, commit, deletion, numerical scan, or independent review was performed. The two specialist investigations did not promote their incomplete representations to results.

## Actual physical family

Fix \(t\in\{1/4,2/9\}\) and keep

\[
x=ir_N,\qquad u=v=it,\qquad
p=te^{-i\pi/4},\qquad q=r_Nte^{-i\pi/4},
\qquad 0<r_N<1,\quad r_N\to1.
\tag{1}
\]

The balancing relation \(q=xuv/p\) is exact. Every physical mode is

\[
K_m:=1-h_m
=\frac{(1-i^mt^m)^2}
{(1-e^{-i\pi m/4}t^m)(1-r_N^me^{-i\pi m/4}t^m)},
\]
\[
g_m=(1-i^mr_N^m)h_m,
\qquad f_m=i^mr_N^m+g_m,
\qquad G=\sum_mg_m/m.
\tag{2}
\]

The complete original coefficient of rank \(N\), before Gaussian averaging, remains

\[
F_N(x;Z)=\frac{[s^N]\det(I+sD_xT(e^{V_Z}))}
{x^{N(N-1)/2}/(x;x)_N},
\qquad
V_Z(z)=\sum_m\sqrt{g_m/m}
\left(Z_mz^m+\overline{Z_m}z^{-m}\right).
\tag{3}
\]

The full original index is

\[
D_N(x)I_N=e^{-G}\,\mathbb EF_N(x;Z),
\qquad D_N(x)=\prod_{j=2}^N(1-x^j).
\tag{4}
\]

The [radial transport theorem](integrated-canonical-exterior.md) permits the original radial Gaussian events to remain in place when (3) replaces the asymmetric realization. It does not bound the resulting signed average.

At \(r_N\to1\), the actual first real gauge energy is unstable:

\[
\operatorname{Re}(f_1-1)
=\frac{(1-t^2)[2\sqrt2t-(1-t)^2]}
{(1+t^2-\sqrt2t)^2}>0.
\tag{5}
\]

The completed total-variation witness in [integrated-canonical-pressure.md](integrated-canonical-pressure.md) has rate greater than \(3/50\) at \(t=1/4\) and greater than \(1/100\) at \(t=2/9\). These exceed the corresponding small-pressure allowances. They are estimator lower bounds, and do not determine the sign or pressure of (4).

In particular, the eighth-batch theorem on \(\operatorname{Re}g_1\le1-\epsilon\) does not apply to (1). At the quarter root \(\operatorname{Re}g_1=\operatorname{Re}f_1>1\). Enlarging a region with nonpositive real gauge energy would not evaluate this target.

## Stable tilt does not close the coefficient

The natural stable Gaussian change involves

\[
v_m=\frac{h_m}{1-h_m}.
\tag{6}
\]

Its first activity is smaller in modulus than one on this family. At the boundary \(r=1\), the exact elementary expression is

\[
v_1=\frac{(1-te^{-i\pi/4})^2}{(1-it)^2}-1,
\qquad
|v_1|^2
=\frac{2t^2[t^2-2(1+\sqrt2)t+4+2\sqrt2]}{(1+t^2)^2}.
\tag{7}
\]

Thus

\[
|v_1|^2=
\begin{cases}
(114+48\sqrt2)/289,&t=1/4,\\
(2336+1008\sqrt2)/7225,&t=2/9,
\end{cases}
\qquad
\frac12<|v_1|^2<1.
\tag{8}
\]

This observation is not a convergence theorem for the full canonical correction. Extracting the stable Gaussian determinant leaves its inverse quadratic factor in the complementary operator. A contour rescaling of the full Gaussian expression therefore returns the original real instability after modulus; the small number in (8) cannot be used as a separate spectral majorant.

A one-mode Euler transform makes the same limitation precise. If a completed source series is locally \(F(h)=\sum_{n\ge0}k_nh^n\), then formally

\[
(1-h)F(h)=\sum_{j\ge0}\Delta^jk_0
\left(\frac{h}{1-h}\right)^j,
\qquad
\Delta^jk_0=\sum_{n=0}^j(-1)^{j-n}\binom jn k_n.
\tag{9}
\]

The transformed coefficients are signed finite differences, not positive source activities. In the scalar first-mode comparison, the transformed full activity at parameter \(w\) is

\[
\frac{x+w}{1+w}.
\tag{10}
\]

At \(x=ir\), a circle about \(w=0\) on which its real part is everywhere below one can have radius at most \((1+r^2)^{-1/2}\). Indeed the condition is

\[
1+\operatorname{Re}w-r\operatorname{Im}w>0.
\tag{11}
\]

Equations (8) and (11) show that the available positive Cauchy-circle estimate stops before the physical transformed argument at both radii. A useful version of (9) still requires signed control of its finite-difference coefficients, with the complete higher-mode bath retained. No such bound was obtained here.

## Root-normal continuation gap

Exact root-center collapse and its finite-degree source jets are inputs from [rational-phase-pressure.md](rational-phase-pressure.md) and [rational-jet-pressure.md](rational-jet-pressure.md). They do not give a uniform estimate for (4) at \(r_N<1\).

For ranks divisible by four, the attempted root-normal organization restricts the \(k\)-th derivative at \(x=i\), degree by degree, to Hall–Littlewood length at most \(4k\). Rank-dependent factors come from derivatives of the finite scalar product. Completing and summing those degreewise expressions is the substantive issue. Available completed-current estimates grow as \(\exp[O(k^2)]\). At macroscopic \(k=\Theta(N)\), an inward factor \(\delta_N^k\), \(\delta_N=-\log r_N\), does not suppress that bound when \(\log(1/\delta_N)=o(N)\).

That last scale is relevant because the scalar pole itself has about \(N/4\) resonant factors near the quarter root. For a very small inward regulator, its logarithmic cost includes a term of order \(N\log(1/\delta_N)\). Choosing an arbitrarily tiny radius displacement merely to force pointwise finite-rank continuity can therefore destroy the desired subquadratic scalar normalization.

The analysis did not prove that the root-normal approach is impossible. It identified the missing estimate: an all-order **signed**, completed root-block bound substantially smaller than the available quadratic-in-block-order majorant, or another resummation that retains its cancellations. A formal virtual-rank trace alone does not supply it.

## Nome relation and exact interface

Let \(\zeta_8=e^{i\pi/4}\). The physical family obeys

\[
u=v=\zeta_8^3p,\qquad x=i\,q/p.
\tag{12}
\]

Elliptic-gamma shift identities therefore turn the scalar chiral factor into a root rotation times a theta ratio. For example,

\[
\Gamma(xz;p,q)
=\Gamma(iz;p,q)
\frac{\theta(iz/p;p)}{\theta(iz/p;q)}.
\tag{13}
\]

The root-rotation quotient telescopes along a complete four-cycle. The remaining theta factor, Hardy projection, and canonical coefficient do not disappear. This reproduces the already completed orbital simplification and leaves the weighted boundary contribution unresolved. The two regular factors are root twists of \(p\), not integral \(p,q\) shifts, so they do not individually telescope by (13).

There is also an exact common-nome regulator compatible with a coprime unequal-angular Bethe representation. Choose integers \(a_N\equiv1\pmod8\), \(a_N\to\infty\), and set

\[
Q_N=e^{-i\pi/4}t^{1/a_N},\qquad
p=Q_N^{a_N},\quad q=Q_N^{a_N+8},\quad x=iQ_N^8.
\tag{14}
\]

Then (1) is preserved exactly, \(\gcd(a_N,a_N+8)=1\), and \(\delta_N=8(-\log t)/a_N\). Taking \(a_N\) of order \(\log N\) gives the useful slow inward scale. Equation (14) is only an interface: no complete Bethe sum or signed pressure estimate was derived from it.

## Remaining amplitude

At the explicit slow radius, the prior central theorem still gives the nonzero central contribution

\[
D_N(x)I_N^{\rm cen}
=e^{-G}\prod_m(1-h_m)^{-1}+o(1).
\tag{15}
\]

The missing statement concerns its complete signed complement on the original Gaussian cycle. Neither (7), the root-center limit, nor a one-mode saddle action excludes an additional term of quadratic size or a cancellation of (15).

The complex Gross–Witten–Wadia literature explains why an unstable real quadratic mode need not produce deconfinement, but its truncated saddle calculation is not an estimate for the full bath (2). In particular, higher couplings can change a complex first-order transition. The relevant primary reference is [Copetti–Grassi–Komargodski–Tizzano, *Delayed Deconfinement and the Hawking–Page Transition*, Sections 3–4](https://arxiv.org/abs/2008.04950). The scalar activities \(i^mr_N^m\) in (2) remain order one and cannot be treated as a small omitted tail.

The independent nonreal-root route is pursuing that complete unstable first-mode problem with its exact bath. No result from an isolated saddle is imported here. This batch does not determine the full signed pressure of (1), does not establish its nonvanishing amplitude, and does not alter the original entropy proposition's unresolved status.
