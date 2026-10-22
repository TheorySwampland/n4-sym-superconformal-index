# A full-source moment operator on the compact strip

Date: 2026-10-22. The complete affine source has an exact complex-Gaussian representation inside the compact-strip moment determinant. A balanced factorization makes its infinite collection of auxiliary fields converge uniformly, with integrable domination at every fixed rank. The two binary lifts remain inside each one-particle moment, including their affine marks. The main functional is the full cube with its center factor retained; a trace-zero slice is a separately labeled variant. These deductions await independent review.

The pair factorization and marked rank identity are already proved in [the exact affine pair form](finite-beta-affine-pair-normal-form.md), equations (23)--(25). The new construction below supplies an infinite-mode determinant interface for that source. It does not give positivity, a rank-uniform perturbative estimate, or a lower bound for the signed integral.

The compact Gaussian moment and its endpoint flow are developed in [the full-strip Fresnel calculation](finite-beta-full-strip-fresnel-endpoint.md). The complementary [source-transfer calculation](finite-beta-full-strip-source-transfer.md) gives deterministic cutoff control for the signed full-strip problem. Neither base calculation is replaced by a completed Gaussian contour here.

## Full cube functional

Let \(K\) denote the number of coordinates and retain the physical regulator \(\delta_N=\beta/N^2\) in all coefficients. The rank \(K\) need not be identified with the regulator label \(N\) in the formulas. Write

$$
e_m(x)=e^{2\pi imx},\qquad
P_m=\sum_{j=1}^K e_m(x_j),\qquad
X_m=\sum_{j=1}^K x_j e_m(x_j),\qquad S=\sum_jx_j.
\tag{1}
$$

The known affine pair identity gives the source

$$
\mathcal S_\delta(\mathbf x)=
\sum_{m\ge1}\left[
C_m(X_mP_{-m}-P_mX_{-m})
+V_m(P_mP_{-m}-K)\right].
\tag{2}
$$

Let \(\mathcal S_{\delta,M}\) truncate (2) at \(m=M\), and define

$$
\mathcal V(\mathbf x)=
\prod_{i<j}(2\sin\pi(x_i-x_j))^2.
\tag{3}
$$

The reduced full-strip functional is

$$
\boxed{
Z_{K,M}^{\rm cube}
=\frac1{K!}\int_{[-1,1]^K}
\mathcal V(\mathbf x)
e^{i\pi(K\sum_jx_j^2-S^2)}
e^{\mathcal S_{\delta,M}(\mathbf x)}\,d^Kx.}
\tag{4}
$$

Multiplication by the known scalar \(c_\delta^{K(K-1)/2}\), where \(c_\delta=\exp(2S_\delta-i\pi/6)\), restores the pair normalization. Any additional physical tangent and fugacity factors are unchanged. In particular, the factor \(e^{-i\pi S^2}\) in (4) is retained.

The Fourier coefficients satisfy the uniform geometric estimate

$$
|C_m|+|V_m|\le D_\beta\frac{\epsilon^m}{m},
\qquad \epsilon=e^{-\pi\sqrt{15}/2}<1,
\qquad 0\le\delta\le\beta.
\tag{5}
$$

The marks \(X_m\) depend on the actual lift \(x_j\); they are not periodic functions of the folded point.

## Finite-mode auxiliary identity

For each mode, set

$$
\mathbf A_m=\binom{P_m}{X_m},\qquad
\mathbf B_m=\binom{P_{-m}}{X_{-m}},\qquad
\mathsf K_m=
\begin{pmatrix}
V_m&-C_m\\
C_m&0
\end{pmatrix}.
\tag{6}
$$

Then the nonconstant part of (2) is \(\sum_m\mathbf A_m^{\mathsf T}\mathsf K_m\mathbf B_m\). This is a complex bilinear form, with transpose rather than Hermitian transpose.

Choose

$$
d_m=|V_m|+2|C_m|.
\tag{7}
$$

Modes with \(d_m=0\) are omitted. Let \(\zeta_m,\chi_m\) be independent standard circular complex Gaussians, normalized by
\(\mathbb E\zeta_m\overline{\zeta_n}=\mathbb E\chi_m\overline{\chi_n}=\delta_{mn}\).
Define the four auxiliary fields

$$
\begin{aligned}
s_m^+&=\sqrt{d_m}\,\zeta_m,&
t_m^+&=\sqrt{d_m}\,\chi_m,\\
s_m^-&=\frac{V_m\overline{\zeta_m}+C_m\overline{\chi_m}}{\sqrt{d_m}},&
t_m^-&=-\frac{C_m\overline{\zeta_m}}{\sqrt{d_m}}.
\end{aligned}
\tag{8}
$$

Here \(\sqrt{d_m}\) is the nonnegative real square root; no square root of a complex physical coefficient is required. Put

$$
g_M(x)=
\sum_{m=1}^M
\left[(s_m^++xt_m^+)e_m(x)
+(s_m^-+xt_m^-)e_{-m}(x)\right].
\tag{9}
$$

