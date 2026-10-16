# Normalized edge estimate for the Pieri expansion

This note sharpens the explicit constants in the all-mode operator theorem of [macdonald-cycle.md](macdonald-cycle.md). It uses the established extended Pieri operator and heap cancellation without changing either construction. The new step is to normalize the graph edge weights, sum over inactive rows, and prune inactive leaves before the spanning-tree estimate. The resulting coefficient bound has \(\log C(e^{-\beta},e^{-\beta})\leq\pi^2/(2\beta)+O(\log(1/\beta))\), improving the previously recorded \(O(\beta^{-3})\). Consequently the exact four-charge boundary-window estimate has modulus \(O(\sqrt\epsilon)\). This is a new derivation awaiting independent review.

## Distance-dependent interaction

For positive row gap \(\delta\geq1\), the exact subtraction identity gives

\[
\|F(\delta,d)-1\|_{T,V}
\leq
\frac{(V+T)(1+T)V^{\delta-1}T^{d-1}}
{(1-V^\delta T^d)(1-V^{\delta-1}T^d)}.
\]

The right side decreases with \(\delta\). Thus the full-lattice extension used in the all-mode theorem satisfies

\[
\|g_*(\delta,d)\|_{T,V}\leq b_d,
\qquad
b_d=
\max\!\left\{\mathbf1_{d=1},
\frac{(V+T)(1+T)T^{d-1}}
{(1-VT^d)(1-T^d)}\right\}
\quad(\delta\in\mathbb Z).
\]

Define

\[
p_d=\frac{b_d}{1+b_d},
\qquad
H=\sum_{d\geq1}\log(1+b_d),
\qquad
P=\sum_{d\geq1}p_d.
\]

Both sums are finite for fixed \(0<T,V<1\). The letter \(H\) here is an edge sum, distinct from the finite-rank measure prefactor in the insertion formula.

## Inactive-leaf summation

Fix an active set \(A\), but allow every row outside \(A\) to be inactive. The permitted edges join an inactive upper row \(i\notin A\) to an active lower row \(j\in A\), with \(i<j\). Isolated inactive vertices are omitted from the polymer support. Let \(\mathcal E_A\) be the full set of permitted edges. Independently retaining each edge \(e\) with probability \(p_e=b_e/(1+b_e)\) gives the exact identity

\[
\sum_{\substack{G:\text{all active vertices}\\\text{lie in one component}}}
\prod_{e\in G}b_e
=\prod_{e\in\mathcal E_A}(1+b_e)
\Pr\{\text{all active vertices lie in one component}\}.
\]

Every occupied inactive vertex is adjacent to an active vertex, so the event on the right is precisely connectedness of the polymer support. For a singleton active set, the event is automatic, including the graph without edges.

A graph in this event contains a tree connecting all active vertices. Prune the inactive leaves from such a tree. The resulting reduced tree retains all active vertices and has no inactive leaf. Conversely, the presence of any such reduced tree is sufficient to connect all active vertices. The union bound therefore gives

\[
\boxed{\quad
\sum_{G\text{ connected on its support}}\prod_{e\in G}b_e
\leq e^{H|A|}
\sum_{\substack{\tau\text{ reduced tree}\\\text{active set }A}}
\prod_{e\in\tau}p_e.
\quad}
\]

The sum includes all possible inactive supports before taking this bound. The product estimate uses only one copy of the distance sum per active row: every inactive neighbor lies above it. The tree incidence sum is likewise at most \(P\) at either vertex type, because an active vertex has only upper inactive neighbors and an inactive vertex has only lower active neighbors.

For polymers containing a prescribed inactive root, retain that root while pruning all other inactive leaves. The root must have at least one active child; every other inactive vertex also has at least one active child because its parent is active. This removes the constant term from the inactive-root recursion below. Inactive leaf decorations have already been summed into \(e^{H|A|}\), so they must not be counted again as tree vertices.

## Explicit activity radius

Keep the polymer weight \(w_\gamma=\prod_{e\in E_\gamma}b_e\), active degree \(r_\gamma\), and support size \(s_\gamma\) of the all-mode proof. Fix any \(0<c\leq1\). Every occupied inactive vertex has at least one incident edge, so

\[
e^{c s_\gamma}\prod_{e\in E_\gamma}b_e
\leq e^{c r_\gamma}\prod_{e\in E_\gamma}(e^c b_e).
\]

Define the modified edge sums

\[
H_c=\sum_{d\geq1}\log(1+e^c b_d),
\qquad
P_c=\sum_{d\geq1}\frac{e^c b_d}{1+e^c b_d}.
\]

They satisfy

