# Uniform vacuum Plancherel packet bound

Date: 2026-10-22. The complete vacuum packet of repeated $p_1$ insertions has a joint coefficient bound uniform in finite native rank. Its degree-$r$ moment costs $r!$ times a base polynomial in the inverse native parameter gaps. The proof retains the finite Macdonald norm, uses positivity only for the straight transformed Macdonald polynomial, and sums the entire Plancherel packet by the Cauchy identity. This is an all-order vacuum result; it does not include the nonempty thermal bath. The derivation awaits independent review.

## Statement

Use the normalized finite Macdonald pairing of [the finite thermal source](ward-hall-thermal-source.md), with native parameters $(h,u)$, and put

$$
M_{N,r}(h,u)=\langle p_1^r,p_1^r\rangle_{N;h,u},
\qquad
W_N(h,u)=\frac1{(u;u)_N(u^Nh;h)_\infty},
\qquad N\ge1,\quad r\ge0.
\tag{1}
$$

Here the finite pairing is bilinear under rational continuation of the parameters. Its vacuum norm is one. For $0<H,U<1$, write $\|\cdot\|_{H,U}$ for the joint Taylor coefficient norm and define

$$
\begin{aligned}
\mathcal A_0(H,U)&=\frac1{(H;H)_\infty(U;U)_\infty},\\
\mathcal J_0(H,U)&=\frac{(1+H)^2}{(1-H)(1-U)},\\
\mathcal A_D(H,U)&=
\prod_{k\ge0}\frac{(-U^{k+1};H)_\infty}{(HU^k;H)_\infty}.
\end{aligned}
\tag{2}
$$

The double product in $\mathcal A_D$ converges at strict radii: its numerator and denominator monomials have finite total sum, and none is one. Then

$$
\boxed{
\|W_NM_{N,r}\|_{H,U}
\le\mathcal A_0(H,U)\,r!\,\mathcal J_0(H,U)^r,
\qquad
\|M_{N,r}\|_{H,U}
\le\mathcal A_D(H,U)\,r!\,\mathcal J_0(H,U)^r.
}
\tag{3}
$$

Both prefactors are independent of $N$ and $r$. The first bound retains the complete finite scalar normalization and is the more direct form for the vacuum sector of the native source. The second bounds the normalized finite pairing itself.

## Complete finite packet

Let

