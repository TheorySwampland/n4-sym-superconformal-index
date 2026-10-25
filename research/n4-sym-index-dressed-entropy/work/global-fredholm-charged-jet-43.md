# Complete far-sector jet from the charged norm

Date: 2026-10-25. Batch 43, based on commit `5e61708`. The exploration entry was reread in full. This note retains the exact determinant-charge projection in the contracted Hilbert–Schmidt norm. A two-unitary Cauchy representation bounds that norm without the earlier Bessel step. On a small auxiliary physical circle, the resulting positive source is confined uniformly in rank. Cauchy extraction then controls **every retained physical coefficient** in a new macroscopic sector interval, with the actual complete self weight present.

This removes the complete $24N^2$ jets for $\lceil43N/2\rceil\le m\le24N$ on the entire disk $|x|\le2/7$. It does not bound the complete analytic sectors at that outer radius, nor resolve the remaining signed polynomial or entropy proposition.

## Result

Fix

$$
p=\frac9{10}-\frac i4,\qquad r=\frac27,\qquad
G_N^{(m)}(x)=\sum_{j\ge0}c_{m,N,j}(p)x^{mN+j},\qquad D=24N^2.
\tag{1}
$$

For every pair of positive integers $m,N$ satisfying
$\lceil43N/2\rceil\le m\le24N$,

$$
\boxed{
\sum_{j=0}^{D-mN}r^{mN+j}|c_{m,N,j}(p)|
\le2^{37}e^{-2N^2}.
}
\tag{2}
$$

In particular, if

$$
V_N(x)=\sum_{m=\lceil43N/2\rceil}^{24N}T_{24N^2}G_N^{(m)}(x),
$$

then

$$
\boxed{
\sup_{|x|\le2/7}|V_N(x)|
\le2^{39}N e^{-2N^2}.
}
\tag{3}
$$

The coefficient norm in (2) is stronger than the pointwise conclusion in (3). It includes all physical surplus allowed by the reconstruction cutoff, not only a leading monomial or a fixed-width band.

Combining (3) with [the exact finite reconstruction](global-fredholm-resummation-37.md), the normalized SU index $R_N=I_N/I_\infty$ satisfies

$$
\boxed{
\sup_{|x|\le2/7}
\left|R_N(x)-1-
\sum_{m=1}^{\lceil43N/2\rceil-1}T_{24N^2}G_N^{(m)}(x)\right|
\le2^{39}N e^{-2N^2}
+\frac{4e^3}{3}e^{-25N^2/12}.
}
\tag{4}
$$

The rank-independent adjoint subtraction cancels in this normalized SU ratio, as in the complete sector identity. No normalization or observable is changed here.

## Exact charge-projected norm

Retain the full sequences

$$
\begin{aligned}
\delta_k(x)&=(1-p^k)
\left[\frac{1-x^{3k}/p^k}{(1-x^k)^3}-1\right],\\
\eta_k&=2-p^k-p^{-k},\qquad
\alpha_k=x^{-k}\delta_k,\qquad
\beta_k=x^k(\delta_k+\eta_k),\\
F_x(U)&=\exp\sum_{k\ge1}\frac{p^k-\delta_k(x)}k
|\operatorname{Tr}U^k|^2.
\end{aligned}
\tag{5}
$$

Put $d=mN$ and use the contracted matrix

$$
C_{h,j}(F)_{\lambda\mu}
=\int_{U(m)}F(U)\det(U)^{-N}
s_\lambda(U)s_\mu(U^{-1})\,dU,
\quad |\lambda|=h,\ |\mu|=j,
\quad\ell(\lambda),\ell(\mu)\le m.
$$

For $0\le z<1$, define

$$
\mathscr S_N(z;F)=\sum_{j\ge0}z^j
\|C_{d+j,j}(F)\|_{\rm HS}^2.
\tag{6}
$$

Let $0<a,b<1$, and let

$$
K_a(U,V^{-1})
=\exp\sum_{k\ge1}\frac{a^k}{k}
\operatorname{Tr}U^k\operatorname{Tr}V^{-k}.
$$

The exact identity is

