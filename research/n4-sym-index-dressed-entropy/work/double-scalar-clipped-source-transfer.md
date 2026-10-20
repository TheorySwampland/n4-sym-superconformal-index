# Clipped current source transfer

Date: 2026-10-20. The complete clipped exceptional current has an exact Cauchy representation on a fixed physical source polydisc. The source-evaluation torus is not substituted for the inherited Leray cycle. Every singular pair factor, clipping face, endpoint distribution, and Fourier factor stays in a transferred current. This permits the actual signed-core source bound to be applied before any normal jet is expanded.

The transfer has no source-width dependence on component depth and introduces no factor \(D^J\) for a source jet of order \(J\). Its remaining quantitative input is an explicit dual norm of the transferred current. Neither the existence of the transfer nor convergence of the grouped current bounds that norm uniformly in the scalar regulator.

The stopped current and its physical slot count are accepted from [damping-side exceptional prism](double-scalar-damping-prism.md). The ambient signed-core source is supplied by [boundary row source](double-scalar-boundary-row-source.md). Its Hubbard–Stratonovich and filter inputs are [compact source decoupling](compact-source-hs.md) and [collective core filter](double-scalar-collective-core-filter.md). No homotopy, Fourier-sign, or core-boundary guard is changed here.

Use precisely the original closed central/complement sector representation of [sector support](double-scalar-sector-support.md). Its angular boundary coordinates at \(\pm\theta_a\), and its raw endpoint coordinates at \(\pm L\), remain in the central wedge. They therefore introduce no scalar pair divisor among themselves. No additional sharp angular boundary near the far phases is introduced. The transfer below adds no physical face; its Cauchy denominators are separated analytic probes on the existing current. The inherited fused endpoint packets remain in the singular operator.

## Fixed physical patch

Fix the real Fourier parameter, generic unexposed core parameters, and one inherited history, including all of its clipping and endpoint pieces. Its exceptional physical alphabet has size
\[
k\le4D.
\tag{1}
\]
Include the marked original-root anchors in this alphabet. A derivative at an anchor or a clipped endpoint must not be left as an unrecorded derivative of a moving patch center.

Use local physical logarithms \(Z=(Z_1,\ldots,Z_k)\), and choose a fixed center \(p\). Put \(w=Z-p\). The source reserve supplies radii
\[
0<r<s<R=c\beta
\tag{2}
\]
with fixed ratios, for example \(r=R/4\), \(s=R/2\), such that the current under consideration is supported in the closed polydisc \(P_r\), while the actual regular source has a holomorphic continuation to a neighborhood of \(\overline P_R\). Only the exceptional coordinates are varied. All unexposed core parameters stay fixed at this stage.

The source width is a physical coordinate condition. An independent change \(|w_a|<R\) changes a physical logarithmic ratio by at most \(2R\). It therefore consumes \(O(\beta)\) source reserve, independently of the number of slots or the depth of a capture tree. Equivalently, physical star coordinates about a component anchor give the same reserve. Independent edge coordinates of radius \(R\) need not do so: their accumulated displacement along a long tree is not the domain used here.

For a component whose anchor traverses a longer interval, use finitely many **fixed** physical patches. A smooth partition of unity multiplying the complete current gives an exact localization. If \(J_a=\chi_aJ\), then
\[
\sum_aJ_a=J
\tag{3}
\]
as currents, including endpoint derivatives, because \(\sum_a\chi_a=1\) on a neighborhood of their support. Derivatives of a cutoff, if present in \(J_a\), remain inside \(J_a\). This is localization of a distribution, not transport of an angular indicator through a contour.

The compact physical range can be covered by at most \((C/\beta)^{2k}\) such patches. This crude count is only \(\exp[O(D\log(1/\beta))]\). Norms of localized currents still have to be estimated; the patch count does not bound derivatives of the cutoff or of the current.

## Finite-parameter identity

