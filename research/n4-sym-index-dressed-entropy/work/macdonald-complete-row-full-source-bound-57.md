# Complete row full-source bound

Date: 2026-10-27. Batch 57, from 35a9ac0. The entire one-row Hall–Littlewood input sector now has an actual continued coefficient bound with the full transverse source through its original quadratic cutoff, the original bounded polynomial filter, every polar order, and \(O(N)\) regular normal jets. The infinite input-size sum is completed before physical nome extraction.

The completion costs \(\exp(O(N\log N))\). On a polar layer \(h^{-j}\), the remaining source cost is \(\exp(O((N-2j+1)\sqrt D))\), where \(D\) is the original source cutoff. In particular, all sublinear deficits from the highest pole have subquadratic logarithmic cost for this complete family. The entire row principal part has a finite quadratic bound; no subquadratic bound for its lowest polar layers or for all other short-input families is asserted.

The [completed row cofactor](macdonald-completed-row-cofactor-57.md) supplies the exact signed continuation. The [entry](../ENTRY.md) was reread in full and the style-markdown skill is used. This is an analytic deduction, with no numerical scan, old rerun, or independent review.

## Physical current and bound

Let \(N=2m\), and keep

\[
x=-s=-\sqrt{1-h},\qquad y=x/p,\qquad
X_N(U)=p_1(U)p_{-1}(U).
\tag{1}
\]

Let \(\mathcal Q_N[F]\) be the completed row-input functional

\[
\mathcal Q_N[F](x,y;x^{-1})
=(1-x^{-1})\sum_{r\ge1}y^r
\mathcal H_{N,x}^{(1)}
\bigl[F(U)P_{(r)}(U;x^{-1})P_{(r)}(U^{-1};x^{-1})\bigr],
\tag{2}
\]

continued as a whole from its defining chamber. The row input is selected before the insertion \(F\) is multiplied. The full physical source is

\[
\mathcal S^G
=\exp\!\left(\sum_{n\ge1}\frac{\delta_n}{n}\chi_n^G\right),
\qquad
\delta_n
=\frac{z^n(1-x^n)(1+p^n)(1-x^np^{-n})}{1-(xz)^n},
\tag{3}
\]

where
\(\chi_n^U=p_n(U)p_{-n}(U)\) and
\(\chi_n^{SU}=\chi_n^U-1\).
The exact physical row currents are

\[
\begin{aligned}
\mathscr Q_N^U[f]
&=(-p)^{N^2}\mathcal Q_N^{\rm phys}[f(X_N)\mathcal S^U],\\
\mathscr Q_N^{SU}[f]
&=(-p)^{N^2-1}\frac{(1+s)(p+s)}{p-1}
\mathcal Q_N^{\rm phys}[f(X_N)\mathcal S^{SU}].
\end{aligned}
\tag{4}
\]

Thus both the full physical scalar and the scalar source subtraction are retained.

Fix \(L>0\). Suppose

\[
\deg f\le K\le LN^2,\qquad
\sup_{0\le t\le N^2}|f(t)|\le1,
\qquad
P,D\le LN^2,\qquad J\le LN.
\tag{5}
\]

The original central and diffuse Bernstein filters, with their normalized first-mode marks, satisfy this condition at their original total degree. For every \(1\le j\le m-1\),

\[
\boxed{
\sum_{d=0}^{D}\sum_{|\nu|\le P}
\left|[p^\nu z^d h^{-j}]\mathscr Q_N^G[f]\right|
\le
\exp\!\left[
C_L\{N\log(N+2)+(N-2j+1)\sqrt{D+1}\}
\right],
\quad G=U,SU.
}
\tag{6}
\]

The whole principal part and the specified regular jets satisfy

\[
\boxed{
\sum_{b=-(m-1)}^{J}\sum_{d=0}^{D}\sum_{|\nu|\le P}
\left|[p^\nu z^d h^b]\mathscr Q_N^G[f]\right|
\le
\exp\!\left[
C_L\{N\log(N+2)+(N+1)\sqrt{D+1}\}
\right].
}
\tag{7}
\]

There is no row contribution at \(h^{-m}\). Neither theorem truncates the source to its first coefficient or bounds the input row size.

