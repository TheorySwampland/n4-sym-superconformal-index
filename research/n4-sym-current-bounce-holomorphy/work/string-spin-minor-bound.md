# Unnormalized spin Pfaffian bound

Small spin eigenvalues do not force a loss in an unnormalized fermionic insertion estimate. At finite spectral cutoff, the determinant multiplying a fermionic inverse minor cancels its apparent pole exactly. Integrating the low modes as a Grassmann polynomial gives a bound exponential in the number of low modes and source directions, with no lower bound on those eigenvalues.

For the actual quadratic matter action, integrating the nonconstant bosonic field produces a bounded even-Grassmann perturbation of the spin operator. A fixed rescaling of the odd variables then bounds its full low-mode Schur complement and Pfaffian by \(e^{Cn}\), including low/high mixing and the local quadratic gravitino term. This is the main low-mode conclusion below. Its high-mode determinant remains a separate factor.

The deterministic source theorem also has a continuum limit for a finite family of genuine \(L^2\) sources with a controlled collective norm. A Gaussian corollary controls the low-mode source induced by localized smooth gravitini. Smoothness alone does not give the corresponding high-mode source estimate: that ultraviolet issue is distinct from the vacuum determinant counterterms.

## Finite Gaussian and complementary minor

Let \(F\) be a complex skew matrix on a space \(V\) of even dimension \(2M\), and let \(J:V\to W\), where \(\dim W=r\). Give exterior algebras their usual Hilbert norms, with ordered square-free monomials orthonormal. Define

\[
Z_{F,J}(\eta)=\int d\psi\,
\exp\left(\tfrac12\psi^TF\psi+\eta^TJ\psi\right).
\tag{1}
\]

When \(F\) is invertible, this equals \(\operatorname{Pf}(F)\exp(\pm\eta^TJF^{-1}J^T\eta/2)\), with a sign fixed by the Berezin ordering. The integral (1), rather than that inverse expression, is the definition at a zero eigenvalue.

For a source subset \(I\) of even size \(2k\), direct expansion gives

\[
[\eta_I]Z_{F,J}
=\sum_{|S|=2k}\varepsilon(I,S)
\det J_{I,S}\,\operatorname{Pf}(F_{S^c,S^c}).
\tag{2}
\]

Thus the coefficient is polynomial in \(F,J\). For invertible \(F\), (2) is the complementary-Pfaffian-minor identity for \(\operatorname{Pf}(F)\operatorname{Pf}((JF^{-1}J^T)_I)\). No inverse small singular value remains in the unnormalized coefficient.

This cancellation preserves the vacuum scalar: \(Z_{F,J}(0)=\operatorname{Pf}(F)\). If an exact zero mode is unsaturated, the vacuum coefficient vanishes. Replacing it by a primed determinant would change the integral.

## Low-mode estimate

Fix \(\mu>0\). A unitary skew normal form puts \(F\) into blocks \(\sigma_j\begin{psmallmatrix}0&1\\-1&0\end{psmallmatrix}\). Split them into \(\sigma_j<\mu\) and \(\sigma_j\geq\mu\), and write

\[
V=V_<\oplus V_>,\qquad d=\dim V_<,
\qquad F=F_<\oplus F_>,\qquad J=(J_<,J_>).
\tag{3}
\]

The number \(d\) is even. Let \(w(F_<)\in\Lambda V_<\) be the vector of complementary Pfaffian minors of \(F_<\). It is the exterior Hodge complement of \(\exp(\psi^TF_<\psi/2)\), up to signs. In particular,

\[
\|w(F_<)\|^2=\prod_{j\in<}(1+\sigma_j^2)
\leq(1+\mu^2)^{d/2}.
\tag{4}
\]

Equation (2) says that the low integral is \(\Gamma(J_<)w(F_<)\), where \(\Gamma(J)=\bigoplus_q\wedge^qJ\). If \(s_j(J)\) are its singular values, then

\[
\|\Gamma(J)\|=\prod_j\max\{1,s_j(J)\}
\leq\exp\left(\tfrac12\|J\|_{\rm HS}^2\right).
\tag{5}
\]

Consequently

\[
\boxed{
\|Z_{F_<,J_<}\|_{\Lambda W}
\leq(1+\mu^2)^{d/4}
\exp\left(\tfrac12\|J_<\|_{\rm HS}^2\right).}
\tag{6}
\]

