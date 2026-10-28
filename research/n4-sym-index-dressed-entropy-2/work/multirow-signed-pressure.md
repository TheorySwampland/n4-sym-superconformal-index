# Complete macroscopic-row pressure

Date: 2026-10-28. Seventh analytic batch. Status: evaluated joint rank/source bound and a controlled combined remainder, awaiting independent review. The full small-radius pressure and the universal entropy equality remain unresolved.

The completed actual-\(p\) Macdonald trace now has an all-degree bound for a macroscopic row range. On the full four-phase torus at \(t=1/4\), every selected family with at most \(N/14\) rows has upper pressure at most \(5/196<27/1000\). The result retains every symmetric degree, every physical source mode, and the SU factor. It also proves absolute convergence of the full finite-rank physical Macdonald shape expansion.

Combining this pointwise row estimate with the conjugate-flavor phase tube leaves one explicit signed remainder: rows greater than \(N/14\) outside \(|\arg u+\arg v|\le1/25\). Its discarded coefficient contribution is strictly below gravity at a fixed interior dressed charge, with a complete Gaussian transfer. The surviving high-row trace has not been evaluated.

## Input and exact trace

The [entry](../ENTRY.md) and [sixth continuation](../output/sixth-continuation.md) were reread in full. The original four-charge observable and SU normalization are unchanged. The [joint row proof](multirow-determinant-pressure.md) and [row/phase assembly](multirow-source-pressure.md) contain the complete derivations.

Use the actual angular nome \(p\) as the ordinary Macdonald parameter:

\[
q=xuv/p,\qquad
A_m=\frac{1-x^m}{1-p^m},\qquad
H_m=\frac{u^m+v^m-(uv)^m-q^m}{1-q^m},\qquad
G=\sum_{m\ge1}\frac{A_mH_m}{m}.
\]

The exact index is

\[
I_N=\frac{R_N(p,x)e^{-G}}{D_N(x)}
\sum_{\ell(\lambda)\le N}d_{N,\lambda}(p,x)a_\lambda,
\qquad
a_\lambda=[P_\lambda]T_HP_\lambda.
\tag{1}
\]

All source activities remain physical. In particular, the result does not replace \(H_\nu\) by a common degree eigenvalue.

## Joint source bound

Write \(c_\lambda,c'_\lambda\) for the usual Macdonald hook products, \(b_\lambda=c_\lambda/c'_\lambda\), and

\[
F_\lambda(X;p,x)=J_\lambda[X/(1-x);p,x],
\qquad J_\lambda=c_\lambda P_\lambda.
\]

The exact bilinear source pairing is

