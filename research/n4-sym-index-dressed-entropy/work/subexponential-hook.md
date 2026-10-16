# Subexponential Macdonald hook product

The insertion estimates in [slab.md](slab.md) and [macdonald-cycle.md](macdonald-cycle.md) bound a hook quotient one added box at a time. A global estimate improves this factor from an exponential in the number of added boxes to a stretched exponential in partition area. After thermal summation, it removes the hook constant from the exponential radius of a Macdonald perturbation bound. This is a new derivation awaiting independent review.

## Global estimate

Fix \(0<T,V<1\), and retain the absolute coefficient norm in the two independent variables \(t,v\). Define

\[
R_{a,l}=
\frac{(1+V^aT^{l+1})(1+V^{a+1}T^l)}
{(1-V^aT^{l+1})(1-V^{a+1}T^l)},
\qquad
\mathcal A(T,V)=\sqrt2\sum_{a,l\geq0}\log R_{a,l}.
\]

The sum is finite. Indeed, expansion of the logarithms gives

\[
\frac{\mathcal A(T,V)}{\sqrt2}
=2\sum_{\substack{r\geq1\\r\text{ odd}}}
\frac{T^r+V^r}{r(1-T^r)(1-V^r)}.
\]

For every partition \(\nu\), the standard hook product

\[
b_\nu=\prod_{s\in\nu}
\frac{1-v^{a_\nu(s)}t^{l_\nu(s)+1}}
{1-v^{a_\nu(s)+1}t^{l_\nu(s)}}
\]

satisfies

\[
\boxed{\quad
\|b_\nu\|_{T,V},\ \|b_\nu^{-1}\|_{T,V}
\leq\exp\!\big[\mathcal A(T,V)\sqrt{|\nu|}\big].
\quad}
\]

To prove this, fix an arm length \(a\) and a leg length \(l\). A box with arm \(a\) in row \(i\) is in column \(\nu_i-a\). Among rows of the same length, these boxes lie in one column and have distinct leg lengths. Therefore boxes with the same pair \((a,l)\) lie in rows of distinct positive lengths. If there are \(r\) such boxes, then

\[
|\nu|\geq1+2+\cdots+r=\frac{r(r+1)}2,
\qquad r\leq\sqrt{2|\nu|}.
\]

Each hook factor and its reciprocal have coefficient norm at most \(R_{a,l}\). Taking their product and using this multiplicity bound proves the estimate.

For partitions of sizes \(|\nu|=n\), \(|\kappa|=n+h\), this implies

\[
\left\|\frac{b_\nu}{b_\kappa}\right\|_{T,V}
\leq\exp\!\left[\mathcal A\big(\sqrt n+\sqrt{n+h}\big)\right]
\leq\exp\!\left[2\mathcal A\sqrt n+\mathcal A\sqrt h\right].
\]

No containment hypothesis on the two partitions is needed. For any \(\eta,\xi>0\), the elementary square inequalities give the convenient form

\[
\boxed{\quad
\left\|\frac{b_\nu}{b_\kappa}\right\|_{T,V}
\leq
\exp\!\left[\frac{\mathcal A^2}{\eta}
+\frac{\mathcal A^2}{4\xi}\right]
e^{\eta n+\xi h}.
\quad}
\]

At \(T=V=e^{-\beta}\), \(\mathcal A=O(\beta^{-2})\). This can make the prefactor large as the radii approach one, but the prefactor is independent of rank and disappears when the large-rank limit is taken first.

## Thermal consequence

Use the exact insertion identity from [slab.md](slab.md):

\[
\mathcal L_{N,\lambda}
=H_N\sum_{\ell(\nu)\leq N}u^{|\nu|}
\sum_{\ell(\kappa)\leq N}
(a_{\lambda,\nu}^{\kappa})^2
\frac{b_\nu}{b_\kappa}R_{N,\kappa}.
\]

Fix \(0<U<U'<1\), and set \(\eta=\log(U'/U)\). After taking absolute coefficient norms, the factor \(e^{\eta n}\) changes the thermal weight \(U^n\) to \((U')^n\). The factor \(e^{\xi h}\) changes the exponential insertion constant by an arbitrarily prescribed amount \(e^\xi\). Thus the hook quotient costs only a rank-independent prefactor, a choice of slightly larger thermal radius, and this arbitrarily small insertion exponent.

For example, the all-mode estimate \(\|M_{p_m}\|\leq NC^m\) yields

\[
\|\mathcal L_{N,\lambda}\|_{T,U,V}
\leq M(T,U,U',V,\xi)
(e^\xi C^2)^{|\lambda|}N^{2\ell(\lambda)}.
\]

The factor \(B^{|\lambda|}\) from successive one-box hook bounds is absent. The same replacement applies to the degree-dependent operator estimate and rank-uniform tube in [corner-insertion.md](corner-insertion.md): its effective insertion constant can be taken as \(Q=e^\xi C^2\), with the tube condition evaluated at \(U'\). This refinement retains the independent absolute coefficient norm in all four fugacities; it does not specialize or resum charge directions.

## Scope

This estimate improves the exponential radius of the confinement tube, and can improve explicit boundary-entropy constants when combined with a sharp estimate of \(C(T,V)\). It is not a local coefficient lower bound. A rank-uniform analytic region bounds microcanonical coefficients by its supporting linear costs, which need not vanish at a fixed interior charge.