\[
H_c\leq H+(e^c-1)P,
\qquad P_c\leq e^cP.
\]

Set

\[
\delta_c=\frac{c}{8(P_c+1)},
\qquad
V_c=\exp(P_c\delta_c)-1,
\qquad
z_c=\delta_c\exp(-c-H_c-P_cV_c).
\]

After summing inactive decorations, the reduced-tree estimate bounds the sums rooted at an active and inactive row by the least nonnegative solutions

\[
U=z e^{c+H_c}\exp(P_cV),
\qquad
V=\exp(P_cU)-1.
\]

As in the original tree estimate, allowing repeated row labels only enlarges these sums, and the exponential accounts for permutations of children. The subtraction of \(1\) imposes the required active child at every inactive vertex. At \(z=z_c\), the region \(U\leq\delta_c\), \(V\leq V_c\) is preserved by the recursion. For every row \(i\), therefore,

\[
\sum_{\gamma:\ i\in V_\gamma}
z_c^{r_\gamma}w_\gamma e^{c s_\gamma}
\leq \delta_c+e^{P_c\delta_c}-1
<\frac c2.
\]

For completeness, \(P_c\delta_c\leq c/8\), so the left side is at most

\[
\frac c8+\frac c8e^{1/8}
<\frac c2.
\]

The heap ratio argument applies with \(e^{c s_\gamma}\) in place of \(e^{s_\gamma}\). Its factor-two margin still holds: doubling the activities makes the site sum less than \(c\). The weighted pyramid sum is at most \(Nc/2\). Thus, with the same coefficient-majorant matrix norm as the all-mode theorem,

\[
\boxed{\qquad
\sum_{m\geq1}z_c^m\|M_{p_m}\|_{\mathcal B}
\leq\frac{Nc}{2},
\qquad
\|M_{p_m}\|_{\mathcal B}\leq NC^m,
\quad C=z_c^{-1}.
\qquad}
\]

All norms here retain the independent coefficient directions in \(t\) and \(v\). No equality between the formal parameters or correlation between their complex phases is imposed.

## Equal-radius estimate

Set \(T=V=\rho=e^{-\beta}\), with \(0<\beta\leq1\). The positive-gap majorant becomes

\[
\frac{2(1+\rho)\rho^d}
{(1-\rho^{d+1})(1-\rho^d)}
\leq\frac{4e^{-\beta d}}{(1-e^{-\beta d})^2}
=\operatorname{csch}^2(\beta d/2).
\]

For \(d=1\), the extra value \(1\) in the definition of \(b_d\) also obeys this bound. Consequently

\[
p_d\leq\operatorname{sech}^2(\beta d/2),
\qquad
\log(1+b_d)\leq2\log\coth(\beta d/2).
\]

Both right sides decrease with \(d\). Comparing their sums with integrals proves the explicit inequalities

\[
\boxed{\qquad
P\leq\frac2\beta,
\qquad
H\leq\frac{\pi^2}{2\beta}.
\qquad}
\]

Here \(\int_0^\infty\operatorname{sech}^2(x/2)\,dx=2\) and \(\int_0^\infty 2\log\coth(x/2)\,dx=\pi^2/2\). The latter follows by integrating the absolutely positive series \(\log\coth(x/2)=2\sum_{n\geq0}e^{-(2n+1)x}/(2n+1)\).

Choose \(c=\beta\) in the explicit radius. Then

\[
\log C
=H_\beta+P_\beta V_\beta+\beta
+\log\frac{8(P_\beta+1)}\beta
\leq
\frac{\pi^2}{2\beta}
+O\!\left(\log\frac1\beta\right).
\]

For example, a bound valid throughout \(0<\beta\leq1\) is

\[
\log C\leq\frac{\pi^2}{2\beta}
+2\log\frac1\beta+K_0,
\qquad
K_0=2(e-1)+\frac{e^{9/8}}4+1+\log\!\big(8(2e+1)\big).
\]

Indeed, \(H_\beta-H\leq2(e-1)\), \(P_\beta\leq2e^\beta/\beta\), and \(P_\beta V_\beta\leq e^{9/8}/4\). The crucial improvement is that \(V_\beta=O(\beta)\), whereas retaining inactive leaves in the tree recursion would have given an inactive-root sum bounded below by \(1\).

The [corner estimate](corner-insertion.md) uses \(K=2C\), and the [global hook estimate](subexponential-hook.md) permits the effective insertion constant \(Q=e^\xi K^2\) for any fixed \(\xi>0\). Consequently

\[
\boxed{\qquad
\log Q\leq\frac{\pi^2}{\beta}
+O\!\left(\log\frac1\beta\right).
\qquad}
\]

