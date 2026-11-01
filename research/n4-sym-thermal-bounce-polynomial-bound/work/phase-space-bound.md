# Phase-space control and the vacuum factor

This route asks whether locality, conformal covariance, vacuum positivity, or nuclearity supplies the uniform estimate missing in [problem 117](../input/117-finite-n-thermal-bounce-polynomial-bound.md). It finds no applicable polynomial theorem for the selected SYM thermal continuation. It does isolate two quantitative issues beyond the elementary physical-strip obstruction: the distinction between a field's energy exponent and its energy-bound constant, and the exponential cost of counting all local degrees of freedom even in an exact four-dimensional CFT.

## Conformal energy scaling

Let $H_N$ denote the positive Minkowski Hamiltonian in the vacuum representation and $P_N(E)=\mathbf1_{[0,E]}(H_N)$. Interpret the point field as a quadratic form, and suppose

\[
K_N(E)=\|P_N(E)O_N(0)P_N(E)\|
\]

is finite at one positive energy. Exact dilation covariance of the dimension-three primary implies

\[
U_\lambda H_NU_\lambda^{-1}=\lambda H_N,
\qquad
U_\lambda O_N(0)U_\lambda^{-1}=\lambda^3O_N(0).
\]

Consequently $U_\lambda P_N(E)U_\lambda^{-1}=P_N(E/\lambda)$ and

\[
K_N(E)=\lambda^3K_N(E/\lambda)
=E^3K_N(1).
\tag{1}
\]

Thus the protected dimension fixes this sharp two-sided energy exponent **if the norm exists**. It does not bound $K_N(1)$ in rank. That constant controls matrix elements between arbitrary energy-bounded states, whereas vacuum normalization controls vacuum-created vectors. Equation (1) is also not automatically a bound for the compact radial Hamiltonian $D_N$, or for an ordinary thermal state.

