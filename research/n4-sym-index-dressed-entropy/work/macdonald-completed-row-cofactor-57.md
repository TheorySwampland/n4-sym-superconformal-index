# Completed row cofactor with an arbitrary insertion

Date: 2026-10-27. Batch 57, from commit 35a9ac0. The entire one-row Hall–Littlewood input sector, with an arbitrary finite Laurent insertion, is one derivative of a Cauchy determinant. Its permutation expansion consists of disjoint cycles with exactly one marked edge. Every Laurent monomial then has an explicit finite scalar continuation, with one positive-nome denominator and no input-size cutoff.

The formula applies coefficientwise to the complete physical source and retains the original filter. A separate bound controls this completed kernel by the Laurent coefficient norm of its insertion, at logarithmic cost \(O(N\log N)\) in the original quadratic windows. It does not itself bound that insertion norm for the full physical source.

The [entry](../ENTRY.md) was reread in full and the style-markdown skill is used. This continues the [complete row carrier](macdonald-complete-row-transition-block-54.md) and resolves the infinite-row completion required by the [batch-56 example](macdonald-full-source-operator-continuation-56.md). All results below are analytic deductions, with no numerical scan, old rerun, or independent review.

## Completed kernel

For \(U=(U_1,\ldots,U_N)\), let \(\operatorname{CT}_U\) denote the constant term in all eigenvalues, initially on unit circles in the defining chamber. Write
\[
\begin{aligned}
W_{N,x}(U)
&=\frac{\prod_{i\ne j}(1-U_i/U_j)}
{\prod_{i,j}(1-xU_i/U_j)},\\
\mathcal H_{N,x}^{(1)}[G]
&=\frac1{N!}\operatorname{CT}_U W_{N,x}(U)G(U),\\
C_q(U)_{ij}&=\frac1{1-qU_i/U_j},
\qquad \mathbf J_{ij}=1.
\end{aligned}
\tag{1}
\]
Thus \(\mathcal H^{(1)}\) includes the diagonal scalar \((1-x)^{-N}\). It is the one-boson functional used in the preceding row calculations.

For a symmetric Laurent polynomial \(F\), define
\[
\mathcal Q_N[F](x,y;\theta)
=(1-\theta)\sum_{r\ge1}y^r
\mathcal H_{N,x}^{(1)}
\left[F(U)P_{(r)}(U;\theta)P_{(r)}(U^{-1};\theta)\right].
\tag{2}
\]
The row input is selected before multiplying \(F\). The sum is initially coefficientwise in \(y\); no upper bound on \(r\) is imposed.

The row generating function gives
\[
P_{(r)}(U;\theta)
=\sum_{i=1}^N U_i^r A_i(U;\theta),
\qquad
A_i(U;\theta)
=\prod_{k\ne i}\frac{U_i-\theta U_k}{U_i-U_k},
\quad r\ge1.
\tag{3}
\]
Indeed, partial fractions of \(\prod_k(1-\theta tU_k)/(1-tU_k)\) have coefficients \((1-\theta)A_i\) at \(1/(1-tU_i)\); its constant polynomial part contributes no positive power of \(t\). Consequently the full row kernel is
\[
(1-\theta)\sum_{i,j}
A_i(U;\theta)A_j(U^{-1};\theta)
\frac{yU_i/U_j}{1-yU_i/U_j}.
\tag{4}
\]

At the actual parameter \(\theta=x^{-1}\), the completed functional is
\[
\boxed{
\mathcal Q_N[F](x,y;x^{-1})
=-\frac{x^{-N(N+1)/2}}{N!(1-x)}
\operatorname{CT}_U F(U)
\left.
\partial_\varepsilon
\det\!\left[
C_x(U)+\varepsilon\{x\mathbf J+(y-x)C_y(U)\}
\right]\right|_{\varepsilon=0}.
}
\tag{5}
\]
Equation (5) is first an identity for \(0<|x|,|y|<1\), and then an identity of the continued functions. It sums every input row size before continuation or estimation. It makes no assumption that \(F\), or the operator producing \(F\), is Gaussian.

