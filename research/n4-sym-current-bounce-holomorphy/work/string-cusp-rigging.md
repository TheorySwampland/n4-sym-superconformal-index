# Collective variation of the canonical cusp rigging

There is a valence-independent estimate for the actual puncture-coordinate variation of the complete-hyperbolic cusp section. After a controlled change of Beltrami representative, its holomorphic Schiffer vector has an explicitly bounded Fourier coefficient map with positive oscillator-level slack. This includes the even \(b\)-ghost correction to the rigged tangent; it does not silently replace that correction by the harmonic WP insertion.

The same calculation controls the derivative of a moving intrinsic cusp cutoff. Consequently the globally defined core dual \(F_\chi=\chi Q(Q^\dagger\chi Q)^{-1}\) has both collective derivative bounds previously established only for a frozen sampling chart. Conditional on a uniform invariant finite-action estimate for this diffuse hub, the canonical cusp-section pullback has an \(A^n\) density bound and an \(n!A^n\) integrated bound without counting charts or overlap faces.

This canonical section is not the fixed-length grafted section whose boundary obeys the exact hyperbolic BV sewing identity. The last section explains that distinction. The subsequent [grafted-rigging calculation](string-grafted-rigging.md) estimates the actual fixed-length rigging directly, using its forced harmonic-map interface equation, so it does not need a BV canonical transformation between these sections.

## Canonical coordinate and harmonic tangent

Fix disjoint standard cusp neighborhoods

\[
\{z_i=x_i+iy_i:x_i\in\mathbb R/\mathbb Z,\ y_i\geq Y\},
\qquad g_*=y_i^{-2}|dz_i|^2.
\tag{1}
\]

