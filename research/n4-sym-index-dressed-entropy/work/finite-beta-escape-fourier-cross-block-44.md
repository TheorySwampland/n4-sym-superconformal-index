# Exact Fourier interaction of the escaping root clusters

Date: 2026-10-25. Batch 44. The full normalized Bloch pencil of two radially separated root clusters has an exact convergent rank-one harmonic expansion. At the regular-polygon boundary, its Fourier indices are coupled modulo both color counts. This retains the high-order relative-phase interaction that a two-constant-mode truncation misses. It explains the boundary factorization and identifies the missing estimate for a growing-stage escape certificate; it does not establish that estimate or uniform exterior-path stability.

The construction uses the [full coefficient-conjugate Bloch matrix](finite-beta-quasipolynomial-bloch-pencil-38.md). It is analytic and introduces no computation, norm reconstruction, or certificate rerun. The polynomial boundary value alone does not assert a regular physical cell at escape.

## Exact cluster decomposition

Write the minority roots as \(a_1,\ldots,a_n\) and the majority roots as \(b_1,\ldots,b_k\), with \(l=n+k\). Suppose, after a common scaling,

\[
\max_i|a_i|\le r<1\le\min_j|b_j|.
\tag{1}
\]

Let \(\mathcal B_\theta=l^2M(\theta)/4\) be the normalized matrix, with \(s=\theta(1-\theta)\). For a single cluster, let \(\mathcal B^A_\theta\) and \(\mathcal B^B_\theta\) denote the same entry formula using only roots of that cluster: the diagonal includes its internal zero-frequency row sum and \(-sI\).

For \(m\ge1\), put

\[
\mathbf a_m=(a_i^m)_{i=1}^n,\qquad
\mathbf b_{-m}=(b_j^{-m})_{j=1}^k.
\]

Expanding \(x/(1-x)^2\) and \(1/(1-x)\) gives the exact full matrix

\[
\boxed{
\mathcal B_\theta=
\begin{pmatrix}
\mathcal B^A_\theta+D_A&
-2\theta\mathbf1_n\mathbf1_k^T
-2\displaystyle\sum_{m\ge1}(m+\theta)\mathbf a_m\mathbf b_{-m}^T\\[3pt]
-2\displaystyle\sum_{m\ge1}(m-\theta)\mathbf b_{-m}\mathbf a_m^T&
\mathcal B^B_\theta+D_B
\end{pmatrix},
}
\tag{2}
\]

where the cross-cluster zero-frequency diagonal is

\[
\begin{aligned}
(D_A)_{ii}&=2\sum_{m\ge1}m a_i^m\sum_{j=1}^k b_j^{-m},\\
(D_B)_{jj}&=2\sum_{m\ge1}m b_j^{-m}\sum_{i=1}^n a_i^m.
\end{aligned}
\tag{3}
\]

For example, the two ordered cross entries are

\[
(\mathcal B_\theta)_{a_i,b_j}
=-2\theta-2\sum_{m\ge1}(m+\theta)(a_i/b_j)^m,
\qquad
(\mathcal B_\theta)_{b_j,a_i}
=-2\sum_{m\ge1}(m-\theta)(a_i/b_j)^m.
\tag{4}
\]

These identities do not require stationary ideal polygons: (2)–(4) hold for the actual deformed roots whenever (1) holds. In particular, the asymmetric constant cross term and both frequency shifts have been retained.

The series converges absolutely in matrix norm. If terms \(m\ge R\) are discarded, \(R\ge1\), then for \(0\le\theta\le1\) either off-diagonal tail has norm at most

\[
2\sqrt{nk}\,r^R
\left[\frac{R+1}{1-r}+\frac{r}{(1-r)^2}\right].
\tag{5}
\]

The diagonal tails have analogous bounds with \(\sqrt{nk}\) replaced by \(k\) or \(n\). Thus a finite harmonic truncation can be justified if an appropriate uniform bound on the actual separation ratio is available. No such bound follows just from \(|\lambda-1|\ll1\) when the color counts also grow.

## Polygon Fourier representation

For the ideal configuration

\[
a_i=r\zeta_n^i,\qquad b_j=\zeta_k^j,
\qquad \zeta_m=e^{2\pi i/m},
\tag{6}
\]

use unitary Fourier bases with columns \(m^{-1/2}(\zeta_m^{ip})_i\), \(0\le p<m\). The isolated cluster block is diagonal, with exact eigenvalues

\[
\boxed{\beta_{m,p}(\theta)=(p+\theta)(p+\theta-m),
\qquad 0\le p<m.}
\tag{7}
\]

