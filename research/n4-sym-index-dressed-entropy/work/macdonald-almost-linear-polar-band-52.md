# Almost-linear polar band with the complete source

Date: 2026-10-27. Batch 52, from 8e830f4. The prescribed controlled depth-one polar band expands from \(N^{2/3}/\log N\) to \(N/\log N\). More generally, every prescribed cutoff \(B_N=o(N/\sqrt{\log N})\) has subquadratic logarithmic coefficient cost. This includes the complete transverse source, the scalar baseline, both physical gauge groups, the original central or diffuse filter, and the common scalar-residue weights.

The new ingredient is the exact [affine flow-face reciprocity identity](macdonald-flow-face-reciprocity-52.md). It uses the actual zero-color permutation graph to eliminate the cubic deficit cost from the previous estimate. The [entry](../ENTRY.md) was reread in full and the style-markdown skill is used. No numerical computation, scan, old calculation, or independent review was used.

## Uniform deficit estimate

Retain

\[
N=2m,\quad t=-s/p,\quad u=p^2,\quad h=1-s^2,\quad q=-sz,
\quad 0\le d<m.
\]

For \(G=U,SU\), let

\[
\mathcal L^G_{N,m-d}(f)
=[h^{-(m-d)}]\mathcal I_N^G[f(X_N)],
\qquad
\|F\|_{P,D}
=\sum_{a=0}^{D}\sum_{|\nu|\le P}|[p^\nu z^a]F|.
\tag{1}
\]

All currents and normal coefficients use the defining-chamber continuation. For a finite polynomial \(f\) of degree at most \(k\), put

\[
M_d(f)=\sup_{0\le X\le(2d)^2}|f(X)|\quad(d\ge1),
\qquad M_0(f)=|f(0)|.
\tag{2}
\]

There is an absolute constant \(C\), independent of the displayed parameters, such that

\[
\boxed{
\|\mathcal L^G_{N,m-d}(f)\|_{P,D}
\le M_d(f)
\exp\!\left(
C\left[
(d+1)^2\log(2+N+P+D+k)
+(d+1)\sqrt{D+1}
\right]\right).
}
\tag{3}
\]

The scalar baseline is included. If \(M_d(f)=0\), the insertion vanishes on every relevant residual alphabet and the left side is zero. The complete \(SU(N)\) abelian inverse remains inside the finite normal extraction, including empty-core terms.

## Flow cost and exact window shift

The [fixed-deficit assembly](macdonald-fixed-deficit-polar-reduction-50.md) and its [structured budget](macdonald-quantitative-deficit-budget-51.md) supply graphs with

\[
V\le 2d+1,\qquad E\le4d^2+3d+1,\qquad
J,L\le2(d+1).
\tag{4}
\]

An isolated vertex may be added for a scalar graph. Every zero-color edge belongs to the unmodified permutation-cycle graph. The colored geometric factors have nome exponent \(-1\), after factoring the sparse squared-ratio denominators. Parallel colored occurrences are allowed. The scalar \(1/(1-p)\) can be rewritten as \(-p^{-1}/(1-p^{-1})\), retaining its explicit unit shift.

For a monomial input \(p^\alpha s^\eta W^{-\beta}\), write \(K=\|\beta\|_1\). The new reciprocity identity partitions the affine flow set into distinct pieces indexed by a bounded removed flow \(a\) and the support \(S\) of its terminal circulation. The bounds are

\[
U_{\rm flow}=\frac{(V-1)K}{2},
\qquad
\#\{(a,S)\}\le2^E\binom{U_{\rm flow}+E}{E}.
\tag{5}
\]

This counts distinct pieces, rather than all possible removal histories. Cone reciprocity reverses every edge weight in every piece along one common rational identity. Colored flow then has positive nome degree. Only the window

\[
\boxed{Q_{\rm flow}=P+|\alpha|+U_{\rm flow}}
\tag{6}
\]

is needed. At a fixed colored flow of degree at most \(Q_{\rm flow}\), the zero-color graph consists of disjoint paths and cycles. Its minimal total flow is at most \(VQ_{\rm flow}\); the remaining flow is one free nonnegative integer per cycle.

The resulting cycle factors are \(1/[1-(-s)^{-\ell}]\). After their even-cycle poles are cleared, only \(J+V\) normal Taylor orders can be required. The complete numerator has \(s\)-exponent at most

\[
|\eta|+L U_{\rm flow}+(L+V)Q_{\rm flow}.
\tag{7}
\]

Thus the flow theorem gives

\[
\log\!\left(1+\sum_{|\nu|\le P}|[p^\nu h^b]T_\beta|\right)
\le C(E+V+J+1)\log\mathcal R,
\quad |b|\le J,
\tag{8}
\]

with

\[
\mathcal R=2+P+|\alpha|+|\eta|+K+E+V+J+L.
\tag{9}
\]

In the physical assembly, the coefficient bands obey

\[
|\alpha|,|\eta|\le C(N^2+D+d^2+1),
\qquad K\le C(k+D+d^2+1).
\tag{10}
\]

