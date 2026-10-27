# Balanced forest contact tube

Date: 2026-10-27. Batch 56, starting from `cedfce7`. A forest of zero-nome contacts between \(c\) original even chains has a useful invariant: its relative \(p\)-height is at most \(c-1\), its relative integer \(\tau\)-offset is at most the total length \(N\), and every original pair retains its exact height-and-parity wall balance. An ordered multivariable logarithmic tube consequently has contact order at least its rank. Its complete integral, including dependent pole factors and the original Ward-transformed insertion, has a uniform source and normal coefficient bound for growing \(c\).

For \(c=O(\log N)\), each such complete tube block has cubic-window and \(O(N)\)-jet norm

\[
\exp\!\left(O(N^{3/2}\log N+N(\log N)^2\log\log(N+3))\right).
\tag{1}
\]

This is a theorem for the explicitly defined complete multivariable cycle below. It is not yet a theorem for the physical sum of inherited cycles. The companion [inherited-cycle obstruction](macdonald-colored-forest-inherited-cycle-56.md) exhibits a genuine fixed unit-contour pole after two valid colored captures. Its nonzero residue prevents a fresh-unit-contour induction. Both of that family's explicitly prescribed continuations have completed coefficient bounds, with their different side incidences retained. A decomposition of the general physical cycle into the bounded blocks below, with controlled incidence and nome winding, remains necessary.

The [entry](../ENTRY.md) was reread in full. The style-markdown skill is used. Inputs are the [exact two-chain bath](macdonald-two-chain-inherited-contact-54.md), the [original base-period budget](macdonald-balanced-chain-contact-next-step-54.md), the [complete one-variable logarithmic contact estimate](macdonald-shifted-cluster-neutral-bound-55.md), and the [original Ward-filter bound](macdonald-compact-fourier-filter-bound-53.md). No mathematical computation or unchanged check was rerun.

## Original bath and forest invariant

Let \(k_1,\ldots,k_c\in2\mathbb N\), \(N=\sum_i k_i\), and use

\[
\tau=pt=-s,\qquad s=(1-h)^{1/2},\qquad
\nu=\log s,\qquad q=-sz.
\tag{2}
\]

The original letters are \(\tau^aX_i\), \(0\le a<k_i\). Before any contact the complete cross bath is

\[
K(\boldsymbol X)=\prod_{i<j}B_{k_i,k_j}(X_i/X_j).
\tag{3}
\]

The pair orientation can be chosen separately so that the longer chain is first. For an oriented pair of lengths \(k\ge l\), its exact formula is

\[
\begin{aligned}
B_{k,l}(v)=t^{-2kl}
&\frac{\theta(v;q)\theta(\tau^{k-l}v;q)}
{\theta(\tau^{-l}v;q)\theta(\tau^kv;q)}\\
&\times\prod_{a=1}^{l}
\frac{\theta(p\tau^{k-a}v;q)}{\theta(p\tau^{-a}v;q)}
\frac{\theta(\tau^{1-a}v/p;q)}{\theta(\tau^{k+1-a}v/p;q)}.
\end{aligned}
\tag{4}
\]

Write its signed theta array as \(E^{ij}_b(n)\). It has

\[
b\in\{-1,0,1\},\qquad -k_j\le n\le k_i,
\qquad
\sum_{n\equiv\epsilon\ (2)}E^{ij}_b(n)=0
\quad(b=-1,0,1;\ \epsilon=0,1).
\tag{5}
\]

The bound on \(n\) is in the displayed orientation; reversing both the pair and its ratio gives the corresponding reversed bound. Every denominator occurrence is a zero-nome divisor

\[
p^b\tau^nX_i/X_j=1.
\tag{6}
\]

There are \(L\le C Nc\) denominator occurrences, and the total number of signed theta occurrences is at most

\[
4\sum_{i<j}\min(k_i,k_j)+4\binom c2\le C Nc.
\tag{7}
\]

