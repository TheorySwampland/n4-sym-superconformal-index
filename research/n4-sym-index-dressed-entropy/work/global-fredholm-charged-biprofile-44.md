# Complete middle-sector jet from both charged profiles

Date: 2026-10-25. Batch 44, based on commit `3ee47cb`. The exploration entry was reread in full. This note keeps both forward and reverse power-sum profiles inside one positive Hilbert–Schmidt contraction, before applying the exact two-unitary charge identity. The complete complex self multiplier is retained through that contraction. This extends the complete physical-sector range from $m\le19N/25$ to $m\le13N/10$ at the same rational parameter point. A second application on a larger physical circle controls every omitted Taylor coefficient, so the improvement applies to the entire $24N^2$ jet used in the finite reconstruction.

## Result

Fix

$$
p=\frac9{10}-\frac i4,\qquad s=|p|,\qquad
r=\frac27,\qquad x_*=\frac{99i}{350},\qquad
\mathcal U=\{x:|x-x_*|\le10^{-6}\}.
\tag{1}
$$

Let $G_N^{(m)}$ be the complete averaged Fredholm sector, with its original normalization and all physical surplus degrees. Then

$$
\boxed{
\sup_{x\in\mathcal U}|G_N^{(m)}(x)|
\le\exp\left(16m-\frac{mN}{125}\right),
\qquad 1\le m\le\frac{13N}{10}.
}
\tag{2}
$$

In particular, for $N\ge4000$,

$$
\sup_{x\in\mathcal U}|G_N^{(m)}(x)|
\le e^{-mN/250}.
\tag{3}
$$

Put $D=24N^2$. The full physical Taylor remainder satisfies

$$
\boxed{
\sup_{|x|\le2/7}
|G_N^{(m)}(x)-T_DG_N^{(m)}(x)|
\le\frac73e^{-4N^2},
\qquad m\le\frac{13N}{10},\quad N\ge100.
}
\tag{4}
$$

Consequently the newly removable part of the exact reconstruction polynomial obeys, for $N\ge4000$,

$$
\boxed{
\sup_{x\in\mathcal U}
\left|\sum_{19N/25<m\le13N/10}T_{24N^2}G_N^{(m)}(x)\right|
\le
\frac{e^{-19N^2/6250}}{1-e^{-N/250}}
+\frac73N e^{-4N^2}.
}
\tag{5}
$$

Every retained physical degree is included in (5). The sector estimate is local in $x$; the Taylor remainder estimate is global on the rational disk. Neither statement controls the remaining middle sector interval or establishes the entropy proposition.

## Complete signed contraction

Use the full source sequences

$$
\begin{aligned}
\delta_k(x)&=(1-p^k)
\left[\frac{1-x^{3k}/p^k}{(1-x^k)^3}-1\right],\\
\eta_k&=2-p^k-p^{-k},\\
\alpha_k(x)&=x^{-k}\delta_k(x),\qquad
\beta_k(x)=x^k[\delta_k(x)+\eta_k],\\
F_x(U)&=\exp\sum_{k\ge1}\frac{p^k-\delta_k(x)}k
|\operatorname{Tr}U^k|^2.
\end{aligned}
\tag{6}
$$

The removable value of $\alpha_k$ at zero is understood. Put $d=mN$, and let

$$
C_{h,j}(F)_{\lambda\mu}
=\int_{U(m)}F(U)\det(U)^{-N}
s_\lambda(U)s_\mu(U^{-1})\,dU,
\quad |\lambda|=h,\ |\mu|=j,
\quad\ell(\lambda),\ell(\mu)\le m.
\tag{7}
$$

The [exact complete Schur contraction](global-fredholm-signed-contraction-39.md) is

$$
x^{-d}G_N^{(m)}(x)
=p^{m^2}\sum_{j\ge0}
\operatorname{Tr}
\bigl(A_{d+j}C_{d+j,j}(F_x)B_jC_{d+j,j}(F_x)^T\bigr).
\tag{8}
$$

Here $A_h$ and $B_j$ are finite-Schur compressions of the stable plethysms with power multipliers $\alpha_k$ and $\beta_k$. In particular, their construction performs plethysm before the finite-variable compression. The last factor in (8) is a transpose, not an adjoint.

For any sequence $\gamma=(\gamma_k)$, denote by $P_{|\gamma|,h}$ the finite-Schur compression of the stable plethysm with nonnegative power multipliers $|\gamma_k|$. It is positive semidefinite. The following weighted inequality retains **both** profiles:

$$
\boxed{
\left|\operatorname{Tr}(A_h C B_j C^T)\right|
\le\operatorname{Tr}
\bigl(P_{|\alpha|,h}C P_{|\beta|,j}C^*\bigr).
}
\tag{9}
$$

To prove it, write the Schur-to-normalized-power matrices as real matrices $E$ and $H$. With $\alpha_\nu=\prod_i\alpha_{\nu_i}$ and $\beta_\mu=\prod_i\beta_{\mu_i}$,

$$
A_h=E\operatorname{diag}(\alpha_\nu)E^T,
\qquad
B_j=H\operatorname{diag}(\beta_\mu)H^T.
$$

The matrices need not be square: their rows contain only partitions of length at most $m$, while the power basis remains stable. For $M=E^TCH$,

$$
\operatorname{Tr}(A_hCB_jC^T)
=\sum_{\nu,\mu}\alpha_\nu\beta_\mu M_{\nu\mu}^2.
$$

Taking the absolute value term by term gives
$\sum_{\nu,\mu}|\alpha_\nu\beta_\mu||M_{\nu\mu}|^2$, which is exactly the right side of (9). Thus no scalar forward norm, separate forward partition function, or largest-mode replacement enters this inequality.

## Exact charged profile identity

For a real nonnegative sequence $\gamma$, set

$$
K_\gamma(U,V^{-1})
=\exp\sum_{k\ge1}\frac{\gamma_k}{k}
\operatorname{Tr}U^k\operatorname{Tr}V^{-k}.
\tag{10}
$$

Choose an auxiliary charge radius $a>0$ such that both complete mode series below converge, and put

$$
\gamma_k^+=a^k|\alpha_k|,
\qquad
\gamma_k^-=a^{-k}|\beta_k|.
\tag{11}
$$

The exact two-unitary identity is

$$
\boxed{
\begin{aligned}
&a^d\sum_{j\ge0}
\operatorname{Tr}
\bigl(P_{|\alpha|,d+j}C_{d+j,j}(F)
P_{|\beta|,j}C_{d+j,j}(F)^*\bigr)\\
&\quad=
\int_{U(m)^2}F(U)\overline{F(V)}\det(VU^{-1})^N
K_{\gamma^+}(U,V^{-1})K_{\gamma^-}(V,U^{-1})\,dU\,dV.
\end{aligned}
}
\tag{12}
$$

Expanding the first kernel in Schur functions supplies $a^hP_{|\alpha|,h}$; the second supplies $a^{-j}P_{|\beta|,j}$. Center invariance of $F$ forces $h-j=d$. Their combined weight is therefore $a^d$, and the two remaining integrals are a matrix entry of $C$ and its conjugate. The left side of (12) is nonnegative.

For the source (6), absolute convergence holds uniformly on each contour used below. On a fixed $|x|=R<\sqrt s$, the forward profile has limiting geometric rate $a$, and the reverse profile has rate $R/(as)$. It suffices that

$$
R/s<a<1.
\tag{13}
$$

The same strict inequalities hold uniformly on the neighborhood (1). The convergent kernel expansions justify the reverse-degree sum in (12); no infinite sum over Fredholm sectors is used.

Taking the modulus only after (12), and using
$2\Re(U_k\overline{V_k})\le|U_k|^2+|V_k|^2$, gives the main general estimate:

$$
\boxed{
|G_N^{(m)}(x)|
\le s^{m^2}\left(\frac{|x|}{a}\right)^{mN}
Z_m(v(x;a))^2,
}
\tag{14}
$$

where

$$
\begin{aligned}
Z_m(v)&=\int_{U(m)}
\exp\sum_{k\ge1}\frac{v_k}{k}|\operatorname{Tr}U^k|^2\,dU,\\
v_k(x;a)&=\Re[p^k-\delta_k(x)]
+\frac12\left[
a^k|\alpha_k(x)|+a^{-k}|\beta_k(x)|\right].
\end{aligned}
\tag{15}
$$

Each unitary variable carries one self factor, hence the coefficient $\Re(p^k-\delta_k)$ in (15). The determinant charge is retained until (12), and its exact cost remains $(|x|/a)^{mN}$. All source modes and all reverse degrees are present.

## Finite-rank pressure bound

The following form of the [Poisson-smoothed Weyl estimate](global-fredholm-projected-norm-39.md) will be used twice. Suppose a real source $v$ has

$$
\sum_{k\ge1}(v_k)_+\le M,
\qquad
\sum_{k\ge1}\frac{v_k-1}{k}|u_k|^2\le C
\tag{16}
$$