$$
\begin{gathered}
c_\lambda=\prod_{s\in\lambda}(1-h^{a(s)}u^{l(s)+1}),\qquad
c'_\lambda=\prod_{s\in\lambda}(1-h^{a(s)+1}u^{l(s)}),\\
J_\lambda=c_\lambda P_\lambda,
\qquad Q_\lambda=\frac{c_\lambda}{c'_\lambda}P_\lambda,
\qquad
\mathcal H_\lambda[X;h,u]=J_\lambda\!\left[\frac{X}{1-u};h,u\right].
\end{gathered}
\tag{4}
$$

For $|\lambda|=r$, set

$$
E_\lambda(h,u)=[p_1^r]\mathcal H_\lambda[X;h,u].
\tag{5}
$$

The transformed form $\mathcal H_\lambda=u^{n(\lambda)}\widetilde H_\lambda(h,u^{-1})$ has Schur coefficients in $\mathbb N[h,u]$, by [Macdonald positivity](https://arxiv.org/abs/math/0010246). Since $[p_1^r]s_\mu=f^\mu/r!$, where $f^\mu$ is the dimension of the corresponding symmetric-group representation, $E_\lambda$ is a polynomial with nonnegative rational coefficients. In particular,

$$
\|E_\lambda\|_{H,U}=E_\lambda(H,U).
\tag{6}
$$

Define the Plancherel specialization $\rho_x=\rho_x^{h,u}$ by

$$
p_1[\rho_x]=\frac{1-h}{1-u}x,
\qquad p_m[\rho_x]=0\quad(m\ge2).
\tag{7}
$$

This normalization is the exponential specialization in [Matveev, Section 3](https://annals.math.princeton.edu/wp-content/uploads/annals-v189-n1-p05-s.pdf). It satisfies

$$
\sum_\lambda P_\lambda[X]Q_\lambda[\rho_x]=e^{xp_1[X]}.
\tag{8}
$$

Only the $p_1^r$ term survives evaluation at $\rho_x$. Equations (4)–(7) give the exact formulas

$$
P_\lambda[\rho_x]
=\frac{(1-h)^rE_\lambda(h,u)}{c_\lambda(h,u)}x^r,
\qquad
Q_\lambda[\rho_x]
=\frac{(1-h)^rE_\lambda(h,u)}{c'_\lambda(h,u)}x^r.
\tag{9}
$$

The finite diagonal norm is

$$
\langle P_\lambda,P_\mu\rangle_{N;h,u}
=\delta_{\lambda\mu}D_{N,\lambda}\frac{c'_\lambda}{c_\lambda},
\qquad
D_{N,\lambda}=
\prod_{i=1}^{\ell(\lambda)}
\frac{(u^{N-i+1};h)_{\lambda_i}}
{(hu^{N-i};h)_{\lambda_i}}.
\tag{10}
$$

Taking the degree-$r$ coefficient in (8), and then applying (10), yields the whole normally ordered packet

$$
\boxed{
M_{N,r}
=(r!)^2\sum_{\substack{\lambda\vdash r\\\ell(\lambda)\le N}}
D_{N,\lambda}
P_\lambda[\rho_1]Q_\lambda[\rho_1].
}
\tag{11}
$$

Thus the finite norm remains inside the paired sum. No order of individual box additions has been selected.

## Positive comparison and Cauchy sum

Every reciprocal hook factor in $1/c_\lambda$ and $1/c'_\lambda$ has nonnegative Taylor coefficients. Put

$$
L(H)=\frac{1+H}{1-H},
\qquad
\chi(H,U)=\frac{1-H}{1-U}.
$$

Using (6) and (9), with the real specialization $\rho_1^{H,U}$ on the right, gives

$$
\begin{aligned}
\|P_\lambda[\rho_1^{h,u}]\|_{H,U}
&\le L(H)^rP_\lambda[\rho_1^{H,U};H,U],\\
\|Q_\lambda[\rho_1^{h,u}]\|_{H,U}
&\le L(H)^rQ_\lambda[\rho_1^{H,U};H,U].
\end{aligned}
\tag{12}
$$

Indeed, the numerator norm in either formula (9) is at most $(1+H)^rE_\lambda(H,U)$, while the positive-real numerator is $(1-H)^rE_\lambda(H,U)$. Both quantities on the right of (12) are nonnegative. This is a direct coefficient estimate, so it requires no enlargement of parameter radii.

The ordinary Cauchy identity at these two exponential specializations is

$$
\sum_\lambda
P_\lambda[\rho_x^{H,U};H,U]
Q_\lambda[\rho_y^{H,U};H,U]
=\exp\!\bigl(\chi(H,U)xy\bigr).
$$

Consequently,

$$
\sum_{\lambda\vdash r}
P_\lambda[\rho_1^{H,U};H,U]
Q_\lambda[\rho_1^{H,U};H,U]
=\frac{\chi(H,U)^r}{r!}.
\tag{13}
$$

For the finite factor, [the complete boundary-product estimate](ward-hall-bath-boundary-product.md#boundary-product) gives

$$
\|W_ND_{N,\lambda}\|_{H,U}\le\mathcal A_0(H,U)
\qquad(\ell(\lambda)\le N).
\tag{14}
$$

Separately, extending the finite product of absolute row factors in (10) to all $k,j\ge0$ gives

$$
\|D_{N,\lambda}\|_{H,U}
\le\prod_{k,j\ge0}
\frac{1+H^jU^{k+1}}{1-H^{j+1}U^k}
=\mathcal A_D(H,U).
\tag{15}
$$

Apply (12) and either (14) or (15) to (11). Since the real summands are nonnegative, the restriction $\ell(\lambda)\le N$ can be dropped before applying (13). The result is

$$
(r!)^2\mathcal A\,L(H)^{2r}
\frac{\chi(H,U)^r}{r!}
=\mathcal A\,r!\,\mathcal J_0(H,U)^r,
$$

which proves (3).

## Complete source and scope

For the exponential packet,

$$
\mathcal E_N(x,y)
=W_N\langle e^{xp_1},e^{yp_1}\rangle_{N;h,u}
=\sum_{r\ge0}\frac{(xy)^r}{(r!)^2}W_NM_{N,r},
$$

equation (3) implies

$$
\sum_{r\ge0}\frac{|xy|^r}{(r!)^2}
\|W_NM_{N,r}\|_{H,U}
\le\mathcal A_0(H,U)e^{\mathcal J_0(H,U)|xy|}.
\tag{16}
$$

The vacuum quadratic-source series has a common positive radius as well:

$$
\sum_{r\ge0}\frac{|z|^r}{r!}
\|W_NM_{N,r}\|_{H,U}
\le\frac{\mathcal A_0(H,U)}{1-\mathcal J_0(H,U)|z|}
\qquad\bigl(\mathcal J_0(H,U)|z|<1\bigr).
\tag{17}
$$

The unnormalized Haar vacuum mass is $Z_N(h,u)=(h;h)_\infty W_N(h,u)$. Therefore (3), (16) and (17) also hold with $W_N$ replaced by $Z_N$ and the common prefactor multiplied by $(-H;H)_\infty$. This retains the original scalar mass without any rank-dependent loss.

At the native radii $H=e^{-c/\theta}$ and $U=e^{-\theta^{-\kappa}/2}$, with fixed $c>0$ and $\kappa>1$,

$$
\mathcal J_0(H,U)
=\frac{8}{c}\theta^{\kappa+1}(1+o(1)).
\tag{18}
$$

Thus its logarithm is only $O(\log\theta)$. The prefactors can grow rapidly with the fixed radii, but they are independent of rank and source order.

The packet in (11) is exactly the vacuum sector, meaning that the initial thermal partition is empty. A nonempty bath replaces the straight Plancherel coefficients by complete skew coefficients and retains the density $D_N$ in the thermal trace. Straight transformed Macdonald positivity does not imply positivity for those skew coefficients in the Macdonald basis. Equations (3) and (17) therefore do not establish the full signed thermal estimate in [the positive-pressure criterion, equation (30)](corner-positive-pressure-criterion.md#a-sufficient-signed-thermal-estimate). They do establish every normally ordered vacuum $p_1$ moment with one common rank-independent prefactor.
