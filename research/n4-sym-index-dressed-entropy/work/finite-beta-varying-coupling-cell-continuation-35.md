# Varying-coupling cell continuation along a coarse contour

Date: 2026-10-23. Every two-color rational cell has an algebraic continuation from zero coupling outside a finite set of coupling values. For any fixed stage, an arbitrarily small, positive-measure, reflection-preserving adjustment of the exact coarse contour avoids the union of these finite sets for every required color fraction. It therefore supports nondegenerate frozen cells along its entire coupling path, including its zero-coupling endpoints.

The adjusted coarse contour retains the complete physical source and original regulator. Its conditional averaged force can be made arbitrarily small in maximum norm. The unadjusted contour has zero conditional averaged force pointwise, a strengthening of its previously established moment cancellation. These are coarse and frozen-cell statements. They do not supply the optical Bloch inverse along the whole path, control interactions among varying cells, or construct an exact finite-particle critical point. The new deductions await separate independent review.

The inputs are the [exact coarse contour](finite-beta-exact-coarse-contour-correction-34.md), the [optical matching condition](finite-beta-acoustic-microcell-assembly-34.md), and the [physical-coupling coefficient method](finite-beta-rational-cell-existence-30.md). No finite-rank numerical scan is used.

## Algebraic family

Fix positive integers \(n,k\), and set \(l=n+k\). Let \(A,B\) be monic of degrees \(n,k\), with \(P=AB\). The coupling-dependent frozen cell equation is

\[
\boxed{
E_\lambda(A,B)
=zP''-(l-1-\lambda k)A'B-(l-1+\lambda n)AB'=0.
}
\tag{1}
\]

