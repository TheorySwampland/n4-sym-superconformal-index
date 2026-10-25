# Finite native-nome reconstruction at the physical point

Date: 2026-10-25. Batch 42. The exploration entry was reread in full. This note replaces the unresolved infinite-order interchange at the actual one-nome point by a finite signed polynomial with an explicit error. Nome degree $348N^2$ requires exactly $12N$ original Fredholm sectors. After the controlled low sectors are removed, the remaining physical value is carried by the finite corridor $2N/5<m\le12N$. This result is valid whether the physical marked series has positive radius or zero radius. It does not estimate the signed value of that remaining corridor. The derivation and interval certificate await separate review.

## Physical quantity and result

Along the complete native-nome curve, use

$$
x=\omega^2p^{17},\qquad q=p^{50},\qquad
\omega=e^{2\pi i/3},\qquad
f_k(p)=1-\frac{(1-\omega^{2k}p^{17k})^3}{(1-p^k)(1-p^{50k})}.
\tag{1}
$$

The physical evaluation is

$$
p_*=e^{-13/170-5\pi i/102},\qquad |p_*|=s=e^{-13/170}.
$$

Let

$$
R_N(p)=C(f(p))Z_N(f(p)),\qquad
C(f)=\prod_{k\ge1}(1-f_k),
$$

$$
Z_N(f)=\int_{U(N)}
\exp\sum_{k\ge1}\frac{f_k}{k}|\operatorname{Tr}U^k|^2\,dU.
\tag{2}
$$

This is the exact normalized index $I_N/I_\infty=a_{N,0}$, with the same ratio for $U(N)$ and $SU(N)$. It is holomorphic throughout $|p|<1$ at every fixed $N$.

Set

$$
D_N=348N^2,\qquad
P_N(p)=1+\sum_{m=1}^{12N}T_{D_N}G_N^{(m)}(p),
\tag{3}
$$

where $T_D$ is the nome Taylor polynomial on the curve (1), and the sectors retain the complete source. Then

$$
\boxed{
P_N=T_{D_N}R_N,
\qquad
|R_N(p_*)-P_N(p_*)|
\le41\exp\left(64+64N-\frac7{10}N^2\right).
}
\tag{4}
$$

In particular, for $N\ge320$ the error is at most $41e^{64}e^{-N^2/2}$.

The low-sector removal is also quantitative. Put $M_N=\lfloor2N/5\rfloor$ and

$$
Q_N(p_*)=1+\sum_{m=M_N+1}^{12N}(T_{D_N}G_N^{(m)})(p_*).
\tag{5}
$$

For every integer $N\ge1040$,

$$
\boxed{
\begin{aligned}
|R_N(p_*)-Q_N(p_*)|
\le{}&\frac{e^{-N/80}}{1-e^{-N/80}}
+41e^{64}e^{-N^2/2}\\
&+\frac{82}{5}Ne^{120}e^{-7N^2/10}.
\end{aligned}
}
\tag{6}
$$

Equation (6) is an approximation of the actual complex physical index ratio, not merely a formal identity or a bound at a smaller nome. No infinite sector sum is evaluated at $p_*$.

## Uniform circle bound for the complete index

Use the larger nome circle

$$
R=\frac{19}{20}>s.
$$

On this circle, the exact source decomposition is

$$
f_k=-\frac{p^k}{1-p^k}-\frac{p^{50k}}{1-p^{50k}}
+\frac{3\omega^{2k}p^{17k}-3\omega^{4k}p^{34k}}
{(1-p^k)(1-p^{50k})}.
\tag{7}
$$

The pure-vector term has the useful real-part bound

$$
\Re\left(-\frac z{1-z}\right)\le\frac{|z|}{1+|z|}.
$$

Consequently, uniformly in the angular coordinate of $p$,

$$
\Re f_k(p)\le U_k(R):=
\frac{R^k}{1+R^k}
+\frac{3(R^{17k}+R^{34k})}{(1-R^k)(1-R^{50k})}
+\frac{R^{50k}}{1-R^{50k}}.
\tag{8}
$$

