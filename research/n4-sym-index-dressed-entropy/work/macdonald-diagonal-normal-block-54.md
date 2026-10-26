# Complete diagonal normal block

Date: 2026-10-27. Batch 54, from commit c04434d. The entire diagonal Hall–Littlewood deformation carrier has an exact finite composition sum on the physical curve. Its complete principal part, and every normal coefficient through any prescribed order \(J=O(N)\), have logarithmic coefficient cost \(O(N\log N)\) in the original quadratic nome window. This includes the physical special-unitary scalar and the scalar-residue weights.

The result sums all diagonal normal orders at once. It extends the vacuum and first-resolvent diagonal coefficients from the [covariant rank reduction](macdonald-covariant-euler-rank-reduction-53.md). The off-diagonal transition carrier, arbitrary first-mode filters, and the complete transverse source remain outside this result.

The [entry](../ENTRY.md) was reread in full, and the style-markdown skill is used. This is an analytic deduction, with no numerical calculation, scan, old rerun, or independent review.

## Finite composition formula

Retain the source-free diagonal carrier defined before physical specialization:
\[
D_N(x,y;\theta)
=\sum_{\ell(\lambda)\le N}
\frac{y^{|\lambda|}b_\lambda(\theta)}
{b_\lambda(x)(x;x)_{N-\ell(\lambda)}},
\qquad
b_\lambda(t)=\prod_{i\ge1}(t;t)_{m_i(\lambda)}.
\tag{1}
\]
The Hall–Littlewood decomposition gives
\[
\mathcal K_N[1](x,y;\theta)
=D_N(x,y;\theta)+O_N(x,y;\theta),
\tag{2}
\]
where \(O_N\) is the exact off-diagonal transition-square sum. Equation (1) is first interpreted for generic \(x,\theta\) and \(|y|<1\).

Let \(\operatorname{Comp}(r)\) denote the ordered compositions of \(r\) into positive parts. Set \(\operatorname{Comp}(0)=\{\varnothing\}\). For
\(\mathbf m=(m_1,\ldots,m_k)\in\operatorname{Comp}(r)\), define
\[
M_j=m_j+\cdots+m_k,\qquad
A(\mathbf m)=\sum_{j=1}^k\frac{m_j(m_j+1)}2.
\tag{3}
\]
Thus
\[
r=M_1>M_2>\cdots>M_k\ge1,\qquad
k\le r,\qquad A(\mathbf m)\le\frac{r(r+1)}2.
\tag{4}
\]

A partition of length \(r\) can be specified by its strictly increasing positive occupied part sizes
\[
1\le i_1<\cdots<i_k
\]
and their multiplicities \(m_1,\ldots,m_k\). For a fixed composition, write
\(i_j=j+t_1+\cdots+t_j\), with \(t_j\ge0\). Then
\[
\sum_{j=1}^k m_ji_j
=\sum_{j=1}^k M_j+\sum_{j=1}^k M_jt_j,
\]
so
\[
\sum_{1\le i_1<\cdots<i_k}
y^{\sum_jm_ji_j}
=\prod_{j=1}^k\frac{y^{M_j}}{1-y^{M_j}}.
\tag{5}
\]
Grouping (1) by this data yields the exact finite identity
\[
\boxed{
D_N(x,y;\theta)
=\sum_{r=0}^N\frac1{(x;x)_{N-r}}
\sum_{\mathbf m\in\operatorname{Comp}(r)}
\left[
\prod_{j=1}^k\frac{(\theta;\theta)_{m_j}}{(x;x)_{m_j}}
\right]
\prod_{j=1}^k\frac{y^{M_j}}{1-y^{M_j}}.
}
\tag{6}
\]
Empty products are one. There are exactly
\[
1+\sum_{r=1}^N2^{r-1}=2^N
\tag{7}
\]
summands. In particular, (6) proves that \(D_N\) is a rational function and specifies its continuation from the original chamber without an infinite partition sum.

## Physical specialization

Set
\[
x=-s,\qquad y=-s/p=x/p,\qquad
h=1-s^2,\qquad \theta=x^{-1}.
\tag{8}
\]
The occupation ratio in (6) simplifies exactly:
\[
\frac{(x^{-1};x^{-1})_m}{(x;x)_m}
=(-1)^m x^{-m(m+1)/2}.
\tag{9}
\]
Also, in the already continued rational expression,
\[
\frac{y^M}{1-y^M}
=-\frac1{1-y^{-M}}
=-\frac1{1-(p/x)^M}.
\tag{10}
\]
The numerator in (5) cancels every negative nome shift in this inversion. Therefore
\[
\boxed{
D_N^{\mathrm{phys}}(s,p)
:=D_N(-s,-s/p;-s^{-1})
=\sum_{r=0}^N\frac1{(x;x)_{N-r}}
\sum_{\mathbf m\in\operatorname{Comp}(r)}
\frac{(-1)^{r+k}x^{-A(\mathbf m)}}
{\prod_{j=1}^k(1-(p/x)^{M_j})},
\qquad x=-s.
}
\tag{11}
\]

