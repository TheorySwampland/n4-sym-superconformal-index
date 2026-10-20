# Full-kernel gap equation and a pre-collision resonance

This note concerns the scalar boundary-layer problem derived conditionally in [complex-layer-symbol.md](complex-layer-symbol.md). It does not construct a contributing saddle of the finite-fugacity index. Within that reduced problem, it gives an exact finite-gap Fredholm formulation, a shape derivative retaining the outer intercept, and a qualitative theorem: the straight imaginary-gap family encounters a simple Fredholm resonance strictly before its endpoints touch the matter pole. No regular soft endpoint exists on the branch preceding this resonance.

The numerical implementation [complex_gap_fredholm.py](complex_gap_fredholm.py) evaluates this finite-gap equation with the full inverse kernel. Its Chebyshev discretization is not the finite Fourier moment cutoff whose convergence fails on the previously observed complex one-cut branch.

## Gap equation

Retain the Fourier normalization and even inverse kernel of the preceding record:

$$
G(s)=\frac{s^2-8}{64}\operatorname{csch}^2\frac{\pi s}{2}
-\frac{s}{16\pi}\coth\frac{\pi s}{2}.
$$

Separate the diagonal finite part,

$$
G(s)=-\frac{1}{2\pi^2s^2}+g(s),
\qquad
g(0)=\frac1{24}-\frac1{16\pi^2}.
$$

For the straight gap \(\Gamma_a=a[-1,1]\), let \(W\) be the potential supported on the gap and impose

$$
\operatorname{FP}\int_{\Gamma_a}G(s-t)W(t)\,dt=-B
\quad(s\in\Gamma_a),
\qquad
\int_{\Gamma_a}W(t)\,dt=M=-\frac{16}{\pi}.
$$

The exterior density is \(v=G*W+B\). The matching slope fixes \(M\), while \(B\) remains the outer intercept; it is not set to zero.

Use the second-kind Chebyshev expansion

$$
W(ax)=\sqrt{1-x^2}\sum_{\substack{n\geq0\\n\ {\rm even}}}c_nU_n(x).
$$

The finite-part identity

$$
\operatorname{FP}\int_{-1}^{1}
\frac{\sqrt{1-y^2}\,U_n(y)}{(x-y)^2}\,dy
=-\pi(n+1)U_n(x)
$$

gives the exact equations

$$
\frac{n+1}{2\pi a}c_n
+a\sum_{m\ {\rm even}}\mathsf M_{nm}(a)c_m
=-B\,\delta_{n0},
$$

where

$$
\mathsf M_{nm}(a)=\frac2\pi
\int_{-1}^{1}\!\int_{-1}^{1}
\sqrt{1-x^2}\sqrt{1-y^2}\,
U_n(x)g(a(x-y))U_m(y)\,dx\,dy.
$$

Orthogonality fixes the zeroth coefficient exactly:

$$
c_0=\frac{2M}{\pi a}=-\frac{32}{\pi^2a}.
$$

Write \(d_n=c_n/c_0\), so \(d_0=1\). The equations with \(n\geq2\) determine \(d_n\); the \(n=0\) equation subsequently gives

$$
B(a)=\frac{16}{\pi^3a^2}
+\frac{32}{\pi^2}\sum_{m\ {\rm even}}\mathsf M_{0m}(a)d_m.
$$

For \(|\operatorname{Im}a|<1\), \(g(a(x-y))\) is analytic on the square. Consequently its Chebyshev matrix defines a compact smoothing perturbation of the diagonal operator \(n+1\). The normalized system is an analytic Fredholm problem away from its discrete resonances.

## Endpoint condition

Define

$$
\mathcal S(a)=\sum_{n\ {\rm even}}(n+1)d_n.
$$

When this series converges, the right endpoint has

$$
W(s)=A(a)\sqrt{a-s}+O((a-s)^{3/2}),
\qquad
A(a)=\frac{2\sqrt2\,M}{\pi a^{3/2}}\mathcal S(a),
$$

with the square root obtained by continuation from \(a>0\). At the left endpoint, evenness gives the same coefficient in the reflected coordinate.

For \(s=a+u\), \(u>0\), the diagonal singularity of \(G\) produces

$$
v(a+u)=-\frac{A(a)}{4\pi\sqrt u}+O(1).
$$

Indeed,

$$
-\frac{1}{2\pi^2}\int_0^\infty
\frac{A(a)\sqrt r}{(u+r)^2}\,dr
=-\frac{A(a)}{4\pi\sqrt u}.
$$

Thus \(\mathcal S(a)=0\) is a necessary soft-endpoint condition. If the regular Chebyshev factor has a simple zero there, \(W\) starts at power \(3/2\), and the exterior density has the usual square-root rather than inverse-square-root behavior. Fixing \(B=0\) is a different condition and does not impose this endpoint regularity.

## Positive matrix on an imaginary gap

Set \(a=ih\), \(0<h<1\). The regular kernel has the convergent expansion

$$
g(iu)=g(0)+
\sum_{k\geq1}
\frac{2k+1}{2^{2k+3}\pi^2}
\bigl[\zeta(2k)+2\zeta(2k+2)\bigr]u^{2k},
\qquad |u|<2.
$$

