# Joint Hall prefix count

Date: 2026-10-20. The upper-row history bound in [the shared-prefix note](ward-hall-prefix-budget.md) improves from $\exp(O(\delta^2))$ to $\exp(O(\delta\log(\delta+1)))$. Squared harmonic cut weights count the losses and gains jointly, with the mandatory losses above every Bernstein insertion supplying a useful cancellation in the generating-function bound. Consequently the fixed-tail character constant improves to $\exp(O(b\log(b+1)))$. This is a new derivation awaiting independent review; it still does not give a fixed-base exponential character bound in arbitrary tail size.

## Statement

Let $H_\delta=\sum_{r=1}^{\delta}r^{-1}$. Fix an initial partition of degree $d$, an endpoint intersection deficit $\delta\geq1$, and a retained path length $1\leq j\leq\delta$. Once the histories of rows strictly below $n=\delta+1$ have been fixed, the number of possible histories in the first $n$ rows is at most

$$
\boxed{
N_{\delta,j}^{\mathrm{upper}}
\leq16^\delta e^{2\delta H_\delta}(4e^2)^j.
}
\tag{1}
$$

The bound permits every endpoint and every admissible width sequence with these parameters. Since $j\leq\delta$, its logarithm is $2\delta\log\delta+O(\delta)$ as an upper estimate. The family in [the path-entropy lower note](ward-hall-path-entropy-lower.md) has $\delta^\delta$ retained histories and $\delta!$ histories with a fixed endpoint, so the order $\delta\log\delta$ cannot be reduced for raw history count.

## Transition array

For each transition $\alpha\to\beta$, choose one contributing Bernstein insertion row $\ell$. A deterministic choice, such as the smallest contributing row, gives an encoding of each Schur path; counting all possible choices only overcounts. The finite-defect identity gives $1\leq\ell\leq n$.

For rows above and below the insertion define

$$
a_i=\alpha_i-\beta_i-1\geq0\quad(i<\ell),
\qquad
b_i=\beta_i-\alpha_i\geq0\quad(i>\ell).
\tag{2}
$$

These inequalities follow directly from horizontal-strip interlacing and Bernstein straightening. If $Q_r=\sum_{i=1}^r(\alpha_i-\beta_i)$ is the transition's prefix loss, then

$$
Q_r=
\begin{cases}
r+\displaystyle\sum_{i\leq r}a_i,&r<\ell,\\[4pt]
\displaystyle\sum_{i>r}b_i,&r\geq\ell.
\end{cases}
\tag{3}
$$

The second formula uses equality of total degree. For a complete path, write $a_{t,i},b_{t,i},\ell_t$ for these data. The established monotonicity of cumulative prefix loss gives

$$
\sum_{t=1}^jQ_r(t)
=P_r(j)\leq\delta,
\qquad 1\leq r\leq\delta.
\tag{4}
$$

The lower-row histories fix every $b_{t,i}$ with $i>n$, because those rows only gain boxes. Given the initial shape, the insertion word $(\ell_1,\ldots,\ell_j)$, all upper arrays in (2), and the lower histories, every transition is determined: all rows except $\ell_t$ are fixed by (2), and equality of degree fixes the remaining row. Invalid partitions or arrays not arising from a horizontal strip may be counted without harming the upper bound.

## Harmonic weight

Set the cut weight to $w_r=2/r$, for $1\leq r\leq n-1=\delta$. The energy of the upper arrays is

$$
E=
\sum_{t=1}^j\left[
\sum_{i<\ell_t}a_{t,i}
\sum_{r=i}^{\ell_t-1}\frac2r
+\sum_{\ell_t<i\leq n}b_{t,i}
\sum_{r=\ell_t}^{i-1}\frac2r
\right].
\tag{5}
$$

The omitted lower-row gains also contribute nonnegative cut energy. Equations (3) and (4) consequently imply

$$
\boxed{
E\leq 2\delta H_\delta
-2\sum_{t=1}^j(\ell_t-1).
}
\tag{6}
$$

The subtracted term is the energy of the mandatory loss of one box from every row above each insertion: a transition at row $\ell$ has the baseline prefix loss $r$ on every cut $r<\ell$.

For a fixed insertion word, sum $e^{-E}$ over all nonnegative integer upper arrays. This unconstrained generating function factorizes over transitions and entries. The elementary inequality

$$
\sum_{r=i}^{\ell-1}\frac1r\geq\log\frac\ell i,
\qquad
\sum_{r=\ell}^{i-1}\frac1r\geq\log\frac i\ell
$$

gives the following bounds for one transition:

$$
\begin{aligned}
Z_a(\ell)
&\leq\prod_{i=1}^{\ell-1}
\left(1-\frac{i^2}{\ell^2}\right)^{-1}
=\frac{\ell^{2\ell-1}}{(2\ell-1)!},\\
Z_b(\ell)
&\leq\prod_{i=\ell+1}^{n}
\left(1-\frac{\ell^2}{i^2}\right)^{-1}
\leq\prod_{i=\ell+1}^{\infty}
\left(1-\frac{\ell^2}{i^2}\right)^{-1}
=\binom{2\ell}{\ell}.
\end{aligned}
\tag{7}
$$

The empty upper product at $\ell=1$ equals one, in agreement with the displayed formula. The infinite lower product is obtained by telescoping the finite product:

