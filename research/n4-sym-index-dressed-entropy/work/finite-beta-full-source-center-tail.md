# A center tail bound with the complete physical source

Date: 2026-10-22. The complete affine \(h,v\) source admits a rank-uniform absolute center-tail estimate on the original finite strip. The proof moves the coupled source through a fixed analytic rectangle and keeps every horizontal and vertical endpoint population. It does not treat the source as a perturbation small in rank.

For the reduced full-source functional \(D_{K,\delta}\) defined below, \(K\ge2\), and the entire physical regulator interval \(0\le\delta\le\beta\),

$$
\boxed{
\int_{|\xi|\ge4K}|D_{K,\delta}(\xi)|\,d\xi
\le4(K+1)2^K e^{-\gamma_*K^2},
\qquad \gamma_*=0.4527176\ldots>\frac9{20}.
}
\tag{1}
$$

Consequently the full-source center integral is ordinarily absolutely convergent after the source has been included. A finite transfer-determinant formula represents all remaining center cells with the error (1). This transfers a complete center-domain reduction to the actual source; it does not prove a signed lower bound for the retained integral.

The scalar pair factor and oriented strip measure are restored unchanged. This note concerns the all-strip population, which is not identified with the full physical cycle containing caps. These deductions await independent review.

## Actual source and analytic rectangle

Retain the ambient physical rank \(N\) through \(\delta=\delta_N=\beta/N^2\), even if the number \(K\) of moving coordinates differs from \(N\). Put

$$
\beta=\frac{\pi}{\sqrt{15}},\qquad
\epsilon=e^{-\pi\sqrt{15}/2},\qquad \sigma=\frac18.
$$

The complete reduced source is

$$
\begin{aligned}
\mathcal S_\delta(\mathbf u)
&=\sum_{m\ge1}\left[
C_m(X_mP_{-m}-P_mX_{-m})
+V_m(P_mP_{-m}-K)\right],\\
P_m&=\sum_j e^{2\pi imu_j},\qquad
X_m=\sum_j u_j e^{2\pi imu_j}.
\end{aligned}
\tag{2}
$$

The [full-source coefficient estimate](finite-beta-full-strip-source-transfer.md) proves, uniformly for \(0\le\delta\le\beta\),

$$
|C_m|\le1.027\,\frac{\epsilon^m}{m},
\qquad
|V_m|\le6.4\,\frac{\epsilon^m}{m}.
\tag{3}
$$

No coefficient is replaced by its zero-regulator value. The [affine pair factorization](finite-beta-affine-pair-normal-form.md) is holomorphic for pair differences satisfying \(|\operatorname{Im}(u_i-u_j)|<\sqrt{15}/4\), which includes every product contour below.

Let

$$
\mathcal R_\sigma
=\{u:-1\le\operatorname{Re}u\le1,\ 0\le\operatorname{Im}u\le\sigma\},
\qquad q_\sigma=\epsilon e^{2\pi\sigma}.
$$

For \(u_i,u_j\in\mathcal R_\sigma\), write \(d=u_i-u_j\). Their contribution to (2) is
\(\sum_{m\ge1}[C_md(e^{2\pi imd}-e^{-2\pi imd})+V_m(e^{2\pi imd}+e^{-2\pi imd})]\).
Since \(|d|\le2+\sigma\), (3) gives

$$
\boxed{
|\mathcal S_\delta(\mathbf u)|
\le A_\sigma\binom K2,\qquad
A_\sigma=
2\bigl[(2+\sigma)1.027+6.4\bigr]
[-\log(1-q_\sigma)]
<0.086044.
}
\tag{4}
$$

The source series converges normally on a larger rectangle. Deformation within \(\mathcal R_\sigma^K\) is therefore justified for the complete coupled source. Vector collisions are zeros, not poles.

Define

$$
\begin{aligned}
D_{K,\delta}(\xi)
&=\frac1{K!}\int_{[-1,1]^K}
\mathcal V(\mathbf u)
e^{i\pi K\sum_j u_j^2+2\pi i\xi\sum_j u_j}
e^{\mathcal S_\delta(\mathbf u)}\,d^K u,\\
\mathcal V(\mathbf u)
&=\prod_{i<j}(2\sin\pi(u_i-u_j))^2,\qquad
E_{K,\delta}(\xi)=e^{i\pi\xi^2}D_{K,\delta}(\xi).
\end{aligned}
\tag{5}
$$

The physical scalar \(c_\delta^{K(K-1)/2}\) is not included in (5). It multiplies the full integral and its error when restored. Reflection \(\mathbf u\mapsto-\mathbf u\) preserves (2), the Gaussian, and the vector factor. Thus \(D_{K,\delta}\) and \(E_{K,\delta}\) are even on the real FI line.

