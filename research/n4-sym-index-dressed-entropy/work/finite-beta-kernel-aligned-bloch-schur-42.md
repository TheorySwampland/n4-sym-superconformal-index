# A kernel-aligned optical Schur factor

Date: 2026-10-25. The integer-spectrum interpolation matrix gives an exact optical Schur factor whose zero-frequency limit is the actual stationary optical matrix. This removes the kernel mismatch in the [previous baseline factorization](finite-beta-bloch-integer-spectrum-factorization-41.md). It also supplies a sufficient all-frequency path criterion involving stationary matrices only. The criterion is not yet verified near \(\lambda=1\) for the adjacent \((3,5)\) branch, so no new full-disk or physical-path stability claim is made.

The full particle dimension is \(l=n+k\). The Schur factor has dimension \(l-1\); the eliminated one-dimensional translation block is retained explicitly in the determinant and inverse. This is an analytic derivation, with no frequency scan or computation worker. The deduction awaits separate independent review.

## Aligned interpolation matrix

Use the notation of the [coefficient conjugacy](finite-beta-quasipolynomial-bloch-pencil-38.md). Put \(\mathcal B_\theta=l^2M(\theta)/4\), and let \(h\) have value \(k\) at the \(n\) minority roots and \(-n\) at the other \(k\) roots. Then

\[
\mathbf1^Th=0,\qquad h^Th=nkl.
\]

For the interpolation matrix \(X\), the established identities are

\[
X\mathbf1=-\lambda h,\qquad X^T\mathbf1=0,
\qquad \operatorname{spec}X=\{0,1,\ldots,l-1\},
\]

and

\[
\mathcal B_\theta
=\mathcal B_0+\theta(X-X^T-\mathbf1\mathbf1^T)+\theta^2I.
\tag{1}
\]

Let \(e=\mathbf1/l\), \(\Pi=I-\mathbf1\mathbf1^T/l\), and define

\[
Y=X+\lambda he^T=\Pi X\Pi.
\tag{2}
\]

Thus \(Y\mathbf1=Y^T\mathbf1=0\). In the orthogonal decomposition into translation and \(\mathbf1^\perp\), \(X\) is block triangular with diagonal blocks zero and \(Y_c:=Y|_{\mathbf1^\perp}\). Hence

\[
\operatorname{spec}Y_c=\{1,\ldots,l-1\}.
\tag{3}
\]

Choose a fixed real orthonormal basis of \(\mathbf1^\perp\). Below, \(h\) also denotes its coordinates in that basis, and transposes remain ordinary transposes, not adjoints. Set

\[
C_0=-\mathcal B_0|_{\mathbf1^\perp}.
\tag{4}
\]

On a stationary-nondegenerate branch, \(C_0\) is invertible. For the seven \((3,5)\) branches this holds throughout the open unit coupling disk by the [stationary-cover theorem](finite-beta-three-minority-stationary-cover-41.md).

## Exact optical factor

Equation (1), in the orthonormal translation/optical decomposition, is

\[
\mathcal B_\theta=
\begin{pmatrix}
-\theta(l-\theta)&\lambda\theta h^T/\sqrt l\\
-\lambda\theta h/\sqrt l&
-C_0+\theta(Y_c-Y_c^T)+\theta^2I
\end{pmatrix}.
\tag{5}
\]

For \(0<\theta<1\), eliminate the displayed scalar translation entry. The negative of its optical Schur complement is

\[
\boxed{
C_\theta=C_0+\theta(Y_c^T-Y_c)-\theta^2I
+\frac{\lambda^2\theta}{l(l-\theta)}hh^T.
}
\tag{6}
\]

In particular, \(C_\theta\) is analytic at \(\theta=0\), and its value there is exactly the invertible matrix (4). The determinant is

\[
\boxed{
\det\mathcal B_\theta
=(-1)^l\theta(l-\theta)\det C_\theta.
}
\tag{7}
\]

If the standard acoustic polynomial is defined by
\(\det\mathcal B_\theta=(-1)^l sP(s)\), \(s=\theta(1-\theta)\), then

\[
\det C_\theta=\frac{1-\theta}{l-\theta}P(s).
\tag{8}
\]

Thus (6) removes no optical zero and preserves the full acoustic factor. It is best used on \(0\le\theta\le1/2\); the usual physical-symbol identity \(J(1-\theta)=J(\theta)^T\) covers the other half. This avoids moving the other endpoint translation kernel into an artificial baseline.

## A sufficient all-frequency path criterion