Every coefficient is positive. One derivation uses the double poles of \(G\) at \(2im\): their coefficients are

$$
G(s)=-\frac{m^2+2}{4\pi^2(s-2im)^2}+O(1),
\qquad m\ne0,
$$

and the simple-pole terms cancel. Pairing the poles at \(2im\) and \(-2im\), subtracting their constant terms, and expanding gives the displayed zeta series. Its first coefficients are

$$
g(iu)=
\frac1{24}-\frac1{16\pi^2}
+\left(\frac1{64}+\frac{\pi^2}{480}\right)u^2
+\left(\frac{\pi^2}{2304}+\frac{\pi^4}{12096}\right)u^4+\cdots.
$$

For even indices, \(\mathsf M_{nm}(ih)\) is strictly positive. To see this, expand every \((x-y)^{2k}\). Only its terms with even powers of both variables survive the two even Chebyshev projections, so their binomial coefficients are positive. Moreover,

$$
\int_{-1}^{1}\sqrt{1-x^2}\,U_{2r}(x)x^{2l}\,dx
=\frac{\pi}{2^{2l+1}}
\left[
\binom{2l}{l-r}-\binom{2l}{l-r-1}
\right]\geq0,
$$

where a binomial coefficient outside its range is zero. Terms with sufficiently large \(k\) make each matrix entry strictly positive.

On the high-mode space \(n=2,4,\ldots\), put \(D_{nn}=n+1\). The normalized equation becomes

$$
(I-T_h)d_{\rm high}=b_h,
$$

with

$$
T_h=2\pi h^2D^{-1}\mathsf M_{\rm high,high}(ih),
\qquad
(b_h)_n=\frac{2\pi h^2}{n+1}\mathsf M_{n0}(ih)>0.
$$

On the coefficient energy space \(\sum_{n\geq2}(n+1)|d_n|^2<\infty\), conjugation by \(D^{1/2}\) gives the compact symmetric operator on ordinary \(\ell^2\)

$$
\mathcal T_h
=2\pi h^2D^{-1/2}\mathsf M_{\rm high,high}(ih)D^{-1/2}.
$$

All its matrix entries are strictly positive and strictly increase with \(h\). Its Perron eigenvalue \(\lambda(h)\) is therefore simple, continuous, and strictly increasing for \(h>0\), and tends to zero as \(h\downarrow0\). At any fixed \(h>0\), analytic perturbation and a positive normalized Perron eigenvector \(\phi_h\) give \(\lambda'(h)=\phi_h^{\mathsf T}\mathcal T_h'\phi_h>0\).

## Resonance before touching

The key fact is that \(\lambda(h)>1\) for some \(h<1\). This follows from an endpoint-collar variational argument and does not require a numerical pole location.

For a smooth real even function \(u\), extended by zero outside \([-1,1]\), define

$$
\mathcal Q_h[u]=
-\operatorname{FP}\int_{-1}^{1}\!\int_{-1}^{1}
\frac{u(x)u(y)}{(x-y)^2}\,dx\,dy
-2\pi^2h^2
\int_{-1}^{1}\!\int_{-1}^{1}
u(x)g(ih(x-y))u(y)\,dx\,dy.
$$

If \(u=\sqrt{1-x^2}\sum d_nU_n(x)\), this is

$$
\mathcal Q_h[u]=\frac{\pi^2}{2}
d^{\mathsf T}\bigl[D-2\pi h^2\mathsf M(ih)\bigr]d.
$$

The condition \(\int u=0\) is exactly \(d_0=0\).

Choose a fixed small \(L>0\), and let \(u_\epsilon\) have equal collars at the two endpoints. In the collar coordinate \(r=1-|x|\), take it to be one for \(2\epsilon<r<L/2\), zero for \(r<\epsilon\) or \(r>L\), and smoothly interpolate at scales \(\epsilon\) and \(L\).

The diagonal finite-part term contributes

$$
2\log(L/\epsilon)+O(1).
$$

For example, on a single endpoint half-line its quadratic form is

$$
\int_0^\infty \frac{u(r)^2}{r}\,dr
+\frac12\int_0^\infty\!\int_0^\infty
\frac{(u(r)-u(t))^2}{(r-t)^2}\,dr\,dt.
$$

The first term is \(\log(L/\epsilon)+O(1)\); the two smooth scale cutoffs make the second term \(O(1)\). Interactions between the two collars through the diagonal kernel are bounded.

At \(h=1\), the opposing collars instead see the first matter singularity:

$$
g(i(2-r-t))
=\frac{3}{4\pi^2(r+t)^2}+O(1).
$$

Their contribution to the second term of \(\mathcal Q_1\), including both orders of the pair, is

$$
-3\int\!\!\int
\frac{u_\epsilon(r)u_\epsilon(t)}{(r+t)^2}\,dr\,dt
=-3\log(L/\epsilon)+O(1).
$$

The last estimate follows either by scaling the smooth cutoffs or directly from

$$
\int_\epsilon^L\!\int_\epsilon^L\frac{dr\,dt}{(r+t)^2}
=\log(L/\epsilon)-\log4+o(1).
$$

