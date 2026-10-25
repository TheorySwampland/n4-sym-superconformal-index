# Complete sector from the reverse mode profile

Date: 2026-10-25. Batch 40, based on commit `60401a4`. The exploration entry was reread in full and the batch-39 contraction and projected-norm results were inspected. This note retains the complete reverse-mode multiplier when summing the signed Schur blocks. It avoids the small-circle Cauchy penalty and bounds **complete sectors**, including every physical surplus, through $m\le2N/3$ at the outer physical test point and on an explicit complex neighborhood.

This local result is materially different from a wider leading jet: it controls the entire analytic sector, and a separate large-circle estimate transfers it to the complete $24N^2$ Taylor jet used in $H_N$. The remaining larger sectors and the original coefficient-window proposition are not settled.

## Result and domain

Fix

$$
p=\frac9{10}-\frac i4,\qquad
x_*=\frac{99i}{350},\qquad
r=\frac27,\qquad
\mathcal U=\{x:|x-x_*|\le10^{-6}\}.
\tag{1}
$$

The disk $\mathcal U$ is strictly inside $|x|<r$. For every pair of integers $m,N\ge1$ with $m\le2N/3$,

$$
\boxed{
|G_N^{(m)}(x_*)|
\le\exp\left(12m-\frac{mN}{100}\right),
}
\tag{2}
$$

and

$$
\boxed{
\sup_{x\in\mathcal U}|G_N^{(m)}(x)|
\le\exp\left(12m-\frac{mN}{400}\right).
}
\tag{3}
$$

These bounds include all physical coefficients and all source modes, with both self factors and the reverse kernel retained. They are local in the scalar fugacity; they are not asserted on the full disk $|x|\le r$.

The integer-rank thresholds are explicit. If $N\ge2400$, the right-hand side of (2) is at most $e^{-mN/200}$. If $N\ge10000$, the right-hand side of (3) is at most $e^{-mN/800}$.

## Reverse multiplier after signed contraction

Use the exact complete-source definitions

$$
\delta_k(x)=(1-p^k)\left[\frac{1-x^{3k}/p^k}{(1-x^k)^3}-1\right],
\quad\eta_k=2-p^k-p^{-k},
\tag{4}
$$

$$
F_x(U)=\exp\sum_{k\ge1}\frac{p^k-\delta_k(x)}k
|\operatorname{Tr}U^k|^2,
\qquad
\alpha_k=x^{-k}\delta_k(x),
\quad\beta_k=x^k(\delta_k(x)+\eta_k).
\tag{5}
$$

Put $d=mN$. The exact signed degree-block identity from [batch 39](global-fredholm-signed-contraction-39.md) is

$$
x^{-d}G_N^{(m)}(x)
=p^{m^2}\sum_{j\ge0}
\operatorname{Tr}\bigl(A_{d+j}C_{d+j,j}B_jC_{d+j,j}^{\mathsf T}\bigr).
\tag{6}
$$

Here $A_h$ and $B_j$ are finite Schur compressions of the plethysm operators $\Psi_\alpha$ and $\Psi_\beta$ in degrees $h$ and $j$. The coefficient matrix is

$$
C_{h,j}(x)_{\lambda\mu}
=\int_{U(m)}F_x(U)\det(U)^{-N}
s_\lambda(U)s_\mu(U^{-1})\,dU,
\quad |\lambda|=h,\ |\mu|=j,
\quad\ell(\lambda),\ell(\mu)\le m.
\tag{7}
$$

Both cross kernels have already been contracted against the complex self-weight before any norm is taken.

Suppose $A$ is a uniform upper bound for $\sup_k|\alpha_k|^{1/k}$. Instead of replacing the reverse block by its operator norm $B^j$, let

$$
P_j=\Pi_m\Psi_{|\beta|}\Pi_m
$$

on homogeneous degree $j$. It is positive semidefinite in the ordinary Hermitian Hall metric. Indeed, the normalized power-sum basis diagonalizes it before compression, with nonnegative eigenvalues $\prod_i|\beta_{\nu_i}|$.

The same diagonalization proves the stronger block inequality

$$
\boxed{
\left|\operatorname{Tr}(A_hCB_jC^{\mathsf T})\right|
\le A^h\operatorname{Tr}(CP_jC^*).
}
\tag{8}
$$

