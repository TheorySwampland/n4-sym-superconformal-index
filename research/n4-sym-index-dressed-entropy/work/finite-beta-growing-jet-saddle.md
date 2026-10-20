# Growing-rank local saddle for a scalar root derivative

Date: 2026-10-20. The local Gaussian saddle of [finite-beta-conditional-jet.md](finite-beta-conditional-jet.md) is uniform at a growing effective rank $n=5j$ when $n^3/|z|\to0$, including complex fields in a fixed sector of the open right half-plane. For the balanced macroscopic field $z=NA$, this gives $j=o(N^{1/3})$. At the first transition scale $n^3/z\to\lambda\ne0$, the local integral divided by its Gaussian approximation converges to an explicit nonunit factor $e^{\kappa\lambda}$, with $\kappa=0.361803398\ldots$.

These statements concern the actual contribution from a fixed identity cube, including the error from rotating that cube to a Gaussian contour. They do not estimate the exterior root distribution or the lower effective ranks in the growing-order interpolation formula. Thus they do not establish a growing-order asymptotic for the complete root derivative or its Taylor sum. The new derivation has not received independent review.

## Local quantity

Set $d=5$, $\zeta=e^{2\pi i/5}$, $n=dj$, and

$$
D_j=d^{2j}(j!)^2,\qquad
C_n=\frac{\prod_{r=1}^{n-1}r!}
{2^{n^2/2}(2\pi)^{n/2}}.
\tag{1}
$$

For fixed $n$, the scalar-normalized function $F_n(z^2;q)$ and its radial root derivative are defined in finite-beta-conditional-jet.md. On a neighborhood of the identity, the symmetrized integral is regular in $q$. Since $(q;q)_n$ vanishes to order $j$ along $q=\zeta e^{-\delta}$ and its $j$th derivative is $D_j$, the local part of $J_j(j,z^2)=\partial_\delta^jF_{dj}(z^2;\zeta e^{-\delta})|_{\delta=0}$ is exactly

$$
J_j^{\mathrm{loc}}(j,z^2;a)
=\frac{D_j(1-\zeta)^{-n^2}}{n!(2\pi)^n}
\int_{[-a,a]^n}\Delta(\boldsymbol\theta)^2
\prod_{i<k}h(\theta_i-\theta_k)
e^{2z\sum_i\cos\theta_i}\,d\boldsymbol\theta,
\tag{2}
$$

where

$$
h(v)=\left(\frac{\sin(v/2)}{v/2}\right)^2
\frac{(1-\zeta)^2}{1-2\zeta\cos v+\zeta^2},
\qquad h(0)=1.
\tag{3}
$$

The apparent singularity at $v=0$ is removable. The branch of $\log h$ near zero is fixed by $\log h(0)=0$. No root boundary distribution is needed to define (2): all pair denominators there are separated from zero.

Let $\epsilon>0$, write $z=Re^{i\phi}$, and assume

$$
|\phi|\le\frac\pi2-\epsilon,\qquad
0<a\le\min\left\{\frac1{10},\frac{\sqrt{\sin\epsilon}}2\right\}.
\tag{4}
$$

Elementary power-series bounds on these fixed disks give

$$
|\log h(v)|\le |v|^2\quad (|v|\le2a),
\qquad
|2\cos v-2+v^2|\le |v|^4\quad (|v|\le a).
\tag{5}
$$

For example, put $b=1-\cos(2\pi/5)>0.69$. The denominator correction in $h$ is $1-(1-\cos v)/b$. On $|v|\le0.2$, $|1-\cos v|\le\frac12\cosh(0.2)|v|^2<0.511|v|^2$. Its logarithm costs less than $0.764|v|^2$. The two sinc logarithms together cost less than $0.085|v|^2$, proving the first inequality in (5) with margin. The second follows directly from the cosine series. These bounds also prove that the chosen logarithm remains analytic throughout the disks used below.

## Contour rotation with an explicit boundary error

Strip off the prefactor of (2) and denote its integral by $I_n(z;a)$. Rotate all intervals simultaneously through

$$
\theta_i=e^{-it\phi/2}x_i,
\qquad x_i\in[-a,a],\qquad 0\le t\le1.
\tag{6}
$$

The rotation is not treated as an endpoint-preserving deformation. Its endpoint faces are included explicitly. If $R\ge4n/\sin\epsilon$, (5), $\sum_{i<k}(x_i-x_k)^2\le n\sum_i x_i^2$, and (4) give, on every intermediate ray,

$$
|f(e^{-it\phi/2}\boldsymbol x)|
\le e^{2n\operatorname{Re}z}
\Delta(\boldsymbol x)^2 e^{-\eta R p_2(\boldsymbol x)},
\qquad \eta=\frac12\sin\epsilon,
\qquad p_k(\boldsymbol x)=\sum_i x_i^k.
\tag{7}
$$

Here $f$ is the integrand, and the contour Jacobian has modulus one. The source quadratic term gives at least $R\sin\epsilon\,p_2$, its quartic error costs at most $Ra^2p_2\le R\sin\epsilon\,p_2/4$, and the pair correction costs at most $np_2\le R\sin\epsilon\,p_2/4$.

