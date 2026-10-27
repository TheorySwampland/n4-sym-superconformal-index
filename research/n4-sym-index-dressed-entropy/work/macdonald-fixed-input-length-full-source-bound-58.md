# Fixed input-length full-source bound

Date: 2026-10-27. Batch 58, from 4d1f018. Every fixed Hall–Littlewood input length now admits a completed full-source coefficient bound, with no cutoff on partition size. This includes the entire two-row family. The original quadratic source and nome windows, bounded polynomial filter, physical special-unitary scalar, scalar-residue weights, and \(O(N)\) normal jets are retained.

For each fixed input length, every sublinear polar-deficit band has subquadratic logarithmic cost. The full principal part and regular jets have a finite quadratic bound. Constants depend on the fixed input length; this does not yet control lengths that grow with \(N\).

The [completed minor identity](macdonald-completed-two-row-minor-58.md) reduces the problem to at most \(2r\) marked letters at input length \(r\). The proof below completes that marked period by a rational flow identity, then uses the full paired-source estimate from [batch 57](macdonald-complete-row-full-source-bound-57.md). The [entry](../ENTRY.md) was reread in full and the style-markdown skill is used. No numerical work, old rerun, or independent review is used.

## Physical family and statement

Fix an integer \(r\ge1\), let \(N=2m\ge r\), and retain

\[
x=-s=-\sqrt{1-h},\qquad y=x/p,\qquad \theta=x^{-1}.
\tag{1}
\]

The complete input-length-\(r\) functional is

\[
\mathcal Q_{N,r}[F]
=\sum_{\ell(\lambda)=r}y^{|\lambda|}b_\lambda(\theta)
\mathcal H_{N,x}^{(1)}
\bigl[F(U)P_\lambda(U;\theta)P_\lambda(U^{-1};\theta)\bigr].
\tag{2}
\]

The infinite size sum is completed in the defining chamber before physical continuation. The input length is selected before \(F\) is multiplied.

With the full physical source

\[
\mathcal S^G
=\exp\!\left(\sum_{n\ge1}\frac{\delta_n}{n}\chi_n^G\right),
\qquad
\delta_n
=\frac{z^n(1-x^n)(1+p^n)(1-x^np^{-n})}{1-(xz)^n},
\tag{3}
\]

where \(\chi_n^U=p_n(U)p_{-n}(U)\) and \(\chi_n^{SU}=\chi_n^U-1\), define

\[
\begin{aligned}
\mathscr Q_{N,r}^U[f]
&=(-p)^{N^2}
\mathcal Q_{N,r}[f(X_N)\mathcal S^U](x,x/p;x^{-1}),\\
\mathscr Q_{N,r}^{SU}[f]
&=(-p)^{N^2-1}\frac{(1+s)(p+s)}{p-1}
\mathcal Q_{N,r}[f(X_N)\mathcal S^{SU}](x,x/p;x^{-1}).
\end{aligned}
\tag{4}
\]

Fix \(L>0\), and assume

\[
\deg f\le K\le LN^2,\qquad
\sup_{0\le t\le N^2}|f(t)|\le1,
\qquad
P,D\le LN^2,\qquad J\le LN.
\tag{5}
\]

This includes the original central or diffuse polynomial filter with its normalized first-mode marks, at its original total degree.

A convenient marked-core pole allowance is

\[
\kappa_1=0,\qquad
\kappa_2=2,\qquad
\kappa_r=2r^2-r\quad(r\ge3).
\tag{6}
\]

Put

\[
R_{N,j,r}
=N-2\max(0,j-\kappa_r)
=\min(N,N-2j+2\kappa_r).
\tag{7}
\]

For every
\(1\le j\le\lfloor(N-r)/2\rfloor\),

\[
\boxed{
\sum_{d=0}^{D}\sum_{|\nu|\le P}
\left|[p^\nu z^d h^{-j}]\mathscr Q_{N,r}^G[f]\right|
\le
\exp\!\left[
C_{r,L}\{N\log(N+2)+(R_{N,j,r}+1)\sqrt{D+1}\}
\right],
\quad G=U,SU.
}
\tag{8}
\]

The complete principal part and regular jets satisfy

\[
\boxed{
\sum_{b=-\lfloor(N-r)/2\rfloor}^{J}
\sum_{d=0}^{D}\sum_{|\nu|\le P}
\left|[p^\nu z^d h^b]\mathscr Q_{N,r}^G[f]\right|
\le
\exp\!\left[
C_{r,L}\{N\log(N+2)+(N+1)\sqrt{D+1}\}
\right].
}
\tag{9}
\]

