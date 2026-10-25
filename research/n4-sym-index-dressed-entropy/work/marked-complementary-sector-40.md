# Complete sector in the complementary nome region

Date: 2026-10-25. Batch 40 continuation. This note applies the signed self-weight and reverse-profile contraction to the actual one-nome point, rather than the different rational point used in its original certificate. Combined with the quadratic nome-window theorem, it controls every excess degree beyond that window contributed by sectors $m\le7N/10$. A separate lower bound shows that the positive functional left by this contraction grows at rate greater than $0.19m^2$ at fixed $N$. Thus this combination controls a genuine complementary region but cannot, by merely sharpening that functional's upper bound, settle the unrestricted marked-order tail. The derivation and scalar interval certificate await separate review.

## Actual one-nome source

Use

$$
p_*=e^{-13/170-5\pi i/102},\qquad
x_*=ie^{-13/10}=\omega^2p_*^{17},\qquad q_*=p_*^{50},
\qquad s=|p_*|=e^{-13/170}.
\tag{1}
$$

Set

$$
\delta_k=(1-p_*^k)
\left[\frac{1-q_*^k}{(1-x_*^k)^3}-1\right],
\qquad \eta_k=2-p_*^k-p_*^{-k},
\qquad \kappa=\frac8{25}.
\tag{2}
$$

The complete self weight is

$$
F(U)=\exp\sum_{k\ge1}\frac{p_*^k-\delta_k}{k}
|\operatorname{Tr}U^k|^2.
\tag{3}
$$

The all-mode forward estimate established by the new certificate is

$$
|\delta_k|<\kappa^k\qquad(k\ge1).
\tag{4}
$$

The reverse-profile inequality of [the complete-sector note](global-fredholm-reverse-profile-40.md), with its forward parameter $A=\kappa/|x_*|$, therefore applies directly:

$$
\boxed{
|G_N^{(m)}(p_*)|
\le s^{m^2}\kappa^{mN}Z_m(g),
\qquad
g_k=2\Re(p_*^k-\delta_k)+\kappa^k|\delta_k+\eta_k|,
}
\tag{5}
$$

$$
Z_m(g)=\int_{U(m)}
\exp\sum_{k\ge1}\frac{g_k}{k}|\operatorname{Tr}U^k|^2\,dU.
$$

The source series converge absolutely, since $\kappa<s<1$. One can use contour ratio $\rho=1/2$, with $\kappa<\rho<s$, in the exact double-unitary derivation.

Equation (5) retains the exact complex self weight until after both cross kernels have been contracted in the Schur basis. Its reverse sum uses the positive multiplier with individual eigenvalues $|\beta_\mu|$, where $\beta_k=x_*^k(\delta_k+\eta_k)$; it does not replace that multiplier by a single geometric operator norm. Thus the result sums every reverse degree. Only the specialization and scalar bounds below are new applications of that established contraction.

## Complete-sector bound at the one-nome point

The new interval certificate proves

$$
\sum_{k\ge1}\frac{(g_k-1)_+}{k}<\frac53,
\qquad
\sum_{k\ge1}(g_k)_+<11.
\tag{6}
$$

Only modes $1,2,3,4$ can contribute to the first sum. Rounded diagnostic values of their total and the positive-source bound are

$$
\sum_k\frac{(g_k-1)_+}{k}=1.6574526705\ldots,
\qquad
\sum_k(g_k)_+<10.706445.
$$

These decimals are not used as assumptions. Modes through 64 are enclosed with ball arithmetic; the complete tail is bounded geometrically. In particular, for $k\ge65$, the certificate verifies $|\delta_k|\le8|x_*|^k/(1-|x_*|^k)^3<\kappa^k$ and uses

$$
g_k\le2s^k+4\kappa^k+\kappa^{2k}
+(\kappa s)^k+(\kappa/s)^k.
\tag{7}
$$

The right side is decreasing and below one there, and its geometric sum bounds the positive tail.

For every circle probability measure with moments $u_k$, equation (6) implies

$$
\sum_{k\ge1}\frac{g_k-1}{k}|u_k|^2<\frac53.
$$

The Poisson-smoothed Weyl inequality used in the complete-sector note then gives

$$
Z_m(g)\le\exp\left(\frac53m^2+13m\right)
\qquad(m\ge1).
\tag{8}
$$

The linear term is valid because its two costs are at most $3m/2$ from the Weyl prefactor and $11m$ from (6). The rank-one case follows directly from $Z_1(g)=\exp\sum g_k/k\le e^{11}$.

The scalar certificate also proves

$$
\log\kappa+\frac7{10}\left(\frac53-\frac{13}{170}\right)
<-\frac1{40}.
\tag{9}
$$

Combining (5), (8), and (9) yields the complete-source result

$$
\boxed{
|G_N^{(m)}(p_*)|
\le\exp\left(13m-\frac{mN}{40}\right),
\qquad 1\le m\le\frac{7N}{10}.
}
\tag{10}
$$

Every nome degree is included in (10). For $N\ge1040$, it is at most $e^{-mN/80}$.

## Complementary nome region

Retain the onset and window of [the quadratic-window theorem](marked-quadratic-nome-window-40.md):

$$
b_r=r^2+17Nr,\qquad
L_{N,r}=\left\lfloor\frac{r^2}{100}+\frac{rN}{30}\right\rfloor,
\qquad D_r=b_r+L_{N,r}.
\tag{11}
$$

Let $T_D$ mean the Taylor polynomial in the nome variable along the complete curve $x=\omega^2p^{17}$, $q=p^{50}$. Put $M=\lfloor7N/10\rfloor$ and define, for $1\le r\le M$,

