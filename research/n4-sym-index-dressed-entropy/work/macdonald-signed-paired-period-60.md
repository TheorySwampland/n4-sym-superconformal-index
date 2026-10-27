# Signed paired-period normal jet

Date: 2026-10-27. Batch 60, from `7cf92a3`. Completing and summing every Hall–Littlewood input length before taking a normal coefficient gives a stronger result on the actual flat paired period: its entire prescribed \(O(N)\)-jet packet has coefficient norm \(\exp(O_L(N\log N))\), with quadratic physical nome and source windows. The statement permits the usual bounded integer-height deformation of every paired alphabet, and retains the original bounded polynomial filter.

The proof uses the signed full input logarithm. Every gauge-dependent logarithmic factor has positive normal order on a paired alphabet. A normal coefficient of order \(j\) therefore has at most \(j\) input edges, even though every edge still sums all positive input degrees. Exact affine-flow reciprocity completes those unbounded sums before taking physical nome coefficients. There is no zero-color circulation cone in this remaining flat period.

Applied to the exact antipodal center projectors in the ordinary Cauchy-cycle decomposition, this controls the fully saturated even-cycle contribution at every polar deficit, including macroscopic deficits, and through \(O(N)\) regular jets. It does not estimate the complementary cycle operators or the inherited contacted chain bath. Those terms retain the unresolved macroscopic assembly problem.

The [entry](../ENTRY.md) was read in full, and the style-markdown skill is used. The companion [signed prefix operator](macdonald-paired-prefix-operator-60.md) proves the exact input-length selection and determinant factorization. This note supplies a period estimate for its fully paired case, using the established [affine-flow reciprocity](macdonald-flow-face-reciprocity-52.md). No numerical calculation, old rerun, or independent review is used.

## Paired deformation and complete input

Let \(N=2m\). Choose \(c\le m\) center variables \(V_1,\ldots,V_c\), signs \(\epsilon_i\in\{1,-1\}\), a center map \(a(i)\), and integers \(b_i\) with

\[
U_i(h)=\epsilon_i V_{a(i)}(1-h)^{b_i/2},\qquad
|b_i|\le LN,\qquad
\sum_{i:a(i)=a}\epsilon_i=0
\quad(1\le a\le c).
\tag{1}
\]

Thus each center has equal numbers of positive and negative letters at the wall. Fixed antipodal alphabets have \(b_i=0\); an even forward-chain alphabet also has this form. The center functional below is flat. Formula (1) does not identify a contacted chain functional with that flat functional.

Use the original normal coordinate and physical substitution

\[
x=-\sqrt{1-h},\qquad y=x/p,\qquad\theta=x^{-1}.
\tag{2}
\]

The entire completed input kernel is

\[
\begin{aligned}
\mathcal L_N(U;y,\theta)
&=\sum_{\ell(\lambda)\le N}
y^{|\lambda|}b_\lambda(\theta)
P_\lambda(U;\theta)P_\lambda(U^{-1};\theta)\\
&=\prod_{i,j=1}^{N}\frac{1-\theta yU_i/U_j}{1-yU_i/U_j}
=\exp\!\left(\sum_{n\ge1}\frac{(1-\theta^n)y^n}{n}\chi_n(U)\right),
\qquad
\chi_n(U)=p_n(U)p_{-n}(U).
\end{aligned}
\tag{3}
\]

All partition sizes and lengths are summed in (3). After (2), its defining logarithm becomes

\[
\log\mathcal L_N
=\sum_{n\ge1}\frac{x^n-1}{n}\,p^{-n}\chi_n(U(h)).
\tag{4}
\]

Equation (4) is first used where \(|p|>1\), with a sufficiently small source variable. The resulting flat periods are then continued meromorphically. It is not a fresh small-\(p\) expansion on an ordinary gauge torus.

For comparison, the pointwise rational identity

\[
\mathcal L_N(U;x/p,x^{-1})
=x^{-N^2}\prod_{i,j}\frac{1-pU_i/U_j}{1-(p/x)U_i/U_j}
\tag{5}
\]

holds before integration. Replacing the inherited period by the small-\(p\) constant term of the right side is unnecessary here and is not assumed.

## Physical period and bound

Retain the full original source

