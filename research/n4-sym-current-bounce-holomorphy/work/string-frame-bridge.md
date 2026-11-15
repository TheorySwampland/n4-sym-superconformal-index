# Pairwise frame bridge and collective variation

Two different localized sampling frames admit a controlled bridge through a third disjoint family. This gives an actual two-segment vertical transgression with exponential valence growth, without requiring the original pair of nets to be disjoint. Separately, harmonic Weil–Petersson variations have collective square-function bounds stronger than a bound for one direction. In a frozen sampling chart these bounds pass to the normalized dual matrix and control its complete mixed odd/vertical polynomial at once.

Neither statement constructs compatible higher overlap fillings or bounds a global integration chain. The constructions and their limitations are recorded here because the subagent computation stopped before a permanent note was written; the arguments below supply the finite-dimensional and geometric steps explicitly.

## A third net for an arbitrary pair

Work in the fixed-length thick core used in [string odd frame](string-odd-frame.md). All sampling centers lie a fixed positive distance from the external coordinate disks. Leave a slightly larger core with a fixed buffer available for the following construction.

Suppose each of two endpoint nets has center separation at least \(\delta_L\), and its smooth bumps have support radius at most \(a\). The sampling proof permits choosing \(a\) as a fixed sufficiently small fraction of \(\delta_L\); the lower frame constant changes only by a fixed factor. Set \(r=8a\) and require \(4r<\delta_L\).

Forbid the radius-\(r\) balls about every endpoint center. Every connected component of their union has at most two balls. Indeed, an overlap path of three balls contains two centers of the same endpoint net at distance at most \(4r\), contradicting their separation. A component therefore has diameter at most \(4r\). The buffered core contains an allowed point within \(4r\) of any original core point; the buffer is chosen larger than this fixed distance so that escaping a forbidden component does not reach an external coordinate disk.

Choose a maximal \(r\)-separated set of allowed centers. It covers the original core with radius \(5r\), has at most \(C_Ln\) centers by the disjoint-ball area bound, and can carry smooth bumps of radius \(r/16\). These bridge supports are disjoint from one another and from both original bump families. Their covering radius and bump radius have a fixed ratio. Thus the anchored Poincaré and Bochner argument gives the same type of frame bounds,

\[
c_LI\leq T_{m bridge}^\dagger T_{m bridge}\leq C_LI,
\qquad M_{m bridge}\leq C_Ln.
\tag{1}
\]

Each endpoint union with the bridge is now a single disjoint redundant sampling family of size \(O_L(n)\). Extend the two dual matrices by zero columns on the unused supports. Both remain normalized and bounded. The genuine one-simplex theorem of [string vertical simplex](string-vertical-simplex.md) applies first from endpoint zero to the bridge frame, and then from the bridge frame to endpoint one. Their common bridge endpoint cancels in Stokes' formula. The sum of the two transgressions has the bound

\[
\boxed{\|T_{m pair}\|\leq A_L^n}
\tag{2}
\]

with the previously specified momentum factors and off-shell BRST descent retained. On a sufficiently small marked neighborhood the strict center and collar margins persist, so this is a local smooth construction as well as a pointwise one.

This does not give a common bridge for arbitrarily many endpoint nets: their forbidden-ball union can cover the core. Nor does choosing a bridge for each edge make the resulting edge paths the boundary of a uniformly bounded higher simplex. Those coherence and chain-size requirements remain separate.

## Collective harmonic variation

Let \(\mu_a\) be an orthonormal real WP tangent basis at a body point; using complex coordinates only changes a fixed factor. Holomorphic quadratic-differential evaluation and its fixed-order derivatives have uniformly bounded operator norms on the thick core. Applying those evaluation bounds to an orthonormal basis gives the Bergman estimate

\[
\sum_a\bigl(|\mu_a(x)|^2+|\nabla\mu_a(x)|^2\bigr)\leq C_L.
\tag{3}
\]

