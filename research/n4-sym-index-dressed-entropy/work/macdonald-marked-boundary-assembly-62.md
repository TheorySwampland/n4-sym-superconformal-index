# Complete marked boundary assembly and coefficient budget

Date: 2026-10-27. Batch 62, from `8d73475`. The marked reciprocity identity closes the previously unresolved proper-face boundary. The original current now has an exact finite signed expansion in continued reciprocal block periods and charged Taylor jets. Every input size, every original source coefficient, and the original polynomial filter remain inside this identity. There is no uncomputed boundary functional or fresh-torus replacement.

The exact formula also gives a conservative coefficient budget. A fixed number of blocks has logarithmic cost \(O_L(N^2)\) for the whole principal part and \(O(N)\) regular jets. Summing all block counts gives \(O_L(N^2\log N)\). This is a bound for the complete original marked current, but it is not a sharp quadratic rate. Improving that rate requires estimates that preserve cancellation between the now explicit signed flags.

The [entry](../ENTRY.md) was read in full, and the style-markdown skill is used. The new input is the proved [marked cluster reciprocity theorem](macdonald-marked-cluster-reciprocity-62.md), with its [coassociative charged jet](macdonald-charged-jet-convolution-62.md) and [affine cut budget](macdonald-affine-flow-cut-reciprocity-62.md). The reciprocal block estimate is from [batch 61](macdonald-reciprocal-current-bound-61.md). This note derives the physical assembly and its quantitative budget; it contains no numerical work, old rerun, or independent review.

## Exact closed formula

Use

\[
x=-\sqrt{1-h},\qquad y=x/p,\qquad
D_a(U)=\prod_{i,j}(1-aU_i/U_j),\qquad
\mathcal K_n^+(U)=\frac{D_p(U)}{D_{p/x}(U)}.
\tag{1}
\]

The continued one-boson functional is

\[
\mathcal H_{n,t}[F]
=\frac1{n!}\operatorname{CT}^{\mathrm{cont}}
\left[F(U)\frac{\prod_{i\ne j}(1-U_i/U_j)}{D_t(U)}\right].
\tag{2}
\]

For an ordered composition \(\boldsymbol n=(n_1,\ldots,n_k)\) of \(N\), choose consecutive labelled blocks \(B_a\) of these sizes. Introduce scales

\[
c_a=t_a\cdots t_{k-1},\qquad c_k=1,
\]

and the complete cross-pair factor

\[
\Psi(r;x,p)
=\frac{(1-r)^2(1-r/p)(1-pr)}
{(1-xr)(1-r/x)(1-(x/p)r)(1-(p/x)r)}.
\tag{3}
\]

Define the charged jet by expanding each cross factor at zero:

\[
\operatorname{Jet}_{\boldsymbol n}F(V)
=\operatorname{CT}_{t_1,\ldots,t_{k-1}}
\left[
F(c_aV_i:i\in B_a)
\prod_{a<b}\prod_{\substack{i\in B_a\\j\in B_b}}
\Psi\!\left(\frac{c_aV_i}{c_bV_j};x,p\right)
\right].
\tag{4}
\]

For \(k=1\), this is the identity operator. For every finite Laurent insertion it is a finite operator, although the full input kernel from which it was derived has already summed all partition sizes.

Let \(\mathcal I_N[F](x,y)\) be the completed period of batch 61. The reverse convolution inverse gives, for every symmetric finite Laurent insertion,

\[
\boxed{
\begin{aligned}
\mathcal I_N[F](x,x/p)
={}&\sum_{k=1}^{N}(-1)^k
\sum_{\substack{n_1+\cdots+n_k=N\\n_a\ge1}}
x^{-N^2-\sum_an_a^2}\\
&\times
\left(\bigotimes_{a=1}^{k}\mathcal H_{n_a,x^{-1}}\right)
\left[
\operatorname{Jet}_{\boldsymbol n}F\,
\prod_{a=1}^{k}\mathcal K_{n_a}^+(V_{B_a})
\right].
\end{aligned}
}
\tag{5}
\]

Every block functional in (5) is the continued reciprocal functional, with its insertion held fixed. The tensor product acts on the joint insertion; it does not require that the original filter or source factorize over blocks.

To check the normalization, use the labelled normalized functional
\(\mu_n=n!x^{n^2}\mathcal I_n\). Its reciprocal is
\(\mu_n^\vee=n!x^{-n^2}\mathcal I_n^\vee\). The convolution inverse expands as a sum over ordered labelled set partitions. For a symmetric insertion, the \(N!/\prod_an_a!\) placements cancel the external \(1/N!\) and the block factors \(\prod_an_a!\), leaving exactly the ordered-composition sum in (5). Its one-block term is

