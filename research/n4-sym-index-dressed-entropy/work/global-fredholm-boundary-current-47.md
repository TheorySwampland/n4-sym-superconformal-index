# Quantitative first-mode conditioning at the complete width boundary

Date: 2026-10-25. Batch 47, baseline `6ef4c95`. The exploration entry was reread in full. This note identifies the first Heisenberg annihilation current in the gap coordinates of the complex $q$-Whittaker basis. Only one bounded boundary operator fails to commute with the width projection. Its full conjugation, including the actual rational first physical mode, has a perimeter-order norm bound on the retained source space. The internal hopping current and the other physical modes are kept distinct: this boundary-factor estimate is not promoted to a bound for the complete heat-conjugated projection or the physical sector.

## Gap coefficient space

Let $0<|p|<1$, and use the monic $q$-Whittaker basis $P_\lambda^{\mathrm W}(X;p)$. Write

$$
n_i=\lambda_i-\lambda_{i+1},\qquad
|\lambda|=\sum_{i\ge1}i n_i,\qquad
\lambda_1=\sum_{i\ge1}n_i.
\tag{1}
$$

Equip its coefficient space with the positive Hermitian norm

$$
\left\|\sum_\lambda c_\lambda P_\lambda^{\mathrm W}\right\|_p^2
=\sum_\lambda|c_\lambda|^2
\prod_{i\ge1}|\phi_{n_i}(p)|,
\qquad \phi_n(p)=\prod_{r=1}^n(1-p^r).
\tag{2}
$$

This is the modulus of the diagonal stable bilinear norm in that basis. It is not the ordinary Hall norm. The width projection $\mathsf P_m$ of [batch 46](global-fredholm-heat-conjugated-projection-46.md) is orthogonal in (2), since it selects exactly $\sum_i n_i\le m$.

On one gap coordinate define

$$
a_i|n\rangle=(1-p^n)|n-1\rangle,
\qquad
a_i^+|n\rangle=|n+1\rangle.
\tag{3}
$$

The symbol $+$ in (3) denotes the algebraic raising operator, not the Hermitian adjoint for complex $p$. Directly from (2),

$$
\|a_i\|,\ \|a_i^+\|\le\sqrt2.
\tag{4}
$$

## Exact first current

The one-box $q$-Whittaker branching coefficient gives

$$
\boxed{
\partial_{p_1(X)}P_\lambda^{\mathrm W}
=\sum_{i:\lambda_i>\lambda_{i+1}}
\frac{1-p^{\lambda_i-\lambda_{i+1}}}{1-p}
P_{\lambda-e_i}^{\mathrm W}.
}
\tag{5}
$$

For example, this follows by taking the coefficient of the one-variable alphabet $z$ in $P_\lambda^{\mathrm W}(X+z)$. Only $p_1(z)=z$ contributes at that order; the horizontal-strip coefficient for removing one box in row $i$ is $(1-p^{\lambda_i-\lambda_{i+1}})/(1-p)$.

In gap coordinates, (5) is the exact current decomposition

$$
\boxed{
\partial_{p_1(X)}
=\frac1{1-p}
\left(a_1+\sum_{i\ge2}a_{i-1}^+a_i\right).
}
\tag{6}
$$

The sum is finite on every partition vector. Each internal hop preserves the total gap number $\sum_i n_i$, while $a_1$ decreases it by one. Therefore

$$
\left[\sum_{i\ge2}a_{i-1}^+a_i,\mathsf P_m\right]=0,
\qquad
(1-\mathsf P_m)\partial_{p_1(X)}\mathsf P_m=0.
\tag{7}
$$

The only crossing block is the first-row removal from width $m+1$ to width $m$. Its norm is

$$
\boxed{
\left\|\mathsf P_m\partial_{p_1(X)}(1-\mathsf P_m)\right\|_p
=\frac{\max_{1\le n\le m+1}\sqrt{|1-p^n|}}{|1-p|}
\le\frac{\sqrt2}{|1-p|}.
}
\tag{8}
$$

The equality is on the direct sum of all homogeneous degrees. The possible source states have width $m+1$, and their first gap can be any integer from $1$ to $m+1$. Distinct source partitions map to distinct retained partitions, so the largest normalized coefficient gives the norm. In particular, (8) has no factor involving the total source degree.

If the $Y$ alphabet has ordinary Hall degree at most $J$, then

$$
\boxed{
\left\|[\delta_1(x)\partial_{X_1}\partial_{Y_1},\mathsf P_m]\right\|
\le\frac{|\delta_1(x)|}{|1-p|}\sqrt{2J}.
}
\tag{9}
$$

The norm in (9) is the product of (2) in $X$ and the ordinary Hall norm in $Y$. This is an exact boundary estimate for the actual first heat mode; it is not a generic estimate of the full annihilation operator on degree $D$.

## Complete boundary-factor conjugation

The powers of $a_1$ have a uniform bound. With $s=|p|$, put

