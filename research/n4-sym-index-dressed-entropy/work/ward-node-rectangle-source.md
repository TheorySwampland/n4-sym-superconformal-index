# Rectangle block of the original node source

The complete original-node source has a universal-base bound on the block where both source partitions contain the native-rank square. Supersymmetric Schur factorization cancels both rational bath denominators before estimation. The remaining exterior bath is multiplication by a finite-dimensional unitary character. Grouping that character before bounding gives coefficient-majorant operator norm at most \(2^r\), with no rank-dependent prefactor. This is a block estimate, not an estimate for the complete source matrix: the mixed and thin blocks remain uncontrolled here. The derivation below has not received independent review.

## Source and projection

Use the original source and the coefficient-majorant norm of [the enlarged Littlewood source note](ward-node-enlarged-littlewood-source.md):

\[
P_N(F,G;q,u)
=\mathbb E_{U(N)}
\operatorname{Exp}[(q+u-qu)ZZ^{-1}]
\operatorname{Exp}[(1-u)FZ]
\operatorname{Exp}[(1-q)GZ^{-1}]
=\sum_{r\ge0}\sum_{\alpha,\beta\vdash r}
(P_{N,r})_{\alpha\beta}s_\alpha(F)s_\beta(G).
\tag{1}
\]

Here \(Z=z_1+\cdots+z_N\), and the expectation uses normalized unitary Haar measure. Thus

\[
(P_{N,r})_{\alpha\beta}
=\mathbb E_{U(N)}
\left[
\prod_{i,j=1}^{N}
\frac{1-quz_i/z_j}{(1-qz_i/z_j)(1-uz_i/z_j)}
s_\alpha[(1-u)Z]s_\beta[(1-q)Z^{-1}]
\right].
\tag{2}
\]

All diagonal factors \(i=j\) are included. Formula (2) is first valid for \(|q|,|u|<1\), and the cancellations below give polynomial identities for the selected block.

Put

\[
\mathcal H_{N,r}=\{\alpha\vdash r:\alpha_{N+1}\le N\},
\qquad
\mathcal R_{N,r}
=\{\alpha\in\mathcal H_{N,r}:\alpha_N\ge N\}.
\tag{3}
\]

Supersymmetric Schur vanishing gives \(s_\alpha[Z-uZ]=0\) outside \(\mathcal H_{N,r}\). Hence \(P_{N,r}\) has zero rows and columns outside this hook. Let \(E_{N,r}\) be the orthogonal coordinate projection onto \(\mathcal R_{N,r}\) in the Schur coefficient space. This projection is zero when \(r<N^2\).

For a matrix-valued series \(B(q,u)\), write

\[
\overline B(Q,U)_{\alpha\beta}
=\sum_{a,b\ge0}|[q^au^b]B_{\alpha\beta}|Q^aU^b.
\tag{4}
\]

The result is

\[
\boxed{
\left\|
E_{N,r}\overline P_{N,r}(Q,U)E_{N,r}
\right\|_{\mathrm{op}}
\le
[(1+Q^2)(1+U^2)]^{(r-N^2)/2}
(1+QU)^{N^2}
\le2^r,
\qquad 0\le Q,U\le1.
}
\tag{5}
\]

The middle expression is asserted for \(r\ge N^2\); below this degree the block is zero. In particular, the claimed bound applies to every strict complex parameter Wiener norm. The endpoint radii in (5) are permitted because this block is polynomial.

## Exact denominator cancellation

For \(r\ge N^2\), write \(s=r-N^2\). Every \(\alpha\in\mathcal R_{N,r}\) has a unique description

\[
\alpha=(N+\mu_1,\ldots,N+\mu_N,\nu'_1,\nu'_2,\ldots),
\qquad
\ell(\mu),\ell(\nu)\le N,
\qquad |\mu|+|\nu|=s.
\tag{6}
\]

The Berele–Regev factorization gives

\[
\begin{aligned}
s_\alpha[Z-uZ]
&=(-u)^{|\nu|}s_\mu(Z)s_\nu(Z)
\prod_{i,j=1}^{N}(z_i-uz_j)\\
&=(-u)^{|\nu|}\det(Z)^N
s_\mu(Z)s_\nu(Z)
\prod_{i,j=1}^{N}(1-uz_j/z_i).
\end{aligned}
\tag{7}
\]