This is a bound on the sum, not the sum of separate supremum bounds. On a fixed inner disk it follows from the holomorphic mean-value estimate, because the squared norm of evaluation equals the sum of squares in any orthonormal basis. On a cusp, the positive Fourier orders and the fixed collar norm control used in [the metric comparison](grafted-metric-comparison.md) extend the estimate: the polynomial metric factors multiply an exponentially decaying tail. Summing the disjoint collar bounds introduces no additional factor of \(n\).

For a negative-weight ghost Dolbeault operator \(D\), identify nearby Hilbert spaces by a local unitary marking and write \(\dot D_a\) for its harmonic first variation. Differentiating the local Dolbeault operator gives a first-order expression whose coefficients are fixed linear combinations of \(\mu_a,\bar\mu_a\) and their first derivatives, with constants fixed by the tensor weight. Harmonic metric variations are trace-free to first order; the unitary frame adjustment adds only terms of that same type. Equation (3) therefore gives

\[
\sum_a\|\dot D_a u\|^2\leq C_L\|u\|_{H^1}^2,
\qquad
\sum_a\|\dot D_a^\dagger q\|^2\leq C_L\|q\|_{H^1}^2.
\tag{4}
\]

Use the closed cusp domains and their fixed puncture orders. Harmonic cusp decay preserves those domains in this first-variation calculation. Let \(G\) be the reduced inverse, and let \(Q\) be the isometric zero-mode inclusion into the source space. The negative-weight gap bounds \(G:L^2\to H^1\); the positive-weight holomorphic Bochner identity bounds \(Q:\ell^2\to H^1\). Thus

\[
\sum_a\|\dot D_aGv\|^2\leq C_L\|v\|^2,
\qquad
\sum_a\|\dot D_a^\dagger Qw\|^2\leq C_L\|w\|^2.
\tag{5}
\]

At the point under consideration choose the horizontal gauge \(Q^\dagger\dot Q_a=0\). Differentiating \(D^\dagger Q=0\) gives

\[
\dot Q_a=-G^\dagger\dot D_a^\dagger Q.
\tag{6}
\]

Equations (5)–(6) imply both square-function bounds

\[
\boxed{
\sum_a\dot Q_a^\dagger\dot Q_a\leq C_LI,
\qquad
\sum_a\dot Q_a\dot Q_a^\dagger\leq C_LI.}
\tag{7}
\]

For the second inequality, test against \(v\) and use
\(\dot Q_a^\dagger v=-Q^\dagger\dot D_aGv\).
The corresponding invariant derivative of the cokernel projector \(P=QQ^\dagger\) is

\[
\dot P_a=-P\dot D_aG-(P\dot D_aG)^\dagger.
\tag{8}
\]

These are intrinsic Hilbert-space first-variation bounds. They do not yet control a chosen global transport of puncture coordinate germs.

## Normalized dual matrix in a frozen sampling chart

Let \(A\) be a bounded sampling analysis map frozen in this local unitary marking. Put

\[
T=AQ,\qquad H=T^\dagger T\geq c_LI,
\qquad\Lambda=H^{-1}T^\dagger.
\]

Then both row and column square-function bounds in (7) hold for \(\dot T_a=A\dot Q_a\) as well. The exact derivative of the left inverse is

\[
\dot\Lambda_a
=-\Lambda\dot T_a\Lambda
+H^{-1}\dot T_a^\dagger(I-T\Lambda).
\tag{9}
\]

Applying the row bound to the second term and the column bound to the first, using \((X+Y)^\dagger(X+Y)\leq2X^\dagger X+2Y^\dagger Y\), proves

\[
\boxed{
\sum_a\dot\Lambda_a^\dagger\dot\Lambda_a\leq C_LI_M,
\qquad
\sum_a\dot\Lambda_a\dot\Lambda_a^\dagger\leq C_LI_r,
\qquad
\sum_a\|\dot\Lambda_a\|_{\rm HS}^2\leq C_Ln.}
\tag{10}
\]

