# Diffuse ghost covariance and weighted external state

The complete quadratic ghost action with overlapping smooth gravitini admits a controlled constrained inverse and an exponentially bounded weighted external Gaussian. The relevant bosonic stability is twofold: a fixed odd rescaling makes the worldsheet Schur inverse a convergent operator Neumann series, and a separate positive quadratic majorant preserves the strict contraction of the undeformed external superghost Gaussian. Nilpotent invertibility alone would establish neither estimate.

Together with [the diffuse ghost determinant](string-diffuse-ghost.md), the result bounds every odd coefficient of the ghost Gaussian in the specified heat prescription by \(A_L^n\). The body ghost determinant, puncture section, and zero-mode measure retain their established normalization. The [finite-prescription comparison](string-finite-prescription.md) transfers this bound to its stated fixed local conformal/Hadamard prescription class through a bounded scalar factor, without changing the external covariance.

## Action and fixed constraint

Work in the frozen component convention of [the finite odd slice](string-finite-odd-slice.md). In one chirality the ordered ghost action is

\[
I_\chi=bD_cc+\beta D_\gamma\gamma
+bU_\chi\gamma+\beta V_\chi c,
\]

\[
U_\chi=\tfrac12M_\chi,
\qquad
V_\chi=\tfrac12M_\chi\partial-M_{\partial\chi}.
\tag{1}
\]

Fixed integration and component constants are included in these operators. The sign follows by starting with \(-\int\chi[\tfrac12b\gamma-\tfrac32\beta\partial c-(\partial\beta)c]\), moving the odd \(\chi\) past \(b\), and integrating the last term by parts. There is no additional ghost seagull in this component action. The second chirality is an independent copy; the matter contact term is not assigned to the ghost action.

Let \(X_a\) be the graph/Sobolev domain of the negative-weight ghost operator \(D_a:X_a\to Y_a\), \(a=c,\gamma\). Use the actual puncture domains and the fixed localized dual frames

\[
Q_a^\dagger F_a=I,
\qquad
G_aD_a=I,
\qquad
D_aG_a=I-F_aQ_a^\dagger,
\qquad G_aF_a=0.
\tag{2}
\]

The \(b\)-saturation and beta delta functions use these same \(F_a\). Their supports, and the smooth gravitino profiles, are separated from every external coordinate band. The negative-weight gap and the collective fixed-order profile estimates give bounded maps \(G_a:Y_a\to X_a\), with constants independent of valence.

Write \(D=\operatorname{diag}(D_c,D_\gamma)\), \(F=\operatorname{diag}(F_c,F_\gamma)\), \(G=\operatorname{diag}(G_c,G_\gamma)\), and let \(V\) be the odd off-diagonal matrix with entries \(U_\chi,V_\chi\). The augmented map

\[
\mathcal M_0=[D,F]:X\oplus Z\longrightarrow Y
\]

has inverse \((G,Q^\dagger)^T\). Consequently

\[
\mathcal M_0^{-1}[D+V,F]
=\begin{pmatrix}I+GV&0\\Q^\dagger V&I\end{pmatrix}.
\tag{3}
\]

The exact deformed inverse and left annihilator are

\[
G_\chi=(I+GV)^{-1}G,
\qquad
Q_\chi^\dagger=Q^\dagger-Q^\dagger VG_\chi.
\tag{4}
\]

They obey

\[
G_\chi(D+V)=I,\quad G_\chi F=0,\quad
(D+V)G_\chi=I-FQ_\chi^\dagger,
\]

\[
Q_\chi^\dagger(D+V)=0,\qquad Q_\chi^\dagger F=I.
\tag{5}
\]

Thus the cokernel moves. The dagger on \(Q_\chi^\dagger\) denotes the resulting holomorphic left-annihilator map over the Grassmann algebra; it is not a new orthonormalization involving conjugate odd variables.

The antighost sink is \(\operatorname{ann}(F)\), equivalently the source quotient \(Y/\operatorname{im}F\). Grassmann saturation of \(b(F_c)\) and ordinary delta constraints on \(\beta(F_\gamma)\) impose precisely this sink. Their zero-mode Jacobian is one in the frame (5). No new primed determinant of \(D+V\) is introduced with its old zero modes deleted.