The \(m\)-th positive harmonic in the upper-right block of (2) maps majority mode \(m\bmod k\) to minority mode \(m\bmod n\), with coefficient
\(-2\sqrt{nk}(m+\theta)r^m\). The reverse harmonic maps minority mode \(-m\bmod n\) to majority mode \(-m\bmod k\), with coefficient
\(-2\sqrt{nk}(m-\theta)r^m\). The constant term maps mode zero to mode zero in the upper-right direction.

The diagonal corrections also retain a sparse Fourier rule: the minority diagonal contains only harmonics divisible by \(k\), while the majority diagonal contains only harmonics divisible by \(n\). They must be included along with the two cross blocks.

Put \(L=\operatorname{lcm}(n,k)\). A direct constant-to-constant cross entry first receives a nonconstant term at harmonic \(L\). Closed Fourier interaction cycles likewise have total positive harmonic order divisible by \(L\). Equivalently, the unordered ideal configuration and common-scale invariance make its determinant invariant under both \(r\mapsto\zeta_n r\) and \(r\mapsto\zeta_k r\); its convergent expansion therefore depends on \(r^L\). For coprime counts, \(L=nk\).

This is the concrete origin of a high-order relative-phase interaction. The fixed-count stationary escape also has a high-order local parameter, but the ideal configuration (6) is not itself stationary for arbitrary nonzero \(r\). The stationary corrections to its roots cannot be omitted when identifying the exact coupling \(\lambda-1\) with a function of \(r^L\).

## Boundary matrix and acoustic channel

For a fixed pair \((n,k)\), the escaping stationary branch tends after normalization to the two regular polygons. Equations (2)–(3) give

\[
\mathcal B_\theta\longrightarrow
\begin{pmatrix}
\mathcal B^{(n)}_\theta&-2\theta\mathbf1_n\mathbf1_k^T\\
0&\mathcal B^{(k)}_\theta
\end{pmatrix}.
\tag{8}
\]

Define

\[
U_m(s)=\prod_{j=1}^{m-1}\bigl(s+j(j+1)\bigr),\qquad U_1=1.
\]

The full determinant of (8) is \((-1)^l s^2U_n(s)U_k(s)\). After retaining the usual single acoustic factor, this gives

\[
P_{\rm esc}(s,1)=sU_n(s)U_k(s).
\tag{9}
\]

In the two normalized constant vectors, the frequency-linear part of (8) is

\[
T_{n,k}=
\begin{pmatrix}-n&-2\sqrt{nk}\\0&-k\end{pmatrix}.
\tag{10}
\]

Let \(d=(\sqrt{k},-\sqrt{n})^T\), so that \(d\) is orthogonal to the common translation vector. For coprime counts, using the stationary soft eigenvalue's first-order value \(nkl(\lambda-1)\), the leading two-channel determinant is

\[
\det\left[\theta T_{n,k}
+nkl(\lambda-1)\frac{dd^T}{l}\right]
=nk\,\theta\bigl[\theta-l^2(\lambda-1)\bigr].
\tag{11}
\]

This explains the universal local endpoint slope. It is a local expansion in frequency and coupling, not a uniform whole-frequency approximation.

## Missing uniform estimate

Two separate effects prevent (11) from establishing an affine limit in \(s\) on the complete interval.

First, the second acoustic endpoint of each polygon is the Fourier mode \(p=m-1\), which vanishes at \(\theta=1\); it is not the constant mode. Removing the optical harmonics before controlling their contribution loses the reflection-related endpoint. At finite positive frequency those harmonics also enter the Schur complement through the exact couplings in (2).

Second, the naive absolute cross-block bound is of size
\(\sqrt{nk}\,r/(1-r)^2\). On \(0\le\theta\le1/2\), the isolated nonconstant polygon gaps are at least \((m-1)/2\) for \(m\ge2\). Smallness of the cross-block estimate relative to these gaps requires quantitative radial separation. Fixed-count escape supplies this as \(\lambda\to1\), but it does not supply it uniformly under

\[
\lambda-1=\frac{\tau}{l^2},\qquad n+k=l\longrightarrow\infty.
\tag{12}
\]

The high exponent \(L=nk\) makes this distinction substantial: smallness of a relative invariant proportional to \(r^L\) does not by itself make \(r\) small. Even the stationary soft splitting in (11) is then \((nk/l)\tau\), comparable with the smallest internal optical scale when both populations grow. This comparison does not rule out an exact Schur argument; it shows why its error is not automatically asymptotically small.

For the dyadic midpoint catalog, \(l=2M\) and the actual real crossing has \(l^2(\lambda_M-1)\to4C>1/3\), whereas \(s\le1/4\). Turning that favorable scalar separation into a certificate requires a uniform estimate for the optical Schur complement, with the actual stationary root deformation and the complete harmonic sums retained. An order-preserving inverse for the coefficient optical block, or a controlled resummation of (2), could provide such an estimate. Neither has been proved here. Uniform growing-catalog continuation and full-frequency clearance therefore remain open.
