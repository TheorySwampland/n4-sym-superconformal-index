# Intrinsic body-section density with its moving antighost

The moving-frame antighost term can be included in the intrinsic grafted body-section bound. Combining the actual grafted derivative with [the moving-frame source theorem](string-moving-frame-source.md) gives

\[
\boxed{
\bigl\|s_{\rm graft,F}^*\Omega_n\bigr\|_t
\leq A_L^n\,\mathcal H_n(p)\,dV_{\rm WP},
\qquad
\int_{\mathcal U_{0,n}(L)}
\bigl\|s_{\rm graft,F}^*\Omega_n\bigr\|_t
\leq n!B_L^n\mathcal H_n(p).}
\tag{1}
\]

Here \(t>0\) is a fixed external oscillator weight, \(F\) is the intrinsic smooth core-cutoff odd frame, and \(\mathcal H_n(p)\) is the momentum factor already proved for the diffuse matter functional. For example it has the retained real damping and two-probe continuation form
\(\exp[-a_L\alpha'\sum_i|\operatorname{Re}p_i|^2+B_Ln\alpha'|\operatorname{Im}p|^2]\).
The same fixed local conformal/Hadamard prescription class is used throughout.

This is the pullback to the specified intrinsic body section, including its moving source insertions. It is not a proof that this odd section factors correctly under string sewing. No finite-coupling current conclusion is asserted.

## Actual geometric input

Use a real WP-orthonormal body tangent basis indexed by \(a=1,\ldots,d\), with \(d=2n-6\). Combine the two chiral even ghost complexes before using this real basis; their total \(b\)-zero-mode rank is \(d\). The combined odd rank \(r=r_++r_-\) is \(O(n)\).

The [actual grafted-rigging theorem](string-grafted-rigging.md) supplies the following data in one consistent marked/unitary transport:

* The ordinary even antighost column is \(g_a=\mu_a+R_a\), including the actual puncture scale mode and the weighted oscillator modes of the rigging. The phase is quotiented only by the stated semi-relative condition. After fixed annular cutoffs, the map \(g:T_{\rm WP}\to H_b\) has bounded operator norm and Hilbert–Schmidt square \(O_L(n)\).
* The moving odd profile is \(A_a=\nabla_aF:E_{\rm odd}\to H_\beta\), with

\[
\sum_aA_aA_a^\dagger\leq C_LI_{H_\beta},\qquad
\sum_aA_a^\dagger A_a\leq C_LI_{E_{\rm odd}},
\qquad
\sum_a\|A_a\|_{\rm HS}^2\leq C_Ln.
\tag{2}
\]

These are equation (31) of that theorem, including the derivative of the actual moving core cutoff and the correction to harmonic WP marking. They are not estimates for a frozen sampling net.

The joint map required by the source theorem is explicit:

\[
T:T_{\rm WP}\otimes E_{\rm odd}\longrightarrow H_\beta,
\qquad T(e_a\otimes u)=A_au.
\]

It satisfies

\[
\boxed{TT^\dagger=\sum_aA_aA_a^\dagger\leq C_LI,
\qquad \operatorname{Tr}(TT^\dagger)=O_L(n).}
\tag{3}
\]

Thus the needed tensor-product map has bounded norm in the correct orientation. A bound on each \(A_a\) alone would not prove (3). Its image may have dimension \(O(n^2)\); the source proof uses the trace in (3), not a constant raised to that dimension.

The pure rigging column has zero harmonic pairing, \(Q_c^\dagger R_a=0\), since it is represented by the Dolbeault derivative of a cutoff vector with the required vanishing puncture order. This statement does not delete its oscillator insertion or its scale \(b_0\) term. The annular estimates control those terms with a fixed positive level margin.

## Full moving insertion

Use the finite Wess–Zumino component slice \(\chi(q,\eta)=F(q)\eta\), with the even body metric independent of \(\eta\). The exact even and odd antighost columns are

\[
\mathcal E_a(\eta)=
\begin{pmatrix}g_a\\-\sum_\alpha\eta^\alpha A_ae_\alpha\end{pmatrix},
\qquad
\mathcal V_\alpha=\begin{pmatrix}0\\Fe_\alpha\end{pmatrix}.
\tag{4}
\]