First keep every scalar regulator and every polar excision radius finite. Let \(J_\varepsilon\) denote the complete finite-parameter functional on the patch. It includes the actual clipped chains, all of their endpoint and incidence pieces, the full singular kernel, and the raw Fourier factor. The regular source alone is denoted by \(F(w)\).

All integrations in \(J_\varepsilon\) are taken on the prescribed compact, clear chains. On a generic finite-parameter patch they have finite total variation. This fact is used for Fubini at fixed parameters; its size is not used as an estimate.

On the source torus
\[
\mathbb T_R=\{\zeta:\ |\zeta_a|=R,\ 1\le a\le k\},
\qquad
d\mu(\zeta)=\prod_{a=1}^k\frac{d\zeta_a}{2\pi i\zeta_a},
\tag{4}
\]
define the normalized Cauchy kernel
\[
\mathcal C_\zeta(w)
=\prod_{a=1}^k\frac{\zeta_a}{\zeta_a-w_a}.
\tag{5}
\]
The ordinary polydisc formula gives
\[
F(w)=\int_{\mathbb T_R}
F(\zeta)\mathcal C_\zeta(w)\,d\mu(\zeta),
\qquad w\in P_r.
\tag{6}
\]
Substitute (6) into the complete finite-parameter functional, before evaluating any residue or differentiating any clipped formula. Compact Fubini gives the exact identity
\[
\boxed{
J_\varepsilon[F]
=\int_{\mathbb T_R}
F(\zeta)\,H_\varepsilon(\zeta)\,d\mu(\zeta),
\qquad
H_\varepsilon(\zeta)=J_\varepsilon[\mathcal C_\zeta].
}
\tag{7}
\]

In physical logarithmic coordinates the source value in (7) is \(F_N(U,p+\zeta)\), understood as the logarithmic pullback of the original source; \(U\) denotes the unchanged unexposed physical slots. It is evaluated at all original \(N\) slots, with the same filter and source correlations.

No chain in the polar complement has been moved to \(\mathbb T_R\). The torus is an evaluation contour for a holomorphic function. In particular, it need not be homologous to a tree-edge Leray torus and need not satisfy the physical damping or clipping inequalities. Those conditions continue to belong to \(J_\varepsilon\), acting on (5), together with its Fourier factor. The source torus carries no newly introduced Fourier exponential.

If a fixed-parameter endpoint term has already been expressed as a finite-order distribution, (7) follows by continuity rather than by ordinary measure Fubini. All of its derivatives act on \(\mathcal C_\zeta\). One does not differentiate an isolated clipping indicator or extend an inherited clipped anchor interval.

For example a completed contribution containing an endpoint functional \(\delta_b'\) is transferred by \(\delta_b'[\mathcal C_\zeta]=-\partial_b\mathcal C_\zeta(b)\). Discarding it because the ordinary clipped integral has measure-zero support at \(b\) would change both sides of (7).

## Grouped tube limit

The identity survives the accepted grouped-current limit under either of the following precise sufficient conditions:

* \(J_\varepsilon\) converges as a distribution or current with a common compact support inside \(P_r\).
* Each \(J_\varepsilon\) is continuous on the Banach space \(A(\overline P_s)\) of functions holomorphic in \(P_s\) and continuous on its closure, and \(J_\varepsilon[f]\) converges for every \(f\) in that space.

For the second formulation, uniform boundedness gives
\[
\sup_\varepsilon
\|J_\varepsilon\|_{A(\overline P_s)^*}<\infty.
\tag{8}
\]
The family \(\{\mathcal C_\zeta:\zeta\in\mathbb T_R\}\) is compact in \(A(\overline P_s)\). Thus pointwise convergence of these functionals and (8) imply
\[
H_\varepsilon\longrightarrow H_J,
\qquad
H_J(\zeta)=J[\mathcal C_\zeta],
\tag{9}
\]
uniformly on \(\mathbb T_R\). Passing to the limit in (7) gives
\[
\boxed{
J[F]
=\int_{\mathbb T_R}F(\zeta)H_J(\zeta)\,d\mu(\zeta).
}
\tag{10}
\]
The distributional formulation gives the same conclusion by continuity on the compact smooth family (5).