Select \(r\) independent equations (6), with underlying graph a forest \(\mathcal F\). In each component choose a root and solve them as

\[
X_i=p^{B_i}\tau^{A_i}Z_{C(i)},
\qquad B_{\mathrm{root}}=A_{\mathrm{root}}=0.
\tag{8}
\]

Here \(A_i,B_i\) are integers. Along an oriented forest edge,

\[
|B_i-B_j|\le1,\qquad
-k_i\le A_i-A_j\le k_j.
\tag{9}
\]

For vertices \(i,j\) in the same component, sum (9) along their simple path. Each lower bound uses the length of the departing vertex, and each upper bound uses the length of the arriving vertex. No vertex occurs twice in either sum. Therefore

\[
\boxed{
|B_i-B_j|\le c-1,\qquad |A_i-A_j|\le N.
}
\tag{10}
\]

In particular \(|B_i|\le c-1\) and \(|A_i|\le N\) with the root convention in (8). Any original theta factor restricted to one component has height at most \(c\) in absolute value and slope at most \(2N\). Between different components the corresponding bounds are \(2c-1\) and \(3N\), since the roots were normalized separately.

Substitution in one original pair shifts \(b,n\) by the same integers \(B_i-B_j,A_i-A_j\) in every factor. It consequently preserves (5), including separately at each shifted height and parity. This holds before combining that pair with any other pair and does not require a cluster to be a pure chain. A dependent divisor adds a pole factor at an existing intersection; it does not invalidate the balance or enlarge the forest potentials.

## Complete multivariable cycle

Order the forest edges as \(e_1,\ldots,e_r\). Put

\[
\delta=\frac1{8(c+1)},\qquad |u_{e_j}|=\delta^j.
\tag{11}
\]

Let \(v_i(\boldsymbol u)\) be the signed sum of the \(u_e\)'s on the root-to-\(i\) forest path, using the edge orientations in (8). Replace (8) by the whole tube

\[
\boxed{
X_i=p^{B_i}\tau^{A_i}Z_{C(i)}
\exp\!\left(\nu v_i(\boldsymbol u)\right).
}
\tag{12}
\]

Every \(v_i-v_j\) inside one component is a path sum with coefficients \(0,1,-1\). At a theta divisor whose wall argument is one, its zero-source factor is therefore

\[
1-\exp\!\left(\nu\,[a+v_i-v_j]\right),
\qquad a\in2\mathbb Z,\quad |a|\le2N.
\tag{13}
\]

If \(a\ne0\), the bracket has modulus at least one. If \(a=0\), let \(e_j\) be the first edge with nonzero coefficient in the path sum. On (11), its term has modulus \(\delta^j\), whereas all subsequent terms have total modulus at most \(\delta^{j+1}/(1-\delta)\). Hence

\[
\boxed{
|a+v_i-v_j|\ge\tfrac12\delta^r,
\qquad |a+v_i-v_j|\le C N.
}
\tag{14}
\]

The case of an identically zero bracket cannot occur for an original pair of distinct vertices: their forest path is nonempty. Thus this torus avoids every dependent hyperplane as well as the chosen edge hyperplanes. It encloses their complete meromorphic integrand; no derivative of a bath or carrier is split off or assigned a separate bound.

There are \(d=c-r\) remaining components. Order their roots and choose separated circles with relative radii

\[
|Z_a|=\exp(-\Lambda_c a/M),\qquad
\Lambda_c=\Lambda_0(c+1),
\qquad \Lambda_0>8\beta.
\tag{15}
\]

One common root scale is divided out. All insertions here have total original gauge charge zero, so that quotient does not change the functional. Equation (15) specifies \(d-1\) independent relative circles.

The incidence matrix of a rooted forest is unimodular. The original logarithmic volume form consequently transforms, up to its retained orientation sign, as

\[
\prod_{i\ne\mathrm{global\ root}}\frac{dX_i}{X_i}
=\pm\nu^r
\prod_{e\in\mathcal F}du_e
\prod_{a\ne\mathrm{global\ component}}\frac{dZ_a}{Z_a}.
\tag{16}
\]