For the layer \(j=m-a\), equation (6) reads

\[
\log\!\left(
1+\sum_{d=0}^{D}\sum_{|\nu|\le P}
\left|[p^\nu z^d h^{-m+a}]\mathscr Q_N^G[f]\right|
\right)
\le C_L\{N\log(N+2)+(2a+1)\sqrt{D+1}\}.
\tag{8}
\]

Consequently \(a=o(N)\) and \(D=O(N^2)\) give \(o(N^2)\) logarithmic cost for this entire row-input family.

## The completed marked cycle

The companion cofactor identity is

\[
\mathcal Q_N[F]
=-\frac{x^{-N(N+1)/2}}{N!(1-x)}
\operatorname{CT}_U F(U)
\left.
\partial_\varepsilon
\det\!\left(C_x+\varepsilon\{x\mathbf J+(y-x)C_y\}\right)
\right|_{\varepsilon=0},
\tag{9}
\]

where \(C_q(U)_{ij}=(1-qU_i/U_j)^{-1}\) and \(\mathbf J_{ij}=1\). Every determinant term is a permutation with one marked edge. All its other components are ordinary zero-color cycles.

For a balanced Laurent monomial on a cycle \(C\), let \(c_e\ge0\) be its unique flow with minimum zero, and put
\(S_C=\sum_{e\in C}c_e\). If
\(B=\frac12\sum_i|\beta_i|\) is the total positive monomial charge, then

\[
c_e\le B,\qquad \sum_C S_C\le NB.
\tag{10}
\]

An unmarked cycle of length \(\ell\) has multiplier
\(x^{S_C}/(1-x^\ell)\).
For the marked cycle, let \(c\) be the flow on its marked edge. Its fully continued physical multiplier is

\[
\boxed{
T_{C}^{\rm phys}
=-\frac{x^{S_C+1-\ell}}{1-px^{-\ell}}
\begin{cases}
1-x^\ell,&c=0,\\
p^{-c}(1-p),&c>0.
\end{cases}
}
\tag{11}
\]

The cut-edge and colored-edge terms have been combined before the scalar denominator is inverted. Formula (11), rather than a fresh torus at \(|y|>1\), is the continued operator. It has exactly one positive-nome denominator, is holomorphic in \(h\) coefficientwise in the physical nome, and has internal nome translation no worse than \(-B\).

For insertion charge \(B=O(N^2)\), physical nome window \(P=O(N^2)\), and \(O(N)\) normal orders, all completed cycle multipliers have coefficient cost \(\exp(O(N\log N))\). Indeed, only \(O(N^2)\) terms of the single geometric factor in (11) are needed. Their \(x\)-exponents are \(O(N^3)\), and extracting \(O(N)\) normal coefficients costs only

\[
\left|[h^t]x^b\right|
=\left|\binom{b/2}{t}\right|
\le(1+|b|+t)^t.
\tag{12}
\]

The companion note gives this estimate for the entire completed kernel. The proof below retains additional source cancellation before using it.

## Polar selection on unmarked cycles

For an unmarked even cycle \(C\) of length \(\ell\), use the exact operator split

\[
\mathcal P_C(s)
=\frac{\mathcal D_C}{1-s^\ell}+\mathcal H_C(s),
\qquad
\mathcal D_CF
=\operatorname{CT}_u
F\big|_{U_{i_r}=(-1)^ru}.
\tag{13}
\]

Here \(\mathcal H_C\) is holomorphic at \(h=0\); on a balanced monomial its multiplier is
\((-1)^{S_C}(s^{S_C}-1)/(1-s^\ell)\).
Odd unmarked cycles are holomorphic. The marked operator (11) is also holomorphic, so only the selected singular terms from (13) can provide a normal pole.

If \(A\) is the set of selected unmarked even cycles, a contribution to \(h^{-j}\) requires

\[
|A|\ge j.
\tag{14}
\]

The selected alternating cycles use
\(\sum_{C\in A}|C|\) letters. Let

\[
R=N-\sum_{C\in A}|C|.
\]

Then

\[
\boxed{R\le N-2j.}
\tag{15}
\]

