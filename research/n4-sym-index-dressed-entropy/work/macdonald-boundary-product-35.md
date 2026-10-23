# Macdonald boundary product and pole multiplicity

Date: 2026-10-23. Batch 35. The complete Macdonald partition summand has an exact boundary-product form in which all numerator resonance zeros have already canceled. Its remaining nome exponents form one integer ray plus only \(O_a(N)\) repeated exponents, uniformly over every partition. This supplies the combinatorial input for a bound on the full complex normal disk, including all normal orders required by the scalar residue.

The [entry](../ENTRY.md) was read in full, and the [highest aggregate factorization](macdonald-antipodal-aggregate-factorization-34.md) inspected. No highest-order coefficient calculation is repeated. The identities below concern the complete original \(U(N)\) Macdonald index; the abelian normalization is handled afterward in the full-normal estimate. The deductions await independent review.

## Exact summand telescope

Keep the full-face identity

\[
I_N^U(t,u;p)=
\frac{(p;p)_\infty}{(t;t)_N(t^Np;p)_\infty}
\sum_{\ell(\lambda)\le N}u^{|\lambda|}
\prod_{i=1}^N
\frac{(t^{N-i+1};p)_{\lambda_i}}
{(t^{N-i}p;p)_{\lambda_i}}.
\tag{1}
\]

For \(\lambda_1\ge\cdots\ge\lambda_N\ge0\), reverse the rows:

\[
k_i=\lambda_{N-i+1},\qquad
0\le k_1\le\cdots\le k_N.
\]

Let \(W_{N,\lambda}(t;p)\) denote the complete summand factor in (1), including its scalar normalization but excluding \(u^{|\lambda|}\). Then

\[
\boxed{
W_{N,\lambda}(t;p)=
\frac{(p^{k_1+1};p)_\infty}
{(t^Np^{k_N};p)_\infty
\displaystyle\prod_{i=1}^{N-1}
(t^ip^{k_i};p)_{k_{i+1}-k_i+1}}.
}
\tag{2}
\]

For proof, adjacent original rows give

\[
\frac{(A;p)_{\lambda_i}}
{(Ap;p)_{\lambda_{i-1}}}
=
\frac{1-A}
{(Ap^{\lambda_i};p)_{\lambda_{i-1}-\lambda_i+1}}.
\]

The factors \(1-t,\ldots,1-t^{N-1}\) cancel the corresponding scalar normalization factors. The top-row identity

\[
\frac{(t^N;p)_{\lambda_1}}
{(1-t^N)(t^Np;p)_\infty}
=\frac1{(t^Np^{\lambda_1};p)_\infty}
\]

holds also at \(\lambda_1=0\). The bottom row gives
\((p;p)_\infty/(p;p)_{\lambda_N}=(p^{\lambda_N+1};p)_\infty\). These three cancellations prove (2) as a meromorphic identity before taking any normal limit.

Thus the formula retains the exact numerator–denominator cancellations that would be lost by bounding the original \(N\) row ratios separately.

## Integer interval representation

Fix the depth \(a\ge1\), and write

\[
t=-p^{-a}\chi,\qquad
\chi=(1-h)^{1/2}.
\tag{3}
\]

For \(i<N\), the denominator factors in (2) have the form

\[
1-(-1)^i\chi^i p^n,
\qquad
n\in J_i:=[k_i-ai,\ k_{i+1}-ai]\cap\mathbb Z.
\tag{4}
\]

The final denominator is indexed by

\[
J_N=[k_N-aN,\infty)\cap\mathbb Z.
\tag{5}
\]

Put \(r_i=k_i-ai\) and \(r_*=\min_i r_i\). One has \(r_*\ge-aN\), and the union of these integer intervals is exactly

\[
\bigcup_{i=1}^N J_i=[r_*,\infty)\cap\mathbb Z.
\tag{6}
\]

Consecutive intervals need not overlap. To prove (6), follow each finite interval upward from \(r_i\) to \(k_{i+1}-ai\), then make the downward jump of length \(a\) to \(r_{i+1}\). After visiting the global minimum, this walk eventually reaches the final ray and infinity. Since it has no upward jumps, it must visit every integer at or above the global minimum.

Let \(\mu(n)\) count the number of intervals containing the integer \(n\). Its excess multiplicity above one copy of the ray has the exact finite sum

\[
\begin{aligned}
E_\lambda
&:=\sum_{n\ge r_*}(\mu(n)-1)\\
&=\sum_{i=1}^{N-1}(k_{i+1}-k_i+1)
-(k_N-aN)+r_*\\
&=aN-k_1+N-1+r_*.
\end{aligned}
\tag{7}
\]

Since \(r_*\le r_1=k_1-a\),

\[
\boxed{0\le E_\lambda\le(a+1)(N-1).}
\tag{8}
\]

The bound is uniform in the size and shape of the partition. The denominator exponent multiset is therefore one ray, together with at most \((a+1)(N-1)\) extra integer occurrences.

## Pole count after the cancellation

