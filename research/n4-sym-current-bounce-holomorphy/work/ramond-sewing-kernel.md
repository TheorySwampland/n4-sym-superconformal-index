# Ramond odd normalization and the sewing kernel

The long-cylinder conditioning loss identified in [the frame sewing calculation](string-frame-sewing.md) cancels in the complete odd sewing insertion. The normalized odd tangent rescales the supercurrent and antighost functional by the same factor, while the commuting delta function transforms inversely. The cancellation also holds when that normalization depends on the cylinder length: its extra differential term is killed by \(\beta_0\delta(\beta_0)=0\).

In the previously specified restricted Type-II formulation, the resulting sewing kernel has a uniform weighted endpoint bound at a fixed-length face. On the whole massive sector it has exponential cylinder-length decay on a common complex momentum tube; integrating the cylinder gives the ordinary massive denominator. A fixed-length face and the cylinder top form have different finite ghost-zero-mode contractions, which are retained below.

These results address an actual Ramond sewing factor. They do not equate arbitrary cusp/Quillen determinant normalizations with cylinder Fock conventions, construct a global BV cycle, or control the massless long-cylinder integral.

## Odd pushforward on a cylinder

In a cylinder coordinate with angular period \(2\pi\), let \(T>0\) be its dimensionless length. The constant Ramond gravitino modulus \(\eta\) contributes the pseudoform factor

\[
\exp[-T(\eta G_0+d\eta\,\beta_0)].
\tag{1}
\]