The last statement uses \(M,r=O_L(n)\). It is stronger than estimating each derivative separately and summing over \(O(n)\) moduli directions. If the sampling functionals themselves vary, their derivatives add terms to (9). Equation (10) does not silently control an arbitrary partition of unity, a moving marking, or its puncture jets.

## A complete mixed-polynomial estimate

The operator bound in (10) has a useful algebraic consequence. Let \(\theta_\alpha\) and \(e_a\) be two independent exterior-variable families, and let \(\beta_j\) be \(M\) Bargmann variables. Consider

\[
\mathcal V(\beta,e,\theta)
=\exp\left(\sum_{a,\alpha,j}
e_a\theta_\alpha A_{a,\alpha j}\beta_j\right),
\qquad
K_{jk}=\sum_{a,\alpha}
\overline{A_{a,\alpha j}}A_{a,\alpha k}.
\tag{11}
\]

If \(K\leq C_LI_M\), \(M=O(n)\), and the smaller exterior dimension \(r\) is \(O(n)\), then

\[
\boxed{\|\mathcal V\|^2\leq e^{C_L'n}.}
\tag{12}
\]

For proof, fix \(\beta\), and set \(B(\beta)_{a\alpha}=\sum_jA_{a,\alpha j}\beta_j\). Fermionic Gaussian integration gives its exact exterior norm squared \(\det(I+B^\dagger B)\). Arithmetic–geometric mean and the rank bound imply

\[
\det(I+B^\dagger B)
\leq\left(1+\frac{\beta^\dagger K\beta}{r}\right)^r
\leq\left(1+\frac{C_L|\beta|^2}{r}\right)^r.
\tag{13}
\]

For standard complex Bargmann Gaussian variables,
\(\mathbb E|\beta|^{2k}=(M)_k\leq(M+r)^k\) for \(k\leq r\).
Expanding the last polynomial in (13) therefore gives

\[
\|\mathcal V\|^2
\leq\left(1+\frac{C_L(M+r)}r\right)^r
\leq e^{C_L(M+r)}.
\tag{14}
\]

The zero-rank case is one. A fixed auxiliary rescaling only changes \(C_L\); no smallness condition on \(K\) is necessary. Multiplying (11) by the finite-action test polynomial of degree \(O(n)\) preserves an exponential bound. For homogeneous Bargmann polynomials, the multiplication norm costs at most \(\sqrt{(a+b)!/(a!b!)}\leq2^{(a+b)/2}\); the analogous exterior wedge estimate has the same exponential bound. Summing their at most \(O(n)\) degree components still costs only \(e^{O(n)}\). Pairing the resulting polynomial with the already contracting auxiliary ghost Gaussian preserves that bound.

Taking \(A_a=\dot\Lambda_a\) in a frozen sampling chart meets the actual condition (10). Thus the coefficient-matrix part of the moving-frame antighost correction has a collective bound; an independent factor \(\sqrt n\) for each of \(O(n)\) directions is unnecessary. Physical profile and rigging transports not covered by the frozen marking still require their own collective estimates.

## Global limitation

Directional Lipschitz control alone would not suffice. On a \(d\)-cube, the closed form \(\bigwedge_{a=1}^d(dx_a+\sqrt n\,dy_a)\) pulled back to the Lipschitz-one graph \(y=x\) has integral \((1+\sqrt n)^d\), which is \(e^{\Theta(n\log n)}\) when \(d\asymp n\). Subdividing dual cells into simplices can cancel the apparent \(1/p!\) gain by their number. The collective condition in (10)–(14) is genuine additional structure that this example does not satisfy.

The present results supply pairwise bridge paths and a stronger local derivative/creation estimate. They do not choose coherent higher bridges on every intersection, bound all partition derivatives, or replace the physical BV cycle by an arithmetic average. Those global tasks, together with the actual puncture-coordinate transport, remain open.