Each summand has coefficient \(1\) or \(-1\), at most \(N-r\) zero-nome factors, and \(k\le r\) positive-nome factors. Its total number of denominator factors is at most \(N\). The fixed numerator exponent has magnitude at most \(N(N+1)/2\). There is no nome shift of size \(N^3\), and no source-degree replacement is involved.

The factors with zero nome degree are precisely \((x;x)_{N-r}\). At \(s=1\), their pole order is
\[
\left\lfloor\frac{N-r}{2}\right\rfloor.
\tag{12}
\]
For even \(N=2m\), the coefficient of \(h^{-m+d}\) can therefore receive a contribution only from \(r\le2d\). Formula (11), however, retains every \(r\) and hence the whole principal part, rather than a fixed-deficit truncation.

All operations in (6)–(11) concern a finite rational expression obtained in the original convergence chamber. No gauge contour is re-expanded after transport.

## Positive nome coefficient and normal coefficient

For a fixed composition, define
\[
\prod_{j=1}^k\frac1{1-t^{M_j}}
=\sum_{q\ge0}d_{\mathbf m}(q)t^q.
\tag{13}
\]
The suffix sums \(M_j\) are distinct positive integers. Thus \(d_{\mathbf m}(q)\) counts partitions of \(q\) using a specified subset of positive part sizes, and is bounded by the unrestricted partition number. The exact contribution of its \(p^q\) coefficient in (11) is
\[
\frac{(-1)^{r+k}d_{\mathbf m}(q)
x^{-A(\mathbf m)-q}}{(x;x)_{N-r}}.
\tag{14}
\]
In particular, its \(s\)-exponent depends on the nome coefficient through \(q\), with coefficient one.

A convenient elementary cumulative bound is
\[
\sum_{q=0}^Q d_{\mathbf m}(q)
\le \exp\!\bigl(C\sqrt{Q+1}\bigr).
\tag{15}
\]
Indeed, at \(t=e^{-\varepsilon}\), the logarithm of the unrestricted partition product is at most
\[
\sum_{j,k\ge1}\frac{e^{-\varepsilon jk}}k
\le \frac1{\varepsilon}\sum_{k\ge1}\frac1{k^2}.
\]
Multiplying by \(e^{\varepsilon Q}\) and taking
\(\varepsilon=(Q+1)^{-1/2}\) proves (15).

Put \(n=N-r\) and \(e=\lfloor n/2\rfloor\). The normalized zero-nome product
\[
F_n(h)=\frac{h^e}{(-s;-s)_n},
\qquad s=(1-h)^{1/2},
\tag{16}
\]
is analytic near \(h=0\). There are absolute constants \(c,C>0\) such that
\[
|F_n(h)|\le C^N
\quad\text{for}\quad |h|\le\frac{c}{N+1}.
\tag{17}
\]
For an even factor this uses \(h/[1-(1-h)^j]\), whose value at zero is \(1/j\); odd factors have nonzero constant term two. Consequently
\[
|[h^t]F_n(h)|\le C^N[C(N+1)]^t.
\tag{18}
\]

Up to an irrelevant sign, the numerator in (14) is
\[
(1-h)^{-(A(\mathbf m)+q)/2}.
\]
Its coefficients through order \(T\) are bounded by
\[
(1+A(\mathbf m)+q+T)^T.
\tag{19}
\]
For any requested normal order \(-\lfloor N/2\rfloor\le b\le J\), clearing the pole in (14) requires Taylor order at most \(J+N/2\). Equations (15), (18), and (19), summed over the \(2^N\) compositions, bound the complete normal jet. Large nome coefficients enter a finite-order binomial coefficient, rather than a radial exponential.

## Physical scalar and uniform block bound

