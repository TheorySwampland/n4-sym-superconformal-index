# Cost of increasing the marked degree

The fixed-mark argument has two different losses. Its quadratic dependence on the marked degree is removable at the elementary-strip stage, and the Newton coefficients have an exact exponential occupation sum. However, taking absolute values of individual Macdonald Pieri paths creates a real obstruction: an explicit family gives growth $\exp(c b^2)$ even after physical normalization and division by $b!$. The exact trace at $\xi=0$ has no such growth. A proof that sums all marks must therefore retain cancellation between these paths, or avoid their absolute expansion.

A stronger one-cell estimate, proved below, is still useful for a growing but restricted range of marks. It replaces the former $d^{O(D)}$ bound by $(d+1)e^{O(D)}$, where $d$ is the external degree and $D$ the Durfee side. This improves the rare-sector cutoff range. These deductions are new and await independent review; the established theorem in [ward-fixed-mark.md](ward-fixed-mark.md) is not changed.

## Normalization

Let $h=e^{-\varepsilon}$ and $Z(h)=\prod_{m\ge1}(1-h^m)^{-1}$. At $\xi=0$, the Ward operator is the identity, so the independent oscillator calculation is exact:

$$
\frac{\operatorname{Tr}(h^D p^\gamma\partial^\gamma)}
{Z(h)}
=
\gamma!\prod_{m\ge1}
\left(\frac{h^m}{1-h^m}\right)^{\gamma_m}.
\tag{1}
$$

Write

$$
b=\sum_m m\gamma_m,\qquad k=\sum_m\gamma_m,\qquad
\gamma!=\prod_m\gamma_m!.
$$

After multiplication by $\prod_m[(1-h^m)/h^m]^{\gamma_m}$, the right side of (1) is exactly $\gamma!$. Thus the useful all-mode target is a physical normalized bound of size $C^b\gamma!$. Only for repeated first-mode marks does this become $C^b b!$.

In particular, $1-h^m\le m\varepsilon$ supplies one power of $\varepsilon$ per occupied mode, not $m$ powers. A bound that counts all $b$ added cells as separate thermal singularities cannot by itself yield the all-mode oscillator scale.

## Legal strip

