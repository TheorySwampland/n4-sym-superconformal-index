# Exact residue recursion for the complete marked moment

Date: 2026-10-25. Batch 40, starting from baseline \(\texttt{60401a4}\). Every complete moment with \(X_1^r=(p_1p_{-1})^r\) inserted has a terminating recursion in the number of marks. The recursion retains the finite Macdonald raising and lowering operators until their commutators are taken. Those commutators are diagonal spectral residues; the thermal trace then reduces a moment with \(r\) marks to moments with at most \(r-1\) marks. The terminal objects are scalar partition traces with multiplicative spectral insertions.

This closes an exact algebra for the actual moments, including all cross-path contributions. In particular, it applies to the unchanged original polynomial filter by combining moments through its prescribed quadratic degree. It is not an estimate of their absolute norm. A uniform bound on the resulting contact residues and their normal derivatives when the number of marks grows remains open.

The [entry](../ENTRY.md) was reread in full. The style-markdown skill is used. Inputs are the [completed source regrouping](macdonald-source-operator-regrouping-37.md), [one-box rational current](macdonald-first-marked-trace-38.md), [first-marked Ward factorization](macdonald-first-marked-ward-factorization-39.md), and the companion [second-mark bridge](macdonald-second-marked-bridge-40.md). The identities below are new deductions and await independent review. The [bounded exact check](macdonald-marked-residue-recursion-40.py) and [output](macdonald-marked-residue-recursion-40.json) verify 17 decorated commutator matrices, five external-residue expressions, and 16 thermal block coefficients. They do not test a rank-uniform bound.

## Finite Macdonald operator

Work first at generic inside parameters \((p,t)\). Let \(\mathcal H_N\) have basis \(P_\nu\), where \(\nu_1\ge\cdots\ge\nu_N\ge0\). Set

\[
x_i(\nu)=p^{\nu_i}t^{N-i},
\qquad
R_\nu=\prod_{i=1}^N
\frac{(t^{N-i+1};p)_{\nu_i}}
{(pt^{N-i};p)_{\nu_i}},
\]

\[
(P_\nu,P_\kappa)_N
=\delta_{\nu\kappa}\frac{R_\nu}{b_\nu},
\qquad
\mathsf LP_\nu=|\nu|P_\nu,
\qquad
\mathsf RP_\nu=R_\nu P_\nu.
\tag{1}
\]

The bilinear Laurent-pairing form in (1) is used algebraically; positivity is not assumed after continuation. Let \(\mathsf M\) be multiplication by \(p_1\) in \(N\) variables, and let \(\mathsf A\) be its adjoint in this form. Thus

\[
\mathsf A
=\mathsf R^{-1}
\left(\chi_1\frac{\partial}{\partial p_1}\right)\mathsf R,
\qquad
\chi_1=\frac{1-p}{1-t},
\tag{2}
\]

with the stable lowering operator restricted to the finite-row subspace. If

\[
\mathsf MP_\nu
=\sum_{\nu+e_i\ {\rm allowed}}c_i(\nu)P_{\nu+e_i},
\]

then

\[
\mathsf AP_{\nu+e_i}
=\frac{w_i(\nu)}{c_i(\nu)}P_\nu
+\text{other removable rows},
\]

\[
w_i(\nu)
=\prod_{\ell\ne i}
\frac{(1-tx_i/x_\ell)(1-(p/t)x_i/x_\ell)}
{(1-x_i/x_\ell)(1-px_i/x_\ell)}.
\tag{3}
\]

Here \(w_i=c_i^2b_\nu R_{\nu+e_i}/(b_{\nu+e_i}R_\nu)\). Forbidden additions have zero weight. All operator formulas are first read where denominators are nonzero, then continued meromorphically.

With the complete normalization

\[
H_N(t;p)=
\frac{(p;p)_\infty}{(t;t)_N(pt^N;p)_\infty},
\]

the actual complete marked moment is

\[
\boxed{
\mathcal L_{N,(1^r)}(t,u;p)
=H_N(t;p)\operatorname{Tr}_{\mathcal H_N}
\left(u^{\mathsf L}\mathsf R\mathsf A^r\mathsf M^r\right).
}
\tag{4}
\]