\[
\mathcal S^G(U)
=\exp\!\left(\sum_{n\ge1}\frac{\delta_n}{n}\chi_n^G(U)\right),\qquad
\delta_n=
\frac{z^n(1-x^n)(1+p^n)(1-x^np^{-n})}{1-(xz)^n},
\tag{6}
\]

where \(\chi_n^U=\chi_n\) and \(\chi_n^{SU}=\chi_n-1\). Let

\[
X_N(U)=p_1(U)p_{-1}(U),\qquad
\deg f\le K\le LN^2,\qquad
\sup_{0\le t\le N^2}|f(t)|\le1.
\tag{7}
\]

Define the actual continued flat periods

\[
\begin{aligned}
\mathscr P_N^U[f]
&=(-p)^{N^2}\operatorname{CT}_{V}^{\mathrm{cont}}
\left[f(X_N(U(h)))\,\mathcal S^U(U(h))\,\mathcal L_N(U(h))\right],\\
\mathscr P_N^{SU}[f]
&=(-p)^{N^2-1}\frac{(1+s)(p+s)}{p-1}
\operatorname{CT}_{V}^{\mathrm{cont}}
\left[f(X_N(U(h)))\,\mathcal S^{SU}(U(h))\,\mathcal L_N(U(h))\right],
\qquad s=\sqrt{1-h}.
\end{aligned}
\tag{8}
\]

The superscript means the continuation of the defining constant term used in (3)–(4). For

\[
P,D\le LN^2,\qquad J\le LN,
\tag{9}
\]

these periods are holomorphic in \(h\) at zero for generic sufficiently small nonzero \(p\), coefficientwise in \(z\). Uniformly over (1), (7), and (9),

\[
\boxed{
\sum_{j=0}^{J}\sum_{d=0}^{D}\sum_{|\nu|\le P}
\left|[h^jp^\nu z^d]\mathscr P_N^G[f]\right|
\le\exp\!\left(C_L N\log(N+2)\right),
\qquad G=U,SU.
}
\tag{10}
\]

The full filter degree and full source window remain those of the original problem. In particular, (10) does not impose a cutoff on the input partition size.

## Positive normal order of the complete logarithm

For odd \(n\), each center contribution to \(p_n(U(h))\) vanishes at \(h=0\). Therefore

\[
p_n(U(h))=O(h),\qquad
\chi_n(U(h))=O(h^2)
\quad(n\text{ odd}).
\tag{11}
\]

For even \(n\), \(x^n-1=O(h)\). Combining these observations in (4) gives

\[
\log\mathcal L_N=O(h).
\tag{12}
\]

More concretely, a coefficient of normal order \(k\ge1\) in (4) is a sum of at most \(N^2\) center-edge terms of the form

\[
\sum_{\substack{n\ge1\\n\equiv\eta\ (2)}}
P_{k,ab,\eta}(n)\,p^{-n}(V_a/V_b)^n,
\qquad \eta\in\{0,1\},
\tag{13}
\]

where \(P_{k,ab,\eta}\) is a polynomial of degree at most \(k-1\). Its coefficients are bounded by \((C_LN)^{Ck}\). The apparent division by \(n\) in (4) disappears: every positive normal coefficient of a factor \((1-h)^{\alpha n}\) is divisible by \(n\), and the odd trace product starts with two such factors. Summing original letters with the same center is performed before this assertion.

The gauge-dependent source logarithm has the same positive-order property:

\[
\sum_{n\ge1}\frac{\delta_n}{n}\chi_n(U(h))=O(h).
\tag{14}
\]

For even \(n\), \(1-x^n\) supplies one normal factor. For odd \(n\), (11) supplies two. On expanding
\((1-(xz)^n)^{-1}=\sum_{q\ge0}(xz)^{nq}\), every retained source edge satisfies

\[
n(q+1)\le D.
\tag{15}
\]

Its physical nome exponent belongs to \(\{-n,0,n\}\), its gauge charge has size at most \(n\), and its normal coefficient of order \(k\) is bounded by \((C_LN(D+1))^{Ck}\). Thus every normal coefficient of order at most \(J\) uses at most \(J\) gauge-dependent logarithmic edges in total. The input edges in (13) still range over every positive \(n\).