For clarity, write the reverse block as $R^{\mathsf T}\operatorname{diag}(\beta_\nu)R$, where the rows of $R$ are the normalized power-sum coefficients restricted to the finite Schur space. Then the trace is a sum of $\beta_\nu v_\nu^{\mathsf T}A_hv_\nu$, with $v_\nu=CR_\nu^{\mathsf T}$. Taking its modulus and using $|v^{\mathsf T}A_hv|\le\|A_h\|\|v\|^2$ gives (8). This argument does not assume that the compressed complex reverse block is normal or positive.

Bessel's inequality applied to the columns of $CP_j^{1/2}$ yields

$$
\operatorname{Tr}(CP_jC^*)
\le\int_{U(m)}|F_x(U)|^2
\sum_{\lambda,\mu\vdash j}(P_j)_{\lambda\mu}
s_\lambda(U)s_\mu(U^{-1})\,dU.
\tag{9}
$$

The inner expression is nonnegative. Its degree-generating series is exactly

$$
\sum_{j\ge0}z^j
\sum_{\lambda,\mu\vdash j}(P_j)_{\lambda\mu}
s_\lambda(U)s_\mu(U^{-1})
=\exp\sum_{k\ge1}\frac{z^k|\beta_k|}{k}|\operatorname{Tr}U^k|^2.
\tag{10}
$$

In the power-sum basis every coefficient is a sum of nonnegative multiples of $|p_\nu(U)|^2$. Thus the sum over **all** reverse degrees can be performed by monotone convergence in (9). Equations (6)–(10) give

$$
\boxed{
|G_N^{(m)}(x)|
\le s^{m^2}(A|x|)^{mN}Z_m(g(x)),
}
\tag{11}
$$

where $s=|p|$ and

$$
Z_m(g)=\int_{U(m)}\exp\sum_{k\ge1}\frac{g_k}{k}|\operatorname{Tr}U^k|^2,dU,
\qquad
g_k(x)=2\Re[p^k-\delta_k(x)]
+(A|x|)^k|\delta_k(x)+\eta_k|.
\tag{12}
$$

At the values used below, all series converge absolutely. For example, the scalar tail of the reverse source has scale at most $A|x|/s<1$. The original double-unitary kernels can be expanded on ratio $\rho=1/2$, since $A|x|<1/2<s$. This also supplies a direct analytic justification for (6) before the contracted bound is applied.

Equation (12) retains the individual reverse modes. Replacing them by the geometric sequence $(AB)^k$ would combine the largest forward and reverse spectral scales even when they occur in different modes. That replacement was the source of a substantially larger pressure cost in the earlier complete-radius estimate.

## Complete-mode certificate on the physical neighborhood

Take $A=4/3$. The author certificate proves throughout $\mathcal U$ that

$$
|\delta_k(x)|<\left(\frac43|x|\right)^k,
\qquad
|\delta_k(x)+\eta_k|<\left(\frac43\right)^k
\quad(k\ge1).
\tag{13}
$$

The first inequality gives the required forward block bound; the second also provides a simple convergent spectral envelope for the original expansion. Neither is substituted for the actual reverse profile in (12).

The source coefficients in (12) satisfy the following pressure ceilings throughout the same neighborhood:

$$
\begin{aligned}
\frac{g_1-1}{1}&<a_1=\frac{319}{250},&
\frac{g_2-1}{2}&<a_2=\frac{323}{1000},&
\frac{g_3-1}{3}&<a_3=\frac7{250},\\
\frac{g_4-1}{4}&<-b_4=-\frac9{125},&
\frac{g_5-1}{5}&<-b_5=-\frac{67}{500},&
\frac{g_6-1}{6}&<-b_6=-\frac{177}{1000},
\end{aligned}
\tag{14}
$$

and $g_k<1$ for every $k\ge7$. The complete positive source sum also obeys

$$
\sum_{k\ge1}(g_k)_+<\frac{21}{2}.
\tag{15}
$$

Here is how the certificate covers the infinite mode set and the entire neighborhood. At $x_*$, every $\delta_k$, $p^k$, and $\eta_k$ is a rational complex number. Modes through 64 use exact arithmetic and rational square-root enclosures of width $10^{-40}$. Put $s_0=93/100<s<187/200=S$ and let $D_k(r)$ be the complete residual majorant in batch 38. On $|x|\le r$,

