# Full-strip Fresnel determinant and endpoint cancellation

Date: 2026-10-22. The Gaussian–vector backbone on the complete product strip \(u_i\in[-1,1]\) has an exact finite-moment representation retaining its center factor and both contour endpoints. For every population \(K\), the moment matrix at zero FI parameter is uniformly invertible:

$$
\boxed{
\|M_K(0)-U_K(0)\|_{\rm op}\le\frac1{\sqrt3}<1.
}
\tag{1}
$$

Here \(U_K\) is the completed critical Gaussian matrix, which is unitary. Consequently

$$
\boxed{
(1-1/\sqrt3)^K\le|\det M_K(0)|
\le(1+1/\sqrt3)^K.
}
\tag{2}
$$

This is a signed full-population determinant theorem on the finite real strip. It has zero quadratic logarithmic rate and needs no small core box or noncompact contour replacement. A second exact identity shows that the pure Gaussian binary-lift polynomial has Vandermonde Haar average \(K+1\): its \(2^K\) pointwise terms do not survive as \(2^K\) independent population weights.

The actual pair Gaussian also contains \(\exp[-i\pi(\sum u_i)^2]\). Its complete strip integral is an absolutely convergent one-dimensional integral of these determinants, given in (9). Nonvanishing of an individual determinant does not prove nonvanishing of that center integral. Its exact evolution is governed by the rank-one endpoint current (15). The full physical \(h,v\) source is handled separately by [the full-source transfer](finite-beta-full-strip-source-transfer.md); no Gaussian truncation is identified with that source. These new deductions await independent review.

## Backbone and center

Put \(z_i=e^{2\pi iu_i}\) and

$$
\mathcal V_K(z)=
\prod_{i<j}(1-z_i/z_j)(1-z_j/z_i)
=\prod_{i<j}(2\sin\pi(u_i-u_j))^2.
$$

The exact pair Gaussian is

$$
\exp\!\left[i\pi\sum_{i<j}(u_i-u_j)^2\right]
=\exp\!\left[i\pi K\sum_i u_i^2-i\pi S^2\right],
\qquad S=\sum_i u_i.
\tag{3}
$$

For a fixed \(C^1\) one-body factor \(\phi\), define the finite-strip functional

$$
\mathcal Z_K[\phi]=
\frac1{K!}\int_{[-1,1]^K}
e^{i\pi K\sum_i u_i^2-i\pi S^2}
\mathcal V_K(e^{2\pi iu})\prod_i\phi(u_i)\,d^Ku.
\tag{4}
$$

The ascending real measure in (4) is specified. The physical descending strip adds its own factor \((-L/(2\pi i))^K\), when that is the chosen independent-coordinate measure. The complete affine pair source also has its known scalar \(c_\delta^{K(K-1)/2}\) and the full \(h,v\) exponential. Neither has been silently absorbed into (4).

Keep the center factor exactly by introducing

$$
m_n(\xi;\phi)=
\int_{-1}^{1}
e^{i\pi Ku^2+2\pi i(n+\xi)u}\phi(u)\,du,
\qquad
M_K(\xi;\phi)=
[m_{j-k}(\xi;\phi)]_{j,k=0}^{K-1}.
\tag{5}
$$

Andréief's identity gives the finite-cube identity

$$
\det M_K(\xi;\phi)=
\frac1{K!}\int_{[-1,1]^K}
e^{i\pi K\sum_i u_i^2+2\pi i\xi S}
\mathcal V_K(z)\prod_i\phi(u_i)\,d^Ku.
\tag{6}
$$

For \(K\ge2\), integration by parts gives

$$
m_n(\xi;\phi)=O_K(|\xi|^{-1}),\qquad
\det M_K(\xi;\phi)=O_K(|\xi|^{-K})
\tag{7}
$$

on the real \(\xi\)-axis. These fixed-\(K\) estimates are sufficient for the following exact center integral.

First insert a Gaussian regulator into

$$
e^{-i\pi S^2}
=e^{-i\pi/4}
\lim_{\epsilon\downarrow0}
\int_{\mathbb R}e^{(i\pi-\epsilon)\xi^2+2\pi i\xi S}\,d\xi.
\tag{8}
$$

