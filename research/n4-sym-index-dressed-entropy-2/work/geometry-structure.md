# Positive maximizing core and electric majorization

Date: 2026-10-28. Status: analytic derivation, not independently reviewed. The original coefficient-window entropy proposition remains unresolved.

This note proves a structural restriction on the *global* maximizing cores of the fixed gravitational functional in [the problem](../input/81-n4-sym-index-dressed-entropy.md), and a charge-mixing inequality for that functional. Every maximizing core has five strictly positive charges. Its possible nonzero dressing components belong to the ordinary sector, one angular direction, one electric direction, or two electric directions. At fixed spin difference, equalizing the three electric index charges can only increase the comparison entropy; their equal configuration is its unique maximum at fixed sum. None of these statements gives an index-coefficient bound.

The cone, compactness, and the basic sheet identities were recorded in the read-only input [geometry.md](../../n4-sym-index-dressed-entropy/work/geometry.md) and [facet-entropy.md](../../n4-sym-index-dressed-entropy/work/facet-entropy.md), at commit `fa83ee2`. The phase count agrees with the source's indicial phase structure; it is not claimed as a new physical prediction. The direct maximizing-core argument and the resulting majorization inequality below are derived here from the exact algebraic formulation. For context, the source discusses the nine indicial phase types and restrictions on chemical-potential signs in [§4 and Appendix C](https://arxiv.org/html/2501.17217v2#S4).

## Local projection

Write

\[
Q=q_1+q_2+q_3,\quad H=Q+\tfrac12,\quad
K=q_1q_2+q_1q_3+q_2q_3,\quad
j=\tfrac12(j_1+j_2),
\]
\[
A=K-j,\qquad
F=q_1q_2q_3+\tfrac12j_1j_2-HA,\qquad
D=A+H^2.
\tag{1}
\]

Every positive-entropy point in \(\overline B\) lies on the regular sheet and has all pairwise inequalities strict. Indeed, the electric pair inequalities give \(Q\ge0\), so \(H\ge1/2\); hence \(F=0\) and \(A>0\) imply the other strict sheet condition \(P=HA>0\). An electric pair sum equal to zero would give \(K\le0\) and hence \(A\le0\). A vanishing angular pair sum makes all electric charges nonnegative and gives \(P\le q_1q_2q_3<HK=HA\), a contradiction. Finally, the exact identity

\[
(q_i+j_1)(q_i+j_2)
=(1+2q_k+2q_l)(A+q_i^2),
\qquad \{i,k,l\}=\{1,2,3\},
\tag{2}
\]

excludes a vanishing mixed pair sum because its right side is strictly positive.

Let \(n=(1,1,1,-1,-1)\), which spans the kernel of \(\pi\). Differentiation along \(b\mapsto b+un\) gives

\[
H_u=3,\quad A_u=2H,\quad P_u=A,\qquad
F_u=-2(A+H^2)=-2D<0.
\tag{3}
\]

Consequently \(\pi\) is a local real analytic coordinate map on \(B\) at every positive-entropy point. Write \(S_0(\beta)=2\pi\sqrt{A(b(\beta))}\) in any such chart. No assertion that \(\pi(B)\) fills the entire charge cone is needed.

Define five derivatives along the projected physical charge directions:

\[
g_i=\partial_{\beta_i}S_0\quad(i=1,2,3),\qquad
g_p=\partial_{\beta_4}S_0,\qquad
g_q=\sum_{i=1}^3\partial_{\beta_i}S_0-\partial_{\beta_4}S_0.
\tag{4}
\]

Their exact values are

\[
\boxed{
g_i=\frac{\pi M_i}{\sqrt A D},\qquad
M_i=Hq_kq_l-A(q_i+\tfrac12),
}
\tag{5}
\]
\[
\boxed{
g_p=\frac{\pi(Hj_2-A)}{2\sqrt A D},\qquad
g_q=\frac{\pi(Hj_1-A)}{2\sqrt A D}.
}
\tag{6}
\]

For example, changing the physical charge \(q_i\) by \(d\beta_i\), then compensating in the kernel direction to restore \(F=0\), requires

\[
du=\frac{q_kq_l-A-H(q_k+q_l)}{2D}\,d\beta_i.
\]

Substitution in \(dA=(q_k+q_l)d\beta_i+2Hdu\) gives (5). Changing \(j_1\) directly gives (6), and the \(j_2\) derivative follows in the same way. These formulas obey the required balance identity

\[
\sum_iM_i=Hj-A,\qquad \sum_i g_i=g_p+g_q.
\tag{7}
\]

## Global maximizing core

