# Shared prefix budget for the Hall path

Date: 2026-10-20. The Hall fixed-tail character estimate improves from a constant with logarithm $O(b^2\log(b+1))$ to one with logarithm $O(b^2)$. The improvement uses the monotonicity of prefix losses and a shared budget for every Bernstein insertion row in a retained path. In particular, the transition coefficients together cost at most $4^b$, rather than $(b+1)^b$. The argument still takes absolute values of paths and does not prove the required exponential cost in arbitrary tail size. This is a new derivation awaiting independent review.

## Statement

Let $\mu=(d-b,\tau)$, $|\tau|=b$, and retain $X_\mu(\xi;0,u)$ and its joint coefficient norm. Define $\widetilde C_0=1$ and, for $b\geq1$,

$$
\widetilde C_b
=1+b(b+1)(b!)^2(8b^2)^b4^{b(b+1)}.
\tag{1}
$$

Then the entire fixed-tail theorem of [the grand-valuation note](ward-hall-grand-valuation.md#entire-fixed-tail-bound) improves to

$$
\boxed{
\|X_\mu\|_{\rho,U}
\leq\widetilde C_b\,p(d)\dim\mu\,
\frac{\max(1,\rho)^b}{(U;U)_b}
(-\rho(1+U);U)_\infty,
\qquad 0\leq U<1,\quad0\leq\rho<\infty.
}
\tag{2}
$$

Its tail cost satisfies

$$
\log\widetilde C_b=(\log4)b^2+O(b\log(b+1)).
\tag{3}
$$

All constants in (1) are independent of the parameter radii and external degree. The scalar prefactor in (2) is unchanged.

## Prefix monotonicity

Consider a Schur path

$$
\lambda^{(0)}\longrightarrow\lambda^{(1)}\longrightarrow\cdots\longrightarrow\lambda^{(j)}
$$

in the strictly width-decreasing operator $T_u$ of [the width reduction](ward-hall-width.md). Suppose its endpoint contraction against $\mathsf K_\mu$ is nonzero, and put

$$
\delta=d-|\lambda^{(0)}\cap\lambda^{(j)}|\leq b.
$$

Every nonzero Bernstein transition is dominance decreasing. Its coordinate losses occur before its gains, as proved in [the fixed-tail note](ward-hall-finite-tail.md#prefix-defect). Therefore the cumulative prefix loss

$$
P_r(t)=\sum_{i=1}^r(\lambda_i^{(0)}-\lambda_i^{(t)})
$$

is nondecreasing in $t$, and

$$
0\leq P_r(t)\leq P_r(j)\leq\delta.
\tag{4}
$$

The first-row loss is strictly increasing along the path, so $j\leq\delta$. Every individual step has intersection deficit at most $\delta$, since its nonnegative prefix losses are bounded by the final prefix losses. The finite-defect formula consequently restricts every Bernstein insertion row to at most $\delta+1$. Rows strictly below $\delta+1$ are nondecreasing throughout the path.

The dependence on $\delta$, rather than the larger character tail $b$, will be retained until the last summation.

## Shared insertion-row cost

For a fixed Schur path, let $L_t$ be the largest Bernstein insertion row that contributes to its $t$th transition. This largest row is defined independently at each step. Inverse straightening gives at most one inserted integer and one horizontal-strip remainder for each insertion row. Hence

$$
\|[s_{\lambda^{(t)}}]T_us_{\lambda^{(t-1)}}\|_U\leq L_t,
\qquad 0\leq U\leq1.
\tag{5}
$$

If an insertion row is larger than $r$, straightening subtracts one from each of the first $r$ rows in addition to any horizontal-strip removal. That step's prefix loss at $r$ is therefore at least $r$. Apply this to the maximal allowed insertion row at every step. The actual Schur endpoint and its prefix loss do not depend on which Bernstein contribution realizes the transition, so (4) gives the simultaneous constraints

$$
\boxed{r\,\#\{t:L_t>r\}\leq\delta\qquad(r\geq1).}
\tag{6}
$$

Order these maxima decreasingly as $L_{(1)}\geq\cdots\geq L_{(j)}$. Substituting $r=L_{(i)}-1$ in (6), whenever it is positive, yields $i(L_{(i)}-1)\leq\delta$. Consequently

$$
\boxed{
\prod_{t=1}^j
\|[s_{\lambda^{(t)}}]T_us_{\lambda^{(t-1)}}\|_U
\leq\prod_{i=1}^j\left(1+\frac\delta i\right)
=\binom{\delta+j}{j}\leq4^\delta.
}
\tag{7}
$$

Thus every transition cannot independently pay its largest possible insertion-row cost. This estimate includes all Bernstein contributions to each complete transition polynomial, before multiplying those polynomials along the path.

## Path encoding

Fix an initial partition, $\delta\geq1$, and $1\leq j\leq\delta$. Encode the histories of the first $\delta+1$ rows through their cumulative prefix losses. The first prefix is a strictly increasing $j$-tuple in $\{1,\ldots,\delta\}$, with at most $\binom\delta j$ choices. Each of the other $\delta$ prefixes is a weakly increasing $j$-tuple in $\{0,\ldots,\delta\}$, with at most $\binom{\delta+j}{j}$ choices. These prefix histories determine every top-row coordinate by subtraction of adjacent prefixes. Therefore the number of possible upper histories is at most

$$
\binom\delta j\binom{\delta+j}{j}^{\delta}.
\tag{8}
$$

This is an overcount: invalid partitions and incompatible Bernstein transitions can remain in the encoding.

The rows below $\delta+1$ only gain boxes. Their total gain $L$ is at most the endpoint deficit $\delta$. As in the earlier fixed-tail proof, encode these additions one box at a time in a fixed admissible order within each stage. There are at most $d+1\leq2d$ choices for an addable cell and at most $j$ choices for its stage. Summing $0\leq L\leq\delta$ bounds the lower histories by

$$
\sum_{L=0}^{\delta}(2jd)^L
\leq(\delta+1)(2\delta)^\delta d^\delta.
\tag{9}
$$

Together, (8) and (9) encode every retained Schur path. Multiplying by (7) bounds its complete transition weight, including all Bernstein alternatives.

## Character assembly

The restriction argument in [the fixed-tail theorem](ward-hall-finite-tail.md#character-multiplicity) gives

$$
g_{\mu,\lambda^{(0)},\lambda^{(j)}}
\leq(b!)^2d^{b-\delta}.
\tag{10}
$$

This is the same character bound as before. It combines with the $d^\delta$ in (9) to give $d^b$, independently of endpoint deficit. Let $E^\mu_{w_0,\ldots,w_j}$ be the grouped transition polynomial in the width expansion. The diagonal contribution $j=0$ has total at most $p(d)\dim\mu$. For every positive path length, sum (7)--(10) and then the $p(d)$ initial shapes. This proves

$$
\begin{aligned}
\sum_{j,w}\|E^\mu_{w_0,\ldots,w_j}\|_U
\leq{}&p(d)\dim\mu\\
&+p(d)(b!)^2d^b
\sum_{\delta=1}^{b}(\delta+1)(2\delta)^\delta
\sum_{j=1}^{\delta}
\binom\delta j\binom{\delta+j}{j}^{\delta+1}.
\end{aligned}
\tag{11}
$$

The sums here run only over the admissible width sequences; the path overcount has already summed them. Using $\binom{\delta+j}{j}\leq4^\delta$ and $\sum_j\binom\delta j\leq2^\delta$, the last two sums are at most

$$
b(b+1)(4b)^b4^{b(b+1)}.
$$

Finally the hook dimension comparison gives $d^b\leq(2b)^b\dim\mu$. Thus (11) is bounded by $\widetilde C_b p(d)\dim\mu$. The scalar divided-difference bound from the grand-valuation note now proves (2).

## Remaining expense

The insertion-row cost is now exponential in the endpoint deficit. The remaining quadratic expense comes from independently encoding $\delta$ monotone prefix histories of length up to $\delta$ in (8). These histories are coupled by the Bernstein transition and the partition inequalities, but (8) does not exploit that coupling. Character multiplicity and the lower-row encoding contribute only $O(b\log(b+1))$ to the logarithmic constant.

The result isolates the remaining source of the quadratic path majorant. It does not prove that the true grouped transition polynomial has quadratic growth or that an exponential bound is impossible. Signed recombination, or a joint encoding of the coupled prefixes with the dimension normalization retained, could improve it further.
