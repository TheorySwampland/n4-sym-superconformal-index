# Moving-frame antighost source bound

The moving-frame insertion has an exponential all-degree bound even when the span of its derivative profiles has dimension of order \(n^2\). The relevant quantity is the trace of their collective covariance, not the number of profile directions. An operator-valued Bargmann evaluation lemma retains the full odd dependence of the deformed ghost response, including its finite zero-mode row.

The result applies to the antighost-only source

\[
\exp\left(\sum_{a,\alpha}
dm^a\,\eta^\alpha\,
\beta(A_ae_\alpha)\right),
\qquad A_a=\partial_aF,
\tag{1}
\]

and to its unsaturated \(b\)-source partner. It is a pointwise source estimate in a normalized even tangent frame. It does not itself estimate higher moduli derivatives, a global partition of unity, or the mass of a global integration chain.

## Derivative budget

Let \(D=\mathbb C^m\) carry the odd variables \(d_a=dm^a\), and let \(E=\mathbb C^r\) carry the odd coordinates \(\eta_\alpha\), with \(m,r\leq Cn\). Let \(H\) be the profile Hilbert space and \(A_a:E\to H\) the derivative family. Assume

\[
\sum_aA_aA_a^\dagger\leq C I_H,
\qquad
\sum_aA_a^\dagger A_a\leq C I_E,
\qquad
\sum_a\|A_a\|_{\rm HS}^2\leq Cn.
\tag{2}
\]

Put

\[
K_A=\sum_aA_aA_a^\dagger,
\qquad \|K_A\|\leq C,
\quad \operatorname{Tr}K_A\leq Cn.
\tag{3}
\]

The profile span \(H_A=\operatorname{span}\{A_ae_\alpha\}\) may have dimension as large as \(mr\). No bound by \(Cn\) for that dimension is assumed. The principal source estimate uses (3); the second bound in (2) is compatible with bounded profile transport but is not substituted for a slot count.

## Exact scalar source kernel

For a Bargmann variable \(u\in H_A\), define the \(m\times r\) matrix

\[
M(u)_{a\alpha}=\langle A_ae_\alpha,u\rangle,
\qquad
\Phi_s(u,d,\eta)=\exp\bigl(s\,d^TM(u)\eta\bigr),
\tag{4}
\]

with the bilinear/conjugate convention chosen consistently for Bargmann evaluation. Its absolute norm is unaffected by that choice. Give exterior monomials their standard orthonormal normalization. Singular-value decomposition of the numerical matrix \(M(u)\) reduces the exponential to a product of independent two-fermion factors. Therefore

\[
\boxed{
\|\Phi_s(u)|0\rangle\|^2
=\det(1+s^2M(u)^\dagger M(u))
\leq e^{s^2u^\dagger K_Au}.}
\tag{5}
\]

Here \(s>0\) is fixed. The trace identity behind the inequality is
\(\operatorname{Tr}(M(u)^\dagger M(u))=u^\dagger K_Au\).
Thus, if \(s^2\|K_A\|<1\),

\[
\|\Phi_s\|_{\mathcal F_B(H_A)\otimes\Lambda(D\oplus E)}^2
\leq\det(1-s^2K_A)^{-1}
\leq
\exp\left(\frac{s^2\operatorname{Tr}K_A}
{1-s^2\|K_A\|}\right).
\tag{6}
\]

The determinant in (6) is bounded by its trace, even when its rank is \(O(n^2)\). It is not replaced by a constant to that rank.

The source also has a bound as a multiplication operator on a coefficient space already containing the same \(\eta\)'s. For one pair, the norm of \(1+t d^\dagger\eta^\dagger\) is

\[
\frac{\sqrt{4+|t|^2}+|t|}{2}
\leq\sqrt2\sqrt{1+|t|^2}.
\]

Applying this to the singular pairs of \(M(u)\), with \(q=\min(m,r)\), gives

\[
\|M_{\Phi_s(u)}\|
\leq2^{q/2}e^{s^2u^\dagger K_Au/2}.
\tag{7}
\]

Expand \(\Phi_s=\sum_\nu e_\nu(u)p_\nu(d,\eta)\) in normalized Bargmann monomials. On any larger coefficient Hilbert space \(\mathcal K\) containing these exterior variables, define the coefficient multiplication map

\[
\mathcal P_s:\mathcal K\longrightarrow
\mathcal F_B(H_A)\otimes\mathcal K,
\qquad
v\longmapsto\sum_\nu e_\nu\otimes p_\nu v.
\]

