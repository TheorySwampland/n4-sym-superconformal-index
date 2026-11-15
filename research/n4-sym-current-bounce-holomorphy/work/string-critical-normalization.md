# Critical string normalization comparison

The puncture-coordinate part of the comparison can be bounded exponentially in valence. The ghost determinant-line part can be written explicitly, including the sphere's three conformal Killing modes and the superghost zero-mode Jacobian. The resulting formula does **not** give an exponential bound for the full conversion: it isolates the additional spectral and finite-dimensional determinant ratio that would need such a bound. In a Ramond sector there is also an intrinsic cohomology factor that an NS puncture-evaluation matrix cannot represent.

This note compares the conventions used in [the matter estimate](string-background-valence.md) and [the canonical ghost estimate](string-ghost-measure.md). It concerns the scalar normalization and primary component of a vertex. Nonzero oscillator kernels, vertical antighost insertions, localization of the odd frame, and the supercurrent top coefficient are separate questions. Nothing here proves the thermal-current continuation proposition.

## Common convention

Use the free ten-dimensional Type-II RNS conformal field theory on the sphere, with one chirality normalized by

\[
X^\mu(z)X^\nu(w)\sim-\frac{\alpha'}2\delta^{\mu\nu}\log(z-w),
\quad \psi^\mu(z)\psi^\nu(w)\sim\frac{\delta^{\mu\nu}}{z-w},
\]

\[
b(z)c(w)\sim\frac1{z-w},\qquad
\varphi(z)\varphi(w)\sim-\log(z-w),
\]

\[
\langle c(z_1)c(z_2)c(z_3)\rangle
=\prod_{i<j}(z_i-z_j),\qquad
\langle e^{-2\varphi}\rangle=1.
\tag{1}
\]

An overall orientation sign in (1) will not affect any norm below. Use NS picture \(-1\) and R picture \(-1/2\) for incoming string states. Pair a Ramond picture-\(-1/2\) ground state with the BPZ-dual picture-\(-3/2\) ground state, normalized to one after choosing its spin polarization. In the former, \(\beta_0\) annihilates the vacuum; in the latter, \(\gamma_0\) annihilates it. This retains the local Ramond zero-mode polarization rather than replacing it by an inverse picture-changing map. Left and right sectors are treated separately; the modulus-square formulas below describe the diagonal pairing of their scalar factors.

On the punctured hyperbolic surface use the closed Dolbeault complexes with the puncture orders specified below. The nonchiral nonzero factors are denoted

\[
D_c=\det{}'\Delta_{2},\qquad
D_\gamma=\det{}'\Delta_{3/2,\sigma}.
\tag{2}
\]

The first is exactly the Teo dual prescription used in the preceding ghost note. Define the second by the relative heat prescription as follows: write a canonical cusp coordinate as \(q=e^{2\pi i\tau}\), truncate at \(\operatorname{Im}\tau=Y\), take the constant term as \(Y\to\infty\) of the integrated heat kernel trace, subtract the full kernel dimension, and use its Mellin transform to define the zeta determinant. If a finite-part operation at the origin of the Mellin variable is required, use its constant Laurent coefficient. The same spin monodromy \(\sigma\), operator scale, and deleted zero space are used throughout. This fixes \(D_\gamma\), rather than introducing a freely varying normalization. In particular, it is **not** obtained by substituting \(3/2\) into an integer-weight theorem.

When using a common smooth heat regulator to discuss anomaly cancellation, convert its \(bc\) determinant to the Teo value in (2) and carry that ratio explicitly. The scalar identities below already use the exact value \(D_c\) in (2), so they remain true without assuming this ratio is one or bounded. A theorem identifying all these cusp model constants with the corresponding BPZ cap constants would be part of a complete analytic conversion; none is assumed here.

The standard construction of Quillen metrics with cusp regularization, including the distinction between nonzero spectra and renormalized traces, is given by [Albin–Rochon, sections 7–8](https://arxiv.org/html/0801.2127#S7). Their formulas (7.45)–(7.46) show explicitly why a cusp normalization must be specified when comparing dual determinant prescriptions.

The canonical ghost scalar, evaluated on even and odd tangent frames, is

\[
\mathcal A_{\mathrm{gh}}^{Q}
=\frac{D_c}{D_\gamma}\left|\frac{Z_c}{Z_\gamma}\right|^2,
\qquad
Z_c=\frac{\det B_c}{\sqrt{\det G_b}},\quad
Z_\gamma=\frac{\det B_\gamma}{\sqrt{\det G_\beta}}.
\tag{3}
\]

Here \(G_b,G_\beta\) are the corresponding \(L^2\) Gram matrices; \(B_c,B_\gamma\) pair the chosen tangent representatives with the zero-mode bases. Fermionic \(b\) integration gives \(Z_c\), while commuting \(\beta\) integration with delta constraints gives \(Z_\gamma^{-1}\). Orthonormal frames make these factors one, but the sphere trivialization in those same frames is then nontrivial.

## Exact even determinant

Let \(D=\sum_i p_i\), \(n\geq3\), and let \(z=f_i(t_i)\), \(a_i=f_i'(0)\), be the local coordinate at the \(i\)-th puncture. The relevant compactified sheaf for \(c\) is \(T(-D)\). The exact sequence

\[
0\longrightarrow T(-D)\longrightarrow T
\longrightarrow\bigoplus_iT_{p_i}\longrightarrow0
\]

induces on the sphere

\[
0\longrightarrow H^0(T)\xrightarrow{E_c}\mathbb C^n
\longrightarrow H^1(T(-D))\longrightarrow0.
\tag{4}
\]

In the local frames \(\partial_{t_i}\),

\[
(E_c)_{i\alpha}=\frac{v_\alpha(p_i)}{a_i},
\qquad (v_\alpha)=(1,z,z^2)\partial_z.
\tag{5}
\]

For a basis \(q_a\in H^0(K^2(D))\), write

\[
q_a=\left(\frac{R_{ia}}{t_i}+O(1)\right)dt_i^2.
\]

The residue theorem gives \(E_c^TR=0\). If \(U_c\) is an \(n\times(n-3)\) matrix of lifts of puncture displacements representing a moduli tangent basis, normalized Serre duality gives

\[
B_c=U_c^TR.
\tag{6}
\]

Fix the residue-pairing convention once; changing its \(2\pi\) normalization contributes only a constant per insertion. Wick contraction with \(n\) external \(c\)'s and the intrinsic \(n-3\) antighost insertions is the exterior determinant

\[
\mathcal A_c^{\mathrm{sph}}=J_c,
\qquad J_c:=\det[E_c,U_c].
\tag{7}
\]

Indeed, the three uncontracted \(c\) modes give the three columns of \(E_c\), and the antighost contractions give the remaining columns. Equation (1) fixes the overall normalization. Consequently the complete nonchiral scalar comparison for this \(bc\) convention is

\[
\boxed{
R_c(X,f)=
\frac{|\det[E_c,U_c]|^2\det G_b}
{D_c\,|\det(U_c^TR)|^2}.}
\tag{8}
\]

This is the norm of the exact-sequence determinant-line isomorphism, including its nonzero determinant. It is independent of the lifts \(U_c\mapsto U_c+E_cA\), the tangent-basis choice, and the \(q_a\) basis. Fixing three punctures \(I\), with complementary index set \(J\) and \(U_c=e_J\), makes it

\[
R_c=\frac{|\det(E_c)_I|^2\det G_b}
{D_c\,|\det R_J|^2}.
\tag{9}
\]

Thus the conformal Killing determinant has not disappeared in the punctured complex: it is part of the conversion (8). The bound \(D_c\leq e^{Cn}\) in the preceding note has the opposite orientation from the reciprocal \(D_c^{-1}\) in this conversion. That bound alone therefore does not control (8).

## Exact NS determinant

For all NS punctures set \(V=T^{1/2}=K^{-1/2}\). Replace (4) by

\[
0\longrightarrow H^0(V)\xrightarrow{E_\gamma}\mathbb C^n
\longrightarrow H^1(V(-D))\longrightarrow0.
\tag{10}
\]

There are two columns of \(E_\gamma\) and \(r=n-2\) columns of an odd-displacement lift \(U_\gamma\). A beta-zero-mode basis belongs to \(H^0(KV^{-1}(D))\); its residues define the dual matrix \(R_\gamma\), and

\[
B_\gamma=U_\gamma^TR_\gamma,
\qquad J_\gamma=\det[E_\gamma,U_\gamma].
\tag{11}
\]

Commuting ghost statistics invert the determinant in (7). Thus, in the normalization (1),

\[
\mathcal A_\gamma^{\mathrm{sph}}=J_\gamma^{-1},
\qquad
R_\gamma=D_\gamma
\frac{|\det B_\gamma|^2}
{|J_\gamma|^2\det G_\beta}.
\tag{12}
\]

The coefficient in (12) concerns the delta-constraint part of the odd integral; it is not the integrated supercurrent coefficient. For example, three NS punctures and one point constraint at \(y\) give the familiar scalar \(\prod_i(y-z_i)/\prod_{i<j}(z_i-z_j)\). Taking the beta zero mode proportional to \(\prod_i(z-z_i)^{-1}(dz)^{3/2}\) reproduces this result from (11)–(12).

Combining (8) and (12) gives the explicit residual factor for the all-NS scalar ghost comparison:

\[
\boxed{
R_{\mathrm{gh}}(X,f)
=\frac{D_\gamma}{D_c}
\left|\frac{J_cZ_\gamma}{Z_cJ_\gamma}\right|^2
=\frac{D_\gamma}{D_c}
\frac{\det G_b}{\det G_\beta}
\left|\frac{J_c\det B_\gamma}
{J_\gamma\det B_c}\right|^2.}
\tag{13}
\]

Equation (13) compares specified scalars; it is not an unspecified normalization constant. In particular, replacing the sphere ghost factors by the canonical factors while keeping the sphere-normalized matter tensor requires control of (13). The choice \(Z_c=Z_\gamma=1\) merely writes the residual as \((D_\gamma/D_c)|J_c/J_\gamma|^2\).

The finite-dimensional ratio simplifies further. Choose the global coordinate so all punctures are finite, and set

\[
P(z)=\prod_{i=1}^n(z-z_i),\qquad
q_{b,k}=\frac{z^k(dz)^2}{P(z)}\ (0\leq k\leq n-4),
\qquad
q_{\beta,k}=\frac{z^k(dz)^{3/2}}{P(z)}\ (0\leq k\leq n-3).
\tag{13a}
\]

These are bases of the two zero spaces; their behavior at the unmarked point at infinity is regular. In local coordinates their residue entries are respectively \(a_i z_i^k/P'(z_i)\) and \(a_i^{1/2}z_i^k/P'(z_i)\). Using \((1,z,z^2)\) and \((1,z)\) for the compact ghost bases and fixing respectively three and two punctures gives, up to signs,

\[
\frac{J_c}{\det B_c}=
\frac{\Delta(z)}{\prod_i a_i},\qquad
\frac{J_\gamma}{\det B_\gamma}=
\frac{\Delta(z)}{\prod_i a_i^{1/2}},
\quad
\Delta(z)=\prod_{i<j}(z_i-z_j).
\tag{13b}
\]

For example, the identity follows by writing the residue minor as its polynomial Vandermonde divided by \(\prod_{i\in J}P'(z_i)\); the latter is the square of the internal Vandermonde times the cross terms. The Vandermonde **cancels exactly** between the two ghost systems. In the particular bases (13a),

\[
\boxed{
R_{\mathrm{gh}}(X,f)=\frac{D_\gamma}{D_c}\,\mathfrak G_n(X,f),
\qquad
\mathfrak G_n(X,f):=
\frac{\det G_b}{\det G_\beta}\prod_{i=1}^n|a_i|^{-1}.}
\tag{13c}
\]

The entire expression is invariant under changing the global sphere coordinate while transporting the specified local maps; an actual change of local maps has the expected ghost primary weights. The separate Gram determinants refer to (13a). For \(g_*=\rho(z)|dz|^2\), these are explicit moment matrices with weights \(|P(z)|^{-2}\rho^{-1}\) and \(|P(z)|^{-2}\rho^{-1/2}\), of sizes \(n-3\) and \(n-2\). This is a more economical residual problem than separately bounding the evaluation determinants. Even if both nonzero ghost determinants were shown to lie between \(e^{-Cn}\) and \(e^{Cn}\) on the elementary region, one would still need an upper exponential bound for \(\mathfrak G_n\). No such bound follows from the nonzero ghost gap alone.

## Ramond cohomology factor

Let \(n_R\) be even and let \(D_R,D_{NS}\) be the Ramond and NS divisors. On the reduced split sphere the relevant odd bundle satisfies

\[
V^2=T(-D_R),\qquad
E_\gamma=V(-D_{NS}),\qquad
Q_\beta=H^0(KV^{-1}(D_{NS})).
\tag{14}
\]

These are the bundle identifications in [Witten, section 5.3, equations (269) and (292)–(294)](https://arxiv.org/html/1209.5461#S5.SS3). In a local untwisted CFT frame they encode the Ramond half-order boundary behavior. Riemann–Roch gives the odd dimension \(r=n_{NS}+n_R/2-2\) in the stable range.

The puncture sequence is now

\[
0\longrightarrow H^0(V)\longrightarrow
\bigoplus_{p_i\in D_{NS}}V_{p_i}
\longrightarrow H^1(E_\gamma)
\longrightarrow H^1(V)\longrightarrow0.
\tag{15}
\]

Because \(\deg V=1-n_R/2\),

\[
h^0(V)=\max(2-n_R/2,0),\qquad
h^1(V)=\max(n_R/2-2,0).
\tag{16}
\]

For \(n_R\geq6\), the last term is nonzero. An evaluation matrix at NS punctures necessarily omits these \(n_R/2-2\) intrinsic beta modes, including every odd mode in a pure-R example with \(n_R>4\).

There is a precise determinant-line replacement for \(J_\gamma\). Choose bases of \(H^0(V)\), the NS fibers, and \(H^1(V)\), together with lifts of the latter to \(H^1(E_\gamma)\). Take the determinant of the long exact sequence (15), using the selected basis of \(H^1(E_\gamma)\) as the odd tangent frame. This is a section of

\[
\det H^0(V)\otimes\det H^1(E_\gamma)
\otimes\bigl(\det\!\bigoplus_{NS}V_{p_i}\bigr)^{-1}
\otimes\det H^1(V)^{-1}.
\tag{17}
\]

The square determinant in (11) is its all-NS specialization. A scalar value for (17) further uses the chosen Ramond conformal block and its BPZ zero-mode polarization from (1). The corresponding determinant of the \(H^1(V)\) basis must be paired with the dual beta-mode determinant; it cannot be set to one separately in both sphere and \(L^2\) frames. Formula (3) still holds with the full beta Gram and pairing matrices, while the sphere numerator is the Ramond determinant-line section so specified.

This isolates the Ramond residual without inverting a zero-momentum picture-changing map. It also explains why the unitary monodromy in a nonzero Green operator does not by itself settle the normalization of local Ramond zero modes or of (17).

## Uniform cusp primary factor

There is an actual valence-independent bound for the first derivative of the coordinate change at every grafted puncture. Use the geometry and constants of [the grafted metric comparison](grafted-metric-comparison.md): cylinder coordinate \(w=s+iy\), \(y\sim y+L\), \(s\geq0\), graft coordinate

\[
\xi=e^{-2\pi w/L},
\]

and lower comparison metric \(g_-=(s+a)^{-2}|dw|^2\). Let \(q\) be the canonical hyperbolic cusp coordinate, unique up to phase, so

\[
g_* =\frac{|dq|^2}{|q|^2\log^2|q|},\qquad
q=c_i\xi+O(\xi^2).
\tag{18}
\]

This normalization of the puncture cotangent line is the canonical norm of [Wolpert, section 1](https://math.umd.edu/~swolpert/preprints/Cusps.pdf).

The full graft cylinder is an embedded punctured unit disk in \(X\). Monotonicity of the complete hyperbolic metric under inclusion gives

\[
g_*\leq \frac{|dw|^2}{s^2}\quad(s>0).
\]

The existing barrier gives the other side. Therefore

\[
\frac{|dw|^2}{(s+a)^2}\leq g_*
\leq\frac{|dw|^2}{s^2}.
\tag{19}
\]

Set \(A_i=-(L/2\pi)\log|c_i|\). Expanding (18) at infinity gives

\[
g_*=\frac{|dw|^2}{(s+A_i)^2}
\bigl(1+O(s e^{-2\pi s/L})\bigr).
\]

Comparing the coefficient of \(s^{-3}\) in (19) yields \(0\leq A_i\leq a\), and hence

\[
\boxed{e^{-2\pi a/L}\leq |c_i|\leq1.}
\tag{20}
\]

The constants do not depend on the number of punctures, internal moduli, or the puncture. A fixed additional stub only changes the fixed lower endpoint.

For real conformal weights, the absolute value of the product of primary conversion factors therefore satisfies

\[
\left|\log\prod_i|c_i|^{h_i+\widetilde h_i}\right|
\leq\frac{2\pi a}{L}\sum_i|h_i+\widetilde h_i|.
\tag{21}
\]

Uniformly bounded weights give \(e^{Cn}\) in both directions. The individual factors in the convention (1) are

\[
h(c)=-1,\qquad
h(e^{-\varphi})=\tfrac12,\qquad
h(e^{-\varphi/2})=\tfrac38,
\]

\[
h(\psi)=\tfrac12,\qquad h(S_{10})=\tfrac58.
\tag{22}
\]

Thus the total zero-momentum massless primary weight vanishes for both \(ce^{-\varphi}\psi\) and \(ce^{-\varphi/2}S_{10}\), in each chirality. For an off-shell primary retain its full weight, including \(\alpha'p^2/4\); descendants require the full coordinate operator, not just (21). In particular, (20) is not an operator-norm estimate for unbounded oscillator level.

## What criticality cancels

For a common smooth regulator and the same local-coordinate states, the bulk Weyl anomaly of the three sectors is proportional to

\[
c_{\rm matter}+c_{bc}+c_{\beta\gamma}=15-26+11=0.
\tag{23}
\]

After reinstating the puncture-state metric factors, a genuine full CFT amplitude computed with this regulator is independent of the auxiliary Weyl metric. This is an equality of the **same complete determinant-line section** computed in two descriptions. There is no extra physical normalization freedom at each valence once the sphere pairing and sewing operation are fixed.

It is nevertheless not a cancellation of the absolute norm in (13). That formula compares the punctured ghost complex to the sphere ghost section while the matter tensor is already normalized on the sphere. Applying (23) to it would require changing the matter normalization as well, and retaining the associated determinant line and puncture states. In a common all-NS free-field regulator the nonzero critical Gaussian product has the exponents

\[
\mathcal D_{\rm crit}
=D_0^{-5}D_{1/2}^{5}D_2D_{3/2}^{-1}.
\tag{24}
\]

The ten real scalar zero modes are removed using their normalized constant frame, with the target-volume delta function factored out; if ordinary constant functions are used instead, their area Gram factor must be restored. The five powers of \(D_{1/2}\) come from ten real worldsheet fermions. Every spin determinant in (24) uses its chosen monodromy and extension; in a Ramond sector a zero-mode/spin-block pairing must accompany it.

The bulk anomaly polynomial \(P(k)=6k^2-6k+1\) checks the cancellation directly:

\[
-5P(0)+5P(1/2)+P(2)-P(3/2)
=-5-\tfrac52+13-\tfrac{11}2=0.
\tag{25}
\]

Equation (25) is an identity among local heat coefficients, not an identity \(\mathcal D_{\rm crit}=1\). The critical determinant product is multiplied by the cohomology pairings in (3), the puncture exact-sequence sections, and the matter insertion section. Their combined result reproduces the sphere CFT section. The super Mumford isomorphism expresses this holomorphic determinant-line cancellation; it does not assert that the section has unit norm in independently selected \(L^2\) frames. See [Diroff, section 11](https://arxiv.org/html/1907.07256#S11) for the isomorphism and its dependence on cohomology bases.

The cusp issue is also concrete. The integer-weight local index formula has both a \(P(k)\omega_{\rm WP}\) term and a cusp term, as displayed in [Takhtajan–Zograf, equation (3.15)](https://arxiv.org/html/1701.00771#S3.SS2). A spin/twisted extension must use its corresponding puncture term. One cannot obtain all NS/R puncture contributions by substituting half-integers into the untwisted integer-weight formula. Their proper conversion includes the primary lines bounded in (20) and the zero-mode line (17).

Sewing fixes the section and any fixed cap constants, but supplies no inequality for its norm. Analytic determinant gluing produces nonlocal jump-operator determinants and finite-dimensional zero-mode pairings in addition to the individual cap factors. For example, [Kirsten–Lee's cusp gluing theorem](https://doi.org/10.1016/j.geomphys.2017.03.013) retains a Dirichlet-to-Neumann determinant explicitly. The critical counterpart weights such determinants with the exponents \((-5,5,1,-1)\) of (24); vanishing of their local anomaly coefficient does not make those different operators identical. Bounding these global factors, or proving their cancellation in the specific paired section, is precisely how an actual conversion estimate would have to be obtained.

## Established result and remaining estimate

The new established geometric statement is (20), and its primary-factor consequence is (21). The finite-dimensional derivation establishes the exact scalar ratios (8) and (13); the long exact sequence (15) identifies the additional Ramond determinant line. These results keep all local primary factors and ghost zero determinants visible.

For the all-NS scalar normalization, the missing estimate is now the specific assertion

\[
\sup_{X\in\mathcal U_{0,n}(L)}
\frac{D_\gamma(X)}{D_c(X)}
\frac{\det G_b(X)}{\det G_\beta(X)}
\left|\frac{J_c(X)\det B_\gamma(X)}
{J_\gamma(X)\det B_c(X)}\right|^2
\leq C_L^n,
\tag{26}
\]

with the chosen odd slice and coordinate section. Its Ramond version replaces \(J_\gamma\) by the determinant-line/spin-block pairing described in (15)–(17). Formula (26) is invariant under the harmless basis choices already listed. A bound on its ingredients separately is unnecessary if their paired ratio can be controlled directly.

In the explicit all-NS polynomial frames, (26) is exactly \(\sup(D_\gamma/D_c)\mathfrak G_n\leq C_L^n\), with \(\mathfrak G_n\) from (13c). Thus the remaining issue is not just a missing lower bound on \(D_c\): even hypothetical two-sided determinant bounds leave this specific unequal-dimension Gram quotient. The coordinate result (20) compares its graft and canonical-cusp puncture frames at an exponential cost; it does not by itself compare the two Gram forms of different tensor weights.

Neither the known upper bound on \(D_c\), the negative-weight inverse gap, (20), nor the formal anomaly cancellation proves (26). No counterexample to (26) on the specified elementary geometric region is established here either. Thus there is an exponential bound for the primary coordinate conversion and an explicit remaining determinant-line problem, but no full exponential cusp-to-Fock conversion theorem at present. Even that theorem would leave the odd supercurrent, oscillator, gluing, and physical-background requirements of the original research problem.