For a carrier \(F\), define the complete forest-tube functional by integrating the entire \(K(\boldsymbol X)F(\boldsymbol X)\) on (11), (12), and (15), with the measure (16) divided by \((2\pi i)^{c-1}\). Denote it by \(\mathscr T_{\mathcal F,\sigma}[F]\), where \(\sigma\) retains the edge order, root order, and orientation. This is a specified local flag cycle with its spectator periods present. A multiple pole or dependent divisor remains inside this same integral.

## Uniform normal estimate

Take fixed positive \(\beta,\eta\), with \(\eta\) sufficiently small, and

\[
\begin{gathered}
M\ge N,\qquad |p|=e^{-\beta/M},\qquad
|z|=e^{-\gamma_c/M},\qquad
|h|\le\rho=\frac{\eta}{NM},\\
\gamma_c=\gamma_0(c+1)^2,
\end{gathered}
\tag{17}
\]

where \(\gamma_0\) is a sufficiently large fixed multiple of \(\Lambda_0+\beta\). Then \(|\nu|\le C\eta/(NM)\). Equations (10)--(15) imply all of the following uniformly on the full \(p,z\) circles.

* Inside a component, a nonzero \(p\)-height is radially separated from a zero-source theta divisor by at least \(b/M\). An odd zero-height argument stays near \(-1\).
* Between two components, (15) separates every shifted zero-source divisor by at least \(b/M\), since its root spacing dominates the possible \(p\)-height difference.
* Every positive or negative nonzero nome translate is separated from all these arguments by the choice of \(\gamma_c\).
* A zero-source factor in the even zero-height class is exactly of the form (13), with the lower bound (14).

For the last class, factor

\[
1-e^{\nu w}=-\nu w V_w(\nu),
\qquad V_w(\nu)=\frac{e^{\nu w}-1}{\nu w},
\qquad V_w(0)=1.
\tag{18}
\]

The functions \(V_w\) and their inverses are uniformly bounded for all \(w=a+v_i-v_j\) used here. By (5), the exponent of \(\nu\) cancels exactly in every shifted height-and-parity class of every original pair. The same balance cancels the common source-positive wall product. The quotient of the remaining linear forms in (18) costs at most

\[
\exp\!\left(CNc\,[\log(N+2)+c\log(c+1)]\right)
\tag{19}
\]

by (7) and (14). This is the explicit cost of keeping all simultaneous and higher-order contact factors complete.

For the other factors, match numerator and denominator occurrences within their original pair and height-and-parity class. The total logarithmic displacement is bounded by

\[
C\left(\sum_{i<j}k_i k_j+Nc\right)|\nu|
\le C N^2|\nu|.
\tag{20}
\]

The forest potentials and the \(u\)-path sums cancel from each paired displacement. The full theta logarithmic derivative, with its zero-source factor removed when (18) is used, obeys the same bound as in batch 55,

\[
|a\partial_a\log\theta(a;q)|\le C M\log(M+2).
\tag{21}
\]

For the extracted class this is applied only to the source-positive factor. Its bound follows from the convergent sum \(\sum_{j\ge1}e^{-bj/M}/(1-e^{-bj/M})\). The larger \(\gamma_c\) only improves that estimate. Equations (20)--(21) cost \(\exp(CN\log(M+2))\).

Finally, the scalar \(t^{-2\sum_{i<j}k_i k_j}\) has bounded normal cost and a nonincreasing positive \(p\)-power modulus. Combining these facts gives

\[
\boxed{
\sup_{\mathrm{tube}}|K|
\le\exp\!\left(CNc\log(NM+2)+CNc^2\log(c+1)\right).
}
\tag{22}
\]

After (18), the integrand is holomorphic in \(\nu\) throughout (17), uniformly on the fixed \(u\)-circles. Since \(\nu/h\) is holomorphic at zero, (16) proves the complete contact-order statement