The underlying cofactor relation is pointwise:
\[
W_{N,x}A_i(U;x^{-1})A_j(U^{-1};x^{-1})
=\frac{x^{1-N(N+1)/2}}{(1-x)^2}
\frac{1-xU_i/U_j}{U_i/U_j}
\operatorname{cof}_{ij} C_x(U).
\]
It follows either by deleting the indicated row and column in the Cauchy determinant, or from the pair cancellations below. Thus (5) also applies to individual nonsymmetric Laurent monomials, as needed when expanding a symmetric \(F\) into its coefficients.

## Mark cancellation and bordered determinant

The cancellation behind (5) is useful independently. For \(N\ge2\), set \(M=N-2\), use \(V\) for the unmarked alphabet, and introduce marked variables \(a,b\). Define
\[
\begin{aligned}
D(a,b;v)
&=\frac{(a-v)(v-b)}{(a-xv)(v-xb)}
=\frac{(1-v/a)(1-b/v)}
{(1-xv/a)(1-xb/v)},\\
K_y(a/b)
&=\frac{y(1-xa/b)}
{(1-xb/a)(1-ya/b)}.
\end{aligned}
\tag{6}
\]
In the diagonal term \(i=j\) of (4), every marked-to-bulk pair becomes exactly \(x^{-2}\). In an off-diagonal term \(i\ne j\), the corresponding pair products leave (6). Permutation symmetry therefore gives
\[
\boxed{
\begin{aligned}
\mathcal Q_N[F](x,y;x^{-1})
=x^{1-2N}\bigg[
&-\frac{y}{1-y}
\mathcal H_{N-1,x}^{(1)}
  [\operatorname{CT}_u F(V,u)]\\
&+\frac1{1-x}
\mathcal H_{M,x}^{(1)}
 \left[
 \operatorname{CT}_{a,b}
 F(V,a,b)K_y(a/b)\prod_{v\in V}D(a,b;v)
 \right]
\bigg].
\end{aligned}
}
\tag{7}
\]
In the first line \(V\) has \(N-1\) entries; in the second it has \(M\). The same formula without the second line holds for \(N=1\).

The two-mark term is a single bordered Cauchy minor. For \(C_x(v,w)=(1-xv/w)^{-1}\), put
\[
B_x(V;b,a)=
\begin{pmatrix}
C_x(V,V)&C_x(V,a)\\
C_x(b,V)&C_x(b,a)
\end{pmatrix}.
\]
The Cauchy determinant identity gives
\[
W_{M,x}(V)=x^{-M(M-1)/2}\det C_x(V,V),
\qquad
\prod_{v\in V}D(a,b;v)
=x^{-M}(1-xb/a)
\frac{\det B_x(V;b,a)}{\det C_x(V,V)}.
\tag{8}
\]
The ratio in the second identity is only a way of displaying an algebraic identity. Multiplying by the measure cancels its denominator, so no matrix inverse is required.

Substitution in (7) yields
\[
\begin{aligned}
\mathcal Q_N[F]
=x^{-N(N+1)/2}\bigg[
&-\frac{y}{(1-y)(N-1)!}
 \operatorname{CT}_{V,u}F(V,u)\det C_x(V,V)\\
&+\frac{y}{(1-x)(N-2)!}
 \operatorname{CT}_{V,a,b}
 F(V,a,b)\frac{1-xa/b}{1-ya/b}
 \det B_x(V;b,a)
\bigg].
\end{aligned}
\tag{9}
\]
Both determinants have size \(N-1\).

For a full \(N\times N\) Cauchy matrix, the diagonal cofactor is the first determinant in (9). The off-diagonal cofactor at row \(a\), column \(b\) is minus the second determinant, after placing the common alphabet first. Finally,
\[
\frac{y(1-xt)}{1-yt}
=x+\frac{y-x}{1-yt}
\tag{10}
\]
combines both terms into (5).

Before the bordered reduction, expanding the bulk determinant in (7) gives at most \(3N-4\) denominator edges: bulk permutation edges, two marked stars, and the reverse marked edge, together with the one \(y\)-edge. Zero-color directed cycles occur only in the bulk. Equation (8) is stronger: each bordered permutation has bulk cycles and one open path from \(b\) to \(a\). The \(y\)-edge closes that path. In (5), this is simply a full permutation with one marked edge.

## Exact cycle functional

