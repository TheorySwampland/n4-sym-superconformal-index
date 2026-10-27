# Convergent common-moment hierarchy for the original window

Date: 2026-10-27. Batch 65. The complete physical Haar bound can retain one common eigenvalue measure instead of replacing each Fourier moment independently by zero or one. Its boundary variational value has an explicit decreasing hierarchy of finite Toeplitz-positive-semidefinite problems. A finite phase-and-moment grid with a certified PSD screen gives rigorous upper certificates converging to each hierarchy value.

The result controls the complete original coefficient window through all integer ranks. The negative scalar tail is retained in the limiting energy, including configurations where that energy is minus infinity. No signed pressure evaluation, lower bound, or benchmark separation is claimed.

## Physical phase and common measure

Use the original physical source
\[
q=xuv/p,\qquad
g=(1-x)h,\qquad
h=\frac{u+v-uv-p-q+pq}{(1-p)(1-q)},
\qquad f=x+g.
\tag{1}
\]
Fix \(0<t<1\). On the balanced boundary torus let
\[
x=e^{i\theta_x},\quad
u=t e^{i\theta_u},\quad
v=t e^{i\theta_v},\quad
p=t e^{i\theta_p},\quad q=xuv/p,
\qquad \theta\in\mathbb T^4.
\tag{2}
\]
All Adams modes use these same four phases. For a probability measure \(\rho\) on the eigenvalue circle, write \(z_m=\int e^{im\phi}\,d\rho(\phi)\), so \(|z_m|\le1\).

Define
\[
a_m(\theta;t)=\operatorname{Re}f_m-1
=\operatorname{Re}g_m-(1-\cos(m\theta_x)),
\]
\[
\mathcal E_t(\theta,\rho)
=\sum_{m\ge1}\frac{\operatorname{Re}g_m}{m}|z_m|^2
-\sum_{m\ge1}\frac{1-\cos(m\theta_x)}m|z_m|^2,
\qquad
J(t)=\sup_{\theta,\rho}\mathcal E_t(\theta,\rho).
\tag{3}
\]
The second series is nonnegative before subtraction and is allowed to diverge. In that case the energy is \(-\infty\). This convention avoids assigning a conditionally rearranged value to the scalar tail.

The complete regular letter has the uniform bound
\[
|g_m|\le2\overline h(t^m)\le\beta(t)t^m,
\qquad
\overline h(s)=\frac{4s+2s^2}{(1-s)^2},
\qquad
\beta(t)=\frac{8+4t}{(1-t)^2}.
\tag{4}
\]
Thus the first series in (3) is jointly continuous on the compact space \(\mathbb T^4\times\operatorname{Prob}(\mathbb T)\), with the weak topology on measures. The negative series is the increasing supremum of continuous nonnegative partial sums. Consequently \(\mathcal E_t\) is upper semicontinuous, and its supremum is attained. The uniform measure gives zero, so \(0\le J(t)<\infty\).

## Interior regulator and the negative tail

For \(0<r<1\), evaluate the original source on
\[
|x|=r,\qquad |u|=|v|=|p|=t,\qquad |q|=rt,
\]
with the same four phases. Denote its regular modes by \(g_{m,r}\), and set
\[
\mathcal E_{t,r}(\theta,\rho)
=\sum_{m\ge1}\frac{\operatorname{Re}g_{m,r}}m|z_m|^2
-\sum_{m\ge1}\frac{r^m(1-\cos(m\theta_x))}m|z_m|^2,
\qquad
J_r(t)=\sup_{\theta,\rho}\mathcal E_{t,r}.
\tag{5}
\]
The source estimate (4) holds uniformly for \(r\le1\). Finite-mode continuity, followed by its uniform summable tail, proves
\[
\omega_t(r):=
\sup_\theta\sum_{m\ge1}\frac{|g_{m,r}-g_m|}{m}
\longrightarrow0\qquad(r\uparrow1).
\tag{6}
\]
To handle the scalar tail, first hold the regular source at its boundary value and define
\[
F_r(\theta,\rho)
=\sum_{m\ge1}\frac{\operatorname{Re}g_m}{m}|z_m|^2
-\sum_{m\ge1}\frac{r^m(1-\cos(m\theta_x))}m|z_m|^2.
\tag{7}
\]
Each \(F_r\) is continuous on the same compact space. As \(r\uparrow1\), these functions decrease pointwise to \(\mathcal E_t\), including its possible value \(-\infty\). Their maxima therefore decrease to \(J(t)\). For completeness, choose maximizers along a sequence approaching one and pass to a convergent subsequence. For every fixed \(r_0<1\), all sufficiently late values are bounded above by \(F_{r_0}\) at those maximizers. Continuity then bounds the limiting maximum by \(F_{r_0}\) at the limiting point. Taking \(r_0\uparrow1\) gives the desired upper bound by \(J(t)\); the reverse bound follows from \(F_r\ge\mathcal E_t\).