Here \(Y\) is one fixed sufficiently large constant, independent of valence. The standard embedded cusp-neighborhood theorem allows this choice simultaneously at all punctures. The canonical puncture coordinate is \(\zeta_i=e^{2\pi iz_i}\), unique up to a phase. These facts, and the canonical tangent-line metric, are described in [Wolpert, *Cusps and the family hyperbolic metric*, section 1](https://www.math.umd.edu/~swolpert/preprints/Cusps.pdf).

Let \(\mu\) be a harmonic WP tangent, represented as a real variation. On each cusp write

\[
\mu_i=y_i^2\overline{\phi_i(z_i)},\qquad
\phi_i(z_i)=\sum_{m\geq1}a_{im}e^{ik_mz_i},\qquad k_m=2\pi m.
\tag{2}
\]

The absence of a constant Fourier coefficient follows from the simple-pole puncture order of a holomorphic quadratic differential. We use

\[
\|\mu\|_{\rm WP}^2=\int_X|\mu|^2\,dA_*.
\tag{3}
\]

Passing between real and complex WP orthonormal conventions only changes fixed numerical constants.

Choose the harmonic marking of nearby complete metrics at the body point. Its first metric variation is trace-free. If \(z_t=z+t v+O(t^2)\) is the varying canonical cusp coordinate in that marking, its infinitesimal conditions are

\[
\partial_{\bar z}v=\mu,\qquad
\operatorname{Re}\left(\partial_zv+{iv\over y}\right)=0.
\tag{4}
\]

The second equation is the vanishing of half the hyperbolic divergence: \(\operatorname{div}_{g_*}v=2\operatorname{Re}\partial_zv-2\operatorname{Im}v/y\). It is needed to select the actual hyperbolically normalized cusp coordinate, rather than an arbitrary local solution of the Beltrami equation.

For a single coefficient \(a_m\), set

\[
P_m(y)={y^2\over k_m}+{y\over k_m^2}+{1\over2k_m^3}.
\]

Solving (4) mode by mode gives

\[
\boxed{
v_i(z)=c_i+i\sum_{m\geq1}
\left[
\overline{a_{im}}e^{-ik_m\bar z}P_m(y)
-{a_{im}\over2k_m^3}e^{ik_mz}
\right],\qquad c_i\in\mathbb R.}
\tag{5}
\]

For verification, \(P_m'-2k_mP_m=-2y^2\), so the first summand has \(\bar\partial\)-derivative \(y^2\overline{a_{im}}e^{-ik_m\bar z}\). Its hyperbolic divergence is canceled by the displayed holomorphic summand. Among periodic constant vectors, only a real translation has zero divergence. Thus (5) retains the phase freedom and excludes an independent imaginary constant, which would change the cusp scale.

The first-order harmonic normalization agrees with Wolpert's Theorem 5: the canonical line connection vanishes in the harmonic Beltrami chart centered at the surface. That is a pointwise gauge statement; the line has nonzero curvature and no global flat connection is being asserted.

## The full Schiffer representative

Denote the first, nonholomorphic summand in (5) by

\[
P_i(z)=i\sum_{m\geq1}\overline{a_{im}}e^{-ik_m\bar z}P_m(y).
\tag{6}
\]

Take a fixed smooth cutoff \(\psi(y)\) which is zero near \(Y\) and one on a smaller cusp neighborhood. The infinitesimal diffeomorphism \(\psi P_i\) changes the Beltrami representative to

\[
\mu_i^{\rm new}
=\mu_i-\bar\partial(\psi P_i)
=(1-\psi)\mu_i-(\bar\partial\psi)P_i.
\tag{7}
\]

It vanishes in the final coordinate disk. The remaining coordinate variation there is holomorphic:

\[
h_i=v_i-P_i
=c_i-{i\over2}\sum_{m\geq1}{a_{im}\over k_m^3}e^{ik_mz}.
\tag{8}
\]

The annular term in (7) is part of the tangent. Removing the primitive without this term would change the surface deformation. With the convention that the vertical rigging component is paired by \(b(h_i)\), the complete even antighost insertion is represented by the bulk pairing with \(\mu^{\rm new}\), together with the boundary pairing with (8), and its antiholomorphic counterpart. Changing the sign convention for a Schiffer vector changes both occurrences consistently and does not affect the estimate.

Choose the final puncture disk at height \(Y+s\), beyond the support transition in (7), and normalize its coordinate to

\[
w_i=e^{2\pi(Y+s)}e^{2\pi iz_i},\qquad |w_i|=1\quad\hbox{at }y_i=Y+s.
\tag{9}
\]

The holomorphic vector in this coordinate is

\[
W_i(w_i)=2\pi i\,w_i h_i
=2\pi i c_iw_i+
\sum_{m\geq1}B_{im}w_i^{m+1},
\qquad
B_{im}=\pi a_{im}k_m^{-3}e^{-k_m(Y+s)}.
\tag{10}
\]

Thus \(b(W_i)=2\pi i c_i b_0+\sum_{m\geq1}B_{im}b_m\) in the usual mode convention \(b(w)=\sum_m b_mw^{-m-2}\). The opposite chirality is retained in the real tangent.

## A uniform boundary map with positive level slack

Parseval and disjointness of the cusp ends give

\[
\sum_{i,m\geq1}|a_{im}|^2I_m(Y)\leq\|\mu\|_{\rm WP}^2,
\tag{11}
\]

where the integral is exact:

\[
I_m(Y)=\int_Y^\infty y^2e^{-2k_my}\,dy
=e^{-2k_mY}
\left({Y^2\over2k_m}+{Y\over2k_m^2}+{1\over4k_m^3}\right).
\tag{12}
\]

Fix an integer \(j\geq0\) and a level slack \(0<t<s\). From (10)–(12),

\[
\boxed{
\sum_{i,m\geq1}(1+m)^{2j}e^{2tk_m}|B_{im}|^2
\leq C_{Y,s,t,j}\|\mu\|_{\rm WP}^2.}
\tag{13}
\]

Indeed the coefficient-to-input-weight ratio before the polynomial factor is bounded by

\[
{\pi^2k_m^{-6}e^{-2k_m(Y+s)}e^{2tk_m}\over I_m(Y)}
\leq {2\pi^2\over Y^2}k_m^{-5}e^{-2k_m(s-t)}.
\tag{14}
\]

The supremum remains finite after multiplying by any fixed power of \(m\). Equation (13) is a direct-sum operator bound. It does not estimate each puncture separately and then pay a factor of \(n\).

The same use of (12) bounds the local primitive, its fixed-order jets on the transition annuli, and the new bulk representative:

\[
\sum_i\|P_i\|_{H^j(A_i)}^2
+\|\mu^{\rm new}\|_{L^2(X)}^2
\leq C_{Y,s,j}\|\mu\|_{\rm WP}^2.
\tag{15}
\]

Here the annuli \(A_i\) and their buffers have fixed height width. Differentiating a Fourier mode only introduces a fixed power of \(m\); using a buffer inside \(y>Y\) supplies the exponential margin. For the zero-order bulk estimate, the uncanceled core term is bounded directly by (3), and the remaining term is supported on the disjoint fixed transition annuli.

Let \(T\) be the map from the real WP tangent space to the weighted coefficient space in (13). For a WP orthonormal basis \(\{\mu_a\}_{a=1}^d\), \(d=2n-6\) at genus zero,

\[
T^\dagger T\leq CI_d,\qquad
TT^\dagger\leq CI,\qquad
\sum_a\|T\mu_a\|^2=\|T\|_{\rm HS}^2\leq Cd=O(n).
\tag{16}
\]

The fixed oscillator norm used for the \(b\)-ghost can absorb any fixed polynomial normalization of its modes using the slack in (13). This supplies the required collective estimate for the actual canonical-cusp rigging correction.

## The phase quotient

The constants \(c_i\) in (5) are not bounded by \(\mu\): an arbitrary chosen phase section can rotate arbitrarily fast. The relevant closed-string rigged moduli space, however, defines local coordinates modulo phases. Its standard semi-relative state space satisfies

\[
(L_0-\bar L_0)\Psi=0,\qquad
(b_0-\bar b_0)\Psi=0.
\tag{17}
\]

The first condition gives invariance under a phase rotation; the second annihilates contraction with its vertical tangent. Thus the full form is basic under this circle action, and (13) bounds the derivative of the actual quotient section. It is legitimate to set \(c_i=0\) at the point where the norm is evaluated. It would not be legitimate to claim a bounded derivative for every arbitrary global choice of phases. The phase quotient is part of the string-vertex geometry in [Costello–Zwiebach, section 1](https://arxiv.org/html/1909.00033#S1).

There is also a quantitative curvature statement, if a line-bundle formulation is preferred. Let \(E_i(\cdot,2)\) be the Eisenstein series at cusp \(i\). The canonical curvature formula and cusp expansion in Wolpert's Theorem 5 give

\[
\Omega_i(\bar\mu,\mu)={4\pi\over3}\int_X|\mu|^2E_i\,dA_*.
\tag{18}
\]

The sum satisfies a bound independent of the number of cusps:

\[
\sum_i\int_X|\mu|^2E_i\,dA_*\leq C_Y\|\mu\|_{\rm WP}^2.
\tag{19}
\]

For a proof, put \(E=\sum_iE_i\) and \(b=\sum_i\eta(y_i)y_i^2\), with a fixed cutoff supported in the disjoint cusp ends and equal to one far out. Since \((\Delta-2)y_i^2=0\), the source \((\Delta-2)b\) is supported on disjoint fixed annuli and has a uniformly bounded supremum. The cusp expansion gives \(E-b\to0\) at every cusp. The maximum principle for \(\Delta-2\) therefore bounds \(|E-b|\) by a fixed constant. On the core \(E\leq C_Y\), and in cusp \(i\), \(E\leq y_i^2+C_Y\). The positive Fourier modes in (2) imply

\[
\int_{y_i\geq Y}|\mu_i|^2y_i^2\,dA_*
\leq C_Y\int_{y_i\geq Y}|\mu_i|^2\,dA_*;
\tag{20}
\]

the ratio is the uniformly bounded ratio of the \(y^4\) and \(y^2\) exponential moments for \(k_m\geq2\pi\). Summing proves (19). This is a curvature estimate, not a construction of a flat phase connection.

## The actual moving core cutoff

Choose a scalar cutoff intrinsically by cusp height,

\[
\chi_X=1-\sum_i\eta(y_i),
\tag{21}
\]

where \(\eta\) changes from zero to one in fixed disjoint transition annuli. In a harmonic marking, differentiating the height gives

\[
\dot\chi_a=-\eta'(y_i)\operatorname{Im}v_{i,a}
\tag{22}
\]

on the \(i\)-th annulus. The real phase constant makes no contribution. The Fourier calculation above also bounds point evaluation of \(v_i\) and any fixed spatial derivative on such an annulus. The squared norm of this evaluation functional equals its sum of squares in a WP orthonormal basis. Hence

\[
\sup_X\sup_x\sum_a|\dot\chi_a(x)|^2\leq C,
\tag{23}
\]

and the corresponding fixed-order spatial-jet versions hold with their own constants. Disjointness of the transition annuli is essential: (23) is not a sum of independent bounds over all cusps. As multiplication operators, both square functions of \(\dot\chi_a\) are therefore bounded by \(CI\).

Let \(Q:E_X\to\mathcal H_X\) be the isometric beta-zero-mode inclusion, and put

\[
H=Q^\dagger\chi_XQ,\qquad
F_\chi=\chi_XQH^{-1}.
\tag{24}
\]

Choose the cutoff deep enough in the standard ends so that the established core observability estimate gives \(H\geq cI\). The fixed positive cusp Fourier order makes this possible uniformly in valence; the core is not reduced to the external collars excluded by [the collar-observability theorem](string-collar-obstruction.md).

In the horizontal zero-mode gauge at the point, the collective \(\dot Q_a\) estimates of [the frame-bridge calculation](string-frame-bridge.md#collective-harmonic-variation) apply. The exact derivative is

\[
\begin{split}
\dot H_a&=\dot Q_a^\dagger\chi Q+Q^\dagger\dot\chi_aQ+Q^\dagger\chi\dot Q_a,\\
\dot F_a&=(\dot\chi_aQ+\chi\dot Q_a)H^{-1}
-\chi QH^{-1}\dot H_aH^{-1}.
\end{split}
\tag{25}
\]

Applying both collective \(\dot Q\) bounds and (23) to each displayed product gives

\[
\boxed{
\sum_a\dot F_a^\dagger\dot F_a\leq CI_{E_X},\qquad
\sum_a\dot F_a\dot F_a^\dagger\leq CI_{\mathcal H_X},\qquad
\sum_a\|\dot F_a\|_{\rm HS}^2\leq C(n-2).}
\tag{26}
\]

No derivative of a partition of unity or moving sampling net occurs. The construction is intrinsic and basis equivariant: replacing \(Q\) by \(QU\) replaces \(F_\chi\) by \(F_\chi U\). Equation (26) is the covariant derivative bound on the odd-mode bundle, evaluated in a horizontal unitary frame at a point, rather than a claim that this bundle has one globally constant basis.

## Conditional global pullback estimate

The geometric estimates have a direct consequence for a genuine invariant finite hub density, provided its diffuse finite-action estimate is established. State this condition explicitly: use the hub (24) and the canonical cusp coordinate disks (9), assume the complete finite WZ density and its required smeared \(b,\beta\) source slots have coefficient norm at most \(A_0^n\), and assume their scalar determinant and puncture normalization have been matched to that same positive auxiliary norm. This is a condition on the actual invariant density, not merely its linear odd coefficient.

The tangent lift of the canonical section is the bounded direct-sum map consisting of the bulk representative (7) and the boundary coefficient (10). Equations (13) and (15) bound its operator norm. For its \(d=O(n)\) even antighost insertions, the induced map on the full exterior algebra has norm at most

\[
\prod_{a=1}^{d}\max(1,s_a)\leq\max(1,C)^d,
\tag{27}
\]

where \(s_a\) are its singular values. Thus the even rigging correction costs only an exponential factor. The moving-hub correction has the form \(dm^a\eta^\alpha\beta(\nabla_aF_\alpha)\). Its collective matrix condition is exactly (26), so the mixed exterior/Bargmann determinant estimate in [the frame-bridge note](string-frame-bridge.md#a-complete-mixed-polynomial-estimate) supplies another exponential factor. The full Berezinian and these derivative terms are included; one cannot substitute the frozen top odd coefficient alone.

Under the stated finite-density condition, the globally defined smooth pullback therefore obeys

\[
\|s_{\rm cusp,F_\chi}^*\Omega_n\|
\leq A_1^n\,dV_{\rm WP}.
\tag{28}
\]

Any external momentum factors already present in the assumed density must multiply both sides unchanged. This is a pointwise bound in orthonormal WP frames, so no number of charts, partition derivative, or Čech face count is introduced. For the punctured image \(\mathcal U_{0,n}(L)\) of the elementary bordered domain, the grafting homeomorphism counts each body surface once. Hence

\[
\int_{\mathcal U_{0,n}(L)}
\|s_{\rm cusp,F_\chi}^*\Omega_n\|
\leq A_1^n V_{0,n}(0)\leq n!A_2^n,
\tag{29}
\]

using the volume estimate already fixed in [the integrated metric-comparison calculation](grafted-metric-comparison.md#an-integrated-bound-without-a-grafting-jacobian). Equations (28)–(29) are conditional on the full diffuse-hub density and its invariant global realization. They prove that the canonical cusp rigging and the moving cutoff introduce no additional superexponential geometric cost.

## The remaining sewing comparison

The canonical cusp section used here and the fixed-length grafted section have different prescriptions. The former uses the complete metric \(g_*\) and its normalized cusp germ. The latter uses the bordered hyperbolic metric, its geodesic boundary of length \(L\), and arclength attachment of the flat coordinate cylinder, as specified in [Costello–Zwiebach, section 3.1](https://arxiv.org/html/1909.00033#S3.SS1). Pointwise comparison of these metrics does not identify their derivatives in rigged moduli.

In particular, the canonical cusp section over the elementary body domain has not been proved to satisfy the product rigging identity on a sewing face. A transfer to the fixed-length section requires an estimate of its actual boundary arclength germ or a bounded full rigging homotopy with sewing-face corrections. A bounded local solution of \(\bar\partial v=\mu\) alone supplies a gauge lift, but leaves a holomorphic boundary vector undetermined; (4) selected that vector only for the canonical cusp prescription. The later [forced grafting-interface calculation](string-grafted-rigging.md) supplies the direct derivative estimate, including its scale mode, and establishes the corresponding conditional body-section bound without this transfer.

For a Ramond face, any such transfer must also retain the restricted state space, \(\beta_0\) delta insertion, odd gluing coordinate and scalar normalization already derived in [the Ramond sewing calculation](ramond-sewing-kernel.md). A bound for the all-NS canonical section does not replace that sewing kernel.

The unconditional results here are (13), (19), and (26): the canonical rigging has a uniform boundary trace, the total puncture-line curvature is WP bounded, and the actual intrinsic cutoff dual has collective WP derivatives. The conditional consequence is the global section bound (29). The diffuse finite action and the odd hub's exact sewing compatibility remain separate, and the planar-current holomorphy proposition is not settled.
