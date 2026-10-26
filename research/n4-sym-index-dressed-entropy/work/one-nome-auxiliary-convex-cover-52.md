# Convex auxiliary cover for the actual shape integral

Date: 2026-10-27. Batch 52, baseline `8e830f4`. This note supplies an explicit finite cover rule for the one complex auxiliary variable in [the complete rank-one reduction](one-nome-single-moment-positive-shape-reduction-51.md). At fixed center, the stable variational value is convex in that variable before its negative Gaussian term is restored. More strongly, Hölder's inequality gives the same interpolation rule directly for the actual finite-rank positive shape integral. Thus certified upper bounds at finitely many vertices control whole cells, with a known quadratic correction and no auxiliary-source derivative estimate.

The note also uses the exact original centering condition to improve the region of auxiliary integration. These are tools for a rigorous numerical cover; neither result supplies the missing negative vertex bounds. All physical factors and affine source terms in the companion reduction remain present. New deductions await separate independent review.

The accompanying [actual outer-band certificate](one-nome-actual-outer-positive-moment-band-52.md) now supplies those vertex bounds at $r=9/10$. It applies the rectangular rule below to 37 upper-half-plane vertices and 25 cells, reflects by the exact physical symmetry, and then uses a complete physical-action derivative bound to prove an actual integral rate at most $-1/10$ on $[0.8999999,0.9000001]$. The remainder of the radial profile is still separate.

## Exact interpolation inequality

Fix an actual center $c$ on the outer profile. Use the complete positive auxiliary integrand $\mathcal K_N(c,\zeta;t_\zeta)$ from the companion note, abbreviated to $K_N(\zeta)$. Its exact form is

\[
K_N(\zeta)=e^{N^2(\sigma_0+2\operatorname{Re}(\bar\zeta\ell_0)-|\zeta|^2)}
\int e^{X^*QX+2N\operatorname{Re}[(b_0+\zeta v)^*X]}\,d\sigma_N.
\tag{1}
\]

Here $Q$, $b_0$, $v$, $\sigma_0$, and $\ell_0$ depend on $c$ and retain the full affine transport; $d\sigma_N$ is the actual positive centered coarea measure. In particular, it retains the exact first-trace constraint and its coarea factor. The coefficients of $\zeta$ in the scalar and source terms need not be estimated or discarded. The stable gap and analytic tails established in batch 51 make the integrals finite; the following inequality itself only needs finiteness and positivity.

For points $\zeta_1,\ldots,\zeta_s$ and weights $w_i\ge0$ with $\sum_iw_i=1$, set $\zeta=\sum_iw_i\zeta_i$. Hölder's inequality applied to (1) gives

\[
\boxed{
K_N(\zeta)
\le \prod_i K_N(\zeta_i)^{w_i}
\exp\!\left[N^2\left(\sum_iw_i|\zeta_i|^2-|\zeta|^2\right)\right].
}
\tag{2}
\]

To see this without a large-rank limit, put $L_N(\zeta)=e^{N^2|\zeta|^2}K_N(\zeta)$. The exponent defining $L_N$ is affine in the two real coordinates of $\zeta$, so its integrand at the convex combination is the weighted geometric mean of the vertex integrands. Generalized Hölder then gives $L_N(\zeta)\le\prod_iL_N(\zeta_i)^{w_i}$. The correction in (2) is exactly

\[
\sum_iw_i|\zeta_i|^2-|\zeta|^2
=\sum_iw_i|\zeta_i-\zeta|^2.
\tag{3}
\]

The same statement holds for the stable variational rate

\[
G_c(\zeta)=\sigma_c(\zeta)+F(Q_c,b_{c,\zeta}),
\qquad \sigma_c(\zeta)+|\zeta|^2\text{ affine in }\zeta,
\tag{4}
\]

because $F(Q,b)$ is the supremum of functions affine in the real and imaginary parts of $b$. Thus $G_c(\zeta)+|\zeta|^2$ is convex. No concavity of $G_c$ is asserted, and no global maximizer is inferred from a stationary auxiliary point.

Suppose each vertex has a genuine finite-rank certificate