## Keeping every endpoint population

For \(\xi>K\), put \(d_\xi=\xi-K\) and \(a_\xi=2\pi d_\xi>0\). Move each real segment to the top of \(\mathcal R_\sigma\), retaining its two vertical sides with their contour signs. A term with \(r\) top segments has \(L=K-r\) vertical segments. For \(u=x+iy\in\mathcal R_\sigma\),

$$
\left|e^{i\pi Ku^2+2\pi i\xi u}\right|
=e^{-2\pi(Kx+\xi)y}
\le e^{-a_\xi y}.
\tag{6}
$$

A top segment therefore contributes \(e^{-a_\xi\sigma}\) and has length \(2\). Each vertical coordinate is \(u=\pm1+iy\), with \(0\le y\le\sigma\).

Set \(B_\sigma=4e^{2\pi\sigma}\) and \(C_\sigma=4\pi^2e^{2\pi\sigma}=\pi^2B_\sigma\). Any pair in the rectangle has vector modulus at most \(B_\sigma\). If both coordinates are vertical, their real difference is an even integer, so

$$
|2\sin\pi(u_i-u_j)|^2
=4\sinh^2\!\bigl(\pi(y_i-y_j)\bigr)
\le C_\sigma(y_i-y_j)^2.
\tag{7}
$$

This endpoint Vandermonde retains a quadratic zero between every pair of vertical particles, including particles on opposite sides.

The positive Laguerre integral is

$$
\int_{[0,\infty)^L}
e^{-a\sum_i y_i}\prod_{i<j}(y_i-y_j)^2\,d^L y
=L!\left[\prod_{j=0}^{L-1}(j!)^2\right]a^{-L^2}.
\tag{8}
$$

Andréief reduces (8) to the determinant of \([(j+k)!a^{-j-k-1}]\); elimination of this factorial moment matrix gives the product. The empty integral and product at \(L=0\) are one.

Apply (4), (6), and (7), and extend the vertical variables to \([0,\infty)^L\) only in the positive majorant. The choices of top coordinates, the two vertical sides, the top lengths, and \(1/K!\) give \(\binom Kr2^L2^r/K!=2^K/(r!L!)\). Equation (8) cancels \(L!\). Therefore

$$
\boxed{
\begin{aligned}
|D_{K,\delta}(\xi)|
\le{}&2^K e^{A_\sigma\binom K2}B_\sigma^{\binom K2}\\
&\times\sum_{r=0}^K
\frac{e^{-a_\xi\sigma r}}{r!}\,
\pi^{L(L-1)}
\left[\prod_{j=0}^{L-1}(j!)^2\right]
a_\xi^{-L^2},
\qquad L=K-r.
\end{aligned}
}
\tag{9}
$$

Every horizontal and vertical population appears in (9). The complete source stays in the common envelope (4).

## A uniform linear center cutoff

Using \(\prod_{j=0}^{L-1}(j!)^2\le K^{L^2}\) and \(a_\xi=2\pi d_\xi\) in (9) gives

$$
|D_{K,\delta}(\xi)|
\le2^K e^{c_\sigma K^2}
\sum_{r=0}^K\frac{e^{-2\pi\sigma d_\xi r}}{r!}
\left(\frac K{2d_\xi}\right)^{(K-r)^2},
\qquad
c_\sigma=\frac{A_\sigma+\log B_\sigma}{2}.
\tag{10}
$$

At \(\xi=4K\), one has \(d_\xi=3K\). Put \(a_0=\log6\) and \(b_0=6\pi\sigma=3\pi/4\). Minimizing a scalar convex quadratic yields

$$
a_0(K-r)^2+b_0Kr
\ge\left(b_0-\frac{b_0^2}{4a_0}\right)K^2,
\qquad 0\le r\le K,
\tag{11}
$$

where \(b_0<2a_0\). The positive constant in (1) is

$$
\boxed{
\gamma_*=
\frac{3\pi}4-\frac{(3\pi/4)^2}{4\log6}
-\frac{A_\sigma+\log4+2\pi\sigma}{2}
=0.4527176\ldots>\frac9{20}.
}
\tag{12}
$$

For instance, \(A_\sigma<0.086044\) and \(b_0-b_0^2/(4\log6)>1.58158\) leave a margin greater than \(9/20\).

The tail integral needs no additional asymptotic approximation. For \(r=0\),

$$
\int_{3K}^{\infty}\left(\frac K{2d}\right)^{K^2}\,dd
=\frac{3K}{K^2-1}6^{-K^2}
\le2\,6^{-K^2},\qquad K\ge2.
$$

