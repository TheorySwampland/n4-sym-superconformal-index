# The common cyclic quotient of a retained wall block

Date: 2026-10-22. Retaining all three coordinates of every selected Fourier character gives an exact quotient by one effective cyclic group. The full gradient source extends holomorphically over a toric resolution, including when the self-transpose character occurs. The number of resolution charts has logarithm \(O(d^2\log k+d\log d)\), where \(d\) is the number of retained characters. Thus the sublinear soft set permits a subquadratic chart-count cost. This is a source and geometry result; it does not establish a complete isolating collar or bound the nonlinear proper trace. The deductions await independent review.

## Retained representation

Use the transpose-invariant set \(\mathscr S\) of [the all-wall soft-set theorem](finite-beta-cyclic-sublinear-soft-set.md), and retain the entire three-dimensional Fourier block for each \(n\in\mathscr S\). Write

\[
d=|\mathscr S|,\qquad D=3d,\qquad
z=(z_{n,a})_{n\in\mathscr S,\ 1\le a\le3}.
\tag{1}
\]

Both zero-mode coordinates, denoted collectively by \(q\), also remain. Only complete hard blocks are eliminated. In a logarithmic gradient chart the exact hard implicit graph is equivariant, and the resulting potential \(V(q,z)\) has the action

\[
z_{n,a}\longmapsto e^{2\pi i n/k}z_{n,a},\qquad q\longmapsto q.
\tag{2}
\]

The potential includes every mixed momentum-conserving term and the hard-block feedback. No product of independent pair actions is used.

The actual common analytic domain and hard elimination are supplied by [the hard partial-source theorem](finite-beta-cyclic-hard-partial-source.md). The gradient argument here is applied in its ordinary logarithmic charts. Its weighted base chart uses a finite-target Koszul map; simply pulling a potential through the degenerating base coordinate change would not identify that map with a gradient. Base and collision transitions must retain their own complete-class transformations.

If \(d=0\), there is no quotient to take. Otherwise set

\[
g=\frac{k}{\gcd(k,\{n:n\in\mathscr S\})},
\tag{3}
\]

and divide the weights by the common gcd. The resulting faithful group is \(G=C_g\), with weight vector \(a\in(\mathbb Z/g\mathbb Z)^D\). Its weights occur in opposite triples. A possible self-transpose character has three weights \(g/2\), with \(g\) even.

The complete reduced source in this chart has the form

\[
\Sigma(q,z)\,dq_1\wedge dq_2\wedge dz_1\wedge\cdots\wedge dz_D.
\tag{4}
\]

Here \(\Sigma\) includes the actual hard determinant, coordinate and target determinants, physical gamma source, and logarithmic target units. As in [the single-pair source construction](finite-beta-wall-single-mode-toric-trace.md), the target-unit and period homotopies permit an invariant holomorphic inner representative. Their annular corrections remain in the transported class. Since \((\det G)^2=1\), invariance of the gradient residue agrees with invariance of this scalar coefficient. No small retained eigenvalue is divided out.

Keeping the three-dimensional self-transpose block is material. Eliminating two of its directions first would leave a reflection on one coordinate. The argument below is for (1), and does not identify that smaller source with an unchanged scalar function.

## Quotient lattice and source exponent

The quotient toric variety has cone \(\sigma=\mathbb R_{\ge0}^D\) and lattice

\[
\mathsf N=\mathbb Z^D+\mathbb Z\frac ag,
\qquad
\mathsf M=\{b\in\mathbb Z^D:a\cdot b\equiv0\pmod g\}.
\tag{5}
\]

Put \(h(v)=\sum_jv_j\). The vector \(2(1,\ldots,1)\) belongs to \(\mathsf M\), so \(2h(v)\) is an integer for every \(v\in\mathsf N\). More specifically, for every nonzero \(v\in\sigma\cap\mathsf N\),

\[
\boxed{2h(v)-2\in\mathbb Z_{\ge0}.}
\tag{6}
\]

To prove this, write the fractional coordinates of \(v\) as \(\{ta_j/g\}\), and retain their nonnegative integer parts. A nontrivial action on an opposite pair contributes

\[
3\{tn/g\}+3\{-tn/g\}=3
\tag{7}
\]

