# A conditioned finite center-support interface

Date: 2026-10-27. Batch 55, baseline `ba62baa`. The exploration entry was reread in full. The exact rational-center moment body has two finite Gram representations. Their congruence explains why the bordered matrix can become nearly singular even at a fixed center parameter, while the positively reweighted Toeplitz formulation has an explicit strict feasible point whose matrix margin is independent of moment order.

For the stable fixed-auxiliary quadratic problem, its finite optimizer and Toeplitz dual produce a complete circle-support proposal. An explicit conversion restores the physical centering multiplier, including its first harmonic. A proved full residual tail then turns a verified finite proposal into an upper bound for the actual centered coarea integral. The reference trial may include mode one. This note supplies the analytic interface; numerical solver output alone is not a support certificate or a new negative physical interval. New deductions await separate independent review.

## Exact finite formulation

Use the [rational-center moment theorem](one-nome-rational-center-moment-body-54.md). For real \(|a|<1\), set

\[
d_a(v)=|1-av|^2,\qquad
\eta_a=\frac{1+a^2}{(1-a^2)^2},\qquad
h_a=\frac{2a}{1+a^2},\qquad |v|=1.
\tag{1}
\]

Positive probability measures with \(\int M_{-a}(v)\,d\nu(v)=0\) are exactly

\[
d\nu=\eta_a d_a\,d\kappa,
\qquad \kappa_0=1,\quad \kappa_1=h_a,
\qquad
\nu_k=\eta_a[(1+a^2)\kappa_k-a(\kappa_{k-1}+\kappa_{k+1})].
\tag{2}
\]

Their first \(J\) physical moments are represented exactly by

\[
T_{J+1}(\kappa)=(\kappa_{j-i})_{0\le i,j\le J+1}\succeq0,
\quad \kappa_0=1,\quad\kappa_1=h_a,
\qquad J\ge1.
\tag{3}
\]

The matrix has size \(J+2\). It represents arbitrary positive probability measures and contains all actual empirical shapes; no equality with a fixed-rank equal-weight empirical set is needed for the upper estimate.

## Congruence and conditioning

The direct bordered formulation instead uses

\[
b_0=0,\qquad b_{j+1}=a b_j+\overline{\nu_j}-a\overline{\nu_{j+1}},
\qquad
\mathcal R_J(a;\nu)=
\begin{pmatrix}T_J(\nu)&b\\b^*&1\end{pmatrix}.
\tag{4}
\]

Let \(B_a\) have as its columns the coefficients, in the basis \(1,v,\ldots,v^{J+1}\), of the polynomials

\[
(1-av),\ v(1-av),\ldots,v^J(1-av),\ v-a.
\tag{5}
\]

The exact matrix identity is

\[
\boxed{\mathcal R_J(a;\nu)=\eta_a B_a^*T_{J+1}(\kappa)B_a.}
\tag{6}
\]

Indeed (4) is the Gram matrix of \(1,v,\ldots,v^J,M_{-a}(v)\) against \(\nu\). Multiplying these functions by \(1-av\) and using (2) gives (5)–(6). Expansion along the last row, starting with \(J=0\), also gives

\[
\det B_a=a^J(1-a^2).
\tag{7}
\]

For \(a\ne0\), the two finite positive semidefinite constraints are therefore related by an invertible congruence. At \(a=0\), the direct Gram matrix has a duplicated function; its exact feasibility statement remains valid as proved in the earlier note, but strict positive definiteness is unavailable there.

There is also a quantitative reason to prefer (3) at growing order. The polynomial

\[
L_J(v)=-a+(1-a^2)\sum_{k=1}^J a^{k-1}v^k
\]

satisfies

\[
M_{-a}(v)-L_J(v)
=\frac{(1-a^2)a^Jv^{J+1}}{1-av}.
\tag{8}
\]

Its coefficient vector, together with coefficient one on the last Gram function, has Euclidean norm at least one. Thus every feasible physical measure gives

\[
\boxed{\lambda_{\min}(\mathcal R_J(a;\nu))
\le(1+|a|)^2|a|^{2J}.}
\tag{9}
\]

The entries of the direct recurrence can be evaluated accurately while the resulting semidefinite constraint is still nearly singular. Equation (9) is a conditioning limitation, not a loss of exactness of the moment body.

## A uniform strict feasible point

For (3), choose the Poisson moments

\[
\kappa_k^{\rm s}=h_a^k\qquad(k\ge0).
\tag{10}
\]

Their probability density is \((1-h_a^2)/|1-h_av|^2\) relative to normalized circle measure. It lies between \(m_a\) and \(m_a^{-1}\), where