Here \(d\eta\) is even. [Witten, section 6.1.4](https://arxiv.org/html/1209.5461#S6.SS1.SSS4) derives this expression and its odd pushforward. Algebraically, integrating \(\eta\) gives \(T G_0\), while integrating its even differential gives \(\delta(T\beta_0)=T^{-1}\delta(\beta_0)\). With the fixed orientation sign understood,

\[
\boxed{\int d\eta\,D(d\eta)\,
e^{-T(\eta G_0+d\eta\beta_0)}
=G_0\delta(\beta_0).}
\tag{2}
\]

There is no leftover power of \(T\). For closed strings, each Ramond chirality supplies its own factor; the RR cylinder has both of them. The even length and twist supply the usual antighost zero modes and level-matching projection, as in that paper's section 6.2.2.

The constant-density coordinate \(\eta\) is singular at a zero-length face. The geometrically finite odd shift is \(\alpha=T\eta\), and (2) is already expressed in the corresponding nonsingular sewing insertion. A fixed-length boundary kernel should not be defined by setting \(T=0\) inside the unintegrated constant-density expression (1).

## Cancellation of the canonical zero-mode rescaling

In a cylinder of circumference \(L\) and physical conformal length \(T_{\rm cyl}\), the constant dual mode has norm proportional to \(\sqrt{LT_{\rm cyl}}\). Let \(s(T)>0\) denote the chosen conversion factor, with that asymptotic behavior, and put

\[
B=s\beta_0.
\]

If the corresponding normalized odd coordinate is \(\zeta\), so \(\alpha=s\zeta\), its tangent profile is also multiplied by \(s\). Hence its supercurrent insertion is \(G_{\rm can}=sG_0\), and

\[
\boxed{
G_{\rm can}\delta(B)
=sG_0\delta(s\beta_0)
=G_0\delta(\beta_0).}
\tag{3}
\]

The small residue row in the canonically normalized antighost analysis is therefore not an additional factor in the physical sewing kernel. Keeping the delta function while omitting the matching supercurrent rescaling would produce a false length dependence.

This remains true at the pseudoform level when \(s\) varies with the even modulus. Since

\[
d\alpha=s\,d\zeta+s'\zeta\,dT,
\]

the transformed exponent contains the additional term \(-s'\zeta\,dT\,\beta_0\). Its pushforward is proportional to

\[
\frac{s'}s\,dT\,\beta_0\delta(\beta_0)=0.
\tag{4}
\]

Thus scalar normalization transport produces no omitted length-direction correction.

The same calculation applies to an invertible even matrix change of several odd gluing coordinates, \(\alpha=S(m)\zeta\). Both their antighost and supercurrent vectors transform by \(S^T\). The delta functions contribute \((\det S)^{-1}\), the top odd supercurrent product contributes \(\det S\), and every term involving \(dS\) carries a component of \(\beta\) against \(\prod_{j=1}^k\delta(\beta_j)\) and vanishes. This addresses normalization changes within a fixed gluing tangent span. It does not identify two frames differing by exact worldsheet representatives and the associated nilpotent even-coordinate shift.

The zero-mode BPZ measure makes the same compensation explicit. In a \(\beta_0\)-coordinate representation, the two dual Ramond ground factors may be represented by \(1\) and \(\delta(\beta_0)\), normalized by their pairing. Under \(B=s\beta_0\),

\[
d\beta_0=s^{-1}dB,
\qquad \delta(\beta_0)=s\delta(B),
\qquad \int d\beta_0\,\delta(\beta_0)=1.
\tag{5}
\]

Renormalizing the new zero-mode vacua independently while discarding either factor in (5) would change the determinant-line convention. Equations (2)–(5) identify the combined odd/zero-mode factor, not an equality of arbitrary separate hyperbolic scalar determinants.

## Restricted Type-II endpoint convention

Use exactly the restricted formulation of [the massive Ramond exchange theorem](ramond-kinetic-source.md), with

\[
\mathcal G=X\bar X,\qquad
\mathcal Y=Y\bar Y,\qquad
\Omega(U,V)=\omega(U,\mathcal YV),
\qquad \mathcal G\mathcal Y\mathcal G=\mathcal G.
\tag{6}
\]

The bare endpoint covector \(S\) has picture \((-3/2,-3/2)\); its restricted vector is \(\mathcal GS\). The exact source identity is

\[
\Omega(\mathcal GS,V)=\omega(S,V)
\tag{7}
\]

for restricted \(V\). It removes the inverse-picture operator only in the correctly contracted functional. An unrestricted inverse picture-changing map is not being bounded.

On flat Euclidean momentum \(p\), with total RR oscillator grade \(N\), use

\[
L_N(p)=L_0^+=N+\frac{\alpha'}2p^2,
\qquad M_N^2=\frac{2N}{\alpha'}.
\tag{8}
\]

The standard RR ground weights in one chirality are \(-1\) from \(c_1\), \(3/8\) from picture \(-1/2\), and \(5/8\) from the matter spin field, summing to zero. Thus (8) retains the complete ground-weight convention; no extra cylinder vacuum exponent is silently omitted. Fixed overall BPZ and antighost normalization constants are kept in the pairing bounds below.

Write the bare source in its two superghost zero-mode variables as \(S=\sum_{k,l\geq0}\beta_0^k\bar\beta_0^l S_{kl}\), in the fixed normalized coefficient convention. Define the finite endpoint norm

\[
\boxed{
\|S\|_t^2
=\sum_{N\geq0}e^{2tN}
\sum_{k,l=0}^1\|S_{kl,N}\|_{\rm aux}^2,
\qquad t>0.}
\tag{9}
\]

This is the norm of the finite zero-mode data seen by sewing. It is not a claim that the unrestricted grade-zero Ramond partition sum is finite.

## Face and cylinder are different contractions

Let \(U_{T,\varphi}=e^{-TL_0^+}e^{i\varphi L_0^-}\). Before imposing level matching, twist averaging is a norm-one projection. After the conventional finite \(bc\) zero-mode contraction, the restricted fixed-length sewing bilinear is

\[
\boxed{
\mathcal B_{\rm face}(T,\varphi)
=\Omega(\mathcal GS_1,U_{T,\varphi}\mathcal GS_2)
=\omega(S_1,U_{T,\varphi}\mathcal GS_2).}
\tag{10}
\]

The cylinder top form additionally contains the antighost associated with its length:

\[
\boxed{
\mathcal B_{\rm tube}(T,\varphi)
=\omega(S_1,b_0^+U_{T,\varphi}\mathcal GS_2).}
\tag{11}
\]

The full-space presentation also includes \(b_0^-\) and twist projection. In the already constrained presentation \(b_0^-=L_0^-=0\), \(\omega\) includes \(c_0^-\); appending another \(b_0^-\) directly to constrained endpoint states would be incorrect. Equations (10)–(11) use the same convention as the preceding kinetic theorem.

The zero-mode operator has the explicit structure

\[
X=-\delta(\beta_0)G
+\tfrac12\bigl(\gamma_0\delta(\beta_0)
+\delta(\beta_0)\gamma_0\bigr)b_0^+.
\tag{12}
\]

At a fixed-length face there is no outside \(b_0^+\). Formula (12) and its barred partner use all four endpoint coefficients \(S_{kl}\), \(k,l\leq1\), and can produce the corresponding finite \(\gamma_0,\bar\gamma_0\) output degrees. The cylinder top form is simpler: its outside \(b_0^+\) kills every term in \(X\bar X\) containing its own \(b_0^+\). Both endpoints then reduce to \(S_{00}\), giving the familiar \(b_0^+\delta(\beta_0)\delta(\bar\beta_0)G\bar G\) numerator.

This distinction prevents importing the \(S_{00}\)-only propagator formula into a fixed-length BV face. The restricted operator in (12) is the one specified in [Kunitomo, sections 2–4](https://arxiv.org/html/2106.07917). Its cylinder contraction agrees with [Kunitomo–Sugimoto, equation (2.39)](https://arxiv.org/html/1911.04103#S2.SS3) and with the geometric odd pushforward after the length antighost is retained. No off-shell equality with an arbitrary contour-PCO convention is assumed.

## Uniform heat-kernel estimate

The already proved flat supercurrent estimate gives, at each grade,

\[
\|Gv_N\|+\|\bar Gv_N\|
\leq C(1+\sqrt{\alpha'}|p|)(1+N)^3\|v_N\|.
\tag{13}
\]

The finite zero-mode matrices in (12) are bounded. Thus both (10) and (11) have the sufficient grade-wise kernel bound

\[
C(1+\sqrt{\alpha'}|p|)^2(1+N)^6.
\tag{14}
\]

Let \(p=x+iy\) and remove the whole massless grade, including its auxiliary and gauge components, when a long-cylinder estimate is needed. The first strictly massive level is \(N_*=2\). Define

\[
\rho(p)=N_*+\frac{\alpha'}2(|x|^2-|y|^2),
\qquad
M_6(s)=\sup_{N\geq0}(1+N)^6e^{-sN}<\infty.
\tag{15}
\]

For endpoint weights \(t_1,t_2>0\), grade-wise Cauchy–Schwarz gives

\[
\boxed{
|\mathcal B_{{\rm face/tube},M}(T,\varphi;p)|
\leq C M_6(t_1+t_2)
(1+\sqrt{\alpha'}|p|)^2e^{-T\rho(p)}
\|S_1\|_{t_1}\|S_2\|_{t_2}.}
\tag{16}
\]

The estimate includes the complete oscillator degeneracy through the Hilbert endpoint norms. It is not a trace bound. Twist multiplication has unit norm, and integrating \(d\varphi/(2\pi)\) cannot enlarge it.

On the common tube

\[
|y|^2\leq\theta\frac{2N_*}{\alpha'},
\qquad 0<\theta<1,
\]

\[
\rho(p)\geq(1-\theta)N_*+\frac{\alpha'}2|x|^2>0.
\tag{17}
\]

Hence (16) is uniform for every \(T\geq0\) and decays exponentially along every massive cylinder. At \(T=0\), the same bounded sewing statement holds without removing grade zero: the positive endpoint weights absorb the supercurrent polynomial, and the finite zero-mode reduction still applies. No inverse oscillator weight is assigned to an unrestricted zero-mode tower.

Integrating the **tube** contraction, rather than the face contraction, gives

\[
\int_0^\infty e^{-TL_N(p)}dT
=\frac1{N+\alpha'p^2/2},
\tag{18}
\]

with absolute bound from (16) proportional to \(1/\rho(p)\). This recovers the denominator and source normalization of [the massive Ramond exchange](ramond-kinetic-source.md). If a proper spacetime denominator \(p^2+M_N^2\) is used, its sources must still include the conversion \(\sqrt{2/\alpha'}\); the cylinder calculation does not remove that factor.

The massless long-cylinder integral is deliberately excluded. Its infrared behavior is not controlled by the positive massive estimate (17), even though its fixed-face contraction is finite.

## A specified sewing tree

The estimate extends from two particular sources to Hilbert tensors with an internal Ramond leg and arbitrary remaining external legs. Each edge contracts two internally weighted Hilbert legs with the bounded kernel in (16). The norm of a partial contraction is at most the kernel operator norm times the two tensor Hilbert norms; no independent degeneracy trace is introduced.

For a specified stable genus-zero tree with \(n\) remaining external legs and \(E\) internal edges,

\[
E\leq n-3,\qquad
\sum_v n_v=n+2E\leq3n-6.
\tag{19}
\]

If the endpoint vertex tensors obey \(A^{n_v}\) bounds with a common positive weight on every leg, fixed face-sewing constants therefore preserve \(e^{C n}\). Every edge uses only the weights on its own two internal legs; the remaining external weight is unchanged. For massive integrated edges in the tube (17), the additional denominators are bounded by a fixed constant when \(\theta<1\) is fixed.

Momentum polynomials must be retained:

\[
\prod_{e=1}^{E}(1+\sqrt{\alpha'}|p_e|)^2.
\tag{20}
\]

They can be absorbed only with an available endpoint Gaussian margin or a separately proved momentum convolution estimate. In the special configuration with only two nonzero probe momenta and zero background momenta, every edge momentum is \(0\) or \(\pm p\), so (20) is a fixed factor per edge. This statement neither sums over all labeled trees nor controls massless factorization regions.

## Normalization and sewing scope

The apparent \(T^{-1/2}\) frame defect is resolved for the actual odd pushforward: its supercurrent/delta/Berezinian combination is exactly invariant. Standard BPZ zero-mode pairing retains the compensating measure in (5), and the restricted source contraction supplies a concrete bounded fixed-face kernel and massive long-cylinder kernel.

This result does not prove that the canonical hyperbolic determinant and puncture conventions used for the earlier local vertex majorants already match the cylinder Fock trivialization with a bounded sewing factor. That separate comparison must include every scalar and ground-state normalization. It also does not replace finite-superdensity transition terms between different worldsheet representatives by the simpler linear rescaling considered here.

The new bound removes the specific odd-normalization obstruction from the sewing program and supplies a level-summed kernel for a specified Ramond contraction. A globally compatible BV integration chain, its vertical corrections, massless regions, and the curved physical-current map remain beyond it. No finite-coupling bounce verdict is inferred.
