# Complete Hall bath boundary product

The scalar bath and finite Macdonald norm together have a bound independent of the insertion partition and finite rank. In particular, their complete product costs no source-degree thermal poles. Native metric positivity then gives an all-rank, all-source-degree estimate at positive real parameters, with universal exponential base two. This is not yet a joint coefficient-norm estimate in the thermal and Hall parameters. The derivation also corrects a normalization in the earlier zero-Hall-parameter endpoint. These results await independent review.

## Boundary product

Use the finite Macdonald parameters $(h,u)$ and the notation of [the thermal-source formula](ward-hall-thermal-source.md):

$$
W_N(h,u)=\frac1{(u;u)_N(u^Nh;h)_\infty},
\qquad
D_{N,\lambda}(h,u)
=\prod_{i=1}^{\ell(\lambda)}
\frac{(u^{N-i+1};h)_{\lambda_i}}
     {(hu^{N-i};h)_{\lambda_i}}.
\tag{1}
$$

Here $N\ge1$, $\ell=\ell(\lambda)\le N$, and $(a;q)_m=\prod_{j=0}^{m-1}(1-aq^j)$. Set $\mathcal Z(H)=(H;H)_\infty^{-1}$ and $\delta=1-H$. For a joint Taylor series, $\|\cdot\|_{H,U}$ denotes the absolute coefficient norm.

For nonempty $\lambda$, the exact cancellation already proved in the thermal-source formula is

$$
W_ND_{N,\lambda}
=\frac1{(u;u)_{N-\ell}}
\frac1{(u^Nh^{\lambda_1};h)_\infty}
\prod_{i=1}^{\ell-1}
\frac1{(u^{N-i}h^{\lambda_{i+1}};h)_{\lambda_i-\lambda_{i+1}+1}}
\frac1{(u^{N-\ell}h;h)_{\lambda_\ell}}.
\tag{2}
$$

Every factor on the right has nonnegative joint Taylor coefficients. Separate the first factor from each middle interval and from the infinite interval:

$$
\begin{aligned}
\frac1{(u^{N-i}h^{\lambda_{i+1}};h)_{\lambda_i-\lambda_{i+1}+1}}
&=\frac1{1-u^{N-i}h^{\lambda_{i+1}}}
  \prod_{j=\lambda_{i+1}+1}^{\lambda_i}\frac1{1-u^{N-i}h^j},\\
\frac1{(u^Nh^{\lambda_1};h)_\infty}
&=\frac1{1-u^Nh^{\lambda_1}}
  \prod_{j>\lambda_1}\frac1{1-u^Nh^j}.
\end{aligned}
\tag{3}
$$

The nonseparated factors in (3), together with the last factor of (2), cover each positive thermal exponent $j\ge1$ exactly once. At $h=H$, $u=U$, each is at most $(1-H^j)^{-1}$. The separated factors have the distinct Hall exponents $N-\ell+1,\ldots,N$ and are at most $(1-U^a)^{-1}$. They complete the initial product $(U;U)_{N-\ell}^{-1}$. Consequently,

$$
\boxed{
\|W_ND_{N,\lambda}\|_{H,U}
=W_N(H,U)D_{N,\lambda}(H,U)
\le\frac{\mathcal Z(H)}{(U;U)_N}
\le\frac{\mathcal Z(H)}{(U;U)_\infty},
\quad 0\le H,U<1.
}
\tag{4}
$$

For the empty partition, the same statement follows directly from (1), with $D_{N,\varnothing}=1$. Thus (4) is uniform in $N$ and $|\lambda|$. Unlike the earlier estimate by counting all finite factors separately, it introduces no power of $\delta^{-1}$. This gain spends the unrestricted partition pressure $\mathcal Z(H)$; it does not retain the smaller pressure $\mathcal Z_U(H)$ used for the growing-tail error.

## Native positive metric

Let $K_{N,r}(A,B)$ be the paired source in the thermal-source note and let $\eta\vdash r\ge1$. Define its complete contraction

$$
\mathcal C_{N,\eta}(h,u)
=W_N(h,u)\langle K_{N,r}(A,B),s_\eta[AB]\rangle_{A,B}.
\tag{5}
$$

The two source pairings in (5) are ordinary Hall pairings. Native Cauchy and finite Macdonald orthogonality give

$$
K_{N,r}(A,B)
=(-1)^r\sum_{\substack{\lambda\vdash r\\\ell(\lambda)\le N}}
D_{N,\lambda}\,Q_\lambda[B;h,u]
P_\lambda\!\left[\frac{\epsilon A}{1-u};h,u\right],
\qquad p_m[\epsilon]=(-1)^{m-1}.
\tag{6}
$$

For real $0\le h,u<1$, write $P_\lambda=\sum_{\nu\vdash r}a_{\lambda\nu}p_\nu$ and $Q_\lambda=b_\lambda P_\lambda$. Define

