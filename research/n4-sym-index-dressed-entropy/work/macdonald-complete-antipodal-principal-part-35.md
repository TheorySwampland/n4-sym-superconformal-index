# Complete Macdonald antipodal principal part

Date: 2026-10-23. Batch 35. Every Laurent order of the actual \(q=0\) antipodal aggregate required by scalar charge extraction has subquadratic joint coefficient mass. More precisely, the pole-cleared complete index is bounded by \(\exp[O_a(N\log N)]\) on a full complex normal disk of radius \(c_a/N^2\), in an inherited coefficient chamber whose nome approaches one with rank. Cauchy extraction preserves that bound through every required normal order and for scalar charges \(O(N^2)\).

The same argument is uniform over all primitive scalar roots at a fixed integer nome depth \(a\). Summing these complete principal parts still has zero coefficient entropy in bounded charge boxes. This strengthens the batch-34 highest-coefficient result to the complete physical scalar residue. It concerns the full Macdonald face, not positive second nome or an interior four-charge region. The new deductions await independent review.

The [entry](../ENTRY.md) was read in full; the working tree was clean at the start of this batch. The exact summand identity and its interval lemma are in [Macdonald boundary product](macdonald-boundary-product-35.md). The [pole-deficit decomposition](macdonald-pole-deficit-tail-35.md) separately describes the partitions entering each jet. No fixed-exterior-annulus \(SU(N)\) coefficient transfer is used.

## Complete normal-disk theorem

Fix an integer \(a\ge1\). Let \(\omega\) be a primitive \(d\)-th root with \(1\le d\le N\), and put

\[
m=\lfloor N/d\rfloor,\qquad
t_0=\omega p^{-a},\qquad
h=1-p^{ad}t^d,\qquad
t=\omega p^{-a}(1-h)^{1/d}.
\tag{1}
\]

The local branch has \((1-h)^{1/d}=1\) at the wall. Write the other scalar as \(u=vp^a\), and set

\[
\beta_N=\frac1{N+1},\qquad
\rho_N=e^{-\beta_N},\qquad
\epsilon_N=\frac1{100(a+1)(N+1)^2}.
\tag{2}
\]

For a Laurent series in \((v,p)\), use the joint coefficient norm

\[
\|F\|_{\rho_N}
=\sum_{b,e}|[v^bp^e]F|\,\rho_N^{b+e}.
\tag{3}
\]

All series below are expansions inherited from the exact Macdonald partition trace after the displayed substitution. In particular this norm is not obtained by evaluating a divergent initial \(u\)-series at an exterior flavor radius.

For either \(G=U(N)\) or \(SU(N)\), define

\[
\mathcal J_{N,\omega,a}^{G}(h;v,p)
=h^m I_N^G\!\left(\omega p^{-a}(1-h)^{1/d},vp^a;p\right).
\tag{4}
\]

Then it is analytic as a coefficient-norm-valued function on the full disk in (2), and, uniformly in \(d,\omega\),

\[
\boxed{
\sup_{|h|\le\epsilon_N}
\|\mathcal J_{N,\omega,a}^{G}(h)\|_{\rho_N}
\le \exp[C_a N\log(N+1)].
}
\tag{5}
\]

In particular the complete \(q=0\) scalar pole order is at most \(\lfloor N/d\rfloor\). For the antipode this is the known exact generic ceiling \(m=\lfloor N/2\rfloor\); no generic equality claim at other roots is needed here.

## Exact boundary product

For an ascending sequence \(0\le k_1\le\cdots\le k_N\), corresponding to the reversed partition rows, the complete partition summand is

\[
I_N^U(t,u;p)=
\sum_{0\le k_1\le\cdots\le k_N}
u^{\sum_i k_i}\,
\frac{(p^{k_1+1};p)_\infty}
{(t^Np^{k_N};p)_\infty
\displaystyle\prod_{i=1}^{N-1}
(t^ip^{k_i};p)_{k_{i+1}-k_i+1}}.
\tag{6}
\]

The scalar normalization is already included. In particular no separate large numerator/denominator products are estimated before their exact cancellation.

After (1), the denominator exponents of \(p\) form the multiset of integer intervals

\[
J_i=[k_i-ai,k_{i+1}-ai]\quad(i<N),\qquad
J_N=[k_N-aN,\infty).
\tag{7}
\]

Let \(r_*=\min_i(k_i-ai)\ge-aN\). Their union is the whole integer ray \([r_*,\infty)\). One proof follows the forward integer segment \(J_i\), then jumps down by exactly \(a\) to the start of \(J_{i+1}\). From the minimum onwards this walk eventually reaches every larger integer, since it has no upward jump. Consecutive intervals themselves need not overlap.