to the fractional height. A nontrivial action only on the self-transpose triple contributes \(3/2\). Faithfulness guarantees at least one such contribution for a nonidentity group element. Thus a nonzero fractional class has height at least \(3/2\). An integral nonzero vector has height at least one. These facts prove (6). They also show that no nonidentity group element acts on just one coordinate, so the original coordinate rays are primitive in \(\mathsf N\).

Choose any regular toric subdivision of \(\sigma\). For one maximal cone, let its primitive rays \(v_1,\ldots,v_D\) be a basis of \(\mathsf N\), and use its smooth coordinates \(u_1,\ldots,u_D\). On a local inverse branch of the quotient torus,

\[
z_j=\prod_{i=1}^D u_i^{v_{i,j}},\qquad
\det\frac{\partial z}{\partial u}
=\varepsilon\,g^{-1}\prod_i u_i^{h(v_i)-1},
\qquad \varepsilon\in\{1,-1\}.
\tag{8}
\]

The fractional monomials in the first expression describe a local inverse branch, rather than functions on the resolution. The invariant potential \(V_\sigma\) and invariant scalar source \(\Sigma_\sigma\) obtained by composition are single-valued and holomorphic. The determinant in (8) can change sign between inverse branches in the self-transpose case, but its square is single-valued.

Let \(J=\partial(q,z)/\partial(q,u)\). The actual gradient targets satisfy

\[
\nabla_{q,u}V_\sigma=J^{\mathsf T}\nabla_{q,z}V.
\tag{9}
\]

One factor \(\det J\) comes from the canonical differential, and the other from the target transformation in (9). Summing over the \(g\) inverse branches therefore gives the complete-orbit source

\[
\boxed{
\Omega_\sigma
=\frac1g\,\Sigma_\sigma(q,u)
\prod_{i=1}^D u_i^{b_i}
\,dq_1\wedge dq_2\wedge du_1\wedge\cdots\wedge du_D,
\qquad b_i=2h(v_i)-2.
}
\tag{10}
\]

All \(b_i\) are nonnegative integers by (6). The transformed full gradient source consequently has no pole along any exceptional toric divisor. This assertion includes the determinant-minus-one self-transpose action; a claim that every retained action lies in \(SL_D\) would be incorrect.

The equations in the chart are every component of \(\nabla V_\sigma=0\), including both original zero-mode equations. Its exceptional critical loci remain in the problem. Neither the source nor the critical locus is restricted to isolated toric fixed points.

On overlaps, (10) obeys the squared-Jacobian transition law corresponding to the gradient targets. It need not be an ordinary globally defined top form independently of those targets. This distinction is exactly what permits a holomorphic gradient source even when the unsquared canonical form has index two.

## Complete class comparison

Formula (10) is an exact holomorphic source transformation. On any invariant group with a compatible residue collar in the free torus, it also compares the complete proper traces. The quotient is finite and unramified on that collar, and (9) is an invertible target change there. Finite canonical trace and the ordinary Koszul transformation law give (10). Proper localization on its interior then retains the entire exceptional critical set.

The original logarithmic target unit and period homotopies can be supported on this collar and its overlap annulus, just as in the single-pair construction. Their complementary target transformations transport the lower Dolbeault components before gluing. This comparison does not discard an overlap class or evaluate the source merely on the packet curve.

The existence and quantitative control of such a collar are a separate hypothesis. If the chosen support meets another fixed stratum on its boundary, the corresponding relative or stratified comparison is still required. The source extension in (10) alone does not manufacture that support.

## Number of regular charts

The original cone has multiplicity \(g\). A theorem of von Thaden gives a unimodular triangulation whose ray heights are bounded by

\[
B=\max\!\left(1,\frac D4\,
g^{\gamma D+2\log_2D+\kappa}\right),
\qquad \gamma\simeq0.53,\quad\kappa\simeq0.88.
\tag{11}
\]