$$
C_p^2=\prod_{n\ge1}(1+s^n)<\infty.
$$

Then

$$
\|a_1^r\|_p^2
=\sup_{n\ge r}\prod_{j=0}^{r-1}|1-p^{n-j}|
\le C_p^2,
\qquad r\ge1.
\tag{10}
$$

On a vector of total gap number $q$, the repeated commutator has scalar factor

$$
\operatorname{ad}_{a_1}^{,r}(\mathsf P_m)
=a_1^r\sum_{\ell=0}^r(-1)^\ell\binom r\ell
\mathbf 1_{q-\ell\le m}.
\tag{11}
$$

The factor vanishes unless $m<q\le m+r$. In that interval its absolute value is
$\binom{r-1}{q-m-1}\le2^{r-1}$. Hence

$$
\boxed{
\|\operatorname{ad}_{a_1}^{,r}(\mathsf P_m)\|_p
\le C_p2^{r-1}.
}
\tag{12}
$$

Let $\vartheta(x)=\delta_1(x)/(1-p)$ and define the boundary-only heat factor

$$
\mathsf B(x)=\exp[-\vartheta(x)a_1\partial_{Y_1}].
\tag{13}
$$

On $Y$ degree at most $J$, its conjugation series terminates at $r=J$. The ordinary Hall estimate
$\|\partial_{Y_1}^{,r}\|\le\sqrt{J!/(J-r)!}\le J^{r/2}$ and (12) imply

$$
\boxed{
\|\mathsf B(x)\mathsf P_m\mathsf B(x)^{-1}\|
\le1+\frac{C_p}{2}
\left(e^{2|\vartheta(x)|\sqrt J}-1\right).
}
\tag{14}
$$

This retains every power of the boundary factor through the chosen degree. It does not replace that factor by its linear term.

## Actual source bound

At the same rational physical parameters,

$$
p=\frac9{10}-\frac i4,\qquad
x_* =\frac{99i}{350},\qquad
|x-x_*|\le10^{-6},
$$

the complete first source is

$$
\vartheta(x)=\frac{1-x^3/p}{(1-x)^3}-1.
\tag{15}
$$

The following exact rational checks give a uniform ceiling:

$$
|\vartheta(x_*)|^2
=\frac{497734479400650129}{808192484266148449}
<\left(\frac{79}{100}\right)^2,
\tag{16}
$$

and, with $R=2/7$ and $s_-=93/100$,

$$
\sup_{|x|\le R}|\vartheta'(x)|
\le\frac{3R^2}{s_-(1-R)^3}
+\frac{3(1+R^3/s_-)}{(1-R)^4}
<13.
\tag{17}
$$

Thus $|\vartheta(x)|<4/5$ on the physical neighborhood. Also $s<187/200$ gives
$C_p<\exp[187/26]$. Equation (14) therefore yields the explicit complete boundary-factor estimate

$$
\boxed{
\sup_{|x-x_*|\le10^{-6}}
\|\mathsf B(x)\mathsf P_m\mathsf B(x)^{-1}\|
\le1+\frac{e^{187/26}}2
\left(e^{(8/5)\sqrt J}-1\right).
}
\tag{18}
$$

For every source block relevant to the full cutoff $D=24N^2$, one has $J\le24N^2$, so the variable exponential in (18) is at most
$\exp[(8/5)\sqrt{24}\,N]$. This is perimeter order in the native coefficient norm (2).

## What remains coupled

The full first-mode heat uses the whole current (6), not just $a_1$. Although the internal hopping current commutes with $\mathsf P_m$, it does not commute with $a_1$. Consequently (18) cannot be substituted for the conjugation by
$\exp[-\delta_1\partial_{X_1}\partial_{Y_1}]$ without controlling the ordered interaction between those currents. The other physical modes must also remain in the complete source.

Moreover, the native norm (2) is not the Hall norm of the signed contraction. The companion [projection estimate](global-fredholm-projection-area-lower-bound-47.md) shows why a generic conversion is costly: the global Hall width projection can have area-order growth. No norm equivalence with a harmless constant is assumed here.

The complete heat-conjugated projection still has the exact, finite commutator expression

$$
\mathsf P_{m,\delta}
=\sum_{\mathbf r\ge0}
\prod_{k\ge1}\frac{[-k\delta_k(x)]^{r_k}}{r_k!}
\left(\prod_{k\ge1}\operatorname{ad}_{\partial_{X_k}}^{r_k}\right)
(\mathsf P_m)
\prod_{k\ge1}\partial_{Y_k}^{r_k},
\tag{19}
$$

interpreted in the triangular physical budget of batch 46. Formula (19) groups the projection before taking a norm and keeps all modes. Equations (8), (9), and (18) supply quantitative information about its first boundary current. A joint estimate retaining the internal current and the complete physical Gaussian contraction remains open; no new complete sector interval is asserted.
