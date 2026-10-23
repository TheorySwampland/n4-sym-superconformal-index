# Exact rank-two Whittaker Gram reduction

Date: 2026-10-23. The actual complex Whittaker operator has a finite matrix reduction of dimension $\lfloor d/2\rfloor+1$ at rank two and degree $d$. At the physical target, its norm grows to $2.6621\times10^8$ by degree $200$, while its degree root has fallen to $1.10186$. The observed behavior is a large transient followed by slow growth toward a plateau scale. It does not disprove the degree-weighted estimate needed by the full trace argument. The reduction below is exact; its numerical evaluation is not an interval certificate.

## Operator

Use the [full one-nome trace](one-nome-whittaker-trace-31.md), with

$$
p=\exp\left(-\frac{3.9}{51}-\frac{5\pi i}{102}\right),\qquad
\|p_\nu\|_+^2=z_\nu\prod_{m\in\nu}|1-p^m|.
$$

The operator being measured is

$$
D_2P_\lambda=
\begin{cases}
(p;p)_{\lambda_2}^{-1}P_\lambda,&\ell(\lambda)\le2,\\
0,&\ell(\lambda)>2.
\end{cases}
\tag{1}
$$

In particular, the bottom-part norm factor is retained. The finite bilinear Whittaker form satisfies $\langle F,D_2G\rangle_p=\langle F(X_1,X_2),G(X_1,X_2)\rangle_{2,p}$.

## Positive Gram matrix

Define real positive coefficients by

$$
A(t)=\exp\sum_{m\ge1}\frac{t^m}{m|1-p^m|}=\sum_{n\ge0}a_nt^n,
\qquad
na_n=\sum_{m=1}^n\frac{a_{n-m}}{|1-p^m|},\quad a_0=1.
\tag{2}
$$

Use the degree-$d$ monomial basis $m_{(d-k,k)}$, $0\le k\le\lfloor d/2\rfloor$. Let $E$ be the matrix evaluating the positive orthonormal stable power sums $p_\nu/\sqrt{z_\nu\prod_{m\in\nu}|1-p^m|}$ in this finite monomial basis. Its coefficients are real. The positive feature Gram $G=EE^T$ is obtained from

$$
\sum_{d\ge0}t^d K_d(z,w)
=A(t)A(tz)A(tw)A(tzw).
$$

The coefficient of $z^kw^l$ in $K_d$ is exactly the matrix entry indexed by these monomials, including the central monomial when $d$ is even. Thus

$$
\boxed{
G_{kl}=\sum_{a=0}^{\min(k,l)}a_a a_{k-a}a_{l-a}a_{d-k-l+a}.
}
\tag{3}
$$

This matrix is positive definite because evaluation onto degree-$d$ symmetric polynomials in two variables is surjective.

## Finite Whittaker Gram matrix

The normalized finite functional on the ratio $z=X_1/X_2$ is

$$
\mathcal T_{2,p}(F)=\frac{(p;p)_\infty}{2}
\operatorname{CT}_z F(z)(z;p)_\infty(z^{-1};p)_\infty.
$$

Jacobi's triple product gives the exact Fourier coefficient

$$
w_n=\frac{(-1)^n}{2}
\left(p^{n(n-1)/2}+p^{n(n+1)/2}\right),\qquad n\ge0,
\tag{4}
$$

with $w_{-n}=w_n$ and $w_0=1$. Put $S_k=\{k,d-k\}$ as a set, so a repeated central exponent is included once. The finite monomial Gram is

$$
\boxed{B_{kl}=\sum_{i\in S_k}\sum_{j\in S_l}w_{|i-j|}.}
\tag{5}
$$

Let $J$ be the diagonal unitary matrix whose entry on the stable power-sum basis vector indexed by $\nu$ is $\prod_{m\in\nu}(1-p^m)/|1-p^m|$. Equation (1) and the finite bilinear form imply

$$
D_2=J^{-1}E^TBE.
$$

If $G=LL^T$ is its real Cholesky factorization, then $E=LU$ with $UU^T=1$. Multiplication by $J^{-1}$ preserves the positive Hilbert norm, and the nonzero singular values of $U^T(L^TBL)U$ are those of $L^TBL$. Therefore

$$
\boxed{\|D_2|_{\Lambda_d}\|_+=\|L^TBL\|_2.}
\tag{6}
$$

The full degree-$d$ stable space is represented by (6); there is no partition truncation. This avoids constructing and inverting a poorly conditioned complex Whittaker basis.

## Numerical result

The [implementation](whittaker-rank-two-gram-32.py) constructs (2)–(6) in arbitrary precision before taking the largest singular value in double precision. The [high-degree data](whittaker-rank-two-gram-high-32.json) use 70 decimal digits for the Gram computation. A [100-digit repetition](whittaker-rank-two-gram-check-32.json) agrees at every printed digit of the largest norms in the overlapping sample, including degree $200$.

