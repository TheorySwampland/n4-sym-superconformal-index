# Complete sector and uniform physical-surplus band

Date: 2026-10-25. Batch 38. The exploration entry was reread in full and the current batch-37 files were inspected at baseline commit `415391d`. This note gives a bound on a growing band of **higher physical coefficients** in each complete signed Fredholm sector. It uses all source modes, both self-multipliers, the reverse kernel, and the actual complex nome. It is not another leading-monomial estimate or a reconstruction theorem.

At $p=9/10-i/4$ and physical radius $r=2/7$, every physical coefficient is controlled for $m\le9N/40$, extending the earlier complete-sector range $m\le N/10$. Beyond that, the entire band through surplus degree $mN/20$ is exponentially suppressed for $m\le N/2$, and a thinner band through surplus degree $mN/200$ is suppressed for $m\le3N/4$. On the macroscopic range $m>N/10$ these are $e^{-cN^2}$ bounds. They remove explicit regions from the unresolved finite polynomial $H_N$ of [batch 37](global-fredholm-resummation-37.md). The rest of that polynomial and the universal entropy proposition remain open.

## Result

Write

$$
d=mN,\qquad
G_N^{(m)}(x)=\sum_{j\ge0}c_{m,N,j}(p)x^{d+j},
\qquad
p=\frac9{10}-\frac i4,\quad r=\frac27.
\tag{1}
$$

The absence of lower powers is the exact central-charge cancellation from [batch 35](global-fredholm-pure-vector-subtraction-35.md). For every integer $N,m\ge1$,

$$
\boxed{
\sum_{j=0}^{\lfloor mN/20\rfloor}
r^{mN+j}|c_{m,N,j}(p)|
\le2^{128}e^{-mN/25},
\qquad m\le N/2,
}
\tag{2}
$$

and

$$
\boxed{
\sum_{j=0}^{\lfloor mN/200\rfloor}
r^{mN+j}|c_{m,N,j}(p)|
\le2^{128}e^{-mN/400},
\qquad m\le3N/4.
}
\tag{3}
$$

Each sum contains $O(N^2)$ different physical degrees when $m/N$ has a positive limit. In particular, these estimates include all higher-degree contributions within a fixed fractional band, rather than finitely many surplus coefficients. The prefactor is uniform in both ranks and is deliberately coarse.

The same majorant, evaluated at the physical radius, controls the complete coefficient sum in a smaller aspect range:

$$
\boxed{
\sum_{j\ge0}r^{mN+j}|c_{m,N,j}(p)|
\le2^{128}e^{-mN/25},
\qquad m\le9N/40.
}
\tag{3a}
$$

In particular, (3a) bounds the entire analytic sector and every physical Taylor truncation on the closed target disk.

## Complete source and double grading

Keep the full residual covariance and pure-vector reverse coefficient

$$
\delta_k(x)=(1-p^k)\left[\frac{1-x^{3k}/p^k}{(1-x^k)^3}-1\right],
\qquad
\eta_k=2-p^k-p^{-k}.
\tag{4}
$$

For $U,V\in U(m)$, put $U_k=\operatorname{Tr}U^k$, $V_k=\operatorname{Tr}V^k$, and use the same reference weight as in batch 35,

$$
W_{m,p}(U)=\exp\sum_{k\ge1}\frac{p^k}{k}|U_k|^2.
$$

Introduce a formal central variable $z$: the forward term $U_k\overline{V_k}$ carries $z^k$, while the reverse term $V_k\overline{U_k}$ carries $z^{-k}$. The determinant insertion $\det(VU^{-1})^N$ forces the net $z$-degree to be $d=mN$. The circular-ratio powers in the exact sector formula therefore cancel coefficientwise, giving

$$
\begin{aligned}
G_N^{(m)}(x)=p^{m^2}\int_{U(m)^2}&\det(VU^{-1})^N W_{m,p}(U)W_{m,p}(V)\\
&\times[z^d]\exp\sum_{k\ge1}\frac1k\left[
-\delta_k(x)(|U_k|^2+|V_k|^2)
+\delta_k(x)z^kU_k\overline{V_k}
+(\delta_k(x)+\eta_k)z^{-k}V_k\overline{U_k}
\right]dU\,dV.
\end{aligned}
\tag{5}
$$