These are actual alternating-cycle evaluations in the continued cofactor representation. No assumption about a typical eigenvalue configuration or an input-degree cutoff is used.

Before taking the selected center constant terms, write the evaluated alphabet as the remaining \(R\) letters \(W\), together with the alternating cycles. For every odd \(n\),

\[
p_n(U)=p_n(W),
\qquad
\chi_n^U(U)=p_n(W)p_{-n}(W).
\tag{16}
\]

For even \(n\), the total absolute multiplicity of the evaluated trace remains at most \(N\). In the gauge Laurent coefficient norm, therefore,

\[
\|\chi_n^G\|_1
\le
\begin{cases}
R^2+1,&n\ {\rm odd},\\
N^2+1,&n\ {\rm even},
\end{cases}
\qquad G=U,SU.
\tag{17}
\]

The added one includes the exact special-unitary scalar subtraction. Taking the center constant terms is a contraction of this coefficient norm.

## Full paired-source estimate

The even source coefficient contains the factor
\(1-x^n=1-(1-h)^{n/2}\).
This cancellation must be retained before a normal coefficient is extracted. Let

\[
\epsilon=\frac{R+1}{\sqrt{D+1}},
\qquad r=e^{-\epsilon},
\qquad
|h|\le\rho\le\frac{c}{N^2(D+1)},
\tag{18}
\]

where \(c>0\) is a sufficiently small absolute constant. On this disk,
\(|x|\le e^{C\rho}\), and the \(p\)-coefficient norm of the source letters is bounded by

\[
\|\delta_n\|_{p,1}
\le
\begin{cases}
\displaystyle
C\frac{e^{-c_1n\epsilon}}{1-e^{-c_1n\epsilon}},
&n\ {\rm odd},\\[6pt]
\displaystyle
C n\rho\frac{e^{-c_1n\epsilon}}{1-e^{-c_1n\epsilon}},
&n\ {\rm even}.
\end{cases}
\tag{19}
\]

This notation denotes the weighted sum of the source coefficients at \(|z|=r\), after summing absolute Laurent coefficients in \(p\). For example,
\(\|\,(1+p^n)(1-x^np^{-n})\,\|_{p,1}\le2(1+|x|^n)\).
For even \(n\), the remaining signed scalar factor is estimated as
\(|1-x^n|\le Cn\rho e^{Cn\rho}\).
It is not replaced by \(1+|x|^n\).

The elementary sums

\[
\sum_{n\ge1}\frac1{n(e^{n\epsilon}-1)}
\le\frac{C}{\epsilon},
\qquad
\sum_{n\ge1}\frac1{e^{n\epsilon}-1}
\le\frac{C}{\epsilon^2}
\tag{20}
\]

hold for every \(\epsilon>0\). Apply (17)–(20) to the exponential (3), using submultiplicativity of the Laurent coefficient norm. The result is

\[
\sum_{d\ge0}r^d
\left\|[z^d]\mathcal S^G(U_{\rm paired},W)\right\|_{p,U,1}
\le
\exp\!\left[
C\frac{R^2+1}{\epsilon}
+C\frac{\rho(N^2+1)}{\epsilon^2}
\right].
\tag{21}
\]

The second exponent is bounded by an absolute constant under (18). Removing the source radius through the original cutoff \(D\) costs at most \(r^{-D}\). Therefore

\[
\boxed{
\sum_{d=0}^{D}
\left\|[z^d]\mathcal S^G(U_{\rm paired},W)\right\|_{p,U,1}
\le
\exp\!\left[C(R+1)\sqrt{D+1}\right]
\quad (|h|\le\rho).
}
\tag{22}
\]

All source degrees through \(D\) are present. The estimate is uniform on the complex normal circle and uses the full denominator \(1-(xz)^n\). It is not a wall-value replacement.

## Original filter and charge support

On the paired alphabet,
\(X_N=X_R(W)\).
On the remaining unit torus,
\(0\le X_R\le R^2\le N^2\), so (5) gives
\(|f(X_R)|\le1\).
The polynomial is rotation-invariant and has coordinate bandwidth at most \(K\). Parseval and Cauchy–Schwarz in \(R-1\) independent circle variables give

