# Physical midpoint estimate

This route investigates the physical term $H_N(1/2)$ in the [monodromy criterion](monodromy-bound.md). No polynomial bound for the actual SYM midpoint is established. There are, however, two concrete results: a direct real source for the cubic bottom component is unstable, while a regulated purely bosonic model admits conditional Gaussian moment bounds despite the nonconvex joint scalar potential. The latter does not survive automatically as a bound on the local renormalized operator in the full thermal theory.

## Exact positive quantity

At a finite regulator let $\rho=e^{-\beta\mathcal H}/Z$. For a Hermitian probe,

\[
G_N(\beta/2)
=\operatorname{Tr}(\rho^{1/2}O_N\rho^{1/2}O_N)
=\|\rho^{1/4}O_N\rho^{1/4}\|_2^2\geq0.
\]

The spectral arithmetic-geometric mean inequality also gives

\[
G_N(\beta/2)\leq\operatorname{Tr}(\rho O_N^2).
\tag{1}
\]

For an operator with finite norm, the last expression is at most $\|O_N\|^2$. The local continuum primary in the problem is not such an operator. Its coincident squared field has an ultraviolet singularity even though the two insertions at $\beta/2$ are separated. A bound obtained from (1) at a cutoff must therefore be uniform when that cutoff is removed; point-field finiteness cannot be inferred from the regulated identity.

Spectral positivity alone leaves the midpoint size unrestricted. One may add a positive low-frequency spectral atom of arbitrary weight to a normalized short-distance spectral model without altering the leading $\tau^{-6}$ singularity. This does not construct a CFT or an SYM counterexample. It explains why an ordinary spectral inequality still needs a theory-specific estimate on thermal spectral weight.

## Real cubic source instability

A thermodynamic route might attempt to introduce $Q_3=\int_{S^3_R}O_N$ and estimate its fluctuations by differentiating

\[
Z(j)=\operatorname{Tr}\exp[-\beta(\mathcal H-jQ_3)]
\]

in a stable real interval around $j=0$. Such an interval is absent for this bottom-component source. Take the constant commuting configuration

\[
X^1=qH,\qquad H=\operatorname{diag}(1,1,-2,0,\ldots),
\qquad X^{I\ne1}=0.
\]

It exists for every $N\geq3$. All commutator quartics vanish, while

\[
\operatorname{tr}H^2=6,\qquad
\operatorname{tr}H^3=-6,\qquad
O_N=-3\sqrt2\,\nu_N q^3.
\]

The conformal curvature term has positive quadratic energy $A_{N,R}q^2$. With the usual $1/g_{\rm YM}^2$ scalar action convention, the coefficients are

\[
E_{\rm curv}=\frac{6\pi^2R}{g_{\rm YM}^2}q^2,
\qquad Q_3=-6\sqrt2\pi^2R^3\nu_N q^3.
\]

