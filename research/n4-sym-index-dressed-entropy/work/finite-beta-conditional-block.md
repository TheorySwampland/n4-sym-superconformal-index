# Uniform five-length block weight at the balanced root

Date: 2026-10-20. The exact scalar falling-factorial expansion can be grouped into five-length blocks. On the balanced approach, the complete scalar prefactor of every block, including blocks whose length is proportional to $N$, has a uniform relative asymptotic with an explicit phase and a positive finite damping factor. Its magnitude has zero $N^2$ rate uniformly over all blocks. This supplies a controlled resummation of the scalar regulator weights; it does not estimate the source-dependent block functions or prevent cancellation of the block sum.

The result concerns the scalar conditional function. The source functions below remain evaluated at the actual positive regulator. Replacing them by their root values is not part of the argument. The new derivation has not received independent review.

The uniform partial-product theorem in [balanced-root-factorial.md](balanced-root-factorial.md) extends the scalar weight estimate to every residue class of $N$ and arbitrary length deficits. The complete-block formula below is its fifth-root, $5\mid N$ specialization; the exact source grouping and cancellation limitation are retained here.

## Exact block expansion

Use the positive falling-factorial expansion from [finite-beta-conditional-jet.md](finite-beta-conditional-jet.md):

$$
F_N(w;q)=1+\sum_{\ell=1}^N P_{N,\ell}(q)c_\ell(w;q),
\qquad
P_{N,\ell}(q)=\prod_{u=N-\ell+1}^{N}\frac{1-q^u}{1-q}.
\tag{1}
$$

Here $F_N=(q;q)_N\mathcal H_N^0$, and every $c_\ell$ is the entire field function defined in that note. Set

$$
N=5K,\qquad
q=q_N=\zeta e^{-\delta_N},\qquad
\zeta=e^{2\pi i/5},\qquad
\delta_N=\frac\beta{N^2},\qquad
\beta=\frac\pi{\sqrt{15}}.
\tag{2}
$$

Group the lengths $5j-4,\ldots,5j$ for $1\le j\le K$. Put $M_j=N-5j+5$ and define

$$
R_{N,j,s}(q)
:=\frac{P_{N,5j-5+s}(q)}{P_{N,5j}(q)}
=\frac{(1-q)^{5-s}}
{\displaystyle\prod_{a=s}^{4}(1-q^{M_j-a})},
\qquad 1\le s\le5.
\tag{3}
$$

An empty product is one. None of the denominator indices in (3) is divisible by five, so these ratios remain uniformly regular at the root. The exact source block is

$$
\mathscr C_{N,j}(w)
:=\sum_{s=1}^5
R_{N,j,s}(q_N)c_{5j-5+s}(w;q_N).
\tag{4}
$$

Then

$$
\boxed{
F_N(w;q_N)=1+\sum_{j=1}^K
P_{N,5j}(q_N)\mathscr C_{N,j}(w).}
\tag{5}
$$

This is a finite exact identity. It retains the regulator inside every entire source coefficient, including its complex phase.

The elementary ratios themselves have the uniform limit

$$
R_{N,j,s}(q_N)
=r_s\,[1+O(N^{-1})],\qquad
r_s:=\frac{(1-\zeta)^{5-s}}
{\displaystyle\prod_{a=s}^{4}(1-\zeta^{-a})},
\tag{6}
$$

uniformly over $j,s$. Indeed, each $q_N^{M_j-a}$ differs from $\zeta^{-a}$ by $O(\delta_NN)=O(N^{-1})$, and the finitely many limiting denominators are nonzero. Formula (6) is a relative estimate for each ratio, not for the possibly cancelling sum (4).

## Uniform complete-block asymptotic

Let

$$
\rho_j:=\frac{5j}{N}\in[0,1],\qquad
R:=|1-\zeta|=2\sin\frac\pi5,
$$
$$
A_{N,j}:=
\left(\frac{25\beta}{N^2}\right)^j
\frac{K!}{(K-j)!}\,R^{-5j}
\exp\!\left[-\frac\beta4\rho_j(2-\rho_j)\right],
\qquad A_{N,0}=1.
\tag{7}
$$

Every $A_{N,j}$ is positive. The complete-block weight has the uniform asymptotic

$$
\boxed{
P_{N,5j}(q_N)
=(-i)^jA_{N,j}\,[1+O(N^{-1})],
\qquad0\le j\le K.}
\tag{8}
$$

The implied constant depends only on the fixed benchmark. In particular, the estimate does not require $j$ fixed or $j=o(N)$.

To prove it, first group each five consecutive numerator factors. For a positive multiple $M$ of five, with $5\le M\le N$, put

$$
B_M(\delta)
:=\prod_{a=0}^4
\left(1-\zeta^{-a}e^{-\delta(M-a)}\right).
\tag{9}
$$

The resonant factor has the uniform expansion

$$
\log\frac{1-e^{-\delta M}}{\delta M}
=-\frac{\delta M}{2}+O(\delta^2M^2).
\tag{10}
$$

For each $a\in\{1,2,3,4\}$, expand the quotient by its nonzero root value:

