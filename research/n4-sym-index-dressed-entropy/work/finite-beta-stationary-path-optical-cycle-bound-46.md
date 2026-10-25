# Stationary path bound for an optical return cycle

Date: 2026-10-25. Batch 46, baseline `91b79cd`. The positive stationary coefficient equations control every optical cycle whose sole downward step uses the minority constant coefficient. A path beginning at that same constant coefficient and ending in the retained stationary residual bounds the cycle's coefficient product. This supplies a general example of information that the total harmonic budget alone omits.

For fixed minority count and increasing majority count, these cycle weights are \(O(t/k)\) at \(\delta=t/(n+k)^2\), uniformly over the half-frequency interval. In particular, the family responsible for the [budget-only optical singularity](finite-beta-harmonic-budget-optical-obstruction-46.md) cannot behave that way on an actual positive stationary cell. The result does not control cycles with several downward steps, their total sum, or the optical spectral radius.

The [entry](../ENTRY.md) was reread in full. Inputs are the [positive stationary coefficient equation](finite-beta-escape-positive-coefficient-schur-44.md) and [normalized optical pencil](finite-beta-optical-frequency-log-convexity-45.md). This is a new analytic derivation, with no computation, previous-certificate rerun, or independent review.

## Stationary coefficient path

Let \(1\le n\le k\), \(l=n+k\), and let an actual positive stationary cell have

\[
A(z)=z^n-\sum_{i=0}^{n-1}a_i z^i,
\qquad B(z)=z^k+\sum_{j=1}^{k-1}b_jz^j-1,
\qquad a_i,b_j\ge0,\quad a_0>0.
\tag{1}
\]

Write \(b_k=1\), \(\lambda=1+\delta\), and assume

\[
0<\delta<\frac1{2k},\qquad c=\lambda l.
\tag{2}
\]

For \(1\le m<n\), set

\[
D(m)=m(n-m-k\delta)>0.
\tag{3}
\]

The exact stationary coefficient equation of degree \(m\) is

\[
\boxed{
D(m)a_m=\sum_{j=1}^{m}\bigl[D(m)+cj\bigr]a_{m-j}b_j.
}
\tag{4}
\]

Indeed, the diagonal term uses \(A_mB_0\), and the magnitude of the coefficient weight on \(A_{m-j}B_j\) is \(D(m)+cj\). All terms on the right are nonnegative. The degree-\(n\) equation is

\[
\boxed{
nk\delta=\sum_{j=1}^{n}(cj-nk\delta)a_{n-j}b_j.
}
\tag{5}
\]

Every displayed residual weight is positive under (2), since \(nk\delta<n/2<c\).

Choose an arbitrary ordered composition

\[
d_1+\cdots+d_r=n,\qquad d_h\ge1,
\qquad S_h=d_1+\cdots+d_h,
\quad S_0=0.
\tag{6}
\]

Apply one nonnegative term of (4) successively at \(S_1,\ldots,S_{r-1}\), and then one term of (5), with \(j=d_r\). This proves

\[
\boxed{
a_0\prod_{h=1}^{r}b_{d_h}
\le
\frac{nk\delta}
{(cd_r-nk\delta)
\displaystyle\prod_{h=1}^{r-1}
\left(1+\frac{cd_h}{D(S_h)}\right)}.
}
\tag{7}
\]

An empty product is one. No expansion in \(\delta\), regularity of the stationary Jacobian, or minimal-positive-series assumption is needed for (7). It holds at every existing positive stationary cell satisfying (1)–(2).

## Optical cycle and exact bound

Take an integer \(q\) with \(1\le q<d_r\). The ascending coefficient coordinates

\[
q,\ q+S_1,\ldots,q+S_{r-1},\ n+q
\tag{8}
\]

form an optical directed cycle: the first \(r\) steps increase degree by \(d_1,\ldots,d_r\) using coefficients of \(B\), and the last step decreases degree by \(n\) using \(a_0\). The condition on \(q\) makes all intermediate coordinates strictly below \(n\). The final coordinate corresponds to majority column \(B_q\). All vertices avoid the retained coordinates zero and \(n\).