For either nonzero real $j$, one sign of $q$ makes $E_{\rm curv}-jQ_3\to-\infty$. The scalar action and its commuting reduction can be read in [Hollowood, Kumar and Naqvi, hep-th/0607111v2, Eqs. (15), (17)–(19)](https://arxiv.org/html/hep-th/0607111v2). The instability is elementary algebra and does not use that paper's weak-coupling thermal approximation.

At a finite-mode regulator this also admits a variational interpretation: localize transverse coordinates about the commuting valley with width $|q|^{-1/2}$. Transverse kinetic and commutator energies then cost $O(|q|)$ at fixed regulator; curvature costs $O(q^2)$ and Yukawa matrix elements grow at most linearly in $|q|$. These costs cannot compensate the negative cubic term. Thus a stable real-source Gibbs family is not available merely because the undeformed state exists.

A positive mass term only changes the quadratic coefficient. If an artificial quartic stabilizer is added, a reduced potential $\varepsilon q^4-Jq^3+Aq^2$ has minimum $-27J^4/(256\varepsilon^3)+O(\varepsilon^{-2})$ as $\varepsilon\to0$ at fixed nonzero $J$. Bounds from that stabilized source family are not uniform as the stabilizer is removed.

A cubic superpotential deformation is a different operation. A constant coupling in $\int d^2\theta\,h\operatorname{tr}\Phi^3+\mathrm{c.c.}$ couples the dimension-four top component and modifies quartic and Yukawa terms after eliminating auxiliary fields. It does not introduce only $jO_N$. The exactly marginal deformations discussed in [Leigh and Strassler, hep-th/9503121, section IV.4](https://arxiv.org/abs/hep-th/9503121) therefore do not supply the desired bottom-source family. Thermal antiperiodic boundary conditions also prevent replacing its response by a protected vacuum supersymmetry identity.

## A regulated bosonic bound

The nonnegative commutator potential does not by itself imply ordinary joint convexity. For two noncommuting scalar directions it contains a term proportional to $x^2y^2$, whose Hessian has negative determinant away from the axes. A uniform-convexity Gaussian comparison is therefore unavailable in that form.

There is a more useful structure before including fermions. Consider a positive finite-dimensional bosonic regulator of the six adjoint scalars, at fixed gauge field $A$, with action

\[
S_B=S_g[A]+\frac12\sum_I\langle X^I,K_A X^I\rangle
+\frac{g^2}{4}\sum_{I,J}\|[X^I,X^J]\|^2,
\qquad K_A>0.
\]

Conditional on $A$ and the other five scalars, the distribution of one real scalar is exactly centered Gaussian:

\[
X^I\mid(A,X^{J\ne I})\sim
\mathcal N\!\left(0,(K_A+B_I)^{-1}\right),
\qquad B_I\geq0.
\]

Hence $(K_A+B_I)^{-1}\leq K_A^{-1}$ as quadratic forms. Let $Y_I=L_A X^I$ be an adjoint-valued linear observable, with $d=N^2-1$ real components, and assume

\[
L_AK_A^{-1}L_A^*\leq\sigma^2 I_d
\tag{2}
\]

uniformly in the gauge field and rank. Then the exact conditional Gaussian moment bound gives

\[
\mathbb E\|Y_I\|^6\leq\sigma^6 d(d+2)(d+4).
\tag{3}
\]

Integrating the remaining positive bosonic measure preserves this bound. At a fixed finite regulator, (2) follows, for example, from a positive lower bound on $K_A$ and a bound on $L_A$. A useful continuum and flat-space application would require a corresponding bound for a specified smooth smearing. If fields at different points are combined, parallel transport to a common anchor is required for a gauge-covariant $Y_I$; this produces a different nonlocal observable from the one in #117.

For generators with $\operatorname{tr}T^aT^b=\delta^{ab}/2$, set $Z_Y=(Y_1+iY_2)/\sqrt2$ and define the cubic polynomial $\mathscr O_Y=\nu_N[\operatorname{tr}Z_Y^3+\mathrm{c.c.}]$. The matrix inequality

\[
|\operatorname{tr}Z_Y^3|\leq
(\operatorname{tr}Z_YZ_Y^\dagger)^{3/2}
\]

and $(a+b)^3\leq4(a^3+b^3)$ imply

\[
\mathbb E|\mathscr O_Y|^2
\leq\frac{\nu_N^2}{2}\,\sigma^6d(d+2)(d+4).
\tag{4}
\]

Using the canonical-field cubic normalization from [sym-control.md](sym-control.md), $\nu_N^2=O(N^{-3})$, the right side is $O(N^3\sigma^6)$. Positive-measure Cauchy–Schwarz then bounds a two-point function of these regulated cubic polynomials by the same order. The commutator interaction strength does not enter this upper bound, so small 't Hooft coupling is not required for this **bosonic regulator statement**.

It is not an SYM midpoint bound. There are two distinct missing transfers.

* Integrating out the full thermal fermions inserts a field-dependent Pfaffian. The conditional scalar distribution is no longer the Gaussian used in (3). Positivity of a measure, even if available, would not alone restore that conditional covariance inequality. Numerical Pfaffian evidence in [Catterall, Giedt and Toga, arXiv:2009.07334v2](https://arxiv.org/html/2009.07334v2) concerns a two-color lattice theory over a finite coupling range; it does not supply the needed all-rank conditional estimate.
* The requested operator is a local renormalized chiral primary. For a point-evaluation $L_A$, the simple Gaussian covariance in (2) diverges as the ultraviolet cutoff is removed. Replacing it by a product of smeared elementary fields changes the observable. Vacuum subtraction and the chiral cancellations that define the finite composite cannot be passed through the positive absolute-moment estimate (4) without a separate argument.

Thus (4) shows one mechanism by which a polynomial color-factor estimate can arise, while identifying precisely why it has not been transferred to $H_N(1/2)$. It should not be described as Gaussian domination of the full thermal SYM measure.

## Normalization and supersymmetric reformulation

The weaker comparison using only $V_4\geq0$ illustrates a further trap. For a nonnegative observable $F$ and a reference Gaussian measure,

\[
\langle F\rangle_{S_0+V_4}
\leq\frac{Z_0}{Z}\langle F\rangle_{S_0}.
\]

The ratio is an extensive free-energy cost, potentially exponential in $N^2V/\beta^3$. It cannot be discarded from a normalized expectation. The conditional calculation above avoids this cost in its restricted bosonic setting; it does not justify discarding the Pfaffian in the full theory.

A Nicolai map is another possible organization of the fermions. [Nicolai and Plefka, arXiv:2003.14325v2](https://arxiv.org/abs/2003.14325v2) recover vacuum scalar correlators through order $g^2$ using a nonlinear nonlocal map to a Gaussian measure. Their construction supplies no nonperturbative norm estimate for the transformed cubic probe with thermal boundary conditions on the present rank trajectory. A Gaussian reference measure would not by itself bound an uncontrolled nonlinear transformed observable.

## Remaining quantitative task

The midpoint is a positive, ordinary physical-strip quantity and is plausibly much easier than the selected continuation. The present route nevertheless supplies no uniform local estimate for it. The useful missing datum is a continuum, flat-limit bound on the thermal norm $\|\rho^{1/4}O_N\rho^{1/4}\|_2$, with the local composite and fermionic measure treated together. A stable real cubic-source free energy is not available, and the regulated bosonic color-factor estimate does not provide that datum by itself.