At finite cutoff the remaining relative scalar is \(\operatorname{Ber}(I+GV)^{-1}\). With the component signs (1), it is the c-Schur determinant of [the companion note](string-diffuse-ghost.md):

\[
\det\left[I+G_c\tfrac{\chi}{2}G_\gamma
\left(\partial\chi-\tfrac12\chi\partial\right)\right].
\tag{6}
\]

Its reciprocal gamma-Schur representation uses odd cyclicity, not the ordinary Sylvester determinant identity.

## Uniform inverse with a fixed odd scaling

Represent the \(r\leq Cn\) odd variables by exterior creation operators on \(\mathcal E=\Lambda\mathbb C^r\). For

\[
\chi(x)=\sum_\alpha\eta^\alpha\chi_\alpha(x),
\]

the collective profile estimates give

\[
\|\chi(x)\|_{\rm op}^2=\sum_\alpha|\chi_\alpha(x)|^2\leq C_L,
\qquad
\|\nabla\chi(x)\|_{\rm op}^2\leq C_L.
\tag{7}
\]

Replace \(\eta\) by \(\varepsilon\eta\), where \(\varepsilon>0\) is fixed independently of \(n\). Then \(V:X\otimes\mathcal E\to Y\otimes\mathcal E\) has norm at most \(C_L\varepsilon\). Choose \(\varepsilon\) so that \(\|GV\|\leq1/2\). Equation (4) then has the operator bound

\[
\boxed{\|G_\chi\|_{Y\to X}\leq2\|G\|.}
\tag{8}
\]

In particular, the commuting-ghost Schur inverse obeys

\[
\left\|\left[I+G_\gamma
\left(\partial\chi-\tfrac12\chi\partial\right)
G_c\tfrac{\chi}{2}\right]^{-1}\right\|\leq2
\tag{9}
\]

after reducing \(\varepsilon\) by another fixed factor if necessary. Equations (8)–(9) are operator statements in the exterior Hilbert representation. A formal finite nilpotent inverse, without the fixed smallness condition, would give no uniform bound.

## Factorization through the compact support

Let \(Y_\Omega\) be a core \(L^2\) space containing all supports, and \(X_\Omega\) its corresponding first-order Sobolev space. Use extension \(i:Y_\Omega\to Y\) and restriction \(j:X\to X_\Omega\), so

\[
V=i\mathcal V j,
\qquad \|\mathcal V\|_{X_\Omega\to Y_\Omega}
\leq C_L\varepsilon,
\quad K=jGi.
\]

The boundary response is extracted directly in the original graft coordinates. With the body trace and annular lift \(T_t,E_t\),

\[
W_\chi=-T_tG_\chi E_t,
\qquad W_0=-T_tGE_t.
\tag{10}
\]

The external bands remain holomorphic because both \(V\) and \(F\) vanish there. The exact resolvent identity gives

\[
W_\chi-W_0
=B\mathcal V(I+K\mathcal V)^{-1}E,
\qquad
B=T_tGi,\quad E=jGE_t.
\tag{11}
\]

All diagonal sector changes are even in \(\chi\) and all off-diagonal changes are odd. Since

\[
\mathcal V(I+K\mathcal V)^{-1}
=\mathcal V-\mathcal VK\mathcal V(I+K\mathcal V)^{-1},
\]

every diagonal change has a factorization \(BA_{\rm even}E\) with \(\|A_{\rm even}\|\leq C_L\varepsilon^2\); every mixed change has the same form with \(\|A_{\rm odd}\|\leq C_L\varepsilon\).

Choose three fixed oscillator weights \(0<t<t_1<t_0\), within the already established collar margin. At weight \(t_1\), the combined body maps in (11) have bounded operator norms, by the annular trace/lift and core elliptic estimates. The remaining weight difference multiplies the external mode of grade \(k\) by \(e^{-(t_1-t)k}\). There are only finitely many zero rows per puncture and arithmetic positive mode sequences. Therefore

\[
\boxed{
\|B\|+\|E\|\leq C_L,
\qquad \|B\|_{\rm HS}^2+\|E\|_{\rm HS}^2\leq C_Ln.}
\tag{12}
\]

The maps in (12) are scalar Hilbert-space maps independent of the odd variables. Their Hilbert–Schmidt estimate does not trace over \(\mathcal E\). This factorization is stronger than a bare estimate on an operator-valued squeeze matrix.