\[
\boxed{m_a=\frac{1-|h_a|}{1+|h_a|}
=\left(\frac{1-|a|}{1+|a|}\right)^2>0.}
\tag{11}
\]

Integrating the squared modulus of a polynomial proves, for every \(J\),

\[
\boxed{m_a I\preceq T_{J+1}(\kappa^{\rm s})\preceq m_a^{-1}I.}
\tag{12}
\]

Thus every compact real parameter interval \(|a|\le A<1\) has a common explicit strict feasibility margin, independent of \(J\). The scalar \(\eta_a\) in the moment map remains finite on that interval. It need not be bounded separately when estimating a physical analytic tail: \(\eta_a\int d_a\,d\kappa=1\) keeps a uniform value error equal to its original physical error.

## Finite stable quadratic problem

At a fixed physical reference and auxiliary vertex, let \(\sigma\) be real, \(A_J\succeq\beta I\) with \(\beta>0\), and \(b_J\in\mathbb C^J\). Write \(z_k=\nu_k/\sqrt{k}\) and maximize

\[
F_J(z)=\sigma+2\operatorname{Re}(b_J^*z)-z^*A_Jz
\tag{13}
\]

over (2)–(3). This is a finite concave quadratic optimization with an exact positive moment constraint. Its feasible moment set is compact and nonempty, so an optimizer \(w\) exists. The map from reweighted moments need not be injective at \(a=0\); uniqueness of the reweighted optimizer is not required.

Define the real trigonometric polynomial

\[
g_w(v)=2\operatorname{Re}\sum_{k=1}^J
\frac{\overline{(b_J-A_Jw)_k}}{\sqrt{k}}v^k,
\qquad C_w=\sigma+w^*A_Jw.
\tag{14}
\]

Completion of the square gives, for every feasible \(z\),

\[
F_J(z)=C_w+\int g_w\,d\nu-(z-w)^*A_J(z-w).
\tag{15}
\]

The first-order optimality condition on the convex feasible set shows that the same \(w\) maximizes the linear functional \(\int g_w\,d\nu\). Consequently its optimum \(T\) satisfies \(F_J(w)=C_w+T\).

The strict feasible point (12) gives finite semidefinite dual attainment for this linear problem. Equivalently, the supporting-hyperplane argument for the positive semidefinite cone supplies a real \(\lambda_0\), a complex \(\lambda_1\), and a Hermitian \(G\succeq0\) such that

\[
\begin{aligned}
q(v)&=\lambda_0+2\operatorname{Re}(\overline{\lambda_1}v)
-\eta_a d_a(v)g_w(v)\\
&=v_{J+1}(v)^*Gv_{J+1}(v),\qquad
v_{J+1}(v)=(1,v,\ldots,v^{J+1})^{\mathsf T},\\
T&=\lambda_0+2h_a\operatorname{Re}\lambda_1.
\end{aligned}
\tag{16}
\]

In a proposed certificate, (16) consists of exact finite coefficient identities and a matrix inequality. An approximate optimizer only proposes its numbers; outward coefficient and positivity bounds are still needed before it proves a rate.

## Recover the complete centering multiplier

The dual (16) is equivalent to the original physical support form. Put

\[
\boxed{
\gamma=
\frac{aT+\operatorname{Re}\lambda_1/\eta_a}{1+a^2}
+i\frac{\operatorname{Im}\lambda_1}{\eta_a(1-a^2)}.
}
\tag{17}
\]

Using \(d_aM_{-a}=v+a^2v^{-1}-2a\), direct comparison of its constant and first coefficients gives

\[
q(v)=\eta_a d_a(v)
\left[T-g_w(v)+2\operatorname{Re}(\bar\gamma M_{-a}(v))\right].
\tag{18}
\]

Since \(d_a>0\), (16) implies the complete circle inequality

\[
\boxed{g_w(v)-2\operatorname{Re}(\bar\gamma M_{-a}(v))\le T,
\qquad |v|=1.}
\tag{19}
\]

All first-mode contributions in (14) and (17) are retained. No first harmonic is removed on the assumption that the reference first moment vanishes. The centering condition at a nonzero real transport parameter is rational, not \(\nu_1=0\).

## Bounds on a finite dual and strict padding

Let \(H_J=\sum_{k=1}^J1/k\), \(B_J=\sum_{k=1}^J|(b_J)_k|/\sqrt{k}\), and \(K_J=\|A_J\|\). All feasible physical moments obey \(\|z\|^2\le H_J\). Comparing the optimizer with the Slater point gives the quantitative dual estimate