The actual pole range in (8)–(9) is the established [input-length filtration](macdonald-input-length-polar-filtration-55.md). The allowance \(\kappa_r\) is used only in estimating the finite marked representation.

For two-row inputs, \(j=m-a\) gives the explicit consequence

\[
\boxed{
\log\!\left(
1+\sum_{d=0}^{D}\sum_{|\nu|\le P}
\left|[p^\nu z^d h^{-m+a}]\mathscr Q_{N,2}^G[f]\right|
\right)
\le C_L\{N\log(N+2)+(2a+5)\sqrt{D+1}\}.
}
\tag{10}
\]

For every fixed \(r\), the corresponding right side is
\(C_{r,L}[N\log(N+2)+(2a+2\kappa_r+1)\sqrt{D+1}]\).
Thus \(a=o(N)\) and \(D=O(N^2)\) give \(o(N^2)\) cost for the complete length-\(r\) family. The same holds for any fixed finite union of input lengths.

## Finite marked carrier

Write \(A_N=N(N-1)/2\). The companion identity is

\[
\begin{aligned}
\mathcal Q_{N,r}[F]
={}&
\frac{(-1)^r
x^{-A_N-rN+3r(r-1)/2}
y^{r-r(r-1)/2}}
{N!(1-x)^r}
\operatorname{CT}_U F(U)\\
&\times
\sum_{\substack{|I|=r\\|J|=r}}
\left(\frac{\prod_{j\in J}U_j}{\prod_{i\in I}U_i}\right)^{r-1}
\mathcal M_{I,J}(C_x)
\frac{D_x(I,J)}{V_x(I)V_x(J)}
\mathcal Z_r(U_I,U_J;y,x^{-1}),
\end{aligned}
\tag{11}
\]

where \(\mathcal M_{I,J}\) is the signed complementary minor,
\(D_x(I,J)=\prod_{i\in I,j\in J}(1-xU_i/U_j)\),
\(V_x(I)=\prod_{i,k\in I,\ i\ne k}(1-xU_i/U_k)\), and

\[
\mathcal Z_r(a,b;y,x^{-1})
=\sum_{\pi\in\mathfrak S_r}\operatorname{sgn}(\pi)
\frac{\displaystyle\prod_i\prod_{j\ne\pi(i)}
(1-(y/x)a_i/b_j)}
{\displaystyle\prod_i(1-ya_i/b_{\pi(i)})}.
\tag{12}
\]

The refined Cauchy prefactor has been retained and cancelled algebraically down to (11), rather than discarded. Equation (11) sums all partition sizes. Each term has \(r\) colored denominator edges, and all additional zero-color denominators lie within \(I\) or within \(J\).

Expand a complementary minor by permutations. Every vertex outside \(I\cup J\) then has one incoming and one outgoing zero-color edge, except along an open path. The resulting components are:

* closed zero-color cycles;
* at most \(r\) open paths from \(J\setminus I\) to \(I\setminus J\);
* the at most \(2r\) marked vertices in \(I\cup J\).

The number of denominator edges in the marked part, after the open paths are compressed, is bounded by

\[
v\le2r,\qquad
e_0\le2r(r-1)+r=2r^2-r,\qquad
e_c=r.
\tag{13}
\]

All numerator factors and their Laurent translations have size bounded in terms of \(r\). Their physical nome translations are \(O_r(1)\).

The total number of subset, matching, and complementary-minor permutation terms, divided by the factor \(N!\), is

\[
\frac{\binom Nr^2 r!(N-r)!}{N!}
=\binom Nr.
\tag{14}
\]

Thus this assembly costs at most \(O_r(\log(N+2))\) in the logarithm before the cycle choices are made.

## Exact compression of an open path

Take a Laurent monomial \(U^\beta\), with total positive charge
\(B=\frac12\sum_i|\beta_i|\), and a zero-color open path
\((v_0,\ldots,v_\ell)\). Its internal flow equations determine the edge flows up to one common nonnegative integer after the minimal feasible flow has been subtracted.

More explicitly, for the internal vertices, put

\[
b_i=\sum_{k=1}^{i}\beta_{v_k},\qquad
c_0=\max(0,b_1,\ldots,b_{\ell-1}),\qquad
c_i=c_0-b_i.
\tag{15}
\]

Every nonnegative path flow is \(c_i+q\), \(q\ge0\). Summing over \(q\) replaces the entire path by one denominator

\[
\frac1{1-x^\ell U_{v_0}/U_{v_\ell}},
\tag{16}
\]

