# Fast color mixture and the coarse filling period

Date: 2026-10-25. Fine mixtures of pure colors, or of a restricted collection of known cells, can approximate the triangular color law weakly. Their pointwise coarse force is nevertheless of order one. The complete averaged equation can be solved exactly with a complex density on the real folded circle, with a contraction constant below \(0.014\). For mean-matched pure mixtures of width \(h\), the density change remains of order one while its cumulative change is only \(O(h\log(e/h))\).

The missing step is positivity of the transported measure through every color interface. The cumulative mass of each fixed band must be real. An explicit, mean-matched two-block example fails this condition even in the bare problem, where the straightened density has real part exactly one. Thus a small cumulative change and a nonvanishing density do not alone produce an admissible positive contour. Moving the interfaces and solving their filling-period conditions is a substantive additional problem.

All complete-source statements below retain the original regulator \(\delta_N=\beta/N^2\) and all Fourier modes. No new particle inverse, exact critical array, or cycle-incidence conclusion is claimed.

## Restricted fraction catalog

Consider the available fraction set

\[
 \mathscr S=\{0,1\}\cup\{1/l,1-1/l:l\ge2\}
 \cup\{3/8,5/8\}.
\tag{1}
\]

It is not dense in \([0,1]\). In particular it has the two gaps
\((3/8,1/2)\) and \((1/2,5/8)\). Any measurable choice \(q(x)\in\mathscr S\), without averaging its nearby values, obeys

\[
 \|q-x\|_\infty\ge\frac1{16},
 \qquad
 \int_0^1|q(x)-x|\,dx\ge\frac1{128}.
\tag{2}
\]

For the second bound, integrate the distance to the two endpoints of each gap: a gap of length \(g\) contributes \(g^2/4\). Nonuniform placement of stage boundaries does not remove these pointwise or \(L^1\) floors. Weak approximation is possible by rapid switching between catalog values, but that is a mixture construction with a different coarse equation.

In particular, pure values \(q=0,1\) suffice for weak approximation. Their optical forcing vanishes in each constant-color region. The analysis below identifies the coarse correction and interface condition that such a simplification would still require.

## Complete averaged equation for arbitrary color data

Let \(q:[0,1]\to[0,1]\) be real and measurable; for the later interface discussion it is piecewise constant with finitely many jumps. Write

\[
 d(x)=x-q(x),\qquad
 \int_0^1\rho(x)\,dx=1,
 \qquad \mu=\int_0^1d(x)\rho(x)\,dx.
\tag{3}
\]

The two lifted densities are \((1-q)\rho\) and \(q\rho\), at positions \(x\) and \(x-1\). At this stage \(\rho\) is allowed to be complex. The [exact folded force formula](finite-beta-coarse-flux-boundary-injectivity-39.md), which follows from affine integer-lift transport of the complete source, is

\[
 \overline f
 =2\pi H\rho+2\pi i(d-\mu)+E_d\rho,
\tag{4}
\]

