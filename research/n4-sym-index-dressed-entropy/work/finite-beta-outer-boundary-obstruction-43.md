# Outer stationarity and the singular endpoint chart

Date: 2026-10-25. Batch 43. The complete conditional family has an invariant outer-action differential, \(d\Phi=-2R\,dg/c_1\), where \(R=g-c_1\mu_1\). A small derivative with respect to the support endpoint is therefore insufficient to identify an outer saddle when the source coordinate degenerates. Near the triangular endpoint, every fixed bounded analytic density chart excludes sufficiently small \(R\). An approach with \(R\to0\) must leave all such charts.

The exclusion is a theorem about a bounded analytic class, with an existential neighborhood. It neither excludes roots whose analytic norms diverge near the boundary nor proves that the specific batch-39 family converges there. The bounded Newton diagnostic below is consistent with the triangular target, but it is not a root certificate. Every analytic statement retains the complete physical pair product and applies to the original regulator sequence.

## Invariant action differential

Let \(\mathcal E_\delta(\mu)\) be the complete physical pair action with the coherent logarithm on a regular conditional cut. For an inversion-even probability measure, put

\[
\mu_1=\int\cos\theta\,d\mu(\theta),\qquad
c_1=c_1(\delta),\qquad
R=g-c_1\mu_1.
\tag{1}
\]

Removing precisely the first regular pair mode gives the conditional action

\[
\mathcal A_g(\mu)
=\mathcal E_\delta(\mu)-c_1\mu_1^2+2g\mu_1.
\tag{2}
\]

All higher physical modes remain in \(\mathcal E_\delta\). At a regular conditional equilibrium \(\mu_b\), the complete physical potential \(U_b\) obeys

\[
U_b(\theta)+2R(b)\cos\theta=\ell(b),
\qquad
\partial_\theta U_b(\theta)=2R(b)\sin\theta
\tag{3}
\]

on the cut. This follows directly by differentiating (2) with respect to the measure. The mass constraint accounts for \(\ell\). Thus the residual tested in batches 39 and 41 is exactly the remaining complete physical force, not a residual of a discarded-mode model.

Along any differentiable regular branch, the envelope identity and mass preservation give

\[
d\mathcal E_\delta(\mu_b)=-2R\,d\mu_1,
\qquad
d\mathcal A_{g(b)}(\mu_b)=2\mu_1\,dg.
\tag{4}
\]

Subtract the restored Gaussian penalty and define

\[
\Phi(b)=\mathcal A_{g(b)}(\mu_b)-\frac{g(b)^2}{c_1}
=\mathcal E_\delta(\mu_b)-\frac{R(b)^2}{c_1}.
\tag{5}
\]

At fixed regulator,

\[
\boxed{\qquad
d\Phi=-\frac{2R}{c_1}\,dg,
\qquad
\Phi'(b)=-\frac{2R(b)g'(b)}{c_1}.
\qquad}
\tag{6}
\]

