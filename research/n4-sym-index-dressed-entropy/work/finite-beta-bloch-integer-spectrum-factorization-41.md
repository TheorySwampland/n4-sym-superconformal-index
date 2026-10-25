# An integer-spectrum factorization of the full Bloch pencil

Date: 2026-10-25. For every regular two-color frozen cell, the full Bloch pencil can be factored through an explicitly known integer-spectrum matrix. All coupling dependence beyond a baseline determinant is isolated in a diagonal cross-color term. This gives an exact determinant criterion for the three-minority target and for arbitrary fractions, but no complex-disk positivity estimate is obtained here.

The argument uses only the [general coefficient conjugacy](finite-beta-quasipolynomial-bloch-pencil-38.md), finite interpolation, and Cauchy partial fractions. It introduces no branch elimination, computation worker, or numerical test. The full particle dimension and the acoustic factor are retained. The deduction awaits separate independent review.

## Interpolation matrix

Let \(P=AB\) be a regular cell with degree \(l=n+k\) and distinct nonzero roots \(w_i\). Set

\[
h_i=\begin{cases}k,&w_i\text{ is an }A\text{-root},\\-n,&w_i\text{ is a }B\text{-root},\end{cases}
\qquad H=\operatorname{diag}(h_i),
\qquad W=\operatorname{diag}(w_i).
\]

Let \(V\) evaluate polynomials of degree below \(l\) at the roots, and use the change of basis from the coefficient conjugacy,