Expanding the determinant derivative in (5) gives
\[
\sum_{\sigma\in\mathfrak S_N}\operatorname{sgn}(\sigma)
\sum_{i=1}^N
\left[x+\frac{y-x}{1-yU_i/U_{\sigma(i)}}\right]
\prod_{j\ne i}\frac1{1-xU_j/U_{\sigma(j)}}.
\tag{11}
\]
There are exactly \(N\) possible denominator edges in each term. Every component is a directed cycle. All unmarked cycles have edge parameter \(x\); the marked cycle has one edge parameter \(y\), together with the term in which that edge is cut.

This graph evaluates the constant term for any Laurent monomial. Let
\[
F(U)=U^\beta,\qquad
\beta=(\beta_1,\ldots,\beta_N)\in\mathbb Z^N.
\]
A cycle contributes zero unless the sum of its \(\beta_i\) is zero. On a balanced cycle \(C=(i_1,\ldots,i_\ell)\), with \(\sigma(i_j)=i_{j+1}\), define
\[
B_j=\sum_{r=1}^j\beta_{i_r},\qquad
m=\max_{0\le j\le\ell}B_j,\qquad
c_{i_j}=m-B_j,\qquad
S_C=\sum_{j=1}^\ell c_{i_j}.
\tag{12}
\]
Here \(B_0=B_\ell=0\). The vector \(c\) is the unique nonnegative cycle flow with minimum zero satisfying
\[
\beta_i+c_i-c_{\sigma^{-1}(i)}=0.
\]
Every nonnegative solution is \(c_i+r\), with \(r\ge0\). Hence an unmarked cycle contributes
\[
Z_C(\beta;x)=\frac{x^{S_C}}{1-x^\ell}.
\tag{13}
\]

For the marked cycle, let \(i\) be the marked edge and \(c=c_i\). The cut term in (11) is allowed precisely when \(c=0\). Combining it with the colored term gives the complete marked-cycle multiplier
\[
T_{C,i}(\beta;x,y)
=
\begin{cases}
\displaystyle
\frac{x^{S_C}y(1-x^\ell)}
     {1-x^{\ell-1}y},
&c=0,\\[6pt]
\displaystyle
\frac{x^{S_C-c}y^c(y-x)}
     {1-x^{\ell-1}y},
&c>0.
\end{cases}
\tag{14}
\]
Thus (5) is explicitly evaluated by multiplying (14) by (13) over the other cycles, summing \((\sigma,i)\) with the displayed signs and common scalar, and summing the Laurent coefficients of \(F\). There is no residual contour period in this finite-insertion formula.

The charge-balance condition and flow depend only on the cycle and monomial, not on a choice of starting vertex. In particular, (12) can be used with any cyclic ordering consistent with \(\sigma\).

## Physical continuation

Set
\[
x=-\sqrt{1-h},\qquad y=x/p.
\tag{15}
\]
Each marked-cycle denominator in (14) is continued as the complete scalar function and only then inverted:
\[
\frac1{1-x^{\ell-1}y}
=\frac1{1-x^\ell/p}
=-\frac{p\,x^{-\ell}}{1-px^{-\ell}}.
\tag{16}
\]
The complete multiplier becomes
\[
\boxed{
T_{C,i}^{\mathrm{phys}}
=-\frac{x^{S_C+1-\ell}}{1-px^{-\ell}}
\begin{cases}
1-x^\ell,&c=0,\\
p^{-c}(1-p),&c>0.
\end{cases}
}
\tag{17}
\]
This is the inherited continuation, with one positive-nome denominator.