Differentiating the integral along (6) gives the sum of endpoint faces, since its derivative is $(-i\phi/2)\sum_i\partial_{x_i}(x_i f)$ after including the Jacobian. On a face $x_i=\pm a$, bound its interactions with the remaining particles by $(2a)^{2n-2}$ and apply the $(n-1)$-dimensional Gaussian integral. With

$$
Z_n:=\int_{\mathbb R^n}\Delta(\boldsymbol x)^2e^{-p_2(\boldsymbol x)}d\boldsymbol x
=(2\pi)^{n/2}2^{-n^2/2}\prod_{k=1}^n k!,
\tag{8}
$$

the difference between the original and final contour integrals, divided by $|e^{2nz}z^{-n^2/2}Z_n|$, is at most

$$
\boxed{
\mathfrak B_n(R)=
\frac{|\phi|a(2a)^{2n-2}2^{n-1}R^{n-1/2}
\eta^{-(n-1)^2/2}}
{\sqrt\pi\,(n-1)!}
e^{-\eta Ra^2}.}
\tag{9}
$$

When $\phi=0$ this error is zero. In general,

$$
\mathfrak B_n(R)
\le \exp[-\eta a^2R+O_{a,\epsilon}(n^2+n\log R)].
\tag{10}
$$

In particular it is exponentially small whenever $n^3/R$ stays bounded and $n,R\to\infty$, or when $n$ is fixed and $R\to\infty$. The estimate applies to the original complex integral over the real cube; it is not only an asymptotic on a separately chosen contour.

## Uniform Gaussian perturbation bound

On the final contour set $\theta_i=x_i/\sqrt z$, using the right-half-plane branch of the square root. The real $x_i$ range over $[-a\sqrt R,a\sqrt R]$. Homogeneity of the Vandermonde and the measure supplies exactly $z^{-n^2/2}$. After removing $e^{2nz}$, the remaining integrand is

$$
\Delta(\boldsymbol x)^2e^{-p_2(\boldsymbol x)}e^{E_z(\boldsymbol x)},
\qquad
|E_z(\boldsymbol x)|\le\frac{p_4(\boldsymbol x)+np_2(\boldsymbol x)}R.
\tag{11}
$$

The right side has a controlled exponential moment despite the positive quartic term, because its domain is the fixed small-angle cube after rescaling. For clarity, allow general positive constants $A,B$ and define

$$
Z_t^{\mathrm{cut}}
=\int_{[-a\sqrt R,a\sqrt R]^n}
\Delta^2\exp\!\left[-p_2+
\frac tR(Ap_4+Bn p_2)\right]d\boldsymbol x,
\qquad 0\le t\le1,
\tag{12}
$$
$$
\gamma_0=1-\frac{Bn}R-2Aa^2>0.
$$

Write its one-particle potential as $V_t(u)=(1-tBn/R)u^2-tAu^4/R$. Throughout the cube,

$$
uV_t'(u)\ge2\gamma_0u^2,
\qquad
u^3V_t'(u)\ge2\gamma_0u^4.
\tag{13}
$$

The outward boundary terms for the vector fields $(x_i)_i$ and $(x_i^3)_i$ are nonnegative. The divergence identities

$$
\sum_i\partial_i(x_i\Delta^2)=n^2\Delta^2,
\qquad
\sum_i\partial_i(x_i^3\Delta^2)=(2np_2+p_1^2)\Delta^2
\tag{14}
$$

therefore imply

$$
2\gamma_0\mathbb E_t p_2\le n^2,
\qquad
2\gamma_0\mathbb E_t p_4
\le2n\mathbb E_t p_2+\mathbb E_t p_1^2
\le3n\mathbb E_t p_2.
\tag{15}
$$

These are polynomial divergence identities; zeros of the Vandermonde on collision hyperplanes cause no extra boundary terms. Integrating $\partial_t\log Z_t^{\mathrm{cut}}$ now gives

$$
\boxed{
0\le\log\frac{Z_1^{\mathrm{cut}}}{Z_0^{\mathrm{cut}}}
\le\left(\frac B{2\gamma_0}+\frac{3A}{4\gamma_0^2}\right)
\frac{n^3}R.}
\tag{16}
$$

For $A=B=1$, the choices above and $R\ge4n$ ensure $\gamma_0\ge1/2$, so the parenthesis is at most $4$.

Under the full Gaussian law of (8), Wick contraction gives

$$
\mathbb E p_2=\frac{n^2}2,
\qquad
\mathbb E p_4=\frac{2n^3+n}4\le\frac{3n^3}4.
\tag{17}
$$

The Gaussian mass outside the cutoff cube is thus at most

$$
\mathfrak L_n(R)
\le\min\left\{\frac{n^2}{2a^2R},
\frac{3n^3}{4a^4R^2}\right\}.
\tag{18}
$$

Using $|e^E-1|\le e^{|E|}-1$, equations (11)--(18) yield an explicit relative error for (2):