Here \(\det(Z)=\prod_i z_i\). The convention \(s_\alpha[X-Y]\) corresponds to the hook Schur convention \(s_\alpha(x/y)\) with the ordinary letters \(y_j=-u z_j\). A primary proof of this factorization, including the rectangle hypothesis, is [Goulden and Greene, Theorem 4.2](https://uwaterloo.ca/math/sites/default/files/uploads/documents/greegjalg1994.pdf).

Write the analogous decomposition of \(\beta\) as \((\sigma,\tau)\). Applying (7) to \(Z^{-1}\) and \(q\) cancels the determinant powers and both bath denominators in (2). The exact remaining expression is

\[
\boxed{
(P_{N,r})_{\alpha\beta}
=(-u)^{|\nu|}(-q)^{|\tau|}
\mathbb E_{U(N)}
\left[
\prod_{i,j=1}^{N}(1-quz_i/z_j)
s_\mu(Z)s_\nu(Z)
s_\sigma(Z^{-1})s_\tau(Z^{-1})
\right].
}
\tag{8}
\]

The cancellation includes the factors \(1-u\) and \(1-q\) on the diagonal, so no scalar bath prefactor remains. In particular, every entry of this block is polynomial in \(q,u\).

## Operator factorization

All operators in this section use the ordinary Hall scalar product, with the Schur basis orthonormal. Let \(\Pi_N\) be projection onto Schur functions of length at most \(N\), in whichever homogeneous degree is indicated. Haar orthogonality says that the integral of \(f(Z)g(Z^{-1})\), for homogeneous \(f,g\) of the same degree, is the bilinear pairing of their Schur coefficient vectors through \(\Pi_N\).

For a partition \(\kappa\), let \(M_\kappa\) denote multiplication by \(s_\kappa\). The finite exterior Cauchy identity is

\[
\prod_{i,j=1}^{N}(1-az_i/z_j)
=\sum_{\kappa\subseteq(N^N)}
(-a)^{|\kappa|}s_\kappa(Z)s_{\kappa'}(Z^{-1}).
\tag{9}
\]

Define an operator on \(\Lambda_s\) by

\[
T_{N,s}(a)
=\sum_{\kappa\subseteq(N^N)}
(-a)^{|\kappa|}
M_\kappa^*\Pi_NM_{\kappa'}.
\tag{10}
\]

The projection inside the \(\kappa\) summand acts in degree \(s+|\kappa|\). The star is the ordinary Hall adjoint; all Schur matrices here have real integer entries, so it is also their matrix transpose.

Let \(\mathcal D_{N,s}\) have orthonormal basis indexed by the pairs \((\mu,\nu)\) in (6), and define

\[
W_v:\mathcal D_{N,s}\longrightarrow\Lambda_s,
\qquad
W_v e_{\mu,\nu}=(-v)^{|\nu|}s_\mu s_\nu.
\tag{11}
\]

After identifying the rectangle block with \(\mathcal D_{N,s}\), equation (8) is exactly

\[
E_{N,r}P_{N,r}E_{N,r}
=W_u^{\mathsf T}T_{N,s}(qu)W_q.
\tag{12}
\]

The transpose in (12) is formal and does not conjugate \(q,u\).

## Coefficient estimate

For nonnegative \(V\), let \(W_V^+\) denote the nonnegative Schur matrix

\[
W_V^+e_{\mu,\nu}=V^{|\nu|}s_\mu s_\nu.
\]

Every Schur matrix \(M_\kappa^*\Pi_NM_{\kappa'}\) is nonnegative, because its entries are sums of products of Littlewood–Richardson coefficients. Consequently (12) implies the entrywise majorization

\[
E_{N,r}\overline P_{N,r}(Q,U)E_{N,r}
\le
(W_U^+)^{\mathsf T}
\left[
\sum_{\kappa\subseteq(N^N)}
(QU)^{|\kappa|}
M_\kappa^*\Pi_NM_{\kappa'}
\right]W_Q^+.
\tag{13}
\]

This majorization takes absolute values only after the denominator cancellation.

The multiplication map

\[
m_{a,b}:\Lambda_a\otimes\Lambda_b\longrightarrow\Lambda_{a+b}
\]

satisfies

\[
\|m_{a,b}\|\le\sqrt{\binom{a+b}{a}}.
\tag{14}
\]

For completeness, in the orthonormal power-sum basis, \(m_{a,b}m_{a,b}^*\) is diagonal. At a partition \(\lambda\vdash a+b\), its diagonal entry is

\[
[x^a]\prod_{j\ge1}(1+x^j)^{m_j(\lambda)}
\le\binom{a+b}{a}.
\]

The inequality follows by replacing each part of size \(j\) by \(j\) distinguishable units. This proves (14).

Splitting the domain of \(W_V^+\) by \(k=|\nu|\) and using (14) gives

\[
\|W_V^+\|^2
\le\sum_{k=0}^{s}V^{2k}\binom sk
=(1+V^2)^s.
\tag{15}
\]

It is useful to group the residual bath by its exterior degree:

\[
T_{N,s,j}
=\sum_{\substack{\kappa\subseteq(N^N)\\|\kappa|=j}}
M_\kappa^*\Pi_NM_{\kappa'},
\qquad 0\le j\le N^2.
\tag{16}
\]

Let \(V=\mathbb C^N\). The sum

\[
\chi_{N,j}(Z)
=\sum_{\substack{\kappa\subseteq(N^N)\\|\kappa|=j}}
s_\kappa(Z)s_{\kappa'}(Z^{-1})
\]

is the character of the unitary representation \(\Lambda^j(\operatorname{End}V)\). This follows directly by taking the degree-\(j\) coefficient of
\(\prod_{i,j}(1+a z_i/z_j)\).
Consequently

\[
\sup_{U\in U(N)}|\chi_{N,j}(U)|
\le\dim\Lambda^j(\operatorname{End}V)
=\binom{N^2}{j}.
\tag{17}
\]

Specialization from \(\Lambda_s\) to unitary class functions is a contraction: it sends the Schur basis vectors of length at most \(N\) to orthonormal irreducible characters and all other Schur basis vectors to zero. The representation \(\operatorname{End}V\), and hence each of its exterior powers, is self-dual, so \(\chi_{N,j}(Z^{-1})=\chi_{N,j}(Z)\). The matrix \(T_{N,s,j}\) is therefore the compression of multiplication by \(\chi_{N,j}\) through this specialization. Thus

\[
\|T_{N,s,j}\|\le\binom{N^2}{j}.
\tag{18}
\]

This estimate uses ordinary class-function \(L^2\), where the multiplication-operator norm is bounded by the supremum norm of its multiplier. It does not assert that \(T_{N,s,j}\) is positive semidefinite. Its Schur matrix entries are nonnegative, as was already shown in (13), so the grouping in (16) also respects the coefficient majorant.

The operator norm is monotone under entrywise domination for nonnegative matrices. Combining (13), (15), and (18) gives

\[
\begin{aligned}
\|E_{N,r}\overline P_{N,r}(Q,U)E_{N,r}\|
&\le
[(1+Q^2)(1+U^2)]^{s/2}
\sum_{j=0}^{N^2}(QU)^j\binom{N^2}{j}\\
&=
[(1+Q^2)(1+U^2)]^{s/2}(1+QU)^{N^2}\\
&\le2^s2^{N^2}=2^r.
\end{aligned}
\tag{19}
\]

This proves (5) with universal source base \(2\) and background factor \(A_N=1\).

## Scope

The source support outside the \((N,N)\) hook vanishes, but the rectangle condition in (3) is stronger than hook support. Thus (5) controls neither the mixed block with exactly one rectangle-containing partition nor the block with neither partition containing the rectangle. A bound for one principal block cannot be promoted to the full matrix norm without controlling those other blocks. In particular, the rank range \(N\le\sqrt r\) alone does not force the source partitions to contain \((N^N)\), so this estimate does not close the whole source in that rank range.

For \(N=1\), every nonempty partition in the hook contains the \(1\times1\) rectangle, so the block is the complete source matrix. In that case (8) simplifies further. Writing \(\alpha=(r-k,1^k)\), \(\beta=(r-\ell,1^\ell)\),

\[
(P_{1,r})_{\alpha\beta}
=(1-qu)(-u)^k(-q)^\ell,
\qquad 0\le k,\ell<r,
\tag{20}
\]

and hence, for strict radii,

\[
\|\overline P_{1,r}(Q,U)\|
\le
\frac{1+QU}{\sqrt{(1-Q^2)(1-U^2)}}.
\tag{21}
\]

The full rank-one source therefore has base \(1\). For general \(N\), the completed result is the rectangle-block base \(2\) with no rank cost. Its derivation suggests examining the partial supersymmetric determinant formula for the remaining blocks, where only part of the bath denominator cancels.