More explicitly, let \(C_i\) be the cycle of \(\sigma\) containing the marked edge \(i\), write \(\ell_i=|C_i|\), and let \(S_\sigma=\sum_{C\in\sigma}S_C\). Then
\[
\boxed{
\begin{aligned}
\mathcal Q_N^{\mathrm{phys}}[U^\beta]
={}&\frac{x^{-N(N+1)/2}}{N!(1-x)}
\sum_{\sigma\in\mathfrak S_N}\operatorname{sgn}(\sigma)
\mathbf1_{\{\beta\ {\rm balanced\ on\ every\ cycle}\}}
\sum_{i=1}^N
x^{S_\sigma+1-\ell_i}\\
&\quad\times
\frac{A_{c_i,\ell_i}(p,x)}{1-px^{-\ell_i}}
\prod_{\substack{C\in\sigma\\C\ne C_i}}
\frac1{1-x^{|C|}},\\
A_{0,\ell}(p,x)&=1-x^\ell,\qquad
A_{c,\ell}(p,x)=p^{-c}(1-p)\quad(c>0).
\end{aligned}
}
\tag{18}
\]
The unmarked even cycles are the only possible scalar-wall poles. Each summand has pole order at most
\[
\left\lfloor\frac{N-\ell_i}{2}\right\rfloor
\le\left\lfloor\frac{N-1}{2}\right\rfloor.
\tag{19}
\]
This supplies the row case of the input-length filtration directly after the infinite input-size completion.

The inherited prescription matters even before the full cycle evaluation. For fixed \(|x|<1\), crossing \(|y|=1\) in (7) moves the pole \(a=b/y\) through the ordinary \(a\)-circle. In the local chamber
\[
1<|y|<|x|^{-1},
\]
the inherited two-mark constant term equals the ordinary two-mark torus integral plus
\[
\frac{y-x}{1-xy}\,
\operatorname{CT}_b
F(V,b/y,b)\prod_{v\in V}D(b/y,b;v).
\tag{20}
\]
The sign follows from the residue \(-(y-x)/(1-xy)\) of \(K_y(a/b)\,da/a\). Equation (20) is not a global physical-torus rule: its remaining \(b\)-period inherits its own continuation. For example, the denominators \(b-xyv\) and \(v-xb\) can pinch at \(x^2y=1\). The cycle formula (18) completes all such scalar periods at once and avoids discarding their contributions.

## Completed kernel bound

The exact continuation has a useful bound independent of the size of the original input row. Assume \(\sum_i\beta_i=0\), and put
\[
B=\frac12\sum_i|\beta_i|.
\]
For every balanced cycle,
\[
0\le c_i\le B_C,\qquad
S_C\le |C|B_C,\qquad
B_C=\frac12\sum_{i\in C}|\beta_i|,
\]
so
\[
c_i\le B,\qquad S_\sigma\le NB.
\tag{21}
\]
In particular, the internal nome translation in (18) is no worse than \(-B\). A long zero-color path can enlarge an \(x\)-exponent by \(NB\), but cannot turn this into a nome translation of that size.

There is an absolute constant \(C\) such that, for \(N\ge1\), \(P,J\ge0\),
\[
\boxed{
\sum_{q=-B}^{P}
\sum_{b=-\lfloor(N-1)/2\rfloor}^{J}
\left|
[p^q h^b]\mathcal Q_N^{\mathrm{phys}}[U^\beta]
\right|
\le
\exp\!\left[
C(N+J+1)\log(N+B+P+J+2)
\right].
}
\tag{22}
\]
If the total charge is nonzero, the functional vanishes.

To prove this, expand the sole positive-nome factor in (18). Only exponents \(k\le P+B+1\) are required. Every resulting monomial in \(x\) has exponent of magnitude at most \(C N(N+B+P+1)\). Each term has at most \(N\) zero-color scalar factors, and clearing its even-cycle poles requires at most \(\lfloor(N-1)/2\rfloor\) additional normal orders.

For an integer exponent \(a\),
\[
\left|[h^t]x^a\right|
=\left|\binom{a/2}{t}\right|
\le(1+|a|+t)^t.
\]
After extracting the powers of \(h\) from the even factors, the remaining inverse scalar factors have coefficient bound \(C^N(CN)^t\). This follows on \(|h|\le c/(N+1)\) from the units \((1-(1-h)^{\ell/2})/h\) for even \(\ell\), and \(1+(1-h)^{\ell/2}\) for odd \(\ell\). Convolution through \(t\le J+\lfloor(N-1)/2\rfloor\) gives (22). The at most \(N!\,N\) marked permutations cost only \(N\) after the normalization \(1/N!\); the finite nome sum and the two-term numerators are absorbed into the same bound.

