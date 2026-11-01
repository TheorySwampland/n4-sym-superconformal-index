# Flat string amplitudes and current core matching

Exact flat-space type-II amplitudes do not supply a universal suppression factor for the high-frequency reflected current sector. The Virasoro–Shapiro dressing is exactly one in the strict forward limit, and its fixed-transfer high-energy behavior is a power rather than fixed-angle exponential softness. A controlled string eikonal resummation gives a further concrete result: the trace-free tidal determinant has no energy-log-energy phase because those terms cancel between its eigenvalues. These statements identify the limits of proposed shortcuts to the string-core problem; they do not decide the finite-coupling SYM continuation proposition.

## Exact four-point dressing

For four massless type-II states, factor out the supergravity kinematic amplitude and use

\[
\mathcal V(s,t,u)=
\prod_{v=s,t,u}\frac{\Gamma(1-\alpha'v/4)}{\Gamma(1+\alpha'v/4)},
\qquad s+t+u=0.
\]

This is the type-II tree-level factor in [Green–Vanhove, equation (1.2)](https://arxiv.org/abs/hep-th/9910056). The following consequences are direct gamma-function identities. Put \(x=\alpha's/4\) and \(y=\alpha't/4\), so the third argument is \(-x-y\).

### Forward identity

At zero transfer,

\[
\boxed{\mathcal V(s,0,-s)=1.}
\]

The numerator and denominator factors cancel pairwise. This is an identity for the multiplicative dressing, interpreted by meromorphic continuation. The full amplitude still has the massless \(t\)-channel pole; its finite part and limits near intersecting string poles require separate treatment. The identity is sufficient to show that there is no universal energy-only damping multiplier attached to every hard string process.

The first transfer derivative is also exact:

\[
\left.\partial_y\log\mathcal V(x,y,-x-y)\right|_{y=0}
=\psi(1+x)+\psi(1-x)-2\psi(1).
\]

It retains the string pole information and grows logarithmically with \(x\) in fixed complex sectors away from those poles. Thus the forward limit is not uniform in transfer and energy.

### Fixed transfer limit

For fixed \(y\), the two hard gamma ratios obey

\[
\frac{\Gamma(1+x+y)}{\Gamma(1+x)}\sim x^y,
\qquad
\frac{\Gamma(1-x)}{\Gamma(1-x-y)}\sim(-x)^y,
\]

in sectors where Stirling's ratio estimate applies. Hence

\[
\boxed{
\mathcal V(x,y,-x-y)
\sim\frac{\Gamma(1-y)}{\Gamma(1+y)}x^y(-x)^y.
}
\]

Approaching positive \(s\) from the upper half-plane gives the signature phase \((-x)^y=e^{-i\pi y}x^y\). The dressing is proportional to \(s^{\alpha't/2}\), not \(e^{-c\alpha's}\). Exact real-axis string resonances must not be replaced by a uniform smooth asymptotic statement.

Gross–Mende softness takes all relevant invariants large with nonzero fixed ratios. Propagation through a slowly varying background instead organizes interactions with soft or fixed-transfer background insertions. These are different limits of the same exact amplitude.

## Softness is not uniform in hard energy

The type-II single-soft theorem has the leading structure

\[
\mathcal M_{n+1}(q;k_i)
=\kappa\sum_i
\frac{\epsilon_{\mu\nu}k_i^\mu k_i^\nu}{k_i\cdot q}
\mathcal M_n(k_i)+O(q^0).
\]

[Di Vecchia–Marotta–Mojaza](https://arxiv.org/abs/1610.03481) derives the tree-level NS–NS graviton soft theorem through subsubleading order, without string corrections to those soft operators. This is a single-soft expansion at fixed hard data; its remainder is not a bound uniform in hard energy or multiplicity.

In particular,

\[
\frac{|q|}{E}\ll1
\quad\not\Rightarrow\quad
\alpha'E|q|\ll1.
\]

The distinction matters in the [string-scale core](current-string-scale.md). Background variation there has characteristic inverse length of order \(\ell_s^{-1}\). A probe with local dimensionless frequency \(E\ell_s\gg1\) can have small relative transfer while the invariant \(\alpha'E|q|\) is large. Even modeling individual insertions as on-shell soft gravitons would not place them in fixed-angle kinematics or justify truncating the soft expansion uniformly. The real core background is not a gas of specified on-shell asymptotic gravitons, so this observation is a limitation of that modeling step, not a calculation of its amplitude.

## Controlled eikonal example

[D'Appollonio–Di Vecchia–Russo–Veneziano](https://arxiv.org/html/1008.4773), equations (2.36)–(3.1), resums soft Regge exchanges in string–Dp-brane scattering into an operator eikonal. At quadratic tidal order, equations (3.20)–(3.24) give, apart from the geometrical phase,

\[
\mathcal D=\prod_{a=1}^{8-p}\Gamma(1-i\alpha'Q_a),
\qquad
Q_\parallel=-(7-p)Q_\perp,
\qquad \sum_aQ_a=0.
\]

The omitted normal-ordering phase is also proportional to \(\sum_aQ_a\) and vanishes here. This is an elastic matrix element; the operator also contains transitions into excited string channels. Its controlled regime has small deflection, large impact parameter, and bounded string spreading. It is not the thermal black-brane singularity region.

### Cancellation of the nonlinear phase

For \(Q_a=E q_a\), real fixed nonzero ratios \(q_a\), Stirling's formula gives

\[
\begin{aligned}
\log\mathcal D
={}&-\frac{\pi\alpha'E}{2}\sum_a|q_a|
-i\alpha'E\log(\alpha'E)\sum_aq_a\\
&-i\alpha'E\sum_aq_a\log|q_a|
+i\alpha'E\sum_aq_a
+\frac{8-p}{2}\log E+O(1).
\end{aligned}
\]

The two terms proportional to \(\sum_aq_a\), including the putative \(E\log E\) phase, cancel. The remaining exponential has linear damping and linear phase in the common large tidal scale.

For the type-IIB D3 case, let \(X=\alpha'|Q_\perp|>0\). The determinant and its large-\(X\) behavior are particularly explicit:

\[
\mathcal D_3(X)=\Gamma(1-4iX)\Gamma(1+iX)^4,
\]

\[
\boxed{
\mathcal D_3(X)
\sim2(2\pi X)^{5/2}
\exp\!\left[-4\pi X-4iX\log4+\frac{3i\pi}{4}\right].
}
\]

This is a direct inference from the controlled determinant, not an extrapolation to the core. It shows that summing an infinite string oscillator tower does not automatically produce the nonlinear phase found in the cigar reflection amplitude. If energy and impact parameter are varied together to stay inside the approximation, the cancellation applies to their common tidal scale; taking energy arbitrarily high at fixed geometry can violate the spreading condition.

An AdS black-brane application, [Tidal stretching of gravitons into classical strings](https://arxiv.org/abs/1212.3321), treats outside-horizon propagation and imposes a Penrose-approximation condition of the form \(\lambda^{-1/4}\sqrt{\log n_\star}\ll1\). It does not control an unbounded excited-mode number at fixed finite coupling or the inner Kasner completion.

## Every background multiplicity survives the planar limit

The quadratic current operator in a nontrivial background is not determined by a single four-point amplitude. Schematically, a tree-level background-field expansion takes the form

\[
\mathcal K_{JJ}[\bar h]
=\sum_{m=0}^{\infty}\frac1{m!}
\mathcal V^{\rm off}_{JJh^m}\cdot\bar h^m,
\]

with contractions and spacetime integrals understood. The vertices must be combined with exchange diagrams, other background fields, and mixing with massive string modes. On-shell amplitudes constrain this description but cannot be substituted term by term for an off-shell quadratic kernel. Field-redefinition ambiguities cancel only when the background and observable are treated consistently.

Canonical normalization makes the planar counting transparent. A sphere vertex with two probe states and \(m\) background gravitons scales as \(g_s^m\). A classical metric deformation of order one has canonical graviton amplitude \(\bar h_c=O(g_s^{-1})\). Therefore

\[
g_s^m\bar h_c^m=O(1)
\]

for every \(m\). Suppressing string loops does not suppress high background multiplicity. The four-point Virasoro–Shapiro function controls a fixed-multiplicity on-shell component, while the classical thermal background requires the whole resummation.

The same issue appears in a curvature expansion of the quadratic operator: terms schematically involving powers of \(\alpha'\mathcal R\) and \(\alpha'D^2\) are not ordered when the core has \(\alpha'\mathcal R=O(1)\) and arbitrarily large scaled probe frequency. Supersymmetry relates many coefficients but does not turn the displayed four-point function alone into the completed thermal background kernel.

## What core connection data would have to determine

When an exact linearized string description admits an inner/outer gluing formulation, its content can be expressed by a Dirichlet-to-Neumann operator. Let \(a\) be boundary current data and \(\phi\) all channel data on a matching surface. A quadratic gluing form has blocks

\[
\frac12
\begin{pmatrix}a&\phi\end{pmatrix}
\begin{pmatrix}
K_{bb}&K_{b\Sigma}\\
K_{\Sigma b}&K_{\Sigma\Sigma}+\mathcal D_{\rm core}
\end{pmatrix}
\begin{pmatrix}a\\\phi\end{pmatrix}.
\]

Eliminating \(\phi\) gives the exact algebraic Schur complement

\[
\boxed{
\mathcal K_{\rm boundary}
=K_{bb}-K_{b\Sigma}
(K_{\Sigma\Sigma}+\mathcal D_{\rm core})^{-1}K_{\Sigma b}.
}
\]

This formula is a conditional description of the data to compute, not an established finite-coupling representation for this unit. It displays why a bound on one elastic factor is insufficient: the full inverse and all mixed channels enter the current response. Possible denominator zeros and the behavior at large complex frequency must also be controlled.

The physical retarded response is fixed by the selected thermal problem and ingoing regularity. There is no new freely selectable reflection boundary condition at the future spacelike singularity. A core map used in complex WKB must be inherited from the analytically continued full problem. Flat-space S-matrix unitarity therefore cannot simply be imposed on that auxiliary complex connection map.

## Required analytic estimate

The missing bound concerns the complete boundary spectral remainder after any ordinary OPE sector has itself been continued. To illustrate its strength, suppose an exact separated contribution has the form

\[
g_\lambda(\nu)=e^{-\alpha_\lambda\nu}H_\lambda(\nu)
\]

and admits deformation onto a fixed complex ray, with all intervening residues and arcs controlled. A bound there of the form

\[
|H_\lambda(re^{i\theta})|
\leq C_\lambda(1+r)^{m_\lambda}
e^{-c_\lambda r\log r},
\qquad c_\lambda>0,
\]

would dominate the Fourier kernel's exponential growth on every compact time set. That tail would then be entire. No coupling-uniform \(c_\lambda\) is needed for this conclusion at each finite coupling. By comparison, a merely exponential bound supplies only a limited time domain, whose width must still be shown not to shrink along the coupling tail.

This is a sufficient analytic criterion, not an assumed form of the SYM spectrum. The exact forward identity, Regge behavior, single-soft theorem, and eikonal determinant provide no such bound on the fully glued current remainder. They also provide no controlled sequence of finite-coupling bounce poles. The remaining dynamical problem is the all-channel, all-background-insertion connection data in the string-scale region and its complex-frequency control.