This remains valid when any or all low singular values vanish. It requires only a Hilbert–Schmidt source budget; it does not estimate inverse low-mode covariances.

## High-mode estimate and full finite bound

The high integral is

\[
\operatorname{Pf}(F_>)\exp(\eta^TK_>\eta/2),
\qquad K_>=\pm J_>F_>^{-1}J_>^T.
\tag{7}
\]

In skew normal-form coordinates, define the weighted source norm

\[
\mathcal N_>(J):=
\|J_>|F_>|^{-1/2}\|_{\rm HS}^2.
\tag{8}
\]

The polar factor in \(F_>^{-1}\) is unitary, so the Schatten inequality gives \(\|K_>\|_1\leq\mathcal N_>(J)\). The exact fermionic Gaussian norm and \(\log(1+s^2)\leq2s\) imply

\[
\left\|e^{\eta^TK_>\eta/2}\right\|
=\det(1+K_>^\dagger K_>)^{1/4}
\leq e^{\|K_>\|_1/2}
\leq e^{\mathcal N_>(J)/2}.
\tag{9}
\]

For \(p,q\in\Lambda W\), coefficientwise Cauchy–Schwarz gives

\[
\|pq\|\leq2^{r/2}\|p\|\|q\|.
\tag{10}
\]

There are at most \(2^{|I|}\) disjoint decompositions contributing to any coefficient \(I\); summing their squared terms proves (10). Combining (6)–(10) yields

\[
\boxed{
\|Z_{F,J}\|
\leq |\operatorname{Pf}(F_>)|\,
2^{r/2}(1+\mu^2)^{d/4}
\exp\left[\tfrac12\|J_<\|_{\rm HS}^2
+\tfrac12\mathcal N_>(J)\right].}
\tag{11}
\]

In particular, \(\mathcal N_>(J)\leq\mu^{-1}\|J_>\|_{\rm HS}^2\). Thus \(r,d,\|J\|_{\rm HS}^2=O(n)\) are sufficient for an \(e^{Cn}\) insertion factor at fixed \(\mu\). The weighted condition (8) is weaker and is the more relevant one for local sources.

An individual coefficient is bounded by (11). The sum of absolute values of all coefficients costs another \(2^{r/2}\). All such factors remain exponential when \(r=O(n)\); no number of pairings is bounded separately by a factorial.

## Determinant scalar and continuum regulator

Suppose \(F\) is a spectral cutoff of a skew fermion operator on a smooth compact capped surface. Let \(A=F^\dagger F\) denote its positive square before cutoff. On a family with uniform local geometry and area \(O(n)\), fixed-time heat bounds give

\[
d=\#\{\lambda(A)<\mu^2\}
\leq e^{t\mu^2}\operatorname{Tr}e^{-tA}\leq C_\mu n
\tag{12}
\]

for any one fixed positive \(t\). This uses no estimate on the smallest eigenvalue.

The unnormalized high scalar is kept as

\[
\mathcal P_>:=\bigl(\det{}_\zeta A_>\bigr)^{1/4}
\tag{13}
\]

in absolute value. The exponent \(1/4\) is for the full skew matrix convention: every skew singular pair contributes \(\sigma_j^4\) to \(\det A\) and \(\sigma_j\) to \(|\operatorname{Pf}F|\). Pairing fixed numbers of real fields and chiral sectors must use the already selected matter determinant power, rather than inserting an additional normalization.

In particular, the exact all-NS capped normalization identity is

\[
\widehat{\mathfrak G}_n
=C_0C_{\rm cap}^{n}
\frac{\widehat D_b}{\widehat D_\beta}
\left(\frac{\widehat A}{\widehat D_0}\right)^5
\widehat D_{1/2}^{5},
\tag{13a}
\]