This argument needs convergence of the **complete** functional on a neighborhood of analytic tests. Convergence only on the single physical source, on separately specialized residues, or on individual fixed anchor fibers is insufficient. No assertion of uniform total variation of the shrinking Leray tubes is needed.

The constant supplied by uniform boundedness in (8) is qualitative. It can contain the entire unresolved dense-kernel loss. It cannot be substituted for the desired explicit \(\exp[O(D^2)]\)-type current allowance.

## Actual Banach source

The source factor in (10) can be Banach valued. Let \(\mathcal B\) be the space in which the actual signed pole-cleared core and remaining regular factors have a uniform bound, and suppose
\[
F\in\operatorname{Hol}(P_R;\mathcal B),
\qquad
\sup_{\overline P_R}\|F\|_{\mathcal B}\le M_{\rm src}.
\tag{11}
\]
For a scalar current \(J\), formula (10) is then a Bochner integral in \(\mathcal B\), and
\[
\|J[F]\|_{\mathcal B}
\le M_{\rm src}
\int_{\mathbb T_R}|H_J(\zeta)|\,|d\mu(\zeta)|.
\tag{12}
\]

There is also a direct operator-valued version. Suppose the complete remaining current \(\mathfrak J\) is a continuous linear map from \(A(\overline P_s;\mathcal B)\) to a Banach output space \(\mathcal E\). Define its transferred symbol by
\[
\mathsf H_{\mathfrak J}(\zeta)b
=\mathfrak J[\mathcal C_\zeta b],
\qquad b\in\mathcal B.
\tag{13}
\]
Whenever this is a bounded operator \(\mathcal B\to\mathcal E\), the same finite-parameter identity and continuous limit give
\[
\boxed{
\mathfrak J[F]
=\int_{\mathbb T_R}
\mathsf H_{\mathfrak J}(\zeta)F(\zeta)\,d\mu(\zeta),
\qquad
\|\mathfrak J[F]\|_{\mathcal E}
\le M_{\rm src}\,\mathcal N_R(\mathfrak J),
}
\tag{14}
\]
where the exact remaining dual norm is
\[
\boxed{
\mathcal N_R(\mathfrak J)
=\int_{\mathbb T_R}
\|\mathsf H_{\mathfrak J}(\zeta)\|_{\mathcal B\to\mathcal E}
\,|d\mu(\zeta)|.
}
\tag{15}
\]
For the limit, bounded convergence in operator norm is sufficient; a scalar or finite-parameter version can instead be retained until the actual paired integral is formed. Weak convergence alone does not imply convergence of the operator norms in (15).

The [boundary row source](double-scalar-boundary-row-source.md) interface places the \(O(D)\) uncleared boundary rows in \(\mathfrak J\), while its pole-cleared analytic minors form the Banach source in (11). This ordering matters. An arbitrary pointwise supremum of the raw \(e^{R_N}\) is not the signed-core bound, and an arbitrary parameter-dependent multiplier of a signed core is not automatically a bounded operator in (15).

## Original Gaussian source and filter

Apply the original Gaussian source representation before any source jet is expanded. At finite mode cutoff it is an entire, exact identity. The Cauchy transfer changes only the evaluation points of at most \(k\) exceptional physical field values. On the ambient source torus they obey the same one-body field norm \(X\), up to a fixed change of annular width:
\[
\left|\exp\!\left(\sum_{a=1}^{k}\Phi(p_a+\zeta_a)\right)\right|
\le e^{CkX}.
\tag{16}
\]
The original unexposed field values and all original Gaussian correlations remain present. Combined with the signed-core field coefficient \(O(f)X\), \(f=O(D)\), the surviving coefficient is \(O(D)X\), rather than \(O(N)X\).