At \(h=0\), the only denominator zero in (4) is \(n=0\) with even \(i\). Define

\[
r(\lambda)=
\#\left\{
i\le N:\ i\ {\rm even},\
k_i\le ai\le k_{i+1}
\right\},
\qquad k_{N+1}:=\infty.
\tag{9}
\]

For fixed \(0<p<1\), every other factor in (2) is nonzero, and the numerator is nonzero. Consequently each complete partition summand has **exactly** pole order \(r(\lambda)\), with

\[
0\le r(\lambda)\le m:=\lfloor N/2\rfloor.
\tag{10}
\]

The normalized factor

\[
B_\lambda(h;p)=h^{r(\lambda)}W_{N,\lambda}(-p^{-a}\chi;p)
\]

is holomorphic and nonzero at \(h=0\). With the deficit
\(\delta(\lambda)=m-r(\lambda)\), the entire cleared index has the exact expansion

\[
h^m I_N^U
=\sum_{\ell(\lambda)\le N}
u^{|\lambda|}h^{\delta(\lambda)}B_\lambda(h;p).
\tag{11}
\]

Thus its \(j\)-th normal coefficient is

\[
\boxed{
[h^j](h^m I_N^U)
=
\sum_{\delta(\lambda)\le j}
u^{|\lambda|}
[h^{j-\delta(\lambda)}]B_\lambda(h;p).
}
\tag{12}
\]

For each fixed rank, the uniform-on-row-length Pochhammer argument in the preceding aggregate note justifies (11)–(12) initially for \(|u|<1\). The full-normal coefficient estimate uses the stronger interval multiplicity bound (8).

In particular (12) includes all partitions needed at every residue order \(0\le j<m\); it does not retain only the maximal all-pair staircase. The separate [deficit-tail decomposition](macdonald-pole-deficit-tail-35.md) rewrites each jet as a finite sum over capped partitions with a regular free-row tail of rank at most \(2j+\varepsilon\), for \(N=2m+\varepsilon\). It also gives the sharp even-rank lower scalar degree and explains why the highest-order upper support band fails already at deficit one.

## Product-count consequence for the normal estimate

Invert a factor in (4) when \(n=-b<0\):

\[
\frac1{1-(-1)^i\chi^i p^{-b}}
=
\frac{-(-1)^i\chi^{-i}p^b}
{1-(-1)^i\chi^{-i}p^b}.
\tag{13}
\]

Every inverted nome monomial is a positive power of \(p\). Thus no adverse partition-dependent negative nome weight is introduced by the boundary telescope.

After reflecting the negative exponents, one copy of the ray in (6) contributes at most two copies of each positive integer. Equation (8) contributes at most \((a+1)(N-1)\) additional factors. Also the total number of factors with \(n\le0\) is at most

\[
aN+1+(a+1)(N-1)=O_a(N).
\tag{14}
\]

Their total exponent of \(\chi^{-1}\) from (13) is \(O_a(N^2)\). The zero-exponent even factors become
\(h/(1-\chi^i)\) after clearing their pole; the zero-exponent odd factors are \(1/(1+\chi^i)\).

For example, at a positive nome radius \(\rho=e^{-\beta}\), and on a sufficiently small circle \(|h|\le c\beta/N\), every nonzero-exponent geometric expansion is bounded by the corresponding factor with radius \(e^{-\beta/2}\). The nonzero-exponent denominator therefore costs no more than

\[
\prod_{n\ge1}(1-e^{-\beta n/2})^{-2}
(1-e^{-\beta/2})^{-(a+1)(N-1)},
\tag{15}
\]

apart from factors exponential in \(O_a(N)\). The numerator in (2) costs at most
\(\prod_{n\ge1}(1+e^{-\beta n})\), independently of \(k_1\). The inverted \(\chi\)-monomials cost \(\exp[O_a(N^2|h|)]\). Hence the combinatorial product loss has logarithm

\[
O_a\!\left(\beta^{-1}+N\log(1/\beta)+N+N^2|h|\right).
\tag{16}
\]

This explains why a separate absolute bound on each original row would be too expensive: it would charge a full infinite product \(N\) times. Formula (2) instead leaves at most two baseline copies and a linear number of repeated factors.

With the adapted flavor \(u=vp^a\), the remaining partition weight is \((vp^a)^{|\lambda|}\). Summing its absolute value at \(|v|=|p|=e^{-\beta}\) adds only the partition product
\(\prod_{j\ge1}(1-e^{-(a+1)\beta j})^{-1}\), again with logarithm \(O_a(\beta^{-1})\). The choice \(\beta=1/N\), \(|h|\asymp N^{-2}\), is therefore compatible with subquadratic complete normal cost. The full analytic coefficient and scalar-residue conclusion, including \(SU(N)\), is recorded in [the complete principal-part theorem](macdonald-complete-antipodal-principal-part-35.md).

The exact decomposition (12) and the multiplicity estimate (8) concern only the full Macdonald face. A positive second nome introduces insertion operators before this row telescope; their additional denominators must be retained rather than absorbed into (2) without proof.
