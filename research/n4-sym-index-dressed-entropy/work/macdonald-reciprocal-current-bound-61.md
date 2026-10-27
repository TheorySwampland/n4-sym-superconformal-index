# Complete reciprocal current and the boundary remainder

Date: 2026-10-27. Batch 61, from `e96fd06`. The exact reciprocal equation separates the original completed current into an explicit proper-face boundary and a full-rank reciprocal current. The latter can now be bounded through its entire principal part and every prescribed \(O(N)\) regular jet, with the original quadratic nome/source windows and bounded polynomial filter. All its complementary even-cycle operators and odd cycles are included.

The reciprocal current has a finite quadratic coefficient envelope. Its layer at pole order \(j\) has the sharper logarithmic bound

\[
C_L\left[
N\log(N+2)+(N-2j+1)
\left(\sqrt{P+N^2+D+1}+\sqrt{D+1}\right)
\right].
\tag{1}
\]

Thus every sublinear deficit packet in this complete reciprocal current is subquadratic. This does not finish the original current: the exact boundary remains, and its maximal antipodal pole is genuinely present in two rank congruence classes. The missing problem has been isolated to that signed boundary, rather than to the reciprocal period's complementary cycle operators.

The [entry](../ENTRY.md) was read in full. The style-markdown skill is used. The proof combines the exact [completed-period reciprocity](macdonald-completed-period-reciprocity-60.md) with the [full paired-source estimate](macdonald-complete-row-full-source-bound-57.md) and the ordinary Cauchy cycle decomposition. All input lengths and sizes are completed before the reciprocal transformation. No numerical calculation, old rerun, or independent review is used.

## Exact separation with the insertion held fixed

Write

\[
D_a(U)=\prod_{i,j=1}^N(1-aU_i/U_j),\qquad
\Delta_N(U)=\prod_{i\ne j}(1-U_i/U_j),
\]

\[
\mathcal H_{N,t}[F]
=\frac1{N!}\operatorname{CT}^{\mathrm{cont}}
\left[F(U)\frac{\Delta_N(U)}{D_t(U)}\right],
\qquad
\mathcal I_N[F](x,y)
=\frac1{N!}\operatorname{CT}^{\mathrm{cont}}
\left[F(U)\frac{\Delta_N(U)D_{y/x}(U)}{D_x(U)D_y(U)}\right].
\tag{2}
\]

The inherited periods in (2) are the rational continuations of their defining constant terms. The complete Hall–Littlewood input sum is the quotient \(D_{y/x}/D_y\). The exact all-rank identity is

\[
\mathcal I_N[F](x,y)
+x^{-2N^2}\mathcal I_N[F](x^{-1},y^{-1})
=\mathcal B_N[F](x,y),
\tag{3}
\]