for every probability measure on the unit circle, with Fourier moments $u_k$. Then

$$
\boxed{
Z_m(v)\le\exp\left[Cm^2+(M+3/2)m\right],\qquad m\ge1.
}
\tag{17}
$$

For $m\ge2$, take $\tau=1-1/m$ in the smoothed Weyl density bound. The source correction is at most
$\sum(v_k)_+(1-\tau^k)/k\le M/m$, and the normalized Vandermonde prefactor is at most $e^{3m/2}$. This proves (17). For $m=1$, $Z_1(v)=\exp[\sum v_k/k]\le e^M$, so the same bound follows whenever $C\ge0$, as here.

The author certificate proves the following complete-source estimates:

| Physical set | Charge radius $a$ | Pressure ceiling $C$ | Positive source mass $M$ |
| --- | --- | --- | --- |
| $\mathcal U$ | $13/20$ | $7/20$ | $13/2$ |
| $|x|=1/2$ | $7/10$ | $8/3$ | $11$ |

These are bounds for the actual source (15), with its actual complex $p$ and $\delta_k$. In particular, the outer-circle certificate retains the angular dependence of $\Re\delta_k$ rather than bounding it by $|\delta_k|$.

## Local certificate and complete sector

For the local row of the table, the first 80 source ceilings are computed with exact rational arithmetic and directed square-root bounds. The variation on $\mathcal U$ follows from an explicit derivative bound for $\delta_k$. A fixed degree-80 cosine polynomial

$$
H(\theta)=\sum_{k=1}^{80}h_k\cos(k\theta)
\tag{18}
$$

satisfies, throughout $\mathcal U$,

$$
h_k>\frac{v_k-1}{k},\qquad
\sup_\theta H(\theta)<0.348536<\frac7{20}.
\tag{19}
$$

The coefficients are rational and recorded in the [frozen polynomial file](global-fredholm-charged-biprofile-44-polynomial.json). The whole-circle maximum in (19) is certified by 8193 Arb grid values on $[0,\pi]$ and the interpolation error

$$
\frac{\pi^2}{8\cdot8192^2}
\sum_{k=1}^{80}k^2|h_k|<0.000050126.
\tag{20}
$$

All omitted source modes are below one. Hence, integrating $H(\theta-\phi)$ against a probability measure twice proves the pressure bound in (16), including the omitted nonpositive pressure tail. The complete positive source mass is below $6.430487<13/2$.

For clarity, all tail estimates use the same explicit geometric argument. If $R$ bounds $|x|$, $K$ is the first omitted mode, and $s_-=93/100$, then for $k\ge K$,

$$
|\delta_k(x)|
\le\frac{2}{(1-R^K)^3}
\left[3R^k+(R^3/s_-)^k\right],
\qquad
|\eta_k|\le4s_-^{-k}.
\tag{21}
$$

Together with $|\Re p^k|\le(187/200)^k$, these bounds control the self term and both weighted profiles. For the local certificate, the sum of the omitted nonnegative ceilings is below $0.066501<1$. This both bounds their total mass and proves every omitted source mode is below one. No mode cutoff is imposed on the theorem.

Equations (14), (17), and the local row of the table give

$$
|G_N^{(m)}(x)|
\le\exp\left[
\left(\log s+\frac7{10}\right)m^2
-mN\log\frac{13/20}{|x|}+16m
\right].
\tag{22}
$$

The certificate also proves

$$
\log s<-\frac{3409}{50000},\qquad
\inf_{x\in\mathcal U}\log\frac{13/20}{|x|}>\frac{83}{100}.
\tag{23}
$$

For $m\le13N/10$, the quadratic and charge terms in (22), divided by $mN$, are at most

$$
-\frac{83}{100}
+\frac{13}{10}\left(\frac7{10}-\frac{3409}{50000}\right)
=-\frac{4317}{500000}<-\frac1{125}.
\tag{24}
$$

This proves (2). Since $16\le N/250$ for $N\ge4000$, it also proves (3).

## Complete physical Taylor remainder

For the outer-circle row, each mode is parametrized by
$w=x^k=2^{-k}e^{i\theta}$. The certificate evaluates the exact complex source at 1024 equally spaced values of $\theta$, then covers the intervals with a rigorous derivative bound. This parameter is the angle of $w$, so its derivative has no additional factor $k$. Specifically,

$$
\left|\frac{d\delta_k}{d\theta}\right|
\le3|1-p^k|\left[
\frac{(R^3/s_-)^k}{(1-R^k)^3}
+\frac{R^k[1+(R^3/s_-)^k]}{(1-R^k)^4}
\right],\qquad R=\frac12.
\tag{25}
$$

