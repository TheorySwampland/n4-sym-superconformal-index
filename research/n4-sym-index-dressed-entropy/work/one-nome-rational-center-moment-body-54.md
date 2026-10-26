# Exact finite moment body for rational centering

Date: 2026-10-27. Batch 54, baseline `c04434d`. The exploration entry was reread in full. The real Möbius centering constraint has an exact finite positive Toeplitz representation after a positive change of measure. An equivalent bordered Gram matrix uses only the requested original moments, with no reweighting normalization or inverse powers of the center parameter in its entries. Both matrices have size \(J+2\) for \(J\) physical moments, and introduce no centering tail. This gives an exact finite feasible set for future certificates throughout the remaining compact center range. The basic reweight identity was developed jointly with the marked-determinant branch; its separate denominator-cleared support certificate builds on this note.

This is an exact statement about positive probability measures. The actual equal-weight empirical shapes belong to this moment body, but the body also contains measures with arbitrary positive weights. Its exactness does not assert realization by a prescribed particle rank. A finite variational upper bound still needs the established actual coarea/Gaussian comparison before it bounds the physical integral. No new four-charge conclusion is inferred here. New deductions await separate independent review.

## Positive change of measure

For real \(-1<a<1\), put

\[
M_{-a}(v)=\frac{v-a}{1-av},\qquad
d_a(v)=|1-av|^2=1+a^2-a(v+v^{-1}),
\qquad
\eta_a=\frac{1+a^2}{(1-a^2)^2}.
\tag{1}
\]

Let \(\mathcal P_a\) be the positive probability measures \(\nu\) on the unit circle satisfying the complete complex constraint

\[
\int M_{-a}(v)\,d\nu(v)=0.
\tag{2}
\]

This is precisely the transported original first-moment constraint in [the exact hyperbolic transport](one-nome-hyperbolic-covariance-transport-50.md). Since \(d_a>0\), define

\[
\boxed{d\nu(v)=\eta_a d_a(v)\,d\kappa(v).}
\tag{3}
\]

Then (3) is a bijection between \(\mathcal P_a\) and positive probability measures \(\kappa\) with

\[
\boxed{\kappa_1=\int v\,d\kappa(v)=\frac{2a}{1+a^2}\in\mathbb R.}
\tag{4}
\]

To prove both directions, the exact identity

\[
d_a(v)M_{-a}(v)=v+a^2v^{-1}-2a
\tag{5}
\]

turns (2) into

\[
(1+a^2)\operatorname{Re}\kappa_1=2a\kappa_0,
\qquad (1-a^2)\operatorname{Im}\kappa_1=0.
\tag{6}
\]

The normalization of \(\nu\) gives

\[
1=\eta_a\bigl[(1+a^2)\kappa_0-2a\operatorname{Re}\kappa_1\bigr]
=\kappa_0.
\tag{7}
\]

Conversely, (4), \(\kappa_0=1\), and (5) give both \(\nu_0=1\) and (2). No smoothness, density, or non-atomic assumption is used. At \(a=0\), the map is the identity and the constraint is \(\kappa_1=0\). The same proof includes negative \(a\).

For every integer \(k\), with \(\kappa_{-k}=\overline{\kappa_k}\), the physical reference moments are

\[
\boxed{\nu_k=\eta_a\bigl[(1+a^2)\kappa_k-a(\kappa_{k-1}+\kappa_{k+1})\bigr].}
\tag{8}
\]

In particular, every requested moment through order \(J\) depends only on \(\kappa_0,\ldots,\kappa_{J+1}\). The complete rational constraint has become the single exact first moment (4).

For an actual transported rank-\(N\) centered shape \(\nu=N^{-1}\sum_j\delta_{v_j}\), the measure on the other side is explicitly

\[
\kappa=\sum_{j=1}^N\frac{1}{N\eta_a d_a(v_j)}\,\delta_{v_j}.
\tag{9}
\]

Equations (6)–(7) prove that these weights sum to one and satisfy (4). They need not be equal.

## Exact finite projection

For \(J\ge1\), introduce complex variables \(\kappa_2,\ldots,\kappa_{J+1}\), fix \(\kappa_0=1\) and (4), and impose

\[
\boxed{T_{J+1}(\kappa):=(\kappa_{j-i})_{0\le i,j\le J+1}\succeq0.}
\tag{10}
\]

The matrix has size \(J+2\). The image of (10) under (8), for \(1\le k\le J\), is exactly

\[
\left\{(\nu_1,\ldots,\nu_J):\nu\in\mathcal P_a\right\}.
\tag{11}
\]