For the full physical numerator parameter \(\theta=1/x\), the scalar conjugation factor is
\[
a_{\mathrm{phys}}(s,p)
=\frac{1-\theta y}{(1-x)(1-y)}
=\frac{p-1}{(1+s)(p+s)}.
\tag{20}
\]
This is the physical scalar, not the matched Euler scalar
\((1-xy)/[(1-x)(1-y)]\). Define the diagonal contributions to the physical source-free currents by
\[
\boxed{
\begin{aligned}
\mathscr D_N^U(h,p)
&=(-p)^{N^2}D_N^{\mathrm{phys}}(s,p),\\
\mathscr D_N^{SU}(h,p)
&=(-p)^{N^2-1}a_{\mathrm{phys}}(s,p)^{-1}
D_N^{\mathrm{phys}}(s,p).
\end{aligned}
}
\tag{21}
\]
Equivalently,
\[
\mathscr D_N^{SU}
=\frac{(1+s)(1+s/p)}{1-p}\,\mathscr D_N^U.
\tag{22}
\]
Thus the complete zero-source abelian inverse is retained. Its only additional nome denominator is \(1-p\), and it introduces no normal pole.

For \(N=2m\ge2\), \(P\ge0\), and an integer \(J\ge0\), there is an absolute \(C\) such that
\[
\boxed{
\begin{aligned}
\log\left(
1+
\sum_{b=-m}^{J}\sum_{|\nu|\le P}
\left|[p^\nu h^b]\mathscr D_N^G\right|
\right)
\le C\Bigl[
&(N+J+1)\log(2+N+J+P)\\
&+\sqrt{P+N^2+1}
\Bigr],
\qquad G=U,SU.
\end{aligned}
}
\tag{23}
\]
To apply the preceding bounds, take the conservative nome cutoff
\(Q=P+N^2+2\), which includes the explicit physical monomial and the abelian numerator. The extra geometric factor in (22) costs at most a polynomial in \(Q+1\), absorbed in (23). All remaining numerator exponents have magnitude \(O(N^2+Q)\). This proves (23) directly from (15), (18), and (19).

In particular, for every fixed \(L>0\),
\[
\boxed{
P\le LN^2,\quad J\le LN
\quad\Longrightarrow\quad
\sum_{b=-m}^{J}\sum_{|\nu|\le P}
\left|[p^\nu h^b]\mathscr D_N^G\right|
\le \exp\!\bigl(C_LN\log(N+2)\bigr).
}
\tag{24}
\]
This controls every polar coefficient and an entire linearly growing regular jet of the exact diagonal block. The original quadratic nome window has not been rescaled by \(N\).

## Complete scalar-residue weight

Let the scalar charge satisfy \(|q_N|\le LN^2\), and use the established weights
\[
w_j(q_N)=\frac{(q_N/2+1)_{j-1}}{(j-1)!},
\qquad 1\le j\le m.
\tag{25}
\]
Their sum of absolute values is bounded by
\(\exp(C_LN\log(N+2))\). Define the complete diagonal scalar residue
\[
\mathscr R_{N,q_N}^{G,\mathrm{diag}}
=-\frac{(-1)^{q_N}p^{q_N}}2
\sum_{j=1}^m
w_j(q_N)\,[h^{-j}]\mathscr D_N^G.
\tag{26}
\]
The common monomial enlarges the nome window by at most \(|q_N|\). Hence (24) gives
\[
\boxed{
\sum_{|\nu|\le LN^2}
\left|[p^\nu]\mathscr R_{N,q_N}^{G,\mathrm{diag}}\right|
\le \exp\!\bigl(C_LN\log(N+2)\bigr)
=\exp(o(N^2)).
}
\tag{27}
\]
The sum in (26) includes every pole order of the diagonal carrier.

## Exact remaining term

The splitting in (2) is an algebraic decomposition of the exact Hall–Littlewood carrier. At generic \(x,y\), its off-diagonal component begins at second order in
\[
\theta-x=x\kappa,\qquad
\kappa=\frac{h}{1-h}.
\tag{28}
\]
The diagonal block therefore contains the vacuum and complete first numerator-deformation coefficient already evaluated in batch 53, together with all its higher diagonal deformation coefficients. Equation (11) resums those coefficients without a normal truncation.

The exact source-free physical remainder is still
\[
(-p)^{N^2}O_N(-s,-s/p;-s^{-1})
\tag{29}
\]
for \(U(N)\), with the full scalar correction in (20) for \(SU(N)\). The off-diagonal transition sum is generally nonzero and may contribute to lower poles. Its cancellation or norm is not established by the diagonal estimate. Arbitrary polynomial filters and the full transverse source also require their multiplication carriers inside the original functional.

Thus the remaining source-free obstruction is specifically the off-diagonal Hall–Littlewood transition block. The full physical polar sum and the original entropy assertion remain unresolved.