\[
R=\operatorname{diag}\bigl(w_iP'(w_i)\bigr)^{-1}V.
\]

The Euler derivative on coefficient space is \(D=\operatorname{diag}(0,1,\ldots,l-1)\). Define

\[
X=RDR^{-1}.
\tag{1}
\]

Lagrange interpolation and the cell equation give

\[
X_{ij}=\frac{w_j}{w_i-w_j}\quad(i\ne j),
\qquad
X_{ii}=\frac{w_iP''(w_i)}{2P'(w_i)}
=\frac{l-1-\lambda h_i}{2}.
\tag{2}
\]

In particular,

\[
\boxed{
\operatorname{spec}X=\{0,1,\ldots,l-1\},
\quad
X+X^T=lI-\mathbf1\mathbf1^T-\lambda H,
\quad
X\mathbf1=-\lambda h,
\quad
X^T\mathbf1=0.
}
\tag{3}
\]

Here \(h=(h_i)\). The row-sum identity follows by writing
\(w_j/(w_i-w_j)=w_i/(w_i-w_j)-1\). The transpose column sum vanishes directly. The same entries yield the rank-one relation

\[
[X,W]=W-\mathbf1\mathbf1^TW.
\tag{4}
\]

These are exact identities for the entire cell, including the translation direction. The word “spectrum” in (3) refers to \(X\), not to the physical Bloch matrix.

## Zero-frequency factorization

Let \(\mathcal B_\theta=l^2M(\theta)/4\), where \(M\) is the normalized Bloch matrix of the coefficient conjugacy. Then

\[
(\mathcal B_0)_{ij}
=-\frac{2w_iw_j}{(w_i-w_j)^2}\quad(i\ne j),
\qquad
\mathcal B_0\mathbf1=0.
\tag{5}
\]

A Cauchy summation gives

\[
(X^TX)_{ij}=\frac{2w_iw_j}{(w_i-w_j)^2},
\qquad i\ne j.
\tag{6}
\]

To check (6), put \(a=w_i\), \(b=w_j\), and
\(S_i=\sum_{m\ne i}(w_i-w_m)^{-1}=X_{ii}/w_i\). The terms with \(m\ne i,j\) in the matrix product sum to

\[
\frac{-bX_{ii}+aX_{jj}}{a-b}
+\frac{2ab}{(a-b)^2}.
\]

The two remaining terms contribute
\((bX_{ii}-aX_{jj})/(a-b)\), which cancels the first term. Hence \(\mathcal B_0+X^TX\) is diagonal. Apply it to \(\mathbf1\) and use (3) to obtain the diagonal exactly:

\[
\boxed{
\mathcal B_0=-X^TX-\lambda\operatorname{diag}(X^Th).
}
\tag{7}
\]

The last vector is a cross-color interaction:

\[
(X^Th)_i=
\begin{cases}
\displaystyle l w_i\frac{B'(w_i)}{B(w_i)},&w_i\text{ is an }A\text{-root},\\[6pt]
\displaystyle -l w_i\frac{A'(w_i)}{A(w_i)},&w_i\text{ is a }B\text{-root}.
\end{cases}
\tag{8}
\]

Equation (8) follows by subtracting the same-color value of \(h_i\) from the column sum defining \(X^Th\). Coprimality makes every denominator nonzero.

## Complete frequency dependence

The previously derived Bloch entries give

\[
\mathcal B_\theta
=\mathcal B_0+\theta(X-X^T-\mathbf1\mathbf1^T)+\theta^2I.
\tag{9}
\]

Combining (7) and (9) yields the exact product formula

\[
\boxed{
\mathcal B_\theta
=-(X^T-\theta I)(X+\theta I)
-\theta\mathbf1\mathbf1^T
-\lambda\operatorname{diag}(X^Th).
}
\tag{10}
\]

The physical frozen symbol is similar to
\((4\pi^2/l^2)\mathcal B_\theta\), with the logarithmic Bloch gauge retained in any norm estimate. Thus (10) is a factorization of the complete physical spectral problem, not a scalar optical approximation.

At \(\lambda=0\), the last term vanishes. On the translation vector the remaining expression has eigenvalue \(\theta(\theta-l)\). On \(\mathbf1^\perp\), equation (3) gives \(X^T=lI-X\), so the remaining eigenvalues are

\[
(j+\theta)(j+\theta-l),\qquad 1\le j<l.
\tag{11}
\]

This recovers all uniform-lattice modes with their original dimension and normalization.

## Known baseline determinant

For \(0<\theta<1\), both \(X+\theta I\) and \(X^T-\theta I\) are invertible by (3). Define

\[
Q_\theta=(X^T-\theta I)(X+\theta I)
+\theta\mathbf1\mathbf1^T.
\tag{12}
\]

Let \(G_\theta=(X^T-\theta I)(X+\theta I)\). The identities \(X^T\mathbf1=0\) and \(\mathbf1^TX=0\) give

\[
\mathbf1^TG_\theta^{-1}\mathbf1=-\frac l{\theta^2}.
\]

The rank-one determinant lemma therefore gives a cell-independent formula:

\[
\boxed{
\det Q_\theta
=\theta(l-\theta)
\prod_{j=1}^{l-1}(j^2-\theta^2)>0.
}
\tag{13}
\]

In particular, \(Q_\theta\) is invertible throughout the open frequency interval for every regular cell. The complete determinant is consequently

\[
\boxed{
\det\mathcal B_\theta
=(-1)^l\theta(l-\theta)
\prod_{j=1}^{l-1}(j^2-\theta^2)
\det\left[I+\lambda Q_\theta^{-1}
\operatorname{diag}(X^Th)\right].
}
\tag{14}
\]

The prefactor contains one zero at each frequency endpoint: the factor \(\theta\) at zero and the \(j=1\) factor at one. It is the exact uniform-cell determinant up to its sign. Formula (14) isolates all additional zeros in one explicitly specified finite matrix without altering the source cell or removing its acoustic mode.

## Remaining positivity problem

A bound on the spectral radius or an accretivity estimate for the last matrix in (14) would give a sufficient stability criterion. Neither (3) nor the fixed integer spectrum alone supplies such a bound: the similarity \(R\) is generally nonunitary, and transpose in (10) is not conjugate transpose.

There is also an endpoint obstruction to a naive uniform norm estimate. At \(\theta=0\), the baseline \(Q_0=X^TX\) has kernel \(\ker X\), while the physical matrix \(\mathcal B_0\) has the translation kernel \(\operatorname{span}\{\mathbf1\}\). These kernels differ when \(\lambda h\ne0\). Thus \(Q_\theta^{-1}\operatorname{diag}(X^Th)\) may grow at an endpoint even though the full determinant ratio in (14) has a regular acoustic limit. The existing complementary endpoint Schur charts or a projection aligning these kernels are still needed.

For the adjacent \((3,5)\) branch, (8) specifies the precise cross-color term left to control. This factorization does not yet prove its complex-disk nonvanishing, and it does not replace the seven-state accessory algebra or the branch-specific \(3\times3\) Schur target.