If \(X\le Y=\sum_jc_j|G_j|\) is the Gaussian majorant and \(\sum_jc_j=s\), then the accepted bound
\[
\mathbf E e^{tY^2}\le(1-ts^2)^{-1},
\qquad ts^2<1,
\tag{17}
\]
shows that a source factor \(e^{C X^2+C D X}\) has Gaussian allowance
\[
\exp[C(1+D^2s^2)]
\tag{18}
\]
when the physical coefficient scale makes \(s^2\) sufficiently small. This is the usual \(s^2=O(\epsilon_\beta)\) allowance. It has no dependence on capture depth or on a chosen tree-edge derivative expansion.

At fixed finite rank and finite tube parameters, Gaussian Fubini follows from the compact majorant \(e^{C N Y}\); this is used only to justify equality, not as the sparse estimate. The summable physical coefficient weights then permit the infinite-mode limit on the same fixed source neighborhood. The quantitative estimate is (16)–(18), paired with the signed-core theorem.

For the filter, retain all \(k\le4D\) exceptional slots in
\[
Q_N=1-\frac{p_1p_{-1}}{N^2}
=-A_+-A_--A_+A_-.
\tag{19}
\]
Its denominator remains \(N^2\). On the ambient torus the physical annulus remains bounded, so the collective bounds are still
\[
d_\pm\le C\bigl(L_0+\beta+k/N\bigr).
\tag{20}
\]
Choose the same fixed collective plateau radii as in the accepted filter theorem. The actual signed source has its original factor \(1+144e^{-c_0K/2}\), and its filter-removal difference has factor \(144e^{-c_0K/2}\), uniformly on the whole source torus. Equations (12) or (14) transfer these factors unchanged to the completed pairing. No filter coefficient norm and no \(K^J\) from a source-jet expansion is introduced.

## Jet interpretation and remaining norm

For orientation, if a local scalar current has the normalized physical-coordinate expression
\[
J[F]=\sum_\alpha a_\alpha
\frac{\partial^\alpha F(0)}{\alpha!},
\tag{21}
\]
then
\[
H_J(\zeta)=\sum_\alpha a_\alpha\zeta^{-\alpha},
\qquad
\mathcal N_R(J)
\le\sum_\alpha|a_\alpha|R^{-|\alpha|}.
\tag{22}
\]
The source contributes \(R^{-J}=(C/\beta)^J\) at total order \(J\). A factor \(D^J\) from expanding many tree-edge derivatives is not part of the source estimate. If large coefficients occur in the actual current, they remain in the exact symbol \(H_J\) and must be controlled there. Equation (22) is an optional upper bound; cancellation in \(H_J\) may make it wasteful.

Even without expanding jets, (5) has the elementary bound
\[
\sup_{w\in P_r,\ \zeta\in\mathbb T_R}
|\mathcal C_\zeta(w)|
\le(1-r/R)^{-k}=e^{O(D)}.
\tag{23}
\]
This makes the source-width independence explicit. It does not bound \(J[\mathcal C_\zeta]\) by the same number: a signed polar functional need not have bounded measure norm.

The concrete remaining task is to bound (15), summed over the inherited histories and fixed patches, with the full kernel and endpoint distributions still combined. The expected useful allowance has only \(O(D^2\log(1/\beta))\) and \(O(D\log N)\) logarithmic costs, together with the already specified normalized Fourier growth. That allowance is not proved by the present transfer.

What is established is an exact source interface for the actual clipped current: the source is evaluated on a constant-width physical polydisc, the signed-core and original Gaussian bounds can be used in their proper Banach norm, the high-degree filter keeps its plateau factor, and every unresolved polar or endpoint cost is located in a specific current symbol rather than hidden in a source derivative.