Equation (6) is unchanged by a reparametrization of the regular family. Wherever \(g'\ne0\), the radial outer saddle equation is exactly \(R=0\). If \(g'\) becomes small, a small \(\Phi'(b)\) may instead be a coordinate effect. This matters at a singular endpoint even when the endpoint is a convenient parameter for the linear force problem.

The [exact restored Gaussian quotient](finite-beta-restored-gaussian-center-quotient-43.md) proves that the full physical \(SU(N)\) index can be written as a one-dimensional Gaussian integral of the unrestricted conditional circle. Its leading exponent is precisely the action in (5), whenever the conditional asymptotic is justified. There is no additional global conditional \(SU(N)\) projection required for that route. The exact radial representation does not identify the coefficient of a continued saddle.

At the certified terminal point, [saved-data Arb postprocessing](finite-beta-outer-boundary-geometry-43.json) combines the complete-force residual and response enclosures from batches 39 and 41. It proves \(|\Phi'(b_1)|>0.0481691359\), with its center near \(-0.00476758-0.04793313i\). No density, force inverse, CDF, or Hessian was recomputed for this conclusion.

## Boundary kernel limit

Put

\[
b_v=\frac\pi5-i\frac\pi{\sqrt{15}},\qquad
b=a b_v,\qquad a\longrightarrow1,\quad\operatorname{Im}a>0.
\tag{7}
\]

The positive side in (7) is the positive-contact boundary prescription of [the complete triangular force](finite-beta-triangular-boundary-force-26.md). Let \(K_{\delta,a}(s)\) be the coherent complete pair logarithm at difference \(b_vas\), and let \(K_{\delta,+}\) be its positive boundary value. Uniformly for \(0\le\delta\le\beta/4\),

\[
\boxed{\qquad
\|K_{\delta,a}-K_{\delta,+}\|_{L^2(-2,2)}
\le C|a-1|^{1/2}
\qquad}
\tag{8}
\]

for \(a\) sufficiently close to 1 on that side, after compatible additive constants are chosen. An additional \(O(|a-1|)\) constant would have no effect on any conclusion below.

Here is a direct local justification. The full physical force, after the finitely many integer vector poles in the relevant interval are subtracted, is holomorphic on a common neighborhood; the uniform chiral separation was proved in the boundary-force note. Integrating once expresses the logarithm as an analytic remainder plus finitely many terms \(2\log(s-k/a)\). The term at \(k=0\) changes only by \(2\log a\). For each nonzero \(k\), compare its one-sided logarithm to the corresponding boundary logarithm. If \(r=|k/a-k|\), the interval \(|s-k|\le2r\), after scaling by \(r\), contributes \(O(r)\) to the squared \(L^2\) difference; the logarithmic singularities have uniformly bounded squared integrals on this scaled interval. On \(|s-k|>2r\), the difference is \(O(r/|s-k|)\), whose squared integral is again \(O(r)\). The analytic remainder changes by \(O(|a-1|)\). Summing these finitely many bounds proves (8), including the endpoint zeros at \(\pm2\).

For a rescaled density \(f_a\in L^2(-1,1)\), define the boundary potential

\[
U_{\delta,+}[f_a](x)
=\int_{-1}^1K_{\delta,+}(x-y)f_a(y)\,dy.
\tag{9}
\]

The convolution estimate following from (8) is

\[
\sup_{|x|\le1}
\left|U_{\delta,a}[f_a](x)-U_{\delta,+}[f_a](x)\right|
\le C|a-1|^{1/2}\|f_a\|_2.
\tag{10}
\]

This uses an integrable logarithmic kernel. No interchange of a pointwise singular force with a weak density limit is needed.

## Unique boundary density

The [exact folded action](finite-beta-complex-folded-action-27.md) writes a density on the two branches as

\[
f(x)=(1-x)\rho(x)+\nu(x),\qquad
f(x-1)=x\rho(x)-\nu(x),\qquad0<x<1,
\tag{11}
\]

with mass and trace constraints \(\int\rho=1\), \(\int\nu=0\). Write \(F=\rho-1\). Its complete action satisfies the exact quadratic identity

\[
\mathcal E_{\delta,+}(f)-S_\delta
=\frac12\int F(P_\delta*F)+\int\nu(L_\delta*F),
\tag{12}
\]

where the nonzero Fourier coefficients of the odd kernel are

\[
\ell_m=C_m-\frac1m,\qquad
2\sum_{m\ge1}|mC_m|<0.005063.
\tag{13}
\]

In particular \(\ell_m\ne0\) for every \(m\ge1\), uniformly on the physical regulator interval.

Suppose \(f\in L^2(-1,1)\) has mass one, trace zero, and constant complete positive-boundary potential on \((-1,1)\). It is stationary under every zero-mean variation in \(F\) and \(\nu\). Variation in \(\nu\) gives \(L_\delta*F=0\), hence \(F=0\) coefficient by coefficient. Variation in \(F\) then gives \(L_\delta*\nu=0\), hence \(\nu=0\). Consequently

\[
\boxed{\qquad
f(x)=T(x):=(1-|x|)_+.
\qquad}
\tag{14}
\]

This is uniqueness among complex \(L^2\) densities with the stated constraints; positivity is not needed. It is stronger than assigning a known stationary source to a preselected triangular density.

There is also a quantitative finite-frequency statement. If the potential differs from a constant by at most \(\varepsilon\), its two branch combinations show that the nonconstant Fourier coefficients of \(L_\delta*F\) have modulus at most \(2\varepsilon\), while those of \(P_\delta*F-L_\delta*\nu\) have modulus at most \(\varepsilon\). Thus, in the usual complex Fourier convention,

\[
|\widehat F_m|\le\frac{2\varepsilon}{|\ell_m|},\qquad
|\widehat\nu_m|
\le\frac{\varepsilon+|E_m|\,2\varepsilon/|\ell_m|}{|\ell_m|},
\qquad m\ne0.
\tag{15}
\]

The signs of the odd Fourier multiplier do not change these absolute bounds. Every fixed frequency therefore approaches its triangular value when \(\varepsilon\to0\).

## Identification and bounded-chart exclusion

Consider regular inversion-even conditional equilibria with \(a_n\to1\) from the side (7), \(R_n\to0\), and

\[
\sup_n\|f_n\|_{L^2(-1,1)}<\infty.
\tag{16}
\]

The regulator may be fixed or may vary in \([0,\beta/4]\); the original sequence is included. Equation (3) in the rescaled coordinate, followed by (10), shows that the positive-boundary potential differs from a constant by at most

\[
\varepsilon_n
\le2|R_n|\sup_{|x|\le1}|\cos(b_nx)|
+C|a_n-1|^{1/2}\|f_n\|_2
\longrightarrow0.
\tag{17}
\]

Every weak \(L^2\) subsequential limit has mass one and trace zero. The logarithmic convolution at each fixed target is an \(L^2\) pairing, so it passes to that weak limit; if the regulators vary, first take a convergent regulator subsequence and use the uniform kernel continuity. Equation (14) identifies the limit as \(T\). Uniqueness of the subsequential limit proves

\[
f_n\rightharpoonup T\quad\hbox{weakly in }L^2(-1,1).
\tag{18}
\]

This implication provides a precise boundary-layer requirement for the particular conditional branch. Neither (16) nor \(R_n\to0\) has been proved for that branch by the finite Newton diagnostic.

Now fix any \(\rho>1\) and \(M<\infty\), and restrict to the normalized analytic class

\[
f(x)=\frac{\sqrt{1-x^2}}\pi A(x),\qquad
A(x)=\sum_{j\ge0}a_jU_{2j}(x),\qquad
a_0=2,\qquad
\sum_{j\ge0}|a_j|\rho^{2j}\le M.
\tag{19}
\]

There exist \(\eta=\eta(\rho,M)>0\) and \(r=r(\rho,M)>0\), uniform in the physical regulator interval, such that every regular conditional equilibrium in this class with

\[
0<|b/b_v-1|<\eta,\qquad\operatorname{Im}(b/b_v)>0
\tag{20}
\]

satisfies \(|R|\ge r\). In particular, this neighborhood contains no outer stationary point in the fixed bounded class (19).

To prove it, suppose such \(\eta,r\) did not exist and take a sequence with \(|b_n/b_v-1|\to0\), \(R_n\to0\), and the same bound (19). On every smaller Bernstein ellipse, (19) is a uniformly bounded analytic family; compactness gives a subsequence converging uniformly on \([-1,1]\) to an analytic \(A_*\). The densities therefore converge strongly in \(L^2\), and (18) forces

\[
A_*(x)=\frac{\pi(1-|x|)}{\sqrt{1-x^2}}.
\tag{21}
\]

The right side has a central corner and square-root endpoint vanishing, contradicting analyticity. This proves the exclusion. It also proves that any approach satisfying \(R\to0\) must leave every fixed bounded analytic chart; a limit with a uniformly nonzero analytic soft-edge factor is impossible.

For comparison, [the coefficient obstruction](finite-beta-triangular-analytic-obstruction-37.md) gives the exact triangular coefficients

\[
a_j^\triangle=
\begin{cases}
2/[(2j+1)(j+1)],&j\text{ even},\\
-2/[j(2j+1)],&j\text{ odd},
\end{cases}
\tag{22}
\]

and an exponential lower bound on analytic norm in terms of total-variation accuracy. The present argument supplies the missing implication from complete outer stationarity to that triangular target, under the explicit compactness hypothesis. Weak convergence alone does not imply pointwise convergence of the endpoint values \(A_n(1)\); the observed edge decay remains a diagnostic unless a stronger boundary estimate is supplied.

## Bounded diagnostic and actual chart obstruction

The [single-thread diagnostic](finite-beta-outer-newton-43.py) starts at the certified batch-39 terminal endpoint and performs at most nine complex Newton steps for \(R(b)\), using the existing complete-product force. It uses finite density collocation, not interval inversion, and stops when the Newton step ceases to be local. The source, moment, their finite-difference derivatives, the action derivatives in (4) and (6), and the edge factor are saved in [its data](finite-beta-outer-newton-43.json).

The first four steps give:

| Distance \(|b-b_v|\) | Imaginary part of \(R\) | Modulus of the represented edge factor |
| --- | --- | --- |
| \(0.14155\) | \(-0.084863\) | \(1.166\) |
| \(0.06909\) | \(-0.020610\) | \(0.819\) |
| \(0.03429\) | \(-0.005136\) | \(0.568\) |
| \(0.01682\) | \(-0.001237\) | \(0.399\) |

The ratio \(R/(b-b_v)^2\) is near \(-3.99-1.81i\) at the fourth location. The source and moment derivatives also decrease. These observations motivate a singular boundary analysis; they do not prove a quadratic factorization, an edge exponent, convergence of the branch, or absence of all regular roots. The later fixed-resolution step crosses the vector Cauchy side and the represented source jumps, so it is not continued as the same certified branch.

There is, however, an exact obstruction to using the old analytic operator at even the first new Newton location. For

\[
b_{\rm test}=0.6865419267567425-0.7739617771022639i,
\tag{23}
\]

regarded solely as an exact decimal test point, the vector-pole Cauchy transform has a branch point

\[
x_*=b_v/b_{\rm test}-1.
\tag{24}
\]

The [Arb geometry postprocessor](finite-beta-outer-boundary-geometry-43.py) proves that \(x_*\) lies strictly inside the batch-39 coefficient ellipse \(E_{1.08}\): its defining ellipse quadratic is below \(0.733149\), and the ellipse through the branch point has parameter below \(1.068135\). The relevant column contains a nonzero multiple of
\(Q(x-b_v/b)^{2j+1}\), with \(Q(z)=z-\sqrt{z^2-1}\); at (24) its square-root coefficient is nonzero. The other extracted poles have distinct branch points at this test location, and the subtracted smooth product is analytic there, so that branch point cannot cancel in an individual column. Hence the old map into exponentially weighted output coefficients at radius \(1.08\) is not bounded at (23). This is a failure of the specific fixed analytic force chart, independently of whether an equilibrium exists at the test point.

The exact boundary target is

\[
\mu_1^\triangle=
\left[\frac{2\sin(b_v/2)}{b_v}\right]^2,
\qquad
g_\triangle(\delta)=c_1(\delta)\mu_1^\triangle.
\tag{25}
\]

The full positive-contact force proves its boundary stationarity for every original regulator. It is not a regular interior root of the old endpoint chart. A rigorous completion now needs a shrinking analytic or appropriate Sobolev boundary space, control of the high-frequency endpoint layer, and a proof that the actual conditional branch has the required limit. Even that would leave the signed radial-cycle contribution in the exact Gaussian representation to be established.
