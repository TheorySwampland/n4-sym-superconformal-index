# Macdonald pole deficit and finite-base tail reduction

Date: 2026-10-23. Batch 35. Every normal jet of the pole-cleared Macdonald index admits an exact finite sum over capped partitions, with a regular free-row tail of rank at most twice the jet order. At even rank, the highest jet has no free row. The first lower jet already admits unbounded first-row length, so the finite scalar-support argument for the highest pole cannot simply be repeated.

For even rank, the minimum scalar degree entering jet \(j\) is nevertheless explicit and sharp:
\(2a[m(m-1)-j(j+1)]\) at \(N=2m\). These are exact statements about the original partition trace. The coefficient norm of the complete macroscopic jet is proved separately using [the boundary product](macdonald-boundary-product-35.md), with the full analytic estimate and scalar-residue conclusion recorded in [the complete principal-part theorem](macdonald-complete-antipodal-principal-part-35.md). The new deductions await independent review.

The [entry](../ENTRY.md) was read in full. The starting trace, normal coordinate, and legitimate fixed-rank extraction are in [the complete Macdonald antipodal aggregate](macdonald-antipodal-aggregate-factorization-34.md). This note concerns only the \(q=0\) face.

## Exact deficit

Write

\[
N=2m+\varepsilon,\qquad \varepsilon\in\{0,1\},
\qquad t=-p^{-a}(1-h)^{1/2},
\qquad a\ge1,\quad0<p<1.
\]

The actual \(U(N)\) trace is

\[
I_N^U=H_N(t;p)\sum_{\ell(\lambda)\le N}u^{|\lambda|}
R_{N,\lambda}(t;p),
\tag{1}
\]

with

\[
H_N=\frac{(p;p)_\infty}{(t;t)_N(t^Np;p)_\infty},
\qquad
R_{N,\lambda}=\prod_{i=1}^N
\frac{(t^{N-i+1};p)_{\lambda_i}}
{(t^{N-i}p;p)_{\lambda_i}}.
\tag{2}
\]

Let \(D(\lambda)\) count the rows satisfying

\[
N-i>0\text{ is even},
\qquad \lambda_i\ge a(N-i),
\tag{3}
\]

and let \(Z(\lambda)\) count the rows satisfying

\[
N-i+1\text{ is even},
\qquad \lambda_i\ge a(N-i+1)+1.
\tag{4}
\]

Each counted denominator or numerator has exactly one simple zero in \(h\). The prefactor \(H_N\) has pole order \(1-\varepsilon\), and there are \(m-1+\varepsilon\) possible rows in (3). Define

\[
\boxed{
\delta(\lambda)=m-1+\varepsilon-D(\lambda)+Z(\lambda)\ge0.
}
\tag{5}
\]

Then

\[
h^m H_NR_{N,\lambda}
=h^{\delta(\lambda)}B_{N,\lambda}(h;p),
\qquad B_{N,\lambda}(0;p)\ne0,
\tag{6}
\]

where \(B_{N,\lambda}\) is analytic at zero. In particular, jet \(j\) of \(J_N=h^mI_N^U\) receives only partitions with \(\delta(\lambda)\le j\).

At even rank, pair \(r\) has lower threshold \(L_r=2a(m-r)\) and upper threshold \(U_r=L_r+2a\). Formula (5) is equivalently

\[
\delta(\lambda)=
\sum_{r=1}^{m-1}{\bf1}_{\{\lambda_{2r}<L_r\}}
+
\sum_{r=1}^{m}{\bf1}_{\{\lambda_{2r-1}>U_r\}}.
\tag{7}
\]

Thus at most \(j\) pairs can violate one of the two bounds when \(\delta\le j\). Every other pair lies in its width-\(2a\) staircase interval. Between two such good pairs, a run of \(\ell\) exceptional pairs is confined by the neighboring partition inequalities to an interval of width at most \(2a(\ell+2)\). The only possible unbounded part is at the top.

## Capping preserves every resonance indicator

Set