To check (4), expand \(p_1^rP_\nu=\sum_\kappa d_\nu^\kappa P_\kappa\). The corresponding diagonal entry is

\[
(\mathsf A^r\mathsf M^r)_{\nu\nu}
=\sum_\kappa(d_\nu^\kappa)^2
\frac{b_\nu R_\kappa}{b_\kappa R_\nu},
\]

which is precisely the finite Macdonald norm of the complete path sum. For \(r=2\), this is the kernel \(V_N\) of the companion note. Replacing it by a diagonal power of \(W_N=\sum_iw_i\) would change the moment.

## Decorated commutator

For a rational function \(f\), define a raising operator \(\mathsf E_f\) and a lowering operator \(\mathsf A_f\) by their edge coefficients:

\[
\begin{aligned}
\mathsf E_fP_\nu
&=\sum_{\nu+e_i\ {\rm allowed}}
c_i(\nu)f(x_i(\nu))P_{\nu+e_i},\\
\mathsf A_fP_\kappa
&=\sum_{\nu=\kappa-e_i\ {\rm allowed}}
\frac{w_i(\nu)}{c_i(\nu)}
f(x_i(\nu))P_\nu.
\end{aligned}
\tag{5}
\]

The lowering decoration is evaluated at the content of the lower endpoint. In particular \(\mathsf E_1=\mathsf M\) and \(\mathsf A_1=\mathsf A\).

For every pair \(f,g\),

\[
\boxed{
[\mathsf A_f,\mathsf E_g]=\mathsf C_{fg},
}
\tag{6}
\]

where \(\mathsf C_h\) is diagonal, with

\[
\boxed{
C_h(\nu)
=\sum_{\nu+e_i\ {\rm allowed}}h(x_i)w_i(\nu)
-\sum_{\nu-e_i\ {\rm allowed}}
h(x_i/p)w_i(\nu-e_i).
}
\tag{7}
\]

There are two points in the proof.

First extend the finite Macdonald basis to all dominant integral signatures by determinant shifts. On this Laurent space, multiplication by \(p_1\) and by \(p_{-1}\) commute. If \(\Pi_+\) projects to nonnegative last part, then \(\mathsf A=\Pi_+p_{-1}\Pi_+\) and \(\mathsf M=p_1|_{\mathcal H_N}\). Their commutator is

\[
[\mathsf A,\mathsf M]
=\Pi_+p_1(1-\Pi_+)p_{-1}\Pi_+.
\tag{8}
\]

The only omitted one-box lowering edge has last part \(0\to-1\). A one-box raising edge returns it to the polynomial space only by reversing that same bottom-row edge. Thus (8) is diagonal. This accounts for the finite-variable boundary; it is not discarded.

Second, an off-diagonal transition replaces \(\nu\) by \(\nu+e_i-e_j\), \(i\ne j\). Its two possible operator orders acquire the same scalar decoration \(g(x_i)f(x_j/p)\), because changing one row leaves the other row's content unchanged. Their bare coefficients cancel by (8). The remaining diagonal transitions are exactly (7). This proves (6) without assuming a scalar approximation to \(\mathsf A\mathsf M\).

## External residue for the Cartan factor

Define

\[
Q_\nu(z)=\prod_i(z-x_i),
\qquad
G_\nu(z)=
\frac{Q_\nu(tz)Q_\nu(pz/t)}
{Q_\nu(z)Q_\nu(pz)},
\qquad
c(p,t)=\frac{t(p-1)}{(t-1)(p-t)}.
\tag{9}
\]

Let \(\mathsf D_{g_z}\) be diagonal multiplication by \(G_\nu(z)\), where

\[
g_z(x)=\frac{(tz-x)(pz/t-x)}{(z-x)(pz-x)},
\qquad
G_\nu(z)=\prod_i g_z(x_i).
\tag{10}
\]

For generic auxiliary parameters, the rational residue theorem gives