Necessity follows by integrating the squared modulus of a polynomial against \(\kappa\). For sufficiency, realize a positive matrix (10) as a Gram matrix of vectors \(e_0,\ldots,e_{J+1}\), using the convention that the inner product is linear in its second argument. Toeplitz symmetry makes the map

\[
e_j\longmapsto e_{j+1},\qquad 0\le j\le J,
\tag{12}
\]

an isometry between the spans of its domain and range. It is well defined because equal Gram matrices preserve every zero linear combination. Both subspaces have equal dimension, so this isometry extends to a unitary \(U\) on the finite ambient span. Then \(U^ke_0=e_k\) for \(0\le k\le J+1\), and the spectral measure of \(U\) at \(e_0\) is a positive probability measure with moments \(\kappa_k\). It has at most \(J+2\) atoms. Applying (3) gives a positive probability measure satisfying (2) and all the required physical moments (8).

Thus no omitted higher moment can invalidate the rational centering of a feasible finite vector. The finite statement includes singular Toeplitz matrices and boundary moment vectors. It replaces truncation of the infinite affine vector \((\sqrt{k}(1-a^2)a^{k-1})_{k\ge1}\) when formulating the finite positivity problem; that affine vector remains valid in the exact Gaussian calculation.

## Direct bordered moment matrix

The reweighted variables can be removed without dividing the entries by powers of \(a\). Given the desired physical moments \(\nu_0=1,\nu_1,\ldots,\nu_J\), define

\[
b_0=0,\qquad
\boxed{b_{j+1}=a b_j+\overline{\nu_j}-a\overline{\nu_{j+1}},
\qquad 0\le j<J.}
\tag{13}
\]

Then the same exact moment body (11) is the single linear matrix inequality

\[
\boxed{
\mathcal R_J(a;\nu)=
\begin{pmatrix}
T_J(\nu)&b\\
b^*&1
\end{pmatrix}\succeq0,
\qquad T_J(\nu)=(\nu_{j-i})_{0\le i,j\le J}.
}
\tag{14}
\]

For fixed real \(a\), every matrix entry is affine in the real and imaginary physical moments. No extra optimization variable is required. Necessity follows from the Gram matrix of

\[
1,v,\ldots,v^J,\ M_{-a}(v)
\tag{15}
\]

in \(L^2(\nu)\). The last function has unit modulus on the circle and zero mean. Its mixed moments obey (13), since

\[
v^{-(j+1)}M_{-a}(v)-a v^{-j}M_{-a}(v)
=v^{-j}-a v^{-(j+1)}.
\tag{16}
\]

For sufficiency when \(a\ne0\), realize (14) as the Gram matrix of \(e_0,\ldots,e_J,f\), with \(\langle e_j,f\rangle=b_j\). Define a map on their indicated subspace by

\[
e_j\longmapsto e_{j+1}\quad(0\le j<J),
\qquad
f\longmapsto g:=\frac{f+a e_0-e_1}{a}.
\tag{17}
\]

Toeplitz symmetry preserves inner products among the \(e_j\). Equation (13) gives

\[
\langle e_{j+1},g\rangle=b_j=\langle e_j,f\rangle,
\qquad
\|g\|^2=\frac{2+a^2-2\operatorname{Re}b_1-2a\operatorname{Re}\nu_1}{a^2}=1.
\tag{18}
\]

Thus (17) is a well-defined isometry, including all possible linear dependencies. Extend it to a unitary \(U\) on the finite Gram span. It obeys

\[
(I-aU)f=(U-aI)e_0,
\qquad f=M_{-a}(U)e_0,
\tag{19}
\]

because \(|a|<1\) makes \(I-aU\) invertible. The spectral measure of \(U\) at \(e_0\) has the specified first \(J\) moments. Its rational moment is \(\langle e_0,f\rangle=b_0=0\). This proves sufficiency, again with at most \(J+2\) atoms.

At \(a=0\), (13) gives \(b_1=1\). Positivity of (14) forces \(f=e_1\), because both have norm one and their inner product is one. Hence \(\nu_1=\langle e_0,e_1\rangle=\langle e_0,f\rangle=0\). The positive Toeplitz block then gives an ordinary representing measure with that first moment. Conversely, a measure with \(\nu_1=0\) supplies exactly (14), so the theorem includes this parameter without a singular limit argument.

The entries in (13) can be generated by a short recurrence on \(|a|<1\), even when \(\eta_a\) is large. This does not promise a uniformly conditioned semidefinite problem as \(|a|\to1\); feasible matrices may approach singularity. It does remove the explicit normalization \((1-a^2)^{-2}\) and any inverse powers of \(a\) from the finite feasibility constraint.