\[
\boxed{
\mathscr T_{\mathcal F,\sigma}[F]/h^r
\text{ is normal-holomorphic},
}
\tag{23}
\]

and bounds it by the right side of (22) times a constant to the power \(c\) and \(\sup|F|\). The lengths of the normalized \(u\)-circles are at most one, so they add no adverse volume factor. This proof covers dependent intersections without expanding a confluent residue into individual derivatives.

## Original insertion and current

Let \(F_0\) be the original finite central or diffuse filter with a normalized first-mode or adjoint mark, with its original threshold. Put \(B=K+r_{\mathrm{mark}}\), and apply the exact Ward-history operator \(\mathcal O_{\mathfrak h}\) on the original \(N\) labels before forming (12).

The original gauge alphabet on every tube has radial spread

\[
\max_{i,a;j,b}
\left|\log\left|\frac{\tau^aX_i}{\tau^bX_j}\right|\right|
\le\frac{C(c+1)^2}{M}.
\tag{24}
\]

The \(p\)-heights contribute \(O(c/M)\), the root circles contribute \(O(c^2/M)\), and the integer slopes and logarithmic tubes contribute \(O(1/M)\). The assembled coefficient support is at most \((2B+1)^{N-1}\). The history has at most \(N-1\) scalar inverses, each bounded by \(CM\), and its joint zero-charge projector has norm one. Consequently

\[
\boxed{
\sup_{\mathrm{tube}}|\mathcal O_{\mathfrak h}F_0|
\le\exp\!\left(CN\log(NM+2)+\frac{CB(c+1)^2}{M}\right).
}
\tag{25}
\]

The whole transformed insertion stays inside the complete integral. No raw filter value is substituted after the Ward inverse has changed it, and no derivative-order assumption is used.

Let \(G_{k_i}\) be the actual internal chain scalar and \(c_{\mathrm{ab}}\) the complete abelian current. Define the associated tube blocks

\[
\mathcal J^U_{\mathcal F,\sigma}
=\left(\prod_iG_{k_i}\right)
\mathscr T_{\mathcal F,\sigma}[\mathcal O_{\mathfrak h}F_0],
\qquad
\mathcal J^{SU}_{\mathcal F,\sigma}
=c_{\mathrm{ab}}^{-1}\mathcal J^U_{\mathcal F,\sigma}.
\tag{26}
\]

The abelian inverse is applied exactly once, before any coefficient extraction. The existing paired-chain estimate bounds \(\prod_i(hG_{k_i})\) by \(\exp(CN\log(NM+2))\), and the full abelian inverse costs at most \(\exp(CM)\). Thus

\[
\boxed{
h^{c-r}\mathcal J^G_{\mathcal F,\sigma}
\text{ is normal-holomorphic},\qquad G=U,SU,
}
\tag{27}
\]

\[
\boxed{
\sup_{(17)}|h^{c-r}\mathcal J^G_{\mathcal F,\sigma}|
\le\exp\!\left(
CM+CNc\log(NM+2)+CNc^2\log(c+1)
+\frac{CB(c+1)^2}{M}
\right).
}
\tag{28}
\]

The original flag incidence and \(1/N!\) may be attached to a specified block. Summing the already bounded number \(\exp(O(N\log N))\) of Ward histories preserves the budgets below, provided the same cycle specification is retained for each history.

## Coefficient window and polar projection

The block has a definite Laurent/source expansion. For a pair between different component roots, invert its ratio if necessary and expand the zero-source factors in the smaller-root ratio specified by (15). These orientations form an acyclic total order. At fixed source degree, the carrier and source factors have finite negative root bandwidth; an acyclic flow with fixed root charges has only finitely many nonnegative exponent choices. Root constant extraction therefore leaves a finite Laurent polynomial in \(p\) from these factors.