\[
K_N(\zeta_i)\le C_iN^p e^{N^2U_i}
\tag{5}
\]

with rank-independent constants. Such certificates can be supplied by [the positive-moment support dual](one-nome-positive-moment-certificate-hierarchy-51.md), with $p=4$. Combining (2) and (5) gives throughout the convex hull

\[
K_N(\zeta)\le C_*N^p
\exp\!\left[N^2\left(\sum_iw_iU_i+
\sum_iw_i|\zeta_i-\zeta|^2\right)\right],
\qquad C_*:=\max_i C_i.
\tag{6}
\]

Different vertices can use different moment orders, trial vectors, circle multipliers, or complete-source tail decompositions. Finitely many valid certificates suffice; no continuous choice of an optimizer or witness is required.

## Rectangular cell

Identify the complex plane with $\mathbb R^2$. Let a rectangular cell have vertices

\[
v_{ij}=(x_0+ih_x,y_0+jh_y),\qquad i,j\in\{0,1\}.
\tag{7}
\]

At $v=(x_0+th_x,y_0+sh_y)$, $0\le t,s\le1$, use the product barycentric weights. Formula (3) becomes

\[
h_x^2t(1-t)+h_y^2s(1-s)\le\frac{h_x^2+h_y^2}{4}.
\tag{8}
\]

Consequently a convenient complete-cell certificate is

\[
\sup_{\text{cell}}\frac1{N^2}\log\frac{K_N}{C_*N^p}
\le\max_{i,j}U_{ij}+\frac{h_x^2+h_y^2}{4}.
\tag{9}
\]

This is a genuine continuum upper bound, not an assumption that a mesh finds the maximum. For square cells of side $h$, strict vertex bounds $U_{ij}\le-\delta-h^2/2$ imply the whole-cell rate $-\delta$.

A sharper version keeps the individual $U_{ij}$. The exact interpolation envelope is the quadratic polynomial

\[
\begin{aligned}
E(t,s)={}&U_{00}+(U_{10}-U_{00})t+(U_{01}-U_{00})s\\
&+(U_{11}-U_{10}-U_{01}+U_{00})ts
+h_x^2t(1-t)+h_y^2s(1-s).
\end{aligned}
\tag{10}
\]

Its maximum over $[0,1]^2$ is elementary: evaluate the four vertices, any stationary point in each of the four edges, and an interior stationary point when the Hessian is negative definite and that point belongs to the cell. An indefinite Hessian has no interior local maximum. If the Hessian is singular, any interior maximum extends along a null direction to the boundary, which is already included. With rational outward upper bounds $U_{ij}$ and rational coordinates, every candidate value can therefore be enclosed by rational arithmetic.

## Sharp triangular cell

For a nondegenerate triangle $T$ with vertices $v_i\in\mathbb R^2$, let the affine function $L$ interpolate $U_i+|v_i|^2$ at its three vertices. Write

\[
L(v)=a+2d\cdot v.
\tag{11}
\]

The barycentric envelope in (6) is exactly

\[
E_T(v)=L(v)-|v|^2
=a+|d|^2-|v-d|^2.
\tag{12}
\]

Its sharp cell upper bound is

\[
\boxed{\max_{v\in T}E_T(v)=a+|d|^2-\operatorname{dist}(d,T)^2.}
\tag{13}
\]

If $d\in T$, the distance is zero. Otherwise project onto the three closed line segments and take the least squared distance. Only a two-by-two linear solve and finitely many dot products are needed. For rational input, the squared distances and (13) are rational. The construction works even when different vertex certificates have very different rates, and it permits adaptive triangulation near a possible auxiliary maximum.

## Localization using the original centering constraint

The earlier disk $|\zeta|\le3$ used only the elementary bound on all reference moments. The original first-moment condition supplies a further exact restriction. Let $a\in(-1,1)$ be the real automorphism parameter, let $\rho$ be any positive circle probability measure with $\int w\,d\rho=0$, and let

\[
z_1=\int\frac{a+w}{1+aw}\,d\rho(w).
\tag{14}
\]

Then