## Positive majorant for the commuting ghost

Use the existing sufficiently small fixed \(L\), so the body commuting-ghost squeeze \(S_0\) satisfies

\[
\|S_0\|\leq\kappa<1,
\qquad \|S_0\|_{\rm HS}^2\leq C_Ln.
\tag{13}
\]

The two commuting families can be combined into one symmetric matrix with off-diagonal blocks \(W_0,W_0^T\). This changes only fixed multiplicities. Work first with finitely many external modes and their Bargmann variables \(z\). Each even perturbation from (11) satisfies

\[
\left\|\tfrac12z^T\delta S(\eta)z\right\|_{\mathcal E}
\leq C_L\varepsilon^2\|B^Tz\|\,\|Ez\|
\leq z^\dagger P_\delta z,
\tag{14}
\]

where \(P_\delta\) is a positive scalar matrix formed from a fixed sum of \(\overline B B^T\) and \(E^\dagger E\). It obeys

\[
\|P_\delta\|\leq C_L\varepsilon^2,
\qquad \operatorname{Tr}P_\delta\leq C_Ln\varepsilon^2.
\tag{15}
\]

Fixed factors of two from squaring a norm are absorbed in \(P_\delta\). Choose \(\varepsilon\) so that its operator norm uses less than one quarter of the margin \(1-\kappa\). This is the external bosonic stability condition in addition to (9).

It is not necessary to assert a determinant formula for a general operator-valued bosonic squeeze. The pointwise majorant (14) will be integrated against the ordinary positive Bargmann measure.

## Fermionic and mixed external block

After another fixed level margin, the body fermionic squeeze has trace norm \(O_L(n)\): factor it as two exponential grade weights around a bounded matrix. Hence its quadratic fermion creation operator has norm \(O_L(n)\).

The change of that squeeze has the factorization \(BA_{\rm even}E\). For fermionic creation operators \(\theta_i^\dagger\), the row \(\theta^\dagger B\) and the column \(E\theta^\dagger\) have operator norms at most \(\|B\|_{\rm HS}\) and \(\|E\|_{\rm HS}\). Thus the full even fermion creation generator has norm at most \(C_Ln\), uniformly in the external mode cutoff. Its exponential costs at most \(e^{C_Ln}\).

For a mixed commuting/anticommuting block, the same factorization gives

\[
\|Q_{\rm mix}(z,\eta,\theta^\dagger)\|
\leq C_L\varepsilon\sqrt n\,\|B^Tz\|,
\tag{16}
\]

and a fixed finite sum of such terms for the full system. Given a fixed \(\alpha>0\), Young's inequality bounds the doubled exponent by

\[
2\|Q_{\rm mix}\|
\leq\alpha\|B^Tz\|^2+C_{L,\alpha}\varepsilon^2n.
\tag{17}
\]

Choose \(\alpha\), independently of valence, so that the positive matrix \(P_{\rm mix}\) from the first term also uses less than one quarter of the margin \(1-\kappa\). Its trace is \(O_L(n)\) by (12). The second term is already \(O_L(n)\).

All generators are even elements of the combined creation algebra of external fermions and odd parameters. They commute as Grassmann polynomials, so factoring their exponentials introduces no omitted commutator term. The graded signs affect coefficients, but not the displayed norm bounds.

## Bargmann integral and coefficient family

Let \(P\geq0\) be the sum of the matrices in (14) and (17), including the fixed factors from squaring the state norm. The preceding choices ensure

\[
\|P\|\leq\tfrac12(1-\kappa),
\qquad \operatorname{Tr}P\leq C_Ln.
\tag{18}
\]

Apart from factors bounded by \(e^{C_Ln}\), the squared external norm is bounded by

\[
\int e^{\operatorname{Re}(z^TS_0z)+z^\dagger Pz}
\,d\gamma(z),
\tag{19}
\]

where \(d\gamma\) is standard complex Gaussian Bargmann measure. In real coordinates the quadratic matrix is \(K(S_0)+P_{\mathbb R}\). Here

\[
\operatorname{Tr}K(S_0)=0,\quad
\|K(S_0)\|\leq\kappa,\quad
\|K(S_0)\|_{\rm HS}^2=2\|S_0\|_{\rm HS}^2,
\]