Consider the dual elementary Pieri formulas used in [ward-fixed-mark.md](ward-fixed-mark.md#elementary-strip), at parameters $(a,s)=(u^{-1},q)$. If a vertical strip $\nu+\mathbf1_A$ is legal, then the active rows in any equal-length block of $\nu$ form an initial segment. The inactive rows in that block are one contiguous suffix.

Consequently, fixing an active row does not split an equal-length block into several inactive pieces. If all intermediate partitions have Durfee side at most $D$, there are at most $2D$ distinct positive row lengths and one zero length. The telescoped block estimate therefore improves to

$$
|[P_\kappa]e_rP_\nu|,
\ |[Q_\kappa]e_rQ_\nu|
\le [C(d+1)]^{(4D+3)r}.
\tag{2}
$$

The $2r^2$ term in the earlier coarse bound is unnecessary. Here and below the torus constant $C$ is fixed independently of the mark count.

There is also a degree-independent path count. Put $K_D=2D+1$. A legal $r$-strip is determined by the number of active rows in each equal-length block, hence has at most

$$
\binom{r+K_D-1}{K_D-1}\le K_D^r
\tag{3}
$$

choices. Products of elementary operators of total degree $b$ therefore have at most $K_D^b$ paths. This is preferable to counting arbitrary choices among all $d$ rows.

## Newton coefficient

Let

$$
A_\gamma=\sum_\alpha |[e^\alpha]p^\gamma|.
$$

The coefficient of $e^\alpha$ in $p_m$ has sign $(-1)^{m-|\alpha|}$. Products of these expansions have the same sign at any fixed final $\alpha$, so there is no cancellation in this coefficient norm. Newton's identity gives

$$
\sum_\alpha |[e^\alpha]p_m|=2^m-1,
$$

and therefore

$$
\boxed{
A_\gamma=\prod_m(2^m-1)^{\gamma_m}\le2^b.
}
\tag{4}
$$

For example, the single-mode generating series is

$$
-\log\left(1-\sum_{r\ge1}e_r z^r\right)
=\sum_{m\ge1}\frac{z^m}{m}
\sum_\alpha |[e^\alpha]p_m|\,e^\alpha.
$$

Combining (2)–(4), for fixed endpoints of degree difference $b$ and upper Durfee side $D$,

$$
|a_P^\gamma|,\ |a_Q^\gamma|
\le A_\gamma K_D^b[C(d+1)]^{(4D+3)b}.
\tag{5}
$$

The exact modified pairing is

$$
\beta^\gamma_{\lambda\mu}
=\prod_m\left(\frac{1-q^m}{m(1-u^{-m})}\right)^{\gamma_m}
a_P^\gamma a_Q^\gamma.
$$

On a fixed strict torus, its scalar prefactor is bounded by

$$
C_0^b U_1^b\prod_m m^{-\gamma_m},
\qquad C_0=\max\left(1,\frac2{1-U_1}\right).
$$

The occupation normalization has a particularly simple exact sum. Define $z_\gamma=\prod_m m^{\gamma_m}\gamma_m!$. Then

$$
\begin{aligned}
\sum_\gamma\frac{A_\gamma^2}{z_\gamma}x^b
&=\exp\left[
\sum_{m\ge1}\frac{(2^m-1)^2x^m}{m}
\right]\\
&=\frac{(1-2x)^2}{(1-4x)(1-x)}.
\end{aligned}
$$

Thus, for $b\ge1$,

$$
\boxed{
\sum_{\sum m\gamma_m=b}\frac{A_\gamma^2}{z_\gamma}
=\frac{4^b-1}{3}.
}
\tag{6}
$$

Newton expansion, legal-strip branching, and the occupation factorial therefore cost only an exponential in $b$ at fixed $D$. They are not the obstruction. The surviving analytic factor in this proof is $[C(d+1)]^{(8D+6)b}$.

For comparison, the alternative fixed-endpoint multinomial path bound introduces

$$
W_\gamma
=b!\prod_m
\left(m[z^m](-\log(2-e^z))\right)^{\gamma_m}.
$$

Its occupation sum is

$$
\sum_{\sum m\gamma_m=b}\frac{W_\gamma}{z_\gamma}
=b![z^b]\frac1{2-e^z},
$$

which is asymptotic to $b!/[2(\log2)^{b+1}]$. This bound introduces an avoidable factorial and is less useful than (3).

The residual polynomial majorant also cannot be summed in all marks. For any fixed $D\ge1$, the positive thermal majorant $\sum_{d\ge b}h^d(d+1)^{(8D+6)b}$ already has zero radius in a variable weighting $b$: its term at $d=b$ grows superexponentially. This observation concerns the stated majorant, not the actual trace.

## Two-arm corner estimate

Fix a larger parameter torus $|q|=Q_1$, $|u|=U_1$ as in [ward-fixed-mark.md](ward-fixed-mark.md#parameter-torus), with

$$
\alpha=-\log Q_1,\qquad \beta=-\log U_1,
$$

and $\alpha/\beta$ quadratic irrational. For a corner of content $q^xu^y$, call

$$
\ell(x,y)=\alpha x+\beta y
$$

its logarithmic content.

If $\lambda$ has Durfee side $D$, every addable or removable content coordinate satisfies

$$
\min(x,y)\le D.
\tag{7}
$$

Partition the corners into the horizontal arm $y\le D$ and the vertical arm $y>D,\ x\le D$.

Fix a corner $x_0$. Among the horizontal-arm corners with $|\ell-\ell(x_0)|\le1$, any two coordinate differences have size $O(D+1)$: their vertical coordinates differ by at most $D$, and their horizontal difference is at most $(\beta D+2)/\alpha$. The quadratic irrational estimate therefore separates their logarithmic contents by

$$
\delta_D=\frac{c}{D+1}.
\tag{8}
$$

The same holds in the vertical arm. In the arm containing $x_0$, zero is one of these logarithmic differences. In the other arm, discard the corner nearest to zero, if it exists. The remaining ordered absolute differences in each arm are at least $\delta_D j/2$, $j=1,2,\ldots$.

Every corner-residue factor is $(1-c_0v)/(1-v)$, with $c_0=qu$ or $(qu)^{-1}$. For $|\log|v||\le1$, its modulus is at most a fixed constant divided by $|\log|v||$. Hence the product over one separated arm is bounded by

$$
\frac{(C/\delta_D)^n}{n!}
\le \exp(C/\delta_D)
=\exp(O(D+1)).
\tag{9}
$$

The factors outside this logarithmic window are uniformly bounded, and there are $O(D+1)$ of them. Only the one discarded corner may use the full degree-dependent Diophantine lower bound. Its cost is at most $C(d+1)$.

The paired one-cell residue formula therefore gives the stronger estimate

$$
\boxed{
|\beta_{\nu\lambda}^{(1)}|
\le C(d+1)e^{C(D+1)},
}
\tag{10}
$$

where $d$ bounds the sizes of the adjacent diagrams and $D$ their Durfee side. It is uniform in the phases on the chosen torus. Compared with the earlier bound, the degree polynomial has degree one, independently of $D$.

The single degree factor cannot be removed from an absolute edge estimate. For hook shapes $(L,1^{J-1})$, the top addable and bottom addable contents are $q^L,u^J$. Along rational approximants to $\alpha/\beta$, their ratio approaches one at rate $1/(L+J)$. All other factors in that residue have nonzero limits. Thus some paired edge magnitudes grow proportionally to the external degree even though $D=1$.

## First-mode exceptional sector

Consider a word with $b$ multiplications by $p_1$ and $b$ differentiations, decorated by $J$ scalar edge factors bounded by $M\ge1$. Suppose the starting partition has degree $d$ and Durfee side at most $L$.

Every intermediate partition has Durfee side at most $L+\lfloor\sqrt b\rfloor$. Indeed, the starting partition has no cell with both coordinates greater than $L$; reaching Durfee side $L+r$ requires adding at least the $r^2$ cells of that southeast square. There are only $b$ additions in the word.

Put $T=L+\sqrt b+1$. Each step has at most $2T+1$ corner choices. The Macdonald norm factors telescope around a closed path, so (10) bounds its product. Consequently

$$
\sum_{\text{closed paths}}
|\text{decorated weight}|
\le M^J(C T)^{2b}
[C(d+b+1)]^b e^{CbT}.
\tag{11}
$$

For the monotone block $p_1^b\partial_{p_1}^b$ starting at its upper endpoint, every intermediate partition lies inside that endpoint. Then $T$ may be replaced by $L+1$, and $d+b+1$ by $d+1$.

Let $E_b(\varepsilon,L)$ be the absolute thermal contribution from starting partitions of Durfee side at most $L$, divided by $Z(e^{-\varepsilon})$ and multiplied by $\varepsilon^b$. The uniform spectral bound for $\mathsf R_\xi$ contributes only one fixed prefactor. Absorbing $(d+b+1)^b$ in half of the thermal weight gives, for $0<\varepsilon\le1$,

$$
\varepsilon^b(d+b+1)^b e^{-\varepsilon d}
\le C^b b!\,e^{-\varepsilon d/2}.
\tag{12}
$$

For example, split $(d+b+1)^b\le2^b(d^b+(b+1)^b)$ and use $b!\ge(b/e)^b$. Unlike a shifted maximum bound, (12) introduces no $e^{\varepsilon b}$ loss.

For $\varepsilon L\le1$,

$$
Z_{\le L}(e^{-\varepsilon/2})
\le (L+1)\left(\frac{4e}{\varepsilon L}\right)^{2L}.
$$

Using $\log Z(e^{-\varepsilon})=\pi^2/(6\varepsilon)+O(\log\varepsilon^{-1})$, equations (11)–(12) give

$$
\boxed{
\frac{E_b(\varepsilon,L)}{C^b b!M^J}
\le
\exp\left[
-\frac{\pi^2}{6\varepsilon}
+CbT+2b\log T
+2L\log\frac C{\varepsilon L}
+O\!\left(\log\frac{L+1}{\varepsilon}\right)
\right].
}
\tag{13}
$$

The usual physical factor $((1-h)/h)^b$ differs from $\varepsilon^b$ by at most an exponential in $b$ for $0<\varepsilon\le1$, and can be used in (13). If $J=O(b)$ and each scalar decoration is bounded by a fixed power of $\varepsilon^{-1}$, add $O(b\log\varepsilon^{-1})$ to the exponent.

## Cutoff range

Put $t=\log\varepsilon^{-1}$. The rare partition count alone has the full suppressing exponent whenever $\varepsilon L\to0$:

$$
\log\frac{Z_{\le L}(e^{-\varepsilon/2})}{Z(e^{-\varepsilon})}
=-\frac{\pi^2}{6\varepsilon}+o(\varepsilon^{-1}).
$$

The mark factor $e^{CbL}$ imposes a stronger restriction. Choosing the smallest cutoff allowed by the high-Durfee argument gives the following ranges in (13).

| Required lower cutoff | Range retaining $-\pi^2/(6\varepsilon)+o(\varepsilon^{-1})$ | Degree scale when $\varepsilon\asymp d^{-1/2}$ |
|---|---|---|
| $L\ge b+ct$ | $b=o(\varepsilon^{-1/2})$ | $b=o(d^{1/4})$ |
| $L\ge c_0bt$ | $b=o((\varepsilon t)^{-1/2})$ | $b=o(d^{1/4}/\sqrt{\log d})$ |
| $L\ge c\sqrt b+c_1t$ | $b=o(\varepsilon^{-2/3})$ | $b=o(d^{1/3})$ |

The third row applies only if a future high-Durfee proof needs the actual Durfee drift rather than a larger contour-depth buffer. It is not a claim that the existing multi-current contour argument satisfies that lower cutoff.

Small constant multiples of each critical scale still leave an exponentially suppressing remainder. At those scales, the branch count, the partition count, and $\log b!$ are lower-order terms; $CbL$ or $Cb^{3/2}$ is the limiting cost.

One way to make the factorial scale explicit over an admissible range is

$$
L_b(\varepsilon)
=\left\lfloor\frac{\eta}{\varepsilon(b+t)}\right\rfloor
\tag{14}
$$

with a fixed small $\eta>0$. Then $bL_b\le\eta/\varepsilon$, and the partition-count term is $o(\varepsilon^{-1})$. Provided this cutoff exceeds the lower requirement and the remaining $b\sqrt b$ term is $o(\varepsilon^{-1})$,

$$
E_b(\varepsilon,L_b)
\le C^b b!M^J
\exp\left[-\frac{\pi^2/6-C\eta+o(1)}{\varepsilon}\right].
\tag{15}
$$

For the first two rows, the feasibility inequalities are, up to integer margins,

$$
\varepsilon(b+t)(b+ct)\le\eta,
\qquad
\varepsilon c_0bt(b+t)\le\eta,
$$

respectively. These reproduce the ranges in the table. No choice satisfying either lower constraint extends this particular estimate uniformly to all $b$.

## Absolute-path obstruction

The preceding limitation is not solely an artifact of the upper bound (10). There is an explicit obstruction to estimating all marked blocks by the sum of the magnitudes of their individual Pieri paths.

Choose real parameters

$$
q=e^{-\alpha},\qquad u=e^{-\beta},\qquad
\alpha=\frac1{10},\quad \beta=\sqrt2,\quad
\kappa=\frac{\beta}{\alpha}>2.
$$

For $J\ge1$, define the strict partition

$$
\lambda_i^{(J)}
=\left\lfloor\kappa(J-i+1)\right\rfloor,
\qquad 1\le i\le J.
\tag{16}
$$

Consider any intermediate shape obtained by adding one cell to some of its rows, with no row used twice. All these additions are legal because the initial row gaps exceed two. There are always $J+1$ addable and $J$ removable corners.

Put $T_0=\beta J$. The addable logarithmic contents lie in $[T_0-\alpha,T_0+\alpha]$, including the bottom axis corner at $T_0$. The removable logarithmic contents lie in $[T_0-2\alpha,T_0]$. If the next cell is added to an unused row, its logarithmic content lies in $[T_0-\alpha,T_0]$.

Relative to this selected addable content, every other corner ratio $v$ therefore obeys

$$
e^{-2\alpha}\le v\le e^{2\alpha}.
$$

The paired residue formula gives the uniform lower bounds

$$
\left|\frac{1-v/(qu)}{1-v}\right|
\ge
\frac{e^{\beta-\alpha}-1}{e^{2\alpha}-1},
$$

$$
\left|\frac{1-quv}{1-v}\right|
\ge
\frac{1-e^{\alpha-\beta}}{e^{2\alpha}-1}.
$$

All denominator factors are nonzero because $\alpha/\beta$ is irrational. There are $J$ factors of each kind, hence every such addition satisfies

$$
\boxed{
|\beta_{\rm edge}|
\ge K^J,\qquad
K=
\frac{(e^{\beta-\alpha}-1)(1-e^{\alpha-\beta})}
{(e^{2\alpha}-1)^2}
>40.
}
\tag{17}
$$

Set $J=b$ and choose any path adding one cell in each row. In the expansion of the paired block $p_1^b\partial_{p_1}^b$, pair this path with its reverse. The magnitude of this individual summand is the product of the one-cell paired magnitudes, so it is at least

$$
K^{b^2}.
\tag{18}
$$

The upper endpoint still has only $b$ rows, so its Durfee side is at most $b$. The initial degree obeys

$$
d_0=\sum_{j=1}^b\lfloor\kappa j\rfloor
\le\frac{\kappa b(b+1)}2.
$$

Now take $\xi=0$, so $R_\lambda=1$ exactly. After physical normalization, occupation division by $b!$, and division by $Z(h)$, the positive absolute-path majorant contains the term

$$
\frac{(1-h)^b}{b!Z(h)}\,
h^{d_0}K^{b^2}.
\tag{19}
$$

For fixed $h=e^{-\varepsilon}$ with

$$
0<\varepsilon<\frac{2\log K}{\kappa}
\quad
\left(\frac{2\log K}{\kappa}\approx0.524\right),
$$

the logarithm of (19) is bounded below by

$$
\left(\log K-\frac{\varepsilon\kappa}{2}\right)b^2
-\log b!+O_\varepsilon(b).
$$

It grows quadratically in $b$. Therefore this absolute-path majorant has zero transverse radius. The same term lies in any exceptional sector whose cutoff satisfies $L_b\ge b$.

This is not a counterexample to the marked trace. Equation (1) says that this exact first-mode occupation coefficient, after physical normalization and division by $b!Z(h)$, is one at $\xi=0$. The exponentially large path contributions cancel. Equations (17)–(19) show precisely why those cancellations cannot be replaced by an absolute path estimate over all marks.

## Consequence for the next step

The legal-strip and Newton losses can be removed without new analytic input. The one-cell two-arm estimate also gives a useful growing-mark regime, including an explicit factorial bound for the exceptional sector over the admissible cutoff range.

The remaining all-mode requirement is stronger. It must preserve cancellation within a complete marked mode, so that thermal powers are charged to $k=\sum\gamma_m$ rather than $b=\sum m\gamma_m$, and it must preserve cancellation between the large Pieri paths in (18). A bound for a complete connected current, paired shuffle block, or character operator could supply that missing information. The finite-word absolute estimate alone cannot.
