# Compact source basis for the polar quotient

Date: 2026-10-25. Batch 45. Every actual polar coefficient on the terminating slice now factors through a genuine antipodal-pair alphabet. On that quotient, the complete normalized first-mode source and the literal binomial filter admit a Chebyshev expansion whose total coefficient cost is polynomial in their degree. The number of surviving source letters is \(N-2j\) at pole order \(j\). This separates the filter and source complexity from the still unbounded reduced-current functional.

The [entry](../ENTRY.md) was reread in full. The analytic input is the new [stratified polar-current theorem](macdonald-terminating-stratified-polar-current-45.md), which retains the defining-chamber continuation and all normal contacts. The finite-window Parseval method follows the [completed first projected source-family bound](macdonald-first-projected-source-bound-44.md). No numerical computation or endpoint scan is used.

## Actual reduced functional

Use the terminating parameters \(u=p^{a+1}\), \(t=-p^{-a}s\), \(h=1-s^2\), and the complete current \(\mathcal I_{N,a}\) of the stratified theorem. Let \(\mathcal B_N(h;p,z;Z)\) be any fixed normal-holomorphic bath, understood coefficientwise in its formal source variables \(z\), such that every fixed source coefficient is a finite Laurent polynomial in \(Z\). Keep any holomorphic scalar normalization in this bath.

For an \(h\)-independent symmetric Laurent insertion \(f\), define

\[
\mathcal L_{N,j}(f;p,z)
=[h^{-j}]\,
\mathcal I_{N,a}[\mathcal B_N(h;p,z;Z)f(Z)],
\qquad 1\le j\le\lfloor N/2\rfloor.
\tag{1}
\]

If \(f\) vanishes on \(j\) disjoint antipodal pairs, every normal Taylor coefficient of \(\mathcal B_N f\) lies in the same matching ideal. The stratified theorem consequently gives

\[
\boxed{\mathcal L_{N,j}=\mathcal T_{N,j}^{\mathcal B}\mathcal R_j,}
\qquad
\mathcal R_jf=f(y_1,-y_1,\ldots,y_j,-y_j,W_1,\ldots,W_n),
\quad n=N-2j.
\tag{2}
\]

This includes all bath normal derivatives. It does not replace the bath by its wall value. The functional \(\mathcal T_{N,j}^{\mathcal B}\) is defined on the actual restriction image; it has not been represented by a compact measure of bounded variation.

Set \(X_N=p_1(Z)p_{-1}(Z)\). The full first-mode source restricts exactly as

\[
\mathcal R_jX_N=X_n:=p_1(W)p_{-1}(W).
\tag{3}
\]

All paired coordinates disappear from this source, even though they remain in the bath and in the reduced functional.

## Literal filter on the compact alphabet

Keep the prescribed rank normalization, degree \(K\), and threshold \(0\le J<K\):

\[
C_K(Q)=\sum_{b=0}^{J}\binom Kb Q^b(1-Q)^{K-b},
\qquad D_K(Q)=1-C_K(Q).
\tag{4}
\]

Let \(B_K\) be either of these two literal filters. For any integer \(r\ge0\), define the normalized marked insertion

\[
g_{N,K,r}(X)
=\left(\frac X{N^2}\right)^r
B_K\!\left(1-\frac X{N^2}\right),
\qquad d=K+r.
\tag{5}
\]

On \(|W_i|=1\),

\[
0\le X_n=\left|\sum_{i=1}^{n}W_i\right|^2\le n^2.
\tag{6}
\]

For \(n\ge2\), put \(\lambda_j=n^2/N^2\). Both filters in (4) lie in \([0,1]\) on the resulting interval, so

\[
|g_{N,K,r}(X_n)|\le \lambda_j^r A_{N,j},
\tag{7}
\]

where one may take

\[
A_{N,j}=
\begin{cases}
\min\{1,\ 2^K\lambda_j^{K-J}\},& B_K=C_K,\\
1,&B_K=D_K.
\end{cases}
\tag{8}
\]

For the central filter, every summand of (4) contains at least \(K-J\) powers of \(1-Q=X_n/N^2\), and the sum of the binomial coefficients is at most \(2^K\). This proves (8) while retaining the full filter. When desired, a sharper scalar upper bound is the exact binomial tail \(C_K(1-\lambda_j)\), since that tail decreases as \(Q\) increases.