This is a coefficientwise identity obtained from the complete double-unitary formula, not a new assertion about ordinary Fredholm-sector summability.

Now set $z=y/x$. Because $\delta_k(x)=O(x^k)$, the regraded exponential

$$
\begin{aligned}
\mathcal B(x,y;U,V)=\exp\sum_{k\ge1}\frac1k\left[
-\delta_k(x)(|U_k|^2+|V_k|^2)
+\delta_k(x)x^{-k}y^kU_k\overline{V_k}
+(\delta_k(x)+\eta_k)x^ky^{-k}V_k\overline{U_k}
\right]
\end{aligned}
\tag{6}
$$

has only nonnegative powers of $x$. Its $x$-degree is the **physical surplus** beyond the degree required to carry its central charge. Equation (5) becomes

$$
c_{m,N,j}(p)=p^{m^2}\int_{U(m)^2}
\det(VU^{-1})^N W_{m,p}(U)W_{m,p}(V)
[x^jy^d]\mathcal B(x,y;U,V)\,dU\,dV.
\tag{7}
$$

At fixed surplus $j$, all negative powers of $y$ have total magnitude at most $j$. The forward degree selected in (7) is consequently at most $d+j$. Each coefficient in (7) is a finite algebraic expression, even though the complete mode source is retained. The leading forward coefficient has zero surplus; self terms have positive surplus; and a pure-vector reverse term of central degree $k$ has surplus $k$. This last contribution is essential beyond the minimal monomial.

## Coefficient majorant after the grading

Let $s=|p|$, $a_k=|1-p^k|$, and define a scalar power series with nonnegative coefficients,

$$
D_k(t)=a_k\left[\frac{1+(t^3/s)^k}{(1-t^k)^3}-1\right],
\qquad E_k=\frac{a_k^2}{s^k}=|\eta_k|.
\tag{8}
$$

Every coefficient of $\delta_k(x)$ is bounded in modulus by the corresponding coefficient of $D_k(x)$. Indeed, for $h\ge1$ that coefficient is

$$
(1-p^k)\left[{h+2\choose2}
-\mathbf1_{h\ge3}p^{-k}{h-1\choose2}\right]
$$

at physical degree $hk$, and the triangle inequality gives exactly (8).

Using $|U_k|,|V_k|\le m$ in each finite coefficient of (6), define the scalar Laurent series

$$
\mathcal M_m(t,y)
=\exp\left\{m^2\sum_{k\ge1}\frac1k\left[
D_k(t)\bigl(2+t^{-k}y^k+t^ky^{-k}\bigr)
+E_kt^ky^{-k}\right]\right\}.
\tag{9}
$$

It has nonnegative coefficients in $t$ and Laurent coefficients in $y$. Equation (7) and the rank-uniform reference-weight bound yield

$$
|c_{m,N,j}(p)|
\le\frac{s^{m^2}}{(s;s)_\infty^2}
[t^jy^d]\mathcal M_m(t,y).
\tag{10}
$$

Here $\int|W_{m,p}|\le(s;s)_m^{-1}\le(s;s)_\infty^{-1}$ is the same exact reference estimate used in batch 35. The physical and central gradings are retained until the selected coefficient is specified.

For $0<y<1$ and $0<u<sy$, the series

$$
F_p(u,y)=\sum_{k\ge1}\frac1k\left[
D_k(u)\bigl(2+(y/u)^k+(u/y)^k\bigr)
+E_k(u/y)^k\right]
\tag{11}
$$

converges absolutely and $\mathcal M_m(u,y)=e^{m^2F_p(u,y)}$. All its summands are nonnegative. Therefore, for any $J\ge0$ and $r\ge u$,

$$
\begin{aligned}
\sum_{j=0}^Jr^{d+j}|c_{m,N,j}(p)|
&\le\frac{s^{m^2}}{(s;s)_\infty^2}
\left(\frac r y\right)^d
\left(\frac r u\right)^J e^{m^2F_p(u,y)}.
\end{aligned}
\tag{12}
$$

To prove (12), multiply the coefficient in (10) by $u^jy^d$, replace $(r/u)^j$ by $(r/u)^J$, and bound the selected nonnegative coefficients by the complete scalar value (9). No factor growing with $J$ is needed.