$$
\log\frac{1-\zeta^{-a}e^{-\delta(M-a)}}{1-\zeta^{-a}}
=\delta(M-a)\frac{\zeta^{-a}}{1-\zeta^{-a}}
+O(\delta^2M^2).
\tag{11}
$$

All logarithms in (10)--(11) are of quantities close to one. There is no branch choice for the large product's phase. The identities

$$
\prod_{a=1}^4(1-\zeta^{-a})=5,
\qquad
\sum_{a=1}^4\frac{\zeta^{-a}}{1-\zeta^{-a}}=-2
\tag{12}
$$

give

$$
\log\frac{B_M(\delta)}{5\delta M}
=-\frac52\delta M+O(\delta)+O(\delta^2M^2),
\tag{13}
$$

with a complex error bounded absolutely as stated. The term $O(\delta)$ includes the finite sum weighted by $a$ and may have an imaginary part.

Multiply (13) over $M=N,N-5,\ldots,N-5j+5$. Uniformly for $j\le N/5$,

$$
\sum_{r=0}^{j-1}(N-5r)
=jN-\frac52j(j-1),
\qquad
j\delta_N+\delta_N^2jN^2=O(N^{-1}).
\tag{14}
$$

The denominator contributes only a further $O(j\delta_N)=O(N^{-1})$ to the logarithmic error when $(1-q_N)^{5j}$ is replaced by $(1-\zeta)^{5j}$. Hence

$$
P_{N,5j}(q_N)
=\frac{(25\delta_N)^j(K)_{\underline j}}{(1-\zeta)^{5j}}
\exp\!\left[
-\frac52\delta_N
\left(jN-\frac52j(j-1)\right)+O(N^{-1})
\right].
\tag{15}
$$

Since $j/N=\rho_j/5$, the real term in the exponent equals $-\beta\rho_j(2-\rho_j)/4+O(N^{-1})$. Finally,

$$
(1-\zeta)^5=iR^5,
\tag{16}
$$

so (15) gives the phase $(-i)^j$ and proves (8).

## Subquadratic cost and phase

The scalar weights are uniformly subquadratic even for macroscopic blocks. More precisely, for a constant $C$ and all sufficiently large $N$,

$$
\boxed{
\exp\!\left[-\frac N5\log N-CN\right]
\le A_{N,j}\le1,
\qquad0\le j\le K.}
\tag{17}
$$

For the upper bound, successive weights have ratio at most $C'/N$, because the ratio of falling factorials is $K-j$ and the change in the damping exponent is $O(N^{-1})$. The sequence is therefore decreasing for sufficiently large $N$. Its last value has

$$
\log A_{N,K}
=K\log\frac{25\beta}{N^2R^5}+\log K!-\frac\beta4
=-\frac N5\log N+O(N),
\tag{18}
$$

by Stirling's formula. This proves (17). Consequently

$$
\sup_{0\le j\le K}
\left|\frac1{N^2}\log A_{N,j}\right|\longrightarrow0.
\tag{19}
$$

The factor $\exp[-\beta\rho(2-\rho)/4]$ survives in a relative asymptotic and is relevant to amplitudes. It contributes no $N^2$ action. The phase $(-i)^j$ is also explicit, but the source block in (4) can carry a phase varying on the $N^2$ scale when $w\asymp N^2$.

Define the approximation that changes only the scalar weights,

$$
\widetilde F_N(w)
:=1+\sum_{j=1}^K(-i)^jA_{N,j}\mathscr C_{N,j}(w).
\tag{20}
$$

Equation (8) gives the controlled absolute error

$$
\boxed{
|F_N(w;q_N)-\widetilde F_N(w)|
\le\frac CN\sum_{j=1}^KA_{N,j}|\mathscr C_{N,j}(w)|,}
\tag{21}
$$

uniformly for every complex $w$. This is a relative estimate in the weighted sum of block magnitudes. It is not a relative estimate for the signed total. If the total cancels exponentially, the right side need not be small compared with that total.

## What is left in the source block

The root order of a length-$\ell$ term is at least $\lceil\ell/5\rceil$. The grouping in (5) therefore keeps together all lengths that first appear at a common root order, while summing their entire regulator dependence. Unlike a finite Taylor truncation, it keeps all $K=N/5$ possible root orders.

The estimates (8) and (17) show that a proportional root order is not suppressed at the $N^2$ scale by its scalar regulator weight. Thus a pressure-producing source block of length proportional to $N$ is compatible with the balanced regulator. A fixed-order expansion cannot capture such a block.

For an upper estimate, (5), (17), and the $O(N)$ block count imply

$$
\frac1{N^2}\log(1+|F_N(w_N;q_N)|)
\le
\max_{1\le j\le K}
\frac1{N^2}\log(1+|\mathscr C_{N,j}(w_N)|)+o(1).
\tag{22}
$$

There is no converse without a noncancellation estimate. In particular, (8) does not justify replacing $c_\ell(w;q_N)$ by $c_\ell(w;\zeta)$, replacing a block by its largest-length term, or selecting a maximizing block from the complex sum. Those operations require a uniform source estimate at $\ell\asymp N$ and $w\asymp N^2$.

The remaining macroscopic problem is now explicit: determine the actual entire source blocks at the physical field, including their phase, and sum them with the controlled weights in (8). The physical higher-mode average is separate and has not been included in this scalar resummation.