The original filter is equally compatible with this finite-order statement. By (11),

\[
X_N(U(h))=O(h^2).
\tag{16}
\]

Only Taylor coefficients \(f^{(q)}(0)/q!\) with \(2q\le J\) enter its \(J\)-jet. The Markov inequality on \([0,N^2]\), iterated for a polynomial of degree at most \(K\), gives

\[
|f^{(q)}(0)|
\le\left(\frac{2K^2}{N^2}\right)^q
\le(C_LN^2)^q.
\tag{17}
\]

This is an exact consequence of the requested normal projection; it does not replace the original filter by a separately chosen low-degree filter. Its retained gauge charge is at most \(J/2\), and all its normal coefficients cost \(\exp(O_L(J\log(N+2)))\).

## Finite-edge continuation

After choosing the finite source and filter data at total normal order \(j\), let \(E\le j\) be the number of input edges. Their endpoint choices, normal allocations, source modes, and filter choices together number at most

\[
\bigl(C_L(N+1)(D+J+2)\bigr)^{Cj}.
\tag{18}
\]

Their residual center divergence has total positive charge at most \(D+J\). Split the two parities in (13), and write each positive edge index as \(n_e=2q_e+\eta_e\), shifting \(q_e\) once when necessary. The input constant term is then a polynomially weighted affine-flow generating function with

\[
E\le J,\qquad
B_{\rm flow}\le C(D+J),\qquad
\deg P_{\rm flow}\le J.
\tag{19}
\]

All remaining edge weights are negative powers of the same physical nome. There are no zero-nome edges.

The exact affine partition from the [flow reciprocity note](macdonald-flow-face-reciprocity-52.md) writes this rational generating function as a signed sum of translated closed circulation cones after inversion. With at most \(N\) vertices, the number of translation/support pieces is bounded by

\[
2^E\binom{(N-1)B_{\rm flow}+E}{E},
\qquad
\sum_e u_e\le (N-1)B_{\rm flow}+E.
\tag{20}
\]

This equality is used before any physical coefficient norm. Polynomial edge weights are obtained by Euler derivatives of the rational identity. After inversion they remain polynomials of degree at most \(J\) in the translated nonnegative flows; the extra number and size of their coefficients are bounded by \(\exp(O_L(J\log(N+D+J+2)))\).

Since every reciprocal edge now has strictly positive nome degree, a sufficient total flow window for (10), including the physical scalar translation and source band, is

\[
Q\le C_L\bigl(P+N^2+D+N(D+J+1)\bigr).
\tag{21}
\]

It is an internal cubic window when \(D=O(N^2)\), while the physical windows in (9) remain quadratic. There are at most \(\binom{Q+E}{E}\) nonnegative edge vectors in this window. A polynomial weight of degree at most \(J\) costs at most \((C(Q+N(D+J+1)))^{CJ}\). Combining (18)–(21) gives

\[
\exp\!\left(C_L(J+1)\log(N+P+D+J+2)\right)
\tag{22}
\]

for the entire gauge-dependent period and its filter at normal order through \(J\). No triangulation or estimate of a quadratic-dimensional zero-color cone occurs.

All equalities can first be taken in the convergent defining region. Coefficientwise in the finite source window, the complete input kernel is rational in the gauge variables; its parameter denominators after constant term come from cycles carrying a positive power of \(y\). Under (2), their wall values have the form \(1-\zeta p^{-a}\), with \(a>0\) and \(|\zeta|=1\). They do not vanish at generic sufficiently small \(p\). This proves the asserted normal holomorphy and justifies continuing the finite normal coefficients. The argument does not interchange the inherited period with the fresh torus suggested by (5).

## Special-unitary scalar and residue weight

For \(SU(N)\), the remaining source factor is exactly

\[
\exp\!\left(-\sum_{n\ge1}\frac{\delta_n}{n}\right).
\tag{23}
\]

At \(h=0\), only odd \(n\) occur. After absolute values of its source coefficients, its logarithm is bounded by \(C\sum_{n\ge1}z^n/[n(1-z^n)]\). Its source window through \(D\) therefore costs \(\exp(C\sqrt{D+1})\), and its physical nome band is contained in \([-D,D]\). Positive normal coefficients of its logarithm have the same finite mode restriction (15) and polynomial derivative bounds used above. All its \(O(N)\) jets consequently add only \(\exp(O_L(N\log(N+2)))\).