Hence

$$
\mathcal Q_1[u_\epsilon]
=-\log(L/\epsilon)+O(1).
$$

Subtract a fixed smooth even bulk function times a bounded coefficient to enforce \(\int u_\epsilon=0\). Its self-interaction and its interaction with the endpoint collars are \(O(1)\), so the negative logarithm remains. For sufficiently small fixed \(\epsilon\), the resulting test function has negative quadratic form. Its support stays away from the actual pole, so continuity gives negative \(\mathcal Q_h\) for some \(h<1\).

Therefore the high-mode Perron eigenvalue crosses one at a unique first value

$$
0<h_*<1,\qquad \lambda(h_*)=1.
$$

Before this crossing, the positive Neumann series gives

$$
d_n(h)>0\quad(n\geq2),\qquad
\boxed{\mathcal S(ih)>1\quad(0<h<h_*).}
$$

In particular no member of this branch has a soft endpoint. At \(h_*\), the strictly positive source \(b_h\) has nonzero projection on the Perron eigenvector. The Fredholm compatibility condition fails: a solution with the fixed nonzero mass does not exist at the resonance. The normalized solution, its endpoint coefficient, and its intercept have simple poles; from below,

$$
\mathcal S(ih)\longrightarrow+\infty,
\qquad B(ih)\longrightarrow+\infty.
$$

The analyticity of \(g\) at the strictly subcritical value \(h_*\) gives exponential decay of the relevant Chebyshev eigenvector, so the endpoint functional is finite on that eigenvector and its positive pole coefficient cannot vanish.

This is a theorem about the stated straight-gap reduced equation. It neither excludes complex gaps with nonzero real part nor excludes branches reached by analytic continuation around the pole. It also does not determine later soft zeros or the correct occupied contour.

## Shape derivative with the intercept retained

There is an exact identity, away from Fredholm resonances,

$$
\boxed{
B'(a)=\frac{2M}{\pi^2a^3}\mathcal S(a)^2
=-\frac{32}{\pi^3a^3}\mathcal S(a)^2.}
$$

An elementary proof starts with real \(a>0\), where the two intervals are nested. Write \(W_a\) for the mass-normalized solution and \(v_a=G*W_a+B(a)\). The symmetry of \(G\), and the constant value of \(G*W_a\) on each empty gap, give

$$
M\,[B(a+\delta)-B(a)]
=-\int_{\Gamma_{a+\delta}\setminus\Gamma_a}
W_{a+\delta}(s)v_a(s)\,ds.
$$

On the new right strip \(s=a+u\), \(0<u<\delta\),

$$
W_{a+\delta}(a+u)
=A(a)\sqrt{\delta-u}+o(\sqrt\delta),
\qquad
v_a(a+u)
=-\frac{A(a)}{4\pi\sqrt u}+O(1).
$$

Thus that strip contributes

$$
-\frac{A(a)^2}{4\pi}
\int_0^\delta\sqrt{\frac{\delta-u}{u}}\,du
+o(\delta)
=-\frac{A(a)^2}{8}\delta+o(\delta).
$$

The reflected strip has the same contribution. It follows that

$$
M B'(a)=\frac{A(a)^2}{4}.
$$

Substituting the expression for \(A\) proves the identity. The regular part of \(G\) contributes only the displayed lower-order strip error. Analytic continuation then extends the identity to the straight complex-gap Fredholm branch.

In particular, along the imaginary gap, \(B(ih)\) and \(\mathcal S(ih)\) are real, and

$$
\boxed{
\frac{d}{dh}B(ih)
=\frac{32}{\pi^3h^3}\mathcal S(ih)^2\geq0.}
$$

The intercept is increasing on every regular real-\(h\) branch. A soft zero, if one occurs after the first resonance, is a stationary point of this intercept, not necessarily an extremum: a simple zero of \(\mathcal S\) produces a cubic stationary inflection of \(B\). Consequently monotonicity alone does not exclude later soft solutions.

## Numerical illustration and limitation

The retained [regular-gap diagnostic](complex_gap_fredholm_regular.json) and [resonance diagnostic](complex_gap_fredholm_pole.json) were produced during the same investigation. They place the first Perron resonance near

$$
h_*\approx0.999976377968.
$$

This location is numerical, not a certified enclosure. The analytic argument above proves its existence strictly below one without relying on those digits.

The regular diagnostic also finds \(B(ih)=0\) near \(h=0.996126102789\), where \(\mathcal S(ih)\approx3.99346886\). This explicitly illustrates why zero intercept is not the soft-endpoint equation.

The result narrows the full-kernel continuation problem: a straightforward imaginary straight-gap continuation reaches a genuine finite-gap resonance before matter touching, while the candidate touching endpoint also has the nonalgebraic local structure discussed in [complex-gap-monodromy.md](complex-gap-monodromy.md). Neither observation proves that the original finite-\(\beta\) saddle is absent, unstable, or contributing. The requested universal four-charge coefficient formula still requires full saddle and contour control, competing contributions, and local signed-coefficient asymptotics.