This is Corollary 5.3 of [Polynomial-size vectors are enough for the unimodular triangulation of simplicial cones](https://arxiv.org/pdf/1906.09118). Only this ray-height bound is imported here.

There is a useful chart-count consequence. Intersect each maximal cone with \(h\le1\). In the original Euclidean coordinates its simplex has volume

\[
\frac1{gD!\prod_{i=1}^D h(v_i)}.
\tag{12}
\]

The interiors partition the standard simplex, of volume \(1/D!\). If \(T\) is the number of maximal cones, summing (12) gives

\[
1=\sum_{\sigma}\frac1{g\prod_i h(v_i)},
\qquad
\boxed{T\le gB^D.}
\tag{13}
\]

It follows that

\[
\log T=O(D^2\log(g+1)+D\log(D+1)).
\tag{14}
\]

For the physical soft set, \(D=3d\le C\sqrt k\log k\) and \(g\le k\). Thus

\[
\boxed{\log T=O(k\log^3 k)=o(k^2).}
\tag{15}
\]

In particular, resolving the common cyclic quotient does not itself require a quadratically exponential number of charts. The ray heights in (11) can nevertheless be large. Equation (15) is not a bound on arbitrary source-jet orders or on the norm of a partition of unity. Those analytic costs are not inferred from the chart count.

## Invariant presentation with a bounded analytic lift

The invariant monomials form the semigroup

\[
\mathcal B=\{b\in\mathbb Z_{\ge0}^D:a\cdot b\equiv0\pmod g\}.
\tag{16}
\]

Every indecomposable nonzero element of this semigroup has total degree at most \(g\). Indeed, list the weights of its coordinate factors in any order. More than \(g\) factors give two equal partial sums modulo \(g\), hence a nonempty proper zero-sum sublist and an invariant factorization. Let \(\mathcal H\) be the finite set of these indecomposable monomials. Then

\[
|\mathcal H|\le\binom{D+g}{D}-1,
\qquad
\log(|\mathcal H|+1)=O(D\log(k+D)).
\tag{17}
\]

Writing a variable \(T_b\) for each \(b\in\mathcal H\), with weight \(|b|\), gives the genuine common cyclic invariant presentation. Its ideal of relations is generated in weighted degree at most \(2g\), by Theorem 2 of [Derksen, Degree bounds for syzygies of invariants](https://arxiv.org/pdf/math/0205174). The degree here is the original \(z\)-degree, not a claim that the toric quotient is a complete intersection.

There is also an elementary norm statement that uses no inverse coefficient. Suppose an invariant holomorphic function \(f(q,z)\) has supremum \(M\) for \(|z_j|<R\), uniformly over a specified domain in \(q\). Choose a deterministic factorization of every \(z^\alpha\) into the generators \(z^b\). Apply it term by term to the convergent Taylor series of \(f\), obtaining a lift \(\widehat f(q,T)\). For \(0<r<R\),

\[
\boxed{
\sup_{|T_b|\le r^{|b|}}|\widehat f(q,T)|
\le M(1-r/R)^{-D}.
}
\tag{18}
\]

To prove (18), Cauchy's bound gives \(|f_\alpha(q)|\le MR^{-|\alpha|}\). Every chosen factorization has the same total weighted degree \(|\alpha|\), so its absolute contribution is at most \(M(r/R)^{|\alpha|}\). Summing over all nonnegative multi-indices bounds the invariant subseries by \((1-r/R)^{-D}\). At \(r=R/2\), the extra cost is only \(2^D\). The lift may depend on the deterministic factorization, but its restriction to the invariant variety equals \(f\).

This applies to the actual hard-reduced potential and invariant inner source on a common analytic tube. It retains every mixed monomial. The physical critical equations on this singular invariant variety must still be represented by their actual cotangent or Koszul construction, or by (9) on the resolution. Setting all ambient derivatives of an arbitrary lift \(\widehat V\) to zero would impose a different system.

## Remaining estimate

The common quotient now has a regular full gradient source, a subquadratic logarithmic chart count, and a bounded analytic lift to invariant generators of degree at most \(g\). These statements cover the actual representation with complete retained Fourier blocks, including the self-transpose case.

They do not prove a complete soft trace bound. The missing input is quantitative control of the physical coupled critical set and a complete isolating support, or a global trace construction that avoids the small locking coefficients. High-order jets and source-valued overlaps must be estimated within that construction. The separate three-dimensional blocks and the one common cyclic symmetry cannot be replaced by independent single-pair traces.