For \(r\ge1\), freeze the decreasing power at \(d=3K\) and integrate the exponential. The extra factor is \(1/(2\pi\sigma r)\le4/\pi<2\). Summing the \(K+1\) terms of (10), applying (11), and using reflection proves (1).

The proof keeps a source envelope of order \(K^2\) and overcomes it with endpoint decay. It never assumes that the source is uniformly small in rank.

## Ordinary full-source center integral

The established regularized center identity and (1) now imply

$$
\boxed{
Z_{K,\delta}^{\rm strip}
=e^{-i\pi/4}\int_{\mathbb R}E_{K,\delta}(\xi)\,d\xi,
\qquad K\ge2,
}
\tag{13}
$$

where

$$
Z_{K,\delta}^{\rm strip}
=\frac1{K!}\int_{[-1,1]^K}
\mathcal V(\mathbf u)
e^{i\pi[K\sum_j u_j^2-(\sum_j u_j)^2]}
e^{\mathcal S_\delta(\mathbf u)}\,d^K u.
$$

The integral in (13) is absolutely convergent after the complete source has been included. This concerns the averaged full-source integrand, not a uniform absolute bound for every auxiliary-field realization.

## Finite determinant transfer

The [full-source moment construction](finite-beta-affine-source-moment-operator.md) gives the convergent auxiliary field \(g\) and

$$
D_{K,\delta}(\xi)
=e^{-K\sum_{m\ge1}V_m}\,
\mathbb E_g\det M_K(\xi;g).
\tag{14}
$$

All matrices below use the original interval, the same field, and the same Gaussian coefficient \(K\). For \(|\alpha|\le1/2\), define

$$
M_q(\alpha;g)_{jk}
=\int_{-1}^{1}
e^{i\pi Kx^2+2\pi i(j-k+qK+\alpha)x+g(x)}\,dx,
\qquad
c_\alpha=(-1)^K e^{2\pi i\alpha}.
\tag{15}
$$

Thus the affine field is not translated or periodically identified when \(q\) changes. Only its integer Fourier index changes.

The inverse-free filter of [the flag transfer determinant](finite-beta-center-flag-transfer-determinant.md) is

$$
\mathfrak F_K(P,Q)
=\frac1{K^3}\sum_{\ell=0}^{K^3-1}
\det\!\left(Q+D_\ell^{-1}T_KD_\ell P\right),
\quad
(D_\ell)_{jj}
=e^{2\pi i\ell(K^2j+j^2)/K^3}.
\tag{16}
$$

Here \(T_K\) has minus ones on its superdiagonal and a last row of ones. Its polynomial filter identity does not require \(P\) to be invertible. Set

$$
\begin{aligned}
\mathcal W_q(\alpha)
={}&e^{-K\sum_mV_m}\,
\mathbb E_g\!\left[
e^{i\pi(qK+\alpha)^2}
\mathfrak F_K(M_q,c_\alpha M_{q+1})\right],\\
\mathcal E_q(\alpha)
={}&E_{K,\delta}(qK+\alpha).
\end{aligned}
\tag{17}
$$

Cyclic row replacement gives
\(\mathcal W_q(\alpha)=\sum_{m=0}^K E_{K,\delta}(qK+m+\alpha)\).
This is an identity for each field realization before averaging: the row sign, the factor \(c_\alpha\), and the center chirp cancel exactly. It does not use a quasiperiodicity assumption about \(g\).

Four windows cover the integer cells from \(0\) through \(4K\), with their three shared endpoint cells subtracted once. Evenness of the complete source yields

$$
\boxed{
\begin{aligned}
Z_{K,\delta}^{\rm strip}
={}&e^{-i\pi/4}\int_{-1/2}^{1/2}
\left[
2\sum_{q=0}^{3}\mathcal W_q(\alpha)
-2\sum_{q=1}^{3}\mathcal E_q(\alpha)
-\mathcal E_0(\alpha)
\right]\,d\alpha+\mathcal R_{K,\delta},\\
|\mathcal R_{K,\delta}|
&\le4(K+1)2^K e^{-\gamma_*K^2}.
\end{aligned}
}
\tag{18}
$$

The retained cells fill \([-4K-1/2,4K+1/2]\), so (1) bounds the omitted tails. Source and center averages in (17)--(18) remain joint. Their finite sums and compact \(\alpha\) integral are justified by the fixed-rank field domination in the source construction.

Equation (18) represents the complete actual affine strip source with a quantitative error. Its expectation remains complex. Nonvanishing or a subquadratic lower bound for that finite determinant average is unproved, and no physical cap contribution has been removed by the estimate.