Equivalently, the even insertion is

\[
\mathcal B_a=b(g_a)-\sum_\alpha\eta^\alpha\beta(A_ae_\alpha),
\tag{5}
\]

while the odd constraint is \(\prod_\alpha\delta(\beta(Fe_\alpha))\). Formula (5) is the moving term in the exact component super-Beltrami expression; it is not an additional interaction in the worldsheet action.

Introduce finite CAR variables \(\tau^a=dm^a\). The top \(\tau\) coefficient of

\[
\exp\left(\sum_a\tau^a\mathcal B_a\right)
\prod_\alpha\delta(\beta(Fe_\alpha))
\tag{6}
\]

is the complete antighost factor for the pullback. There is no extra old \(\prod_a b(F_ce_a)\) multiplied into (6). Such an insertion would saturate the same even zero space twice and would remove the terms being estimated.

A unitary odd-frame connection is handled by the accompanying change of odd coordinates and its Berezinian. Its component lying in \(\operatorname{im}F\) vanishes against the matching beta delta functions. A normal unitary frame may therefore be chosen at each body point, while the genuine transverse \(\nabla F\) contribution in (5) remains. No global flat frame or higher moduli derivative bound is required.

## Zero-mode polynomial and Berezinian

Let \(G_\eta,Q_\eta^\dagger\) be the fixed-reference augmented inverse of the actual finite ghost action, as constructed in [the diffuse ghost estimate](string-diffuse-ghost-boundary.md). With external sources \(k,J\), the exact unsaturated generating functional has the form

\[
Z_{\rm unsat}
=Z_{\rm ref}(\eta)
e^{JG_\eta(k+\mathcal E\tau)}
\prod_{j=1}^{d}
\left[Q_{\eta,c}^\dagger(k+\mathcal E\tau)\right]_j.
\tag{7}
\]

The product can instead be represented by a top coefficient in \(d\) extra CAR variables \(\zeta\). This leaves all even zero directions present until the final projection. The antighost response is then exactly

\[
w=JG_\eta+\zeta^TQ_{\eta,c}^\dagger.
\tag{8}
\]

The first-order ghost action has no antighost–antighost covariance, so (8) is the actual substitution for every source in (6). Its beta component is an even Grassmann tuple, retaining the full \(\eta\)-dependent resolvent and the unsaturated zero row.

For comparison with the normalized moving complement, put

\[
F_{\rm mov}=[\mathcal E,\mathcal V],\qquad
H_\eta=Q_\eta^\dagger F_{\rm mov}.
\tag{9}
\]

Its odd columns remain the fixed \(F\), so

\[
H_{c\gamma}=0,\qquad H_{\gamma\gamma}=I,
\qquad
H_{cc}=I+Q_{\eta,cc}^\dagger R
-Q_{\eta,c\gamma}^\dagger W_\eta,
\]

\[
W_\eta e_a=\sum_\alpha\eta^\alpha A_ae_\alpha.
\tag{10}
\]

The exact finite Gaussian factor is \(\operatorname{Ber}(H_\eta)^{-1}=\det H_{cc}\), with the parity convention in which the \(c\) module is odd. It is generally \(1+O(\eta^2)\), not identically one. The normalized covariance would be

\[
G_{\rm mov}=G_\eta-G_\eta F_{\rm mov}
H_\eta^{-1}Q_\eta^\dagger.
\tag{11}
\]

The proof does not estimate (11) by inserting a new inverse bound. Top-\(\tau\) extraction in (7) reproduces the same determinant and all complementary source minors as numerator polynomials. This is why a potentially poor separate conditioning estimate for \(H_{cc}\) is not needed.

## All-degree source estimate

The derivative budget (3) is exactly the hypothesis of [the moving-frame source theorem](string-moving-frame-source.md). In a temporary numerical Bargmann profile variable \(u\), the mixed source has exterior norm