as proved in [the Deligne comparison](string-cap-deligne.md#scalar-identity-and-orientation). In the selected ten-real-fermion, left/right convention, \(\widehat D_{1/2}^{5}\) is the fermion vacuum scalar. It must be kept exactly until it is multiplied by the normalized fermionic insertion minors. Their product is the unnormalized object estimated in (11). Replacing \(\widehat{\mathfrak G}_n\) by its coarse exponential upper bound before this multiplication discards the small-eigenvalue cancellation and does not justify a bound for the normalized minors.

This physical identification uses the all-NS ordinary spin Gaussian on the capped sphere. The mixed scalar determinant-line theorem alone does not replace Ramond spin-field insertions by that untwisted Gaussian. The finite algebraic bounds below apply to any specified skew matrix, but an extension of this physical identification must retain the Ramond insertion and zero-mode data.

For a Laplace-type operator \(A=\nabla^*\nabla+V\) in two dimensions, write its heat expansion as

\[
\operatorname{Tr}e^{-tA}=a_{-1}t^{-1}+a_0+O(nt).
\tag{14}
\]

At the usual Laplace–Beltrami scale,

\[
a_{-1}=\frac{\operatorname{rank}(A)}{4\pi}\operatorname{Area},
\qquad
a_0=\frac1{4\pi}\int\operatorname{tr}\left(\frac{R}{6}-V\right)dA.
\tag{15}
\]

Both are local and \(O(n)\) under uniform geometry. Removing the \(d\) low modes changes the constant coefficient to \(b_0=a_0-d\). One explicit heat prescription is

\[
\log\det{}_\zeta A_>
=\lim_{\epsilon\downarrow0}
\left[-\int_\epsilon^\infty
\operatorname{Tr}e^{-tA_>}\frac{dt}{t}
+\frac{a_{-1}}\epsilon-b_0\log\epsilon\right]
-\gamma_E b_0.
\tag{16}
\]

The last constant fixes the zeta convention. Thus the vacuum ultraviolet subtractions are the area term, the integrated heat constant term, and the specified finite-mode deletion. The high spectral gap \(\mu^2\), the fixed-time heat bound, and the uniform remainder in (14) imply

\[
|\log\det{}_\zeta A_>|\leq C_\mu n,
\qquad \mathcal P_>\leq e^{C_\mu n}.
\tag{17}
\]

This is a high-mode gap introduced by a fixed spectral split; it is not a gap assertion for the physical spin operator.

For nonzero low eigenvalues, zeta factorization gives

\[
\det{}_\zeta A=\det(A_<)\det{}_\zeta A_>.
\tag{18}
\]

The constant term of the low polynomial in (6) is precisely \(\operatorname{Pf}(F_<)\). Consequently (13) multiplied by that constant reproduces the original full vacuum determinant. No small eigenvalue factor is discarded. A fixed scale change \(A\mapsto cA\) multiplies (13) by \(c^{\zeta_{A_>}(0)/4}\); since \(\zeta_{A_>}(0)=a_0-d=O(n)\), this costs only \(e^{O(n)}\).

For a fixed finite set of \(L^2\) spinor test functions, spectral projections converge strongly and their high inverse is bounded by \(\mu^{-1}\). Hence the low polynomial and the finite high source matrix converge. If \(r\), \(d\), and the source budget in (11) are \(O(n)\), its renormalized continuum limit has norm at most \(e^{Cn}\). This uses the heat/zeta prescription (16); an uncalibrated sharp product of eigenvalues is not silently assigned the same finite part.

## Gaussian low-source corollary

The low modes can also be coupled to the bosonic derivative field without assuming a bounded realization of that field. Let \(V_<\) have an orthonormal basis \(v_1,\ldots,v_d\), and let \(\chi_1,\ldots,\chi_r\) be localized smooth gravitino coefficients satisfying the collective pointwise bound

\[
\sum_{\alpha=1}^r|\chi_\alpha(x)|^2\leq C_\chi.
\tag{19}
\]

Bundle contractions and a fixed number of target components can be included in the constant. Define

\[
T:V_<\otimes\mathbb C^r\longrightarrow H_B,
\qquad T((u_\alpha)_\alpha)=\sum_\alpha\chi_\alpha u_\alpha,
\tag{20}
\]

where \(H_B\) is the relevant bosonic \(L^2\) test space. Pointwise Cauchy–Schwarz and integration give

\[
\|T\|^2\leq C_\chi,
\qquad
\|T\|_{\rm HS}^2
=\int\sum_\alpha|\chi_\alpha|^2
\sum_{a=1}^d|v_a|^2\,dA
\leq C_\chi d.
\tag{21}
\]

Let the positive auxiliary bosonic derivative covariance obey \(0\leq E\leq C_B I\). The matrix of low fermion sources is a Gaussian vector \(J\) with covariance

\[
Q=T^*ET,\qquad
\|Q\|\leq C_BC_\chi,
\qquad \operatorname{Tr}Q\leq C_BC_\chi d.
\tag{22}
\]

This remains true at every ultraviolet cutoff. The field itself need not be an \(L^2\)-valued random variable: only its finitely many functionals in the range of \(T\) are used.

Choose a fixed \(0<\varepsilon<1\) so that the Gaussian moment generating function of \(\varepsilon^2\|J\|_{\rm HS}^2\) is finite uniformly under (22). For a real Gaussian vector, for example, it suffices to take \(2\varepsilon^2\|Q\|<1\). Equation (6) gives

\[
\|Z_{F_<,\varepsilon J}\|
\leq(1+\mu^2)^{d/4}
e^{\varepsilon^2\|J\|_{\rm HS}^2/2},
\]

\[
\mathbb E\,e^{\varepsilon^2\|J\|_{\rm HS}^2}
\leq\exp\left(
\frac{\varepsilon^2\operatorname{Tr}Q}
{1-2\varepsilon^2\|Q\|}\right)
\leq e^{Cd}.
\tag{23}
\]

The displayed real-Gaussian estimate follows from its determinant moment generating function; the proper complex Gaussian has the analogous estimate. Restoring the original odd variables costs at most \(\varepsilon^{-r}\), and converting the exterior \(\ell^2\) coefficient norm to the sum of absolute coefficients costs \(2^{r/2}\). Therefore

\[
\boxed{
\mathbb E\sum_I|[\eta_I]Z_{F_<,J}|
\leq e^{C(d+r)}.}
\tag{24}
\]

The same conclusion holds for its squared mean with changed constants. Equations (12) and \(r=O(n)\) make this \(e^{Cn}\). This is a continuum estimate for the low-fermion coupling, uniform in arbitrarily small low eigenvalues and in the bosonic cutoff.

## Even-Grassmann Schur complement

A finite Schur complement can produce more than a linear low source. There is a useful bound directly for the resulting low skew matrix. Let \(\mathcal A(\eta)\) be a \(d\times d\) skew matrix of even Grassmann polynomials, acting by multiplication on \(\Lambda W\). Assume

\[
\|\mathcal A\|_{\mathbb C^d\otimes\Lambda W}\leq C_*.
\tag{25}
\]

Introduce an auxiliary fermion Fock space \(\Lambda\mathbb C^d\) with creation operators \(a_i^\dagger\). The operator

\[
\mathcal B=\tfrac12\sum_{i,j}
a_i^\dagger a_j^\dagger\otimes\mathcal A_{ij}
\]

has norm at most \(dC_*/2\). Indeed, the row and column of creation operators each have norm at most \(\sqrt d\), and \(\mathcal B\) factors through (25). Since even Grassmann multiplication operators commute, the top auxiliary-fermion coefficient of \(e^{\mathcal B}\) is the ordinary Pfaffian \(\operatorname{Pf}\mathcal A\). Projection onto that coefficient has norm one. Hence

\[
\boxed{
\|\operatorname{Pf}\mathcal A\|_{\Lambda W}
\leq e^{dC_*/2}.}
\tag{26}
\]

No invertibility or lower bound for the body matrix of \(\mathcal A\) is assumed. Fixed rescaling and restoration of \(r\) odd variables again costs only \(e^{Cr}\). Thus a uniformly bounded effective high-mode Schur complement would give an exponential low-mode Pfaffian bound when \(d,r=O(n)\). Equation (26) does not establish that high-mode operator bound.

## Low factor of the quadratic matter action

The bound (26) applies directly after integrating the bosonic field in the quadratic RNS matter action with its reduced metric held fixed. Work in the capped metric, with the scalar constant mode removed from the Gaussian integral. The derivative coupling annihilates that constant, so this step neither inverts it nor changes the separately retained scalar zero-mode factor. A nonlinear supermoduli prescription that also changes the even metric is not included implicitly.

Let \(M_\chi\) denote multiplication by the odd coefficient \(\sum_\alpha\eta_\alpha\chi_\alpha(x)\), acting on the tensor product of the relevant \(L^2\) bundle space and \(\Lambda W\). The CAR norm of a linear creation operator gives

\[
\|M_\chi\|^2\leq
\operatorname*{ess\,sup}_x\sum_\alpha|\chi_\alpha(x)|^2
\leq C_\chi.
\tag{26a}
\]

The bilinear derivative covariance \(E=\partial\Delta_0^{-1}\partial^T\) is bounded in the chosen local bundle norms. In the chiral flat model its symbol is of Beurling type, \(k/\overline k\); it is not a positive projection. Its operator bound follows instead from the positive Gaussian factorization through \(B=\partial\Delta_0^{-1/2}\), transpose/conjugation, and the bound on \(BB^\dagger\). Use \(\|E\|\leq C_B\), with a fixed constant in the geometric convention.

After a fixed rescaling \(\eta\mapsto\varepsilon\eta\), boson integration gives a spin quadratic perturbation of the form

\[
C_\chi=\varepsilon^2 M_\chi E M_\chi
+C_{\rm local},
\qquad \|C_\chi\|\leq C\varepsilon^2=:\delta.
\tag{26b}
\]

Here tensor adjoints/transposes are arranged according to the action so that the resulting spin matrix is skew. The local even term \(C_{\rm local}\) includes the quadratic left/right gravitino coupling when present; its norm has the same bound from the pointwise square estimates for the two odd frames. A fixed number of target and chiral components changes only \(C\). All entries of \(C_\chi\) are even Grassmann multiplication operators.

Split the body spin operator at \(\mu\) as in (3). Choose \(\varepsilon\), independently of \(n\) and of the ultraviolet cutoff, so that \(\delta<\mu/2\). The high block has the Neumann-series estimate

\[
\|(F_>+C_{>>})^{-1}\|
\leq\frac1{\mu-\delta}\leq\frac2\mu.
\tag{26c}
\]

The resulting low skew matrix is the actual Schur complement

\[
\mathcal A_{\rm eff}
=F_<+C_{<<}
-C_{<>}(F_>+C_{>>})^{-1}C_{><},
\]

\[
\|\mathcal A_{\rm eff}\|
\leq\mu+\delta+\frac{2\delta^2}{\mu}=:C_{\rm eff}.
\tag{26d}
\]

It follows from (26) and (12) that

\[
\boxed{
\|\operatorname{Pf}\mathcal A_{\rm eff}\|_{\Lambda W}
\leq e^{dC_{\rm eff}/2}\leq e^{Cn}.}
\tag{26e}
\]

Restoring the odd variables and summing absolute coefficients cost at most \(\varepsilon^{-r}2^{r/2}=e^{O(n)}\). The estimate includes every low/high mixing term in the quadratic Schur complement and is uniform in arbitrarily small body eigenvalues. It also holds in the operator limit of the high resolvent, because (26c) is cutoff independent.

At finite cutoff the exact Pfaffian factorization still contains \(\operatorname{Pf}(F_>+C_{>>})\), multiplying (26e). Neither that source-dependent high factor nor its ultraviolet renormalization has been bounded by (26c)–(26e). Operator invertibility alone does not make its Fredholm determinant trace class. The vacuum factor and the bosonic determinant remain the scalars already selected in the preceding normalization work.

## Ultraviolet limit of the actual local source

Smooth gravitini alone do not imply the high-source condition (8) for the local product \(\chi\,\partial X\,\psi\). Multiplication by \(\chi\) against a bosonic field with only a bounded \(L^2\) covariance need not be Hilbert–Schmidt over the infinitely many high spin modes. In the flat two-dimensional model, the expected weighted trace has leading growth proportional to

\[
\int^{\Lambda}\frac{d^2p}{|p|}
\int|\chi(x)|^2dx
\asymp\Lambda\int|\chi(x)|^2dx.
\tag{27}
\]

Thus the high-source estimate in (11) is not uniform for that model merely because \(\chi\) is smooth. Equation (27) diagnoses a failure of this positive-norm majorant; it does not prove a divergence of the correctly defined superstring measure.

The vacuum subtractions (16) are source independent. They neither cancel (27) nor supply the normal-ordering/contact prescription for products of supercurrents. In particular, the source-dependent relative high Pfaffian is a different object from the body zeta Pfaffian (13), and any subtraction for the former needs its own derivation. A bound for that relative high factor, a distributional composite-field construction, or a cancellation preserving the complete ghost and matter structure is additional work. No new source counterterm or critical-partition normalization is asserted here.

The established result includes the actual quadratic-matter low Schur bound (26e), the unnormalized finite spectral estimate (11), its deterministic finite-rank continuum version, and the ultraviolet-uniform low-source corollary (24). They remove small spin eigenvalues from the low-mode estimate while preserving the original determinant scalar. The source-dependent high determinant remains separate; its model analysis is developed in [the diffuse Gaussian calculation](string-diffuse-gaussian.md). These results do not yet supply a full RNS insertion theorem or any finite-coupling SYM continuation claim.