\[
M=aN+1,\qquad
\sigma_i=\min(\lambda_i,M),
\qquad
R(\sigma)=\#\{i:\sigma_i=M\}.
\tag{8}
\]

Every threshold in (3) is less than \(M\), and every threshold in (4) is at most \(M\). Therefore

\[
D(\sigma)=D(\lambda),\qquad
Z(\sigma)=Z(\lambda),\qquad
\delta(\sigma)=\delta(\lambda).
\tag{9}
\]

The capped partition \(\sigma\) lies in the finite rectangle \(M^N\). There is a unique partition \(\kappa\) with length at most \(R=R(\sigma)\) such that

\[
\lambda_i=
\begin{cases}
M+\kappa_i,&i\le R,\\
\sigma_i,&i>R.
\end{cases}
\tag{10}
\]

Zeros in \(\kappa\) are allowed. The saturated entries of \(\sigma\) fix the base \(M\), and the remaining entries are strictly below \(M\), so (10) is a bijection.

All numerator thresholds in the saturated prefix are crossed. At even rank this prefix contains \(\lceil R/2\rceil\) numerator rows; at odd rank it contains \(\lfloor R/2\rfloor\). Equation (5) consequently implies

\[
\boxed{
\delta(\sigma)\le j
\quad\Longrightarrow\quad
R(\sigma)\le2j+\varepsilon.
}
\tag{11}
\]

The number of all possible capped bases is only

\[
\#\{\sigma\subseteq M^N\}
=\binom{M+N}{N}
=\exp[O_a(N)].
\tag{12}
\]

The additional restriction \(\delta(\sigma)\le j\) can only reduce this number.

## Exact finite-base tail formula

Define the regular tail partition series

\[
\mathcal T_{N,R}(u,h;p)=
\sum_{\ell(\kappa)\le R}u^{|\kappa|}
\prod_{i=1}^R
\frac{(t^{N-i+1}p^M;p)_{\kappa_i}}
{(t^{N-i}p^{M+1};p)_{\kappa_i}},
\qquad \mathcal T_{N,0}=1.
\tag{13}
\]

Pochhammer splitting at row length \(M\) gives the exact identity

\[
R_{N,\lambda}
=
R_{N,\sigma}
\prod_{i=1}^{R(\sigma)}
\frac{(t^{N-i+1}p^M;p)_{\kappa_i}}
{(t^{N-i}p^{M+1};p)_{\kappa_i}}.
\tag{14}
\]

Consequently the complete trace reorganizes as

\[
\boxed{
J_N(h)=
\sum_{\sigma\subseteq M^N}
u^{|\sigma|}
h^{\delta(\sigma)}
B_{N,\sigma}(h;p)\,
\mathcal T_{N,R(\sigma)}(u,h;p),
}
\tag{15}
\]

where \(B_{N,\sigma}=h^{m-\delta(\sigma)}H_NR_{N,\sigma}\) is analytic at zero.

All normal jets are therefore finite sums:

\[
\boxed{
[h^j]J_N=
\sum_{\substack{\sigma\subseteq M^N\\\delta(\sigma)\le j}}
u^{|\sigma|}
[h^{j-\delta(\sigma)}]
\left[
B_{N,\sigma}(h;p)\,
\mathcal T_{N,R(\sigma)}(u,h;p)
\right],
\qquad R(\sigma)\le2j+\varepsilon.
}
\tag{16}
\]

This holds first for \(|u|<1\), where the original trace and the reorganized sums converge normally, and then meromorphically in \(u\). It retains all contributions to the jet, including partitions whose leading pole order is lower than the maximal one.

At the wall, the two initial Pochhammer parameters in (13) become

\[
t_0^{N-i+1}p^M=(-1)^{N-i+1}p^{a(i-1)+1},
\qquad
t_0^{N-i}p^{M+1}=(-1)^{N-i}p^{ai+2}.
\tag{17}
\]