\[
\left\|e^{s\sum_{a,\alpha}\tau^a\eta^\alpha
\langle A_ae_\alpha,u\rangle}|0\rangle\right\|^2
=\det(1+s^2M(u)^\dagger M(u))
\leq e^{s^2u^\dagger TT^\dagger u}.
\tag{12}
\]

Its Gaussian integral is bounded by \(e^{C_Ln}\) for one fixed \(s\), even if the profile rank is quadratic in \(n\).

The actual response (8) is not a numerical \(u\). The source theorem uses the exact Bargmann evaluation map on its commuting even beta tuple. Exterior Hodge duality equates the row and column norms of that tuple. The bounded augmented inverse, scalar outer boundary maps with Hilbert–Schmidt square \(O(n)\), and the \(d\) finite \(\zeta\) variables give

\[
\|\operatorname{row}w_\beta(z)\|^2
\leq C_L\|B^Tz\|^2+C_Ln,
\quad
\|B\|\leq C_L,\quad \|B\|_{\rm HS}^2\leq C_Ln.
\tag{13}
\]

Thus a fixed small scaling of \(dm\), in addition to the existing fixed odd scaling, adds a positive Bargmann quadratic form with small operator norm and trace \(O(n)\). It fits the retained commuting-ghost contraction margin. The unsaturated even source is bounded collectively by

\[
\left\|\delta\sum_a\tau^a w_b(g_a)\right\|
\leq C_L\delta\sqrt n\|B^Tz\|+C_L\delta n.
\tag{14}
\]

Young's inequality absorbs its first term into another fixed-small quadratic form and an \(O(n)\) constant. The \(\sqrt n\) appears once in this generator, rather than once per extracted insertion.

The source theorem also retains and bounds the extra zero-row exponential \(e^{\zeta^TQ_{\eta,c}^\dagger k}\) in (7). Its top projection has norm one. Consequently, after restoring the fixed \(dm\) and \(\eta\) scales,

\[
\sum_{I,J}\bigl\|[dm_I\eta_J]Z_{\rm moving}\bigr\|_t
\leq A_L^n.
\tag{15}
\]

No product of separate \(\sqrt n\) slot estimates, a rank-\(n^2\) determinant cost, or a new factorial enters (15).

## Pullback and sector scope

The diffuse finite matter and ghost functionals, their prescribed contact terms, scalar determinant sections, and weighted external maps are already bounded in the same norm. Multiply them with (15). Exterior multiplication in the shared \(O(n)\) odd variables costs only another fixed exponential factor. Ghost insertions carry no target momentum, so the established \(\mathcal H_n(p)\) is retained.

Select the top body and odd coefficients. Since the body basis is WP orthonormal, its top exterior norm is the WP volume density. This proves the pointwise statement in (1). The intrinsic frame and the actual grafted rigging are equivariant geometric choices; the pointwise estimate needs no chart enumeration or partition-derivative sum. Integrating the positive norm over the punctured image of the elementary region, counted once, and using \(V_{0,n}(0)\leq n!C^n\) proves the second statement in (1).

For all-NS states, the matter factor is the ordinary capped spin Gaussian with the determinant minors retained. The same source argument extends to the stated native NSNS/RR sector using [the Ramond matter domain](string-ramond-matter-domain.md) and [its determinant normalization](string-ramond-matter-normalization.md): the actual twisted zero modes and finite Clifford source slots remain in the unnormalized matter functional. The mixed ghost domains have the already proved negative-weight bounds, the derivative ranks remain \(O(n)\), and the source theorem does not discard the allowed \(\gamma_0\) output row or require particle number to be bounded by its grade.

This mixed-sector statement uses precisely those native/restricted zero-mode modules. It is not a trace over an unrestricted Ramond zero-to-zero superghost module and does not introduce an inverse picture-changing map. The finite-prescription comparison remains restricted to its fixed local conformal/Hadamard class, with the same covariance and constraints.

The moving-frame insertion gap in the intrinsic body-section estimate is therefore closed at this scope. Compatibility of the odd hub with sewing, the associated global BV boundary identities, and the curved physical background/current map remain separate. The original planar-current holomorphy question is not settled by the body-section bound.