The multiset excess over one copy of that ray is exactly

\[
E=aN-k_1+N-1+r_*
\le(a+1)(N-1).
\tag{8}
\]

After negative exponents are replaced by their absolute values, there are at most two baseline copies of every positive integer, plus \(E\) extra factors. The number of nonpositive-exponent factors is at most

\[
aN+1+E=O_a(N).
\tag{9}
\]

These estimates are uniform over every partition, including arbitrarily long free first-row tails.

## Uniform clearance and coefficient norm

Put \(s=(1-h)^{1/d}\). A denominator factor associated with exponent \(e\) and row \(i\) is

\[
1-\omega^i p^e s^i.
\tag{10}
\]

If \(e<0\), invert the monomial exactly:

\[
\frac1{1-\omega^i p^e s^i}
=
-\omega^{-i}p^{-e}s^{-i}
\frac1{1-\omega^{-i}p^{-e}s^{-i}}.
\tag{11}
\]

The extracted \(p\)-power is nonnegative. There is no adverse large negative nome monomial left from the partition. By (9), the total exponent of the extracted \(s\)-units is \(O_a(N^2)\), so their modulus on (2) is bounded by \(e^{O_a(N^2\epsilon_N)}\).

For \(e\ne0\), the geometric denominator remaining after (11), if required, has coefficient-norm ratio bounded by

\[
\rho_N^{|e|}|s|^{\pm i}
\le \exp[-\beta_N|e|/2].
\tag{12}
\]

Indeed \(|\log s|\le2\epsilon_N/d\), \(i\le N\), and the constant in (2) makes \(2N\epsilon_N/d\le\beta_N/4\). This proves a modulus gap on the entire nome circle, at every phase. It also excludes a neighboring scalar/nome divisor from the normal disk even as \(p\to1\) with rank.

For \(e=0\) and \(d\nmid i\),

\[
|1-\omega^i|\ge 4/d,
\]

and the normal perturbation is \(O(N\epsilon_N/d)\). Thus these factors have inverse modulus at most \(C d\le C N\). There are at most \(N\) of them. When \(e=0\) and \(d\mid i\), the factor is resonant and

\[
\frac{h}{1-s^i}
=\frac{h}{1-(1-h)^{i/d}}
\tag{13}
\]

is analytic with modulus at most \(C/(i/d)\). There is at most one such factor per row and at most \(m\) overall. Allocate one factor of \(h\) to each; the remaining nonnegative power of \(h\) from (4) has modulus at most one. No normal denominator is omitted.

Equations (8), (12) give the following upper bound for the nonresonant denominator norm:

\[
\prod_{\ell\ge1}
(1-e^{-\beta_N\ell/2})^{-2}
\,(1-e^{-\beta_N/2})^{-E}.
\tag{14}
\]

The logarithm of the infinite product is \(O(\beta_N^{-1})\); the last factor costs \(O_a(N\log(1/\beta_N))\). The numerator in (6) has norm at most \(\prod_{\ell\ge1}(1+\rho_N^\ell)\), whose logarithm is also \(O(\beta_N^{-1})\). The zero-exponent factors and extracted units add only \(O_a(N\log N)\).

Finally, at \(u=vp^a\), the original partition weight has coefficient norm

\[
\rho_N^{(a+1)\sum_i k_i}.
\]

Summing over ordered rows therefore costs at most

\[
\prod_{j=1}^N
(1-\rho_N^{(a+1)j})^{-1}
=\exp[O_a(\beta_N^{-1})].
\tag{15}
\]

Together these bounds prove (5) for \(U(N)\). They also justify norm-uniform summation and normal analyticity, rather than only a pointwise bound after meromorphic continuation.

## Special-unitary normalization in the inherited chamber

On the full Macdonald face,

\[
I_1(t,u;p)=
\frac{(tu;p)_\infty(p;p)_\infty}
{(t;p)_\infty(u;p)_\infty}.
\]

After (1) and \(u=vp^a\),

\[
I_1^{-1}
=
\frac{(\omega p^{-a}s;p)_\infty(vp^a;p)_\infty}
{(\omega vs;p)_\infty(p;p)_\infty}.
\tag{16}
\]

The first numerator has only \(a\) negative nome exponents. Removing them leaves a fixed negative power \(p^{-a(a+1)/2}\), a bounded unit in \(s\), and ordinary positive-power products. The denominator involving \(v\) has geometric ratios \(\rho_N^{j+1}|s|<1\), uniformly on (2). Standard product majorants give