For $m\le\kappa N$ and $J\le\epsilon mN$, a convenient sufficient condition for decay is

$$
\log(r/y)+\kappa\,[\log s+F_p(u,y)]
+\epsilon\log(r/u)<0,
\tag{13}
$$

provided the bracketed term is bounded above by a nonnegative constant. Formula (12) is more general and does not require that convenience condition.

## Explicit complete-mode certificate

Use $y=1/2$ for the two surplus-band choices:

| Band | Surplus radius $u$ | Aspect ceiling $\kappa$ | Surplus fraction $\epsilon$ | Certified $F_p(u,1/2)$ upper bound |
| --- | ---: | ---: | ---: | ---: |
| Broad | $1/40$ | $1/2$ | $1/20$ | $843/1000$ |
| Thin | $1/500$ | $3/4$ | $1/200$ | $777/1000$ |

The exact rational certificate gives the more precise upper values $0.841915792543$ and $0.776824506901$. These include all modes. Here is its finite-plus-tail construction.

Set $s_0=93/100<s$. For $k\le K=32$, compute $p^k$ exactly and enclose $a_k=|1-p^k|$ from above by a rational square-root enclosure of width $10^{-40}$. In (8), replace $a_k$ by that upper enclosure and $s$ by $s_0$; for $E_k$, retain the exact rational value of $a_k^2$ and replace only $s$ by $s_0$. Every resulting summand in (11) is a rational upper bound.

For the remaining modes, put $L=K+1$, $q_u=u^3/s_0$, and $C_u=2/(1-u^L)^3$. The inequalities

$$
a_k\le2,\qquad
D_k(u)\le C_u(3u^k+q_u^k),\qquad
E_k\le4s_0^{-k}
\quad(k\ge L)
$$

give the explicit tail bound

$$
\begin{aligned}
\sum_{k\ge L}\frac1k\left[
D_k(u)\bigl(2+(y/u)^k+(u/y)^k\bigr)+E_k(u/y)^k
\right]
\le{}&\frac{C_u}{L}\left[
\frac{6u^L}{1-u}+\frac{2q_u^L}{1-q_u}
+\frac{3y^L}{1-y}
+\frac{(u^2y/s_0)^L}{1-u^2y/s_0}
+\frac{3(u^2/y)^L}{1-u^2/y}
+\frac{(u^4/(s_0y))^L}{1-u^4/(s_0y)}
\right]\\
&+\frac4L\frac{(u/(s_0y))^L}{1-u/(s_0y)}.
\end{aligned}
\tag{14}
$$

For both selected $u$, (14) is below $4.234\times10^{-11}$. Thus this is a bound on the complete source, rather than evidence from a finite-mode truncation.

The same rational certificate verifies

$$
\log s<-\frac{3409}{50000},\qquad
\log\frac74>\frac{1399}{2500},\qquad
\log\frac{80}{7}<\frac52,\qquad
\log\frac{1000}{7}<5.
\tag{15}
$$

For the first inequality, truncate the positive series for $-\tfrac12\log(1-51/400)$ after six terms. For the second, use four positive terms of $2\operatorname{arctanh}(3/11)$. For the last two, a finite positive Taylor sum for the relevant exponential is already larger than the stated rational number.

For the broad band, the exponent in (12), divided by $mN$, is at most

$$
-\frac{1399}{2500}
+\frac12\left(\frac{843}{1000}-\frac{3409}{50000}\right)
+\frac1{20}\frac52
=-\frac{4719}{100000}<-\frac1{25}.
\tag{16}
$$

For the thin band it is at most

$$
-\frac{1399}{2500}
+\frac34\left(\frac{777}{1000}-\frac{3409}{50000}\right)
+\frac1{200}5
=-\frac{597}{200000}<-\frac1{400}.
\tag{17}
$$

Finally, $s<15/16$ implies $(s;s)_\infty^{-2}\le2^{128}$, as in batch 35. Substituting (16)–(17) into (12) proves (2)–(3).

## Complete lower-aspect sector

To prove (3a), take $u=r=2/7$ and $y=2/3$ in (12). The surplus penalty is then one for every $J$, so the nonnegative coefficient sum can be extended to $J=\infty$. This is legitimate because (11) remains convergent: $u<sy$.

The identical finite-plus-tail certificate, now using these radii, gives