At positive \(\epsilon\), Fubini and (6) apply. Equation (7) then permits dominated convergence after the determinant has been formed. Thus, for \(K\ge2\),

$$
\boxed{
\mathcal Z_K[\phi]=e^{-i\pi/4}
\int_{\mathbb R}e^{i\pi\xi^2}\det M_K(\xi;\phi)\,d\xi.
}
\tag{9}
$$

The final integral in (9) is absolutely convergent. It is not a prescription to discard the FI tails. For \(K=1\), the corresponding identity keeps its Abel interpretation.

A trace-zero slice is a different object:

$$
\frac1{K!}\int_{[-1,1]^K}
\delta(S)e^{i\pi K\sum_i u_i^2}
\mathcal V_K(z)\prod_i\phi(u_i)\,d^Ku
=\int_{\mathbb R}\det M_K(\xi;\phi)\,d\xi.
\tag{10}
$$

It is not obtained by deleting the center factor in (4). The distinction between a lifted product cube, a central trace slice, and a physical torus quotient remains as in [the compact comparison](finite-beta-compact.md).

## Explicit finite moment

For the pure backbone write \(m_n(\xi)=m_n(\xi;1)\), and let

$$
\mathcal F(x)=\int_0^x e^{i\pi t^2}\,dt.
$$

Completion of the square gives

$$
\boxed{
m_n(\xi)=
\frac{e^{-\pi i(n+\xi)^2/K}}{\sqrt K}
\left[
\mathcal F\!\left(\sqrt K+\frac{n+\xi}{\sqrt K}\right)
-\mathcal F\!\left(-\sqrt K+\frac{n+\xi}{\sqrt K}\right)
\right].
}
\tag{11}
$$

Both finite endpoints are present. The completed Gaussian moment is

$$
U_{jk}(\xi)=
\frac{e^{i\pi/4}}{\sqrt K}
\exp\!\left[-\frac{\pi i(j-k+\xi)^2}{K}\right].
\tag{12}
$$

For real \(\xi\), \(U_K(\xi)\) is unitary: diagonal phases reduce it to the normalized discrete Fourier matrix. The known critical determinant is

$$
\det U_K(\xi)=
e^{\pi i(K^2+2)/12}e^{-i\pi\xi^2}.
\tag{13}
$$

Equation (13) is the already established [completed critical quadrature](finite-beta-critical-cs-quadrature.md), not an evaluation of (9). Inserting its right side into (9) would produce a constant center integrand with a divergent integral. The finite endpoints are what remove that divergence.

## Exact rank-one endpoint flow

Let \(J=\operatorname{diag}(0,1,\ldots,K-1)\), \(\mathbf1=(1,\ldots,1)^T\), and
\(D_K(\xi)=\det M_K(\xi)\). Integration of the one-body total derivative gives

$$
K\partial_\xi m_n+2\pi i(n+\xi)m_n
=2i(-1)^K\sin(2\pi\xi).
$$

The boundary expression is independent of \(n\), since \(n\) is an integer and the two angular endpoint evaluations agree. Hence

$$
\boxed{
\partial_\xi M_K=
-\frac{2\pi i}{K}\bigl(\xi M_K+JM_K-M_KJ\bigr)
+\frac{2i(-1)^K}{K}\sin(2\pi\xi)\,
\mathbf1\mathbf1^T.
}
\tag{14}
$$

Taking the determinant derivative cancels the commutator. Without assuming invertibility, the adjugate identity yields

$$
\boxed{
\frac{d}{d\xi}\left[e^{i\pi\xi^2}D_K(\xi)\right]
=\frac{2i(-1)^K}{K}\sin(2\pi\xi)\,
e^{i\pi\xi^2}\mathbf1^T\operatorname{adj}(M_K(\xi))\mathbf1.
}
\tag{15}
$$

Thus the entire departure from the constant completed center integrand is an explicit signed endpoint current. The two endpoints combine into rank one, rather than being bounded separately and discarded. Their current vanishes at every \(\xi\in\frac12\mathbb Z\), but does not vanish identically between those points. Equation (15) retains all determinant cofactors and all populations.

For a general one-body field, define