Fix \(\alpha\in\mathscr D\), choose any maximizing core \(b\), and choose any nonnegative physical dressing \(r\) with \(\pi(b+r)=\alpha\). Such a core exists and has positive entropy: the six feasibility bounds make the core set compact, and a sufficiently small equal-charge core is strictly feasible. These facts follow directly from the displayed sheet and were proved in the input geometry note.

The five derivatives in (4)–(6) satisfy

\[
\boxed{g_i\ge0,\quad g_p\ge0,\quad g_q\ge0.}
\tag{8}
\]

To prove this, decrease the projected core charge in any one of the five physical generator directions and increase the corresponding dressing component by the same amount. Equation (3) provides an actual nearby core on the sheet; strict pair inequalities keep it regular. The new core and dressing are feasible at the *same* \(\alpha\). Maximality therefore forbids a negative derivative. If a dressing component is already positive, the opposite perturbation is feasible as well. Thus

\[
r_i>0\Rightarrow g_i=0,\qquad
r_{j_1}>0\Rightarrow g_p=0,\qquad
r_{j_2}>0\Rightarrow g_q=0.
\tag{9}
\]

These are direct feasible variations, not an assumed differentiability or concavity property of the global entropy envelope.

Equations (5) and (8) force every electric core charge to be strictly positive. If, for example, \(q_3\le0\), the strict pair inequalities imply \(q_1,q_2>0\), and

\[
M_1=Hq_2q_3-A(q_1+\tfrac12)<0,
\]

contradicting (8). Equation (6) likewise gives

\[
\boxed{q_1,q_2,q_3>0,\qquad
j_1,j_2\ge A/H>0.}
\tag{10}
\]

Thus the negative-charge parts of the prescribed regular sheet can be removed from the *maximizing* problem throughout \(\mathscr D\). This statement is stronger than positivity of the total dressed charges, and does not assert that every regular core is positive.

## Dressing support

At an angular zero, every electric derivative is strictly positive. For definiteness, suppose \(g_p=0\), so \(j_2=A/H\). Set \(s=q_k+q_l\). The two sheet identities give

\[
\boxed{
(q_i+j_2)\left[q_kq_l-j_2(q_i+\tfrac12)\right]
=j_2(s+\tfrac12)(H+j_2)>0.
}
\tag{11}
\]

Here one may first use \(j_1=2K-(2H+1)j_2\), substitute it into \(F=0\), and collect the terms. Since all factors on the right and \(q_i+j_2\) are positive, (11) implies \(M_i>0\) for all three indices. The other angular case is symmetric.

It follows that an electric and an angular derivative cannot both vanish at a maximizing core. Both angular derivatives cannot vanish either: (7) would then make the sum of the three strictly positive electric derivatives zero. Finally, all three electric derivatives cannot vanish, because (7) and (8) would force both angular derivatives to vanish.

By complementarity (9), every nonzero dressing therefore belongs to exactly one of the following support classes:

* One angular component, with all electric components and the other angular component zero.
* One or two electric components, with both angular components zero.

The zero dressing is also allowed. These give one ordinary support type, two angular types, three single-electric types, and three double-electric types. At an interface, a zero derivative need not correspond to a strictly positive dressing, so the support classification does not require an artificial phase assignment there.

If \(g_i=g_k=0\), then

\[
M_i-M_k=-(q_i-q_k)(A+Hq_l)=0.
\tag{12}
\]

Equation (10) makes the second factor strictly positive, and hence \(q_i=q_k\). Two positively dressed scalar directions have exactly equal core charges, even when their total index charges differ.

## Electric ordering

For every maximizing core and every pair \(i,k\),

\[
\boxed{\alpha_i\ge\alpha_k\Longrightarrow q_i\ge q_k
\Longrightarrow g_i\le g_k.}
\tag{13}
\]

The second implication follows from (12). For the first, the charge constraints give

\[
\alpha_i-\alpha_k=q_i-q_k+r_i-r_k,
\tag{14}
\]

because the spin and angular-dressing contributions cancel. If \(\alpha_i\ge\alpha_k\) but \(q_i<q_k\), then \(r_i>r_k\ge0\). Thus \(g_i=0\) by (9), while (12) gives \(g_i>g_k\), contradicting \(g_k\ge0\).

In particular, equal electric index charges force equal electric core charges at every global maximizer. If \(\alpha_i>\alpha_k\) and \(r_k>0\), then \(g_k=0\), and (13) together with (8) gives \(g_i=0\). Equation (12) gives \(q_i=q_k\), after which (14) implies \(r_i>r_k>0\). Thus with distinctly ordered electric budgets, the positively dressed electric directions form an initial segment of the largest budgets; there are at most two of them.

