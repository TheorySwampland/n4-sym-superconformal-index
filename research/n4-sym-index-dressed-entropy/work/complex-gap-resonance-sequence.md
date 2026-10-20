# An accumulating sequence of imaginary-gap resonances

The first-resonance theorem in [complex-gap-fredholm.md](complex-gap-fredholm.md) extends to the entire high-mode spectrum. A positive Laplace representation makes the high-mode operator strictly increasing in the quadratic-form sense. Its negative directions near matter touching can be placed in arbitrarily many disjoint logarithmic endpoint collars. Consequently there are infinitely many resonances on the straight imaginary-gap family, accumulating at \(h=1\). Positivity of the [finite-arc moment invariant](complex-gap-moment-rh.md) proves that every one is simple and coupled to the fixed mass source.

Thus every resonance is a genuine pole of the mass-normalized solution and of its intercept, not just of an unforced operator. The complementary [upper-kernel reality theorem](complex-gap-modular-invariant.md#upper-kernel-reality) excludes soft zeros on every regular imaginary branch before \(h=1\). Complex endpoints away from this axis remain outside that exclusion.

## Positive integral representation

As before, put

$$
G(s)=-\frac1{2\pi^2s^2}+g(s),
\qquad
g_0=g(0)=\frac1{24}-\frac1{16\pi^2}.
$$

The paired double-pole expansion gives

$$
g(iu)=g_0+
\sum_{m\geq1}\frac{m^2+2}{4\pi^2}
\left[
\frac1{(2m-u)^2}+\frac1{(2m+u)^2}-\frac1{2m^2}
\right].
$$

Using the elementary Laplace integral for each inverse square,

$$
\boxed{
g(iu)=g_0+\int_0^\infty
\mu(t)\,[\cosh(tu)-1]\,dt,\qquad |u|<2,}
$$

where

$$
\mu(t)=\frac{t}{2\pi^2}
\sum_{m\geq1}(m^2+2)e^{-2mt}>0.
$$

The subtraction makes the integral finite at zero. For real \(u\), its convergence at infinity is exactly the first-pole condition \(|u|<2\).

Let \(u(x)\) be real, even, supported on \([-1,1]\), and have zero integral. Define

$$
C_u(r)=\int_{-1}^{1}u(x)\cosh(rx)\,dx.
$$

Evenness removes the hyperbolic-sine transform, and zero mass removes the subtraction. After \(r=ht\),

$$
\boxed{
h^2\int_{-1}^{1}\!\int_{-1}^{1}
u(x)g(ih(x-y))u(y)\,dx\,dy
=\int_0^\infty \nu_h(r)C_u(r)^2\,dr,}
$$

with

$$
\nu_h(r)=\frac{r}{2\pi^2}
\sum_{m\geq1}(m^2+2)e^{-2mr/h}.
$$

For every \(r>0\), \(\partial_h\nu_h(r)>0\). If \(u\ne0\) is even, its entire cosine-hyperbolic transform cannot vanish identically. Therefore the right-hand side is strictly increasing with \(h\) for every nonzero \(u\) in the zero-mass even space.

## Monotone high-mode spectrum

Retain the Chebyshev matrix and diagonal operator

$$
\mathsf M_{nm}(ih)=\frac2\pi
\int\!\!\int
\sqrt{1-x^2}\sqrt{1-y^2}\,
U_n(x)g(ih(x-y))U_m(y)\,dx\,dy,
\qquad D_{nn}=n+1.
$$

Restrict to \(n,m=2,4,\ldots\), and write

$$
\mathcal T_h=
2\pi h^2D^{-1/2}\mathsf M_{\rm high,high}(ih)D^{-1/2}.
$$

The integral representation proves that \(\mathcal T_h\) is positive and that

$$
\langle v,(\mathcal T_{h_2}-\mathcal T_{h_1})v\rangle>0
\quad
(v\ne0,\ 0<h_1<h_2<1).
$$

It is compact for every \(h<1\), since the regular kernel is analytic on the closed integration square. Its ordered positive eigenvalues

$$
\lambda_1(h)\geq\lambda_2(h)\geq\cdots>0
$$

are continuous and strictly increasing with \(h\), and tend to zero as \(h\downarrow0\). Strict increase follows from the min–max principle applied on the finite-dimensional eigenspaces: the positive difference form has a positive minimum on their unit spheres. Degeneracies of higher eigenvalues are not excluded.

This is stronger than the entrywise positivity used for the first Perron resonance. The latter alone would not have implied monotonicity of every spectral branch.

## Arbitrarily many negative collar directions

Use the quadratic form

$$
\mathcal Q_h[u]=
-\operatorname{FP}\int\!\!\int
\frac{u(x)u(y)}{(x-y)^2}\,dx\,dy
-2\pi^2h^2\int\!\!\int
u(x)g(ih(x-y))u(y)\,dx\,dy.
$$

On the even zero-mass space it is equivalent, up to the positive Chebyshev energy normalization, to \(I-\mathcal T_h\).

Near \(h=1\), put identical profiles at the two endpoints, with inward coordinate \(r=1-|x|\). The singular part of the contact form is

$$
2\left[
-\operatorname{FP}\int_0^\infty\!\int_0^\infty
\frac{u(r)u(t)}{(r-t)^2}\,dr\,dt
-\frac32\int_0^\infty\!\int_0^\infty
\frac{u(r)u(t)}{(r+t)^2}\,dr\,dt
\right].
$$

The omitted kernel is bounded on sufficiently small endpoint collars. It contributes terms bounded by their products of ordinary \(L^1\) masses.

Pass to \(r=e^{-x}\) and \(u(r)=f(x)\). The two transformed kernels are

$$
\frac{dr\,dt}{(r-t)^2}
=\frac{dx\,dy}{4\sinh^2((x-y)/2)},
\qquad
\frac{dr\,dt}{(r+t)^2}
=\frac{dx\,dy}{4\cosh^2((x-y)/2)}.
$$

The diagonal equality uses the corresponding finite-part prescription. The contact form becomes translation invariant in the logarithmic coordinate. Its Fourier multiplier, including one endpoint and its opposing interaction, is

$$
m(k)=\pi k
\frac{\cosh(\pi k)-3/2}{\sinh(\pi k)},
\qquad
m(0)=-\frac12.
$$

For instance, this follows directly from the Mellin transforms

$$
-\operatorname{FP}\int_0^\infty
\frac{t^p}{(r-t)^2}\,dt
=\pi p\cot(\pi p)\,r^{p-1},
\qquad
\int_0^\infty\frac{t^p}{(r+t)^2}\,dt
=\frac{\pi p}{\sin(\pi p)}\,r^{p-1},
$$

continued to \(p=ik\).

A smooth logarithmic plateau of length \(L\), with transitions of fixed logarithmic width, therefore has contact energy

$$
-L+O(1)
$$

after including both endpoints. This is the earlier one-collar negative direction in translation-invariant form.

Now take any prescribed number \(K\) of such plateaux. Separate their logarithmic supports by a fixed large distance and translate all of them sufficiently far toward the endpoint. The off-diagonal hyperbolic kernels decay exponentially with logarithmic separation. Choose the common plateau length large enough for its negative diagonal term to dominate its bounded edge correction, and then choose the separation large enough that the sum of all off-diagonal terms is smaller than half that negative diagonal bound. The resulting \(K\)-dimensional contact quadratic form is negative definite.

The bounded remainder of the exact kernel is controlled by the ordinary collar masses, which decrease geometrically as the logarithmic plateaux move toward the endpoint. Its operator norm on this trial space can therefore be made arbitrarily small, uniformly in \(K\). To impose zero mass, subtract from each trial function a fixed smooth even bulk bump multiplied by that trial function's mass. The added self-interaction and cross-interaction are again bounded by products of those geometrically decreasing masses. They preserve negative definiteness.

For each finite \(K\), the resulting trial functions have support a positive distance from the endpoint. Their exact quadratic forms are continuous as \(h\uparrow1\). Consequently,

$$
\text{for every }K,\quad
\mathcal Q_h\text{ has at least }K\text{ negative directions
for some }h<1.
$$

Equivalently, \(\lambda_K(h)>1\) for some \(h<1\).

## Accumulating resonance sequence

Each ordered eigenvalue therefore crosses one exactly once. The moment-invariant argument below additionally excludes multiple crossings. There is a strictly ordered sequence

$$
0<h_1<h_2<\cdots<1,
\qquad
\lambda_j(h_j)=1,
\qquad
\boxed{h_j\longrightarrow1.}
$$

The accumulation point follows from compactness: at any fixed \(h<1\), only finitely many eigenvalues can exceed one. The first member is the previously established Perron resonance, whose exploratory numerical location is \(h_1\approx0.999976377968\).

The multiplier also identifies the negative logarithmic frequency band exactly:

$$
|k|<\frac1\pi\operatorname{arcosh}\frac32.
$$

This is the same imaginary exponent parameter as in the touching endpoint indicial equation. It explains why logarithmic endpoint coordinates are appropriate for further calculation. No asymptotic spacing law for \(1-h_j\) is proved here.

## Source coupling and the intercept

The mass-normalized equation has the symmetric form

$$
(I-\mathcal T_h)x=\beta_h,
\qquad
(\beta_h)_n=
2\pi h^2(D^{-1/2})_{nn}\mathsf M_{n0}(ih).
$$

The moment-invariant argument supplies the missing global fact: there is no nonzero regular even imaginary-gap solution with both zero mass and zero intercept. A high-mode kernel vector orthogonal to \(\beta_h\) would be exactly such a solution. Hence the source has nonzero coupling to every kernel vector. A kernel of dimension greater than one would contain a source-orthogonal combination, so each kernel is one-dimensional. The full proof, including the intercept normalization, is in [complex-gap-moment-rh.md](complex-gap-moment-rh.md).

For a simple crossing with normalized eigenvector \(\phi_j\), let

$$
\kappa_j=\langle\phi_j,\beta_{h_j}\rangle.
$$

We now know \(\kappa_j\ne0\) at every crossing. The Schur complement for the intercept gives

$$
B(ih)=
\frac{16\,\kappa_j^2}
{\pi^3h_j^2\lambda_j'(h_j)}
\frac1{h_j-h}+O(1).
$$

The pole coefficient is positive. Every higher resonance therefore has the same upward divergence from the left and downward divergence from the right as the first one.

The exact shape identity remains

$$
\frac{d}{dh}B(ih)
=\frac{32}{\pi^3h^3}\mathcal S(ih)^2.
$$

On each regular interval the analytic function \(B(ih)\) is strictly increasing: its nonnegative derivative cannot vanish identically, because of the neighboring pole. It runs from \(-\infty\) to \(+\infty\) between consecutive poles. On the first interval the small-\(h\) behavior \(B(ih)\sim-16/(\pi^3h^2)\) supplies the left limit. Consequently exactly one zero of \(B\) lies in each interval

$$
(0,h_1),\quad(h_1,h_2),\quad(h_2,h_3),\ldots.
$$

Thus zero-intercept solutions themselves form an interlacing infinite sequence.

The separate [upper-kernel reality theorem](complex-gap-modular-invariant.md#upper-kernel-reality) gives the strict bound

$$
\mathcal S(ih)^2\geq
\frac{\pi h^3}{32}\tan\frac{\pi h}{2}>0
$$

at every regular \(0<h<1\), including after any of the resonances. Hence none of these zero-intercept solutions is soft. The endpoint function has a simple pole at every \(h_j\), as also follows from the shape identity and the nonzero simple pole of \(B\). Starting from \(\mathcal S>0\) on \((0,h_1)\), its real sign alternates across the successive poles:

$$
\operatorname{sgn}\mathcal S(ih)=(-1)^j
\quad(h_j<h<h_{j+1}),\qquad h_0=0.
$$

## Scope

The straight imaginary continuation encounters an accumulating sequence of genuine simple poles as it approaches the first matter pole, and every regular interval retains a hard endpoint. A complex path can avoid individual poles, and these results do not decide which continuation an actual full saddle selects. They also do not give the endpoint contour, outer matching beyond the reduced intercept, integration-cycle participation, or the microcanonical signed-coefficient bound needed to resolve the research question.