$$
(1-h)_\nu=\prod_{m\in\nu}(1-h^m),
\qquad
O_{\nu\lambda}
=a_{\lambda\nu}
\sqrt{b_\lambda z_\nu\frac{(1-h)_\nu}{(1-u)_\nu}}.
\tag{7}
$$

The stable native metric has $\langle p_\nu,p_\nu\rangle_{h,u}=z_\nu(1-h)_\nu/(1-u)_\nu$. Its orthonormality relation says that $O$ is a real orthogonal matrix. In particular, $\sum_\lambda O_{\nu\lambda}^2=1$.

The full Hall contraction is

$$
\boxed{
\mathcal C_{N,\eta}(h,u)
=(-1)^r\sum_{\nu\vdash r}
\frac{\chi^{\eta'}(\nu)}{(1-h)_\nu}
\sum_{\substack{\lambda\vdash r\\\ell(\lambda)\le N}}
W_ND_{N,\lambda}\,O_{\nu\lambda}^{2}.
}
\tag{8}
$$

Indeed, the coefficient of $p_\nu[A]p_\nu[B]$ in $s_\eta[AB]$ is $\chi^\eta(\nu)/z_\nu$, and the two Hall pairings contribute $z_\nu^2$. The sign alphabet changes $\chi^\eta$ to $\chi^{\eta'}$. Substitution of (7) gives (8).

Equations (4) and (8), together with $|\chi^{\eta'}(\nu)|\le f^\eta$, prove

$$
\boxed{
|\mathcal C_{N,\eta}(h,u)|
\le\frac{f^\eta\mathcal Z(h)}{(u;u)_N}
\sum_{\nu\vdash r}\frac1{(1-h)_\nu}
\le\frac{f^\eta p(r)}{(u;u)_N}\,
\delta^{-r}\mathcal Z(h)
\le\frac{2^{r-1}f^\eta}{(u;u)_N}\,
\delta^{-r}\mathcal Z(h).
}
\tag{9}
$$

Here $h$ and $u$ are evaluated at positive real points and $\delta=1-h$. This is an all-rank estimate. It does not require $N$ to be large compared with $r$.

## Complete grand factor

For $r>0$, put

$$
\mathcal C_\eta(\xi;h,u)
=(\xi;u)_\infty\sum_{N\ge1}\xi^N\mathcal C_{N,\eta}(h,u).
\tag{10}
$$

The entire Ward prefactor remains in (10). Taking only the absolute $\xi$ coefficient norm, with $h,u$ still fixed positive real numbers, gives

$$
\boxed{
\|\mathcal C_\eta(\xi;h,u)\|_{\xi;\rho}
\le\frac{(-\rho;u)_\infty}{(\rho;u)_\infty}
f^\eta p(r)\delta^{-r}\mathcal Z(h),
\qquad 0\le\rho<1.
}
\tag{11}
$$

Use $\| (\xi;u)_\infty\|_{\xi;\rho}=(-\rho;u)_\infty$, enlarge the rank sum to $N\ge0$, and apply $\sum_{N\ge0}\rho^N/(u;u)_N=(\rho;u)_\infty^{-1}$. Equation (11) does not introduce any source-degree cost depending on $h$ or $u$.

## Endpoint correction and remaining coefficient estimate

The stable double-source contraction is

$$
\left\langle
\Omega\!\left[\frac{\epsilon AB}{1-h}\right]_{(r,r)},
s_\eta[AB]\right\rangle_{A,B}
=\sum_{\nu\vdash r}\frac{\chi^{\eta'}(\nu)}{(1-h)_\nu}.
\tag{12}
$$

There is no factor $1/z_\nu$ in (12). It is therefore generally different from $s_{\eta'}[1/(1-h)]$. For example, at $h=0$ and $\eta=(1^r)$, (12) is $p(r)$. This corrects the former normalization in the zero-parameter endpoint of [the rank-one bath note](ward-hall-rank-one-bath-shift.md), whose affected equations have been updated. The endpoint's coefficientwise-positive argument remains valid and proves

$$
\left\|\langle K_{N,r}(A,B;h,0),s_\eta[AB]\rangle\right\|_H
\le f^\eta p(r)\delta^{-r}\mathcal Z(H)
\le 2^{r-1}f^\eta\delta^{-r}\mathcal Z(H).
\tag{13}
$$

The rank-one theorem is unaffected: its separated coherent sources contract by the internal Cauchy identity, a different calculation from (12).

Equation (4) itself is a joint $(h,u)$ coefficient-norm theorem. Equations (9) and (11) use the squares of entries of a real orthogonal matrix and therefore control evaluated positive parameters only. Their proof cannot replace those squares by joint coefficient norms while retaining orthogonality. The remaining general step is a bound of the same order for $\|\mathcal C_{N,\eta}\|_{H,U}$, or directly for the completed grand sum, at nonzero $U$. Keeping the complete bath and the signed source together is essential at that step.