together with the exact monomial \(x^{\sum_i c_i}\) and endpoint charge shifts \(+c_0\) and \(-c_{\ell-1}\). A path of length one has \(c_0=0\) and needs no internal elimination.

The internal vertex sets of these paths are disjoint. Consequently, after all path compressions,

\[
B_{\rm core}\le3B,\qquad
|\gamma_{\rm path}|\le2NB,
\tag{17}
\]

where \(\gamma_{\rm path}\) is the resulting exponent of \(x\). This removes arbitrarily long paths without adding vertices to the marked core. Each compressed zero-color edge has weight \(x^\ell\), with \(1\le\ell\le N\).

Closed cycles are evaluated separately by the exact multiplier
\(x^{S_C}/(1-x^{|C|})\), or by its singular/regular split below. No physical nome expansion is performed in this path compression.

## Continued finite-core estimate

Consider a marked graph with the fixed bounds (13). Its zero-color edges have weights \(x^{a_e}\), \(1\le a_e\le N\), and its \(r\) colored edges have weight \(y=x/p\). For a monomial charge \(\beta\), its defining constant term is the affine nonnegative flow generating function \(H_\beta(w)\).

The exact [path-removal reciprocity identity](macdonald-flow-face-reciprocity-52.md) gives

\[
\boxed{
H_\beta(w)
=\sum_{(u,S)\in\Gamma_\beta}
(-1)^{\dim C_S}w^u H_{C_S}(w^{-1}),
\qquad
|\Gamma_\beta|
\le2^e\binom{(v-1)B_{\rm core}+e}{e}.
}
\tag{18}
\]

This is an identity with independent edge variables before physical specialization. Since \(v,e\) depend only on fixed \(r\), the number of pieces is polynomial in \(B_{\rm core}+1\). A removed path flow has total size \(O_r(B_{\rm core})\); in particular its colored-degree translation has that size.