The rigorous phase-space literature keeps these distinctions explicit. [Bostelmann, math-ph/0502004v3, section II and Theorems 3.1–3.2](https://arxiv.org/html/math-ph/0502004v3#S2) uses polynomial two-sided energy bounds together with a microscopic phase-space condition to obtain energy-damped spacelike products and asymptotic OPE control. [Bostelmann–D'Antoni–Morsella, 0711.4237v2, section 3.1](https://arxiv.org/html/0711.4237v2#S3.SS1) adds a stronger condition for scaling-stable control. Neither source supplies a rank estimate on $K_N(1)$ for this theory sequence.

There is also an exact limitation on what a hypothetical polynomial energy bound would achieve. For a normalized dimension-three scalar on the unit cylinder, the vacuum two-point function at equal spatial angle is

\[
\langle O(t)O(0)\rangle_{\rm vac}
=(2\sinh(t/2))^{-6}
=\sum_{n\geq0}\binom{n+5}{5}e^{-(n+3)t},
\qquad t>0.
\tag{2}
\]

The coefficients follow by expanding $(1-e^{-t})^{-6}$. Polynomial damping $(1+D)^{-s}$ makes the corresponding formal point-created vector normalizable for $s>3$, but for every finite $s$ and every $a>0$,

\[
\sum_{n\geq0}\binom{n+5}{5}(n+4)^{-2s}e^{2a(n+3)}=\infty.
\tag{3}
\]

Therefore polynomial energy bounds do not justify inverse Euclidean evolution by absolute norms, even in the completely known normalized vacuum sector. This does not obstruct the supplied Abel continuation or the [Riesz estimate](riesz-bound.md), which retain positive radial damping and continue the resulting overlap analytically.

## Nuclearity cost

Nuclearity controls the number of distinguishable local excitations after energy damping. It is stronger than merely declaring a discrete spectrum, but its finiteness does not specify dependence on rank.

[Buchholz–D'Antoni–Longo, math-ph/0603083v2](https://arxiv.org/html/math-ph/0603083v2), equation (1.1) and sections 6–8, identifies the chiral $L^2$-nuclearity index with $\operatorname{Tr}(q^{L_0})$ and derives split and thermal-state consequences. Its higher-dimensional construction treats the free massless scalar. The source does not establish the corresponding quantitative hypothesis for interacting four-dimensional SYM.

An exact local four-dimensional comparison shows why a bound through the full phase-space trace can be too costly. For one conformal real scalar on the unit three-sphere, positive excitation energies are $n\geq1$ with multiplicities $n^2$. Taking the vacuum energy to be zero,

\[
Z_1(s)=\prod_{n=1}^\infty(1-e^{-sn})^{-n^2},
\qquad s>0.
\tag{4}
\]

The product converges because $\sum n^2e^{-sn}<\infty$. For $m$ independent copies, tensor factorization gives

\[
Z_m(s)=Z_1(s)^m,
\qquad c_m=m/120.
\tag{5}
\]

In particular, at every fixed $s>0$,

\[
Z_m(s)\geq(1-e^{-s})^{-m}
=\exp\!\left[120c_m\log\frac1{1-e^{-s}}\right].
\tag{6}
\]

These are ordinary local, unitary, conformally covariant theories with discrete radial spectra. A normalized Wick-cubic probe in the first copy has dimension three and a thermal correlator independent of $m$, since every spectator partition function cancels in its normalized expectation value. Thus exponentially large phase-space cost can coexist with a harmless fixed-degree probe even after full locality and conformal structure are imposed. This is an obstruction to the **unrestricted trace estimate**, not a counterexample to polynomial probe growth and not a substitute theory for the SU(N) question.

Increasing the heat evolution parameter can reduce a trace cost, but the direct radial collar available in the OPE construction is bounded: $\epsilon=\log(r_0/r_b)<\log(1/r_b)=\frac12\log2$. One cannot choose that particular collar length to grow like $\log c_N$ while still enclosing the specified pair within the thermal OPE ball. More elaborate geometric constructions would need their own quantitative estimate.

## Weighted vacuum data

The vacuum state prepared by two insertions is much more selective than the full trace. [Pappadopulo et al., 1208.6449v3, sections 4.2–4.3](https://arxiv.org/html/1208.6449v3#S4.SS2) distinguishes the positive OPE-weighted spectral density from the unweighted density in the partition function. Its fixed-theory Tauberian estimate has a theory-dependent onset; it does not itself produce uniformity in $N$.

There is a useful possible reduction on the vacuum side. The dispersion formulation of [Paulos, 2012.10454v1, equation (5.2b)](https://arxiv.org/html/2012.10454v1#S5) bounds a line-restricted scalar vacuum correlator by its generalized-free expression plus low-dimensional Polyakov contributions. In the source's notation, with external dimension three,

\[
\mathcal G_N(w)
\leq\mathcal G^B(w)+\sum_{0<\Delta\leq6}
p_{\Delta,N}\mathcal P^B_\Delta(w),
\qquad 0<w<1.
\tag{7}
\]

Here $p_{\Delta,N}\geq0$ are vacuum coefficients in the line decomposition, **not** the signed thermal coefficients $a_{\delta,N}$. The paper's positivity construction and its stated scope are additional source input; no new independent certification of its kernels is claimed here. The simple bound without low-dimensional subtractions requires a gap at six and cannot be invoked for this probe, whose OPE includes the stress tensor below that dimension.

For the symmetric radial norm in the supplied finite-rank source, set

\[
\rho=(r_b/r_0)^2,
\qquad w=\frac{4\rho}{(1+\rho)^2}.
\]

The kinematic normalization gives $X_N(\rho)=w^6\mathcal G_N(w)$. Thus (7), if applied with controlled low-dimensional data, would reduce a vacuum norm estimate to

\[
X_N(\rho)\leq
1+w^6+\left(\frac{w}{1-w}\right)^6
+w^6\sum_{0<\Delta\leq6}p_{\Delta,N}\mathcal P^B_\Delta(w).
\tag{8}
\]

At a fixed $r_0>r_b$, $w$ is fixed. The missing vacuum estimate is then a bound on the low-dimensional weighted sum, rather than on the whole vacuum spectrum. At the moving radius $r_0=r_be^{1/N}$, the generalized-free term alone is $O(N^{12})$, since $1-w=((1-\rho)/(1+\rho))^2\asymp N^{-2}$. Uniform control of the subtraction term still has to be established. In either case, even a polynomial bound on $X_N$ would leave the thermal overlap factor uncontrolled; it would not prove problem 117.

## A recent thermodynamic bound proposal

[Kusuki–Tang, 2610.37449v1](https://arxiv.org/abs/2610.37449), submitted after the problem's admission audit, proposes $f\leq4\pi^2a$ in four dimensions and a stronger stress-tensor-based inequality, with controlled checks. It is not a universal proved bound assumed in this unit. Even granting it, and granting a rank-uniform high-temperature regime, a partition-function estimate of the form

\[
\log Z_N(s)\lesssim c_Ns^{-3}
\]

would allow exponential dependence on $c_N$ at a fixed collar. An extensive bound on the logarithm is not the logarithmic-in-$c_N$ estimate needed to turn that trace factor into a polynomial. A corresponding Cardy estimate controls state counting rather than the signed thermal overlaps selected by the probe.

## Result and missing theorem

No theorem found in this route bounds the target amplitude. The useful reductions are:

* Exact conformal covariance fixes a conditional energy exponent, but leaves its rank-dependent constant free.
* Polynomial energy damping cannot by itself control the inverse evolution required by a raw off-strip thermal trace.
* Full trace or nuclearity estimates can be exponentially expensive in genuine local four-dimensional CFTs while a fixed probe remains bounded.
* Vacuum dispersion bounds may isolate a finite-dimensional-data task for $X_N$, but cannot supply the missing thermal functional.

A successful phase-space approach would therefore need a **probe-sensitive**, rank-uniform continuity estimate for the thermal functional, not merely existence of a split inclusion or finiteness of a character. It would have to preserve the correlation between small vacuum OPE overlaps and large thermal components, or directly control their signed sum. The [transport criterion](transport-bound.md) makes one such missing estimate explicit without replacing it by a full phase-space norm.