\[
 E_d\rho=(h_\delta+v_\delta')*\rho
       +d\,h_\delta'*\rho-h_\delta'*(d\rho).
\tag{5}
\]

Here convolution and the circular Hilbert transform act on the real unit circle, with
\(H e^{2\pi inx}=-i\operatorname{sgn}(n)e^{2\pi inx}\). Formula (5) uses the source-force operator, not the differently differentiated source operator in the flux equation. Its last two terms retain the integer-lift information.

Applying \(H\) to (4) and using \(H^2=-I+P_{\rm mean}\) gives the linear equation

\[
 \boxed{
 \rho=\rho_0+T_d\rho,
 \qquad \rho_0=1+iHd,
 \qquad T_d=\frac1{2\pi}HE_d.
 }
\tag{6}
\]

The [uniform complete-source majorants](finite-beta-affine-pair-normal-form.md) are

\[
 |C_n(\delta)|\le\frac{1.02}{n}\eta^n,
 \qquad |V_n(\delta)|\le\frac{3.3}{n}\eta^n,
 \qquad \eta<1/400.
\tag{7}
\]

Convolution is diagonal in the Fourier basis. Since \(\|d\|_\infty\le1\),

\[
 \begin{aligned}
 \|(h_\delta+v_\delta')*\|_{2\to2}
 &\le\frac{1.02+2\pi(3.3)}{400},\\
 \|h_\delta'*\|_{2\to2}&\le\frac{2\pi(1.02)}{400},\\
 \|T_d\|_{2\to2}
 &\le\frac{1.02/(2\pi)+3.3+2.04}{400}<0.014.
 \end{aligned}
\tag{8}
\]

Thus (6) has a unique mass-one solution in complex \(L^2\), uniformly over all such \(q\), every finite number of interfaces, and the original regulator family. Its norm is bounded by
\(\sqrt{1+\|d-\int d\|_2^2}/(1-0.014)\).

Equation (6) initially says that (4) is a constant. That constant is zero. Indeed, the bilinear pairing of (4) with \(\rho\) vanishes exactly: \(H\) is skew, \(h+v'\) is odd, \(h'\) is even, and
\(\int\rho(d-\mu)=0\). The two commutator terms in (5) cancel under the same pairing. Since \(\int\rho=1\), a constant force must therefore vanish. Consequently

\[
 \boxed{\overline f=0}
\tag{9}
\]

for the complex density constructed in (6). This argument keeps the scalar mean equation rather than discarding it after projection.

In the bare case \(h=v=0\), the formula is exact and explicit:

\[
 \rho_0=1+iH(x-q),\qquad
 \operatorname{Re}\rho_0=1,
 \qquad
 \mu_0=\int_0^1(x-q(x))\,dx.
\tag{10}
\]

The last identity uses \(\int dHd=0\). A common translation can remove \(\mu\) in the complete problem; it does not change any band mass or the filling-period issue below.

## Mean-matched pure mixture

Let \(h=1/M\), \(I_p=[ph,(p+1)h]\), and \(x_p=(p+1/2)h\). Choose any pure-color pattern \(q_h\in\{0,1\}\) satisfying

\[
 \int_{I_p}q_h(x)\,dx=h x_p
 \quad\text{for every }p.
\tag{11}
\]

One interval of color one per block already suffices. Put \(d_h=x-q_h\). Then

\[
 \int_{I_p}d_h=0,\qquad
 \|d_h\|_\infty\le1,\qquad
 \left\|\int_0^x d_h(s)ds\right\|_\infty\le h.
\tag{12}
\]

In the Fourier convention \(d_n=\int d_h(x)e^{-2\pi inx}dx\), block cancellation gives

\[
 d_0=0,\qquad |d_n|\le C\min(1,|n|h).
\tag{13}
\]

For example, subtract the exponential's value at each block center before estimating its integral. This bound is independent of the location of the color-one subinterval within its block.

At the flat folded density \(\rho=1\), the complete force is

\[
 \overline f_h^{\rm flat}=2\pi i d_h-h_\delta'*d_h.
\tag{14}
\]

The second term is \(O(h)\) uniformly by (7) and (13). On the other hand,

\[
 \int_0^1d_h^2\,dx=\frac16+O(h).
\tag{15}
\]

To see (15), use \(q_h^2=q_h\), \(\int q_h=1/2\), and
\(\int xq_h=\sum_p x_p\int_{I_p}q_h+O(h)=1/3+O(h)\). Therefore

\[
 \boxed{\|\overline f_h^{\rm flat}\|_2\longrightarrow\frac{2\pi}{\sqrt6}.}
\tag{16}
\]

Weakly correct color counts do not make the coarse force small. Increasing the particle rank at a fixed pattern does not remove (16). The optical cancellation within a known cell, or the absence of an optical channel within a pure band, does not cancel this mean force.

## Small complete-source correction

The complex-density solve has a stronger estimate than the uniform contraction bound alone. Let \(\rho_{0,h}=1+iHd_h\). Then

\[
 \boxed{\|\rho_h-\rho_{0,h}\|_2\le Ch,}
\tag{17}
\]

uniformly in the original regulator. The only potentially delicate term is the smoothing of \(d_h\rho_{0,h}\); taking absolute values before the Hilbert cancellation would lose the factor \(h\).

For \(n>0\), the Fourier identity is

\[
 (d_hHd_h)_n=-i\sum_{m=1}^{n-1}d_m d_{n-m},
\tag{18}
\]

with the reversed sign for negative \(n\), and zero mean. Indeed, symmetrizing its convolution coefficient gives
\(-\tfrac i2\sum_m[\operatorname{sgn}(m)+\operatorname{sgn}(n-m)]d_m d_{n-m}\); the high-frequency opposite-sign terms cancel exactly. Equations (13) and (18) imply

\[
 |(d_h\rho_{0,h})_n|
 \le C|n|h+C|n|^3h^2,
 \qquad (d_h\rho_{0,h})_0=0.
\tag{19}
\]

The complete exponentially decreasing source multipliers now give

\[
 \|(h+v')*\rho_{0,h}\|_\infty
 +\|h'*\rho_{0,h}\|_\infty
 +\|h'*(d_h\rho_{0,h})\|_\infty\le Ch.
\tag{20}
\]

Multiplication by \(d_h\) costs at most one. Thus \(\|T_{d_h}\rho_{0,h}\|_2\le Ch\), and the resolvent bound in (8) proves (17). No source frequency was removed; low source moments are small because of (13) and the exact cancellation (18).

The trace satisfies \(\mu_h=O(h)\), since its bare value is zero and (17) controls \(\int d_h(\rho_h-\rho_{0,h})\). Furthermore

\[
 \boxed{\|\rho_h-1\|_2\longrightarrow\frac1{\sqrt6}.}
\tag{21}
\]

Thus this is not a perturbation with vanishing density change. Nevertheless \(\rho_h\rightharpoonup1\) and \(q_h\rho_h\rightharpoonup x\) weakly in \(L^2\). For the second assertion use \(q_h\rho_h=x\rho_h-d_h\rho_h\), (19), the uniform \(L^2\) bound on \(d_h\rho_h\), and (17). The resulting complex two-lift laws converge weakly to the triangle. Positivity at the finite stages has not yet been obtained.

## Cumulative size

Let

\[
 X_h(x)=\int_0^x\rho_h(s)ds.
\tag{22}
\]

For \(D_h(x)=\int_0^xd_h(s)ds\), (12) gives a periodic Lipschitz function with \(\|D_h\|_\infty\le h\) and Lipschitz constant at most one. Split its Hilbert integral at distance \(h\). The local difference quotient costs \(O(h)\); the remaining kernel costs
\(O(h\int_h^{1/2}ds/s)\). Since integration commutes with \(H\) up to its additive constant,

\[
 \left\|\int_0^xHd_h(s)ds\right\|_\infty
 \le Ch\log(e/h).
\tag{23}
\]

Equation (17) bounds the primitive of the complete-source correction by \(Ch\). Consequently

\[
 \boxed{\|X_h-x\|_\infty\le Ch\log(e/h).}
\tag{24}
\]

Equation (24) is a bound on the complex cumulative function on the real reference circle. It becomes a small geometric displacement only after one proves an admissible inverse contour with positive mass through every prescribed interface. Equation (21) explains why a small-strain perturbation theorem cannot simply supply that missing step.

## Fixed-interface filling condition

Suppose \(q\) is constant on a band \((a,b)\). Its density has an analytic continuation on that band, with integrable endpoint logarithms. A contour deformation between the same endpoints, on the prescribed continuation without a new winding, preserves

\[
 m_{a,b}=\int_a^b\rho(z)\,dz.
\tag{25}
\]

A positive cumulative parametrization of that band requires \(m_{a,b}\) to be real and positive. Equivalently, every interface value of a common cumulative function must be real. An overall trace translation changes neither condition.

This requirement is not implied by \(\operatorname{Re}\rho>0\) on the real reference interval. Consider the bare, exactly mean-matched pattern

\[
 q=\mathbf1_{(0,1/8)}+\mathbf1_{(1/2,7/8)}.
\tag{26}
\]

Its means on \((0,1/2)\) and \((1/2,1)\) are respectively \(1/4\) and \(3/4\), exactly their midpoint targets. It satisfies (11) with \(M=2\), and \(\rho_0=1+iH(x-q)\) has real part one everywhere away from the logarithmic endpoints.

For \(I=(0,1/8)\) and \(J=(1/2,7/8)\), skewness gives
\(\int_IH\mathbf1_I=0\). On \(I\),

\[
 Hx=-\frac1\pi\log(2\sin\pi x),
 \qquad
 H\mathbf1_J=\frac1\pi
 \log\frac{\cos\pi x}{\sin\pi(x+1/8)}.
\tag{27}
\]

Therefore its first band mass is exactly

\[
 \boxed{
 \int_0^{1/8}\rho_0(x)dx
 =\frac18-\frac i\pi\int_0^{1/8}
 \log\frac{\sin(2\pi x)}{\sin\pi(x+1/8)}\,dx,
 \qquad
 \operatorname{Im}\int_0^{1/8}\rho_0(x)dx>0.
 }
\tag{28}
\]

The strict sign is elementary: \(0<2x<x+1/8<1/4\) on this interval, where sine is strictly increasing. Thus no positive-mass arc on that continuation can join those two fixed real interfaces while preserving the exact straightened density. The example disproves an automatic contour-conversion argument. It does not rule out a solution with moved complex interfaces, a different filling prescription, or a separately solved global free-boundary problem.

## Periodic binary cancellation

There is a useful local exception. Discard the slow \(x\)-variation and consider a periodic two-state cell with

\[
 d=\Delta(\alpha-\mathbf1_{(0,\alpha)}),
 \qquad0<\alpha<1,\quad0\le\Delta\le1.
\tag{29}
\]

Its bare solution is

\[
 \rho=1-\frac{i\Delta}{\pi}
 \log\left|\frac{\sin\pi x}{\sin\pi(x-\alpha)}\right|.
\tag{30}
\]

Reflection within each band makes the logarithm odd there. Hence

\[
 \int_0^\alpha\rho=\alpha,
 \qquad \int_\alpha^1\rho=1-\alpha.
\tag{31}
\]

Both local filling conditions are exactly real. On the first band, the primitive has positive imaginary part on the real interior, suggesting an inverse arc below it; the second band has the opposite sign. On the lower half-plane choose

\[
 L_-(z)=\log\frac{\sin\pi z}{\sin\pi(\alpha-z)},
 \qquad -\pi<\operatorname{Im}L_-<0.
\tag{32}
\]

The sine ratio has negative imaginary part there. Consequently

\[
 \operatorname{Re}\left(1-\frac{i\Delta}{\pi}L_-(z)\right)
 \ge1-\Delta.
\tag{33}
\]

For \(\Delta<1\), (33) supplies a strict univalence estimate for its primitive on a convex lower domain; the reflected upper statement applies to the other band. At \(\Delta=1\) the uniform lower bound degenerates. Even where a local inverse arc is constructed, (31) is an exactly periodic identity: slowly changing the duty fraction, restoring the \(x\)-term, and coupling all cells destroys its automatic band-by-band cancellation. Equation (28) gives a concrete manifestation of that loss.

The available result is therefore a complete linear solve for complex coarse density, a vanishing cumulative discrepancy, and a precise remaining filling-period condition. Replacing the growing Bloch catalog by known-cell mixtures would require a positive global contour solving that condition, followed by its own native inverse and particle assembly. The present argument identifies this alternative route and its additional equations; it does not remove the existing exact-path Bloch hypothesis by itself.