At a root of \(A\), it says
\(zP''/P'-(l-1)=-\lambda k\); at a root of \(B\), the right side is \(\lambda n\). These are precisely the two frozen cotangent equations after the common scale is removed. At \(\lambda=1\), (1) is the physical cell equation used previously. At \(\lambda=0\), it reduces to

\[
zP''-(l-1)P'=0,
\qquad P=z^l+c.
\tag{2}
\]

Fix scale by the product gauge

\[
\boxed{A(0)B(0)=1.}
\tag{3}
\]

This gauge treats both colors symmetrically and is transverse to common root scaling on every regular cell. It differs from the one-color constant-term gauge used in the physical-coupling count.

## Boundary resonance

No nonzero root of \(P\) can be multiple in a solution of (1). If its multiplicity were \(m\ge2\), the term \(zP''\) would have a nonzero term of order \(m-2\), whereas both other terms start at order at least \(m-1\).

Suppose zero has multiplicities \(r\) in \(A\) and \(s\) in \(B\), and put \(m=r+s\). For \(0<m<l\), the lowest nonzero coefficient of (1) requires

\[
m(m-l)+\lambda(kr-ns)=0.
\tag{4}
\]

Consequently every partial zero-root collision is confined to the finite real set

\[
\mathcal R_{n,k}
=\left\{
\frac{m(l-m)}{kr-ns}:
\begin{array}{c}
0\le r\le n,\quad0\le s\le k,\\
0<m=r+s<l,\quad kr\ne ns
\end{array}
\right\}.
\tag{5}
\]

Every member has absolute value at least one. Indeed,

\[
\begin{aligned}
m(l-m)-(kr-ns)
&=r(n-r)+s(k-s)+2s(n-r)\ge0,\\
m(l-m)+(kr-ns)
&=r(n-r)+s(k-s)+2r(k-s)\ge0.
\end{aligned}
\tag{6}
\]

Equality in the first line, for a proper nonempty cluster, occurs only at \((r,s)=(n,0)\), and equality in the second only at \((0,k)\). Thus \(+1\) and \(-1\) are the first possible boundary resonances. In particular, zero coupling is not a boundary degeneration.

For \(\lambda\notin\mathcal R_{n,k}\), the only monic solution with \(P(0)=0\) is

\[
A=z^n,\qquad B=z^k.
\tag{7}
\]

This statement includes all possible collisions and escapes needed for the coefficient count; it is stronger than simply checking that a selected branch has no visible pole.

## Finite fiber and discriminant

Write

\[
A=z^n+\sum_{r=1}^n a_rz^{n-r},
\qquad B=z^k+\sum_{s=1}^k b_sz^{k-s}.
\]

Give \(a_r,b_s\) weights \(r,s\). The leading coefficient of (1) vanishes identically, leaving \(l-1\) equations \(F_h=0\), of weights \(h=1,\ldots,l-1\). Equation (7) says that

\[
F_1=\cdots=F_{l-1}=a_nb_k=0
\]

has only the coefficient origin when \(\lambda\notin\mathcal R_{n,k}\). These \(l\) homogeneous polynomials are therefore a system of parameters in a polynomial ring and form a regular sequence. The weighted Hilbert-series calculation gives

\[
\dim_{\mathbb C}
\frac{\mathbb C[a_1,\ldots,a_n,b_1,\ldots,b_k]}
{(F_1,\ldots,F_{l-1},a_nb_k-1)}
=\frac{l!}{n!k!}
=\binom ln.
\tag{8}
\]

The constant-fiber argument is the same elementary graded-module argument as in the physical-coupling note: multiplication by the weight-\(l\) element \(a_nb_k\) is injective, homogeneous lifts of a basis modulo it generate a finite torsion-free module over \(\mathbb C[a_nb_k]\), and that module is free. Thus (8) is a scheme length, without an assumption that its points are reduced.

The family is proper over compact parameter sets disjoint from \(\mathcal R_{n,k}\). To see this directly, suppose coefficients became unbounded along \(\lambda_j\to\lambda_*\notin\mathcal R_{n,k}\). Divide every coefficient of weight \(d\) by \(R_j^d\), where \(R_j\) is the largest weighted coefficient modulus. A subsequence converges to a nonzero normalized solution of \(F_h=0\) with \(a_nb_k=0\), contradicting (7). The finite fibers and this bound give a finite algebraic family over the complement of the resonance set.

At zero coupling, (3) gives \(P=z^l+1\). Its \(l\) distinct roots can be partitioned into the two colors in exactly \(\binom ln\) ways. Every resulting coefficient point is simple: multiplication \((A,B)\mapsto AB\) has invertible derivative when \(A,B\) are coprime, and the coefficient equations in (2), together with the constant-term gauge, independently prescribe all coefficients of \(P\).

It follows that there is a finite algebraic set

\[
\boxed{
\Sigma_{n,k}\supset\mathcal R_{n,k},
\qquad 0\notin\Sigma_{n,k},
}
\tag{9}
\]

outside which every fiber consists of \(\binom ln\) distinct regular points and every coefficient Jacobian is invertible. One way to obtain (9) is to take the discriminant of the finite coefficient algebra, adding its denominators and the boundary resonances. That discriminant is not identically zero because the zero-coupling fiber is reduced. Equivalently, the critical locus of the finite family has a proper algebraic image in its one-dimensional parameter base, hence a finite image.

No assertion is made that the additional values in \(\Sigma_{n,k}\) are real, or that the disk \(|\lambda|<1\) is free of optical degeneracy. The real-resonance calculation alone would not prove either claim.

## Continuation consequence

Let \(\lambda:[0,1]\to\mathbb C\setminus\Sigma_{n,k}\) be continuous, with \(\lambda(0)=0\). Every chosen zero-coupling partition has a unique lifted cell branch along this parameter path. Its roots remain nonzero and distinct. On the compact path, there are positive lower bounds for root moduli, pair separation, and the smallest singular value of the coefficient Jacobian, and finite upper bounds for the roots and the inverse Jacobian.

Locally, simple roots give invertible changes between coefficients and labeled logarithmic roots. Evaluating the linearized equation (1) at those roots multiplies the physical force derivative by nonzero factors. The product gauge is transverse to translation. Therefore the same compactness statement gives a bounded frozen force inverse on the trace-zero section.

If the coupling path obeys

\[
\lambda(1-t)=\lambda(t),
\tag{10}
\]

its second half retraces the first. The lifted branch then returns to its original zero-coupling cell, with no monodromy mismatch at the two ends. Continuous logarithms can be chosen on the first half and retraced on the second; after trace centering they give a closed colored-cell family.

These bounds may depend very badly on \(n,k\) and the chosen path. A frozen-cell inverse does not by itself bound a repeated-cell Bloch inverse or the inverse of a nonperiodic assembly.

## Pointwise coarse force

The exact coarse note constructs \(\rho(y)\), analytic away from its integrable endpoint logarithms, and an inverse cumulative contour \(y(t)\), with

\[
\rho(y(t))y'(t)=1,
\qquad y(1-t)=1-y(t).
\tag{11}
\]

Its effective one-period equation on the real interval is

\[
H\rho+G=0,
\qquad
G(y)=i\epsilon(y-1/2)
+\frac1{2\pi}\int_0^1\widetilde S(y-s)\rho(s)\,ds,
\qquad \epsilon=M^{-1}.
\tag{12}
\]

Here \(\widetilde S\) contains all the physical source modes surviving the exact \(M\)-fold average, with the original \(\delta_N\). The smooth integral in (12) is analytic in the parallelogram used for the contour construction and is unchanged by deforming its integration path there.

Consider the cotangent Cauchy transform

\[
C(z)=\int_0^1\cot\pi(z-s)\rho(s)\,ds.
\tag{13}
\]

At each interior point of the real interval, its upper and lower boundary values are

\[
C_\pm(y)=-G(y)\mp i\rho(y).
\tag{14}
\]

The right sides are analytic continuations into the corresponding sides of the interval. Deforming the interval to the simple inverse cumulative arc changes a Cauchy transform by the residue \(\pm2i\rho(z)\) precisely in the swept region. Consequently its two boundary values on the new arc still have average \(-G\). This proves the same principal-value identity on that arc. Endpoint logarithms cause no extra term: their integrals over shrinking endpoint arcs tend to zero.

Using (11), the result is the pointwise identity

\[
\boxed{
2\pi\operatorname{PV}\int_0^1
\cot\pi(y(t)-y(s))\,ds
+2\pi i\epsilon(y(t)-1/2)
+\int_0^1\widetilde S(y(t)-y(s))\,ds
=0,
\quad0<t<1.
}
\tag{15}
\]

This is the conditional force averaged over the two lift colors at a fixed folded position. The individual colors still have the optical force specified in the matching condition; (15) does not set those forces separately to zero.

## Contour adjustment

Fix a stage \(M\), its finite collection of rational color fractions, and the union

\[
\Sigma_M=\bigcup_{p=0}^{M-1}\Sigma_{n_p,k_p}.
\tag{16}
\]

It is finite and excludes zero. The exact matching path is

\[
\lambda_y(t)=F_y(t)y'(t),
\qquad
F_y(t)=1+\frac{\omega_y((p+y(t))/M)}{2\pi i}.
\tag{17}
\]

The \(M\)-fold symmetry makes \(F_y\) independent of \(p\). Reflection makes both \(F_y\) and \(y'\) even under \(t\mapsto1-t\), so (10) holds. The endpoint asymptotic gives \(\lambda_y(t)\to0\). Thus some fixed endpoint neighborhoods already avoid \(\Sigma_M\); no endpoint detour is needed.

On the complementary compact interval, choose finitely many smooth bumps \(\psi_j\), supported away from the endpoints and satisfying

\[
\psi_j(1-t)=-\psi_j(t).
\]

They may be chosen so that, at every point of this compact interval, at least one \(\psi_j'\) is nonzero and its derivative term dominates its source feedback. For example, around each point of the first half interval choose a narrow bump with derivative one there, reflect it antisymmetrically, and use a finite subcover; at the midpoint use an antisymmetric bump centered there. Narrowing a bump makes its supremum small relative to its specified derivative.

For small complex parameters \(a=(a_j)\), set

\[
v_a(t)=y(t)+\sum_j a_j\psi_j(t).
\tag{18}
\]

Keep the measure \(dt\) and the original real color probabilities. This is still a positive probability law, with exact reflection and trace zero. The contour remains simple for sufficiently small parameters. On the support of the perturbation its derivative has a positive rotated real part; outside that compact support the original contour is unchanged.

The physical source in (17) is now evaluated on this new law, without truncation or alteration of the regulator. Its parameter dependence is holomorphic. At \(a=0\),

\[
\partial_{a_j}\lambda_{v_a}(t)
=F_y(t)\psi_j'(t)
+y'(t)\partial_{a_j}F_{v_a}(t).
\tag{19}
\]

The second term is bounded by a constant times \(\|\psi_j\|_\infty\), because the complete source kernel is analytic on a fixed tube. The first is nonzero when the chosen derivative equals one, since the source estimate makes \(F_y\) exponentially close to one. The narrow-bump construction therefore makes (19) nonzero for at least one \(j\) at every relevant \(t\). The same holds for all sufficiently small parameters.

This proves elementary parameter transversality to each point of \(\Sigma_M\). More explicitly, near any equation \(\lambda_{v_a}(t)=\sigma\), solve it for one complex parameter using (19). For fixed other parameters its solutions are the image of a real one-dimensional smooth curve in that complex parameter plane, hence have two-dimensional measure zero. A countable coordinate cover and Fubini's theorem show that the union of all bad parameter choices has measure zero. The finite union over \(\sigma\in\Sigma_M\) still has measure zero.

Consequently, in every neighborhood of zero parameters, there is a choice with

\[
\boxed{\lambda_{v_a}([0,1])\cap\Sigma_M=\varnothing.}
\tag{20}
\]

The unchanged endpoint neighborhoods remain safe after shrinking the parameter ball: their source feedback is uniformly small, and their matching paths still tend to zero. Reflection gives a retraced coupling path, so every required rational fraction has a closed nondegenerate cell family along (20).

## Averaged force cost

The contour adjustment can be arbitrarily small in \(C^2\), with support in a fixed interior compact interval. Its conditional averaged force obeys

\[
\boxed{
\|\overline f[v_a]\|_\infty
\le C_M\|v_a-y\|_{C^2}.
}
\tag{21}
\]

Here the norm on the right is over the perturbation support, and the left includes the whole open period. The constant is finite at every fixed stage, and the full source is included.

For the singular term, on a compact neighborhood of the perturbation support subtract

\[
\frac1{\pi v_a'(t)(t-s)}
\]

from the cotangent kernel near \(s=t\). The remainder and its change are bounded by the \(C^2\) norms and the positive lower derivative and chord bounds on that compact region. The subtracted principal value is proportional to \(\log(t/(1-t))\), which is bounded there. Away from this region the perturbed integration points stay a fixed distance from the evaluation point, so the kernel change is uniformly Lipschitz. This also controls evaluation points arbitrarily close to either seam, where the contour itself was left unchanged. The Gaussian and complete source terms are directly Lipschitz on the fixed tube. Applying these bounds to (15) proves (21).

Thus the adjustment preserves all continuum stationary moments up to an arbitrarily small error, and in fact controls the stronger conditional averaged force. It does not preserve the exact zero in (15) unless the detour is zero.

For example, choose the adjustment smaller than both \(M^{-1}\) and any prescribed tolerance divided by \(C_M\). The physical displacement caused by this adjustment is then at most \(M^{-2}\), so the full corrected contour still has height at most \(2M^{-2}\) and the same triangular limit.

## Original regulator and all integer ranks

At a fixed stage, the construction can first be made at the continuous \(\delta=0\) limit of the physical coefficient family. The original coefficients at \(\delta_N\) converge to that limit. The Hilbert-transform Neumann construction of \(\rho\), its inverse contour on compact interior arcs, and the source feedback in (17) therefore converge continuously. The common endpoint logarithmic bounds make \(\lambda(t)\to0\) uniform in these regulators.

The adjusted limiting path in (20) is compact and has positive distance from \(\Sigma_M\). Hence the same fixed bump parameters applied to the exact \(\delta_N\) contour satisfy (20) for every sufficiently large integer \(N\). The frozen-cell clearance and inverse bounds can be chosen uniformly for those ranks. The averaged-force bound (21) is uniform there as well.

This is a stagewise all-rank construction, with no denominator subsequence. Its constants depend on the stage, and the finite-particle occupation counts and the incomplete final cell still require the usual integer bookkeeping. No claim of a uniform-in-stage global Jacobian follows.

## Remaining assembly problem

The finite algebraic discriminant no longer prevents choosing nondegenerate frozen cells along an arbitrarily accurate positive coarse contour. At each fixed stage, their logarithmic coordinates, clearance, and frozen inverses are bounded all the way to zero coupling at the seams. A separate weak-coupling theorem can improve these qualitative seam bounds.

The missing global input is stronger: the repeated-cell optical symbol along the interior coupling path may have a zero at a nonzero Bloch frequency even when the finite cell is nondegenerate. Varying cells introduce additional coupling and seam discretization errors. These effects need a complement inverse and a force remainder estimate in a compatible norm. Original-cycle incidence and signed coefficient extraction remain separate. Neither generic contour avoidance nor the pointwise coarse identity proves them.

The [bulk matching construction](finite-beta-coarse-cell-bulk-matching-35.md) uses these families to obtain actual all-integer-rank approximate arrays and a complete mean-force estimate. The [seam geometry theorem](finite-beta-seam-clearance-optical-scale-35.md) supplies translated chord clearance and the local endpoint scale. The [imaginary-axis strip theorem](finite-beta-cell-imaginary-axis-strip-35.md) gives an explicit all-word continuation region and local inverse there. Its global real-interval coercivity requires a separate argument before application to the varying complex coarse tangent.