Since \(|\mathcal E_{t,r}-F_r|\le\omega_t(r)\), this proves
\[
\boxed{\lim_{r\uparrow1}J_r(t)=J(t).}
\tag{8}
\]
The phase supremum and the measure supremum are part of this compact argument. It does not assume uniform convergence of the negative scalar series, which would be false in general.

## Finite Toeplitz moment cone

For \(M\ge1\), let
\[
\mathcal K_M
=\left\{(z_1,\ldots,z_M):
T_M(z)=(z_{j-i})_{i,j=0}^{M}\succeq0,
\quad z_0=1,\quad z_{-m}=\overline{z_m}\right\}.
\tag{9}
\]
This is exactly the set of first \(M\) Fourier moments of probability measures on the circle, not merely a necessary relaxation.

One finite-dimensional proof is useful here. A PSD Toeplitz matrix has Gram vectors \(v_0,\ldots,v_M\). Toeplitzness makes the map \(v_j\mapsto v_{j+1}\), for \(j<M\), a well-defined isometry between their two spans. Extend it to a unitary on the finite Gram space. Its spectral measure in the unit vector \(v_0\) has the prescribed moments through degree \(M\), and uses at most \(M+1\) atoms. Conversely, integrating squared trigonometric polynomials proves PSD for every moment sequence. The two-by-two principal minors also give \(|z_m|\le1\), so \(\mathcal K_M\) is compact.

Put
\[
\epsilon_M(t)
=\frac{\beta(t)t^{M+1}}{(M+1)(1-t)},
\qquad
U_M(t)
=\epsilon_M(t)+
\max_{\substack{\theta\in\mathbb T^4\\z\in\mathcal K_M}}
\sum_{m=1}^{M}\frac{a_m(\theta;t)}m|z_m|^2.
\tag{10}
\]
All variables in this optimization are finite. It is a compact, generally nonconvex optimization with a Toeplitz PSD constraint; a local maximizer is not an upper certificate.

The hierarchy is decreasing and converges to the exact common-measure value:
\[
\boxed{U_{M+1}(t)\le U_M(t),\qquad U_M(t)\downarrow J(t).}
\tag{11}
\]
To prove this, realize every finite feasible moment vector by a measure and work on the fixed compact space of phases and measures. The corresponding objective is
\(H_M=\epsilon_M+\sum_{m\le M}a_m|z_m|^2/m\). Because
\[
a_m|z_m|^2\le\beta(t)t^m,
\qquad
\epsilon_M-\epsilon_{M+1}
\ge\frac{\beta(t)t^{M+1}}{M+1},
\tag{12}
\]
one has \(H_{M+1}\le H_M\) pointwise. Its limit is precisely (3): the positive regular tail is uniformly summable and the negative scalar partial sums increase. The same compact decreasing-maxima argument used for (8) proves (11).

## A finite upper certificate

The following explicit discretization makes (10) certifiable without assuming an exact global optimizer. Choose a finite phase grid covering \(\mathbb T^4\) within distance \(\delta\) in the maximum norm. Choose a finite complex-moment grid covering the unit disk within distance \(\varepsilon\) in each coordinate. Retain only moment-grid vectors \(c=(c_1,\ldots,c_M)\) satisfying
\[
|c_m|\le1+\varepsilon,
\qquad
T_M(c)+M\varepsilon I\succeq0.
\tag{13}
\]
Every feasible moment vector has a retained center. Indeed, entrywise errors at most \(\varepsilon\) give operator-norm error at most \(M\varepsilon\), by the maximum row sum. Hence its center satisfies (13). Rational real and imaginary grid coordinates and rational \(\varepsilon\) make this a finite exact Hermitian PSD test. An uncertain numerical PSD test must retain the center, not discard it.

Let \(B_{M,\delta,\varepsilon}(t)\) be any certified upper bound for the maximum, over this finite retained grid and the finite phase grid, of
\[
\sum_{m=1}^{M}\frac{a_m(\theta;t)}m|c_m|^2.
\tag{14}
\]
For example, outward interval evaluation of every retained finite-grid value gives such a bound. No optimization over unexamined phases is hidden in this definition.

An explicit physical phase derivative allowance is
\[
D(t)=
\frac{(1+t)^2+4t(1+t)}{(1-t)^2}
+\frac{10t(1+t)^2}{(1-t)^3},
\qquad
S_M(t)=\sum_{m=1}^{M}\frac{2+\beta(t)t^m}{m}.
\tag{15}
\]
Direct differentiation of \(f=1-(1-x)(1-u)(1-v)/((1-p)(1-q))\), with the original phase of \(q\) equal to \(\theta_x+\theta_u+\theta_v-\theta_p\), gives \(\|\nabla_\theta a_m\|_1\le mD(t)\). The terms in \(D\) respectively bound the direct scalar derivative, the two electric derivatives, and the one direct \(p\) derivative plus four occurrences of the \(q\) derivative. Also \(|a_m|\le2+\beta(t)t^m\).