The elementary circular-Gaussian identity
\(\mathbb E e^{a\zeta+b\bar\zeta}=e^{ab}\), for arbitrary complex \(a,b\), proves

$$
\boxed{
e^{\mathcal S_{\delta,M}(\mathbf x)}
=e^{-K\sum_{m\le M}V_m}\,
\mathbb E\exp\!\left[\sum_{j=1}^K g_M(x_j)\right].}
\tag{10}
$$

The positive Gaussian probability measure in this formula does not make the insertion or the determinant positive. Their coefficients and values remain complex.

## All-lift moment

For a real center variable \(\lambda\), define

$$
m_n(\lambda;g_M)
=\int_{-1}^1
e^{i\pi Kx^2+2\pi i(n+\lambda)x+g_M(x)}\,dx,
\qquad n\in\mathbb Z.
\tag{11}
$$

At deterministic source fields, write

$$
\mathfrak s_M(q)=\sum_{m\le M}(s_m^+e_m(q)+s_m^-e_{-m}(q)),
\qquad
\mathfrak t_M(q)=\sum_{m\le M}(t_m^+e_m(q)+t_m^-e_{-m}(q)).
\tag{12}
$$

Folding \(x=q-\eta\), \(0\le q\le1\), \(\eta=0,1\), yields the exact one-particle formula

$$
\boxed{
\begin{aligned}
m_n(\lambda;s,t)
={}&\int_0^1 e^{2\pi inq}
e^{i\pi Kq^2+2\pi i\lambda q+\mathfrak s_M(q)+q\mathfrak t_M(q)}\\
&\times
\left[
1+e^{i\pi K(1-2q)-2\pi i\lambda-\mathfrak t_M(q)}
\right]dq.
\end{aligned}}
\tag{13}
$$

Thus a determinant of these moments already sums every one of the \(2^K\) binary lift choices. The term \(-\mathfrak t_M(q)\) inside the bracket is the affine lift correction. Replacing the mark \(x\) by \(q\), or omitting the center factor \(e^{-2\pi i\lambda}\) in that bracket, changes the original integral.

The usual two Vandermonde determinants give

$$
\frac1{K!}\int_{[-1,1]^K}
\mathcal V(\mathbf x)
\prod_{j=1}^K
e^{i\pi Kx_j^2+2\pi i\lambda x_j+g_M(x_j)}
\,d^Kx
=\det_{0\le a,b<K}[m_{a-b}(\lambda;g_M)].
\tag{14}
$$

The matrix remains Toeplitz in its integer indices; its one-particle weight includes both the center variable and the actual affine marks.

## Full center retained

Using the compact-cube Fresnel identity for the factor \(e^{-i\pi S^2}\) gives

$$
\boxed{
\begin{aligned}
Z_{K,M}^{\rm cube}
={}&e^{-K\sum_{m\le M}V_m}e^{-i\pi/4}\\
&\times\lim_{\alpha\downarrow0}
\int_{\mathbb R}e^{i\pi\lambda^2-\alpha\lambda^2}
\mathbb E\det[m_{a-b}(\lambda;g_M)]\,d\lambda.
\end{aligned}}
\tag{15}
$$

The integral is Abel regularized, as displayed. Formula (15) concerns the entire cube, rather than the coefficient at center zero.

For later limit arguments it is useful to retain the evaluated regularized center kernel:

$$
\begin{aligned}
\mathcal K_\alpha(S)
&=e^{-i\pi/4}
\int_{\mathbb R}
e^{-(\alpha-i\pi)\lambda^2+2\pi i\lambda S}\,d\lambda\\
&=e^{-i\pi/4}
\sqrt{\frac{\pi}{\alpha-i\pi}}\,
\exp\!\left[-\frac{\pi^2S^2}{\alpha-i\pi}\right].
\end{aligned}
\tag{16}
$$

The square root is continued from \(\alpha>0\). For real \(S\), \(|\mathcal K_\alpha(S)|\le1\), and it converges uniformly on every compact \(S\)-interval to \(e^{-i\pi S^2}\). This uniform bound allows the source cutoff to be removed without invoking absolute convergence of the unregularized \(\lambda\)-integral.

## Differential-operator version

Let the four fields in (12) be independent complex variables and put

$$
\mathcal D_M=
\sum_{m=1}^M
\left[
V_m\partial_{s_m^+}\partial_{s_m^-}
+C_m\left(
\partial_{t_m^+}\partial_{s_m^-}
-\partial_{s_m^+}\partial_{t_m^-}
\right)
\right].
\tag{17}
$$

Then the determinant source in (15) can equivalently be written

$$
\boxed{
\mathbb E\det[m_{a-b}(\lambda;g_M)]
=
\left.
e^{\mathcal D_M}
\det[m_{a-b}(\lambda;s,t)]
\right|_{s=t=0}.}
\tag{18}
$$