\[
\boxed{\operatorname{Tr}G\le\frac{4B_J+K_JH_J}{m_a}.}
\tag{20}
\]

For completeness, integrating (16) at the Slater measure gives \(\int q\,d\kappa^{\rm s}=T-\int g_w\,d\nu^{\rm s}\). The Gram convention makes this the trace of \(G\) against the transpose of its positive Toeplitz matrix; (12) bounds it below by \(m_a\operatorname{Tr}G\). Equation (15) bounds it above by \(F_J(w)-F_J(z^{\rm s})\). Finally, \(F_J(w)\le\sigma+2B_J\) and \(F_J(z^{\rm s})\ge\sigma-2B_J-K_JH_J\), proving (20).

For analytic source data and a bounded complete stable operator on a compact parameter set, \(B_J\) and \(K_J\) are uniformly bounded. The right side of (20) then grows only logarithmically in \(J\). Each Fourier coefficient of \(v_{J+1}^*Gv_{J+1}\) has modulus at most \(\operatorname{Tr}G\), by the positive-matrix Cauchy inequality along a diagonal. Thus the finite dual does not require exponentially large Gram coefficients on a fixed compact center set.

For any \(\delta>0\), replace

\[
G\longmapsto G+\frac{\delta}{J+2}I,
\qquad \lambda_0\longmapsto\lambda_0+\delta.
\tag{21}
\]

This preserves the coefficient identity, raises the rate \(T\) by exactly \(\delta\), and gives a positive matrix margin \(\delta/(J+2)\). Recompute \(\gamma\) from (17) after this change. Likewise, a proved total Fourier coefficient discrepancy at most \(\epsilon\) can be absorbed by increasing \(\lambda_0\) by \(\epsilon\) before that conversion. These corrections distinguish a verified finite certificate from a numerical solver status.

## Actual coarea comparison with mode one retained

For the preferred pure-imaginary reference \(d=it\), use the complete rank-one split

\[
A=I-H(d)+6uu^*\succeq\beta I,
\qquad b=\tau(d)+\sqrt6\,\zeta u,
\qquad \sigma=\operatorname{Re}S(d)-|\zeta|^2.
\tag{22}
\]

Both \(b\) and \(A\) include all modes starting at one. The full physical gap is a separate input; it is not inferred from a finite principal matrix. Set \(A_J=P_JAP_J\), \(b_J=P_Jb\), and extend a finite proposal \(w\) by zero beyond \(J\). Its quadratic value is exactly \(w^*Aw=w^*A_Jw\).

Let

\[
g_w^{\rm full}(v)=2\operatorname{Re}h_{b-Aw}(v),
\qquad
\sup_{|v|=1}|g_w^{\rm full}(v)-g_w(v)|\le E_w,
\tag{23}
\]

where \(E_w\) retains the complete source tail and every output row of \(Aw\), as well as any certified finite input errors. Equations (19) and (23) give a full support rate at most \(\sigma+w^*Aw+T+E_w\).

The actual [fixed-reference coarea inequality](one-nome-fixed-height-positive-moment-transfer-53.md), with its trial source equal to \(Aw\), has the additional nonpositive correction

\[
-\frac{|a-v_a^*w|^2}{v_a^*A^{-1}v_a},
\qquad
(v_a)_k=\sqrt{k}(1-a^2)a^{k-1}.
\tag{24}
\]

It is legitimate to discard this correction. No condition \(w_1=0\), nor exact feasibility of the finite vector as an infinite Dirichlet-energy vector, is required for this trial. The pointwise support certificate is what controls every actual centered empirical shape.

Consequently a verified finite dual, complete bound (23), and full gap (22) imply the actual fixed-auxiliary estimate

\[
\boxed{\mathcal J_{N,\zeta}(c)
\le C N^4\exp\!\left[N^2\{\sigma+w^*Aw+T+E_w\}\right],
\qquad N\ge3.}
\tag{25}
\]

The constant is uniform on compact physical/center parameter sets and finite or uniformly analytic trial families. It retains the original trace constraint, actual trace-class determinant, coarea measure, physical scalar, and both centered moment components. The established positive auxiliary localization and cell integration can then be applied without changing the source or original physical integral.

The same interface works in another fixed physical frame, with its exactly transported scalar, source, and operator. The pure-imaginary frame has \(B=0\) in the earlier auxiliary notation and avoids the separately large affine terms of a reference near radius one. Equation (25) establishes no negative interval until its finite dual and complete residual are actually certified there. It supplies the missing practical connection between the exact finite moment body, a conditioned optimization, and the actual finite-rank upper comparison.

## Uniform energy of an optimized trial