$$
\boxed{
\left|
\frac{J_j^{\mathrm{loc}}(j,z^2;a)}
{D_jC_n(1-\zeta)^{-n^2}e^{2nz}z^{-n^2/2}}-1
\right|
\le e^{4n^3/R}-1+\mathfrak L_n(R)+\mathfrak B_n(R).}
\tag{19}
$$

Consequently,

$$
\boxed{
J_j^{\mathrm{loc}}(j,z^2;a)
=D_jC_n(1-\zeta)^{-n^2}
e^{2nz}z^{-n^2/2}
\left[1+O_{a,\epsilon}\!\left(\frac{n^3}{|z|}\right)\right],
\quad n=5j,\quad \frac{n^3}{|z|}\to0.}
\tag{20}
$$

The argument proves a relative complex estimate, hence nonvanishing of this local contribution in the stated regime. It uses a positive Gaussian majorant only to control the error; no positivity of the complex local integral is assumed.

## First transition scale

The cubic rank cost in (20) is substantive. Define

$$
q_*:=\frac{\zeta}{(1-\zeta)^2}
=-\frac1{4\sin^2(\pi/5)},\qquad
b_2=-\frac1{12}-q_*,\qquad
\kappa=-\frac{q_*}2
=\frac1{8\sin^2(\pi/5)}.
\tag{21}
$$

The local analytic expansion is

$$
E_z(\boldsymbol x)
=\frac1z\left[
\frac{p_4}{12}+b_2\sum_{i<k}(x_i-x_k)^2
\right]+\mathcal R_z(\boldsymbol x),
\qquad
|\mathcal R_z|\le\frac{C_a}{R^2}(p_6+np_4).
\tag{22}
$$

Under the full Gaussian law,

$$
\mathbb E\sum_{i<k}(x_i-x_k)^2=\frac{n^3-n}2,
\quad
\mathbb E\left[\frac{p_4}{12}+b_2\sum_{i<k}(x_i-x_k)^2\right]
=\kappa(n^3-n)+\frac n{16}.
\tag{23}
$$

Both cancellations in (23) matter: the quartic source correction cancels the cubic-rank Haar correction, leaving the scalar interaction coefficient $\kappa$.

The Gaussian variance of the polynomial in square brackets is $O(n^4)$. One direct bound uses the Gaussian Poincaré inequality for Hermitian matrices with density $e^{-\operatorname{Tr}X^2}$: $\operatorname{Var}(\operatorname{Tr}X^4)\le8\mathbb E\operatorname{Tr}X^6=O(n^4)$. Also $\sum_{i<k}(x_i-x_k)^2=n\operatorname{Tr}X^2-(\operatorname{Tr}X)^2$ has variance $O(n^4)$. The exact sixth moment is $(5n^4+10n^2)/8$, obtained from the five planar and ten nonplanar Wick pairings of six entries. In particular,

$$
\mathbb E|\mathcal R_z|\le C_a\frac{n^4}{R^2}.
\tag{24}
$$

Suppose now that $n,R\to\infty$ and $n^3/z\to\lambda\in\mathbb C$, with $n^3/R$ bounded and the sector condition (4) retained. Equations (22)--(24) imply $E_z\to\kappa\lambda$ in Gaussian probability on the cutoff cube. Applying (16) with $A=B=2$ bounds the Gaussian expectation of $\mathbf1_{\mathrm{cube}}e^{2|E_z|}$ uniformly, so the exponentials are uniformly integrable. The cutoff loss and contour boundary error tend to zero. Therefore

$$
\boxed{
\frac{J_j^{\mathrm{loc}}(j,z^2;a)}
{D_jC_n(1-\zeta)^{-n^2}e^{2nz}z^{-n^2/2}}
\longrightarrow e^{\kappa\lambda}.}
\tag{25}
$$

For real positive $z$ and $n^3/z\to\lambda>0$, this limit is strictly greater than one. Thus the uncorrected Gaussian relative asymptotic fails at the cubic rank scale even before any exterior or interpolation issue arises. Equation (25) does not control a sequence with $n^3/R\to\infty$.

## Consequence for the balanced field

Let $z=NA$ with $A$ in a compact subset of the open right half-plane. Then (20) holds uniformly for $j=o(N^{1/3})$. If $j/N^{1/3}\to u>0$ and $A$ has a fixed limit, the Gaussian ratio in (25) instead tends to

$$
\exp\!\left[\frac{125\kappa u^3}{A}\right].
\tag{26}
$$

The physical ray $A=\sqrt{g_1(0)}\,r$ for $r\in[1/2,4]$ lies in such a compact sector, so both statements apply to its local scalar saddle. The source parameters of the full physical model, the higher-mode Gaussian average, and the exterior root distribution have not been added to this result.

For the complete derivative $J_j(K,z^2)$, the exact rank interpolation also involves $J_j(s,z^2)$ at $s<j$. Fixed-order estimates from finite-beta-conditional-jet.md do not provide uniform constants as $j$ grows. To promote (20) or (25) to a full-derivative statement, one still needs an explicit growing-order estimate of the exterior boundary distribution and those lower-rank terms relative to (2). No such comparison is inferred from the local calculation alone.