For \(n=0\), one has \(X_n=0\) identically. The central filter then vanishes; the diffuse filter equals one, and every positive normalized first-mode mark vanishes. For \(n=1\), one has \(X_n=1\) identically. In these two cases the corresponding polar coefficient is exactly the unmarked coefficient multiplied by the scalar value of (5). No carrier norm is needed to compare the marked and unmarked coefficient.

## Polynomial-cost Chebyshev presentation

Suppose \(n\ge2\). Let \(T_k\) be the Chebyshev polynomial, \(T_k(\cos\theta)=\cos(k\theta)\), and define the actual polynomial insertions

\[
\Phi_{j,k}(X)=T_k\!\left(\frac{2X}{n^2}-1\right),
\qquad 0\le k\le d.
\tag{9}
\]

Their restrictions are bounded by one on the compact \(j\)-pair alphabet. The polynomial

\[
G_j(x)=g_{N,K,r}\!\left(\frac{n^2}{2}(1+x)\right)
\]

has degree at most \(d\), and hence has the exact expansion

\[
G_j(x)=c_0+\sum_{k=1}^{d}c_kT_k(x).
\tag{10}
\]

The cosine orthogonality relation gives

\[
|c_0|^2+\frac12\sum_{k=1}^{d}|c_k|^2
=\frac1\pi\int_0^\pi|G_j(\cos\theta)|^2\,d\theta
\le \lambda_j^{2r}A_{N,j}^2.
\]

Cauchy--Schwarz therefore proves

\[
\boxed{
\sum_{k=0}^{d}|c_k|
\le \sqrt{2d+1}\,\lambda_j^rA_{N,j}.
}
\tag{11}
\]

Applying the actual functional (1), not a replacement measure, gives the complete source identity

\[
\boxed{
\mathcal L_{N,j}(g_{N,K,r}(X_N))
=\sum_{k=0}^{d}c_k\,
\mathcal L_{N,j}(\Phi_{j,k}(X_N)).
}
\tag{12}
\]

Thus the original filtered, normalized source through degree \(O(N^2)\) costs only \(O(N)\) in this compactly bounded polynomial basis. The basis itself depends on the surviving rank \(n=N-2j\), while the original filter retains the original normalization \(N^2\).

For \(n=2\), the presentation is literally a Fourier presentation. Writing \(W_1/W_2=v\),

\[
X_2=2+v+v^{-1},
\qquad
\Phi_{j,k}(X_2)=\frac{v^k+v^{-k}}2
\quad(k\ge1).
\tag{13}
\]

For larger \(n\), (9) is still a bounded polynomial on the compact source alphabet; no inverse to the full restriction map is used.

## Exact finite-window criterion

Let \(\mathsf W\) be any fixed linear extraction of a finite joint coefficient window in \(p,z\), followed by the absolute coefficient norm. Define the concrete reduced-current quantity

\[
\mathcal M_{N,j}(d;\mathsf W)
=\max_{0\le k\le d}
\left\|\mathsf W\,
\mathcal L_{N,j}(\Phi_{j,k}(X_N))\right\|_1.
\tag{14}
\]

These are actual continued polar coefficients with explicitly specified polynomial insertions. Equations (11)--(12) prove

\[
\boxed{
\left\|\mathsf W\,
\mathcal L_{N,j}(g_{N,K,r}(X_N))\right\|_1
\le
\sqrt{2(K+r)+1}\,
\lambda_j^rA_{N,j}\,
\mathcal M_{N,j}(K+r;\mathsf W).
}
\tag{15}
\]

There is no assertion here that \(\mathcal M_{N,j}\) is small. Equation (15) isolates the remaining carrier estimate into only \(K+r+1\) compactly bounded first-source insertions per polar order. Across all \(j\), this is a polynomial-size family when \(K+r=O(N^2)\). A small coefficient norm of the restricted filter alone would not bound (14).

The complete scalar-residue extraction also has a controlled combinatorial cost. In the established normal convention, for scalar charge \(q_N\) its weights are

\[
w_j(q_N)
=[h^{j-1}](1-h)^{-q_N/2-1}
=\frac{(q_N/2+1)_{j-1}}{(j-1)!}.
\tag{16}
\]

The full extraction is the sum over \(j\) with these weights and the common scalar \(-(-1)^{q_N}p^{q_N}/2\). If \(|q_N|=O(N^2)\), \(j\le N/2\), then

\[
\sum_j|w_j(q_N)|=\exp(O(N\log(N+1))).
\tag{17}
\]