$$
F_p(2/7,2/3)<3.643686487315<\frac{73}{20},
\qquad
\log\frac73>\frac{847}{1000}.
\tag{17a}
$$

The complete-mode tail in (14) is below $8.429\times10^{-7}$. The logarithm bound follows from five positive terms of $2\operatorname{arctanh}(2/5)$. For $m\le9N/40$, the exponent per $mN$ is therefore at most

$$
-\frac{847}{1000}
+\frac9{40}\left(\frac{73}{20}-\frac{3409}{50000}\right)
=-\frac{82181}{2000000}<-\frac1{25},
\tag{17b}
$$

which proves (3a). This is a complete-source bound in a growing rank range. It does not attempt to sum the positive contour envelope for $m/N$ unbounded; that would contradict the known obstruction.

## Removed region of the finite macroscopic polynomial

Let $M_N=\lfloor N/10\rfloor$ and retain the definition

$$
H_N(x)=\sum_{m=M_N+1}^{24N}T_{24N^2}G_N^{(m)}(x)
$$

from batch 37. Define the finite polynomial consisting of the three newly controlled regions,

$$
\begin{aligned}
W_N(x)={}&
\sum_{m=M_N+1}^{\lfloor9N/40\rfloor}
T_{24N^2}G_N^{(m)}(x)\\
&+\sum_{m=\lfloor9N/40\rfloor+1}^{\lfloor N/2\rfloor}
\sum_{j=0}^{\lfloor mN/20\rfloor}c_{m,N,j}(p)x^{mN+j}\\
&+\sum_{m=\lfloor N/2\rfloor+1}^{\lfloor3N/4\rfloor}
\sum_{j=0}^{\lfloor mN/200\rfloor}c_{m,N,j}(p)x^{mN+j}.
\end{aligned}
\tag{18}
$$

Empty sums are zero. Every displayed degree is below $24N^2$, so $W_N$ is an actual sub-sum of the specified $H_N$. Summing the geometric sector bounds in (2)–(3a) gives

$$
\boxed{
\sup_{|x|\le2/7}|W_N(x)|
\le2^{128}\left[
\frac{e^{-N^2/250}}{1-e^{-N/25}}
+\frac{e^{-N^2/800}}{1-e^{-N/400}}
\right].
}
\tag{19}
$$

The first exponent uses $m>N/10$ and the second uses $m>N/2$. Equation (19) does not rely on cancellations between sectors or between the coefficients in the controlled regions.

Consequently the finite reconstruction of the complete normalized defect can replace $H_N$ by $H_N-W_N$ with an additional $e^{-cN^2}$ absolute error. Any remaining effect represented by $H_N$ must involve $m>9N/40$, and either higher surplus than the stated bands or sectors $m>3N/4$. This is a concrete reduction of the unknown polynomial, not a proof that it is small.

## Scope of the majorant

The fixed physical-radius contour envelope is known to have positive quadratic pressure at sufficiently large $m/N$. The complete bound (3a) stays in the explicitly controlled smaller aspect interval, and cannot be extended to an infinite sector sum by the same inequality. The two further band bounds first enforce the central degree and restrict the physical surplus. Their auxiliary surplus radii $u=1/40$ and $u=1/500$ are much smaller than the target radius; the resulting cost is controlled because the surplus band has bounded relative width. Sending their surplus cutoff to infinity at fixed $r>u$ destroys (12), where additional signed cancellation is still needed.

Both self terms and every reverse contribution appear in (9)–(14). In particular, the reverse pure-vector kernel was not set to one. The method preserves the exact central-charge cancellation but does not extract the additional cancellations among these higher-degree insertions. An estimate using those cancellations may enlarge the controlled region further. The complementary [first-surplus calculation](global-fredholm-first-surplus-38.md) exposes the first such cancellation algebraically.

## Author certificate

Run

```sh
uv run python research/n4-sym-index-dressed-entropy/work/global_fredholm_surplus_band_38.py
```

The [script](global_fredholm_surplus_band_38.py) uses exact integer and rational arithmetic, including directed square-root enclosures, to verify (14)–(17b). Its [output](global-fredholm-surplus-band-38.json) records the finite sums and complete-mode tail bounds. The double-grading argument supplies the all-rank and all-coefficient proof. No finite-gauge-rank experiment or repeated baseline test is used.
