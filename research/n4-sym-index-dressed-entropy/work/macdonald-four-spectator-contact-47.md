# Vanishing of finite four-spectator contact corrections

Date: 2026-10-25. Batch 47, starting from baseline `6ef4c95`. On the generic source divisor \(q=t^{-\ell}\), with \(\ell\ge6\), every finite local contact involving at most four spectator variables vanishes as \(u\to p^2\). The statement includes residues with coincident derivatives. The cross-potential zeros and poles have equal homogeneous degree, while the complete spectator pair factors leave a strictly positive degree after the contact variables are integrated.

This treats the first four-spectator case \(N=10,\ell=6\) locally. It does not identify the full transported relative period with a physical rank-four current: that global identification additionally requires control of its continued integration class and any nonlocal or accumulating contour contribution. The proof does not use absence of the mixed divisor \(C\).

The [entry](../ENTRY.md) was reread in full. The style-markdown skill is used. The relative potential and unresolved current distinction are those of [the completed long-source discussion](macdonald-completed-long-source-reduction-46.md). This is a new bounded analytic argument. No numerical calculation, old computation, or independent review is run.

## Local parameter and fixed cross pole

Keep generic independent nonzero \(p,t\), with \(0<|p|<1\), on

\[
q=t^{-\ell},\qquad
u=p^2e^\delta,\qquad
z=\frac{pq}{tu},\qquad \delta\longrightarrow0.
\tag{1}
\]

The argument is made at generic points, away from additional scalar-wall relations. In particular \(p\) and \(t\) are multiplicatively independent apart from the displayed definition of \(q\). The local variable \(\delta=\log(u/p^2)\) is equivalent to \(u/p^2-1\).

For a block-anchor to spectator ratio \(v\), the exact cross potential is

\[
C(v,u)
=\frac{\theta(uv/q;p)\theta(ut/v;p)}
{\theta(v/q;p)\theta(t/v;p)}.
\tag{2}
\]

Theta quasi-periodicity gives

\[
C(v,p^2e^\delta)
=p^{-2}(t/q)^{-2}e^{-4\delta}
\frac{\theta(e^\delta v/q;p)\theta(e^\delta t/v;p)}
{\theta(v/q;p)\theta(t/v;p)}.
\tag{3}
\]

The two fixed pole families are \(v/q\in p^{\mathbb Z}\) and \(t/v\in p^{\mathbb Z}\). At generic \(p,t\), they do not coincide. If a spectator has logarithmic displacement \(x\) from one of these poles, its singular factor in (3) is respectively

\[
\frac{x-\delta}{x}\,U_-(x,\delta)
\quad\text{or}\quad
\frac{x+\delta}{x}\,U_+(x,\delta),
\tag{4}
\]

where \(U_\pm\) is a holomorphic nonzero unit. Every cross pole therefore brings a matching numerator zero of degree one in the joint variables \((x,\delta)\). This fact is retained before any residue is taken; replacing the cross numerator by its value at \(\delta=0\) would lose the local contact problem.

## Complete spectator pair degree

Use elliptic-gamma reflection to write the directed spectator kernel as

\[
K_u(r)
=\frac{\Gamma_e(tr;p,q)\Gamma_e(ur;p,q)}
{\Gamma_e(r;p,q)\Gamma_e(tur;p,q)}.
\tag{5}
\]

The complete unordered pair is \(K_u(r)K_u(r^{-1})\). It includes both vector orientations and all three scalar factors. At the specialization,

\[
\boxed{
K_{p^2}(r)
=\frac{\theta(r;q)\theta(pr;q)}
{\theta(tr;q)\theta(ptr;q)}.
}
\tag{6}
\]

Equation (6) is used here to read the joint local degree, not to replace a continued period. Indeed, every vanishing gamma or theta factor near a finite contact is a homogeneous linear form in logarithmic gauge displacements and \(\delta\), multiplied by a unit. Its restriction to \(\delta=0\) is still a nonzero linear form in the gauge displacements. Hence cancellation in (6) preserves the total zero-minus-pole degree of the original family (5).

This includes potentially dangerous moving cancellations. For example, a moving \(\Gamma_e(u r)\) pole can meet a paired-vector zero, producing locally a quotient of a gauge difference by that difference plus \(\delta\). Both orders are counted. Likewise higher first-nome-budget first- and third-scalar poles cancel opposite-flavor zeros at \(u=p^2\). None of those quotients is silently replaced by one before the degree is computed.

Any finite contact component anchored to (2) has base coordinates of the form
\(Y_i^0=Y_*t^{a_i}p^{b_i}\). Since \(q=t^{-\ell}\), record its first exponent modulo \(\ell\) and its integral \(p\)-height. Equation (6) gives the following effective list for its joint degree:

* An effective scalar pole is an arrow from class \(a\) to class \(a+1\pmod\ell\), with \(p\)-height increment zero or one.
* Two vertices in the same class and at the same \(p\)-height have an effective numerator zero of order two.
* Two vertices in the same class with adjacent \(p\)-heights have an effective numerator zero of order one.

There are no other effective poles or zeros at a generic such base point. In particular each unordered pair supports at most one effective pole: simultaneous opposite orientations would require \(\ell\le2\), and simultaneous first-nome colors would contradict generic independence of \(p\) and \(t\).