Operator-valued Parseval and (7) imply

\[
\boxed{
\|\mathcal P_s\|
\leq2^{q/2}
\exp\left(\frac{s^2\operatorname{Tr}K_A}
{2(1-s^2\|K_A\|)}\right)
\leq e^{C_sn}.}
\tag{8}
\]

Additional external fermions or zero-mode variables do not change this estimate: \(p_\nu\) acts only in \(D\oplus E\). This already accounts for multiplication with a ghost state that depends on \(\eta\); no independent copy of those odd variables is introduced.

## Operator-valued Bargmann evaluation

Let \(w_1,\ldots,w_N\) be commuting bounded operators on \(\mathcal K\), and let their row operator have norm

\[
R=\left\|\sum_h w_hw_h^\dagger\right\|^{1/2}.
\tag{9}
\]

Define evaluation on a normalized Bargmann monomial by

\[
\mathcal E_w\left(\frac{u^\nu}{\sqrt{\nu!}}\otimes v\right)
=\frac{w^\nu}{\sqrt{\nu!}}v.
\]

On homogeneous degree \(k\), this is the repeated row map restricted to the symmetric tensor power, divided by \(\sqrt{k!}\). Its norm is at most \(R^k/\sqrt{k!}\). Cauchy–Schwarz over the orthogonal particle degrees proves

\[
\boxed{\|\mathcal E_w\|\leq e^{R^2/2}.}
\tag{10}
\]

The factorial in this proof is the usual normalized Bargmann factorial, not a loss in valence. In particular (10) is valid for commuting even Grassmann multiplication operators; they need not be numerical values or normal operators.

For completeness, even Grassmann tuples have equal row and column norms. On a finite exterior algebra let

\[
\mathcal B(v_1,v_2)=[v_1\wedge v_2]_{\rm top}.
\]

Its matrix \(J\) is a unitary signed-complement matrix. For even \(p\),
\(\mathcal B(pv_1,v_2)=\mathcal B(v_1,pv_2)\), hence

\[
M_p^T=J M_pJ^{-1}.
\tag{11}
\]

Transposing a row of such multipliers turns it, by unitary similarities, into the corresponding column. Consequently

\[
\boxed{
\left\|\sum_h w_hw_h^\dagger\right\|
=\left\|\sum_h w_h^\dagger w_h\right\|.}
\tag{12}
\]

Apply this first at a finite external fermion cutoff. Its constant is one, independent of the exterior dimension, so uniform limits do not acquire a factor involving the number of external fermion modes.

The same identity controls the physical transpose of an even creation-coefficient matrix \(L=(M_{p_{ij}})\):

\[
L^{T_{\rm ws}}
=(I\otimes J^{-1})L^{T_{\rm total}}(I\otimes J),
\qquad \|L^{T_{\rm ws}}\|=\|L\|.
\tag{12a}
\]

Here the total transpose includes the exterior coefficient space, while the worldsheet transpose exchanges only the matrix indices. For a homogeneous odd block, the Frobenius identity inserts a fixed exterior parity unitary; the norm statement is unchanged. Thus the finitely many graded blocks of the augmented inverse have controlled physical transposes. This uses their creation-coefficient structure, rather than an assertion that arbitrary operator-valued partial transposes preserve norm.

Suppose the \(w_h\) are even Grassmann multipliers and commute with the coefficients \(p_\nu\) in (8). Combining (8)–(10), with \(t=\lambda/s\), gives the exact substitution estimate

\[
\boxed{
\left\|
\exp\left(\lambda\sum_{a,\alpha}
d_a\eta_\alpha\langle A_ae_\alpha,w\rangle\right)
\right\|_{\mathcal K\to\mathcal K}
\leq
2^{q/2}\exp\left[
\frac{s^2\operatorname{Tr}K_A}{2(1-s^2\|K_A\|)}
+\frac{\lambda^2R^2}{2s^2}\right].}
\tag{13}
\]

Indeed, the left side is \(\mathcal E_{tw}\mathcal P_s\). Every source coefficient is even, so its multiplication order is compatible with the operator-valued substitution. Equation (13) retains all odd dependence of \(w\).

## Actual antighost response

The first-order ghost Gaussian pairs antighosts \((b,\beta)\) only with the negative-weight fields \((c,\gamma)\). It has no antighost–antighost contraction, including after the finite odd deformation. Therefore the moving beta insertion in (1) is evaluated on its response to the external negative-weight source and the finite unsaturated zero-mode source. It does not require an infinite positive core-field Gaussian.

