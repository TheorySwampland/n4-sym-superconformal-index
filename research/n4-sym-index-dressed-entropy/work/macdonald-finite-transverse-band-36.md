# Finite transverse band at the antipodal wall

Date: 2026-10-23. Batch 36. For the complete unfiltered physical aggregate, a transverse band of width \(D_N=o(N/\log N)\) has subquadratic coefficient mass in its **complete** scalar principal part. The first nome and the adapted remaining scalar both have radius \(e^{-\beta/(N+1)}\). This is a coefficient statement in the original physical chart; it is not a fixed-nome source-bidisc assertion.

The proof estimates the exact Macdonald insertion on a small normal circle, retaining its finite-rank norm and hook ratio. At most \(O(N)\) elementary rational factors are introduced per added box, uniformly in the thermal partition. The universal finite-insertion denominator then cancels every excess normal pole of the grouped coefficient. This proves the required normal-disk bound without estimating a singular Macdonald basis at the wall itself.

The unchanged central and diffuse filters are retained in an explicit degree-dependent bound below. Their prescribed degree \(K_N=O(N^2)\) is **not** covered by the subquadratic conclusion of this estimate. Also, the [transverse charge-support calculation](macdonald-transverse-charge-support-36.md) shows that a bounded original charge box does not truncate the complete scalar residue to the sublinear band proved here. These are substantive remaining restrictions, not changes to either the source or the filter.