\[
\boxed{
\mathsf C_h
=-c(p,t)
\sum_{\zeta\in\mathcal E(h)}
\operatorname{Res}_{z=\zeta}
\frac{h(z)}z\,\mathsf D_{g_z}\,dz,
\qquad
\mathcal E(h)=\{0,\infty,1/p\}\cup\operatorname{Pole}(h).
}
\tag{11}
\]

Coincident locations in \(\mathcal E(h)\) are counted once, using the full residue. A member that is regular contributes zero. The decoration is assumed regular on valid edge contents initially; the resulting rational identity extends to other admissible parameters.

Indeed, a \(Q_\nu(z)\) pole at \(x_i\) has residue \(w_i(\nu)/c\). A \(Q_\nu(pz)\) pole at \(x_i/p\) for an allowed removal has residue \(-w_i(\nu-e_i)/c\), by the opposite-edge identity from batch 39. A forbidden nonbottom removal is canceled by the numerator. The only unmatched bottom pole is at \(z=1/p\) when \(\nu_N=0\); it belongs to the external set in (11). All remaining residues are those of \(h\), zero, and infinity.

Thus the off-diagonal matrix information needed by the next moment has been reduced to a **diagonal multiplicative spectral current**, with an explicit boundary residue. Higher-order poles require derivatives. Formula (11) never replaces them by simple evaluation.

## Moving a spectral insertion

For a rational row factor \(\phi\), write

\[
\mathsf D_\phi P_\nu
=\Phi_\nu P_\nu,
\qquad
\Phi_\nu=\prod_i\phi(x_i),
\qquad
q_\phi(x)=\frac{\phi(px)}{\phi(x)}.
\]

At generic nonzero values, the exact commutation rules are

\[
\begin{aligned}
\mathsf D_\phi\mathsf E_f
&=\mathsf E_{f q_\phi}\mathsf D_\phi,
&
\mathsf D_\phi\mathsf A_f
&=\mathsf A_{f/q_\phi}\mathsf D_\phi,\\
\mathsf E_f\mathsf D_\phi
&=\mathsf D_\phi\mathsf E_{f/q_\phi},
&
\mathsf A_f\mathsf D_\phi
&=\mathsf D_\phi\mathsf A_{f q_\phi}.
\end{aligned}
\tag{12}
\]

They follow by comparing the two endpoint eigenvalues, so they also hold after rational continuation. Consequently any factor in (11) can be moved to the trace weight. Only rational decorations of the remaining raising and lowering operators change. The complete residue must act on that changed expression, and its original residue cycle is retained.

## Thermal reduction in the number of marks

For a degree-preserving word \(\mathsf O\), define

\[
\langle\mathsf O\rangle_\phi
=H_N\operatorname{Tr}
\left(\mathsf T_\phi\mathsf O\right),
\qquad
\mathsf T_\phi=u^{\mathsf L}\mathsf R\mathsf D_\phi.
\tag{13}
\]

The terminal trace is

\[
\mathcal Z_N[\phi]
=\langle1\rangle_\phi
=H_N\sum_{\ell(\nu)\le N}u^{|\nu|}R_\nu\Phi_\nu.
\tag{14}
\]

Put

\[
r_0(x)=\frac{1-tx}{1-px},
\qquad
a_\phi(x)=r_0(x)q_\phi(x).
\]

The ratio of the thermal weight across an allowed addition is \(u\,a_\phi(x_i)\), hence

\[
\operatorname{Ad}_{\mathsf T_\phi}(\mathsf E_f)
:=\mathsf T_\phi\mathsf E_f\mathsf T_\phi^{-1}
=u\,\mathsf E_{f a_\phi}.
\tag{15}
\]

Consider a normally ordered balanced word

\[
\mathsf Y\mathsf X
=\mathsf A_{g_1}\cdots\mathsf A_{g_r}
\mathsf E_{f_1}\cdots\mathsf E_{f_r},
\qquad r\ge1.
\]

Define its raising-block thermal inverse