$$
\prod_{i=\ell+1}^{N}
\left(1-\frac{\ell^2}{i^2}\right)^{-1}
=\binom{2\ell}{\ell}
\frac{(N!)^2}{(N-\ell)!(N+\ell)!}
\longrightarrow\binom{2\ell}{\ell}.
$$

Multiplying the two factors in (7) yields

$$
Z_a(\ell)Z_b(\ell)
\leq\frac{2\ell^{2\ell}}{(\ell!)^2}
\leq2e^{2\ell},
\tag{8}
$$

where $\ell!\geq(\ell/e)^\ell$. Every valid upper array has weight at least the exponential of minus the right side of (6). Hence its count, for a fixed insertion word and fixed lower histories, is at most

$$
\begin{aligned}
\exp\left(2\delta H_\delta-2\sum_t(\ell_t-1)\right)
\prod_t Z_a(\ell_t)Z_b(\ell_t)
&\leq e^{2\delta H_\delta}(2e^2)^j.
\end{aligned}
\tag{9}
$$

The mandatory-loss subtraction removes the dependence on $\sum_t\ell_t$ from (9). Summing the possible insertion words requires a further shared-budget argument, rather than counting all $(\delta+1)^j$ words independently.

## Insertion-word sum

Retain the exact residual factor

$$
r_\ell
=2e^{-2(\ell-1)}\frac{\ell^{2\ell}}{(\ell!)^2}
\leq2e^2.
\tag{10}
$$

Before applying the last inequality in (9), the bound for a fixed insertion word is $e^{2\delta H_\delta}\prod_t r_{\ell_t}$. Every admissible insertion word satisfies

$$
r\,\#\{t:\ell_t>r\}\leq\delta.
$$

Indeed such a transition has prefix loss at least $r$ at cut $r$. Ordering the insertion rows decreasingly gives $\ell_{(i)}\leq1+\delta/i$, hence

$$
\prod_{t=1}^j\ell_t
\leq\binom{\delta+j}{j}\leq4^\delta.
\tag{11}
$$

Define a probability mass function on positive integers by $p_\ell=1/[\ell(\ell+1)]$. Since

$$
\frac{r_\ell}{p_\ell}
\leq2e^2\ell(\ell+1)
\leq4e^2\ell^2,
$$

equation (11) bounds the sum over all admissible insertion words by

$$
\begin{aligned}
\sum_{\mathrm{admissible}\ (\ell_1,\ldots,\ell_j)}
\prod_{t=1}^j r_{\ell_t}
&\leq(4e^2)^j16^\delta
\sum_{\ell_1,\ldots,\ell_j\geq1}
\prod_{t=1}^j p_{\ell_t}\\
&=(4e^2)^j16^\delta.
\end{aligned}
\tag{12}
$$

Multiplying by $e^{2\delta H_\delta}$ proves (1).

## Full path and character bound

The lower-row histories retain the earlier bound

$$
(\delta+1)(2\delta)^\delta d^\delta.
\tag{13}
$$

Combining (1) and (13), the full Schur path count is at most

$$
(\delta+1)(2\delta)^\delta d^\delta
16^\delta e^{2\delta H_\delta}(4e^2)^j.
\tag{14}
$$

For $\mu=(d-b,\tau)$, $|\tau|=b$, each retained path has $\delta\leq b$. The character multiplicity is at most $(b!)^2d^{b-\delta}$, and the product of complete transition coefficient norms is at most $4^\delta$, by [the shared-prefix note](ward-hall-prefix-budget.md). Summing (14) over $1\leq j\leq\delta\leq b$, over the initial shapes, and adding the diagonal contribution gives

$$
\begin{aligned}
\sum_{j,w}\|E^\mu_{w_0,\ldots,w_j}\|_U
\leq{}&p(d)\dim\mu\\
&+p(d)(b!)^2d^b
\sum_{\delta=1}^b
(\delta+1)(128\delta)^\delta e^{2\delta H_\delta}
\sum_{j=1}^{\delta}
(4e^2)^j.
\end{aligned}
\tag{15}
$$

Here $0\leq U\leq1$, since the transition norm bound is uniform on that range. For $b\geq1$, define the explicit overcount

$$
\boxed{
\widehat C_b
=1+2b(b+1)(b!)^2
(1024e^2b^2)^b e^{2bH_b},
\qquad \widehat C_0=1.
}
\tag{16}
$$

The inner geometric sum in (15) is at most $2(4e^2)^\delta$. Bounding each remaining factor by its value at $b$, summing the $b$ possible deficits, and using $d^b\leq(2b)^b\dim\mu$ bounds (15) by $\widehat C_b p(d)\dim\mu$. Its logarithm satisfies

$$
\log\widehat C_b
\leq6b\log b+O(b)
=O(b\log(b+1)).
\tag{17}
$$

The scalar entire-fugacity estimate in [the grand-valuation note](ward-hall-grand-valuation.md) therefore gives

$$
\boxed{
\|X_\mu\|_{\rho,U}
\leq\widehat C_b\,p(d)\dim\mu\,
\frac{\max(1,\rho)^b}{(U;U)_b}
(-\rho(1+U);U)_\infty,
\qquad 0\leq U<1,\quad0\leq\rho<\infty.
}
\tag{18}
$$

All constants in (16) are independent of degree and radii. The new count removes the quadratic entropy cost of independently recording all prefix histories. The remaining $b\log b$ expense includes genuine raw path entropy, but can still overestimate the signed, dimension-normalized character trace.