This exponential series converges absolutely at fixed \(K,M,\lambda\). Indeed, after (14), each derivative is multiplication by one of the bounded quantities \(P_{\pm m},X_{\pm m}\); the \(r\)-th operator term is bounded by a constant to the power \(r\), divided by \(r!\), under the compact integral. Thus (18) is more than a formal manipulation of source variables.

## Infinite-mode construction

The balancing in (8) is important for this step. Both sides of each Gaussian pairing have coefficients of size \(O(\sqrt{d_m})\), and (5) implies

$$
\sum_{m\ge1}\sqrt{d_m}<\infty,\qquad
\sum_{m\ge1}d_m<\infty.
\tag{19}
$$

For real \(|x|\le1\), one may bound the whole auxiliary field by

$$
|g_M(x)|\le
Y:=3\sum_{m\ge1}\sqrt{d_m}(|\zeta_m|+|\chi_m|).
\tag{20}
$$

This random variable is finite almost surely. Moreover,

$$
\boxed{\mathbb E e^{tY}<\infty\quad\text{for every fixed }t<\infty.}
\tag{21}
$$

For example, the exponential moment of a Rayleigh variable satisfies
\(\log\mathbb E e^{s|\zeta|}\le c_1s+c_2s^2\) for \(s\ge0\). Independence, followed by (19), proves (21). The same argument using the uniform upper bound in (5) gives a dominating random variable independent of \(0\le\delta\le\beta\).

Consequently \(g_M\) converges almost surely uniformly on \([-1,1]\) to a continuous field \(g_\infty\). It also converges normally, with every fixed derivative, on each compact rectangle

$$
|\operatorname{Re}x|\le1,\qquad
|\operatorname{Im}x|\le\sigma<\frac{\sqrt{15}}8.
\tag{22}
$$

Indeed, the additional mode factor is at most \(e^{2\pi m\sigma}\), which is dominated by the geometric decay of \(\sqrt{d_m}\). This is a strict subdomain of the pair identity's analytic strip for differences.

Equation (14), the compact domain, and (20) bound the determinant by a fixed rank-dependent constant times \(e^{KY}\), uniformly in real \(\lambda\). The same bound controls the difference under \(g_M\to g_\infty\). Dominated convergence therefore gives the moment-determinant expectation uniformly in real \(\lambda\), at every fixed \(K\). The convergence and domination are also uniform in the physical regulator range.

For \(\alpha>0\), this proves convergence under the regularized integral in (15). Equation (16), applied before the compact integration, then proves that the limits \(M\to\infty\) and \(\alpha\downarrow0\) commute. Hence the exact full-source result is

$$
\boxed{
\begin{aligned}
Z_K^{\rm cube}
={}&e^{-K\sum_{m\ge1}V_m}e^{-i\pi/4}\\
&\times\lim_{\alpha\downarrow0}
\int_{\mathbb R}e^{i\pi\lambda^2-\alpha\lambda^2}
\mathbb E\det[m_{a-b}(\lambda;g_\infty)]\,d\lambda.
\end{aligned}}
\tag{23}
$$

The corresponding infinite differential operator is defined by the justified limit of (18). No claim is made that an unqualified infinite differential exponential acts on arbitrary entire functions.

## Trace-zero variant

For the separately defined slice

$$
Z_K^0=
\frac1{K!}\int_{[-1,1]^K}
\delta\!\left(\sum_jx_j\right)
\mathcal V(\mathbf x)e^{i\pi K\sum_jx_j^2}
e^{\mathcal S_\delta(\mathbf x)}\,d^Kx,
\tag{24}
$$

the analogous identity is

$$
\boxed{
Z_K^0=
e^{-K\sum_{m\ge1}V_m}
\lim_{\alpha\downarrow0}
\int_{\mathbb R}e^{-\alpha\lambda^2}
\mathbb E\det[m_{a-b}(\lambda;g_\infty)]\,d\lambda.}
\tag{25}
$$

The measure in (24) is \(d^{K-1}x\) after eliminating \(x_K=-\sum_{j<K}x_j\), equivalently the induced Euclidean hyperplane measure divided by \(\sqrt K\). Its constraint is on the actual lifts \(q_j-\eta_j\).

The regularized delta kernel is
\(\sqrt{\pi/\alpha}\,e^{-\pi^2S^2/\alpha}\).
Its integral in any one coordinate is at most one. Integrating that coordinate first bounds the remaining compact integral by a rank-dependent constant times \(e^{KY}\), uniformly in \(\alpha\). This gives the same commuting-limit justification for (25). The trace-zero functional is not substituted for the full cube (23).

## Scope

The construction retains every physical mode, both binary lifts, the affine marks, and the center of the full compact strip. Its convergence is uniform on the compact integration domain at fixed rank. The domination constants can grow with \(K\); in particular the source envelope on this domain is of order \(K^2\epsilon\), not uniformly small in rank.

The determinant and its Gaussian average are complex. The representation therefore gives no positivity or noncancellation theorem. It is an exact interface for a further signed estimate, while physical outer-seam completion remains a separate contour question.