| Degree $d$ | Matrix dimension | $\|D_2|_{\Lambda_d}\|_+$ | Degree root |
| --- | --- | --- | --- |
| 6 | 4 | 54.9920111 | 1.950069 |
| 12 | 7 | 934.071667 | 1.768201 |
| 18 | 10 | 14507.1390 | 1.702939 |
| 30 | 16 | 1055680.56 | 1.587758 |
| 40 | 21 | 10447140.2 | 1.497873 |
| 60 | 31 | 99046985.7 | 1.359139 |
| 80 | 41 | 201976109 | 1.270037 |
| 100 | 51 | 242039702 | 1.212939 |
| 150 | 76 | 261043180 | 1.137919 |
| 200 | 101 | 266211589 | 1.101859 |

The [weighted sample](whittaker-rank-two-gram-weighted-32.json) covers every degree from $0$ through $100$ and finds

$$
\max_{0\le d\le100}(6/7)^d\|D_2|_{\Lambda_d}\|_+
=22826.8460049\ldots,
\qquad d=43.
\tag{7}
$$

Thus any estimate $\|D_N|_{\Lambda_d}\|_+\le C_0\kappa^d$ with $\kappa\le7/6$ would need $C_0\ge22826.8460\ldots$ already at rank two. This is a numerical lower constraint on the constant, not evidence against existence of such a constant. The sample cannot exclude larger weighted maxima at untested degrees or ranks.

For comparison, rank one has the exact norm $\|D_1|_{\Lambda_d}\|_+=a_d$. Its sampled weighted maximum through degree $1000$ is $119.5692055\ldots$ at $d=10$, and

$$
\lim_{d\to\infty}a_d
=\exp\sum_{m\ge1}\frac{|1-p^m|^{-1}-1}{m}
=808.510023246967\ldots.
\tag{8}
$$

The limit follows by writing $A(t)=(1-t)^{-1}\exp\sum_m(|1-p^m|^{-1}-1)t^m/m$; the remaining factor is analytic on a disk larger than the unit disk.

The independent [operator-norm obstruction](one-nome-whittaker-norm-obstruction-32.md) proves boundedness in degree at every fixed rank and the lower bound

$$
\liminf_{k\to\infty}\|D_2|_{\Lambda_{2k}}\|_+
\ge\frac{e^{4\mathfrak A(p)}}{|(p;p)_\infty|}
=272590632.5858105\ldots,
\qquad
\mathfrak A(p)=\sum_{m\ge1}\frac{|1-p^m|^{-1}-\Re(1-p^m)^{-1}}m.
\tag{9}
$$

The degree-$200$ value is approximately $97.66\%$ of this lower bound on the large-degree limit inferior. The numerical trend is consistent with the analytic bound, but equality in that bound is not established here.

## Check and limitation

At a real nome $p\in(0,1)$ the stable bilinear metric is positive, and the Whittaker basis is orthogonal in that metric. Consequently the exact benchmark is

$$
\|D_2|_{\Lambda_d}\|_+=\frac{1}{(p;p)_{\lfloor d/2\rfloor}}.
\tag{10}
$$

The [real-nome check](whittaker-rank-two-gram-real-check-32.json) verifies (9) at $p=1/2$ and degrees $0,1,2,6,12,20,40$, with relative error below $2.5\times10^{-16}$. The complex target also gives the required identities $D_2=1$ in degrees $0$ and $1$.

The earlier [full Schur-space calculation](whittaker-operator-norm-32.py) agrees at low degrees, but its double-precision identity residual deteriorates to order one by degree $18$. Its higher-degree data, especially for ranks above two, are exploratory and should not be used as validated norm values. The direct Gram reduction supersedes its rank-two values. The separate [Sage source](whittaker-power-basis-32.sage) is an abandoned exact-basis construction and has no completed output data.

Equation (6) is an exact analytic identity; the tables use ordinary floating-point singular values after the high-precision matrix calculation. They are stability-checked numerical results, not rigorous enclosures. Fixed-rank norms and their apparent plateau do not establish a bound uniform in both $N$ and $d$, nor do they establish confinement of the complete index.

To reproduce the main precision check:

```sh
uv run --with mpmath --with numpy --with scipy --with gmpy2 research/n4-sym-index-dressed-entropy/work/whittaker-rank-two-gram-32.py --degrees 0 1 2 6 12 18 30 40 50 60 100 200 --dps 100 --output research/n4-sym-index-dressed-entropy/work/whittaker-rank-two-gram-check-32.json
```