The [entry](../ENTRY.md) was read in full. Inputs are the [exact insertion formula](slab.md#macdonald-insertion), the [universal finite-insertion denominator](macdonald-universal-insertion-denominator-34.md), and the [complete face normal-disk bound](macdonald-complete-antipodal-principal-part-35.md). The insertion and norm identities come from the Macdonald identities used in [Hatsuda, §2.2 and §2.4](https://arxiv.org/html/2503.03952v1#S2.SS2); the universal denominator is the application of [Stembridge, Theorem 6.1](https://public.websites.umich.edu/~jrs/papers/gradmult.pdf#page=37) recorded in the cited local note. The estimates below are new deductions and await independent review.

## Physical coefficient and norm

Fix \(a\ge1\), \(\beta>0\), and use

\[
t=-p^{-a}s,\qquad s=(1-h)^{1/2},\qquad
u=vp^a,\qquad z=x_3,\qquad q=tuz/p.
\tag{1}
\]

Set

\[
m=\lfloor N/2\rfloor,\qquad
\rho=e^{-\beta/(N+1)},\qquad
\epsilon=\frac{c_{a,\beta}}{(N+1)^2},
\tag{2}
\]

where \(c_{a,\beta}>0\) is sufficiently small and fixed. For Laurent series inherited after (1), let

\[
\|A\|_\rho=\sum_{b,e}|[v^bp^e]A|\rho^{b+e}.
\tag{3}
\]

Write \(I_N^G(t,u,z;p)\) for the original physical index, with its complete balanced source and \(G=U(N)\) or \(SU(N)\). Define

\[
J_{N,D}^G(h;v,p)
=h^m[z^D]I_N^G(-p^{-a}s,vp^a,z;p).
\tag{4}
\]

For every integer \(D\ge0\), (4) is analytic as a coefficient-norm-valued function on \(|h|\le\epsilon\), and

\[
\boxed{
\sup_{|h|\le\epsilon}\|J_{N,D}^G(h)\|_\rho
\le \exp\!\left\{C_{a,\beta}
\left[N\log(N+1)+ND\log(N+D+2)\right]\right\}.
}
\tag{5}
\]

The statement is uniform in \(N,D\). Its fixed-degree pole ceiling is proved below by the finite-insertion theorem; no ceiling for a resummed positive-\(z\) function is assumed. In particular, (5) does not furnish a rank-independent positive-\(z\) convergence radius.

## Uniform elementary-factor bound

Every nonconstant factor needed in an elementary Pieri coefficient or a one-box hook ratio has the form

\[
1-p^x t^y=1-(-1)^y p^{x-ay}s^y,
\qquad x\ge0,\quad 0\le y\le N,
\quad (x,y)\ne(0,0).
\tag{6}
\]

Put \(e=x-ay\). Its numerator norm is uniformly bounded by a constant depending on \(a,\beta\), because \(e\ge-aN\) and \(|s|^{\pm N}\le e^{O(N\epsilon)}\). For its reciprocal, if \(e<0\), first invert the monomial exactly:

\[
\frac1{1-(-1)^yp^es^y}
=-(-1)^yp^{-e}s^{-y}
\frac1{1-(-1)^yp^{-e}s^{-y}}.
\tag{7}
\]

The extracted nome power is nonnegative. If \(e\ne0\), the residual geometric ratio is at most

\[
\rho^{|e|}|s|^{\pm y}
\le e^{-\beta|e|/[2(N+1)]},
\tag{8}
\]

throughout the full normal disk, after choosing \(c_{a,\beta}\) small enough. Its inverse norm is therefore \(O_{a,\beta}(N+1)\). This is a coefficient-norm estimate valid at every phase of \(p\).

If \(e=0\), then \(y>0\). For odd \(y\), \(1+s^y\) remains uniformly separated from zero. For even \(y\), on \(|h|=\epsilon\),

\[
|1-s^y|=|1-(1-h)^{y/2}|
\ge c y\epsilon,
\tag{9}
\]

since \(y\epsilon=O(1/N)\). Consequently every numerator and every inverse factor in (6) has circle norm at most \(C_{a,\beta}(N+1)^2\). Away from \(h=0\), all these factors are analytic on the disk, and a resonant inverse contributes only a simple normal pole.

## Hook ratio with no row-length loss

For a cell with arm \(A\) and leg \(L\), put

\[
b(A,L)=\frac{1-p^At^{L+1}}{1-p^{A+1}t^L},
\qquad b_\lambda=\prod_{\square\in\lambda}b(A(\square),L(\square)).
\tag{10}
\]

Suppose \(\mu\) is obtained from \(\lambda\) by one addable box in row \(r\). The new box contributes \((1-t)/(1-p)\). Only cells in that row or its new column change.

For an old cell in row \(r\), the arm increases by one and the leg is unchanged. The ratio of its new hook factor to its old one is

\[
\frac{(1-p^{A+1}t^{L+1})(1-p^{A+1}t^L)}
{(1-p^{A+2}t^L)(1-p^At^{L+1})}.
\tag{11}
\]

Partition that row into its intervals of constant leg. There are at most \(N\) such intervals. If the arm runs through \(A_0,\ldots,A_1\) on an interval, the complete product of (11) is exactly

\[
\frac{(1-p^{A_1+1}t^{L+1})(1-p^{A_0+1}t^L)}
{(1-p^{A_0}t^{L+1})(1-p^{A_1+2}t^L)}.
\tag{12}
\]

Thus an arbitrarily long row contributes at most four factors per leg interval. There is no cost proportional to its length.

Each old cell in the new column has its leg increased by one and contributes

\[
\frac{(1-p^At^{L+2})(1-p^{A+1}t^L)}
{(1-p^{A+1}t^{L+1})(1-p^At^{L+1})}.
\tag{13}
\]

There are fewer than \(N\) such cells. All factors in (12)–(13), including their reciprocals, obey (6); none is identically zero. Therefore \(b_\lambda/b_\mu\) and its inverse contain at most \(8N+2\) factors of the controlled kind. Along a chain of \(H\) added boxes,

\[
\left\|\frac{b_\nu}{b_\kappa}\right\|_\rho
\le [C(N+1)^2]^{C N H}
\qquad (|h|=\epsilon).
\tag{14}
\]

This bound is uniform in the thermal partition \(\nu\). The finite-variable restriction is kept throughout.

## Complete insertion estimate

For a partition \(\lambda\) of size \(H\), let \(L_{N,\lambda}\) denote the paired power-sum insertion into the full \(z=0\) Macdonald face. Its exact formula is

\[
L_{N,\lambda}
=H_N\sum_{\ell(\nu)\le N}u^{|\nu|}
\sum_{\ell(\kappa)\le N}
(a_{\lambda,\nu}^{\kappa})^2
\frac{b_\nu}{b_\kappa}R_{N,\kappa},
\qquad
p_\lambda P_\nu=\sum_\kappa a_{\lambda,\nu}^{\kappa}P_\kappa.
\tag{15}
\]

The square is algebraic, and \(|\kappa|-|\nu|=H\). The elementary Pieri rule assigns four factors of the form (6) to each relevant pair of rows. Adding a vertical \(r\)-strip has at most \(Nr\) such pairs and at most \(N^r\) choices of rows.

Newton's identity in elementary functions gives

\[
p_j=(-1)^{j-1}j\sum_{r=1}^j\frac{(-1)^{r-1}}r
\sum_{j_1+\cdots+j_r=j\atop j_i\ge1}
e_{j_1}\cdots e_{j_r}.
\tag{16}
\]

The absolute coefficient sum in (16) is at most \(j2^{j-1}\). Consequently a product \(p_\lambda\) of total size \(H\) has an elementary-word expansion of absolute coefficient sum at most \((2H)^H\), and each word adds exactly \(H\) boxes. The row choices and factor bound therefore imply

\[
\sum_\kappa\|a_{\lambda,\nu}^{\kappa}\|_\rho
\le \exp\{C N H\log(N+H+2)\}.
\tag{17}
\]

The same type of bound holds after squaring the coefficients and multiplying the complete hook ratio (14). All bounds are uniform in \(\nu\); no background partition has been discarded.

The batch-35 boundary-product proof bounds each complete \(h^mH_NR_{N,\kappa}\) by \(\exp[C N\log(N+1)]\) on the circle, uniformly in \(\kappa\). Its interval-excess lemma is independent of the row lengths. The remaining thermal sum is bounded by

\[
\sum_{\ell(\nu)\le N}\rho^{(a+1)|\nu|}
=\prod_{j=1}^N(1-\rho^{(a+1)j})^{-1}
\le e^{C N}.
\tag{18}
\]

Equations (14)–(18) prove

\[
\sup_{|h|=\epsilon}\|h^mL_{N,\lambda}\|_\rho
\le \exp\{C[N\log(N+1)+NH\log(N+H+2)]\}.
\tag{19}
\]

This estimate is taken after the exact \(H_NR_{N,\kappa}\) telescoping, but before cancellation between different outgoing partitions. It tolerates their excess normal poles on the circle. It never replaces the algebraic square in (15) by a modulus inside an identity.

## Complete physical transverse coefficient

In the original chart, the exact difference from the Macdonald face is

\[
\delta f
=\frac{z(1-t)(1-u)(1-tu/p)}{(1-p)(1-tuz/p)}.
\tag{20}
\]

If \(\widetilde I_N^G(t,u;p,q)\) denotes the same index with the second nome independent, then exactly

\[
[z^D]I_N^G=(tu/p)^D[q^D]\widetilde I_N^G.
\]

Thus the transverse degree in this note is also the independent second-nome degree. Its conversion to original charges includes the displayed monomial, including the possible negative \(u\)-degrees in the independent-\(q\) coefficient. The estimate is applied after this conversion.

Hence the physical perturbation is

\[
E_N^G(z;Z)
=\exp\!\left[
\sum_{n\ge1}\frac{z^n}{n}
\frac{(1-t^n)(1-u^n)(1-(tu/p)^n)}{1-p^n}
\sum_{r\ge0}(tu/p)^{nr}z^{nr}X_n^G(Z)
\right],
\tag{21}
\]

where \(X_n^U=p_np_{-n}\) and \(X_n^{SU}=p_np_{-n}-1\). Its \(z^D\) coefficient is finite and involves only products with total insertion size \(H\le D\).

After (1), \(tu/p=-vp^{-1}s\), whose joint norm is \(|s|\). For each term of transverse degree at most \(D\), the scalar prefactors in (21) have total norm at most \(\exp[C D\log(N+D+2)]\). One elementary justification expands the exponential by occupations: at most \(D\) factors occur, each \((1-p^n)^{-1}\) costs at most \(C(N+1)\), each remaining numerator or extracted monomial costs \(e^{C n/N+Cnr/N^2}\), and the number of compositions and mode assignments costs at most \(e^{C D\log(D+2)}\). The factorial denominators only decrease this upper bound.

For \(SU(N)\), expand each \(X_n^{SU}=X_n^U-1\) inside this same finite coefficient. This costs at most \(2^D\) and still has \(H\le D\). Divide the resulting full-face \(U(N)\) moments by the full-face abelian index exactly once. In the inherited chamber,

\[
(I_1^{U,\mathrm{face}})^{-1}
=\frac{(-p^{-a}s;p)_\infty(vp^a;p)_\infty}
{(-vs;p)_\infty(p;p)_\infty},
\tag{22}
\]

whose norm is \(e^{O_{a,\beta}(N)}\) on the normal disk by the batch-35 argument. This procedure equals division by the **complete physical** abelian index coefficientwise, because the scalar subtraction is already retained in every \(X_n^{SU}\) in (21). It does not divide the positive-nome coefficient merely by an axis factor.

Combining the finite source expansion with (19) proves the circle version of (5).

## Removal of the excess normal pole

At each fixed \(D\), every term above has at most \(CND\) excess powers of \(h^{-1}\). Multiplication by a sufficiently large fixed power of \(h\), depending on \(N,D\), makes the thermal sum normally convergent and analytic on the full disk in the norm (3). Thus it initially defines a norm-valued meromorphic function with a finite principal part.

For each fixed original \(u\)-degree, the coefficient of (21), multiplied by the thermal source, is a **finite** gauge Laurent-polynomial insertion into the axis. The universal insertion theorem therefore clears its complete moment with \(h^m\). Every negative normal coefficient of (4) vanishes coefficientwise. The Laurent expansions in \(p\) used above are the ones obtained by (7) and the convergent positive geometric expansions; equality with the finite-moment continuation on a real interval of \(p\) identifies the same coefficients throughout this chamber.

Because coefficient evaluation is continuous in (3), those negative normal coefficients also vanish as norm-valued coefficients. The singularity of (4) is removable. The Banach-valued Cauchy formula extends the circle bound to the disk and proves (5).

This argument uses the complete finite physical source coefficient. It neither discards the nilpotent blocks of the complete source operator nor applies the one-flavor eigenvalue support to the transverse source.

## Complete scalar principal part

For an original scalar charge \(k\), define the complete scalar residue at the wall by

\[
\mathcal R_{N,D}^G(k;u,p)
=\operatorname*{Res}_{t=-p^{-a}}
t^{-k}[z^D]I_N^G(t,u,z;p)\frac{dt}{t}.
\tag{23}
\]

The exact normal-coordinate formula is

\[
\mathcal R_{N,D}^G(k)
=-\frac{(-1)^k p^{ak}}2
[h^{m-1}]J_{N,D}^G(h)(1-h)^{-k/2-1}.
\tag{24}
\]

For \(|k|\le MN^2\), the last factor has modulus \(e^{O_{a,\beta,M}(1)}\) on (2). Cauchy extraction costs \(\epsilon^{-(m-1)}=e^{O(N\log N)}\), and the scalar monomial costs \(e^{O_M(N)}\). For an original residual monomial \(u^bp^\ell\), the adapted norm weight is

\[
\rho^{\ell+(a+1)b}.
\tag{25}
\]

Removing that weight in \(|b|,|\ell|\le MN^2\) costs only \(e^{O_{a,\beta,M}(N)}\). Summing the polynomially many scalar charges and all \(0\le D\le D_N\) proves

\[
\boxed{
\log\!\left(1+
\sum_{0\le D\le D_N}
\sum_{|k|,|b|,|\ell|\le MN^2}
\left|[u^bp^\ell]\mathcal R_{N,D}^G(k;u,p)\right|\right)
\le C_{a,\beta,M}\left[
N\log(N+1)+ND_N\log(N+D_N+2)
\right].
}
\tag{26}
\]

For \(k\ge0\), minus (23) is the \(t^k\) coefficient of the proper principal part. Thus (26) controls all Laurent orders after their contraction, not just the highest one. The original charge labels are exactly \((a_1,a_2,a_3,a_4)=(k,b,D,\ell)\).

In particular,

\[
D_N=o(N/\log N)
\quad\Longrightarrow\quad
\text{the mass in (26) is }\exp[o(N^2)].
\tag{27}
\]

The proof also gives a quantitative bound outside this band; for \(D_N\asymp N\), its current logarithmic upper bound is \(O(N^2\log N)\), so a linear band is not established.

## Original filter and remaining limitation

Keep an original filter in its exact form

\[
B_N(Q_N)=\sum_{s=0}^{K_N}\beta_{N,s}
\frac{(p_1p_{-1})^s}{N^{2s}},
\qquad Q_N=1-p_1p_{-1}/N^2,
\tag{28}
\]

and define \(\mathfrak b_N=\sum_s|\beta_{N,s}|N^{-2s}\). The same proof adds \(s\) boxes to the insertion and gives, with the filter unchanged,

\[
\boxed{
\sup_{|h|\le\epsilon}\|J_{N,D}^G[B_N](h)\|_\rho
\le\mathfrak b_N
\exp\!\left\{C\left[N\log(N+1)
+N(D+K_N)\log(N+D+K_N+2)\right]\right\}.
}
\tag{29}
\]

The residue and original-charge transfer follow exactly as in (24)–(26). For either original binomial filter, expansion in \(x=p_1p_{-1}/N^2\) gives

\[
\mathfrak b_N\le (1+2/N^2)^{K_N}.
\tag{30}
\]

Indeed each retained binomial term is \(\binom{K_N}{j}(1-x)^j x^{K_N-j}\); summing its coefficient majorant at \(x=N^{-2}\), and then enlarging to all \(j\), gives (30). The obstruction in (29) comes from the insertion estimate, not from a large coefficient norm assigned to the original filter.

For the prescribed \(K_N=O(N^2)\), (29) does not give \(\exp[o(N^2)]\), even when \(D=0\). No filtered cancellation theorem at that degree follows from the present argument. The unfiltered conclusion (27), the exact filtered estimate (29), and the absence of a grading cutoff in the companion support note should therefore be kept distinct. A larger transverse band or the original filtered conclusion needs additional cancellation or a sharper grouped insertion estimate.
