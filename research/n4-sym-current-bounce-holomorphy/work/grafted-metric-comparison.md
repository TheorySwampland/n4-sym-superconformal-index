# Metric comparison for the grafted string vertex

The complete punctured hyperbolic metric of a grafted string surface is uniformly comparable to the original bordered hyperbolic metric on its compact core, with constants independent of the number of punctures. An explicit curvature barrier proves this. Integrable holomorphic quadratic differentials then have equivalent norms on the complete punctured surface and on their restrictions to the bordered core.

This supplies a uniform norm comparison relevant to boundary traces. There is also a simpler integrated-measure consequence: because fixed-length grafting is a homeomorphism onto punctured moduli, a positive integrand uniformly bounded on the elementary vertex can be integrated over its punctured image and bounded by the total punctured WP volume. This yields an \(n!A^n\) bound for free matter times the canonical scalar antighost factor without a grafting-Jacobian estimate. It still does not identify those separate normalizations with the complete off-shell Type-II top-form.

## Surface and fixed collar

Let \(S_{0,n}(L)\), \(n\geq3\), be a compact hyperbolic sphere with \(n\) geodesic boundary components of the same fixed length \(L>0\). Attach a flat semi-infinite cylinder of circumference \(L\) to each boundary. The resulting punctured Riemann surface is the grafted surface used in the hyperbolic vertex construction; see [Costello–Zwiebach, section 3](https://arxiv.org/html/1909.00033#S3).

Write \(g_0\) for its grafted metric and \(g_*\) for the complete curvature-minus-one metric in its conformal class. The grafted metric is \(C^1\), piecewise smooth, and has curvature \(-1\) on the core and zero on the flat cylinders. There is no curvature delta function at the seam because the first normal derivative of the tangential metric agrees there.

Choose a fixed

\[
0<\delta<\operatorname{arsinh}\frac1{\sinh(L/2)}
\tag{1}
\]

small enough that all inward boundary collars of width \(\delta\) are disjoint. For example, half the guaranteed collar width, further reduced to at most one, suffices. In a signed proper coordinate \(x\), with the boundary at zero and the core at \(x<0\), the collar and cylinder metrics are

\[
g_0=dx^2+\cosh^2x\,dy^2\quad(-\delta\leq x\leq0),
\qquad
g_0=ds^2+dy^2\quad(s\geq0),
\]

\[
y\sim y+L.
\tag{2}
\]

All constants below depend on \(L,\delta\), not on \(n\), internal moduli, or the particular boundary. The metric comparison itself does not need an internal systole bound.

## Explicit lower barrier

Choose

\[
b\geq\max\{\sqrt2,2/\delta\},\qquad
a=b+\delta/2.
\tag{3}
\]

Define a positive \(C^1\), piecewise smooth function \(W\) by

\[
W=b\quad\text{off the boundary collars in the core},
\]

\[
W(x)=a+x+\frac{x^2}{2\delta}
\quad(-\delta\leq x\leq0),
\qquad W(s)=a+s\quad(s\geq0).
\tag{4}
\]

At the inner edge, \(W(-\delta)=b\) and \(W'(-\delta)=0\). At the cylinder seam, \(W(0)=a\) and \(W'(0)=1\). Thus both the value and first derivative match. Put

\[
g_-=W^{-2}g_0.
\tag{5}
\]

For a conformal change of this form,

\[
K_-=W^2K_0+W\Delta_0W-|\nabla W|_0^2.
\tag{6}
\]

On the core away from collars, \(K_-=-b^2\leq-1\). On a collar,

\[
K_-=-W^2+\frac W\delta
+W\tanh x\,W'-(W')^2.
\]