$$
|\delta'_k(x)|\le D'_k(r)
=|1-p^k|\left[
\frac{3kr^{3k-1}s^{-k}}{(1-r^k)^3}
+\frac{3kr^{k-1}[1+(r^3/s)^k]}{(1-r^k)^4}
\right].
\tag{16}
$$

Replace $s$ by $s_0$ and the modulus by its upper enclosure to obtain a rational derivative bound. Multiplying it by $10^{-6}$ bounds the change of $\delta_k$ on $\mathcal U$. In (12), also replace $|x|$ by $|x_*|+10^{-6}$. These bounds verify (13) for modes 1–6 and (14)–(15) for the finite part of the source.

For the remaining modes, $|1-p^k|\le2$ and

$$
D_k(r)\le\frac{2(3r^k+(r^3/s_0)^k)}{(1-r^k)^3},
\qquad |
\eta_k|\le4s_0^{-k}.
\tag{17}
$$

These geometric bounds prove (13) uniformly for $k\ge7$. They also give $g_k<0.955130<1$ for every $k\ge11$; modes 7–10 are checked directly. The positive source sum through 64 is bounded by $9.755617$, while the entire remaining tail is below $0.389827$. Their sum is strictly below $21/2$. Thus no finite-mode approximation is being used.

## Pressure and finite-rank estimate

For a circle probability measure with Fourier moments $u_k$, define

$$
\mathcal P_g(\mu)=\sum_{k\ge1}\frac{g_k-1}{k}|u_k|^2.
\tag{18}
$$

The same moment mechanism used in [batch 39](global-fredholm-projected-norm-39.md), now with the complete source (12), gives

$$
\boxed{\mathcal P_g(\mu)<\frac{151}{100}.}
\tag{19}
$$

For completeness, $|u_{2k}|\ge(2|u_k|^2-1)_+$ implies

$$
a v-b(2v-1)_+^2\le\frac a2+\frac{a^2}{16b},
\qquad0\le v\le1.
$$

Apply this to the pairs $(2,4)$ and $(3,6)$. Define

$$
C=\frac{a_2}{2}+\frac{a_2^2}{16b_4}
+\frac{a_3}{2}+\frac{a_3^2}{16b_6}
=0.2663402042\ldots.
$$

Then (18) is at most $a_1|u_1|^2+C-b_5|u_5|^2$. Split at $t=49/50$. If $|u_1|\le t$, this is at most

$$
a_1t^2+C<1.491811<1.51.
$$

If $|u_1|\ge t$, the convex-minorant argument for $T_5(a)=16a^5-20a^3+5a$ gives $|u_5|\ge T_5(t)>0$. The bound is then at most

$$
a_1+C-b_5T_5(t)^2<1.503426<1.51.
$$

Every omitted pressure mode is nonpositive by (14)–(17), proving (19).

The Poisson-smoothed Weyl inequality turns (19) and (15) into a bound valid at every rank:

$$
\boxed{
Z_m(g(x))\le\exp\left(\frac{151}{100}m^2+12m\right),
\qquad m\ge1,\quad x\in\mathcal U.
}
\tag{20}
$$

Indeed, for $m\ge2$ take $\tau=1-1/m$. The Weyl prefactor is at most $e^{3m/2}$, as proved in batch 39. Applying (19) to the Poisson-smoothed empirical measure leaves the source correction

$$
\sum_k\frac{g_k(1-\tau^k)}k|u_k|^2
\le(1-\tau)\sum_k(g_k)_+<\frac{21}{2m}.
$$

After multiplication by $m^2$, its cost is below $(21/2)m$. Adding the Weyl prefactor gives the linear coefficient 12. For $m=1$, $Z_1(g)=\exp\sum g_k/k\le e^{21/2}$, which also satisfies (20).

## Complete-sector suppression

Use $\log s<-3409/50000$. At $x_*$, $A|x_*|=66/175$ and the certificate proves $\log(175/66)>39/40$. For $m\le2N/3$, equations (11) and (20) give an exponent per $mN$, apart from $12m$, at most

$$
-\frac{39}{40}
+\frac23\left(\frac{151}{100}-\frac{3409}{50000}\right)
=-\frac{517}{37500}<-\frac1{100}.
\tag{21}
$$

This proves (2). Uniformly on $\mathcal U$, use $|x|<r$ and $\log(21/8)>193/200$ instead. The corresponding bound is