\[
-x^{-2N^2}\mathcal H_{N,x^{-1}}[F\mathcal K_N^+],
\tag{6}
\]

as required by the earlier identity \(\mathcal I_N=\mathcal B_N-x^{-2N^2}\mathcal I_N^\vee\). The terms with \(k\ge2\) in (5) are now the complete marked boundary, expressed without a recursive original-period remainder.

## Original physical insertion and scalar

Retain

\[
F^G=f(X_N)\mathcal S^G,
\qquad
X_N=p_1(U)p_{-1}(U),
\]

\[
\mathcal S^G
=\exp\!\left(\sum_{n\ge1}\frac{\delta_n}{n}\chi_n^G\right),\qquad
\delta_n=
\frac{z^n(1-x^n)(1+p^n)(1-x^np^{-n})}{1-(xz)^n},
\tag{7}
\]

where \(\chi_n^U=p_np_{-n}\) and \(\chi_n^{SU}=p_np_{-n}-1\). The physical current is obtained by multiplying the complete right side of (5) once by

\[
\mathfrak c_N^U=(-p)^{N^2},\qquad
\mathfrak c_N^{SU}=(-p)^{N^2-1}\frac{(1+s)(p+s)}{p-1},
\qquad s=\sqrt{1-h}.
\tag{8}
\]

The full-rank scalar in (8) is not replaced by a product of block-rank scalars. In particular, there is one special-unitary quotient. The source in (7) also remains the original physical source, rather than the source obtained by independently reciprocating each block's parameters.

At each fixed source degree, (7) is a finite Laurent insertion, so the marked theorem applies directly. This extends (5) coefficientwise to the complete source. All blocks retain the same original normal coordinate \(h=1-x^2\).

## Finite charged Taylor budget

Assume

\[
N=2m,\qquad
\deg f\le K\le LN^2,\qquad
\sup_{0\le t\le N^2}|f(t)|\le1,\qquad
P,D\le LN^2,\qquad J\le LN.
\tag{9}
\]

For a source coefficient through \(D\), the original insertion has gauge bandwidth at most

\[
B_0=K+D.
\tag{10}
\]

For each monomial, its cumulative charge across any ordered block cut has modulus at most \(B_0\). Each cross-edge Taylor index contributes nonnegative degree to every scale that it crosses. Thus a nonzero jet term has total cross-edge degree at most

\[
T_k=(k-1)B_0.
\tag{11}
\]

This bound counts the actual finite charged jet. It does not truncate an original input-size sum. The sharper binary cut statement is that the total flow through one cut equals its prescribed positive charge and is at most \(B_0\); see the [charged cut formula](macdonald-affine-flow-cut-reciprocity-62.md).

Let

\[
M_{\boldsymbol n}=\sum_an_a^2,\qquad
E_{\boldsymbol n}=\sum_{a<b}n_an_b
=\frac{N^2-M_{\boldsymbol n}}2,
\tag{12}
\]

and set

\[
Q_k=P+N^2+D+T_k+3.
\tag{13}
\]

The original source has nome band \([-D,D]\). A cross Taylor term of total degree at most \(T_k\) has nome band in \([-T_k,T_k]\). The block kernels \(\mathcal K_{n_a}^+\) have only nonnegative nome degree. Consequently the physical window \(|\nu|\le P\), including (8), needs only total positive block-input degree through \(Q_k\). This range follows after the exact completed identity (5).

## Quantitative flag estimate

For a fixed ordered composition, denote its physical summand in (5), with the scalar (8), by \(\mathscr T_{\boldsymbol n}^G[f]\). Define

\[
\|A\|_{J;P,D}
=\sum_{b=-m}^{J}\sum_{d=0}^{D}\sum_{|\nu|\le P}
|[h^bp^\nu z^d]A|.
\tag{14}
\]

There is a constant \(C_L\), independent of the composition, such that

\[
\boxed{
\begin{aligned}
\log\bigl(1+\|\mathscr T_{\boldsymbol n}^G[f]\|_{J;P,D}\bigr)
\le{}&C_LN\log(N+2)+C N\sqrt{D+1}\\
&+C\bigl(E_{\boldsymbol n}+M_{\boldsymbol n}\bigr)\\
&+\log\binom{T_k+4E_{\boldsymbol n}}{4E_{\boldsymbol n}}
+\log\binom{Q_k+M_{\boldsymbol n}}{M_{\boldsymbol n}}.
\end{aligned}
}
\tag{15}
\]