Put \(A=Y_c^T-Y_c\). For a fixed coupling define

\[
\boxed{
\kappa(\lambda)=
\frac12\|C_0^{-1}A\|_2
+\frac14\|C_0^{-1}\|_2
+\frac{|\lambda|^2}{l(2l-1)}
\|C_0^{-1}h\|_2\,\|h\|_2.
}
\tag{9}
\]

For \(0\le\theta\le1/2\), the coefficients multiplying the three terms in \(C_0^{-1}(C_\theta-C_0)\) increase monotonically in \(\theta\). Since \(h\) is real,
\(\|C_0^{-1}hh^T\|_2=\|C_0^{-1}h\|_2\|h\|_2\). Equation (6) therefore gives

\[
\|C_0^{-1}(C_\theta-C_0)\|_2\le\kappa(\lambda).
\]

Consequently, if a compact regular coupling path satisfies

\[
\sup_{\lambda\text{ on the path}}\kappa(\lambda)<1,
\tag{10}
\]

then every \(C_\theta\), \(0\le\theta\le1/2\), is invertible, and

\[
\|C_\theta^{-1}\|_2
\le\frac{\|C_0^{-1}\|_2}{1-\kappa(\lambda)}.
\tag{11}
\]

More explicitly, set \(d=\theta(l-\theta)\) and \(r=\lambda/[\sqrt l(l-\theta)]\). Block inversion in (5) gives

\[
\mathcal B_\theta^{-1}=
\begin{pmatrix}
-d^{-1}+r^2h^TC_\theta^{-1}h&-rh^TC_\theta^{-1}\\
rC_\theta^{-1}h&-C_\theta^{-1}
\end{pmatrix}.
\tag{11a}
\]

Thus only the acoustic scalar contributes an endpoint pole; the other blocks stay bounded as \(\theta\to0\). Restoring the bounded logarithmic Bloch gauges and using transpose reflection gives the standard uniform bound

\[
\sup_{\lambda\text{ on the path},\ 0<\theta<1}
\theta(1-\theta)\|J_\lambda(\theta)^{-1}\|_2<\infty.
\tag{12}
\]

This is a sufficient path theorem, including \(\theta=1/2\), with no frequency sampling. It requires verification of (10); stationary nondegeneracy alone does not imply it.

For \((n,k)=(3,5)\), \(l=8\), the last denominator in (9) is 120 and \(\|h\|_2=\sqrt{120}\). At zero coupling the Fourier eigenvalues of \(C_0\) are \(j(8-j)\), while those of \(A\) are \(8-2j\), \(1\le j\le7\). Hence

\[
\kappa(0)=\frac12\frac67+\frac14\frac17=\frac{13}{28}<1.
\tag{13}
\]

There is therefore a neighborhood of zero coupling on which this criterion holds. No bound reaching the near-unit physical bulk path is established here. The remaining opportunity is to bound the three stationary quantities in (9) along the adjacent branch, or to use the exact factor (6) with a sharper structured estimate. The ordinary transpose in (6) does not supply Hermitian positivity at complex coupling.

## Universal coefficient check

The integer-spectrum identities also fix the two leading coefficients of the normalized nonacoustic determinant independently of the cell word. They give

\[
\operatorname{tr}\mathcal B_0
=-\frac{l(l^2-1)}6+\frac{nkl}2\lambda^2,
\qquad
\operatorname{tr}(X-X^T-\mathbf1\mathbf1^T)^2
=\frac{l(l^2+2)}3-nkl\lambda^2.
\tag{14}
\]

For example, the first identity follows from
\(\operatorname{tr}(X^TX)=l(l^2-1)/6+nkl\lambda^2/2\) and
\(\mathbf1^TX^Th=-\lambda nkl\), using the zero-frequency factorization. Expanding the determinant of (1) through degree \(\theta^{2l-2}\), and comparing with \((-1)^lsP(s)\), gives

\[
P(s)=s^{l-1}
+\left[\frac{l(l^2-1)}3-nkl\lambda^2\right]s^{l-2}
+O(s^{l-3}).
\tag{15}
\]

For the eight-site target this is

\[
P(s)=s^7+(168-120\lambda^2)s^6+O(s^5).
\tag{16}
\]

Consequently the unnormalized coefficient polynomial \(P_H=\sum p_js^j\) must satisfy \(p_7=\det K\) and \(p_6=(168-120\lambda^2)p_7\). These identities provide exact branch-independent normalization checks for the full Schur extraction; they do not supply zero exclusion for its remaining coefficients.
