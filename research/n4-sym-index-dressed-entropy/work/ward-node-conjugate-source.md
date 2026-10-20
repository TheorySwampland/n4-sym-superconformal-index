# Complete source on the conjugate parameter slice

Date: 2026-10-20. On the full conjugate slice \(u=\overline q\), \(|q|<1\), the original node source is positive semidefinite in the Schur basis. Its thermal trace has an exact one-matrix integral and a rank-independent Gaussian bound. This gives \(\exp(O(\sqrt r))\) operator growth uniformly in native rank, including the regime \(N\asymp\sqrt r\), throughout every strict conjugate disk. The completed numerator then has source base \(2+\varepsilon\), with a rank-independent prefactor. These are bounds for evaluated matrices, not for the joint coefficient majorant at independent \(q,u\). The derivation below awaits independent review.

## Source and positivity

Use the original source from [the boundary channel](ward-node-boundary-channel.md):

\[
\begin{aligned}
P_N(F,G;q,u)
&=\mathbb E_{U(N)}
\operatorname{Exp}\!\left[
(q+u-qu)ZZ^{-1}
+(1-u)FZ+(1-q)GZ^{-1}
\right],\\
\Phi_N(F,G;q,u)
&=\operatorname{Exp}[-FG]P_N(F,G;q,u).
\end{aligned}
\tag{1}
\]

Let \(P_{N,r}\) and \(\Phi_{N,r}\) denote the bidegree-\((r,r)\) coefficient matrices in the orthonormal Schur basis. Set
\[
u=\overline q,\qquad
d_m(q)=|1-q^m|^2,\qquad
c_m(q)=1-d_m(q)=2\Re(q^m)-|q|^{2m}.
\tag{2}
\]
All \(d_m\) are strictly positive. Some \(c_m\) can be negative.

The background weight
\[
W_N(Z;q)
=\exp\!\left(
\sum_{m\ge1}\frac{c_m(q)}m|p_m(Z)|^2
\right)
\tag{3}
\]
is real and positive. In the Schur expansion of (1), the two source factors are complex conjugates:
\[
(P_{N,r})_{\alpha\beta}
=\mathbb E_{U(N)}
W_N(Z;q)\,
s_\alpha[(1-\overline q)Z]\,
\overline{s_\beta[(1-\overline q)Z]}.
\tag{4}
\]
Consequently
\[
\boxed{P_{N,r}(q,\overline q)\succeq0.}
\tag{5}
\]
This argument uses the actual Haar integral. It does not require nonnegative \(c_m\) or a completely positive channel at complex time.

## Exact thermal trace

For \(0\le t<1\), define
\[
\mathcal T_N(t;q)
=\sum_{r\ge0}t^r\operatorname{Tr}P_{N,r}(q,\overline q).
\tag{6}
\]
Each coefficient is nonnegative by (5). The Schur Cauchy identity in (4) gives
\[
\sum_\alpha
t^{|\alpha|}
\left|s_\alpha[(1-\overline q)Z]\right|^2
=
\exp\!\left(
\sum_{m\ge1}\frac{t^m d_m(q)}m|p_m(Z)|^2
\right).
\tag{7}
\]
Every summand on the left is nonnegative. Tonelli's theorem therefore permits the sum and Haar integral to be interchanged. Combining (2), (3), and (7) gives the exact identity
\[
\boxed{
\mathcal T_N(t;q)
=\mathbb E_{U(N)}
\exp\!\left[
\sum_{m\ge1}
\frac{1-(1-t^m)d_m(q)}m|p_m(Z)|^2
\right].
}
\tag{8}
\]
For fixed \(N\), the exponent converges absolutely: its coefficients are \(O(|q|^m+t^m)\), and \(|p_m(Z)|\le N\). Thus (8) is finite for every \(t<1\).

## Gaussian domination