\[
\boxed{\left|z_1-\frac{a}{1+a^2}\right|
\le\frac{|a|}{1+a^2}.}
\tag{15}
\]

For completeness, define $C(z)=\int(1+zw)/(1-zw)\,d\rho(w)$ on the unit disk. Its real part is positive, $C(0)=1$, and $C'(0)=0$. The disk-valued function $(C-1)/(C+1)$ has a double zero at the origin. Applying the Schwarz lemma twice gives $(C(z)-1)/(C(z)+1)=z^2h(z)$ with $|h(z)|\le1$. Thus

\[
\int\frac{d\rho(w)}{1-zw}=\frac1{1-z^2h(z)},
\qquad
z_1=a\frac{1-h(-a)}{1-a^2h(-a)}\quad(a\ne0).
\tag{16}
\]

The condition $|h(-a)|\le1$ is equivalent to (15). At $a=0$, both sides follow directly from the original centering. The bound is sharp: equal mass at two antipodal points produces every boundary point, and convex mixtures fill its disk. No assumption of an absolutely continuous empirical measure is used.

Let $u$ be the fixed real rational vector of the rank-one certificate, supported in modes $1,\ldots,15$. The conditional Gaussian in the exact auxiliary identity has mean $\mu(\rho)=\sqrt6\,u^*z$. Since $|z_k|\le1/\sqrt{k}$, (15) puts every such mean in the disk

\[
\begin{aligned}
|\mu(\rho)-\mu_a|&\le R_a,\\
\mu_a&=\sqrt6\,u_1\frac{a}{1+a^2},\\
R_a&=\sqrt6\,|u_1|\frac{|a|}{1+a^2}
+\sqrt6\sum_{k=2}^{15}\frac{|u_k|}{\sqrt{k}}.
\end{aligned}
\tag{17}
\]

Here $z_k$ denotes the normalized reference moment $\int w^k\,d\nu/\sqrt{k}$, so the first-mode notation in (14) agrees with it. For any fixed $\eta>0$, the conditional density $N^2\pi^{-1}e^{-N^2|\zeta-\mu(\rho)|^2}$ assigns at most $e^{-N^2\eta^2}$ mass outside $|\zeta-\mu_a|\le R_a+\eta$. The estimate is pointwise in the actual shape. Integrating its positive physical weight proves

\[
(1-e^{-N^2\eta^2})\mathcal J_N(c)
\le\frac{N^2}{\pi}\int_{|\zeta-\mu_a|\le R_a+\eta}K_N(\zeta)\,d^2\zeta
\le\mathcal J_N(c).
\tag{18}
\]

One may intersect this disk with $|\zeta|\le3$. By the union bound, the relative omitted fraction is at most $e^{-N^2\eta^2}+e^{-N^2/8}$. This requires no bound on the variational action outside the intersection. For varying $c$ on a fixed radial interval, a common enclosing region can be used, or cells can be retained whenever they intersect the relevant disk.

## Use in a finite certificate

Let a finite union of cells $\Omega$ contain $|\zeta|\le3$, or one of the localized regions justified above. Suppose the actual vertex bounds (5) and the cell rule (9), (10), or (13) give rate at most $-\delta<0$ on every cell. Then

\[
\mathcal J_N(c)
\le\frac{|\Omega|C_*}{\pi(1-\epsilon_N)}
N^{p+2}e^{-\delta N^2},
\tag{19}
\]

where $\epsilon_N$ is the corresponding relative localization loss and $N$ is large enough that $\epsilon_N<1$. This is an upper bound for the actual finite-rank absolute shape integral. If the vertex certificates hold uniformly over a radial interval, the same proof gives (19) uniformly there. The cell geometry creates no additional derivative condition in $\zeta$.

For the current support-dual construction, $p=4$, hence the prefactor is $O(N^6)$. Certified physical coefficients, full circle inequalities, and their omitted-factor errors are still required at the vertices. Numerical optimizer values alone do not provide (5). The purpose of this result is to turn those finite vertex certificates into a continuous auxiliary-region estimate with an explicit error budget; the missing negative vertex estimates are pursued separately.