For \(0\le\theta\le1/2\), put \(x_h=q+S_{h-1}+\theta\), \(y=q+\theta\), and define

\[
U_h(\theta)=1+
\frac{d_h(2n+k+n\delta-2x_h-d_h)}
{x_h(n-k\delta-x_h)},
\tag{9}
\]

\[
W(\theta)=1+
\frac{n(2y+k\delta)}{(k-y)(y-n\delta)}.
\tag{10}
\]

These are the positive column-normalized optical edge multipliers. The cycle weight is

\[
\mathcal C_{\boldsymbol d,q}(\theta)
=a_0\left(\prod_{h=1}^{r}b_{d_h}\right)
W(\theta)\prod_{h=1}^{r}U_h(\theta).
\tag{11}
\]

Combining (7) and (11) gives the exact stationary estimate

\[
\boxed{
\mathcal C_{\boldsymbol d,q}(\theta)
\le nk\delta\,
\frac{W(\theta)\displaystyle\prod_{h=1}^{r}U_h(\theta)}
{(cd_r-nk\delta)
\displaystyle\prod_{h=1}^{r-1}
\left(1+\frac{cd_h}{D(S_h)}\right)}.
}
\tag{12}
\]

The same nonnegative coefficient product occurs in the residual path and the optical cycle. It is this correspondence, rather than a bound on individual coefficients, that cancels the large degree factors.

## Fixed minority count

Fix \(n\), the composition, and \(q\), and let \(k\to\infty\). Put

\[
\delta=\frac{t}{(n+k)^2},\qquad 0<t\le T,
\tag{13}
\]

with fixed \(T\). Uniformly for \(0\le\theta\le1/2\),

\[
\begin{aligned}
\frac{U_h(\theta)}k&=
\frac{d_h}{x_h(n-x_h)}+O(k^{-1}),\\
W(\theta)&=1+O(k^{-1}),\\
\frac{cd_r-nk\delta}{k}&=d_r+O(k^{-1}),\\
\frac1k\left(1+\frac{cd_h}{D(S_h)}\right)
&=\frac{d_h}{S_h(n-S_h)}+O(k^{-1}).
\end{aligned}
\tag{14}
\]

All limiting denominators are separated from zero because the coordinates in (8) are optical. The ratio on the right of (12) consequently equals

\[
G_{\boldsymbol d,q}(\theta)+O(k^{-1}),\qquad
G_{\boldsymbol d,q}(\theta)=
\frac{\displaystyle\prod_{h=1}^{r-1}S_h(n-S_h)}
{\displaystyle\prod_{h=1}^{r}x_h(n-x_h)}.
\tag{15}
\]

Thus

\[
\boxed{
\mathcal C_{\boldsymbol d,q}(\theta)
\le\frac{nt}{k}
\left[G_{\boldsymbol d,q}(\theta)+O(k^{-1})\right]
=O_{n,T}(t/k),
}
\tag{16}
\]

uniformly over the half interval. For fixed \(n\), there are only finitely many compositions and admissible \(q\), so the same order bound also holds for the sum of this whole class of cycles.

For the obstruction family \(n=9\), \(\boldsymbol d=(3,3,3)\), \(q=1\), one has

\[
G_{(3,3,3),1}(1/2)=\frac{256}{2025},
\qquad
\mathcal C_{(3,3,3),1}(1/2)
\le\frac{256t}{225k}+O(t/k^2).
\tag{17}
\]

The nonstationary budget-only construction instead produced a cycle of order \(tk^2\). Equations (4)–(5) explain exactly which stationary restrictions remove that behavior.

## Remaining cycle class

General optical cycles can use several downward steps, with coefficients \(a_i\) for \(i>0\), and can contain interleaved returns between the two colors. Bound (12) does not cover them. Nor does the fixed-\(n\) estimate control its constants as \(n\) grows. A complete endpoint proof would need a stationary path comparison for those additional cycles, together with a bound on the resulting total feedback. No optical M-matrix theorem or actual complex-path continuation is inferred from this partial cycle estimate.
