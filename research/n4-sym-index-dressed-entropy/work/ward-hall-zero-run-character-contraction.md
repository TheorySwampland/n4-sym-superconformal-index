# Character contraction of a zero-valuation Hall run

Date: 2026-10-20. A Hall path all of whose transitions have least Hall valuation zero is a deterministic Bernstein run, with no restriction on its loss depth. Its complete character contraction has tail base one on every strict grand-fugacity disk. The ordinary representation dimension also has an exact product transport along the run. These deductions await review. They do not control paths containing a positive-valuation transition.

## Partial permutation

Let $B_0$ be the ordinary zero-mode Bernstein operator on the degree-$d$ Schur space. The Maya description in [the zero-run note](ward-hall-fermionic-zero-run.md) shows that $B_0$ sends a Schur vector either to zero or to one signed Schur vector, and that every nonzero target has a unique predecessor. Consequently its entrywise absolute value

$$
P_0=|B_0|
$$

is a partial permutation matrix. Every power $P_0^j$ has Hall operator norm at most one. Its nonzero entries are exactly the length-$j$ paths whose least transition valuations are all zero.

For $\mu\vdash d$, let $\mathsf K_\mu$ be Kronecker multiplication by $s_\mu$. In the normalized power-sum basis its eigenvalues are the irreducible character values $\chi^\mu(\nu)$, so

$$
\|\mathsf K_\mu\|_{\mathrm{op}}
\leq f^\mu,
\qquad
\operatorname{Tr}(\mathsf K_\mu P_0^j)
=\sum_{\alpha,\beta\vdash d}
g_{\mu,\alpha,\beta}(P_0^j)_{\beta,\alpha}
\leq p(d)f^\mu.
\tag{1}
$$

The trace is nonnegative because both displayed matrices have nonnegative Schur entries. The inequality follows from $|\operatorname{Tr}A|\leq p(d)\|A\|_{\mathrm{op}}$. It is a contraction after the character is inserted, not an estimate of source skew-tableau dimensions.

## Complete zero-run weight

Suppose the initial partition has Frobenius coordinates

$$
\alpha=(a_1,\ldots,a_q\mid b_1,\ldots,b_q).
$$

A nonzero length-$j$ run requires $j\leq a_q$ and has endpoint

$$
\beta=(a_1-j,\ldots,a_q-j\mid b_1+j,\ldots,b_q+j).
\tag{2}
$$

The exact product of its complete off-diagonal transition coefficients is

$$
(-1)^{qj}\prod_{t=0}^{j-1}(1-u^{a_q-t}).
\tag{3}
$$

Its Hall coefficient norm is therefore at most

$$
A(U):=(-U;U)_\infty,
\qquad 0\leq U<1,
\tag{4}
$$

because the positive exponents in (3) are distinct. This estimate retains the two Bernstein monomials in each transition before taking the norm.

For $\mu=(d-b,\tau)$, Kronecker support forces the endpoint intersection deficit to be at most $b$. The deficit of (2) is $qj$, hence any retained nonempty run satisfies $qj\leq b$. Combining (1) and (4), the contracted transition mass weighted by $z^j$ is bounded by

$$
A(U)p(d)f^\mu\sum_{j=0}^b z^j
\leq A(U)(1+z)^b p(d)f^\mu.
\tag{5}
$$

The diagonal path is included; replacing its coefficient norm one by $A(U)$ only enlarges the bound.

## Complete grand-fugacity bound

Let $X_\mu^{(0)}$ denote the part of the complete width expansion that retains the diagonal and all paths whose least transition valuations are zero. This is a specified part of the full Ward trace. The [scalar divided-difference estimate](ward-hall-grand-valuation.md#scalar-divided-difference) is

$$
\|\mathcal F_{w_0,\ldots,w_j}\|_{\rho,U}
\leq
\frac{\rho^j}{(U;U)_j}
(-\rho(1+U);U)_\infty.
\tag{6}
$$

For $0\leq\rho<1$, apply (1), (4), and (6), enlarge the finite run-length sum, and use the ordinary $q$-binomial identity. This gives

$$
\boxed{
\|X_\mu^{(0)}\|_{\rho,U}
\leq
\frac{(-U;U)_\infty
(-\rho(1+U);U)_\infty}
{(\rho;U)_\infty}
\,p(d)f^\mu.
}
\tag{7}
$$

Indeed, $\sum_{j\geq0}\rho^j/(U;U)_j=1/(\rho;U)_\infty$. Thus this sector has tail base one for every strict Hall and grand radius, with no bound on $q$.

For arbitrary finite $\rho\geq0$, the simpler denominator estimate $(U;U)_j\geq(U;U)_\infty$ and (5) instead give

$$
\|X_\mu^{(0)}\|_{\rho,U}
\leq
\frac{(-U;U)_\infty
(-\rho(1+U);U)_\infty}
{(U;U)_\infty}
(1+\rho)^b p(d)f^\mu.
\tag{8}
$$

## Exact dimension transport

The Frobenius form of the hook-length formula is

$$
f^\alpha
=d!\,
\frac{
\prod_{i<k}(a_i-a_k)(b_i-b_k)}
{\prod_i a_i!b_i!\,
\prod_{i,k}(a_i+b_k+1)}.
\tag{9}
$$

Under the shift in (2), both Vandermonde factors and every sum $a_i+b_k+1$ stay fixed. Therefore

$$
\boxed{
\frac{f^\beta}{f^\alpha}
=\prod_{i=1}^q
\frac{a_i(a_i-1)\cdots(a_i-j+1)}
{(b_i+1)(b_i+2)\cdots(b_i+j)}.
}
\tag{10}
$$

In particular, one zero step has ratio $\prod_i a_i/(b_i+1)$. The product (10) telescopes exactly if representation dimensions are used as weights across consecutive zero steps. It need not be bounded independently of the shape.

The partial-permutation estimate (1) handles a whole zero run without estimating (10). In a mixed path, a positive-valuation transition separates different deterministic runs and changes their Frobenius data. No bound on the resulting normalized mixed transition, and no cancellation of its strip branching, follows from (7) or (10). That is the remaining issue.
