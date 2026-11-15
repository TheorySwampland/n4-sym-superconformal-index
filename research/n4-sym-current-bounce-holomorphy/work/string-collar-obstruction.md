# Collar observability and a common hub for the odd frame

This note establishes a limitation of a proposed global odd-frame construction on the actual genus-zero elementary hyperbolic vertex. A frame supported only in the external coordinate cylinders and fixed inward collar bands cannot have a valence-independent inverse bound. On an explicit sequence of elementary surfaces, the restriction of normalized global beta zero modes to those collars has singular values

\[
s_m\leq C_L\frac{m}{n},\qquad 1\leq m\leq c_Ln.
\tag{1}
\]

In particular, every normalized collar-supported dual frame has operator norm at least \(c_Ln\). This is an actual observability obstruction, not a failure of global splitting of all-NS supermoduli or a proof of excessive growth of the integrated string vertex. The lower inverse ladder supplied by (1) has only exponential determinant size.

A separate elementary chain identity explains what a controlled global reference frame would accomplish: all higher vertical chains can be replaced by paths through that common frame. Neither the collar construction excluded here nor the already established pairwise frame bridge supplies the remaining global chain-mass estimate. The bounded intrinsic core-cutoff right inverse remains a possible reference frame, but its diffuse finite-action and collision estimate is a separate open step.

## Domain and fixed collar