The Slater point has particularly simple physical moments. Substituting \(\kappa_k^{\rm s}=h_a^k\) in (2) gives

\[
\nu_k^{\rm s}=\frac{h_a^k}{2}\quad(k\ge1),
\qquad
\|z^{\rm s}\|^2=E_a:=-\frac14\log(1-h_a^2).
\tag{26}
\]

Equivalently, its physical probability density is the average of the uniform density and the Poisson density with parameter \(h_a\). In particular, it has finite Dirichlet energy uniformly on every compact center interval.

Suppose the complete gap is \(A\succeq\beta I\), put \(K=\|A\|\), and assume \(b\in\ell^2\) and \(B=\sum_{k\ge1}|b_k|/\sqrt{k}<\infty\). Comparing any finite optimizer \(w^{(J)}\) with (26) gives

\[
\boxed{\|w^{(J)}\|^2\le
M^2:=\frac{4B+K E_a}{\beta},\qquad J\ge1.}
\tag{27}
\]

Indeed the Slater objective is at least \(\sigma-2B-K E_a\), whereas the objective at the optimizer is at most \(\sigma+2B-\beta\|w^{(J)}\|^2\). This estimate is independent of moment order. A larger certified moment body therefore does not force a growing trial-energy prefactor on a compact parameter set.

Write \(Q=I-A=H(d)-6uu^*\). Since the complete physical operator is trace class, \(Q\) is compact. Let \(\mathcal F_a\) be the positive probability measures satisfying the rational centering constraint and having finite energy \(z=(\nu_k/\sqrt{k})_{k\ge1}\in\ell^2\). The full stable objective is

\[
F(\nu)=\sigma+2\operatorname{Re}(b^*z)-\|z\|^2+z^*Qz.
\tag{28}
\]

The exact finite optima converge to its attained supremum:

\[
\boxed{\lim_{J\to\infty}\max F_J
=\max_{\nu\in\mathcal F_a}F(\nu).}
\tag{29}
\]

Here the finite maximization uses the exact moment body (2)–(3), not a finite set of circle nodes. To prove the upper bound, choose a representing probability measure for each finite optimizer. Weak compactness of probability measures gives a convergent subsequence; (27) gives weak compactness of their zero-extended trial vectors in \(\ell^2\). The two limits have the same moments and obey the rational centering condition. The source term converges, compactness of \(Q\) gives convergence of its quadratic term, and weak lower semicontinuity of the norm gives the required upper bound. Conversely, every finite-energy feasible measure supplies feasible first moments for every finite problem, and its truncated objectives converge to (28). This proves the lower bound. The same compactness argument proves attainment of the full supremum. Strict positivity of \(A\) makes the maximizing moment vector unique; convergence of the objective and the compact quadratic term then upgrades convergence of the optimized trial vectors to strong \(\ell^2\) convergence.

For an actual certificate, convergence of objectives must still be accompanied by a complete circle residual. One explicit sufficient condition is

\[
\sum_{k\ge1}\frac{\|e_k^*Q\|_{\ell^2}}{\sqrt{k}}<\infty.
\tag{30}
\]

Under this condition, every optimized finite trial satisfies

\[
E_{w^{(J)}}\le
2\sum_{k>J}\frac{|b_k|}{\sqrt{k}}
+2M\sum_{k>J}\frac{\|e_k^*Q\|_{\ell^2}}{\sqrt{k}}
\longrightarrow0.
\tag{31}
\]

This follows directly from \((b-Aw^{(J)})_k=b_k+(Qw^{(J)})_k\) for \(k>J\). A proved analytic output-tail estimate for the optimized family may replace (30). In particular, the [imaginary-reference output formulas](one-nome-imaginary-reference-data-55.md) retain the complete nonvector output with its \(\|w\|\) factor, now bounded by (27), and the complete nested-factor output using \(\sqrt{k}|w_k|=|\nu_k|\le1\). A protected coefficient circle gives a decaying tail without extending the divergent quadratic \(p\)-mode series.

Equations (25), (29), and (31) explain the precise completeness claim. At a fixed physical and auxiliary parameter, a strictly negative full constrained stable optimum is eventually detected by an exact finite dual with its complete residual. The strict padding in (21) can be chosen smaller than the negative margin, after which finite arithmetic and parameter neighborhoods may be verified. On a compact parameter set, a uniformly negative full optimum, common gap, and uniform complete residual bounds give a finite collection of such neighborhoods. This is a conditional existence statement for actual certificates; it does not evaluate the constrained optimum or replace the interval and auxiliary-cell computations needed for the present physical middle interval.