$$
\boxed{
\begin{aligned}
a^d\mathscr S_N(ab;F)
={}&\int_{U(m)^2}F(U)\overline{F(V)}
\det(VU^{-1})^N\\
&\quad\times K_a(U,V^{-1})K_b(V,U^{-1})\,dU\,dV.
\end{aligned}
}
\tag{7}
$$

Indeed, the two Schur Cauchy kernels supply the factor $a^{|\lambda|}b^{|\mu|}$. Center invariance of $F$ forces $|\lambda|-|\mu|=d$, so that factor is $a^d(ab)^j$. The remaining integral is exactly the squared modulus of the matrix entry. Each Cauchy expansion converges absolutely on the compact unitary contours for $a,b<1$.

For the actual full self weight in (5), taking the modulus in (7), and only then using
$2\Re(U_k\overline{V_k})\le|U_k|^2+|V_k|^2$, gives

$$
\boxed{
a^d\mathscr S_N(ab;F_x)\le Z_m(v(x))^2,
\qquad
v_k(x)=\Re[p^k-\delta_k(x)]+\frac{a^k+b^k}{2},
}
\tag{8}
$$

where $Z_m(v)=\int\exp[\sum_k v_k|\operatorname{Tr}U^k|^2/k],dU$.

Each variable in (7) carries one self factor. Therefore its real source in (8) is $\Re(p^k-\delta_k)$, rather than the $2\Re(p^k-\delta_k)$ produced by the earlier one-unitary Bessel bound. The explicit charge factor $a^{-d}$ is the cost of preserving this distinction. Both self factors and the full reverse-degree sum remain present.

## Rank-uniform confined bound

For a real sequence $v$ such that $v_k^+=\max(v_k,0)<1$ and $\sum_kv_k^+<\infty$,

$$
\boxed{
Z_m(v)\le\prod_{k\ge1}(1-v_k^+)^{-1},\qquad m\ge1.
}
\tag{9}
$$

To prove this, increase the source to $v^+$, expand its exponential in power sums, and use ordinary Haar orthogonality:
$\int|p_\nu(U)|^2dU\le z_\nu$. The resulting nonnegative sum is
$\sum_\nu(v^+)_\nu=\prod_k(1-v_k^+)^{-1}$. This is a finite-rank theorem with an explicit convergent constant.

Choose

$$
u=\frac1{500},\quad A=\frac43,\quad B=\frac1{375},
\quad a=\frac7{40},\quad b=\frac{32}{1575}.
\tag{10}
$$

Then

$$
ab=AB=\frac4{1125}.
\tag{11}
$$

The complete small-circle spectral bounds from [batch 39](global-fredholm-signed-contraction-39.md) apply at these same $u,A,B$:

$$
\sup_{|x|=u}|\alpha_k(x)|\le A^k,
\qquad
\sup_{|x|=u}|\beta_k(x)|\le B^k.
\tag{12}
$$

The new scalar certificate proves, uniformly on that circle,

$$
\boxed{
v_k(x)<1\quad(k\ge1),\qquad
\prod_{k\ge1}(1-v_k(x)^+)^{-1}<2^{18}.
}
\tag{13}
$$

Here is the complete tail accounting. With $s_-=93/100$, use

$$
D_k(u)=|1-p^k|
\left[\frac{1+(u^3/s_-)^k}{(1-u^k)^3}-1\right],
\qquad
v_k(x)\le\Re p^k+D_k(u)+\frac{a^k+b^k}{2}.
\tag{14}
$$

The first 64 ceilings are checked exactly, with directed rational square-root bounds. The first ceiling is below $0.999281$. Their finite partition product is below $183819$.

For $K=65$ and $s_+=187/200$, the entire remaining positive mass is bounded by

$$
\begin{aligned}
T={}&\frac{s_+^K}{1-s_+}
+\frac2{(1-u^K)^3}
\left[\frac{3u^K}{1-u}
+\frac{(u^3/s_-)^K}{1-u^3/s_-}\right]\\
&+\frac12\left[\frac{a^K}{1-a}+\frac{b^K}{1-b}\right]
<0.194914<1.
\end{aligned}
\tag{15}
$$

Thus every omitted mode is below one. The elementary product inequality
$\prod(1-t_k)\ge1-\sum t_k$ for nonnegative $t_k$ bounds the omitted partition product by $(1-T)^{-1}$. The complete product is below $228321<2^{18}$, proving (13). No source mode is truncated in the theorem.