$$
-\frac{193}{200}
+\frac23\left(\frac{151}{100}-\frac{3409}{50000}\right)
=-\frac{71}{18750}<-\frac1{400},
\tag{22}
$$

which proves (3). No extraction of a small physical-surplus band occurs in this argument.

## Transfer to the complete finite jet

The reconstruction polynomial uses $T_{24N^2}G_N^{(m)}$, rather than complete sectors. This distinction is addressed by a separate estimate; smallness of a complete sector alone would not justify smallness of its Taylor truncation.

Evaluate the [batch-38 complete-mode scalar majorant](global-fredholm-surplus-band-38.md) at auxiliary radius $u=1/2$ and central radius $y=2/3$, corresponding to circular ratio $\rho=3/4$. The new exact certificate gives

$$
F_p(1/2,2/3)<12.344546<\frac{25}{2}.
$$

Dropping only helpful factors $s^{m^2}$ and $(3/4)^{mN}$ gives

$$
\sup_{|x|\le1/2}|G_N^{(m)}(x)|
\le2^{128}\exp\left(\frac{25}{2}m^2\right).
\tag{23}
$$

For $m\le2N/3$, the exponent is at most $50N^2/9$. Cauchy's remainder estimate, with $D=24N^2$, $r/(1/2)=4/7$, and $\log(7/4)>5/9$, now proves

$$
\boxed{
\sup_{|x|\le2/7}
|G_N^{(m)}(x)-T_{24N^2}G_N^{(m)}(x)|
\le\frac43\,2^{128}e^{-70N^2/9},
\qquad m\le2N/3.
}
\tag{24}
$$

This is a uniform error on the whole rational disk, even though the small complete-sector bound is local.

## Removed macroscopic sector range

The already-controlled complete range ended at $m\le9N/40$. Define the additional complete-jet sum

$$
K_N(x)=
\sum_{m=\lfloor9N/40\rfloor+1}^{\lfloor2N/3\rfloor}
T_{24N^2}G_N^{(m)}(x).
\tag{25}
$$

It consists of actual terms of $H_N$. For $N\ge2400$, (2), (24), and $m>9N/40$ give

$$
\boxed{
|K_N(x_*)|
\le\frac{e^{-9N^2/8000}}{1-e^{-N/200}}
+\frac43\,2^{128}N e^{-70N^2/9}.
}
\tag{26}
$$

For every integer $N\ge10000$, the local uniform version is

$$
\boxed{
\sup_{x\in\mathcal U}|K_N(x)|
\le\frac{e^{-9N^2/32000}}{1-e^{-N/800}}
+\frac43\,2^{128}N e^{-70N^2/9}.
}
\tag{27}
$$

Thus, locally near the same outer point used in the contour-modulus obstruction, **every physical degree** of every remaining sector with $9N/40<m\le2N/3$ can be removed from the finite reconstruction with an exponentially small absolute error. This includes all high-surplus terms in that range. It supersedes the earlier partial bands there; the nonoverlapping band estimates for larger aspects remain available.

## Remaining issue

The new estimate still bounds the forward block by a single spectral radius and replaces reverse eigenvalues by their moduli after the signed contraction. It preserves their mode distribution, which suffices for the complete local result, but does not retain all cancellation among reverse degrees. The bound is not uniform over the entire rational scalar disk and does not control sectors above $2N/3$ completely.

The complementary [degree-projection note](global-fredholm-degree-projection-40.md) identifies the exact finite-charge projection omitted by Bessel's inequality and quantifies its defect. Its fixed-rank reverse-fugacity obstruction does not imply a macroscopic obstruction, but explains why merely reinstating that projection is not automatically a summability theorem. The original signed coefficient-window entropy equality remains unresolved.

## Author certificate

Run

```sh
uv run python research/n4-sym-index-dressed-entropy/work/global_fredholm_reverse_profile_40.py
```

The [script](global_fredholm_reverse_profile_40.py) checks (13)–(17), the pressure margins, the explicit $10^{-6}$ neighborhood, the positive-source sum, and (21)–(24) with exact integer and rational arithmetic. Its [output](global-fredholm-reverse-profile-40.json) records the certified values. For the new large-circle evaluation it calls the existing scalar-bound function at new parameters; it does not rerun unchanged baseline checks. The signed block inequality and complete reverse-degree summation are proved above.