Inside a component, first make the exact normal cancellation (18). A remaining zero-source denominator with nonzero \(p\)-height can be inverted into a monomial times \(1-p^d\tau^a e^{\nu v}\), where \(1\le d\le c\), \(|a|\le2N\), and \(|v|\le1\). Its roots lie outside the \(p\)-circle in (17) if \(\beta\gg\eta\). The positive-source products converge normally by the same \(\gamma_c\) separation. The internal chain factors and the complete abelian inverse retain their previously matched expansions. Cauchy extraction on (17) consequently computes this specified block's Laurent/source coefficients. This establishes a coefficient convention for the block; equality with an inherited physical cycle is a separate statement.

For source windows \(P,D\), choose

\[
M=N+(c+1)\sqrt{P+D+1}.
\tag{29}
\]

Then \((\beta P+\gamma_cD)/M\le CM\). Extraction through normal order \(J\) costs at most \((J+1)(NM/\eta)^J\). Therefore, for fixed \(A\),

\[
\begin{gathered}
c\le A\log(N+2),\qquad P,D\le AN^3,
\qquad J\le AN,\qquad B\le AN^2,
\end{gathered}
\tag{30}
\]

every block satisfies

\[
\boxed{
\sum_{j=0}^{J}\sum_{|a|\le P}\sum_{b=0}^{D}
\left|[h^jp^az^b]\,h^{c-r}\mathcal J^G_{\mathcal F,\sigma}\right|
\le\exp\!\left(
C_A N^{3/2}\log(N+2)
+C_A N(\log(N+2))^2\log\log(N+3)
\right).
}
\tag{31}
\]

The estimate is uniform in all even chain lengths, all original zero-nome forest labels, their orders, all dependent pole multiplicities, and both \(U\) and \(SU\). It is subquadratic in logarithmic norm.

For the original rank-\(N\) polar projection put \(m_N=N/2\) and \(d=c-r\le m_N\). The unchanged normal coordinate gives exactly

\[
\boxed{
\operatorname{pr}_{<m_N}(h^{m_N}\mathcal J^G_{\mathcal F,\sigma})
=h^{m_N-d}\sum_{j=0}^{d-1}h^j
[h^j](h^d\mathcal J^G_{\mathcal F,\sigma}).
}
\tag{32}
\]

Every coefficient on the right is covered by (31). These finite polar projections can be evaluated on the original \(O(N^{-2})\) normal disk using their coefficient bounds. The complete cubic-window germ is only bounded on the smaller radius (17), which is \(O(N^{-5/2}/\log N)\) at the upper end of (30); no larger whole-germ disk is inferred.

## What the cycle count does and does not prove

There are at most \(L=O(Nc)\) original denominator labels. Choosing an ordered independent subset, its orientations, component roots, and root ordering gives at most

\[
\boxed{
\#\{\text{these specified forest-tube labels}\}
\le\exp\!\left(Cc\log(Nc+2)\right).
}
\tag{33}
\]

For example, \((1+2L)^c c^{2c}\) is a sufficient overcount. A dependent divisor changes the integrand of a tube, not the number of its independent forest edges. This count controls the candidate block labels; it is not a bound on the coefficients with which a transported physical cycle uses them.

A physical component-band theorem would now follow from an actual identity

\[
\Gamma_{\mathrm{inherited}}
=\sum_{\mathcal F,\sigma}
n_{\mathcal F,\sigma}\Gamma_{\mathcal F,\sigma},
\tag{34}
\]

in the relevant meromorphic homology, with its physical source expansion and a subquadratic logarithmic bound on \(\sum|n_{\mathcal F,\sigma}|\). This identity must either exclude nonzero nome winding by a valid multivariable separator or include and bound the resulting extra cycles. Equations (10), (23), (31), and (33) do not supply (34).

The companion's actual two-colored-capture example shows why inherited side labels cannot be erased: a pole at \(w=1\) survives the complete bath, and changing its side changes a nonzero simple-pole coefficient of the full current. The next task is therefore a recursive cycle certificate that keeps those side labels and all complete contacts. The present result supplies its quantitative local block theorem and a finite forest-label set, while leaving the global physical-cycle construction explicit as the remaining gap.