\[
\boxed{
\|f(X_R)\|_{U,1}
\le(2K+1)^{(R-1)_+/2}.
}
\tag{23}
\]

For \(R=0,1\), it is a constant of modulus at most one. Thus the literal signed filter has only \(O(N\log N)\) coefficient cost after the actual paired restriction, despite its original quadratic degree.

Combining (22) and (23), before or after the selected center constant terms, gives

\[
\sum_{d=0}^{D}
\left\|[z^d]\mathcal D_A
\bigl(f(X_N)\mathcal S^G\bigr)\right\|_{p,U,1}
\le
(2K+1)^{(R-1)_+/2}
\exp\!\left[C(R+1)\sqrt{D+1}\right].
\tag{24}
\]

Every original source coefficient \(z^d\) has nome support in \([-d,d]\) and total positive gauge charge at most \(d\). Multiplication by the degree-\(K\) filter gives charge at most

\[
B\le K+D.
\tag{25}
\]

Substituting and taking center constant terms cannot enlarge that charge bound.

## Normal and physical coefficient extraction

Choose, for example,

\[
\mathcal B=N^2+P+D+K+J+2,\qquad
\rho=\frac{c}{\mathcal B^3}.
\tag{26}
\]

This radius satisfies (18) for every \(R\). It also bounds the powers of \(x\) occurring in the completed multipliers, including the cubic exponents from (10)–(12).

After the physical monomial in (4), the source translations \([-D,D]\), and the internal translation \(c\le B\), only

\[
0\le q\le P+N^2+K+2D+3
\tag{27}
\]

from the positive-nome denominator in (11) can contribute. This remains a quadratic window. The special-unitary inverse adds the single scalar factor \(1/(1-p)\), a fixed-degree numerator, and no normal pole.

On the circle (26), each cleared even-cycle factor
\(h/(1-s^\ell)\) is bounded by an absolute constant. Every odd-cycle inverse is bounded. A regular remainder in (13) has multiplier bounded by \(C(1+B)\), using \(S_C\le |C|B\) and \(\rho S_C\ll1\). The marked operator, after the finite positive-nome expansion (27), has only polynomial cost in \(\mathcal B\). All these estimates hold for the continued operators themselves.

For a term with \(a=|A|\) singular cycle choices, normal extraction at \(h^{-j}\) costs at most \(\rho^{-(a-j)}\) after clearing its \(a\) poles. There are at most \(2^{N/2}\) cycle choices, and the \(N!N\) marked permutations cost only \(N\) after the factor \(1/N!\) in (9). Altogether the normal, cycle, and nome extraction contributes

\[
\exp\!\left[C_LN\log(N+2)\right].
\tag{28}
\]

Use (24) with \(R\le N-2j\) from (15). Equations (23), (27), and (28) prove (6).

For the full principal part and regular jets, the completed expression has pole order at most \(m-1\). Apply the same bounds without requiring any paired selection, so \(R=N\). Clearing the poles and extracting through \(J\) costs at most \(\rho^{-(m-1+J)}\), again of the form (28). This proves (7). The physical special-unitary scalar and its exact source subtraction were included throughout.

Finally, for \(|Q_s|\le LN^2\), every scalar-residue weight and its common monomial are

\[
w_j(Q_s)=\frac{(Q_s/2+1)_{j-1}}{(j-1)!},
\qquad
-\frac12(-1)^{Q_s}p^{Q_s}.
\tag{29}
\]

Their total variation is \(\exp(O_L(N\log N))\), and the nome translation remains quadratic. They preserve the bounds (6)–(8), with the constant enlarged as needed.

## Scope

This is a bound for the actual complete row-input family with the full original source and filter. The cofactor completion removes the infinite input-size obstruction for this family; the source estimate uses its exact paired-cycle cancellation and keeps the physical normal neighborhood.

For \(D=O(N^2)\), the full row principal part has logarithmic cost \(O(N^2)\), while every sublinear-deficit band in (8) has \(o(N^2)\) cost. Input partitions with two or more rows are still outside this completed-family theorem, except for the previously established diagonal and holomorphic sectors. A signed bound for all surviving short inputs, and the original entropy assertion, remain unresolved.
