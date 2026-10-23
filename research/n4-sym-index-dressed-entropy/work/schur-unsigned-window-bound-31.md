# Unsigned Schur window bound

The strong-generation theorem stated by [He, arXiv:2610.24594v1](https://arxiv.org/abs/2610.24594), gives a rank-uniform upper bound on the **unsigned** Schur spectrum at conformal weight of order \(N^2\): its total dimension is at most \(\exp[O(N^{3/2})]\). Consequently every absolute coefficient window of a refined trace on that Schur space has zero \(N^2\) rate. This is a deduction from the source theorem and its explicit spanning product, not an independent verification of its 171-page proof.

This does not refute the specified full-index proposition. The exact grading map below shows why: every sufficiently small window at an interior point of \(\mathscr D\) lies in a charge sector that the Schur specialization annihilates after summation. The source's quantum BRST bound also cannot be reversed into an upper bound on a less reduced or classically filtered complex. An explicit acyclic-pair construction makes that obstruction extensive in the same \(N^2\) scaling.

## Uniform state count

Let

\[
D_N(H)=\sum_{0\le h\le H}\sum_{g\in\mathbb Z}
\dim H_N^g[h]
\]

be the number of states in the standard relative quantum BRST cohomology, summed over ghost degree and conformal weights up to \(H\). The vacuum is included. The coefficientwise product bound in [the source, section 6.3, equation (6.2)](https://arxiv.org/pdf/2610.24594#page=37), evaluated at ghost fugacity one, is

\[
\sum_{h,g}\dim H_N^g[h]q^h
\preceq B_N(q):=
\prod_{d=2}^N\prod_{n\ge0}
\frac{(1+q^{(d+1)/2+n})^{2d}}
{(1-q^{d/2+n})^{d+1}
 (1-q^{(d+2)/2+n})^{d-1}}.
\tag{1}
\]

Only this stated positive spanning bound is used in the calculation. Extend the product to \(d\ge2\) without an upper cutoff, obtaining \(B_\infty(q)\). All factors have nonnegative coefficients, so the extension increases every coefficient. For \(\beta>0\),

\[
D_N(H)\le e^{\beta H}B_\infty(e^{-\beta})
\qquad\text{for every }N\ge2.
\tag{2}
\]

The following high-temperature asymptotic concerns this explicit positive majorant, not the index:

\[
\boxed{\displaystyle
\log B_\infty(e^{-\beta})
=\frac{15\zeta(4)+o(1)}{\beta^3}
=\frac{\pi^4/6+o(1)}{\beta^3}
\qquad(\beta\downarrow0).}
\tag{3}
\]

To prove it, expand the logarithms in (1). With \(z=e^{-\beta m/2}\), the even and odd one-particle sums are

\[
A(z)=\sum_{d\ge2}\sum_{n\ge0}
\left[(d+1)z^{d+2n}+(d-1)z^{d+2+2n}\right]
=\frac{z^2(3-2z+z^2)}{(1-z)^2(1-z^2)},
\]

\[
B(z)=\sum_{d\ge2}\sum_{n\ge0}2d\,z^{d+1+2n}
=\frac{2z^3(2-z)}{(1-z)^2(1-z^2)}.
\]

Thus

\[
\log B_\infty(e^{-\beta})
=\sum_{m\ge1}\frac{A(e^{-\beta m/2})
 +(-1)^{m+1}B(e^{-\beta m/2})}{m}.
\tag{4}
\]

For every fixed \(m\), both \(\beta^3A(e^{-\beta m/2})\) and \(\beta^3B(e^{-\beta m/2})\) tend to \(8/m^3\). A summable bound follows by replacing all component weights by \(d/2+n\), using total multiplicity \(4d\), and the elementary estimates

\[
\sum_{d\ge1}d e^{-wd/2}
=\frac1{4\sinh^2(w/4)}\le\frac4{w^2},
\qquad
\frac1{1-e^{-w}}\le1+\frac1w.
\]

For \(0<\beta\le1\), the absolute value of the scaled summand in (4) is therefore bounded by a constant times \(m^{-3}+m^{-4}\). Dominated convergence gives

\[
\lim_{\beta\downarrow0}\beta^3\log B_\infty(e^{-\beta})
=8\zeta(4)+8\sum_{m\ge1}\frac{(-1)^{m+1}}{m^4}
=15\zeta(4),
\]

proving (3). This argument retains the fermionic exterior factors; replacing them by bosonic factors would give the slightly larger leading constant \(16\zeta(4)\).

Set \(C=15\zeta(4)=\pi^4/6\) and choose \(\beta=(3C/H)^{1/4}\) in (2). The result is the uniform upper bound

\[
\boxed{\displaystyle
\sup_{N\ge2}\log D_N(H)
\le \frac{4\pi}{162^{1/4}}H^{3/4}
 +o(H^{3/4}).}
\tag{5}
\]

In particular, for every fixed \(K<\infty\),

\[
\boxed{\displaystyle
\lim_{N\to\infty}\frac1{N^2}\log D_N(KN^2)=0.}
\tag{6}
\]

The upper estimate holds through all integer ranks, and the vacuum supplies the nonnegative lower rate. More generally the same conclusion holds whenever \(H_N=o(N^{8/3})\).

Any decomposition of the Schur space into simultaneous flavor, ghost, or other conserved-charge eigenspaces only divides this unsigned total into smaller nonnegative dimensions. Therefore the sum of absolute signed coefficients over **any** such refined window with \(h\le KN^2\) is bounded by (5). No signs are removed from the full superconformal index in this argument: the bound applies to traces on the Schur space itself. Nor does it identify ghost degree with a Macdonald refinement; that identification is not required after summing all dimensions.

## Exact location of the lost charge

For the full index of the question, impose \(x_1=p=y\). Balance gives \(q=x_2x_3\), so

\[
f(p,x_2,x_3,p)
=1-\frac{(1-x_2)(1-x_3)}{1-x_2x_3}.
\tag{7}
\]

The exact gauge integral is consequently independent of \(p\) after this specialization. This is the flavored Schur specialization; taking \(x_2=q_{\rm 2d}^{1/2}z\), \(x_3=q_{\rm 2d}^{1/2}z^{-1}\) gives its conformal-weight and flavor variables.

The charge forgotten by the specialization is especially transparent in the quotient lattice. A monomial becomes

\[
x_1^{a_1}x_2^{a_2}x_3^{a_3}p^{a_4}
\longmapsto p^{m}x_2^{a_2}x_3^{a_3},
\qquad m=a_1+a_4.
\]

The support inequalities imply \(m\ge0\). At fixed \(b=a_2\), \(c=a_3\), and \(m\), only finitely many original coefficients contribute, namely

\[
\boxed{\displaystyle
\sum_{a=0}^{m+\min(b,c)}c_N(a,b,c,m-a)=0
\qquad(m>0).}
\tag{8}
\]

For \(m=0\), the same finite sum gives the coefficient of the Schur index. Thus (8) is an exact coefficient identity, without any convergence-dependent rearrangement or large-rank approximation.

Every \(\alpha\in\mathscr D\) satisfies \(\alpha_1+\alpha_4>0\). Choose a fixed window radius \(\epsilon<(\alpha_1+\alpha_4)/2\). Every lattice point in its window then has \(m>0\), and its contribution belongs to a sector annihilated in (8). The zero unsigned Schur rate (6) does not bound the absolute values of the individual terms in these vanishing sums. In particular, this obstruction remains present when the rank limit is taken first at fixed window width.

## Filtration obstruction at extensive charge

The same issue appears in a filtered-complex formulation. A convergent spectral sequence has its terminal associated-graded cohomology as a subquotient of its earlier page. An upper bound on the terminal cohomology therefore gives no upper bound on the earlier page. Euler characteristics can agree after forgetting filtration even when the filtration-refined coefficients differ exponentially.

Here is an explicit model at the required scale. Fix \(\alpha\in\mathscr D\), choose integer \(a_N/N^2\to\alpha\), and set

\[
\delta=e_1-e_4,
\qquad M_N=\lceil e^{sN^2}\rceil,
\qquad s>0.
\]

For sufficiently large \(N\), both \(a_N\) and \(a_N+\delta\) remain in the support cone. Add \(M_N\) copies of a two-term acyclic complex, with one even vector at charge \(a_N\), one odd vector at \(a_N+\delta\), and differential an isomorphism between them. Its refined Euler series is

\[
E_N(X)=M_NX^{a_N}(1-X^\delta).
\tag{9}
\]

Since \(\delta\) preserves \((a_2,a_3,a_1+a_4)\), the differential preserves the Schur charges and (9) vanishes identically at \(x_1=p\). Terminal cohomology, its unsigned state count, and every Schur character are unchanged. Yet the added absolute coefficient mass in every fixed window about \(\alpha\) is \(2M_N\) for all sufficiently large ranks, giving local rate exactly \(s\). The charges of the two terms differ only by one lattice step.

This model is not asserted to be the physical BRST complex or a second solution of the exact matrix integral. It proves that the desired implication cannot follow from the terminal strong-generation theorem alone, even with nonnegative state dimensions and an actual acyclic differential. A transfer to the full-index problem would need a separate bound on the multiplicity of the classes removed in the relevant reduction, or a filtration-survival theorem controlling their original charge refinement.

For the stronger obstruction that simultaneously preserves all exact Schur restrictions, growing jets, facet slabs, lattice symmetries, and eventually every fixed rational fugacity ray, see [the specialization window construction](specialization-window-obstruction-31.md). Neither construction establishes a counterexample for the specified integral.