Let \(P_{\mathrm{eff}}\) and \(Z_{\mathrm{eff}}\) count these effective poles and zeros, including multiplicities. They give exactly the net joint degree of all original spectator pair factors.

## Four-vertex inequality

For any collection of \(d\le4\) contact variables,

\[
\boxed{
P_{\mathrm{eff}}-Z_{\mathrm{eff}}\le d-1.
}
\tag{7}
\]

To prove this, forget the directions of the effective pole arrows. There is no triangle when \(\ell\ge6\): following its three edges changes the residue class by a sum of three numbers \(\pm1\), which is neither zero nor a multiple of \(\ell\). Thus for \(d\le3\) the pole graph has at most \(d-1\) edges.

For four vertices, a triangle-free graph has at most four edges. If it has at most three, (7) is immediate. If it has four, it is a four-cycle. Its residue-class walk cannot wind around the \(\ell\)-cycle, since \(\ell>4\). There are only two possible layer shapes:

* A diamond occupying three consecutive classes with populations \(1,2,1\). The two middle vertices both receive an arrow from the lower vertex, so their heights lie in the same two-element set \(\{b,b+1\}\). They coincide or differ by one, and therefore contribute at least one effective numerator zero.
* A complete bipartite graph occupying two adjacent classes with populations \(2,2\). The two heights in each class coincide or differ by one, since both connect to each vertex in the opposite class. Each class contributes at least one effective numerator zero, giving at least two in total.

Thus a four-edge graph always has \(Z_{\mathrm{eff}}\ge1\), proving (7). The double zero at coincident heights is retained. This is a bounded graph statement for at most four variables, not a universal unsigned Euler inequality of the kind disproved by [the larger shared-cycle example](macdonald-shared-cycle-count-obstruction-46.md).

## Exact local scaling of a residue flag

Consider a finite connected contact cluster of \(d\le4\) spectator variables that is attached to at least one fixed cross pole. Variables not involved in this contact are treated as generic local parameters. Use logarithmic displacements \(x_1,\ldots,x_d\) from the contact coordinates.

All local polar hyperplanes are exactly linear in \((x,\delta)\): a gamma or theta pole is a monomial equation, and taking its local logarithm gives a gauge difference plus an integral multiple of \(\delta\). Cross poles have equation \(x_i=0\). After extracting those linear factors, every remaining gamma, theta, Cartan, block-normalization, and finite insertion factor is holomorphic in a sufficiently small neighborhood. Cartan and block factors are units at generic \(p,t\).

A full-rank residue flag attached to the fixed cross pole fixes the connected cluster at
\[
x_i=\delta\,\xi_i,
\]
for constants \(\xi_i\), with coincident flags interpreted by the appropriate residue derivatives. Under the exact substitution \(x_i=\delta X_i\), the (d)-variable differential contributes \(\delta^d\). The cross factors in (4) have degree zero. The complete pair product contributes
\(\delta^{Z_{\mathrm{eff}}-P_{\mathrm{eff}}}\). Therefore every such finite local residue has the form

\[
\boxed{
\delta^{\,d+Z_{\mathrm{eff}}-P_{\mathrm{eff}}}
H(\delta),
\qquad H\text{ holomorphic near }0.
}
\tag{8}
\]

Here the residue of the rescaled rational factor is taken in a fixed local arrangement in the \(X\)-variables. Expanding the remaining holomorphic factors supplies only nonnegative additional powers of \(\delta\). A repeated pole or a confluent derivative changes the residue operation inside that fixed arrangement; it does not change the scaling degree in (8). Equivalently, each derivative consumes precisely the degree already accounted for by the multiplicity of its pole.

The flag is full rank because a connected pole graph attached to a fixed cross pole contains a spanning tree plus that anchor equation. If a subset of the variables remains free, apply the same argument to its anchored transverse cluster and retain the free variables as local parameters. A subsequent collision enlarges the cluster, still to at most four variables in the present case. Disjoint anchored clusters multiply their positive powers.

By (7), the exponent in (8) is at least one. Consequently

\[
\boxed{
\text{every finite local transported-contact term is }O(\delta)
\text{ and has zero specialization at }u=p^2.
}
\tag{9}
\]

This rules out a finite \(\delta\cdot\delta^{-1}\) correction from these contact flags. The most singular effective four-vertex case is a diamond with one numerator zero; even there the exponent is \(4+1-4=1\). The proof keeps all moving pair factors and the coincident derivatives rather than evaluating their separated residues at the specialization.

## Relative-current scope

For \(N=10,\ell=6\), the partial-cycle residue has four spectator variables, so every finite anchored spectator contact is covered by (9). The same local statement applies to any \(\ell\ge6\) with at most four spectators, and to arbitrary finite Laurent insertions, including the literal original filter and all finite marks. Their local Taylor series cannot lower the power in (8).

The conclusion is independent of whether the complete mixed divisor \(C\) has already been removed. It addresses the concrete finite-contact mechanism that could survive a pointwise collapse of (2).

It does not prove that a globally transported relative cycle has no additional finite homology component, nor control an infinite sequence of crossings approaching the coordinate boundary. Those are global continuation questions. In particular, absence of a mixed parameter divisor by itself still does not identify a relative current with the physical lower-rank current. A proof on an inherited defining-chamber current, an explicit common continuation representative, or another complete current argument is needed for that identification. No claim for arbitrary growing spectator rank follows from the four-vertex inequality.