Here \(W\geq b\), \(0\leq W'\leq1\), and \(\tanh x\leq0\). Equation (3) implies

\[
K_-\leq-W^2+W/\delta\leq-\tfrac12W^2\leq-1.
\tag{7}
\]

On the cylinder, \(K_0=0\), \(W'=1\), and \(W''=0\), so \(K_-=-1\) exactly. Its end is the complete cusp

\[
g_-=(a+s)^{-2}(ds^2+dy^2).
\tag{8}
\]

The metric is complete and has curvature at most minus one in the weak, piecewise-smooth sense. The matching first derivatives make the curvature inequality valid across the seams. One may alternatively approximate the corners with slightly weaker constants; the comparison below also follows directly from the weak maximum principle.

## Comparison with the punctured uniformization

The comparison is

\[
\boxed{W^{-2}g_0\leq g_*\leq g_0.}
\tag{9}
\]

For the upper bound, write \(g_*=e^{2\phi}g_0\). The curvature equation gives

\[
\Delta_0\phi=K_0+e^{2\phi}\geq-1+e^{2\phi}.
\tag{10}
\]

At every puncture \(e^{2\phi}\) tends to zero relative to the flat-cylinder metric. Thus a strictly positive supremum of \(\phi\), if present, would be attained in a compact region. At a positive maximum, (10) contradicts the maximum principle. The same argument is valid across the \(C^1\) seams in the weak formulation.

For the lower bound, write \(g_-=e^{2v}g_*\). Equation (7) gives

\[
\Delta_*v=-1-K_-e^{2v}\geq-1+e^{2v}.
\tag{11}
\]

Both complete cusp metrics have the same leading form \(s^{-2}(ds^2+dy^2)\), so \(v\to0\) at each puncture. A positive maximum again contradicts (11). This is the curvature comparison with all end conditions visible; it does not assume an isometry of moduli spaces.

On the bordered core, \(b\leq W\leq a\). Therefore

\[
\boxed{a^{-2}g_0\leq g_*\leq g_0
\quad\text{on }S_{0,n}(L).}
\tag{12}
\]

The constant is uniform in valence. On a whole flat cylinder the lower factor depends on \(s\), as it must: the punctured metric has a cusp while the grafted metric is cylindrical. No global constant-factor comparison with the infinite-area flat metric is claimed.

## Quadratic-differential tail

Let \(q\) be an integrable holomorphic quadratic differential on the punctured surface, so it has at most a simple pole at each puncture. For \(g=\rho^2|dz|^2\), use the cotangent norm

\[
\|q\|_g^2=\int\frac{|q(z)|^2}{\rho(z)^2}\,d^2z.
\tag{13}
\]

Common normalization factors in the WP convention do not affect the comparison. On a cylinder put \(z=s+iy\), \(y\sim y+L\). The puncture coordinate is \(\zeta=e^{-2\pi z/L}\). The simple-pole condition is exactly the positive Fourier expansion

\[
q(z)=\sum_{k\geq1}c_k e^{-2\pi kz/L}.
\tag{14}
\]

There is no constant or negative Fourier mode. Equation (9), Parseval, and \(\kappa_k=4\pi k/L\) give

\[
\|q\|_{g_*,\mathrm{cylinder}}^2
\leq L\sum_{k\geq1}|c_k|^2
\left(\frac{a^2}{\kappa_k}
+\frac{2a}{\kappa_k^2}+\frac2{\kappa_k^3}\right).
\tag{15}
\]

The same expansion extends to the inward conformal collar. Its flat conformal length is

\[
\ell=\int_0^\delta\frac{d\rho}{\cosh\rho}
=\arctan(\sinh\delta)>0.
\tag{16}
\]

There the metric is \(\cosh^2\rho(ds^2+dy^2)\), with \(-\ell<s<0\). Since \(\rho\leq\delta\),

\[
\|q\|_{g_0,\mathrm{collar}}^2
\geq L\operatorname{sech}^2\delta
\sum_{k\geq1}|c_k|^2
\frac{e^{\kappa_k\ell}-1}{\kappa_k}.
\tag{17}
\]

The ratio of the coefficient in (15) to that in (17) decreases with \(k\). Consequently

\[
\boxed{
\|q\|_{g_*,\mathrm{cylinder}}^2
\leq C_{L,\delta}\|q\|_{g_0,\mathrm{collar}}^2,}
\]

\[
C_{L,\delta}=
\cosh^2\delta\,
\frac{a^2+aL/(2\pi)+L^2/(8\pi^2)}
{e^{4\pi\ell/L}-1}.
\tag{18}
\]

The disjoint collars allow summing (18) over all punctures without an additional factor of \(n\).

Combining (12) and (18) proves the uniform equivalence

\[
\boxed{
\|q|_{\rm core}\|_{g_0}^2
\leq\|q\|_{g_*}^2
\leq(a^2+C_{L,\delta})\|q|_{\rm core}\|_{g_0}^2.}
\tag{19}
\]

This is a statement about the restriction of punctured cotangent vectors. It does not assert that every bordered quadratic differential is such a restriction with the appropriate real fixed-length conditions.

## An integrated bound without a grafting Jacobian

The canonical antighost Gram determinant in [string ghost measure](string-ghost-measure.md) uses the complete punctured WP metric. The earlier volume estimate in [string background valence](string-background-valence.md) was stated using the bordered measure. These are different measures, but a pointwise Jacobian comparison is not necessary for a global upper bound.

[Costello–Zwiebach, section 3.1, equation (3.3)](https://arxiv.org/html/1909.00033#S3.SS1) gives the fixed-boundary-length grafting homeomorphism

\[
\operatorname{Gr}:\mathcal M_{0,n,L}\longrightarrow\mathcal M_{0,n}.
\tag{20}
\]

Let \(\widetilde{\mathcal V}_{0,n}(L)\) be the elementary systolic region in the bordered space, and let \(\mathcal U_{0,n}(L)\) be its image in punctured moduli. The injectivity of (20) makes the elementary vertex a section over this image, as stated in that paper's section 4.1. Labeling and orbifold measure conventions are kept the same on both sides.

For any nonnegative measurable function \(f_n\) on that image with \(f_n\leq C^n\),

\[
\boxed{
\int_{\mathcal U_{0,n}(L)}f_n\,dV_{\rm WP}^{\rm cusp}
\leq C^n V_{0,n}(0).}
\tag{21}
\]

Equivalently one may integrate against the pullback positive measure on \(\widetilde{\mathcal V}_{0,n}(L)\). This statement needs neither a WP isometry nor a bound on the derivative of grafting: it is integration over a subset of the target moduli space, counted once. The known total punctured volume satisfies \(V_{0,n}(0)\leq n!C_0^n\), after enlarging a fixed constant to cover the finitely many small valences.

In the separate conventions already fixed in the two notes, set

\[
f_n(X)=\|V_{{\rm matter},X}\|_{\rm aux}\,\mathcal D_{bc}(X).
\]

The uniform collar/matter estimate and the canonical determinant estimate give \(f_n\leq C_1^n\) at zero momentum, and also for real momenta after dropping their beneficial Gaussian damping. Therefore

\[
\boxed{
\int_{\mathcal U_{0,n}(L)}
\|V_{{\rm matter},X}\|_{\rm aux}\,
\mathcal D_{bc}(X)\,dV_{\rm WP}^{\rm cusp}(X)
\leq n!A_L^n.}
\tag{22}
\]

For the two complex current legs of [the complex-source bound](string-complex-source.md), the same argument yields

\[
\boxed{n!A_{L,t}^n
\exp\bigl(b_{L,t}n\alpha'|\operatorname{Im}p|^2\bigr)}
\tag{23}
\]

as an upper bound, with real-momentum damping retained if desired. The same action-factorial cancellation applies. This strengthens the earlier matter/WP estimate by including the specified canonical scalar antighost determinant and its intrinsic zero-mode measure.

Equations (22)–(23) bound the displayed product of well-defined factors. The sphere-Fock matter convention and Quillen/cusp antighost convention still need their coherent puncture and anomaly conversion before this product can be called the actual full string top-form. Off-shell vertical \(b\)-insertions, the superghost determinant, integrated supercurrent terms, and gluing corrections are not included. Grafting injectivity for an elementary vertex is sufficient here; no injectivity statement for all sewn Feynman regions is being assumed.

## Pointwise transport remains a different question

Equations (12) and (19) control the pointwise metric and quadratic-differential norm discrepancy on the same grafted surface. They can be useful for boundary/Fock trace estimates even though the integrated bound above bypasses a moduli Jacobian.

To compare the two moduli-space volume densities pointwise, one must additionally identify the derivative of the grafting map. In particular, varying a bordered hyperbolic surface at fixed boundary lengths also varies the boundary markings used to attach cylinders. It is not justified to extend an arbitrary harmonic Beltrami differential by zero and declare it the actual grafted tangent. A bounded extension and the associated fixed-length cotangent pairing would supply such an estimate.

For example, a proved operator bound \(\|D\operatorname{Gr}\|_{\rm WP}\leq C_L\), uniform in the real dimension \(2n-6\), would imply an upper volume Jacobian \(C_L^{2n-6}\). Such an exponential factor is compatible with the existing \(n!A^n\) bound. That Jacobian conclusion is conditional on the tangent-map estimate; (19) alone is not its proof.

The established results are the uniform metric/core-norm comparison and the integrated canonical matter/antighost majorant. They remove two geometric estimates from the list of missing ingredients without replacing the remaining normalization, odd-modulus, gluing, or physical background-source assumptions. No conclusion about the finite-coupling current's off-strip continuation follows from them alone.