Every term decreases with $k$, and the exact rational check gives

$$
U_4(R)<0.958355<1.
\tag{9}
$$

Thus no mode $k\ge4$ can contribute positive Haar pressure anywhere on this circle. The new exhaustive interval certificate treats the first three modes and proves

$$
\boxed{
\sup_{|p|=R}\sum_{k\ge1}\frac{(\Re f_k(p)-1)_+}{k}<8.
}
\tag{10}
$$

It uses 192-bit ball arithmetic on a complete adaptive angular cover with 623 accepted arcs. Every accepted arc has an upper pressure bound below $8$; their dyadic lengths sum exactly to the full circle. This is an interval cover, not a grid estimate. The geometric source tail is handled by (8)–(9), so no omitted mode is assumed small numerically.

The same certificate sums (8), including an explicit geometric tail, to obtain

$$
\sup_{|p|=R}\sum_{k\ge1}(\Re f_k(p))_+
\le\sum_{k\ge1}U_k(R)<62.
\tag{11}
$$

For a circle probability measure with moments $u_k$, equation (10) bounds its complete Haar pressure by $8$, since $|u_k|\le1$. The Poisson-smoothed Weyl estimate used in [batch 40](global-fredholm-reverse-profile-40.md) therefore gives

$$
\sup_{|p|=R}|Z_N(f(p))|
\le\exp(8N^2+64N).
\tag{12}
$$

The linear term allows $3N/2$ for the Weyl prefactor and $62N$ for the source correction. At $N=1$, the direct integral is smaller than the same bound.

The scalar normalization in (2) is

$$
C(f(p))
=\prod_{k\ge1}
\frac{(1-\omega^{2k}p^{17k})^3}{(1-p^k)(1-p^{50k})}.
$$

On $|p|=R$, elementary product bounds give

$$
\begin{aligned}
\log|C(f(p))|
&\le\frac{3R^{17}}{1-R^{17}}
+\frac{-\log(1-R)}{1-R}
+\frac{R^{50}}{(1-R^{50})^2}\\
&<64.
\end{aligned}
\tag{13}
$$

For the middle term, $-\log(1-R)=\log20<3$. Equations (12)–(13) prove the complete circle bound

$$
\boxed{
\sup_{|p|=R}|R_N(p)|\le e^{64+8N^2+64N}.
}
\tag{14}
$$

The signed integrand is not replaced in the finite polynomial (3). The positive bound (14) is used only to estimate the analytic remainder of that polynomial.

## Native-degree cutoff and physical remainder

The exact signed onset from [batch 39](marked-one-nome-layer-39.md) is

$$
G_N^{(m)}(p)=O\bigl(p^{b_m}\bigr),\qquad b_m=m^2+17Nm.
\tag{15}
$$

Therefore the locally finite formal identity $R_N=1+\sum_{m\ge1}G_N^{(m)}$ has, through degree $D_N$, exactly the sectors in (3):

$$
b_{12N}=348N^2=D_N,
\qquad b_{12N+1}>D_N.
$$

This proves $P_N=T_{D_N}R_N$ coefficientwise without assigning any numerical value to the infinite sector sum.

The new certificate also proves

$$
\log(R/s)>\frac1{40},\qquad
\frac1{1-s/R}<41.
\tag{16}
$$

Both inequalities have elementary rational certificates using a truncated positive exponential series and an upper bound for $-\log(1-1/20)$. Cauchy's remainder estimate, applied to the actual holomorphic function $R_N$ and the bound (14), yields

$$
\begin{aligned}
|R_N(p_*)-T_{D_N}R_N(p_*)|
&\le\frac{e^{64+8N^2+64N}(s/R)^{D_N+1}}{1-s/R}\\
&\le41e^{64+64N-(348/40-8)N^2},
\end{aligned}
$$

which is (4). This argument is unaffected by the convergence radius of the marked coefficient series in $u$.

## Complete sector on the larger nome circle

To remove low sectors from the finite polynomial, their Taylor remainders must be bounded separately. A small complete value at $p_*$ alone would not control a Taylor polynomial with many cancelling terms.

