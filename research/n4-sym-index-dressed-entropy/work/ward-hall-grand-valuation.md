# Hall valuation beyond the character tail

Date: 2026-10-20. The first-row reduction gives a quadratic lower bound on the Hall-parameter degree of grand-fugacity coefficients beyond the character tail. For every partition $\mu=(d-b,\tau)$ with $|\tau|=b$,

$$
\boxed{\qquad
\operatorname{ord}_{u=0}[\xi^r]X_\mu(\xi;0,u)
\geq \binom{\max(r-b,0)}2.
\qquad}
\tag{1}
$$

Here the order of the zero polynomial is $+\infty$. The estimate applies to arbitrary tail shape, without coefficient positivity or a bound on the external degree. The same proof supplies a scalar coefficient majorant that extends the complete fixed-tail character bound to every finite grand-fugacity radius. These are new deductions awaiting independent review. They do not extend the sharper two-row origin threshold to a square-root tail shift or remove the existing superexponential cost in the tail size.

## Scalar divided difference

Use the scalar factor from [the width reduction](ward-hall-width.md), equation (5):

$$
\mathcal F_{w_0,\ldots,w_j}(\xi,u)
=F_{\xi,u}[u^{w_0},\ldots,u^{w_j}],
\qquad
F_{\xi,u}(v)=\frac{(\xi;u)_\infty}{(\xi v;u)_\infty},
$$

where $w_0>\cdots>w_j\geq1$ are integers. For $r\geq0$, the $q$-binomial identity is

$$
[\xi^r]F_{\xi,u}(v)
=P_r(v;u)
:=\frac{\prod_{a=0}^{r-1}(v-u^a)}{(u;u)_r}.
\tag{2}
$$