\[
\sup_{|h|\le\epsilon_N}\|I_1^{-1}\|_{\rho_N}
\le e^{C_a/\beta_N+C_a}.
\tag{17}
\]

Thus multiplying the complete \(U(N)\) normal generator by (16) proves (5) for \(SU(N)\). Its Laurent series has a fixed lower nome degree and nonnegative \(v\)-degree. This is an original-chamber calculation at \(|v|<1\); it does not divide a coefficient series on the exterior flavor annulus.

## Every required normal order

Write

\[
\mathcal J_{N,\omega,a}^{G}(h)
=\sum_{j\ge0}\mathcal J_{N,j}^{G}h^j.
\]

Cauchy's coefficient inequality in the norm (3) gives, for every fixed \(C<\infty\),

\[
\boxed{
\max_{0\le j\le CN}
\|\mathcal J_{N,j}^{G}\|_{\rho_N}
\le e^{C_{a,C}N\log(N+1)}.
}
\tag{18}
\]

Indeed \(\epsilon_N^{-j}=e^{O_{a,C}(N\log N)}\). In particular (18) contains every \(0\le j\le m-1\) entering the complete principal part. No sublinear truncation in normal order has been made.

For original coefficients \(u^bp^\ell\), substitution \(u=vp^a\) gives the norm weight \(\rho_N^{\ell+(a+1)b}\). Removing this weight on \(|b|,|\ell|\le MN^2\) costs only \(e^{O_{a,M}(N)}\). Consequently every required Laurent coefficient, and their sum, has bounded-joint-charge coefficient mass \(e^{O_{a,M}(N\log N)}\).

## Actual scalar residue and charge window

For an integer scalar charge \(k\), retain its original Laurent weight:

\[
\begin{aligned}
\mathcal R_{N,\omega,a}^{G}(k;u,p)
&=\operatorname*{Res}_{t=t_0}
t^{-k}I_N^G(t,u;p)\frac{dt}{t}\\
&=-\frac{\omega^{-k}p^{ak}}d
[h^{m-1}]
\left\{\mathcal J_{N,\omega,a}^{G}(h;u,p)
(1-h)^{-k/d-1}\right\}.
\end{aligned}
\tag{19}
\]

For \(|k|\le MN^2\), the final analytic factor has modulus \(e^{O_{a,M}(1)}\) on (2). The prefactor \(p^{ak}\) costs at most \(e^{O_{a,M}(N)}\) in the adapted norm. Cauchy extraction and (5) therefore prove

\[
\boxed{
\sum_{\substack{|k|\le MN^2\\|b|,|\ell|\le MN^2}}
\left|[u^bp^\ell]\mathcal R_{N,\omega,a}^{G}(k;u,p)\right|
\le e^{C_{a,M}N\log(N+1)}.
}
\tag{20}
\]

The constant is uniform in every primitive \(\omega\) of order \(d\le N\). Summing over all \(O(N^2)\) such roots preserves the bound.

For \(k\ge0\), the coefficient of \(t^k\) in the proper principal part at \(t_0\) equals minus the residue in (19). Thus (20) is a coefficient theorem for the **complete** scalar principal part, rather than a bound on an envelope of its separate normal coefficients. It also bounds its absolute local charge-window mass, with or without a subsequent finite filter of subquadratic coefficient norm.

At \(q=0\), the original fourth-charge chart has \(a_3=0\), \(k=a_1\), \(b=a_2\), and \(\ell=a_4\). The bound therefore applies to every bounded box of the original remaining charge labels. It does not produce a new interior four-charge theorem because this face has \(a_3=0\).

## Cancellation and remaining scope

The batch-34 result determined the highest aggregate explicitly. The present theorem controls all lower normal orders and the actual signed scalar residue. In particular, the positive-rate closed \(U(N)\) component from [the corrected rotated projection](scalar-rotated-contact-projection-33.md), specialized directly to \(q=0\), cannot survive in the complete same-wall residue window. The highest finite-difference identity detects its positive-rate contribution in a scalar block of width \(O(N)\), with the correct mixed charge shift. Equation (20) makes the full same-wall aggregate subquadratic throughout that bounded block. The remaining physical same-wall contributions must therefore cancel it after all normal orders have been contracted, not only in its highest Laurent coefficient.

The uniform root extension concerns a **fixed integer nome depth** \(a\). It makes no claim uniform in growing depth or over every rational radial depth. A general inserted Macdonald functional has additional operator coefficients not present in the telescoped vacuum trace; the present proof does not give an arbitrary fixed-annulus insertion bound. Positive second nome, such insertions, and the interior four-charge problem remain outside this completed face theorem.