Here the physical monomial \(p^{N^2-n^2}\), the original-rank power of \(s\), and the \(SU(N)\) scalar shift have already been included. In particular, the actual post-reciprocity nome cutoff satisfies

\[
Q_{\rm flow}\le P+
C\left[N^2+D+d^2+1+(d+1)(k+D+d^2+1)\right].
\tag{11}
\]

Equations (7) and (11) are polynomial enlargements inside the logarithm in (8), so

\[
\log\mathcal R\le C\log(2+N+P+D+k).
\tag{12}
\]

No transverse degree is transferred into a larger source window.

## Complete source and assembly

The finite coefficient of each original source degree \(a\le D\) is passed through (8), then its Laurent coefficient norm is summed. The complete source estimate therefore remains

\[
\sum_{a=0}^{D}
\|[z^a]\mathcal B_n^G\|_{\ell^1(p,s,W)}
\le
\exp\!\left(C(d+1)\sqrt{D+1}\right),
\tag{13}
\]

with the original \(D\). It is not evaluated at the larger nome cutoff (11). This is also valid for the full abelian inverse.

The sparse paired-dressing jets, active-center multiplicities, cycle types, regular-cycle expansion, original filter coefficient conversion, and scalar normal units retain their established costs. Their total logarithm is bounded by

\[
C\left[(d+1)^2+(d+1)\log(2+N+D+k+d)\right].
\tag{14}
\]

The remaining normal extraction acts on intact zero-color factors, so it does not create parallel zero-color edges. The exact core permutation normalization cancels the permutation count. Combining (4), (8), and (12)--(14) proves (3). The case \(d=0\) is the explicit complete highest coefficient.

## Weighted prescribed band

Fix \(L_*>0\), suppose

\[
P,D,k,|Q_s|\le L_*N^2,
\qquad M_d(f)\le1
\quad(0\le d\le B_N),
\tag{15}
\]

and take an integer cutoff \(B_N<m\). Then

\[
\log\!\left(1+\sum_{d=0}^{B_N}
\|\mathcal L^G_{N,m-d}(f)\|_{P,D}\right)
\le C_{L_*}\left[
(B_N+1)^2\log(N+2)+(B_N+1)N+\log(N+2)
\right].
\tag{16}
\]

The original central and diffuse filters with any nonnegative first-mode mark obey \(M_d(f)\le1\) for \(2d<N\). Their degree is the original degree \(K_{\rm filter}+r\); no replacement of the filter or fixed-degree limit is used.

The physical scalar-residue weights are

\[
w_j(Q_s)=\frac{(Q_s/2+1)_{j-1}}{(j-1)!},
\qquad
\sum_{j=1}^{m}|w_j(Q_s)|
\le \exp\!\left(C_{L_*}N\log(N+2)\right).
\tag{17}
\]

Include the common phase and nome translation, and define the actual partial scalar residue

\[
\mathfrak R^G_{N,B_N}(f;Q_s)
=-\frac{(-1)^{Q_s}p^{Q_s}}2
\sum_{d=0}^{B_N}w_{m-d}(Q_s)
\mathcal L^G_{N,m-d}(f).
\tag{18}
\]

The translation changes the nome window from \(P\) to at most \(P+|Q_s|\), still quadratic. Equations (16)--(18) give

\[
\boxed{
\log\!\left(1+\|\mathfrak R^G_{N,B_N}(f;Q_s)\|_{P,D}\right)
\le C_{L_*}\left[
(B_N+1)^2\log(N+2)+(B_N+1)N+N\log(N+2)
\right].
}
\tag{19}
\]

In particular, the prescribed choice

\[
\boxed{B_N=\left\lfloor\frac{N}{\log(N+2)}\right\rfloor}
\tag{20}
\]

obeys \(B_N<m\) for all sufficiently large even \(N\), and (19) is

\[
\log\!\left(1+\|\mathfrak R^G_{N,B_N}(f;Q_s)\|_{P,D}\right)
\le C_{L_*}\frac{N^2}{\log(N+2)}
=o(N^2).
\tag{21}
\]

More generally, (19) is subquadratic for every prescribed
\(B_N=o(N/\sqrt{\log(N+2)})\). These statements apply to all sufficiently large even ranks, with the full source cutoff in (15).

## Remaining macroscopic deficit

At \(d=cN\), the bound still allows \(O(N^2\log N)\) from the absolute colored-flow count and \(O(N^2)\) from the source majorant. The present argument therefore does not control the complete pole or a macroscopic fraction of all deficits. It also does not address independent \(u\) away from the terminating depth-one slice.

Completed signed cancellation remains a possible route. The companion [commuting Euler comparison](macdonald-commuting-euler-normal-obstruction-52.md) identifies an all-rank vacuum Weyl identity but computes a nonzero first normal correction for the physical scalar baseline, and shows that direct Cartan substitution already fails for a cubic first-mode insertion. A full-source extension must retain those covariant correction terms before taking absolute values.