## Complete auxiliary sector

The [exact signed Schur contraction](global-fredholm-signed-contraction-39.md) and its matrix norm inequality give

$$
|x^{-d}G_N^{(m)}(x)|
\le |p|^{m^2} A^d\mathscr S_N(AB;F_x).
\tag{16}
$$

This inequality is applied after both cross kernels have been contracted against the complete complex self weight. Equations (8), (11), and (13) imply

$$
\boxed{
\sup_{|x|=u}|x^{-d}G_N^{(m)}(x)|
\le2^{36}|p|^{m^2}(A/a)^d,
\qquad m,N\ge1.
}
\tag{17}
$$

There is no restriction on sector aspect in this auxiliary-circle estimate. It includes the entire physical-surplus series. The original contour kernels converge on ratio $\rho=1/2$; the complete projected norm in (7) supplies the subsequent summable reverse-degree majorant. No interchange with an infinite sector sum is required.

## Entire finite jet

Since $G_N^{(m)}(x)=O(x^d)$, the quotient in (17) is analytic at zero. Cauchy's coefficient inequality and a finite geometric sum give, for every $J\ge0$,

$$
\sum_{j=0}^Jr^{d+j}|c_{m,N,j}|
\le\frac{2^{36}}{1-u/r}
\exp\left[m^2\log|p|+d\log\frac{Ar}{a}
+J\log\frac r u\right].
\tag{18}
$$

Here $1/(1-u/r)=1000/993<2$. The exact scalar certificate verifies

$$
\log|p|<-\frac{3409}{50000},\qquad
\log\frac{Ar}{a}=\log\frac{320}{147}<\frac{779}{1000},
\qquad
\log\frac r u=\log\frac{1000}{7}<\frac{2481}{500}.
\tag{19}
$$

Set $J=D-d=24N^2-mN$. For $43N/2\le m\le24N$, the upper quadratic expression in (18) decreases with $m$, because $779/1000<2481/500$. Its value at $m=43N/2$ is

$$
N^2\left[
-\frac{3409}{50000}\left(\frac{43}{2}\right)^2
+\frac{779}{1000}\frac{43}{2}
+\frac{2481}{500}\frac52
\right]
=-\frac{472541}{200000}N^2<-2N^2.
\tag{20}
$$

Equations (18)–(20) prove (2). The interval contains at most $3N$ integer sectors, so its total coefficient norm is below $3\cdot2^{37}Ne^{-2N^2}<2^{39}Ne^{-2N^2}$, proving (3). Combining with the unchanged reconstruction theorem proves (4).

## Scope and further contraction

The gain comes from retaining the determinant-charge projection through its exact two-unitary norm representation. It does not replace the full self multiplier by $W_{m,p}$, nor assume the small auxiliary circle is the physical evaluation point. The full physical jet is transferred to $|x|\le2/7$ only through the finite-degree estimate (18), whose complete cost appears in (20).

The new upper endpoint $\lceil43N/2\rceil-1$ leaves a substantial finite signed corridor. Complete physical sectors through $19N/25$ remain controlled locally by batch 41; the present far-sector result is global on the rational disk but concerns their complete finite jets. These scopes are distinct. No estimate of the intervening polynomial, nonvanishing statement, signed pressure theorem, or microcanonical entropy equality follows.

The complementary [inverse-Gram representation](global-fredholm-complete-inverse-gram-43.md) and [charged periodic-Schur representation](global-fredholm-charged-periodic-schur-43.md) retain the complex phase in the complete pure-reference matrix. They provide possible next tools for the remaining corridor. The present bound already includes the actual full self weight and does not depend on replacing those representations by a positive Hall–Littlewood product comparison.

## Author certificate

Run

```sh
uv run python research/n4-sym-index-dressed-entropy/work/global_fredholm_charged_jet_43.py
```

The [script](global_fredholm_charged_jet_43.py) and [output](global-fredholm-charged-jet-43.json) certify the full scalar mode bounds, positive product and tail, logarithms, and rate in (20) with exact rational arithmetic. A narrow internal check covered the charged Hilbert–Schmidt identity and its self-source coefficient; no missing degree or determinant factor was found. The remaining derivation and author certificate await separate independent review.
