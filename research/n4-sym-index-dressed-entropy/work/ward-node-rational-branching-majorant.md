# Rational branching majorant and its loss

The finite-rank diagonal multiplicity in the enlarged Littlewood source has a known upper bound by stable Littlewood–Richardson contractions. Applying it converts the source branching sum into paired coproduct blocks of two explicit skew Schur functions. This is a concrete operator reduction, but its intermediate degree is the total size of the removed rim strips, which need not be bounded by source degree. Moreover, the upper bound introduces spurious unmarked higher-homology terms. It therefore does not yet prove a universal exponential source estimate. The deductions below have not received independent review.

## Finite-rank inequality

For partitions \(\eta,\zeta\) of length at most \(N\), and an admissible rational label \((\kappa,\xi)\), let

\[
d_N(\eta,\zeta;[\kappa,\xi])
=\dim\operatorname{Hom}_{GL_N}
\left(S_{[\kappa,\xi]}(V),S_\eta(V)\otimes S_\zeta(V)^*\right).
\tag{1}
\]

The all-rank inequality

\[
\boxed{\quad
d_N(\eta,\zeta;[\kappa,\xi])
\le
\sum_\gamma c_{\kappa,\gamma}^{\eta}
c_{\xi,\gamma}^{\zeta}
\quad}
\tag{2}
\]