$$
N_K(\xi;\phi')=[m_{j-k}(\xi;\phi')]_{j,k=0}^{K-1},\qquad
b_\phi(\xi)=(-1)^K
\left[e^{2\pi i\xi}\phi(1)-e^{-2\pi i\xi}\phi(-1)\right].
$$

The exact extension is

$$
\partial_\xi M_K(\xi;\phi)=
-\frac{2\pi i}{K}\bigl(\xi M_K+[J,M_K]\bigr)
+\frac1K\left[b_\phi(\xi)\mathbf1\mathbf1^T
-N_K(\xi;\phi')\right].
\tag{16}
$$

It retains the actual field endpoint values and its bulk derivative. This is a compatible interface for an auxiliary-field or marked-source representation; replacing (16) by its \(\phi=1\) version would omit those terms.

## Uniform finite-strip invertibility

We prove (1) directly, without a large-\(K\) approximation. At \(\xi=0\), let \(E=U_K-M_K\). For \(|n|\le K-1\), the two omitted Fresnel tails admit exact vertical-contour formulas:

$$
\begin{aligned}
\int_1^\infty e^{i\pi Ku^2+2\pi inu}\,du
&=i(-1)^K\int_0^\infty
e^{-2\pi(K+n)y-i\pi Ky^2}\,dy,\\
\int_{-\infty}^{-1}e^{i\pi Ku^2+2\pi inu}\,du
&=i(-1)^K\int_0^\infty
e^{-2\pi(K-n)y-i\pi Ky^2}\,dy.
\end{aligned}
\tag{17}
$$

The Fresnel tails can first be rotated to an angle strictly between zero and \(\pi/2\), and then to the vertical limit. The inequalities \(K\pm n\ge1\) supply a uniform integrable linear decay in that last step. No Gaussian regulator is rotated onto an exponentially growing ray.

Therefore

$$
|E_{jk}|\le B_{jk}:=
\frac1{2\pi}\left(\frac1{K+j-k}+\frac1{K-j+k}\right).
\tag{18}
$$

Use the positive Schur weights

$$
w_j=\frac1{\sqrt{(j+1/2)(K-j-1/2)}},
\qquad x_j=\frac{j+1/2}{K}.
$$

For fixed \(0<x<1\), the function

$$
g_x(y)=
\frac1{\sqrt{y(1-y)}}\left[
\frac1{1+x-y}+\frac1{1-x+y}\right]
$$

is convex on \(0<y<1\). Each summand is log-convex. The midpoint bound on each subinterval gives

$$
\begin{aligned}
\frac1{w_j}\sum_k B_{jk}w_k
&\le
\frac{\sqrt{x_j(1-x_j)}}{2\pi}\int_0^1g_{x_j}(y)\,dy\\
&=\frac12\left[
\sqrt{\frac{1-x_j}{1+x_j}}
+\sqrt{\frac{x_j}{2-x_j}}\right]\\
&\le\frac1{\sqrt3}.
\end{aligned}
\tag{19}
$$

The two beta integrals in the middle line are elementary. For the last bound, put
\(t=x(1-x)\), \(v=\sqrt{t/(2+t)}\le1/3\). The square of the bracket is
\(1+2v-3v^2\le4/3\).

The matrix \(B\) is symmetric, so the weighted Schur test gives
\(\|B\|_{\rm op}\le1/\sqrt3\). Entrywise domination implies
\(\|E\|_{\rm op}\le\|B\|_{\rm op}\), proving (1). Since \(U_K\) is unitary, every singular value of \(M_K(0)\) lies in
\([1-1/\sqrt3,1+1/\sqrt3]\). This proves (2), and also

$$
\boxed{
\|M_K(0)^{-1}\|_{\rm op}\le
\frac1{1-1/\sqrt3},\qquad
\lim_{K\to\infty}\frac1{K^2}\log|\det M_K(0)|=0.
}
\tag{20}
$$

The same proof is uniform on a fixed real FI interval. For \(|\xi|<1\), the two denominators in (18) become \(K+j-k+\xi\) and \(K-j+k-\xi\), so

$$
\boxed{
\|M_K(\xi)-U_K(\xi)\|_{\rm op}
\le\frac1{\sqrt3(1-|\xi|)}.
}
\tag{21}
$$

In particular, \(|\xi|\le1/4\) gives the uniform strict bound
\(4/(3\sqrt3)<1\). This proves nonvanishing and a bounded inverse on that FI interval for every population. It does not assert such a bound on the entire real FI line, and cannot be used alone as a lower bound on (9).

## Exact binary-population cancellation

There is a separate finite identity showing why a pointwise binary count is misleading. Fold every \(u_i\in[-1,1]\) as

$$
u_i=s_i-\eta_i,\qquad s_i\in[0,1],\quad \eta_i\in\{0,1\}.
$$

With \(m=\sum_i\eta_i\), \(z_i=e^{2\pi is_i}\), and \(P=\prod_i z_i\), the exact Gaussian ratio is

$$
\frac{e^{i\pi\sum_{i<j}(u_i-u_j)^2}}
{e^{i\pi\sum_{i<j}(s_i-s_j)^2}}
=(-1)^{m(K-1)}P^m\prod_{\eta_i=1}z_i^{-K}.
\tag{22}
$$

Consequently summing all binary lifts gives the exact polynomial

$$
\boxed{
\mathcal B_K(z)=
\prod_{i=1}^K\left[
1+(-1)^{K-1}Pz_i^{-K}\right]
=\sum_{m=0}^K(-1)^{m(K-1)}P^m e_m(z^{-K}).
}
\tag{23}
$$

The common product \(P\) retains the center coupling. It cannot be replaced by \(K\) independent one-body signs before the center is treated.

Let \(\langle\cdot\rangle_{\rm H}\) denote normalized Vandermonde Haar integration on \([0,1]^K\). There is the exact signed identity

$$
\boxed{\langle\mathcal B_K\rangle_{\rm H}=K+1.}
\tag{24}
$$

Indeed, introduce a coefficient variable \(y\). Andréief gives

$$
\left\langle P^m\prod_i(1+yz_i^{-K})\right\rangle_{\rm H}
=\det\left[
\delta_{m+j-k,0}+y\,\delta_{m+j-k-K,0}
\right]_{j,k=0}^{K-1}.
$$

For \(0\le m\le K\), this is a cyclic permutation matrix with exactly \(m\) wrapped entries:

$$
\det[\cdots]=(-1)^{m(K-m)}y^m.
$$

Its \(y^m\) coefficient is the Haar average of \(P^m e_m(z^{-K})\). The sign in (23) cancels this permutation sign because \(m(2K-m-1)\) is even. Each of the \(K+1\) populations contributes one, proving (24).

The remaining folded Gaussian phase is still present in the full-strip integral:

$$
\mathcal Z_K[1]=\frac1{K!}\int_{[0,1]^K}
e^{i\pi\sum_{i<j}(s_i-s_j)^2}
\mathcal V_K(z)\mathcal B_K(z)\,d^Ks.
\tag{25}
$$

Thus (24) is a genuine vector-weighted population cancellation identity, not an evaluation of (25). It demonstrates explicitly how the binary sum can collapse after signed Weyl integration, while identifying the remaining phase that must be controlled.

## Full-strip size and remaining integral

On the real strip the pair Gaussian has modulus one and \(\mathcal V_K\ge0\). Periodicity of the vector factor and the exact Haar normalization therefore give

$$
\boxed{
|\mathcal Z_K[1]|
\le\frac1{K!}\int_{[-1,1]^K}\mathcal V_K\,d^Ku
=2^K.
}
\tag{26}
$$

This is a whole-population upper bound with no quadratic exponential loss. Together with (20), it separates two conclusions: the zero-FI finite moment determinant is uniformly nonzero with zero quadratic rate, while the center-retaining full-strip functional is bounded above at that rate but has no lower bound proved here.

The unsolved scalar in this backbone is precisely the absolutely convergent integral (9), or equivalently (25). Equation (15) gives its exact endpoint evolution, including the cofactor controlling it. Neither replacing that evolution by zero, invoking the noncompact root quadrature, nor using the local invertibility in (21) proves its signed nonvanishing.

For the actual physical problem, the complete marked \(h,v\) source must additionally be inserted before that final signed integration. The companion source construction supplies that insertion. The two-anchor global range identity is another exact way of removing the common translation while retaining the end faces; it can use (5) with its actual one-body anchor factor. No conclusion in this note removes those physical source or boundary terms.