Their \(p\)-exponents are strictly positive. Thus no resonance remains in the free-row tail. For example, putting \(\beta=-\log p\), a disk \(|h|\le\min(1/4,c\beta/N)\) with sufficiently small absolute \(c>0\) keeps every parameter in (13) strictly inside the unit disk. This is a regularity assertion, not a sharp norm estimate for the entire tail.

For the principal part one needs \(0\le j\le m-1\). Equation (11) then gives \(R\le N-2\) at both parities. The highest even-rank coefficient has \(R=0\), recovering its finite paired-row calculation. The highest odd-rank coefficient has \(R\le1\), consistent with the one abelian tail in the exact factorization.

## Sharp even-rank lower scalar degree

Take \(N=2m\) and \(0\le j\le m-1\). Then

\[
\boxed{
\min_{\delta(\lambda)\le j}|\lambda|
=
2a\{m(m-1)-j(j+1)\}.
}
\tag{18}
\]

Here is the derivation. If every denominator condition in (3) is active, the smallest partition has pairs

\[
\lambda_{2r-1}=\lambda_{2r}=2a(m-r),
\qquad1\le r\le m,
\]

and size \(2am(m-1)\). Fix the set of inactive denominator conditions, and minimize the partition subject to the remaining lower bounds. This minimum is obtained by holding each row at the next active staircase threshold below it. Numerator-zero conditions do not help minimize the size: the minimizing partition lies below the original staircase and has \(Z=0\).

A consecutive run of \(\ell\) omitted denominator conditions lowers the minimum size by exactly

\[
4a(1+2+\cdots+\ell)=2a\ell(\ell+1).
\]

If the omitted runs have lengths \(\ell_1,\ldots,\ell_s\) and total length \(d\le j\), their savings add. Since

\[
\sum_{\nu=1}^s\ell_\nu(\ell_\nu+1)
\le d(d+1)\le j(j+1),
\]

the right side of (18) is a lower bound. One run of \(j\) omissions attains it, and its minimizing partition has precisely deficit \(j\). This proves sharpness.

Normal differentiation changes the Pochhammer factors but does not change \(u^{|\lambda|}\). Therefore the actual collected jet obeys the exact vanishing statement

\[
\boxed{
[u^b h^j]J_{2m}=0
\quad\text{if}\quad
b<2a\{m(m-1)-j(j+1)\}.
}
\tag{19}
\]

Cancellation may raise this minimum, but it cannot lower it.

## Why the upper support band stops at the highest pole

For \(m\ge2\), start with the smallest highest-pole partition above and replace only its first row by any integer larger than \(aN\). All denominator conditions remain active. Exactly one numerator zero is introduced, so

\[
\delta(\lambda)=1
\]

while \(|\lambda|\) is arbitrarily large. Every such partition has a nonzero regular leading row product after its exact resonant factors are cleared.

Thus the deficit-one stratum already contains an unbounded free-row tail. A bound on the number of defect rows does not imply a bounded scalar degree. This is an obstruction to extending the highest-pole finite-support proof term by term. It is not a claim that the complete first lower jet has infinitely many nonzero coefficients: that would require excluding cancellation after the regular tail is summed.

Likewise, the finite number of capped bases in (16) does not itself control the free-tail norms at \(j\asymp N\). A naive absolute Pochhammer grid bound can have quadratic logarithmic size when its positive exponents approach one at \(p=e^{-1/N}\). The useful reduction is exact: there are only exponentially many finite bases and at most \(2j+\varepsilon\) regular free rows. The separate [boundary-product argument](macdonald-boundary-product-35.md) preserves the necessary cancellations and closes the complete norm estimate; [the complete principal-part theorem](macdonald-complete-antipodal-principal-part-35.md) gives the resulting analytic coefficient and scalar-residue bounds.

The special-unitary index is obtained by its explicit abelian division. Convolving its normal jets with (16) is legitimate in the inherited chamber, but an exterior flavor-annulus norm cannot replace that chamber. No new \(SU(N)\) support claim follows merely from counting the \(U(N)\) free rows.
