# Control of the upper sector strip in the actual finite nome jet

Date: 2026-10-25. Batch 43, starting from baseline `5e61708`. The exploration entry was reread in full. At the actual physical point, the complete Taylor jets through nome degree $348N^2$ are exponentially small throughout the linear sector strip $\lceil239N/20\rceil\le m\le12N$. The bound uses the contracted coefficient majorant at a new auxiliary radius; it controls the actual finite jets directly and requires no estimate of a complete-sector Taylor remainder. The existing batch-40 window alone also controls the narrower strip $\lceil299N/25\rceil\le m\le12N$, with a stronger decay rate. The unresolved finite corridor therefore loses an additional upper sector strip. Its remaining middle, and the original entropy proposition, are not settled.

## Actual jet and result

Use the complete one-nome curve and physical point

$$
x=\omega^2p^{17},\qquad q=p^{50},\qquad
p_*=e^{-13/170-5\pi i/102},\qquad s=|p_*|=e^{-13/170}.
$$

For integers $N,m\ge1$, retain the exact sector onset and coefficient expansion

$$
b_m=m^2+17Nm,\qquad
G_N^{(m)}(p)=p^{b_m}\sum_{K\ge0}g_{N,m,K}p^K.
\tag{1}
$$

Let

$$
D_N=348N^2,
\qquad
\widehat G_{N,m}=(T_{D_N}G_N^{(m)})(p_*),
\qquad
M_N=\left\lceil\frac{239N}{20}\right\rceil.
\tag{2}
$$

Since $b_{12N}=D_N$ and $b_m$ is increasing, the actual degree-$D_N$ sector reconstruction ends exactly at $m=12N$. The new estimate is

$$
\boxed{
|\widehat G_{N,m}|\le e^{-3N^2/8}
\qquad(M_N\le m\le12N),
}
\tag{3}
$$

and consequently

$$
\boxed{
\sum_{m=M_N}^{12N}|\widehat G_{N,m}|
\le\left(1+\frac N{20}\right)e^{-3N^2/8}
\le e^{-13N^2/40}.
}
\tag{4}
$$

All bounds hold for every integer $N\ge1$. The ceilings in (2) include the endpoint correctly even when the lower rational multiple is not an integer.

## Direct use of the existing window

The [batch-40 theorem](marked-quadratic-nome-window-40.md) gives, with

$$
L_{N,m}=\left\lfloor\frac{m^2}{100}+\frac{mN}{30}\right\rfloor,
$$

$$
s^{b_m}\sum_{K=0}^{L_{N,m}}|g_{N,m,K}|s^K
\le e^{-m^2/125-mN/120}.
\tag{5}
$$

If $\alpha=m/N\ge299/25$, the increasing quadratic satisfies

$$
\frac{101}{100}\alpha^2+\frac{511}{30}\alpha-348
\ge\frac{35753}{187500}>0.
\tag{6}
$$

Since $D_N-b_m$ is an integer, equation (6) implies the exact floor-safe condition

$$
D_N-b_m\le
\left\lfloor\frac{m^2}{100}+\frac{mN}{30}\right\rfloor
=L_{N,m}.
\tag{7}
$$

Thus every term of the actual Taylor polynomial lies inside the controlled window. At this lower aspect,

$$
\frac{\alpha^2}{125}+\frac\alpha{120}
\ge\frac{2332499}{1875000}>
\frac{31}{25}.
\tag{8}
$$

Equations (5)–(8) yield the narrower-strip bounds

$$
\boxed{
|\widehat G_{N,m}|\le e^{-31N^2/25}
\qquad
\left\lceil\frac{299N}{25}\right\rceil\le m\le12N,
}
\tag{9}
$$

$$
\boxed{
\sum_{m=\lceil299N/25\rceil}^{12N}|\widehat G_{N,m}|
\le\left(1+\frac N{25}\right)e^{-31N^2/25}
\le e^{-6N^2/5}.
}
\tag{10}
$$

The final inequality uses $\log(1+N/25)\le N/25\le N^2/25$. This part is a direct application of the existing window to the actual finite reconstruction.

## Enlargement from the complete coefficient majorant

The same batch-40 derivation supplies the stronger input before its radius was fixed:

$$
\sum_{K\ge0}|g_{N,m,K}|t^K
\le3^{mN}\exp\bigl[m^2F(t)\bigr],
\qquad0<t<3^{-1/16}.
\tag{11}
$$

Every physical source mode and every nome surplus is included in (11). Its elementary bound for $t\le1/100$ is

$$
F(t)\le-2\log(1-t)-3\log(1-t/3)+5t^{16}.
\tag{12}
$$