After inversion, every colored flow occurrence has positive nome degree. Through a final nome window \(P'\), only

\[
q_1+\cdots+q_r\le P'+C_rB_{\rm core}+C_r
\tag{19}
\]

can contribute. There are polynomially many such vectors, with exponent depending only on \(r\).

For each fixed colored vector, the zero-color flows form another affine flow set on the same fixed graph. Path removal again leaves finitely many polynomially counted translations and a zero-color circulation cone. This cone is generated by the simple directed zero-color cycles. Their number depends only on \(r\).

A half-open simplicial subdivision of each such cone gives an exact finite sum with at most \(e_0\) geometric denominator factors in each summand. Its lattice fundamental-parallelepiped numerator has a bounded number of points depending only on the fixed graph. No parameter \(N\), charge, or source cutoff enters that lattice count. Each denominator after weight substitution is

\[
1-x^{-A},\qquad
1\le A\le2rN.
\tag{20}
\]

Thus no denominator is identically \(1-1\). At \(x=-1\), every factor in (20) has at most a simple normal zero. The complete marked core therefore has pole order at most \(e_0\), and in particular at most \(\kappa_r=2r^2-r\).

The same decomposition bounds its coefficients. The number of terms is polynomial in the nome and charge windows; the exponents of \(x\) are \(O_r(N(B_{\rm core}+P'+1))\); and there are at most \(\kappa_r\) normal poles. After clearing them, on a sufficiently small inverse-polynomial normal circle,

\[
\boxed{
\sum_{|\nu|\le P'}
\left|[p^\nu]\,
h^{\kappa_r}T_\beta^{\rm phys}(h,p)\right|
\le
(N+B_{\rm core}+P'+2)^{C_r}.
}
\tag{21}
\]

Here any fixed Laurent prefactors may be included by shifting the displayed windows. This estimate is for the inherited rational continuation defined by (18). It does not substitute an ordinary torus expansion for a transported marked period.

Taking \(J'\) normal coefficients in (21) costs
\(\exp(C_r(J'+1)\log(N+B_{\rm core}+P'+J'+2))\).
All constants remain independent of the size of the original input partition.

## Sharper two-row core allowance

At \(r=2\), the overlap simplifications in the companion note give a better value than the generic bound \(e_0\le6\).

If \(I,J\) are disjoint, the only zero-color marked cycles are their two internal 2-cycles. The compressed open paths go from \(J\) to \(I\), so cannot create a zero-color return cycle. If \(|I\cap J|=1\), the marked denominator reduces to a path parallel to the single compressed path, and has no zero-color cycle. If \(I=J\), there is one marked 2-cycle.

Thus the zero-color circulation cones are products of at most two independent cycle rays. The proof of (21) gives the sharper allowance

\[
\boxed{\kappa_2=2.}
\tag{22}
\]

The signed two-term kernel also cancels a leading marked-pair pole, as recorded in the companion factorization. A simultaneous double-pair restriction has only one common normal zero, so both marked poles cannot simply be declared absent. The conservative allowance (22) is sufficient for the source bound and does not assign an extra pole to the completed two-row current.

For \(r=1\), the exact marked-cycle evaluation from batch 57 has no normal pole, yielding \(\kappa_1=0\).

## Paired source contraction

Only closed cycles outside the marked core are now expanded into

\[
\mathcal P_C(s)
=\frac{\mathcal D_C}{1-s^{|C|}}+\mathcal H_C(s),
\tag{23}
\]

where \(\mathcal D_C\) is the exact antipodal evaluation and center constant term, and \(\mathcal H_C\) is holomorphic. The marked core has at most \(\kappa_r\) poles. A term contributing to \(h^{-j}\) therefore requires at least

\[
a\ge\max(0,j-\kappa_r)
\tag{24}
\]

selected singular closed cycles. Their pair evaluations leave at most

\[
R\le N-2a\le R_{N,j,r}
\tag{25}
\]

unpaired letters. The marked variables and all unselected path vertices are included in this count.

The full-source estimate proved in batch 57 applies to precisely this alphabet. Uniformly for
\(|h|\le c/[N^2(D+1)]\),

\[
\boxed{
\sum_{d=0}^{D}
\left\|[z^d]\mathcal D_A
\bigl(f(X_N)\mathcal S^G\bigr)\right\|_{p,U,1}
\le
(2K+1)^{(R-1)_+/2}
\exp\!\left[C(R+1)\sqrt{D+1}\right].
}
\tag{26}
\]

For clarity, this bound keeps two cancellations. Odd traces on the selected antipodal cycles vanish exactly, leaving odd-mode coefficient size \(R^2+1\). Even source modes retain
\(1-x^{2n}=O(nh)\), so their rank-\(N\) coefficient size is harmless on the specified normal circle. The additional one in the odd bound retains the special-unitary subtraction. The original filter is bounded on \(0\le X_R\le R^2\le N^2\), and Parseval gives the polynomial coefficient factor in (26).

Every source coefficient \(z^d\) has nome support in \([-d,d]\) and positive gauge charge at most \(d\). The filter and the marked numerator factors therefore give

\[
B\le K+D+C_r.
\tag{27}
\]

Path compression preserves this bound up to the fixed factor in (17). The reciprocal marked-core window (19), after the physical monomial and source translations, is still \(O_{r,L}(N^2)\). The original source cutoff remains \(D\).

## Normal extraction and scalar weight

Take an actual normal radius

\[
\rho=\frac{c_r}{(N^2+P+D+K+J+2)^3}.
\tag{28}
\]

It satisfies the source condition in (26), controls all path and core \(x\)-exponents, and bounds every cleared cycle unit. The marked-core bound (21), the regular-cycle multipliers, the at most \(2^{N/2}\) singular-cycle selections, and the normalized count (14) contribute

\[
\exp\!\left[C_{r,L}N\log(N+2)\right]
\tag{29}
\]

through \(O(N)\) normal orders. For a pole \(h^{-j}\), use (26) with (25). This proves (8).

For the whole principal part and regular jets, use \(R=N\) and clear all displayed poles before extracting through \(J\). The number of additional poles from the marked core is fixed at \(\kappa_r\), so the normal cost remains (29). The actual pole cutoff is supplied by the input-length filtration. This proves (9).

The special-unitary inverse in (4) adds one factor \(1/(1-p)\), a fixed-degree numerator, and no normal pole. Its scalar source subtraction is already included in (26). For scalar charge \(|Q_s|\le LN^2\), all weights

\[
w_j(Q_s)=\frac{(Q_s/2+1)_{j-1}}{(j-1)!},
\qquad
-\frac12(-1)^{Q_s}p^{Q_s}
\tag{30}
\]

have total variation \(\exp(O_L(N\log N))\) and preserve a quadratic nome window after translation. Hence the complete weighted scalar residues satisfy the same conclusions.

## Remaining scope

The result controls every fixed input length, with all partition sizes and every source coefficient through the original quadratic cutoff. In particular, it closes the complete two-row continuation and extends the sublinear polar-deficit conclusion beyond the row family.

The constants in the finite-core cone decomposition depend on \(r\). No bound uniform for growing input length is asserted here. The input-length filtration allows \(r\le2a\) on deficit \(a\), so controlling the complete growing short-input sum still requires quantitative dependence on \(r\), or a further signed completion of its marked minors. The original entropy assertion remains unresolved.