## Uniformity in the second Macdonald radius

The leading bound on \(C\) is uniform in \(0<V<1\). Indeed, with \(T=e^{-\beta}\),

\[
b_d\leq
\frac{(1+T)^2T^{d-1}}{(1-T^d)^2}
=\cosh^2(\beta/2)\operatorname{csch}^2(\beta d/2).
\]

The extra value \(1\) at \(d=1\) also obeys this inequality for \(0<\beta\leq1\). Writing \(A_\beta=\cosh^2(\beta/2)\), the same integral comparisons give

\[
H\leq\frac{\pi^2}{2\beta}
+\frac{2(A_\beta-1)}\beta,
\qquad
P\leq\frac{2A_\beta}\beta.
\]

Since \(A_\beta=1+O(\beta^2)\), the reduced-tree construction with \(c=\beta\) proves

\[
\boxed{\qquad
\log C(e^{-\beta},V)
\leq\frac{\pi^2}{2\beta}
+O\!\left(\log\frac1\beta\right)
\quad\text{uniformly in }0<V<1.
\qquad}
\]

Thus \(\log Q\leq\pi^2/\beta+O(\log(1/\beta))\) uniformly in the second Macdonald radius. Other prefactors, including the global hook prefactor, need not be uniform as \(V\uparrow1\); they disappear after taking the large-rank limit at each fixed set of radii.

## Boundary-window consequence