For instance the elementary product bound
\(|w_j|\le(1+|q_N|/2+j)^{j-1}/(j-1)!\) suffices. The common Laurent monomial shifts the nome window and does not change an unweighted coefficient norm. Consequently a subquadratic bound for the actual quantities (14), uniformly in the prescribed windows, would pass through the original filter, normalized first-mode marks, and all required scalar normal weights with only a subquadratic additional logarithmic cost. Such a bound for (14) is not supplied by this note.

## Multivariable compact Parseval interface

The same quotient geometry supports the source-cycle use of Parseval. Suppose an actual restriction or completed residue presents the remaining letters as unit-modulus Laurent monomials in \(d_*\) compact variables. If the resulting Laurent polynomial (5) has coordinate bandwidths at most \(B_1,\ldots,B_{d_*}\), then (7) and Parseval give

\[
\boxed{
\|g_{N,K,r}(X_{\rm restricted})\|_{\ell^1}
\le
\lambda^r A\,
\prod_{\nu=1}^{d_*}\sqrt{2B_\nu+1}.
}
\tag{18}
\]

Here \(\lambda\) is the square of the number of surviving source letters divided by \(N^2\), and \(A\) is the corresponding bound from (8). If additional genuine monomial-cycle letters remain in a completed residue, their number is included in that count. Both the first and inverse modes must use the same compact alphabet, so their product on the compact torus is the squared modulus of its sum.

For the direct \(j\)-pair restriction, the filter is independent of all pair centers. The remaining source is common-rotation invariant, so one may fix one \(W\)-coordinate and take \(d_*=n-1\), \(B_\nu\le K+r\). This gives

\[
\|g_{N,K,r}(X_n)\|_{\ell^1}
\le (2(K+r)+1)^{(n-1)/2}\lambda_j^rA_{N,j}.
\tag{19}
\]

If \(d_*=O(N)\) and all bandwidths are polynomial in \(N\), even bandwidth \(O(N^3)\) gives an additional logarithmic cost \(O(N\log N)\). This is a coefficient bound for the literal restricted source, not a bound for the variation or distributional order of the functional that acts on it.

## Normal jet of a compact monomial alphabet

A completed source-cycle restriction can make the source alphabet depend on \(s=\sqrt{1-h}\). Its normal derivatives cannot be omitted. They still have a controlled cost when the literal restricted filter is a finite Laurent polynomial in \(s\) and in the remaining compact variables.

Let \(G(s,v_1,\ldots,v_{d_*})\) have coordinate bandwidths \(B_s,B_1,\ldots,B_{d_*}\), and suppose \(|G|\le A\) on their joint unit torus. This hypothesis applies when all the source letters are Laurent monomials of modulus one there and the inverse source uses their actual inverses. Parseval gives its complete Laurent coefficient norm at most

\[
A\sqrt{2B_s+1}\prod_{\nu=1}^{d_*}\sqrt{2B_\nu+1}.
\]

For every integer exponent \(b\), the branch \(s\to1\) obeys

\[
[h^k]s^b=(-1)^k\binom{b/2}{k}.
\tag{20}
\]

Consequently

\[
\boxed{
\left\|[h^k]G(\sqrt{1-h},v)\right\|_{\ell^1(v)}
\le
A\sqrt{2B_s+1}
\prod_{\nu=1}^{d_*}\sqrt{2B_\nu+1}
\frac{(B_s/2+k)^k}{k!}.
}
\tag{21}
\]

At \(k=0\) the last factor is one. For \(k\ge1\), use
\(\left|\binom{b/2}{k}\right|
\le (|b|/2+k)^k/k!\), then apply the complete coefficient norm before the normal substitution. This includes negative exponents of \(s\) and therefore also includes inverse-mode letters.

If the number of compact variables and the required normal order are \(O(N)\), while all bandwidths are polynomial in \(N\), the additional logarithmic cost in (21) is \(O(N\log N)\). In particular a literal-filter bandwidth \(O(N^3)\) does not by itself create quadratic pressure. Normal scalar monomials such as \(s^{-M}\), with \(M=O(N^2)\), can be included by shifting \(B_s\). The estimate controls these insertion jets; it does not control the reduced-current functional acting on them.

## Scope

The new analytic theorem places every actual polar coefficient on a genuine paired quotient. This note then proves a polynomial-cost bounded-source presentation, the exact finite-window reduction (15), the compact Parseval interface (18), and the finite normal-jet estimate (21). It does not construct a compact measure with bounded carrier variation, control \(\mathcal M_{N,j}\), or replace the reduced functional by an ordinary constant term. The termination relation \(u=p^{a+1}\) is still imposed; independent-\(u\) coefficients and the original entropy assertion remain open.