By linearity, a Laurent polynomial with charge support \(B\) satisfies (22) multiplied by its Laurent coefficient norm. If \(B,P=O(N^2)\) and \(J=O(N)\), the completed kernel therefore costs \(\exp(O(N\log N))\). This is a bound on the exact completed functional as an operator on that coefficient norm. The norm of the physical source itself must still be estimated with its actual cancellations retained.

## Full source and physical scalar

The entire physical source is
\[
\mathcal S^G(U)
=\exp\left(\sum_{n\ge1}\frac{\delta_n}{n}\chi_n^G(U)\right),
\qquad
\delta_n
=\frac{z^n(1-x^n)(1+p^n)(1-x^np^{-n})}{1-(xz)^n},
\tag{23}
\]
where \(\chi_n^U=p_n(U)p_{-n}(U)\) and \(\chi_n^{SU}=\chi_n^U-1\). Every coefficient of \(z\) is a finite Laurent polynomial in \(U\), \(p\), and \(x\). Therefore (5), (14), and (18) apply coefficientwise to all orders of
\[
F(U)=f(X_N(U))\mathcal S^G(U),
\]
with the original finite polynomial \(f\). The original source degree is unchanged. No finite input-size cutoff or total symmetric-function degree cutoff appears.

The physical row currents are exactly
\[
\begin{aligned}
\mathcal I_{N,\mathrm{row}}^U[f]
&=(-p)^{N^2}
  \mathcal Q_N^{\mathrm{phys}}[f(X_N)\mathcal S^U],\\
\mathcal I_{N,\mathrm{row}}^{SU}[f]
&=(-p)^{N^2-1}
  \frac{(1+s)(p+s)}{p-1}
  \mathcal Q_N^{\mathrm{phys}}[f(X_N)\mathcal S^{SU}],
\qquad s=\sqrt{1-h}.
\end{aligned}
\tag{24}
\]
The scalar source subtraction in \(\mathcal S^{SU}\) and the full physical abelian inverse are both present. Scalar-residue weights act after normal extraction exactly as before:
\[
w_j(q_N)=\frac{(q_N/2+1)_{j-1}}{(j-1)!},
\]
with their common nome factor retained. Their \(\exp(O(N\log N))\) cost in the original quadratic charge window does not alter the completed kernel estimate.

Equations (18) and (24) are an actual infinite-size, full-source completion of the row family. The source-specific estimate is developed separately in the [complete row full-source bound](macdonald-complete-row-full-source-bound-57.md), using the signed source contraction on the zero-color paired cycles. The present note leaves that contraction intact and does not substitute a raw Laurent norm for the physical source bound.

## Refined length lead

A possible extension starts from Betea, Wheeler, and Zinn-Justin, [*Refined Cauchy/Littlewood identities and six-vertex model partition functions: II*, Corollary 2, equation (51)](https://arxiv.org/pdf/1405.7035). With \(m_0=N-\ell(\lambda)\), its exact normalization is
\[
\sum_\lambda (u;\theta)_{m_0}\,
y^{|\lambda|}b_\lambda(\theta)
P_\lambda(U;\theta)P_\lambda(U^{-1};\theta)
=
\frac{\prod_{i,j}(1-\theta yU_i/U_j)}
{y^{N(N-1)/2}\Delta(U)\Delta(U^{-1})}
\det[C_y-uC_{\theta y}].
\tag{25}
\]
The zero-part weight starts at \((1-u)\), so it is \(\prod_{j=0}^{m_0-1}(1-u\theta^j)\).

Coefficient \(u^{N-r}\) selects lengths \(\ell\le r\), with coefficient
\[
(-1)^{N-r}\theta^{(N-r)(N-r-1)/2}
\begin{bmatrix}N-\ell\\N-r\end{bmatrix}_{\theta}.
\tag{26}
\]
These weights are triangular in length, and the diagonal is a nonzero monomial.

Multiplying (25) by the one-boson measure leaves the prefactor
\[
y^{-N(N-1)/2}
\prod_{i,j}\frac{1-\theta yU_i/U_j}{1-xU_i/U_j}.
\tag{27}
\]
It does not cancel merely because \(\theta=x^{-1}\); cancellation would require \(y=x^2\). The identity therefore provides a normalized higher-minor starting point, while its remaining prefactor and full-source continuation still need a separate treatment.