\[
\operatorname{Tr}P_{\mathbb R}=2\operatorname{Tr}P,
\qquad
\|P_{\mathbb R}\|_{\rm HS}^2
\leq2\|P\|\operatorname{Tr}P.
\tag{20}
\]

Its norm is less than one by (18). The elementary log-determinant inequality

\[
-\log(1-x)\leq x+\frac{x^2}{2(1-q)},\qquad |x|\leq q<1,
\]

therefore bounds (19) by \(e^{C_Ln}\), using (13), (18), and (20). In particular, no estimate proportional to the number of retained bosonic modes is used. The bound is uniform as that number tends to infinity.

The relative internal determinant in [the diffuse ghost calculation](string-diffuse-ghost.md) has exterior-operator norm at most \(e^{C_Ln}\) in its specified heat prescription. Multiplying it and retaining the established body scalar preserves the same bound. Finite external cutoff states have consistent coefficients and a uniform Hilbert norm, so their coefficient limit defines the weighted Fock vector with that bound.

Finally, converting its exterior \(\ell^2\) norm to the sum of the norms of all odd coefficients costs at most \(2^{r/2}\). Restoring \(\eta\) from \(\varepsilon\eta\) costs at most \(\varepsilon^{-r}\). Since \(r=O(n)\),

\[
\boxed{
\sum_I\bigl\|[\eta_I]\,
\mathcal V^{\rm gh}_{\chi}\bigr\|_t
\leq A_L^n.}
\tag{21}
\]

The external oscillator weight \(t>0\) is fixed throughout. Only the auxiliary odd variables were rescaled. The independent barred ghost system gives the same estimate with changed constants.

Here the coefficient is evaluated in the same normalized body tangent and odd frames as the preceding scalar comparison. The body even volume form, with its Weil–Petersson zero-mode interpretation, remains attached to the density; it is not replaced by a numerical constant in (21).

## Constraint changes and remaining scope

If the constraints themselves become \(F_\chi\), set

\[
H_\chi=Q_\chi^\dagger F_\chi.
\]

The exact formulas are

\[
G_{\chi,F_\chi}
=G_\chi-G_\chi F_\chi H_\chi^{-1}Q_\chi^\dagger,
\qquad
Q_{\chi,F_\chi}^\dagger=H_\chi^{-1}Q_\chi^\dagger,
\tag{22}
\]

and the scalar gains \(\operatorname{Ber}(H_\chi)^{-1}\). Shifted component constraints require their actual delta expansion, for example \(\delta(\beta+\eta b)=\exp(\eta b\,\partial_\beta)\delta(\beta)\). Formula (21) does not silently discard these terms; it concerns the fixed constraints of the frozen finite component slice. A moving-frame application must bound (22) and its determinant in the chosen transport.

There is a quantitative sufficient condition: if the specified \(F_\chi-F\), after the same fixed odd scaling, has norm \(O_L(\varepsilon)\) from the coefficient space to the required fixed core Sobolev space, then \(\|H_\chi-I\|=O_L(\varepsilon)\) and \(\|H_\chi^{-1}\|\leq2\) after reducing \(\varepsilon\). Its coefficient-space rank is \(O(n)\), so the finite supertrace logarithm bounds \(\operatorname{Ber}(H_\chi)^{-1}\) by \(e^{C_Ln}\), without tracing over exterior dimension. This is a sufficient moving-constraint hypothesis, not a bound inferred merely from the body frame.

The external theorem uses the native positive-input oscillator modules for which the body contraction (13) was proved. In the NS sector these are the standard picture-\(-1\) modules. The stated Ramond positive-input blocks may retain their allowed \(\gamma_0\) output row, but this does not introduce a finite partition sum for an unrestricted zero-to-zero Ramond module. The separately specified BPZ/restricted zero-mode pairing remains necessary.

The complete result is an actual constrained ghost finite Gaussian estimate, including its weighted external state, in the specified frozen constraint convention. It uses the real ghost action and both stages of bosonic inverse stability. The [finite-prescription theorem](string-finite-prescription.md) preserves (21) within its fixed local prescription class: its scalar correction and inverse have coefficient bounds \(A_L^n\), and the covariance is unchanged. Transporting the constraints over a global supermoduli construction, selecting an unspecified BV extension, and combining the result with every physical boundary/source map remain separate tasks. No critical-partition normalization or finite-coupling current conclusion is inferred.