Use the pure-vector-subtracted sector contour with ratio $\rho=7/10$. On $|p|=R$, both $|x|=R^{17}$ and $|q|=R^{50}$ are below $\rho<R$. The two reference Haar integrals satisfy

$$
\int_{U(m)}|W_{m,p}(U)|\,dU
\le(R;R)_\infty^{-1}<e^{60}.
\tag{17}
$$

For the remaining source, define

$$
\Delta_k(R)=(1+R^k)
\left[\frac{1+R^{50k}}{(1-R^{17k})^3}-1\right].
$$

The complete residual covariance obeys $|\delta_k|\le\Delta_k(R)$. The cross-factor cost is bounded by

$$
\Lambda_R(\rho)
=-2\log(1-\rho)-\log(1-\rho R)-\log(1-\rho/R).
$$

The new exact rational certificate, with all source tails included, gives

$$
\Lambda_R(\rho)
+\sum_{k\ge1}\frac{\Delta_k(R)}k
(2+\rho^k+\rho^{-k})
<45.527338<50.
\tag{18}
$$

For example, the residual tail after mode $K$ uses

$$
\Delta_k(R)\le
\frac{8R^{17k}}{(1-R^{17(K+1)})^3},\qquad k\ge K+1,
$$

and three geometric sums of ratios $R^{17}$, $\rho R^{17}$, and $R^{17}/\rho$, all below one. Thus (18) is not a finite-mode estimate.

Equations (17)–(18) and the exact sector contour imply, after dropping only helpful prefactors,

$$
\boxed{
\sup_{|p|=R}|G_N^{(m)}(p)|\le e^{120+50m^2}.
}
\tag{19}
$$

Applying (16) and Cauchy's remainder bound again gives

$$
|G_N^{(m)}(p_*)-(T_{D_N}G_N^{(m)})(p_*)|
\le41e^{120+50m^2-D_N/40}.
$$

For $m\le2N/5$, this becomes

$$
\boxed{
|G_N^{(m)}(p_*)-(T_{D_N}G_N^{(m)})(p_*)|
\le41e^{120}e^{-7N^2/10}.
}
\tag{20}
$$

## Removal of the low-sector part

The signed self-weight result at the same physical point, proved in [batch 40](marked-complementary-sector-40.md), controls the complete sectors:

$$
|G_N^{(m)}(p_*)|\le e^{13m-mN/40}
\quad\text{for }m\le7N/10.
\tag{21}
$$

For $N\ge1040$ this is at most $e^{-mN/80}$. In particular it applies to every sector removed in (5). Summing (20) and (21) through $M_N\le2N/5$ gives

$$
\sum_{m=1}^{M_N}|(T_{D_N}G_N^{(m)})(p_*)|
\le\frac{e^{-N/80}}{1-e^{-N/80}}
+\frac{82}{5}Ne^{120}e^{-7N^2/10}.
$$

Together with (4), this proves (6).

## Finite mark and norm conditioning

The same construction retains a finite mark variable without postulating an infinite marked series. Define

$$
\mathcal P_{N,D}(u)
=\sum_{r=0}^{12N}(T_{D_N}a_{N,r})(p_*)u^r
=1+\sum_{m=1}^{12N}(1-u)^m(T_{D_N}G_N^{(m)})(p_*).
\tag{22}
$$

The equality is an exact finite binomial transform. In particular $\mathcal P_{N,D}(0)=P_N(p_*)$ and $\mathcal P_{N,D}(1)=1$. It is an actual polynomial even if the untruncated mark series has zero radius at $p_*$.

Let $\mathcal Q_{N,D}(u)$ be the second expression in (22) with the sum restricted to $M_N<m\le12N$. For every fixed $U\ge0$, if $N\ge80[13+\log(1+U)]$, equations (20)–(21) give