## Majorization inequality

At fixed \(v=\alpha_4\), let

\[
\alpha(t)=\alpha-t e_i+t e_k,
\qquad
0\le t\le\frac{\alpha_i-\alpha_k}{2},
\qquad \alpha_i\ge\alpha_k.
\tag{15}
\]

The entire segment stays in \(\mathscr D\). Then

\[
\boxed{
\widehat s_{\mathrm{dress}}(\alpha(t))
\text{ is nondecreasing in }t.
}
\tag{16}
\]

This does not assume differentiability of the envelope across a phase interface. At any fixed \(t\), choose a maximizing core and dressing. Keep that dressing fixed and use the local projection chart (3) to move the core by the projected increment \(h(-e_i+e_k)\). The resulting feasible core gives

\[
\liminf_{h\downarrow0}
\frac{\widehat s_{\mathrm{dress}}(\alpha(t+h))-
\widehat s_{\mathrm{dress}}(\alpha(t))}{h}
\ge g_k-g_i
=\frac{\pi(q_i-q_k)(A+Hq_l)}{\sqrt A D}\ge0.
\tag{17}
\]

The envelope is continuous. One can use the input continuity theorem, or obtain lower continuity directly from this same local chart with fixed dressing; uniform compactness of maximizing cores gives upper continuity. A continuous function whose lower right Dini derivative is everywhere nonnegative on an interval is nondecreasing. To see this, add an arbitrarily small positive linear function. A decrease would force that tilted function to attain its maximum before the right endpoint, contradicting its strictly positive lower right derivative. This proves (16), including every interior interface.

Consequently \(\widehat s_{\mathrm{dress}}\) is Schur concave in the three electric index charges at fixed spin difference. Explicitly, if \(u\) majorizes \(u'\), both have the same sum, and \((u,v),(u',v)\in\mathscr D\), then

\[
\boxed{
\widehat s_{\mathrm{dress}}(u',v)
\ge\widehat s_{\mathrm{dress}}(u,v).
}
\tag{18}
\]

Here majorization has its usual finite-dimensional meaning: after sorting in decreasing order, the first and first-two partial sums of \(u\) are at least those of \(u'\), and their total sums agree. The elementary characterization by a finite sequence of pair-equalizing transfers and permutations turns (16) into (18).

The function need not be strictly Schur concave, because a transfer within two already dressed electric directions can leave the entropy constant. Nevertheless, at fixed \(v\) and fixed electric sum its maximum is uniquely at equality. With \(m=(\alpha_1+\alpha_2+\alpha_3)/3\),

\[
\boxed{
\widehat s_{\mathrm{dress}}(\alpha_1,\alpha_2,\alpha_3,v)
\le\widehat s_{\mathrm{dress}}(m,m,m,v),
}
\tag{19}
\]

and equality holds only if \(\alpha_1=\alpha_2=\alpha_3\). To prove strictness otherwise, choose a largest and smallest electric budget. If the corresponding core charges were equal, ordering (13) would make all three core charges equal. Unequal budgets would then require some positive electric dressing, forcing all three equal electric derivatives to vanish, which was excluded above. Thus \(q_{\max}>q_{\min}\), and (17) is strictly positive for the initial transfer. Continuing by nondecreasing transfers reaches the equal-budget point and preserves that strict gain.

## Consequence for the index problem

The support cone and integral linear symmetries found in the previous unit do not themselves contradict the conjecture. The present result supplies a stronger necessary feature of an affirmative answer: the exact all-rank local coefficient-window rates would have to be Schur concave in the electric index charges at fixed spin difference, with the strict maximum (19). This is compatible with the known scalar plateaux because their flat transfers are between already dressed directions, not a complete equalization of all three budgets.

No such majorization theorem for the exact signed coefficients is proved here. In particular, symmetry of the index and positive dimensions before signing do not imply it. A controlled violation of (18) by the actual limiting coefficient envelope would refute the original proposition, while proving an index analogue would provide a new reduction of its unequal-electric-charge sectors. Establishing either requires signed coefficient control beyond the geometric argument.

## Algebra check

One exact symbolic expansion was run with an inline script through `uv run --no-project --with sympy python -`. It checked all five projected-gradient numerators, the balance identity (7), the electric difference identity (12), and the angular-boundary identity (11) after substituting \(j_1=2K-(2H+1)j_2\). The output was `PASS: gradient, balance, ordering, and angular-boundary polynomial identities.` This checks the displayed algebra only; the feasible-variation and Dini arguments are supplied above. No floating-point optimization or independent review was performed.