where \(\mathcal B_N\) is the finite signed proper-face functional in the [boundary formula](macdonald-completed-period-reciprocity-60.md#all-rank-boundary-functional). The same \(F\), including any parameter dependence in its coefficients, is held fixed on both sides.

Use

\[
x=-\sqrt{1-h},\qquad y=x/p,\qquad
\mathcal K_N^+(U;x,p)=\frac{D_p(U)}{D_{p/x}(U)}.
\tag{4}
\]

Then the reciprocal period in (3) is exactly

\[
\boxed{
\mathcal I_N[F](x^{-1},p/x)
=\mathcal H_{N,x^{-1}}\left[F\,\mathcal K_N^+\right].
}
\tag{5}
\]

The new input kernel is regular at \(p=0\), with constant term one. Formula (5) uses the continued one-boson functional at parameter \(x^{-1}\); it does not replace that functional by an arbitrarily chosen torus on the other side of \(|x|=1\).

Keep the full original source

\[
\mathcal S^G
=\exp\!\left(\sum_{n\ge1}\frac{\delta_n}{n}\chi_n^G\right),\qquad
\delta_n=
\frac{z^n(1-x^n)(1+p^n)(1-x^np^{-n})}{1-(xz)^n},
\tag{6}
\]

where \(\chi_n^U=p_n(U)p_{-n}(U)\) and \(\chi_n^{SU}=\chi_n^U-1\). Set \(F^G=f(X_N)\mathcal S^G\), with \(X_N=p_1p_{-1}\), and use the physical scalars

\[
\mathfrak c_N^U=(-p)^{N^2},\qquad
\mathfrak c_N^{SU}=(-p)^{N^2-1}\frac{(1+s)(p+s)}{p-1},
\qquad s=\sqrt{1-h}.
\tag{7}
\]

Define

\[
\begin{aligned}
\mathscr I_N^G[f]
&=\mathfrak c_N^G\mathcal I_N[F^G](x,x/p),\\
\mathscr R_N^G[f]
&=\mathfrak c_N^G x^{-2N^2}
\mathcal H_{N,x^{-1}}\left[F^G\mathcal K_N^+\right],\\
\mathscr B_N^G[f]
&=\mathfrak c_N^G\mathcal B_N[F^G](x,x/p).
\end{aligned}
\tag{8}
\]

The original physical current obeys the exact decomposition

\[
\boxed{
\mathscr I_N^G[f]=\mathscr B_N^G[f]-\mathscr R_N^G[f].
}
\tag{9}
\]

Every source coefficient is a finite Laurent insertion, so (3) applies coefficientwise to (6). The source is not transformed to the physical source associated with the reciprocal parameters.

## Complete coefficient theorem

Let \(N=2m\), fix \(L>0\), and assume

\[
\deg f\le K\le LN^2,\qquad
\sup_{0\le t\le N^2}|f(t)|\le1,\qquad
P,D\le LN^2,\qquad J\le LN.
\tag{10}
\]

Put

\[
Q=P+N^2+D+3.
\tag{11}
\]

There is a constant \(C_L\), independent of \(N,j,P,D,J\), such that for \(1\le j\le m\),

\[
\boxed{
\begin{aligned}
&\sum_{d=0}^{D}\sum_{|\nu|\le P}
\left|[p^\nu z^dh^{-j}]\mathscr R_N^G[f]\right|\\
&\qquad\le
\exp\!\left(
C_L\left[N\log(N+2)
+(N-2j+1)\bigl(\sqrt{Q+1}+\sqrt{D+1}\bigr)\right]
\right),\qquad G=U,SU.
\end{aligned}
}
\tag{12}
\]

The entire principal part and regular jet window satisfy

\[
\boxed{
\begin{aligned}
&\sum_{b=-m}^{J}\sum_{d=0}^{D}\sum_{|\nu|\le P}
\left|[p^\nu z^dh^b]\mathscr R_N^G[f]\right|\\
&\qquad\le
\exp\!\left(
C_L\left[N\log(N+2)
+(N+1)\bigl(\sqrt{Q+1}+\sqrt{D+1}\bigr)\right]
\right).
\end{aligned}
}
\tag{13}
\]

In the prescribed quadratic windows, the logarithm in (13) is \(O_L(N^2)\). For a deficit packet \(j=m-a\), \(0\le a\le B<m\), the second term in (12) can be replaced by \((2B+1)(\sqrt{Q+1}+\sqrt{D+1})\). Every prescribed \(B=o(N)\) therefore has \(o(N^2)\) cost in this reciprocal current.

These estimates include every ordinary Cauchy permutation, every complementary even-cycle multiplier, every odd cycle, and all completed input lengths. There is no restriction to the saturated antipodal projection.

## Why the reciprocal input has a quadratic finite window

The positive-nome kernel has the exact logarithm

\[
\log\mathcal K_N^+
=\sum_{n\ge1}\frac{x^{-n}-1}{n}\,p^n\chi_n^U.
\tag{14}
\]

Consequently \([p^q]\mathcal K_N^+\) is a finite Laurent polynomial in the gauge letters, of total positive gauge charge at most \(q\), and has no negative physical nome degree. A source coefficient \([z^d]\mathcal S^G\) has physical nome band in \([-d,d]\) and total positive gauge charge at most \(d\).

After the physical monomial and the special-unitary scalar in (7), the window \(|\nu|\le P\) therefore uses only

\[
0\le q\le Q,
\qquad
B_{\rm gauge}\le K+D+Q.
\tag{15}
\]

The factor \((1-p)^{-1}\) in the special-unitary scalar adds only nonnegative nome degree. Its numerator accounts for the harmless constant in (11).

This finite range is a coefficient consequence of the already completed reciprocal identity (3)–(5). It is not a cutoff on the original input partition size. In particular, the cubic affine-flow translations of the original negative-nome input do not occur in (15).

## Signed paired estimate for the new kernel

Choose any collection \(A\) of disjoint even cycles in the ordinary Cauchy decomposition and apply their exact antipodal projectors. Let \(R\) be the number of original letters not consumed by those paired cycles. On the resulting alphabet, odd power sums depend only on the remaining \(R\) letters. Thus

\[
\|\chi_n^U\|_1\le R^2\quad(n\text{ odd}),\qquad
\|\chi_n^U\|_1\le N^2\quad(n\text{ even}),
\tag{16}
\]

where the norm is the gauge Fourier coefficient norm. At an even mode,

\[
|x^{-n}-1|\le Cn\rho e^{Cn\rho}
\quad\text{on }|h|=\rho.
\tag{17}
\]

For the product estimates below, make the alternating alphabet substitution first and retain all selected center variables. Their final flat constant terms contract the Fourier norm. Thus the estimates do not replace a projector on a product by the product of its separately averaged factors.

Take a positive-nome weight \(r=e^{-\varepsilon}\), with \(\rho\le c\varepsilon\). Equations (14)–(17) give

\[
\sum_{q\ge0}r^q
\left\|[p^q]D_A\mathcal K_N^+\right\|_1
\le
\exp\!\left(\frac{C(R^2+\rho N^2)}{\varepsilon}\right).
\tag{18}
\]

Choose \(\varepsilon=(R+1)/\sqrt{Q+1}\), reducing it by a fixed constant when necessary. Removing the weight through degree \(Q\) proves

\[
\sum_{q=0}^{Q}
\left\|[p^q]D_A\mathcal K_N^+\right\|_1
\le\exp\!\left(C(R+1)\sqrt{Q+1}\right)
\tag{19}
\]

on an inverse-polynomial normal circle. When \(R=0\), the complete wall kernel is one; the estimate retains all positive normal coefficients.

The original paired-source estimate, with the complete denominator in (6), gives on the same circle

\[
\sum_{d=0}^{D}
\left\|[z^d]D_A\mathcal S^G\right\|_{p,U,1}
\le\exp\!\left(C(R+1)\sqrt{D+1}\right).
\tag{20}
\]

Here all physical nome coefficients in the source band are included. For even modes the factor \(1-x^n\) is estimated before taking absolute gauge coefficients, so the paired cancellation survives. The \(SU\) subtraction is included in (20).

On the projected alphabet, \(X_N=X_R\). The unchanged filter is bounded by one on the remaining unitary torus and has Fourier band at most \(K\). Parseval and the finite support give

\[
\|f(X_R)\|_1
\le(2K+1)^{(R-1)_+/2}.
\tag{21}
\]

Combining (19)–(21) retains the actual original filter inside the insertion and bounds the full source/input window by

\[
\exp\!\left(
CN\log(K+2)
+C(R+1)\bigl(\sqrt{Q+1}+\sqrt{D+1}\bigr)
\right).
\tag{22}
\]

## Every complementary and odd cycle

For \(t=x^{-1}=-s^{-1}\), a Cauchy permutation cycle of length \(\ell\) acts on a balanced monomial by

\[
\mathcal P_C(t)[U^\beta]
=\frac{t^{S_C(\beta)}}{1-t^\ell},
\qquad
0\le S_C(\beta)\le N B_{\rm gauge}.
\tag{23}
\]

At even \(\ell\), split this multiplier exactly as

\[
\mathcal P_C(t)
=\frac{D_C}{1-s^{-\ell}}+H_C^{\rm inv}(h),
\tag{24}
\]

where \(D_C\) has multiplier \((-1)^{S_C}\), and \(H_C^{\rm inv}\) is holomorphic in \(h\) for every finite Laurent input. Odd cycles are already normal-holomorphic. On the actual finite band (15), their normal coefficients are bounded by powers of \(N(B_{\rm gauge}+1)\). There is no remaining unbounded input-size multiplier at this step.

For definiteness, use

\[
\rho=\frac{c_L}{(N^2+P+D+K+J+2)^3}.
\tag{25}
\]

This circle satisfies the paired source conditions, controls every exponent in (23), and gives a polynomial bound for each complementary factor in (24). Clearing the selected even-cycle poles and extracting the required \(O(N)\) normal orders costs \(\exp(O_L(N\log(N+2)))\). The analytic prefactor \(x^{-2N^2}\) has the same cost. Equivalently, the [analytic complementary-cycle representation](macdonald-regular-cycle-semigroup-61.md), when applicable, gives a degree-free operator formulation of this step; the finite band (15) is sufficient for the present proof.

A term contributing to \(h^{-j}\) must select at least \(j\) explicit poles in (24). Those cycles consume at least \(2j\) letters, so

\[
R\le N-2j.
\tag{26}
\]

Insert (26) into (22), sum the at most \(2^{N/2}\) cycle selections, and use the Cauchy normalization \(1/N!\) to sum the permutation terms. This proves (12). For the whole window, use \(R\le N\) and clear all possible \(m\) poles before extracting the regular orders through \(J\), proving (13).

The same proof retains the scalar-residue weights \(w_j(Q_s)=(Q_s/2+1)_{j-1}/(j-1)!\) and the common factor \(-(-1)^{Q_s}p^{Q_s}/2\), for \(|Q_s|\le LN^2\). They add \(O_L(N\log(N+2))\) and a quadratic nome translation.

## What remains in the original current

Equation (9) and the proved estimate (13) isolate the complete original obstruction in \(\mathscr B_N^G[f]\). This boundary is explicit, signed, and built from inherited proper-face periods; it is not a discarded contour error.

The new [boundary cluster calculation](macdonald-completed-cluster-reciprocity-61.md) shows why its normal order cannot be inferred from the word “boundary.” Already for the vacuum at rank four,

\[
[h^{-2}]\mathcal B_4[1](x,x/p)=\frac14.
\tag{27}
\]

More generally, the maximal pole is present for generic regular insertions when \(N\equiv0,3\pmod4\). Its top coefficient has a subquadratic physical source/filter budget, but this does not control its full macroscopic lower-pole packet. Charged insertions also require finite cross-cluster jets; the vacuum cluster equation cannot be applied by replacing the original filter or source with a cluster-degree-zero projection.

The reciprocal current bound is therefore a complete estimate for one full-rank term in an exact decomposition of the original current. It controls all its \(H_C\) and odd-cycle operators and leaves a single well-specified task: a signed coefficient estimate for the actual marked proper-face boundary through the required normal orders. No full-current or entropy conclusion follows until that boundary is controlled.