In the notation of [the diffuse ghost boundary construction](string-diffuse-ghost-boundary.md), retain the exact augmented inverse \(G_\eta\) and moving left-annihilator \(Q_\eta^\dagger\). Introduce finite odd variables \(\zeta_j\) for the unsaturated \(b\) zero-mode row. The complete antighost response is

\[
w=J_{\rm ext}G_\eta+\zeta^TQ_{\eta,c}^\dagger.
\tag{14}
\]

Its beta component is even. With external commuting Bargmann variables \(z\) and external fermion creators \(\theta^\dagger\), the established boundary factorization writes it in the form

\[
w_\beta
=L_B(\eta)B^Tz
+L_F(\eta)E\theta^\dagger
+L_0(\eta)\zeta^\dagger.
\tag{15}
\]

The first coefficient is even; the other two have the odd parity needed to make each complete summand even. After the already chosen fixed odd scaling, the \(L\)'s have bounded operator norms. The scalar outer maps satisfy

\[
\|B\|+\|E\|\leq C_L,
\qquad
\|B\|_{\rm HS}^2+\|E\|_{\rm HS}^2\leq C_Ln,
\qquad \dim\zeta\leq C_Ln.
\tag{16}
\]

The column norm of \(E\theta^\dagger\) is at most \(\|E\|_{\rm HS}\), and that of the \(\zeta\) column is at most \(\sqrt{\dim\zeta}\). Equations (12), (15), and (16) therefore give the required row bound

\[
\boxed{R_\beta(z)^2\leq
C_L\|B^Tz\|^2+C_Ln.}
\tag{17}
\]

The \(\eta\)-dependent middle maps have not been replaced by their bodies. The equality of row and column norms in (12) is precisely what permits their actual operator bound to be used here.

Choose \(s\) once so that \(s^2\|K_A\|<1/2\). The pair scale \(\lambda\) in (13) is the product of the fixed even-differential and odd-coordinate scalings, including any fixed auxiliary source normalization. Equations (13) and (17) bound the moving beta multiplier by

\[
\|M_{\rm moving}(z)\|^2
\leq\exp(C_Ln+z^\dagger P_Az),
\]

\[
P_A=\frac{C_L\lambda^2}{s^2}\overline B B^T,
\qquad
\|P_A\|\leq C_L\lambda^2,
\quad \operatorname{Tr}P_A\leq C_Ln\lambda^2.
\tag{18}
\]

A fixed reduction of the \(dm\) scale makes \(P_A\) use any prescribed fixed fraction of the retained commuting-ghost contraction margin. The positive Bargmann integral from the existing external Gaussian proof consequently remains bounded by \(e^{C_Ln}\). No trace proportional to \(\dim H_A\) has been introduced.

## Unsaturated even antighost insertion

The ordinary even tangent insertion is generated by

\[
\exp\left(\delta\sum_{a=1}^m d_a\,b(g_a)\right),
\qquad g_a=\mu_a+R_a.
\tag{19}
\]

Use the actual bounded profile map \(g:D\to Y_b\) and its controlled external response. At a finite cutoff, write the odd response vector as \(v_a=w_b(g_a)\). The same bounded transports and scalar outer maps as in (15)–(16) imply

\[
\|\operatorname{col}(v_a)\|
\leq C_L\bigl(\|B^Tz\|+\sqrt n\bigr).
\tag{20}
\]

The finite zero-mode row, whose body contains the normalized tangent identity, is included in this vector. Since the row of the \(m\) creators \(d_a\) has norm at most \(\sqrt m\),

\[
\left\|\delta\sum_a d_av_a\right\|
\leq C_L\delta\sqrt n\,\|B^Tz\|+C_L\delta n.
\tag{21}
\]

For any fixed \(h>0\), Young's inequality bounds the doubled first term by
\(h\|B^Tz\|^2+C_{L,h}\delta^2n\).
Choose \(h\) to use another fixed fraction of the external contraction margin. Thus (19) contributes another positive quadratic form of fixed-small norm and trace \(O(n)\), and an \(e^{O(n)}\) constant.

In the purely scalar-profile case there is also the exact CAR identity

\[
\left\|e^{d^TU^Tb^\dagger}|0\rangle\right\|^2
=\det(1+U^\dagger U)
\leq e^{\|U\|_{\rm HS}^2},
\tag{22}
\]

for \(Ue_a=g_a\). The operator-valued estimate (21) is the one that retains the deformed response and its shared odd variables.