$$
\boxed{
h_{N,r}^{(M)}(p_*)
=(-1)^r\sum_{m=r}^{M}\binom mr
\left[G_N^{(m)}(p_*)-(T_{D_r}G_N^{(m)})(p_*)\right],
}
\tag{12}
$$

with $h_{N,r}^{(M)}=0$ for $r>M$.

This is an actual part of the complementary nome region: every summand has nome degree strictly larger than $D_r$, hence excess $K>L_{N,r}$ in marked order $r$. Coefficientwise, the exact finite binomial identity shows that (12) contains precisely the sectors $m\le M$ in that region. The difference between the full marked tail and (12) contains only sectors $m>M$ coefficientwise. Since (12) is a finite analytic sum, this identification does not assume analytic convergence of the unresolved infinite sector expansion.

If $D_r<b_m$, then $T_{D_r}G_N^{(m)}=0$. Otherwise, for $m\ge r$,

$$
D_r-b_m\le L_{N,r}\le L_{N,m}.
$$

The quadratic-window theorem therefore gives

$$
|(T_{D_r}G_N^{(m)})(p_*)|
\le e^{-m^2/125-mN/120}.
\tag{13}
$$

Combining the complete value (10) with the actual Taylor polynomial (13), rather than inferring a Taylor bound from the complete value, proves

$$
\begin{aligned}
\sum_{r=1}^{M}U^r|h_{N,r}^{(M)}(p_*)|
\le\sum_{m=1}^{M}\bigl[(1+U)^m-1\bigr]
\left[e^{13m-mN/40}+e^{-m^2/125-mN/120}\right].
\end{aligned}
\tag{14}
$$

For fixed $U$ and sufficiently large $N$, this is exponentially small. More explicitly, if $N\ge1040$ and $(1+U)e^{-N/120}<1$, set $z=e^{-N/120}$. Then

$$
\boxed{
\sum_{r=1}^{M}U^r|h_{N,r}^{(M)}(p_*)|
\le\frac{2Uz}{(1-z)(1-(1+U)z)}.
}
\tag{15}
$$

Unlike a fixed-excess statement, equations (12)–(15) include arbitrarily large nome excess in every retained sector. The sector range itself is macroscopic in $N$. At a fixed $N$ it is finite, so this result does not change the unresolved marked-order radius as $r\to\infty$.

The two gradings are distinct. Reverse degree counts the additional paired cross-kernel charge, whereas nome excess also receives contributions from the self weight and from all higher nome coefficients of the source. There is no identification of a reverse-degree cutoff with $K\le L_{N,r}$. The argument first sums every reverse degree in (5) and only then subtracts the explicitly controlled nome Taylor polynomial in (12).

## Limitation of the remaining positive functional

The same specialization gives a sharp limitation on trying to extend (10) to all $m$ at fixed $N$ by improving the upper bound on $Z_m(g)$. For any fixed admissible forward scale $a>0$, define

$$
g_k^{(a)}=2\Re(p_*^k-\delta_k)+a^k|\delta_k+\eta_k|,
\qquad
\mathcal E_{N,m}(a)=s^{m^2}a^{mN}Z_m(g^{(a)}),
\tag{16}
$$

assuming the complete source is summable. This is the positive functional produced by the forward operator norm, reverse-profile modulus, and Bessel steps.

The single-cosine Haar-volume lower bound from [batch 37](global-gaussian-variation-obstruction-37.md) applies to the full source in (16). Use a positive circle density with first moment $c<1/2$ and every higher positive moment zero. Its pressure is $c^2(g_1^{(a)}-1)$. Letting $c\uparrow1/2$, and noting that $a^{mN}$ has zero quadratic rate at fixed $N$, gives

$$
\begin{aligned}
\liminf_{m\to\infty}\frac1{m^2}\log\mathcal E_{N,m}(a)
&\ge\log s+\frac{g_1^{(a)}-1}{4}\\
&\ge-\frac{13}{170}
+\frac{2\Re(p_*-\delta_1)-1}{4}
>\frac{19}{100}.
\end{aligned}
\tag{17}
$$

The certified value of the last expression before the rational lower bound is $0.1941976747\ldots$. The reverse contribution is nonnegative, so even deleting it cannot remove this obstruction. Higher modes vanish only in the selected trial density; they remain in the exact integral and in its uniform tail control.

Equation (17) concerns the positive functional after signed Schur contraction and after the self weight has been kept intact. It is therefore a different obstruction from the earlier modulus of the original double-circle integrand. It rules out obtaining all-order decay by optimizing an upper bound on this particular unprojected Bessel functional. It does not give a lower bound on $|G_N^{(m)}|$, does not prove divergence of the marked series, and does not apply to estimates retaining the omitted finite-charge projector or further transpose-versus-adjoint and reverse-phase cancellation.

## Certificate and remaining region

The [new scalar certificate](one_nome_signed_selfweight_certificate_40.py) and its [output](one-nome-signed-selfweight-certificate-40.json) verify (4), (6), (9), and the strict margin in (17) using interval arithmetic for the transcendental point and a complete geometric mode tail. No gauge-rank computation is used.

The combination now removes the entire nome window at all marked orders and, in addition, its complete high-excess contribution from every sector $m\le7N/10$. The remaining part has both high nome excess and sector size above that cutoff. Its signed control is still required. The positive-functional obstruction (17) identifies why this remaining step needs information beyond the contraction used here; no confinement or entropy conclusion is inferred.