For a feasible moment vector and its center,
\(\bigl||z_m|^2-|c_m|^2\bigr|\le\varepsilon(2+\varepsilon)\). The mean value bound in the phases and this moment bound prove the finite certificate
\[
\boxed{
U_M(t)
\le
\epsilon_M(t)+B_{M,\delta,\varepsilon}(t)
+MD(t)\delta
+\varepsilon(2+\varepsilon)S_M(t).
}
\tag{16}
\]
All terms are explicit. The grid may be expensive, but it is finite and supplies an unconditional upper bound.

As \(\delta,\varepsilon\downarrow0\) and the interval evaluation error tends to zero, these certificates converge to \(U_M(t)\). To see the upper direction, take maximizing retained centers and pass to a convergent subsequence. Condition (13) makes its limit genuinely Toeplitz PSD, and the phase limit lies on the original torus. Continuity bounds the limiting grid value by the finite maximum in (10). The nearest-center bound gives the other direction. Combined with (11), this is a convergent upper-certificate procedure for \(J(t)\), not just a formal variational definition.

## Complete original coefficient transfer

The [physical Haar transfer](scalar-haar-physical-coefficient-transfer-63.md) bounds the original numerator before making independent modewise estimates. With the empirical eigenvalue measure \(\rho_N\), its exponent is exactly \(N^2\mathcal E_{t,r}(\theta,\rho_N)\). Therefore
\[
\sup_{|x|=r,\ |u|=|v|=|p|=t}|\mathscr P_N|
\le
\frac{2^N}{N!r^{E_N}(1-r)^N}
\exp\!\left[G(t)+N^2J_r(t)\right],
\tag{17}
\]
where \(G(t)=2\sum_{m\ge1}\overline h(t^m)/m\) bounds the retained SU factor. This inequality uses the complete physical source after imposing \(q=xuv/p\).

The same note proves scalar degree at most \((N+2)K\) in the original prefix \(H\le K\), and a polynomial coefficient count
\(Q_{N,K}=((N+2)K+1)(K+1)^2(2K+1)\). Thus its exact Cauchy transfer gives
\[
\|\mathscr P_N\|_{R;\le K}
\le Q_{N,K}(R/r)^{(N+2)K}t^{-K}
\sup_{|x|=r,\ |u|=|v|=|p|=t}|\mathscr P_N|.
\tag{18}
\]
Take \(r_N=e^{-\tau/N^2}\), \(R_N=e^{\kappa/N^2}\), with \(\tau>0\), \(\kappa\ge0\), and \(K_N/N^2\to\eta\ge0\). Every prefactor in (17)–(18) has logarithm \(o(N^2)\). Using (8) proves
\[
\boxed{
\limsup_{N\to\infty}N^{-2}
\log\|\mathscr P_N\|_{R_N;\le K_N}
\le-\eta\log t+J(t)
\le-\eta\log t+U_M(t).
}
\tag{19}
\]
This is a norm of already grouped original coefficients, including all scalar powers in that prefix. It is not just an evaluated canonical phase bound.

Finally, the scalar-denominator convolution for the specified quadratic window costs \(e^{O(N)}\), as established in [the original window transfer](scalar-full-source-window-upper-62.md). Electric permutation and the prescribed order of limits therefore give, for
\(\eta_* =\sum_{i=1}^3\alpha_i+\alpha_4-\max_i\alpha_i\ge0\),
\[
\boxed{
\lim_{\epsilon\downarrow0}\limsup_{N\to\infty}
L_{N,\epsilon}(\alpha)
\le
\inf_{0<t<1}\{-\eta_*\log t+J(t)\}
=\inf_{\substack{0<t<1\\M\ge1}}
\{-\eta_*\log t+U_M(t)\}.
}
\tag{20}
\]
The equality on the right uses (11) and the commutation of two infima, not a uniform-in-\(t\) limit. Any finite certificate (16), at any fixed \(t\) and \(M\), can be inserted into (20). A negative \(\eta_*\) lies outside an exact support cone and gives empty sufficiently small windows. At \(\eta_*=0\), (4) and \(t\downarrow0\) give zero upper rate.

All ranks remain in the original integer sequence. The hierarchy preserves one common measure and all four physical phases, while its upper certificate does not assume that a local optimizer is global. Whether its optimized value meets or separates the dressed benchmark requires an actual certified optimization; the proof alone supplies neither conclusion.