Choose $t=1/200$. Then

$$
\begin{aligned}
F(1/200)
&\le\frac2{199}+\frac3{599}+\frac5{200^{16}}\\
&=\frac{1795}{119201}+\frac5{200^{16}}
<\frac{151}{10000}.
\end{aligned}
\tag{13}
$$

This is an exact rational inequality. For the logarithmic factors use

$$
\log3<\frac{11}{10},\qquad
\log200<\frac{16}{3}.
\tag{14}
$$

The first inequality was certified in batch 40. The second has a short rational proof: the positive Taylor sum gives

$$
e^5>\sum_{j=0}^{10}\frac{5^j}{j!}
=\frac{531185925}{3628800}>144,
\qquad
e^{1/3}>1+\frac13+\frac1{18}=\frac{25}{18},
$$

so $e^{16/3}>144\cdot25/18=200$. No new numerical computation is used in (13)–(14).

For $m\le12N$, set $K_m=D_N-b_m\ge0$. Since $s/t>1$, (11) implies

$$
\begin{aligned}
|\widehat G_{N,m}|
&\le s^{b_m}\sum_{K=0}^{K_m}|g_{N,m,K}|s^K\\
&\le s^{b_m}(s/t)^{K_m}
3^{mN}e^{m^2F(t)}\\
&=s^{D_N}t^{-K_m}3^{mN}e^{m^2F(t)}.
\end{aligned}
\tag{15}
$$

At $\alpha=m/N\in[239/20,12]$, equations (13)–(15) give

$$
\frac1{N^2}\log|\widehat G_{N,m}|
\le\mathcal E(\alpha),
$$

$$
\mathcal E(\alpha)
=-\frac{2262}{85}
+\frac{11}{10}\alpha
+\frac{151}{10000}\alpha^2
+\frac{16}{3}(348-\alpha^2-17\alpha).
\tag{16}
$$

The last parenthesis is nonnegative on this interval, so using the upper logarithmic bound in (14) has the required direction. The polynomial in (16) is strictly decreasing for $\alpha\ge0$: its derivative is

$$
\mathcal E'(\alpha)
=\frac{11}{10}-\frac{272}{3}
+2\alpha\left(\frac{151}{10000}-\frac{16}{3}\right)<0.
$$

At the lower endpoint,

$$
348-\left(\frac{239}{20}\right)^2
-17\frac{239}{20}=\frac{819}{400},
$$

$$
\boxed{
\mathcal E(239/20)
=-\frac{26550393}{68000000}
<-\frac38.
}
\tag{17}
$$

This proves (3). There are at most $1+N/20$ terms in its strip, and $\log(1+N/20)\le N/20\le N^2/20$ proves (4).

This is a genuine enlargement of the controlled finite region. At $m=239N/20$ when this is integral, the jet contains surplus $819N^2/400$, whereas the previously fixed window has width at most

$$
\left[\frac1{100}\left(\frac{239}{20}\right)^2
+\frac1{30}\frac{239}{20}\right]N^2
=\frac{219163}{120000}N^2
<\frac{819}{400}N^2.
\tag{18}
$$

Thus (3) also controls actual coefficients beyond that earlier window. It does not infer a Taylor estimate from a small complete-sector value.

## Transfer to the finite marked polynomial

Let $u=1-z$ be the mark centered at the physical determinant. The contribution of the controlled upper strip to the degree-$D_N$ marked polynomial is exactly the finite polynomial

$$
E_N(u)=\sum_{m=M_N}^{12N}\widehat G_{N,m}(1-u)^m.
\tag{19}
$$

For every fixed $U\ge0$, (4) implies

$$
\boxed{
\sup_{|u|\le U}|E_N(u)|
\le\sum_{r\ge0}U^r|[u^r]E_N(u)|
\le\exp\left[-\frac{13}{40}N^2+12N\log(1+U)\right].
}
\tag{20}
$$

The second bound is the finite binomial triangle inequality. It controls the actual marked coefficients contributed by this strip uniformly on each compact mark set, rather than only the scalar value at $u=0$. Removing (19) from the finite reconstruction therefore gives a uniform additive error bounded by $e^{-13N^2/40+O_U(N)}$; no relative error or logarithmic-rate identity is inferred without a lower bound on the retained sum.

Combined with the previously controlled lower sectors, the remaining actual finite sector corridor has upper endpoint $\lceil239N/20\rceil-1$ in place of $12N$. No estimate on its intervening middle follows from (20). The argument contains no infinite-sector interchange and makes no assertion about the radius of the untruncated physical marked series.