Multiplying (25) by
$1+\tfrac12[(a/R)^k+(R/a)^k]$ bounds the source derivative. The nearest grid point is at angular distance at most $\pi/1024$. The first 80 certified mode ceilings $\overline v_k$ satisfy

$$
\sum_{k=1}^{80}\frac{(\overline v_k-1)_+}{k}
<2.538372<\frac83.
\tag{26}
$$

The geometric tail (21) is again below $0.066501<1$. Thus the omitted pressure terms are nonpositive. The complete positive source mass is below $10.231406<11$. The elementary bound $|u_k|\le1$ now proves the outer-circle pressure ceiling in the table.

Applying (14) and (17) on this whole circle yields

$$
\sup_{|x|=1/2}|G_N^{(m)}(x)|
\le
\exp\left[
\left(\frac{16}{3}-\frac{3409}{50000}\right)m^2
-mN\log\frac75+25m
\right].
\tag{27}
$$

The sectors are analytic on this disk. Cauchy's estimate for every coefficient beyond $D=24N^2$ gives

$$
\begin{aligned}
\sup_{|x|\le2/7}|G_N^{(m)}-T_DG_N^{(m)}|
\le\frac73\exp\biggl[
&\left(\frac{16}{3}-\frac{3409}{50000}\right)m^2
-mN\log\frac75\\
&-24N^2\log\frac74+25m\biggr].
\end{aligned}
\tag{28}
$$

The exact logarithm bounds
$\log(7/5)>1/3$ and $\log(7/4)>1399/2500$ make the quadratic expression in $m/N$ convex. Its maximum on $[0,13/10]$ is at the right endpoint, where it is

$$
\left(\frac{16}{3}-\frac{3409}{50000}\right)
\left(\frac{13}{10}\right)^2
-\frac{13}{30}-24\frac{1399}{2500}
=-\frac{24828121}{5000000}<-\frac{49}{10}.
\tag{29}
$$

For $N\ge100$, the remaining $25m\le(65/2)N$ is absorbed while keeping exponent at most $-4N^2$. This proves (4). Summing (3) over the new interval geometrically and (4) over at most $N$ sectors proves (5).

## Reconstruction and scope

Let $M_N=\lfloor13N/10\rfloor$ and $L_N=\lceil43N/2\rceil$. Combining the present estimate with the [terminal jet removal](global-fredholm-charged-jet-43.md) and the [exact finite reconstruction](global-fredholm-resummation-37.md) gives, for $N\ge4000$,

$$
\begin{aligned}
\sup_{x\in\mathcal U}
\left|R_N(x)-1-\sum_{m=M_N+1}^{L_N-1}T_{24N^2}G_N^{(m)}(x)\right|
\le{}&\frac{e^{-N/250}}{1-e^{-N/250}}
+\frac{91}{30}N e^{-4N^2}\\
&+2^{39}N e^{-2N^2}
+\frac{4e^3}{3}e^{-25N^2/12}.
\end{aligned}
\tag{30}
$$

Here $R_N=I_N/I_\infty$ is the same normalized SU index. The rank-independent adjoint subtraction cancels in this ratio exactly as before; no observable or physical cutoff has changed.

The remaining polynomial still has a macroscopic interval of signed sectors. This note supplies no estimate for that interval, no nonvanishing theorem, and no signed microcanonical entropy conclusion. Its gain comes from preserving both complete mode profiles inside the charged contraction, rather than changing constants in the earlier terminal-jet argument.

The companion [boundary-minor note](global-fredholm-boundary-minor-44.md) gives an exact finite boundary representation for the full self multiplier and a separate $\exp(O(N))$ support reduction for the complete $24N^2$ physical jet. Its amplitude estimate remains open and is not assumed in this proof.

## Author certificate

Run

```sh
uv run --with python-flint python research/n4-sym-index-dressed-entropy/work/global_fredholm_charged_biprofile_44.py
```

The [script](global_fredholm_charged_biprofile_44.py), [frozen polynomial](global-fredholm-charged-biprofile-44-polynomial.json), and [output](global-fredholm-charged-biprofile-44.json) certify the complete scalar mode bounds, local neighborhood, both infinite tails, the whole-circle pressure covers, and all rate inequalities. The certificate passed. A narrow internal check covered the weighted two-profile inequality and the exact charge factor in (12); it found no missing degree, determinant, or normalization factor. No additional independent numerical review was performed.