The following scalar comparison will be used after replacing only negative mode coefficients by zero. For a nonnegative summable sequence \(b_m<1\),
\[
\mathbb E_{U(N)}
\exp\!\left(\sum_{m\ge1}\frac{b_m}m|p_m(Z)|^2\right)
\le\prod_{m\ge1}(1-b_m)^{-1}.
\tag{9}
\]
To see this, expand the exponential into nonnegative monomials. The Haar inner product is the Hall inner product followed by the orthogonal Schur projection onto \(\ell(\lambda)\le N\); hence
\[
\mathbb E_{U(N)}|p_\nu(Z)|^2\le z_\nu.
\]
Summation gives (9), or equivalently the independent complex Gaussian integral with variances \(m\). This is the same comparison used in [the accretive source estimate](ward-node-accretive-source.md#haar-to-hall-domination).

In (8), put
\[
b_m(t,q)=
\max\{0,\,1-(1-t^m)d_m(q)\}.
\tag{10}
\]
Then \(0\le b_m<1\), and the sequence is summable for \(t<1\). The integrand in (8) is at most the integrand with these nonnegative coefficients. Moreover
\[
\begin{aligned}
(1-b_m)^{-1}
&=\frac1{\min\{1,(1-t^m)d_m\}}\\
&\le\frac{\max\{1,d_m^{-1}\}}{1-t^m}.
\end{aligned}
\tag{11}
\]
Define
\[
C(q)=\prod_{m\ge1}\max\{1,|1-q^m|^{-2}\}.
\tag{12}
\]
The product is finite. Uniformly on \(|q|\le Q<1\),
\[
1\le C(q)
\le C_Q:=
\prod_{m\ge1}(1-Q^m)^{-2}<\infty.
\tag{13}
\]
Equations (8)–(13) prove
\[
\boxed{
\mathcal T_N(t;q)
\le C(q)\prod_{m\ge1}(1-t^m)^{-1}
\le C_Q\prod_{m\ge1}(1-t^m)^{-1},
\qquad |q|\le Q<1.
}
\tag{14}
\]
The bound is uniform in \(N\). Negative \(c_m\) cause no difficulty here: the thermal insertion is retained before the positive-part comparison, so the denominator in (11) contains the exact factor \(1-t^m\).

## Degree estimate

Positivity of the coefficient in (6) and of the matrix in (5) gives
\[
\|P_{N,r}(q,\overline q)\|_{\mathrm{op}}
\le\operatorname{Tr}P_{N,r}(q,\overline q)
\le t^{-r}\mathcal T_N(t;q).
\tag{15}
\]
Put \(t=e^{-h}\), \(h>0\). The elementary partition-product estimate is
\[
\begin{aligned}
\log\prod_{m\ge1}(1-e^{-hm})^{-1}
&=\sum_{k\ge1}\frac1{k(e^{hk}-1)}\\
&\le\frac1h\sum_{k\ge1}\frac1{k^2}
=\frac{\pi^2}{6h}.
\end{aligned}
\tag{16}
\]
For \(r\ge1\), choose \(h=\pi/\sqrt{6r}\). Equations (14)–(16) yield
\[
\boxed{
\|P_{N,r}(q,\overline q)\|_{\mathrm{op}}
\le
C_Q\exp\!\left(\pi\sqrt{\frac{2r}{3}}\right),
\qquad |q|\le Q<1,\quad N\ge0,\quad r\ge1.
}
\tag{17}
\]
The vacuum obeys the same bound with the exponential replaced by one, by taking \(t=0\) in (14). Thus the estimate is uniform in every relation between \(N\) and \(r\), including \(N\asymp\sqrt r\).

The pointwise thermal inequality (14) does not imply the coefficientwise inequality \(\operatorname{Tr}P_{N,r}\le C_Qp(r)\). Estimate (17) uses the valid coefficient bound (15) and an optimized radius.

## Completed numerator

The degree-\((k,k)\) coefficient of \(\operatorname{Exp}[-FG]\) is the transpose-permutation Schur matrix, multiplied by \((-1)^k\). The squared operator norm of the degree-\(r\) Littlewood–Richardson multiplication map is \(\binom rk\), as used in [the enlarged-source estimate](ward-node-enlarged-littlewood-source.md). Hence
\[
\begin{aligned}
\|\Phi_{N,r}(q,\overline q)\|_{\mathrm{op}}
&\le
\sum_{k=0}^r\binom rk
\|P_{N,r-k}(q,\overline q)\|_{\mathrm{op}}\\
&\le
C_Q\,2^r
\exp\!\left(\pi\sqrt{\frac{2r}{3}}\right).
\end{aligned}
\tag{18}
\]
In particular, every fixed \(L>2\) admits a finite constant \(A_{Q,L}\), independent of \(N,r\), such that
\[
\boxed{
\|\Phi_{N,r}(q,\overline q)\|_{\mathrm{op}}
\le A_{Q,L}L^r,
\qquad |q|\le Q<1,\quad N,r\ge0.
}
\tag{19}
\]
These are norms of the evaluated signed matrices. No entrywise absolute Taylor coefficients have been introduced.

## Rank monotonicity fails

Positivity does not make \(P_N\) monotone in \(N\), even on a real negative conjugate slice and in positive source degree.

The exact one-letter formula from [the row source](ward-node-row-source.md#two-one-letter-sources-and-pole-recursion) gives, in degree one,
\[
P_{1,1}=1-qu,\qquad
P_{2,1}=(1-qu)\bigl(Z_1+qu\bigr),
\qquad
Z_1=\frac{1-qu}{(1-q)(1-u)}.
\tag{20}
\]
At \(q=u=-a\), \(0<a<1\), these are scalar matrices and
\[
\boxed{
P_{2,1}(-a,-a)-P_{1,1}(-a,-a)
=-a(a+2)(1-a)^2<0.
}
\tag{21}
\]
Since \(P_{0,1}=0<P_{1,1}\), there is no monotonicity in the opposite direction either. The vacuum already gives the simpler failure
\[
Z_1(q,\overline q)-Z_0
=\frac{2(\Re q-|q|^2)}{|1-q|^2}.
\tag{22}
\]
The bound (17) uses neither rank monotonicity nor monotone convergence to the stable source.

## Scope

This note proves a subexponential source-degree bound for the complete original matrix and a source base \(2+\varepsilon\) for its completed numerator on every strict conjugate disk, with no native-rank cost. It does not establish a bound independent of source degree, nor exclude such a bound.

The diagonal positivity (5) is not a positive-definite kernel assertion in independent \(q,u\). In particular, the original background contains the negative mixed term \(-q^mu^m\). An off-diagonal Cauchy–Schwarz or polarization argument requires additional structure and cannot be inferred from (5) or (14). The independent-parameter coefficient-majorant estimate remains open outside the already established accretive domain and linear-rank regime.