$$
\boxed{
\begin{aligned}
\sup_{|u|\le U}|\mathcal P_{N,D}(u)-\mathcal Q_{N,D}(u)|
\le{}&\frac{e^{-N/80}}{1-e^{-N/80}}\\
&+\frac{82}{5}N
\exp\left[120-\frac7{10}N^2+\frac{2N}{5}\log(1+U)\right].
\end{aligned}
}
\tag{23}
$$

Indeed, each omitted sector is multiplied by $|1-u|^m\le(1+U)^m$. This costs only a linear-rank exponential on a fixed compact mark set. Equation (23) controls the complete finite-jet marked family; it does not identify it with an untruncated Gaussian mark expectation away from $u=0$.

There is also a uniform bound on the conditioning of the two finite coefficient bases. Let

$$
g_m=(T_{D_N}G_N^{(m)})(p_*),\qquad
c_r=(T_{D_N}a_{N,r})(p_*),\qquad 0\le m,r\le12N,
$$

with $g_0=1$. Both directions of the binomial transform have $\ell^1$ operator norm at most $2^{12N}$. Hence

$$
\boxed{
2^{-12N}\sum_m|g_m|
\le\sum_r|c_r|
\le2^{12N}\sum_m|g_m|.
}
\tag{24}
$$

This keeps the $N^2$ growth scale intact: changing from original sectors to the physical Taylor mark costs at most $12N\log2$ in the logarithmic norm.

The finite-rank background from the dual representation has the same property. Use the dual coefficient $b_{N,r}$ defined in [batch 41](marked-dual-beta-resummation-41.md), and normalize before truncation:

$$
\widehat b_r=(T_{D_N}[C(f(p))b_{N,r}(p)])(p_*)
=\binom{N+r}{N}c_r.
$$

Since $r\le12N$, the binomial factor lies between $1$ and $2^{13N}$. Therefore

$$
\boxed{
\sum_r|c_r|\le\sum_r|\widehat b_r|
\le2^{13N}\sum_r|c_r|.
}
\tag{25}
$$

The placement of $C(f(p))$ inside the nome truncation is intentional; no cancellation-sensitive scalar multiplication after truncation is substituted for it. Equations (24)–(25) imply equality of the three limiting upper $N^2$ logarithmic norms whenever they are considered along the same ranks. They do not give a lower bound on the single physical value $R_N(p_*)$.

Finally, Parseval gives

$$
\sum_r|c_r|^2
=\int_0^{2\pi}|\mathcal P_{N,D}(e^{i\theta})|^2\frac{d\theta}{2\pi}.
\tag{26}
$$

Its square root and $\sum_r|c_r|$ differ by a factor at most $\sqrt{12N+1}$. Thus finite mark norms, the finite signed sector vector, and the normalized dual-background vector are comparable on the required quadratic-rank scale without any infinite-mark interchange. The unresolved task can be posed as a bound on these finite signed objects, with (23) removing their low-sector part uniformly on compact mark sets.

## Meaning for the unresolved marked tail

The unrestricted physical marked radius remains undecided. The exact dual insertion and beta transform in [batch 41](marked-dual-beta-resummation-41.md) do not by themselves give a lower or upper signed growth rate. The new [admissible one-mode theorem](admissible-one-mode-zero-radius-42.md) proves that zero radius can occur even with an admissible Gaussian cycle and every marked coefficient integrable; it does not identify the complete physical source as such a point. The present result takes the alternative route: the finite approximation (5) and its rigorous error require no analytic mark neighborhood at the actual physical source.

The remaining polynomial has physical nome degree proportional to $N^2$ and only a linear number of sector sizes. Its coefficients and their complex phases remain intact. Controlling its signed value is still a substantial problem; the finite reduction does not imply confinement, a nonzero canonical pressure, or the original coefficient-window entropy formula. It also concerns the particular one-nome curve (1), not a uniform statement over the full physical fugacity domain.

The [certificate](marked_native_jet_certificate_42.py) and its [output](marked-native-jet-certificate-42.json) record the full angular cover, all infinite-mode tails, the normalization bounds, and both Cauchy margins. They can be reproduced with

```sh
uv run research/n4-sym-index-dressed-entropy/work/marked_native_jet_certificate_42.py
```