\[
\boxed{
\mathsf B_{\phi,\mathsf X}
=\sum_{n\ge0}u^{rn}
\mathsf E_{f_1a_\phi^n}\cdots
\mathsf E_{f_ra_\phi^n}.
}
\tag{16}
\]

This is a formal \(u\)-series and satisfies

\[
\mathsf B_{\phi,\mathsf X}
-\operatorname{Ad}_{\mathsf T_\phi}
(\mathsf B_{\phi,\mathsf X})
=\mathsf X.
\tag{17}
\]

Cyclicity of the graded trace now proves

\[
\boxed{
\langle\mathsf Y\mathsf X\rangle_\phi
=\left\langle
[\mathsf Y,\mathsf B_{\phi,\mathsf X}]
\right\rangle_\phi.
}
\tag{18}
\]

For clarity, the second term is

\[
\operatorname{Tr}\left(
\mathsf T_\phi\mathsf Y
\operatorname{Ad}_{\mathsf T_\phi}\mathsf B
\right)
=\operatorname{Tr}(\mathsf T_\phi\mathsf B\mathsf Y),
\]

so neither the thermal ratio nor the ordering in (18) is optional.

Expanding the commutator in (18) reduces the number of raising and lowering operators by one:

\[
\begin{aligned}
[\mathsf A_{g_1}\cdots\mathsf A_{g_r},
 \mathsf E_{f_1a_\phi^n}\cdots\mathsf E_{f_ra_\phi^n}]
={}&\sum_{i,j}
\mathsf A_{g_1}\cdots\mathsf A_{g_{i-1}}
\mathsf E_{f_1a_\phi^n}\cdots
\mathsf E_{f_{j-1}a_\phi^n}\\
&\quad\cdot\mathsf C_{g_i f_j a_\phi^n}
\mathsf E_{f_{j+1}a_\phi^n}\cdots
\mathsf E_{f_ra_\phi^n}
\mathsf A_{g_{i+1}}\cdots\mathsf A_{g_r}.
\end{aligned}
\tag{19}
\]

Each summand has \(r-1\) raising operators and \(r-1\) lowering operators. To finish the reduction:

1. Replace the Cartan factor by (11), keeping its auxiliary residue variable independent.
2. Move \(\mathsf D_{g_z}\) to the trace weight using (12), replacing \(\phi\) by \(\phi g_z\).
3. Put the remaining word in normal order with \(\mathsf E_f\mathsf A_g=\mathsf A_g\mathsf E_f-\mathsf C_{gf}\).
4. Apply (18) again to every remaining balanced normally ordered word.

Normal ordering terminates: an exchange reduces the number of inverted operator pairs, while its commutator term removes one raising and one lowering operator. Every thermal reduction strictly decreases the largest remaining number of marks. At zero marks, only (14) remains. This proves a closed residue recursion, valid for every finite \(r\) and \(N\), for the actual trace (4).

The recursion is not restricted to a fixed number of marks as an algebraic identity. For any prescribed finite \(r=r_N\), including \(r_N=O(N^2)\), it still terminates. No bound uniform in that growing depth is implicit.

## Coefficientwise justification

Treat all auxiliary residue variables as independent and initially take \(\phi\) and every edge decoration to be independent of \(u\). At a fixed thermal degree, only finitely many partitions and finitely many \(n\) from (16) occur. Every word has finite row branching. Thus cyclic trace rearrangement, commutator expansion, and the residue identities are coefficientwise finite calculations.

The coefficient extraction is performed with the inherited residue prescriptions. It is not an interchange of an infinite absolute sum with a contour limit. Source-dependent spectral values may be substituted afterward only in a region where the continued expression and its inherited expansion are defined. In particular, substituting a root that approaches a content as \(u\to0\) before proving the grading can introduce negative powers that are absent from the original moment.

The above formulation avoids that issue: the thermal inverse in (16) leaves the residue variables independent throughout the algebra. It uses no source-dependent branch solution. The companion [decorated Ward hierarchy](macdonald-decorated-ward-hierarchy-40.md) provides a more compact rational one-box reduction when such branch choices and their confluent derivatives can be handled together.

## Original filter and source

Keep the prescribed filter exactly as given:

