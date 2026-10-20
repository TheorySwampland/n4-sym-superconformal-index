# Complete density norm obstruction

The complete native density has zero rank radius in the degree-uniform Hall operator norm at strict conjugate parameters $u=\overline h$ with $h\notin\mathbb R$. The same statement holds in the canonical absolute Macdonald metric, which equals the Hall metric on this parameter line. The obstruction survives the full grand prefactor: an input supported on partitions with exactly $N$ rows removes every lower-rank term from the coefficient of $\xi^N$.

This excludes a finite complex neighborhood of a real Schur point in these degree-uniform operator coefficient norms. It does not exclude a bound for the contracted source trace, a norm allowing controlled growth with degree, or the desired physical pressure estimate. In particular, it does not contradict the first-derivative result in [ward-macdonald-schur-transverse-boundary.md](ward-macdonald-schur-transverse-boundary.md).

## Statement

Retain the normalization of [ward-macdonald-density-conjugation.md](ward-macdonald-density-conjugation.md):

$$
G_\xi
=R_\infty(\xi;q,u)\sum_{N\geq0}\xi^NW_N(h,u)D_N(h,u),
\qquad
R_\infty=(\xi;q)_\infty(\xi u;u)_\infty,
$$

$$
W_N=\frac1{(u;u)_N(u^Nh;h)_\infty},
\qquad
\mathcal Z(h)=\frac1{(h;h)_\infty}.
\tag{1}
$$

Here $D_N$ is the zero-extended normalized finite Macdonald density, and $D_0$ is the vacuum projection. Let

$$
\beta_m=\frac{1-u^m}{1-h^m},
\qquad
\sigma(h,u)=\sum_{m\geq1}\frac{1-\operatorname{Re}\beta_m}{m}.
\tag{2}
$$

Suppose $|h|<1$, $u=\overline h$, and $h\notin\mathbb R$. Then $|\beta_m|=1$, the series in (2) converges, and

$$
\sigma(h,\overline h)
=\frac12\sum_{m\geq1}\frac{|\beta_m-1|^2}{m}>0.
\tag{3}
$$

For every $N\geq1$ and every fixed $|q|<1$,

$$
\boxed{
\sup_{d\geq0}
\left\|[\xi^N]G_\xi\big|_{\Lambda_d}\right\|_{\mathrm{Hall}}
\geq
|\mathcal Z(h)|\,e^{N^2\sigma(h,\overline h)}.
}
\tag{4}
$$

Consequently, for every $\rho>0$,

$$
\sum_{N\geq0}\rho^N
\sup_{d\geq0}
\left\|[\xi^N]G_\xi\big|_{\Lambda_d}\right\|_{\mathrm{Hall}}
=\infty.
\tag{5}
$$

The independent thermal fugacity $q$ is unrestricted inside its strict disk. No specialization of $q$ to a native parameter is used.

## Haar compression

Let $\mathcal H$ be the ordinary Hall Hilbert space, and let $\Pi_N$ project onto the Schur functions with at most $N$ rows. Specialization to the eigenvalues of $U\in U(N)$ defines

$$
R_N:\mathcal H\longrightarrow L^2(U(N)).
$$

Its restriction to $\Pi_N\mathcal H$ is an isometry onto the closed span of polynomial characters, and $R_N^*R_N=\Pi_N$. Define the second-quantization operator by

$$
\Gamma(\beta)p_\nu
=\left(\prod_{m\in\nu}\beta_m\right)p_\nu.
$$

For strict native parameters, set

$$
w_N(U)
=\exp\!\left[
\sum_{m\geq1}\frac{1-\beta_m}{m}|p_m(U)|^2
\right],
\qquad
T_N(w_N)=R_N^*M_{w_N}R_N.
\tag{6}
$$

The defining series is uniformly convergent on $U(N)$, so $w_N$ is continuous and bounded. The exact density identity is

$$
\boxed{
W_ND_N=\mathcal Z(h)\,\Gamma(\beta)T_N(w_N).
}
\tag{7}
$$

To check the scalar normalization, divide the ordinary finite Macdonald density by Haar measure. Its nonconstant factor is

$$
\prod_{i\ne j}
\frac{(hz_i/z_j;h)_\infty}{(uz_i/z_j;h)_\infty}
=
\exp\!\left[
\sum_{m\geq1}\frac{1-\beta_m}{m}
\bigl(|p_m(U)|^2-N\bigr)
\right].
\tag{8}
$$