The convention is \(\binom00=1\). The bound holds for both \(U\) and \(SU\).

Here is a direct proof. The original filter has Fourier coefficient norm at most \((2K+1)^{(N-1)/2}\), by Parseval and its unitary interval bound. On an inverse-polynomial normal circle, the entire original source window has coefficient norm at most \(\exp(CN\sqrt{D+1})\), with its full nome band retained. These estimates are applied before the charged Taylor operator; the filter is never evaluated at an uncontrolled hierarchical radius.

Each cross factor in (3) has four numerator factors and four geometric denominator factors. For \(E=E_{\boldsymbol n}\) cross pairs, taking absolute values of coefficients only after forming the exact jet bounds its total Taylor coefficient norm through degree \(T=T_k\) by

\[
2^{4E}\binom{T+4E}{4E},
\tag{16}
\]

up to a bounded factor from powers of \(x\) on the normal circle. All physical nome powers of those coefficients are retained. Similarly, the product of the positive-nome block kernels has \(M=M_{\boldsymbol n}\) numerator factors and \(M\) geometric denominator factors, so its coefficient norm through total degree \(Q=Q_k\) is bounded by

\[
2^M\binom{Q+M}{M}.
\tag{17}
\]

The remaining gauge bandwidth is at most \(B_0+T_k+Q_k\), which is polynomial in \(N\) for (9) and \(k\le N\). Expand each one-boson block by its ordinary Cauchy determinant. There are at most \(N\) cycle edges across all blocks. Their minimal-flow exponents are polynomially bounded in this finite gauge bandwidth, and their even-cycle poles have total order at most \(m\). Their complementary even-cycle and odd-cycle factors are regular.

Use one common circle

\[
|h|=\rho,
\qquad
\rho=
\frac{c_L}{\left(N^2+P+D+K+J+N(B_0+1)+2\right)^3}.
\tag{18}
\]

It controls all gauge exponents, the scalar \(x^{-N^2-M}\), and the powers of \(x\) in (16)–(17). After clearing at most \(m\) total poles, extraction of the whole requested window uses only the joint order \(J+m=O(N)\). It does not assign an independent \(O(N)\)-jet budget to every block. The common Cauchy factor and all normalized cycle sums therefore cost \(\exp(O_L(N\log(N+2)))\).

The single special-unitary geometric factor \((1-p)^{-1}\) adds only a polynomial coefficient count in (13). Combining these observations proves (15). The original scalar-residue weights \(w_j(Q_s)=(Q_s/2+1)_{j-1}/(j-1)!\), and their common factor \(-(-1)^{Q_s}p^{Q_s}/2\), also preserve the bound for \(|Q_s|\le LN^2\): they add \(O_L(N\log N)\) and a quadratic nome translation.

## Whole marked packet

Since \(T_k\le C_LkN^2\), \(Q_k\le C_L(k+1)N^2\), and both \(E_{\boldsymbol n}\) and \(M_{\boldsymbol n}\) are at most \(N^2\), the binomial bound in (15) implies

\[
\boxed{
\log\bigl(1+\|\mathscr T_{\boldsymbol n}^G[f]\|_{J;P,D}\bigr)
\le C_L\left[N\log(N+2)+N^2\log(k+2)\right].
}
\tag{19}
\]

There are \(\binom{N-1}{k-1}\) ordered compositions with \(k\) blocks. Hence the actual signed sum restricted to \(k\le k_*\) has the same upper bound with \(k\) replaced by \(k_*\), after changing the constant. In particular, fixed \(k_*\) has a finite quadratic upper envelope.

Taking every \(1\le k\le N\) in the exact assembly (5) gives the complete original-current estimate

\[
\boxed{
\log\left(1+\|\mathscr I_N^G[f]\|_{J;P,D}\right)
\le C_LN^2\log(N+2).
}
\tag{20}
\]

Every proper-face term has been included in (20). The bound is conservative because it takes absolute values between completed flags. It neither establishes a finite limiting quadratic rate nor controls the cancellations needed for the proposed entropy formula.

The analytic obligation from batch 61 has changed: the marked boundary identity itself is now proved, with exact inherited periods and full rank normalization. The remaining quantitative problem is to estimate the signed flag assembly in (5) more sharply than (16)–(19), while retaining the original source and filter. No unproved cluster-degree projection or missing contour correction is used in this formulation.