\[
F_N(X_1)
=\sum_{s=0}^{K_N}
\beta_{N,s}\frac{X_1^s}{N^{2s}}.
\tag{20}
\]

Its finite compressed operator is

\[
\mathsf F_N
=\sum_{s=0}^{K_N}
\frac{\beta_{N,s}}{N^{2s}}
\mathsf A^s\mathsf M^s.
\tag{21}
\]

This follows by testing against polynomial vectors:
\((f,\mathsf A^s\mathsf M^s g)_N=(p_1^sf,p_1^sg)_N=(f,X_1^s g)_N\).
The actual complete filtered \(r\)-marked moment is therefore

\[
\boxed{
\begin{aligned}
\mathcal L_{N,F,(1^r)}
&=H_N\operatorname{Tr}
\left(u^{\mathsf L}\mathsf R
\mathsf A^r\mathsf F_N\mathsf M^r\right)\\
&=\sum_{s=0}^{K_N}
\frac{\beta_{N,s}}{N^{2s}}
\mathcal L_{N,(1^{r+s})}.
\end{aligned}
}
\tag{22}
\]

Apply (18)–(19) to each complete moment in this finite sum, then retain the signed sum with the original coefficients. No degree, threshold, or normalization has been changed. In particular, this is not the occupation multiplier produced by pulling the filter outside the current, whose failure was established in batch 37.

For an independent first-mode source \(a_1\), the marked coefficient is

\[
[a_1^r]\,
I_N^U[F_N;B_1=u+a_1,\ B_n=u^n\ (n>1)]
=\frac{\mathcal L_{N,F,(1^r)}}{r!\chi_1^r}.
\tag{23}
\]

The physical source changes every \(B_n\). Thus (23) supplies its complete repeated first-mode component and the full original filter, but does not claim a reduction for every mixed higher-mode marking. In particular, the full coefficient of physical transverse degree two also contains a mode-two insertion.

## Wall continuation and the remaining estimate

Equations (4)–(23) are identities before the antipodal limit and therefore retain all normal dependence. Continue the completed expression to

\[
t=-p^{-a}(1-h)^{1/2}.
\]

Every contact residue, including \(z=1/p\), must be evaluated with the full expression before taking a wall coefficient, or replaced by its complete confluent derivative formula. Individual recursion branches need not have the universal pole ceiling; cancellations among them are part of the identity.

At generic separated auxiliary parameters, the highest scalar coefficient of a terminal trace \(\mathcal Z_{2m}[\phi]\) has the paired-block factorization proved in batch 39. That statement does not permit specialization through a singular contact residue. The latter can require lower normal terms of \(\mathcal Z_N[\phi]\), and its number and derivative order grow along the recursion.

The exact result here reduces the outstanding filtered signed-moment problem to a specific analytic question: bound the **completed, signed residue recursion** for (22), with its original source normalization, uniformly through \(r+K_N=O(N^2)\) on the normal disk used for scalar Laurent extraction. Neither a bound for generic terminal blocks nor a bound for a single first-marked trace supplies that estimate. The absolute occupation-diagonal norm in batch 37, equation (16), also remains unproved.

## Original group

On the face, the \(SU(N)\) first-mode insertion is \(X_1-1\). With the unchanged common-rotation-invariant filter,

\[
\boxed{
\mathcal L^{SU}_{N,F,(1^r)}
=\frac{1}{I_1^U(t,u,0;p)}
\sum_{j=0}^r(-1)^{r-j}\binom rj
\mathcal L^U_{N,F,(1^j)}.
}
\tag{24}
\]

This identity is first taken in the original defining chamber, or its positive physical grading. It then determines the complete continuation. The full \(h\)-dependence of the abelian divisor remains inside any lower-normal coefficient extraction. For the unrestricted physical source one must instead retain the complete factor \(I_1^U(t,u,z;p)\); equation (24) is the independent first-mode differentiation of that relation at the face.

The recursion closes the algebra of the actual first-mode marked and filtered moments. The required growing-mark coefficient estimate and the entropy proposition remain open.