## Exact zero-mode polynomial

The estimate does not divide by a possibly badly conditioned even zero-mode block. Let \(k_{\rm ext}\) and \(J_{\rm ext}\) be the external sources and let the antighost source columns be

\[
\mathcal E_a(\eta)
=\left(g_a,-\sum_\alpha\eta_\alpha A_ae_\alpha\right).
\tag{23}
\]

With the fixed reference augmented inverse, the unsaturated Gaussian is

\[
\begin{split}
Z_{\rm unsat}
={}&R_{\rm ref}(\eta)
e^{J_{\rm ext}G_\eta(k_{\rm ext}+\mathcal E d)}\\
&\times\prod_{j=1}^m
\left[Q_{\eta,c}^\dagger
(k_{\rm ext}+\mathcal E d)\right]_j.
\end{split}
\tag{24}
\]

Equivalently, this is the top \(\zeta\) coefficient of the same expression with the product replaced by
\(\exp(\zeta^TQ_{\eta,c}^\dagger(k_{\rm ext}+\mathcal E d))\).
This gives precisely the response (14). Top exterior coefficient extraction has norm one.

The extra zero-row exponential at \(d=0\) is controlled before that projection. Its external fermion term has a fixed-width factorization through \(\dim\zeta=O(n)\), with Hilbert–Schmidt square \(O(n)\), so its creation generator costs \(O(n)\). Its external commuting term vanishes at \(\eta=0\), and has norm at most \(C_L\varepsilon\sqrt n\|B_0^Tz\|\), where the scalar outer map \(B_0\) has bounded operator norm and Hilbert–Schmidt square \(O(n)\). Young's inequality and one fixed reduction of the existing odd scale add only an \(O(n)\) constant and a positive quadratic form within the commuting-ghost margin. Thus retaining the unsaturated zero-row variables does not assume a bound for an omitted prefactor in (24).

At zero external source, selecting the top \(d\) coefficient in (24) reproduces

\[
\det\bigl(Q_{\eta,c}^\dagger\mathcal E(\eta)\bigr).
\tag{25}
\]

For a full complement whose even columns are (23), the matrix in (25) is its \(H_{cc}\) block. Thus the moving even zero-mode determinant occurs as a numerator polynomial. It has not been declared one or replaced by an inverse. If the entire constraint complement is changed to \(F_\eta\), the exact augmented formulas instead use

\[
H_\eta=Q_\eta^\dagger F_\eta,
\qquad
G_{\eta,F_\eta}=G_\eta-G_\eta F_\eta
H_\eta^{-1}Q_\eta^\dagger,
\]

\[
Q_{\eta,F_\eta}^\dagger=H_\eta^{-1}Q_\eta^\dagger,
\qquad\text{scalar factor }\operatorname{Ber}(H_\eta)^{-1}.
\tag{26}
\]

These are retained when that change is made. Formula (24) avoids introducing a separate \(H_{cc}^{-1}\) merely to saturate the even zero modes.

## Coefficient bound and scope

Multiply the controlled source operators into the already bounded ghost functional. Equations (18) and (21) add positive Bargmann quadratic forms whose operator norms fit the retained contraction margin and whose traces are \(O(n)\). The existing scalar relative determinant and body normalization remain attached. Therefore the joint external Fock/exterior norm is at most \(e^{C_Ln}\).

Restoring fixed \(dm\) and \(\eta\) scales costs at most constants to the powers \(m,r\). Passing from exterior \(\ell^2\) to the sum of all \((dm,\eta)\) coefficient norms costs at most \(2^{(m+r)/2}\). The \(\zeta\) top projection costs one. Consequently

\[
\boxed{
\sum_{I,J}
\bigl\|[dm_I\eta_J]\,Z_{\rm moving}\bigr\|_t
\leq A_L^n.}
\tag{27}
\]

The external oscillator weight \(t>0\) is fixed. Only auxiliary form/odd variables are rescaled. If an auxiliary bosonic source scale is used, its restoration is charged to the occupied degree, at most \(\min(m,r)\), rather than to the profile rank.

Equation (27) assumes the derivative budgets (2), the bounded actual augmented transports in (15)–(16) and (20), and the previously established external Gaussian margin. The algebraic argument proves the source estimate under those stated geometric inputs, including full shared odd dependence and unsaturated zero modes. It supplies no estimate for a global sum over moduli charts or for an integration-chain boundary that is not already controlled by those inputs.