is [Lemma 2.12 of *Traceless projection of mixed tensor products, and walled Brauer algebras*](https://arxiv.org/html/2511.00303#S2.SS3). It follows from comparing the simple multiplicity module with its walled Brauer cell module; restriction to the semisimple permutation subgroup preserves the inequality. Formula (2) is generally strict outside the stable range. If one endpoint is empty, the same inequality follows immediately from the polynomial or dual-polynomial decomposition.

## Source contraction

Fix a nonacyclic pair of enlarged endpoint partitions \((\lambda,\mu)\), and write

\[
\tau_N(\lambda,\mu)=(\kappa,\xi),\qquad
s=|\lambda|-|\kappa|=|\mu|-|\xi|.
\tag{3}
\]

Here \(s\) is the common total number of boxes removed by the modification rule. Both \(\kappa\subseteq\lambda\) and \(\xi\subseteq\mu\). Define the nonnegative source matrix for this endpoint pair, before its parameter monomial, by

\[
(B_{\lambda,\mu;r})_{\alpha\beta}
=
\sum_{\substack{|\eta|=|\lambda|-r\\|\zeta|=|\mu|-r}}
c_{\eta,\alpha}^{\lambda}
c_{\zeta,\beta}^{\mu}
d_N(\eta,\zeta;[\kappa,\xi]).
\tag{4}
\]

The sum retains the finite-rank restrictions on \(\eta,\zeta\). Applying (2) and then dropping these restrictions gives

\[
\begin{aligned}
(B_{\lambda,\mu;r})_{\alpha\beta}
&\le
\sum_{\eta,\zeta,\gamma}
c_{\eta,\alpha}^{\lambda}c_{\zeta,\beta}^{\mu}
c_{\kappa,\gamma}^{\eta}c_{\xi,\gamma}^{\zeta}\\
&=
\sum_{\gamma\vdash s-r}
c_{\kappa,\gamma,\alpha}^{\lambda}
c_{\xi,\gamma,\beta}^{\mu}.
\end{aligned}
\tag{5}
\]

The last equality is associativity of Schur multiplication. In particular, (5) vanishes if \(r>s\), so the actual matrix (4) also vanishes in that case.

For a skew diagram \(\lambda/\kappa\) of size \(s\), let

\[
\left(K_{\lambda/\kappa}^{(r)}\right)_{\gamma\alpha}
=\left\langle s_{\lambda/\kappa},s_\gamma s_\alpha\right\rangle
=c_{\kappa,\gamma,\alpha}^{\lambda},
\quad
\gamma\vdash s-r,\ \alpha\vdash r.
\tag{6}
\]

Then the operator reduction is the entrywise inequality

\[
\boxed{\qquad
B_{\lambda,\mu;r}
\le
\left(K_{\lambda/\kappa}^{(r)}\right)^{\mathsf T}
K_{\mu/\xi}^{(r)}.
\qquad}
\tag{7}
\]

The parameter weight multiplying (4) is exactly

\[
q^{|\lambda|-r}u^{|\mu|-r}
=q^{|\kappa|}u^{|\xi|}(qu)^{s-r}.
\tag{8}
\]

Thus the full enlarged-source estimate can be studied through weighted sums of paired skew coproduct blocks, provided the losses in (2) and (5) are controlled.

## Generic norm

Give every homogeneous symmetric-function space its Hall norm. The coefficient vector of

\[
\Delta_{s-r,r}s_{\lambda/\kappa}
\in\Lambda_{s-r}\otimes\Lambda_r
\tag{9}
\]

is the matrix (6), viewed as a vector. Consequently

\[
\begin{aligned}
\|K_{\lambda/\kappa}^{(r)}\|_{\mathrm{op}}
&\le
\|K_{\lambda/\kappa}^{(r)}\|_{\mathrm{HS}}\\
&=
\|\Delta_{s-r,r}s_{\lambda/\kappa}\|\\
&\le
\binom{s}{r}^{1/2}\|s_{\lambda/\kappa}\|.
\end{aligned}
\tag{10}
\]

The last step uses the exact Hall multiplication norm from [the enlarged-source note](ward-node-enlarged-littlewood-source.md). Hence

\[
\|B_{\lambda,\mu;r}\|_{\mathrm{op}}
\le
\binom{s}{r}
\|s_{\lambda/\kappa}\|\,\|s_{\mu/\xi}\|.
\tag{11}
\]

This generic estimate depends on \(s\), rather than only on \(r\), and is too weak to supply the desired source bound without additional structure.

## Fixed-shape obstruction

For every \(N\ge2\), take

\[
\lambda=\mu=(1^N).
\tag{12}
\]

There is one successful removal: a column of length \(N-1\) on each side. Thus

\[
\kappa=\xi=(1),\qquad s=N-1,\qquad i_N(\lambda,\mu)=1.
\tag{13}
\]

The crossing diagram is the same one-box diagram for all \(N\).

At \(r=0\), the actual multiplicity is

\[
d_N((1^N),(1^N);[(1),(1)])=0,
\tag{14}
\]

since the endpoint tensor product is \(\det(V)\otimes\det(V)^*=\mathbf1\), while the middle representation is the nontrivial adjoint representation. The stable upper bound (2), however, equals one:

\[
c_{(1),(1^{N-1})}^{(1^N)}
c_{(1),(1^{N-1})}^{(1^N)}=1.
\tag{15}
\]

Thus the upper bound introduces a false vacuum contribution \((qu)^N\) already in a single fixed crossing pattern.

At \(r=1\), the actual term does survive. Taking

\[
\eta=\zeta=(1^{N-1}),\qquad \alpha=\beta=(1)
\tag{16}
\]

gives both source Littlewood–Richardson coefficients equal to one, and

\[
d_N((1^{N-1}),(1^{N-1});[(1),(1)])=1.
\tag{17}
\]

Indeed, \(\Lambda^{N-1}V\) is a determinant twist of \(V^*\), so its endomorphism representation contains the adjoint once. The source term has weight \((qu)^{N-1}\). In (7), its intermediate partition is

\[
\gamma=(1^{N-2}).
\tag{18}
\]

The intermediate degree therefore diverges with \(N\) at the fixed values \(r=1\) and \(i=1\). The exact coproduct block in this example has norm one, so it is not a counterexample to the desired analytic estimate. It shows why replacing the actual skew operators by a bound depending only on their total degree loses the needed structure.

## Remaining issue

Formula (7) supplies an explicit factorization through Littlewood–Richardson coproduct operators. It does not reduce the total intermediate degree to \(O(r)\), and (14)–(15) show that it does not preserve finite-rank vacuum cancellations. A successful application must control the weighted sum of the actual skew operators, or retain additional finite-rank exclusion data. Neither a universal source base nor a background of size \(\exp(o(N^2))\) follows from this majorant alone.