At order \(J=1\), the bordered matrix gives the exact first-moment disk directly. Its determinant condition is \(|\nu_1|^2+|1-a\overline{\nu_1}|^2\le1\), equivalently

\[
\boxed{\left|\nu_1-\frac{a}{1+a^2}\right|\le\frac{|a|}{1+a^2}.}
\tag{19a}
\]

This inequality also implies the remaining principal-minor conditions, so the whole disk is feasible. It recovers the sharp first-mode region used in the earlier auxiliary localization. For higher order, (14) retains its correlations with every requested additional moment instead of applying independent modulus bounds.

## Physical analytic tail

Although \(\eta_a\) grows near \(|a|=1\), a uniform physical approximation error is not multiplied by \(\eta_a(1+|a|)^2\). If a real continuous circle function \(F\) and its finite approximation \(F_J\) satisfy \(\|F-F_J\|_\infty\le\varepsilon_J\), then every feasible \(\kappa\) obeys

\[
\begin{aligned}
\left|\int F\,d\nu-\eta_a\int d_aF_J\,d\kappa\right|
&\le\varepsilon_J\eta_a\int d_a\,d\kappa\\
&=\varepsilon_J.
\end{aligned}
\tag{20}
\]

The same fact applies to a continuous pair kernel: its uniform remainder costs at most its supremum error because \(\nu\otimes\nu\) has mass one. Exact normalization therefore retains the existing complete physical tail bounds. It is unnecessary to estimate the weight and the measure separately.

For example, write a real physical functional with its original logarithmic energy as

\[
\mathcal E(\nu)=\Phi(\nu)-\sum_{k\ge1}\frac{|\nu_k|^2}{k},
\tag{21}
\]

where \(\Phi\) is the scalar, full analytic linear source, and full analytic pair interaction. Uniform nesting makes these analytic terms continuous in the weak topology. If \(\Phi_J\), depending only on the first \(J\) moments, has a proved uniform error \(\varepsilon_J\to0\), the exact finite problem

\[
U_J(a)=\max_{\text{(4), (10)}}
\left\{\Phi_J(\nu_1,\ldots,\nu_J)
-\sum_{k=1}^J\frac{|\nu_k|^2}{k}\right\}+\varepsilon_J
\tag{22}
\]

is a valid upper bound for \(\sup_{\nu\in\mathcal P_a}\mathcal E(\nu)\). Equivalently, maximize the same physical objective directly under (14); the finite feasible sets are identical. A stable fixed-auxiliary interaction has a strictly concave quadratic objective in the physical moment variables; the linear map (8) preserves concavity in the reweighted variables. The unrestricted physical interaction need not be concave, so positivity alone is not a claim that its optimization is a convex problem.

## Convergence on compact parameter range

For fixed \(a\), the upper bounds (22) converge to the full supremum. One proof uses the continuous functionals

\[
\mathcal E_J(\nu)=\Phi(\nu)-\sum_{k=1}^J\frac{|\nu_k|^2}{k}.
\tag{23}
\]

They decrease on the compact space \(\mathcal P_a\). Choose maximizing measures along a subsequence and pass to a weak limit \(\nu_*\). For each fixed \(K\), continuity gives

\[
\limsup_{J\to\infty}\sup_{\nu\in\mathcal P_a}\mathcal E_J(\nu)
\le\mathcal E_K(\nu_*).
\tag{24}
\]

Taking the infimum over \(K\) yields \(\mathcal E(\nu_*)\), while the opposite inequality follows by evaluation at any fixed feasible measure. The error in (22) changes this comparison by at most \(2\varepsilon_J\). Measures of infinite logarithmic energy receive value \(-\infty\) in (21), as required; the finite atomic representation used to prove (11) is not substituted into (21).

The same argument applies jointly to any compact interval \(a\in A\Subset(-1,1)\), and to compact physical or auxiliary parameter sets with uniformly analytic sources. Indeed the set of pairs \((a,\nu)\) satisfying (2) is closed and compact, because \(M_{-a}\) is jointly continuous there. Consequently a uniform strict negative margin for the full variational problem is detected by some finite order in (22). This supplies completeness of the finite formulation on the remaining compact center range; it supplies neither an already evaluated negative margin nor an actual finite-rank integral estimate on that range.

The [separate denominator-cleared dual construction](one-nome-bernstein-center-support-certificate-54.md) converts finite circle support bounds into explicit polynomial certificates over an entire \(a\)-interval. Together the statements retain the actual centering geometry while making future parameter certificates finite. The unresolved work is to produce such witnesses with negative rates at the remaining physical centers and then apply the full centered coarea comparison.