\[
\boxed{
a_\lambda=\frac{1}{c_\lambda c'_\lambda}
\langle F_\lambda,T_VF_\lambda\rangle_{\rm Hall},
\qquad
V_m=(1-p^m)(1-x^m)H_m.}
\tag{2}
\]

The square implicit in this pairing has no complex conjugation. The full physical alphabet is assembled before its upper comparison.

There are two useful cancellations. First, every factor of \(d_{N,\lambda}/b_\lambda\) with no positive power of \(p\) combines into the Gaussian multinomial

\[
\frac{(x;x)_N}
{(x;x)_{N-\ell(\lambda)}\prod_j(x;x)_{m_j(\lambda)}}.
\tag{3}
\]

Its absolute value on \(|x|\le1\) is at most its value at one, hence at most \(N!\). All remaining hook factors contain a positive power of \(p\). For \(|p|\le t<1\), they give

\[
\left|\frac{d_{N,\lambda}}{c_\lambda c'_\lambda}\right|
\le N!\,\mathfrak A_t^N,
\tag{4}
\]

with a finite \(\mathfrak A_t\), uniformly in the unbounded degree \(|\lambda|\). Scalar root denominators have canceled before this bound.

Second, Macdonald positivity and the exact specialization

\[
F_\lambda(X;t,1)
=\prod_i(t;t)_{\lambda_i}\,
h_\lambda[X/(1-t)]
\tag{5}
\]

permit a source-correlated Schur comparison. The positive and negative letters in

\[
V=(1-p)(1-x)\frac{u+v-uv-q}{1-q}
\]

are each bounded by the same positive alphabet with power sums

\[
\frac{3t^m+4t^{2m}+t^{3m}}{1-t^m}.
\]

The difference-of-alphabets Schur identity retains the fermionic contribution as an involution. Equal bosonic and fermionic majorants consequently cancel the even power sums. The resulting positive row kernel is

\[
\mathcal F_t(z)=
\exp\left[
2\sum_{\substack{m\ge1\\m\ {\rm odd}}}
\frac{z^m(3t^m+4t^{2m}+t^{3m})}
{m(1-t^m)^3}\right],
\qquad C_t=\log\mathcal F_t(1).
\tag{6}
\]

This is an upper estimate for the completed signed pairing, not an identification with an unsigned index. The [proof](multirow-determinant-pressure.md) specifies the use of Haiman positivity and nonnegative Kronecker coefficients.

Pad every partition of length at most \(L\) with zeros to an \(L\)-tuple. Its paired row coefficient is one diagonal monomial of

\[
\prod_{i,j=1}^{L}\mathcal F_t(z_iw_j).
\]

The kernel has nonnegative coefficients and is analytic at \(z_i=w_j=1\), since \(t<1\). Summing all these distinct diagonal monomials therefore costs at most \(e^{C_tL^2}\). Combining with (4) proves

\[
\boxed{
\sum_{\lambda\in\Sigma_N}|d_{N,\lambda}a_\lambda|
\le N!\mathfrak A_t^N e^{C_tL^2},
\qquad
\Sigma_N\subset\{\lambda:\ell(\lambda)\le L\le N\}.}
\tag{7}
\]

Every degree and source order is included. The estimate holds for arbitrary selected subfamilies.

Taking \(L=N\) establishes absolute convergence of the full physical shape series at each finite rank, locally uniformly in the strict chamber. Its value agrees with the prescribed completion by coefficientwise equality near zero source followed by analytic continuation. This removes the earlier completion-only ambiguity for this physical alphabet. The full-row bound \(C_t\) is nevertheless too large to meet the gravitational allowance.

## Actual evaluated pressure

On \(|x|=e^{-\tau/N^2}\), \(|u|=|v|=|p|=t\), the reference and scalar factors in (1) have uniformly subquadratic logarithmic cost. The singlet estimate for every fixed \(t<1\) is

\[
|G|\le
\frac{2(3+t)}{(1-t)^2}[-\log(1-t)].
\]

Thus (7) gives

\[
\boxed{
\limsup_N\frac1{N^2}
\log\left(1+\sup_{\mathbb T^4}|I_{N,\Sigma}|\right)
\le C_t\limsup_N(L_N/N)^2.}
\tag{8}
\]

It also holds at the stronger regulators \(\tau_N\ge\tau_0>0\), \(\tau_N=o(N)\). Consequently every sublinear row range has zero pressure, and a fixed row fraction has an evaluated quadratic cost.

The complete odd-mode sums admit simple rational bounds:

\[
C_{2/9}<4,\qquad C_{1/4}<5.
\]

In particular,

\[
\boxed{
\mathcal P^+_{\ell\le N/40}(2/9)\le\frac1{400},
\qquad
\mathcal P^+_{\ell\le N/14}(1/4)\le\frac5{196}.}
\tag{9}
\]

These lie below the respective certified allowances \(191/62500\) and \(27/1000\). They are actual bounds for complete source contributions over the entire phase torus, rather than products of separate spectral estimates.

For \(t=1/4\), the first term of (6) is \(130/27\); the complete odd tail is bounded geometrically by less than \(13/288\). This gives \(C_{1/4}<4199/864<5\). No finite mode replaces the full source.

## A common row and phase remainder

Use \(t=1/4\), \(L_N=\lfloor N/14\rfloor\), and let \(I_N^{\le L}\) be the exact contribution in (1) from these rows. Define

\[
\mathcal U=\{|\arg u+\arg v|_{\mathbb T}\le1/25\}.
\tag{10}
\]

The Herglotz estimate from the preceding batch holds at every \(t<1\). At this radius its exact constant is

\[
A(1/4)=\frac{18496000}{1594323}<12.
\]

Hence the complete original index on \(\mathcal U\), with all other phases free, has upper pressure less than \(12/625\). This is below \(5/196\). The tube has normalized phase volume \(1/(25\pi)\).

On the same physical torus, define the discarded current

\[
\mathbf1_{\mathcal U}I_N+
\mathbf1_{\mathcal U^c}I_N^{\le L},
\tag{11}
\]

and retain

\[
\boxed{
\mathbf1_{\mathcal U^c}
\left(I_N-I_N^{\le L}\right).}
\tag{12}
\]

The original four-dimensional Cauchy integral of (12) is the exact new coefficient array. Its discarded current has raw upper pressure at most \(5/196\): the first part of (11) uses the complete-index tube theorem, and the second uses the pointwise row estimate (7). Thus the overlap is controlled on one common torus. No restriction of an unrelated coefficient bound to a phase set is inferred.

For the fixed interior dressed charge

\[
\alpha_\star=
\left(1,\frac{544}{3375},\frac{544}{3375},0\right),
\qquad
S_\star=\frac{8\pi\sqrt2}{75},
\tag{13}
\]

the [gravitational allowance](scalar-pressure-tolerance.md) is

\[
S_\star-H(\alpha_\star)\log4>\frac{27}{1000}.
\]

The discarded original coefficient array therefore has a strict gap greater than

\[
\boxed{\frac{27}{1000}-\frac5{196}
=\frac{73}{49000}}
\tag{14}
\]

below \(S_\star\). The complete four-charge Gaussian bound adds \(3\log^2(4)/(4\kappa)\), which remains below (14) for every \(\kappa\ge1024\), using \(\log4<7/5\). All charge tails and all sufficiently large integer ranks are included.

The usual clipped-rate triangle identity makes the entropy equality at (13) equivalent to the same equality for (12). No original positive lower bound is assumed. This is an evaluated exclusion, not an evaluation of the retained high-row pressure.

## Remaining large-row problem

The full completed trace is now represented by an absolutely convergent physical shape series, and its entire row range below a fixed positive fraction of \(N\) has been bounded. At (13), any contribution at the proposed rate must come from the exact signed row range \(\ell>N/14\) outside (10).

For \(L=N\), the proved majorant gives the valid cap \(C_t\), far above the small gravitational surplus. It does not show that the actual signed pressure is positive, and no physical signed obstruction to the desired complete bound was found. A sharper estimate must retain further cancellations among the surviving macroscopic rows or within their physical source pairings.

For a new coefficient upper certificate, any sequence of scalar radii approaching one can be considered with its actual Cauchy cost; such a choice is not automatically equivalent to the previously defined raw pressure. The [radial rank estimate](multirow-radial-rank.md) retains this freedom. Uniformly in every symmetric degree,

\[
\log|d_{N,\lambda}(p,x)|
\le\frac{1-r^N}{(1-r)(1-t)^2},
\qquad |p|\le t,\quad |x|=r<1.
\tag{15}
\]

At \(r_N=e^{-1/\log N}\), this is only \(O_t(\log N)\). For every fixed \(\rho<1\), the exact multipliers also satisfy \(d_{N,\lambda}\to1\) uniformly over all degrees with \(\ell(\lambda)\le\rho N\). Thus the slow regulator removes the rank-factor cost; it does not suppress a bulk row fraction. The uniform replacement error is only exponentially small on the scale \(N/\log N\), so multiplying it by the proved quadratic absolute source bound does not give a small quadratic trace error.

The [retained-radius comparison](multirow-radial-comparison.md) makes the remaining method obstruction quantitative. Keep \(F_\lambda(t,r_N)\) in the same positive Schur estimate and retain its exact radial letter majorant and Gaussian multinomial. The resulting positive estimator has lower quadratic pressure at least

\[
\frac{319}{343}\quad(t=2/9),
\qquad
\frac{65}{54}\quad(t=1/4).
\tag{16}
\]

These follow from its completed positive gauge integral and an elementary Jensen bound with circle density \((1+\cos\theta)/(2\pi)\), retaining every mode and the singlet. Both rates exceed the required gravitational allowances. This is a lower bound for the comparison object only: it shows that retaining radial damping in this positive comparison cannot close the problem, and supplies no positive-pressure claim for the original signed index. A successful full-row estimate must preserve source cancellations beyond those retained by this comparison.

The constructive Gaussian route and the rational-root route likewise still require their macroscopic source or field contribution. The present row estimate is not silently intersected with their separate remainders. Its own row/phase intersection is precisely (11)–(12).

No numerical rank sampling, independent review, shared-report edit, or commit was performed. The explicit constants are elementary rational estimates of complete series. The uniform small-pressure theorem, an infinite-subsequence version of it, and the original universal entropy proposition remain unresolved.