The finite Macdonald mass from [ward-hall-thermal-source.md, equation (5)](ward-hall-thermal-source.md#width-projection-and-normalization) gives

$$
\int_{U(N)}w_N(U)\,dU
=(h;h)_\infty W_N.
\tag{9}
$$

Equivalently, the Haar integral of the factor in (8) is

$$
\left(\frac{(u;h)_\infty}{(h;h)_\infty}\right)^N
(h;h)_\infty W_N,
$$

and the constant multiplier passing from (8) to (6) cancels the displayed $N$th power. The stable native Gram operator relative to the Hall product is $\Gamma(\beta^{-1})$. The normalized finite Gram operator is $T_N(w_N)/((h;h)_\infty W_N)$; multiplying it by the inverse stable Gram operator proves (7).

On $u=\overline h$, $\Gamma(\beta)$ is unitary. Moreover,

$$
|w_N(U)|
=\exp\!\left[
\sum_{m\geq1}
\frac{1-\operatorname{Re}\beta_m}{m}|p_m(U)|^2
\right]
\leq e^{N^2\sigma},
\tag{10}
$$

with equality at $U=I_N$.

## Coherent input

For $0<t<1$, use the Hall coherent vector

$$
k_t
=\exp\!\left[\sum_{m\geq1}\frac{Nt^m p_m}{m}\right]
=\sum_{\ell(\lambda)\leq N}
t^{|\lambda|}s_\lambda(1^N)s_\lambda,
\qquad
\|k_t\|^2=(1-t^2)^{-N^2}.
\tag{11}
$$

Its finite specialization is

$$
R_Nk_t(U)=\det(I_N-tU)^{-N}.
$$

Shift every partition by one full column:

$$
f_t
=\sum_{\ell(\lambda)\leq N}
t^{|\lambda|}s_\lambda(1^N)s_{\lambda+(1^N)}.
\tag{12}
$$

Then $f_t$ is supported on partitions with exactly $N$ rows,

$$
\|f_t\|=\|k_t\|,
\qquad
R_Nf_t(U)=\det(U)R_Nk_t(U).
\tag{13}
$$

Thus $k_t$ and $f_t$ induce the same normalized Haar probability measure

$$
d\mu_t(U)=\frac{|R_Nk_t(U)|^2}{\|k_t\|^2}\,dU.
$$

This measure concentrates at $I_N$. Indeed, the Hall adjoint relation
$p_1^\perp k_t=Nt\,k_t$ gives the exact identity

$$
\int p_1(U)\,d\mu_t(U)=Nt.
$$

If $z_1,\ldots,z_N$ are the eigenvalues of $U$, then

$$
\int\sum_{j=1}^N|z_j-1|^2\,d\mu_t(U)
=2N(1-t)\longrightarrow0.
\tag{14}
$$

Continuity of $w_N$, compactness, and (14) imply

$$
\begin{aligned}
\frac{\|T_N(w_N)f_t-w_N(I_N)f_t\|}{\|f_t\|}
&\leq
\left(\int|w_N(U)-w_N(I_N)|^2\,d\mu_t(U)\right)^{1/2}\\
&\longrightarrow0.
\end{aligned}
\tag{15}
$$

Combining (7), unitarity of $\Gamma(\beta)$, and (15) gives

$$
\lim_{t\uparrow1}
\frac{\|W_ND_Nf_t\|}{\|f_t\|}
=|\mathcal Z(h)|\,|w_N(I_N)|
=|\mathcal Z(h)|e^{N^2\sigma}.
\tag{16}
$$

Together with (10), this also proves the exact finite-rank norm

$$
\|W_ND_N\|_{\mathrm{Hall}}
=|\mathcal Z(h)|e^{N^2\sigma}.
\tag{17}
$$

## Complete grand coefficient

Write $R_\infty=\sum_{j\geq0}r_j\xi^j$, with $r_0=1$. Then

$$
C_N:=[\xi^N]G_\xi
=\sum_{M=0}^Nr_{N-M}W_MD_M.
\tag{18}
$$

For every $M<N$, the exact-row vector (12) lies in the specialization kernel: $R_Mf_t=0$. Formula (7) therefore gives $D_Mf_t=0$. Hence

$$
C_Nf_t=W_ND_Nf_t.
\tag{19}
$$

The complete grand factor has thus been retained, and all its lower-rank terms vanish on the chosen input. Equations (16) and (19) prove (4). Each $C_N$ is degree preserving, so its Hilbert-space norm is the supremum of its homogeneous-block norms. Equivalently, one may first truncate (12) in degree and then pass to the limit; every truncation still has exactly $N$ rows.

## Metric and coefficient consequence

The canonical positive metric obtained by taking the absolute value of the native power-sum Gram coefficients is

$$
\|p_\nu\|_{\mathrm{abs}}^2
=z_\nu\prod_{m\in\nu}
\left|\frac{1-h^m}{1-u^m}\right|.
\tag{20}
$$

On $u=\overline h$, every factor in (20) equals one. Thus (4)–(5) hold unchanged in this metric. A balanced similarity using a square root of $\Gamma(\beta)$ is also unitary on this line and preserves the same norm.

A joint Wiener norm in $\xi,q,h,u$, with a supremum over homogeneous degree for each operator coefficient, dominates the pointwise rank coefficient norm at every parameter point inside its radii. Choosing any nonreal $h$ with $0<|h|<\min(H,U)$ and $u=\overline h$ therefore makes that joint norm infinite for every $\rho>0$ and every $H,U>0$. Likewise, every complex neighborhood of a real strict Schur point $(s,s)$ contains a pair $(s+i\varepsilon,s-i\varepsilon)$ to which (4) applies.

The obstruction is the $e^{N^2\sigma}$ growth of the complete rank coefficient in a degree-uniform operator norm. Passing from the full operator to a thermally weighted trace may remove the vectors used here; no conclusion about that trace or about the physical pressure follows from this argument.