This is the polynomial entering [the Jing divided-power formula](ward-axis-resolvent.md#exact-divided-power). Consequently, if $r<j$, then $[\xi^r]\mathcal F=0$. If $r\geq j$, then

$$
\boxed{\qquad
\operatorname{ord}_{u=0}[\xi^r]\mathcal F_{w_0,\ldots,w_j}
\geq \binom{r-j}2.
\qquad}
\tag{3}
$$

To prove this, work initially over $\mathbb Q(u)$, so the interpolation nodes are distinct. Let $S$ be the set of selected widths smaller than $r$, and write $h=|S|$. Every node $u^w$ with $w\in S$ is an exact root of the numerator of (2). If all $j+1$ nodes are roots, the divided difference vanishes. Otherwise factor those roots and use the elementary identity

$$
\left(\prod_{w\in S}(v-u^w)G(v)\right)
[u^{w_0},\ldots,u^{w_j}]
=G[u^w:w\notin S].
\tag{4}
$$

For example, (4) follows directly from the Lagrange formula: the summands at removed nodes vanish, and their denominator factors cancel at every retained node. The remaining numerator is

$$
G(v)=\prod_{a\in\{0,\ldots,r-1\}\setminus S}(v-u^a),
$$

and its remaining divided difference has order $j-h$. All retained widths are at least $r$.

The divided-difference product rule expands this expression as a sum of products in which exactly $j-h$ of the linear factors contribute their first divided difference, equal to one. Each other factor is evaluated at a retained node. There are exactly

$$
(r-h)-(j-h)=r-j
$$

such evaluated factors. An evaluated factor has the form $u^w-u^a$ with $w\geq r>a$, so its $u$ valuation is exactly $a$. The $r-j$ selected indices $a$ are distinct nonnegative integers. Their sum is therefore at least $0+1+\cdots+(r-j-1)=\binom{r-j}2$. Every term has this valuation bound, and addition cannot lower it. Finally, $(u;u)_r$ has constant term one, proving (3).

The numerator divided difference is polynomial in its nodes and extends regularly when their numerical values coincide. The proof used distinct nodes over $\mathbb Q(u)$ and then this polynomial continuation; no Vandermonde denominator remains in the valuation argument. Division by $(u;u)_r$ preserves regularity at $u=0$. No claim of regularity of the separate scalar factor at every root of unity is needed or made: for instance, (5) with $j=1$ can have a pole at $u=1$.

The bound is sharp as a statement uniform over widths. For consecutive widths, direct divided-difference induction gives

$$
\mathcal F_{w,w-1,\ldots,w-j}(\xi,u)
=\frac{\xi^j(\xi;u)_{w-j}}{(u;u)_j},
\qquad w-j\geq1.
\tag{5}
$$

Whenever $j\leq r\leq w$, its $\xi^r$ coefficient has valuation exactly $\binom{r-j}2$.

## Scalar coefficient norm

The product-rule proof also bounds the coefficient norm at every $0\leq U<1$. Write $s=r-j\geq0$. Each evaluated factor satisfies

$$
\|u^w-u^a\|_U=U^w+U^a\leq(1+U)U^a,
\qquad w\geq r>a.
$$

After removal of the $h$ exact-root nodes, the product-rule terms are indexed by subsets of $s$ retained factor indices from $\{0,\ldots,r-1\}\setminus S$. Enlarging to all subsets of size $s$ and retaining their weights gives

$$
\sum_{\substack{A\subseteq\{0,\ldots,r-1\}\\|A|=s}}
U^{\sum_{a\in A}a}
=U^{\binom s2}{r\brack s}_U.
$$

Since $\|(u;u)_r^{-1}\|_U=(U;U)_r^{-1}$, Gaussian-binomial cancellation proves the uniform scalar bound

$$
\boxed{\qquad
\|[\xi^r]\mathcal F_{w_0,\ldots,w_j}\|_U
\leq
\frac{(1+U)^{r-j}U^{\binom{r-j}2}}
{(U;U)_{r-j}(U;U)_j},
\qquad r\geq j.
\qquad}
\tag{5a}
$$

As a coarser version, counting product-rule terms and using $1+U\leq2$ gives

$$
\|[\xi^r]\mathcal F_{w_0,\ldots,w_j}\|_U
\leq
\frac{\binom rj2^{r-j}U^{\binom{r-j}2}}{(U;U)_\infty}.
\tag{5b}
$$

Euler's $q$-binomial identity sums (5a). For every finite $\rho\geq0$,

$$
\boxed{\qquad
\|\mathcal F_{w_0,\ldots,w_j}\|_{\rho,U}
\leq
\frac{\rho^j}{(U;U)_j}
(-\rho(1+U);U)_\infty.
\qquad}
\tag{5c}
$$

This estimate is uniform over the selected widths. Unlike the earlier complete scalar estimate, it permits arbitrary finite fugacity radius. No claim at $U=1$ is made.

## Character contraction

Equation (12) of [the width reduction](ward-hall-width.md#character-truncation) gives the finite identity

$$
X_\mu(\xi;0,u)
=\sum_{j=0}^{\min(b,d-1)}
\sum_{\substack{d\geq w_0>\cdots>w_j\geq1\\w_0-w_j\leq b}}
\mathcal F_{w_0,\ldots,w_j}(\xi,u)
E^\mu_{w_0,\ldots,w_j}(u).
\tag{6}
$$

Every $E^\mu$ is a polynomial in $u$: it is the contraction of products of the polynomial Schur transition matrix $T_u$. Thus it has no negative valuation. Applying (3) term by term, with $j\leq b$, proves (1). If $r-b\leq1$, the displayed lower bound is zero and says only regularity.

Equivalently, for every $m\geq0$,

$$
[u^m\xi^r]X_\mu(\xi;0,u)=0
\quad\text{whenever}\quad
\binom{\max(r-b,0)}2>m.
\tag{7}
$$

In particular,

$$
\deg_\xi[u^m]X_\mu(\xi;0,u)
\leq
\min\!\left(d,\ b+\left\lfloor\frac{1+\sqrt{1+8m}}2\right\rfloor\right).
\tag{8}
$$

For $m=0$, this recovers the general origin degree bound $b+1$ from the width argument. The theorem alone does not improve that origin bound for two-row characters.

## Grand-fugacity truncation

Let $0\leq U<U_+<1$, put $\delta=U/U_+$, and fix $0\leq\rho<1$. If $A_r(u)=[\xi^r]X_\mu$, its coefficient norm satisfies

$$
\|A_r\|_U
\leq
\delta^{\binom{\max(r-b,0)}2}\|A_r\|_{U_+}.
\tag{9}
$$

Indeed, every nonzero monomial in $A_r$ has at least the exponent in (1), and $U^m=\delta^m U_+^m$. Thus, for every integer $R\geq0$,

$$
\boxed{\qquad
\sum_{r>b+R}\rho^r\|[\xi^r]X_\mu\|_U
\leq
\delta^{\binom{R+1}2}
\|X_\mu\|_{\rho,U_+}.
\qquad}
\tag{10}
$$

The same statement holds at $U=0$, with the convention $\delta^0=1$. For $b\geq1$, substituting [the complete fixed-tail bound](ward-hall-finite-tail.md#statement) gives

$$
\sum_{r>b+R}\rho^r\|[\xi^r]X_\mu\|_U
\leq
\delta^{\binom{R+1}2}
C(\rho,U_+)C_b\,p(d)\dim\mu.
\tag{11}
$$

This controls grand-fugacity truncation independently of the external degree. The existing factor $\log C_b=O(b^2\log(b+1))$ remains; quadratic decay in $R$ does not turn that factor into an exponential in $b$.

## Entire fixed-tail bound

The path count and character-multiplicity estimate in [the fixed-tail proof](ward-hall-finite-tail.md#completion-of-the-bound), before inserting its scalar prefactor, establish

$$
\sum_{j=0}^{\min(b,d-1)}
\sum_{\substack{d\geq w_0>\cdots>w_j\geq1\\w_0-w_j\leq b}}
\|E^\mu_{w_0,\ldots,w_j}\|_U
\leq C_b\,p(d)\dim\mu,
\qquad 0\leq U<1.
\tag{11a}
$$

Here $C_b$ is precisely the constant defined in that note for $b\geq1$. Set $C_0=1$; then (11a) also holds for $b=0$, since only the diagonal term remains and its total is $p(d)$.

For $j\leq b$ and finite $\rho\geq0$,

$$
\frac{\rho^j}{(U;U)_j}
\leq \frac{\max(1,\rho)^b}{(U;U)_b}.
$$

Combining (5c), (6), and (11a) therefore yields

$$
\boxed{\qquad
\|X_\mu(\xi;0,u)\|_{\rho,U}
\leq
C_b\,p(d)\dim\mu\,
\frac{\max(1,\rho)^b}{(U;U)_b}
(-\rho(1+U);U)_\infty,
\quad \rho<\infty,\quad U<1.
\qquad}
\tag{11b}
$$

Thus the dimension-normalized family at every fixed tail size is bounded on every compact grand-fugacity disc, uniformly in the external degree. This is an extension in fugacity radius of the fixed-tail theorem. Its tail constant still has $\log C_b=O(b^2\log(b+1))$ and does not establish a bound with one exponential base for all tails.

## Sharpness and square-root limit

The valuation in (1) is attained for every hook at its highest grand coefficient. If $\mu=(d-b,1^b)$, the highest-band identity gives

$$
\operatorname{ord}_{u=0}[\xi^d]X_{(d-b,1^b)}
=n(\mu')
=\binom{d-b}2.
\tag{12}
$$

Thus no universally larger lower bound is possible at $r=d$ using only $r$ and $b$.

The highest Hall coefficient supplies a direct obstruction to replacing $b$ in (1) by $\lfloor\sqrt b\rfloor$. For a two-row partition $\mu=(d-b,b)$,

$$
[\xi^d]X_\mu(\xi;0,u)
=(-1)^d\operatorname{fd}_{\mu'}(u),
$$

by [the highest-band identity](ward-hall-character-band.md#column-projector-contraction). The minimum fake degree is $n(\mu')$, so

$$
\operatorname{ord}_{u=0}[\xi^d]X_{(d-b,b)}
=\binom{d-b}2+\binom b2.
\tag{13}
$$

For $d=8$ and $b=4$, this order is $12$, whereas $\binom{d-\lfloor\sqrt b\rfloor}2=15$. More generally, at fixed $b$ and large $d$, a bound of the precise form $\binom{r-c(b)}2$ valid for all $r\leq d$ requires $c(b)\geq b$. A weaker quadratic bound with an additional $b$-dependent subtraction is not excluded by this argument.

The scalar estimate controls high grand coefficients after their vanishing order, but the remaining all-tail norm estimate still needs stronger control of the grouped transition polynomials in (6).