The single abelian inverse in (8) adds one geometric factor \((1-p)^{-1}\), a bounded-degree numerator, and the displayed physical nome translation. Its finite coefficient count is polynomial in (21). This proves (10) for both groups.

The usual scalar-residue factors

\[
w_j(Q_s)=\frac{(Q_s/2+1)_{j-1}}{(j-1)!},\qquad
-\frac{(-1)^{Q_s}}2p^{Q_s},\qquad |Q_s|\le LN^2,
\tag{24}
\]

also preserve (10): \(j=O(N)\) gives an additional \(\exp(O_L(N\log(N+2)))\), and the nome window is only translated quadratically.

## Saturated even-cycle contribution

In the exact ordinary Cauchy decomposition, an even cycle \(C\) of length \(2n_C\) has the split

\[
\mathcal P_C(h)
=\frac{D_C}{1-(1-h)^{n_C}}+H_C(h).
\tag{25}
\]

Here \(D_C\) is the exact alternating center projector and \(H_C\) is the normal-holomorphic complementary multiplier on finite Laurent inputs. Select the first term for every cycle of a permutation whose cycles are all even. The resulting insertion period is precisely (8) with fixed paired alphabets, possibly with repeated center letters. Every selected cycle contributes one explicit scalar pole, and

\[
\frac{h}{1-(1-h)^{n_C}}
\tag{26}
\]

has \(O(N)\)-jet coefficients bounded by \(\exp(O_L(N\log(N+2)))\) after multiplying over all cycles. The remaining Cauchy scalar \(x^{-N(N-1)/2}\) has the same cost. The permutation normalization is \(1/N!\), so summing these selected terms does not incur a factorial loss.

Let \(\mathscr E_N^G[f]\) be this fully saturated even-cycle contribution to the complete physical current, with all input lengths summed as in (3). If \(J\le LN\), then

\[
\boxed{
\sum_{b=-m}^{J}\sum_{d=0}^{D}\sum_{|\nu|\le P}
\left|[h^bp^\nu z^d]\mathscr E_N^G[f]\right|
\le\exp\!\left(C_LN\log(N+2)\right).
}
\tag{27}
\]

Indeed, a permutation with \(c\) even cycles has scalar pole order \(c\), and the requested window requires only the insertion jets through \(J+c=O(N)\). Formula (10) and the scalar bounds apply uniformly. This includes contributions starting at every allowed deficit \(m-c\), with no restriction that the deficit or completed input length be sublinear.

The signed prefix theorem gives another exact description of the finite-order reduction: on a fully paired deformation, the normal jet through \(J\) is unchanged if the completed input-length sum is stopped at \(\min(N,2J)\). Every size at each retained length is still summed, and (27) was proved using the full kernel before any triangle inequality.

The complementary terms containing at least one \(H_C\), odd cycles, or the full side-labeled contacted chain functional are not included in \(\mathscr E_N^G\). Their dependence on unprojected centers is not removed by (12), and their bounds do not follow from (27). The remaining task is an exact signed contraction for those operators or a compatible determinant estimate for their actual integration classes.

## Complementary operator at the wall

The distinction is already exact for a two-cycle. For the balanced monomial \(U_1^kU_2^{-k}\), its complementary multiplier is

\[
H_2(h)[U_1^kU_2^{-k}]
=(-1)^k\frac{s^{|k|}-1}{1-s^2},\qquad
H_2(0)[U_1^kU_2^{-k}]
=-\frac{(-1)^k|k|}{2}.
\tag{28}
\]

In particular, for \(\chi_n(U_1,U_2)=2+(U_1/U_2)^n+(U_2/U_1)^n\),

\[
D_2[\chi_n]=0,\qquad H_2(0)[\chi_n]=n
\quad(n\text{ odd}).
\tag{29}
\]

Thus the odd-trace cancellation used by the paired period does not survive replacement of the exact center projector by the complementary operator. The multiplier in (28) records the unbounded input charge at normal order zero. Formula (29) identifies the missing contraction explicitly; it is not an estimate of its final signed contribution.