Combine the uniform operator constant with the rank-independent coefficient-norm tube in [corner-insertion.md](corner-insertion.md#global-hook-refinement). Set \(T=e^{-\beta}\), \(U=V=e^{-\epsilon}\), and enlarge only the thermal background to \(U'=e^{-\epsilon/2}\). Then \(L=TU/V=T<1\). The perturbation sum in that tube is bounded by \(O(\epsilon^{-1}QR)\), uniformly when \(QR\leq1/2\). Therefore a transverse radius \(R=c_0\epsilon^2/Q\), with a sufficiently small absolute constant \(c_0>0\), satisfies the strict tube condition for small \(\epsilon\). Its logarithmic cost is

\[
\log R^{-1}\leq\frac{\pi^2}\beta
+O\!\left(\log\frac1\beta+\log\frac1\epsilon\right).
\]

For the bounded four-charge window, the canonical upper cost is \(L_0\beta+2L_0\epsilon+\epsilon\log R^{-1}\). Taking \(\beta=\pi\sqrt{\epsilon/L_0}\), for fixed \(L_0>0\), yields

\[
\boxed{\quad
\limsup_{N\to\infty}\frac1{N^2}
\log\!\left(1+
\sum_{\substack{0\leq a_3\leq\epsilon N^2\\
0\leq a_1,a_2\leq L_0N^2\\
-\epsilon N^2\leq a_4\leq L_0N^2}}
|c_N(a)|\right)
\leq2\pi\sqrt{L_0\epsilon}
+O_{L_0}\!\left(\epsilon\log\frac1\epsilon\right).
\quad}
\]

The prefactor independent of rank disappears before the radii are optimized. Exact charge symmetries transfer this estimate to the other support facets. For a local charge \((a,b,\epsilon,d)\) with fixed positive \(a,b,d\), the same calculation gives leading upper cost \(2\pi\sqrt{a\epsilon}\); swapping the first two fugacities gives \(2\pi\sqrt{b\epsilon}\).

## Transposed Macdonald insertion

Macdonald duality supplies a second analytic tube with the exponential cost controlled by the fourth fugacity. Put

\[
\chi_m=\frac{1-v^m}{1-t^m},
\qquad
\chi_\lambda=\prod_m\chi_m^{n_m},
\qquad
h=|\lambda|,\quad\ell=\ell(\lambda).
\]

The duality automorphism \(\omega_{v,t}\), with inverse \(\omega_{t,v}\), satisfies

\[
\omega_{v,t}p_m=(-1)^{m-1}\chi_m p_m,
\qquad
\omega_{v,t}P_\nu(v,t)=Q_{\nu'}(t,v),
\qquad
b_{\nu'}(t,v)=b_\nu(v,t)^{-1}.
\]

The first two identities are [Macdonald, *A new class of symmetric functions*, equations (3.3) and (3.5)](https://www.mat.univie.ac.at/~slc/opapers/s20macdonald.pdf); the third follows directly by transposing arms and legs in the hook product. The insertion transformation and tube below are deductions made here.

Applying it to \(p_\lambda P_\nu=\sum_\kappa a_{\lambda,\nu}^{\kappa}P_\kappa\) proves the exact coefficient identity

\[
a_{\lambda,\nu}^{\kappa}(v,t)
=(-1)^{h-\ell}\chi_\lambda
\frac{b_\kappa(v,t)}{b_\nu(v,t)}
a_{\lambda,\nu'}^{\kappa'}(t,v).
\]

In particular, the complete normalized insertion transforms as

\[
\boxed{\quad
\big(a_{\lambda,\nu}^{\kappa}(v,t)\big)^2
\frac{b_\nu(v,t)}{b_\kappa(v,t)}
=\chi_\lambda^2
\big(a_{\lambda,\nu'}^{\kappa'}(t,v)\big)^2
\frac{b_{\nu'}(t,v)}{b_{\kappa'}(t,v)}.
\quad}
\]

The original cutoffs \(\ell(\nu),\ell(\kappa)\leq N\) become \(\nu'_1,\kappa'_1\leq N\). They may be removed after taking coefficient majorants, since the degree-block estimate is independent of rank and applies to the stable multiplication matrix in each finite degree. The original finite-rank factors \(H_N\) and \(R_{N,\kappa}\) retain their established uniform coefficient-norm bounds; no duality formula for these factors is needed. The global hook estimate applies at the swapped radii, with the same partition degrees.

Before taking a coefficient norm, combine \(\chi_m^2\) with the \(m\)-th transverse perturbation:

\[
\chi_m^2\delta f_m
=\frac{z^m(1-v^m)(1-u^m)(1-(tu/v)^m)}
{(1-t^m)(1-(tuz/v)^m)}.
\]

This exact cancellation gives the independent four-variable coefficient majorant

\[
\widetilde\eta_m^{\vee}(R)
=\frac{R^m(1+V^m)(1+U^m)(1+L^m)}
{(1-T^m)(1-(LR)^m)},
\qquad L=TU/V.
\]

Let \(K^\vee=2C(V,T)\), choose \(U<U'<1\) and \(\xi>0\), and put

\[
Q^\vee=e^\xi(K^\vee)^2,
\qquad
A^\vee(R)=\sum_{m\geq1}(Q^\vee)^m
\widetilde\eta_m^\vee(R).
\]

The same increasing-mode and thermal summations as in the corner estimate now prove the dual tube:

\[
\boxed{\qquad
A^\vee(R)<1-U'
\quad\Longrightarrow\quad
\sup_N\|\mathcal I_N^{SU}\|_{T,U,R,V}<\infty.
\qquad}
\]

For example, the U(N) upper bound has the form
\(M^\vee(1-A^\vee)^{-2}Z(U'/(1-A^\vee))\), with \(M^\vee\) independent of rank. The inverse abelian factor again has finite norm. This is a full coefficient norm, with no phase relation between \(t\) and \(v\).

## Dual boundary cost

Take \(V=e^{-\beta}\) and \(T=U=e^{-\epsilon}\), with \(U'=e^{-\epsilon/2}\). The uniform second-radius estimate gives

\[
\log Q^\vee\leq\frac{\pi^2}\beta
+O\!\left(\log\frac1\beta\right).
\]

Here \(L=e^{\beta-2\epsilon}\), and a sufficiently small radius of order \(\epsilon^2/(Q^\vee\max(1,L))\) lies in the dual tube. For a local charge \((a,b,\epsilon,d)\), the canonical upper cost is

\[
(a+b)\epsilon+d\beta+\epsilon\log R^{-1}.
\]

For fixed \(d>0\), optimizing \(\beta\) gives

\[
\overline s(a,b,\epsilon,d)
\leq2\pi\sqrt{d\epsilon}
+O_{a,b,d}\!\left(\epsilon\log\frac1\epsilon\right),
\]

where \(\overline s\) denotes the local coefficient upper envelope. Combining the two direct choices and the dual choice yields the upper bound with leading term \(2\pi\sqrt{\min(a,b,d)\epsilon}\) when \(a,b,d>0\).

For \(d=0\), fix any \(V_0\in(0,1)\) instead. Then \(Q^\vee\) remains bounded uniformly as \(T=e^{-\epsilon}\uparrow1\), while \(L\) remains bounded. A radius \(R=c\epsilon^2\) is admissible for a fixed sufficiently small \(c>0\). Consequently

\[
\boxed{\qquad
\overline s(a,b,\epsilon,0)
\leq2\epsilon\log\frac1\epsilon+O_{a,b}(\epsilon)
\qquad(\epsilon\downarrow0).
\qquad}
\]

The same estimate applies to windows whose fourth-charge upper edge is zero. These are upper bounds only. In particular an \(\epsilon\log(1/\epsilon)\) bound does not distinguish a positive linear entropy from a vanishing one, and no equality with an interior formula follows from either analytic tube.