Fix \(0<L\leq2\operatorname{arsinh}1\). Let \(X\) be a genus-zero punctured hyperbolic surface with \(n\) NS punctures. Use the complete curvature-minus-one metric \(g_*\) and the closed spin Dolbeault domains of [the ghost-measure calculation](string-ghost-measure.md#uniform-negative-weight-inverse). The beta zero-mode space is

\[
E_X=H^0_{(2)}(X,K^{3/2}),\qquad \dim E_X=n-2.
\tag{2}
\]

The notation includes the NS parabolic order: the allowed local beta fields have the usual simple-pole behavior at a puncture. It does not impose regularity of an untwisted compact-surface \(K^{3/2}\) section across the puncture.

Apply the fixed-length inverse grafting map to obtain the bordered surface \(S_X(L)\). Denote by \(g_0\) the metric equal to its hyperbolic metric on the bordered core and the flat circumference-\(L\) metric on the attached semi-infinite cylinders. Let \(\mathcal C_L\) consist of every external coordinate cylinder and an inward band of a fixed proper width \(\delta_L\) along each boundary. The width is fixed independently of \(n\); the assertion concerns collars, not growing neighborhoods that exhaust the core.

The [grafted metric comparison](grafted-metric-comparison.md) gives

\[
g_*\leq g_0
\tag{3}
\]

on the entire grafted surface. Every point of a coordinate cylinder lies on a peripheral loop of \(g_0\)-length \(L\), and therefore of \(g_*\)-length at most \(L\). Thus its complete-metric injectivity radius is at most \(L/2\). An inward-band point has complete-metric distance at most \(\delta_L\) from such a loop. Since injectivity radius is 1-Lipschitz,

\[
\operatorname{inj}_{g_*}(y)\leq B_L:=L/2+\delta_L,
\qquad y\in\mathcal C_L.
\tag{4}
\]

This uses all of the infinite coordinate cylinders, not a truncation at a chosen cusp height.

## An elementary surface with a large central disk

Let \(Q_n\) be the regular ideal hyperbolic \(n\)-gon and let \(X_n\) be its double across its sides, for \(n\geq4\). The result is a smooth complete hyperbolic sphere with \(n\) cusps. The disk about the center of either copy with radius

\[
r_n=\operatorname{arcosh}\!\left(\csc\frac{\pi}{n}\right)
=\log n+O(1)
\tag{5}
\]

is embedded. Formula (5) follows from the right ideal triangle between the polygon center, a side midpoint, and an adjacent ideal vertex.

These surfaces have a uniform lower systole bound. The systole of a doubled ideal polygon is twice its orthosystole, and the regular polygon has orthosystole \(2\operatorname{arcosh}(2\cos(\pi/n))\). Hence

\[
\operatorname{sys}(X_n)
=4\operatorname{arcosh}\!\left(2\cos\frac{\pi}{n}\right)
\geq4\operatorname{arcosh}\sqrt2
>2\operatorname{arsinh}1.
\tag{6}
\]

The double/orthosystole identity and the explicit regular-polygon value are proved respectively in Corollary 3.4.10 and Theorem 4.2.11 of [Samuel Dobchies, *L’orthosystole de polygones idéaux*](https://umontreal.scholaris.ca/server/api/core/bitstreams/b493e164-1ac2-47ac-b955-cecf781fc4bd/content), 2025 ([persistent identifier](https://doi.org/10.71781/218)).

The inverse-grafted bordered surface \(S_{X_n}(L)\) lies in the elementary systolic region. Indeed, an essential nonperipheral core curve has \(g_0\)-length at least its \(g_*\)-length, and the infimum of the latter in its homotopy class is at least (6). Its geodesic boundary components already have prescribed length \(L\). The fixed-length grafting homeomorphism and elementary condition are those of [Costello–Zwiebach, section 3](https://arxiv.org/html/1909.00033#S3); no comparison of the two Weil–Petersson Jacobians is needed here.

Let \(x_n\) be the polygon center. The embedded disk gives \(\operatorname{inj}(x_n)\geq r_n\). Combining this with (4),

\[
d_{g_*}(x_n,\mathcal C_L)\geq r_n-B_L.
\tag{7}
\]

In particular, a beta field can be concentrated in a disk whose radius grows like \(\log n\), while every external collar stays outside it. This occurs on actual elementary surfaces, with no short closed geodesic degeneration.

## A holomorphic beta field concentrated away from the collar

The negative-weight estimate from [the ghost-measure calculation](string-ghost-measure.md#uniform-negative-weight-inverse) states

\[
D_\gamma^\dagger D_\gamma\geq\tfrac12,
\qquad D_\gamma=\bar\partial_{K^{-1/2}}.
\tag{8}
\]

Serre antiunitary duality in the specified complete \(L^2\) domains identifies this operator with \(D_\beta D_\beta^\dagger\), where \(D_\beta=\bar\partial_{K^{3/2}}\). Consequently

\[
R_\beta=D_\beta^\dagger
(D_\beta D_\beta^\dagger)^{-1},\qquad
D_\beta R_\beta=1,\qquad
\|R_\beta\|\leq\sqrt2.
\tag{9}
\]

There is no beta-cokernel obstruction to correcting the compactly supported local field below. Beta zero modes lie in the kernel of \(D_\beta\), which is precisely the space that this correction constructs.

On the embedded disk choose a Poincaré coordinate

\[
g_*={4|dz|^2\over(1-|z|^2)^2}.
\tag{10}
\]

Fix the metric convention in which the squared \(K^{3/2}\)-norm integrates as \(\tfrac12|f(z)|^2(1-|z|^2)\,dx\,dy\). The local holomorphic section \(e=(dz)^{3/2}\) then obeys

\[
\|e\|_{\mathbb D}^2={\pi\over4},\qquad
\|e\|_{\mathbb D\setminus B_R}^2
={\pi\over4}\operatorname{sech}^4(R/2)
\leq C e^{-2R}.
\tag{11}
\]

Any fixed alternative normalization changes only constants. Choose a radial smooth cutoff \(\chi_R\) equal to one on \(B_{R-1}\), zero outside \(B_R\), with bounded hyperbolic gradient. Extend \(\chi_Re\) by zero to \(X_n\). From (11),

\[
\|D_\beta(\chi_Re)\|\leq C e^{-R}.
\tag{12}
\]

The corrected section

\[
q_R=\chi_Re-R_\beta D_\beta(\chi_Re)
\tag{13}
\]

is a global holomorphic \(L^2\) beta field. Equations (9)–(12) give a norm bounded below by a positive constant for sufficiently large \(R\), and

\[
\|q_R\|_{X_n\setminus B_R}\leq C e^{-R}.
\tag{14}
\]

Choose \(R=r_n-B_L-2\). Equations (5), (7), and (14), after normalization, give

\[
q_n\in E_{X_n},\qquad
\|q_n\|=1,\qquad
\|q_n\|_{\mathcal C_L}\leq {C_L\over n}.
\tag{15}
\]

Finitely many small valences can be omitted; the obstruction is asymptotic.

## A singular-value ladder

The construction supplies more than one nearly invisible direction. The disk monomials

\[
e_k=\sqrt{{2(k+1)(k+2)\over\pi}}\,
z^k(dz)^{3/2},\qquad k\geq0,
\tag{16}
\]

form an orthonormal family on the full disk. Setting \(t_R=\tanh^2(R/2)\), direct integration gives

\[
\begin{split}
\|e_k\|_{\mathbb D\setminus B_R}^2
&=(k+1)(k+2)\int_{t_R}^1t^k(1-t)\,dt\\
&\leq{(k+1)(k+2)\over2}
\operatorname{sech}^4(R/2).
\end{split}
\tag{17}
\]

The radial cutoff preserves angular orthogonality both for its tail and for its Dolbeault derivative. Thus, on \(V_m=\operatorname{span}(e_0,\ldots,e_{m-1})\),

\[
\|(1-\chi_R)v\|_{\mathbb D}
+\|D_\beta(\chi_Rv)\|
\leq C m e^{-R}\|v\|_{\mathbb D}.
\tag{18}
\]

The first term in (18) is only a disk comparison; no uncut disk section has been extended to the global surface. Define the actual global map

\[
T_Rv=\chi_Rv-R_\beta D_\beta(\chi_Rv).
\tag{19}
\]

For \(m e^{-R}\) sufficiently small, (9) and (18) imply

\[
\|T_Rv\|_{X_n}\geq\tfrac12\|v\|_{\mathbb D},\qquad
\|T_Rv\|_{\mathcal C_L}\leq C m e^{-R}\|v\|_{\mathbb D}.
\tag{20}
\]

Since \(e^{-R}\leq C_L/n\), there is a fixed \(c_L>0\), chosen also smaller than \(1/2\), such that (20) holds for \(m\leq c_Ln\). The image \(T_RV_m\) is an \(m\)-dimensional subspace of \(E_{X_n}\). The min–max principle therefore proves (1) for the singular values of

\[
\mathcal R_L:E_{X_n}\longrightarrow L^2(\mathcal C_L,K^{3/2}),
\qquad q\longmapsto q|_{\mathcal C_L},
\tag{21}
\]

ordered increasingly.

## Consequence for a puncture-based hub

Let \(Q:\mathbb C^{n-2}\to E_{X_n}\) be an orthonormal identification. Suppose \(F:\mathbb C^{n-2}\to L^2(X_n)\) is a dual gravitino frame, with the Serre pairing represented as the Hilbert adjoint, such that

\[
Q^\dagger F=1,\qquad \operatorname{supp}F\subset\mathcal C_L.
\tag{22}
\]

Choose the unit vector \(v_n\) for which \(Qv_n=q_n\) in (15). Then

\[
1=|\langle q_n,Fv_n\rangle|
\leq\|q_n\|_{\mathcal C_L}\|Fv_n\|,
\qquad
\boxed{\|F\|\geq c_Ln.}
\tag{23}
\]

Likewise, any bounded collar-supported analysis map has a lower frame constant at most \(C_L/n^2\). It cannot replace the core sampling frame while retaining the uniform operator constants used in the contracting ghost Gaussian.

A leading NS puncture coefficient is a bounded Fourier functional on a fixed intrinsic collar. The direct sum of those coefficient functionals is bounded with a constant depending on \(L\), not \(n\), because the collars are disjoint and each mode is bounded by its local \(L^2\) norm. Therefore the map from beta zero modes to the intrinsically normalized puncture coefficients inherits (15) and the corresponding ladder. Fixing the two odd automorphism parameters, as in a global all-NS split puncture chart, does not by itself supply a bounded inverse to this map. A valence-dependent coordinate rescaling would have to be retained in the Berezinian and source transport.

There is an essential limitation to this negative conclusion. The ladder forces inverse factors of size at least \(n/(C_Lm)\), but for \(M=\lfloor c_Ln\rfloor\),

\[
\prod_{m=1}^{M}{n\over C_Lm}
={n^M\over C_L^M M!},\qquad
\log\!\left({n^M\over C_L^M M!}\right)=O_L(n).
\tag{24}
\]

Thus this mechanism forces only exponential determinant cost. Equation (24) is not an upper bound on the actual inverse determinant: still smaller singular values are not excluded. It explains why (23) rules out a uniform operator-norm argument without ruling out an \(A_L^n\) bound obtained from determinant minors and the full transformed density. No physical singularity follows from the conditioning of this coordinate map.

## What a common hub would solve

There is a simple exact coherence identity that is useful independently of the collar obstruction. On a moduli cover \(\{U_i\}\), let \(F_i\) denote the local odd frame. Suppose there exists a single admissible reference frame \(H\), understood intrinsically as a right inverse on the odd-mode bundle rather than a global choice of basis, and smoothly varying paths \(P_i\) from \(H\) to \(F_i\). On an overlap set

\[
P_{ij}=P_j-P_i.
\tag{25}
\]

As oriented vertical chains,

\[
\partial_vP_{ij}=F_j-F_i,\qquad
P_{jk}-P_{ik}+P_{ij}=0.
\tag{26}
\]

All higher vertical chains may consequently be chosen zero. This is an identity of chains, not an estimate obtained by counting higher overlap simplices. If \(H\) were an admissible disjoint supported frame, the existing [pairwise bridge](string-frame-bridge.md) could construct each path using \(O(n)\) active supports.

The qualifications are substantial and precise. An overlap-dependent hub is insufficient: different restrictions produce additional hub-to-hub chains in (26). Replacing a fixed hub by a weighted sum of local hubs produces derivatives of the weights in the full pseudoform. Sending every frame to zero is not an admissible shortcut: the odd constraint pairing loses rank. Under \(F\mapsto tF\), the \(r\) beta delta constraints scale as \(t^{-r}\) while the top supercurrent coefficient scales as \(t^r\); their finite product retains the original frame-dependent density and does not define a common direction-independent density at \(F=0\).

Even a controlled genuine hub would not, by itself, bound the total mass of the codimension-one chain. A separate order-one path contribution on each face can accumulate as the inverse mesh scale. The sum must still exploit small local transitions, a controlled global partition, or another quantitative representation. The collective Weil–Petersson derivative estimate in [the frame-bridge note](string-frame-bridge.md) is relevant to that step, but (26) does not replace its integration.

The full rigged-coordinate correction must also be retained. Varying puncture coordinates or their local coordinate disks has an even Beltrami component and its corresponding \(b\)-ghost insertion; a chain of odd frames alone is not the full off-shell integration cycle. The finite-action calculation in [the frozen odd-slice note](string-finite-odd-slice.md) and the full local vertical pseudoform in [the simplex note](string-vertical-simplex.md) give the appropriate local objects to transport. Ramond faces additionally require the restricted sewing operator, odd gluing normalization, and scalar factors of [the Ramond sewing calculation](ramond-sewing-kernel.md). The all-NS collar argument neither alters nor substitutes for those identities.

## Remaining constructive target

The intrinsic core-cutoff dual

\[
F_\chi=\chi Q(Q^\dagger\chi Q)^{-1}
\tag{27}
\]

already has a uniform operator bound when \(\chi\) removes only the external ends and retains the controlled core. It is basis equivariant and therefore defines an intrinsic global right inverse. Equation (23) does not apply: its support contains the large central disk. Such a frame is a possible common hub for (25).

The remaining issue is its diffuse finite-action estimate. The localized disjoint-support proof does not automatically transfer to overlapping profiles. A successful argument would have to control the actual renormalized super-Gaussian, collision terms, determinant minors, and coordinate transport for (27), with constants exponential in valence, then control the global codimension-one chain mass. Small unshifted Dirac denominators may cancel in unnormalized determinant minors, and the derivative matter covariance has different low-mode behavior from the scalar Green operator, but neither observation supplies that theorem. Vanishing total central charge alone does not justify discarding stress-tensor or other coincident-operator terms.

The proved result here is therefore the explicit collar observability bound (1), together with the exact common-hub chain identity (26). The uniform planar-current bounce-neighborhood proposition remains undecided.
