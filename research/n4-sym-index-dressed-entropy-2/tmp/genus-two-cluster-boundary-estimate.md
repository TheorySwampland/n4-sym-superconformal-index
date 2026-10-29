# Target radius for a complete intersecting cluster

Date: 2026-10-28. Sixteenth analytic batch, starting from `5427491`. Status: a quantitative target-connectivity test for the proposed cluster-boundary mechanism; the required physical proper-domain estimate remains unproved. The exploration entry, sixteenth coordination, and report completion requirement were read in full. The new path was checked absent before writing. No parameter scan, unchanged proof, or certificate was rerun.

The intended estimate was a complete proper target neighborhood for the selected genus-two families, with every intersecting and larger-excess branch retained and total inverse-radius cost \(o(N^2)\). The new hard graph and resolved source estimates are inputs. They do not by themselves control how far the full near-zero target preimage can extend through an almost singular cross-normal direction.

The concrete calculation below quantifies that missing issue. In the bounded four-soft-variable model already used by the [normal-constant task](genus-two-normal-constant-estimate.md), the complete near-zero preimage connects two smooth curve components to a mixed two-dimensional component at target scale \(O(\epsilon\sqrt{\mu})\). Excluding the mixed component therefore forces an inverse-radius logarithm at least \(\log(1/\epsilon)+\tfrac12\log(1/\mu)-O(1)\). The hard block and the standard determinant can remain controlled while that cost is quadratic.

This is a test of an inference from the available local hypotheses. It is not a Bethe counterexample, a lower bound for the original index, or a proof that the physical cross-normal coefficient has the model's size. Enlarging to the whole union avoids the stated separation requirement, but then the entire mixed component and its outside source/current must actually be estimated.

## Required physical domain

Let \(F_N\) denote the actual map to logarithmic target coordinates on the proper graph resolution, centered at the physical target. The already established proper trace uses its full holomorphic top form \(\omega_N\). For a packet domain \(X_\Gamma\) proper and generically finite over a target polydisk

\[
\Delta_{\mathbf r}
=\{w:|w_i|<r_i,\ 1\le i\le N-1\},
\]

the [resolved-end estimate](genus-two-end-estimate.md) supplies the inverse-free inequality

\[
|T_\Gamma(0)|
\le\frac{\sqrt{D_N}}{\pi^{(N-1)/2}\prod_i r_i}
\|\omega_N\|_{L^2(X_\Gamma)},
\qquad \log D_N=O(N\log N).
\tag{1}
\]

Its end norm is bounded by the original source anchor times

\[
\exp[C N\{Y+\log(NT+e)\}].
\tag{2}
\]

The [new hard-radius estimate](genus-two-joint-hard-estimate.md) leaves at most \(T=144Q\) soft coordinates and gives a hard graph of radius

\[
R_H=\exp[-C\{Y+\log(NT+e)\}]
\tag{3}
\]

containing every previously constructed genus-two node. All old hard and source normalizations remain present.

To conclude a complete-current bound from (1), one still needs the whole preimage assigned to the packet and

\[
\sum_i\log^+(1/r_i)=o(N^2),
\tag{4}
\]

as well as the corresponding source estimate on its regular pieces. A cut containing only a node or one open end is not such a packet. Taking a connected component of the full proper preimage makes properness automatic, but does not prove that this component stays in the source-controlled neighborhoods.

## Four-variable test with unchanged hard directions

Take real parameters

\[
0<\epsilon<\mu/4<1/4,\qquad
\delta=\epsilon/\mu,\qquad
c=1-\delta.
\tag{5}
\]

Use two inverse-coordinate pairs \((a,b)\), \((x,y)\), and the holomorphic potential

\[
\boxed{V=-\mu(ab+xy)+\frac12(ab)^2+\frac12(xy)^2+c\,abxy.}
\tag{6}
\]

Additional variables may be appended with potential \(\tfrac12\sum_j z_j^2\). Their derivative block is exactly the identity and they stay zero in the calculation below. Thus the mechanism uses only four retained soft directions, independently of rank.

Put \(A=ab\) and \(X=xy\). The four soft target coordinates are

\[
\boxed{F=(b(A+cX-\mu),\ a(A+cX-\mu),
y(X+cA-\mu),\ x(X+cA-\mu)).}
\tag{7}
\]

The origin has nonsingular Hessian with the two pair eigenvalues \(\pm\mu\). Its inverse-determinant logarithm is \(4\log(1/\mu)\). The pure-pair mixed coefficients in (6) are one, and all fixed-order derivatives on a fixed polydisk are bounded independently of \(\epsilon\). These facts are the input features of the existing normal-constant test; they are not recomputed as a physical spectrum claim here.

The physical zero set of this model contains the two smooth curves

\[
C_1=\{A=\mu,\ x=y=0\},\qquad
C_2=\{X=\mu,\ a=b=0\},
\tag{8}
\]

and the mixed component

\[
\boxed{C_{12}=\left\{A=X=\frac{\mu}{1+c}\right\}.}
\tag{9}
\]

The last component has complex dimension two. It is retained explicitly. At \(c=1\), the three components join the larger hypersurface \(A+X=\mu\). For \(c<1\), their nearby target preimages can already connect at the scale determined next.

## Exact small-target connection

Consider the real path

\[
a=b=\sqrt\mu\cos\theta,\qquad
x=y=\sqrt\mu\sin\theta,\qquad 0\le\theta\le\pi/2.
\tag{10}
\]

It joins the balanced points of \(C_1\) and \(C_2\), and stays inside a ball of radius \(2\sqrt{\mu}\). Since \(A+X=\mu\), equations (7) reduce exactly to

\[
F_1=F_2=-\delta\mu^{3/2}\cos\theta\sin^2\theta,
\]
\[
F_3=F_4=-\delta\mu^{3/2}\sin\theta\cos^2\theta.
\tag{11}
\]

Hence

\[
\boxed{\|F\|_\infty\le\frac{2}{3\sqrt3}\epsilon\sqrt\mu}
\tag{12}
\]

along the entire path.

At its midpoint, all four coordinates equal \(\sqrt{\mu/2}\). Join this point to the balanced point of \(C_{12}\) by

\[
a=b=x=y=s,
\qquad \sqrt{\mu/2}\le s\le\sqrt{\mu/(2-\delta)}.
\tag{13}
\]

Every target coordinate on this segment equals

\[
s\{(2-\delta)s^2-\mu\}.
\]

Its modulus is at most \(C\epsilon\sqrt{\mu}\), with one absolute constant \(C\). For example, the bracket lies between \(-\delta\mu/2\) and zero, while \(s\le\sqrt{\mu/(2-\delta)}\). Thus

\[
\boxed{\text{The balanced points of }C_1,\ C_2,\ C_{12}
\text{ lie in one connected component of }
F^{-1}(\Delta_{C\epsilon\sqrt\mu})}
\tag{14}
\]

within a ball of radius \(2\sqrt{\mu}\). Here \(\Delta_r\) is the equal-radius polydisk in the four soft targets. The appended hard targets are exactly zero.

This conclusion uses actual paths in the full target preimage. It does not replace a selected sheet by an unrelated homology class or ignore a regular seam.

## Necessary radius for a separated packet

A proper restriction to an open subdomain over a connected target polydisk, keeping the selected center component but excluding another center component, must be open and closed in the complete preimage assigned to that polydisk. It cannot cut through the paths (10) or (13) without introducing an additional boundary and its current.

Consequently any target polydisk separating the two curves from the mixed component in this model must have at least one soft radius satisfying

\[
\boxed{\min_{1\le i\le4}r_i\le C\epsilon\sqrt\mu.}
\tag{15}
\]

Equivalently,

\[
\boxed{\sum_i\log^+(1/r_i)
\ge\log(1/\epsilon)+\frac12\log(1/\mu)-O(1).}
\tag{16}
\]

For a rank-indexed comparison, choose \(\mu_N=e^{-P_N}\) with \(P_N=o(N^2)\) and \(\epsilon_N=e^{-N^2}\), ensuring \(\epsilon_N<\mu_N/4\) at large rank. The standard inverse cost remains \(4P_N=o(N^2)\); all appended hard modes are exactly controlled; the local coefficient bounds are uniform. Yet any separated target polydisk as in (15) has cost at least

\[
N^2+\tfrac12P_N-O(1).
\tag{17}
\]

One may take \(P_N=\log^8(N+e)\). Then the connecting paths lie inside every node radius of the form (3) in the stated transition regime, for sufficiently large rank. Thus the test does not rely on leaving the newly controlled hard graph before the target connection occurs.

The available source upper bound (2) and finite-degree factor in (1) retain this loss; they do not supply an additional compensating vanishing with ε. A sharper actual source norm could change the estimate, but is not part of the local inputs tested here. No numerical example or parameter scan is used in this conclusion.

The model's \(\epsilon_N\) is not identified with an actual Bethe constant. Equation (17) establishes only that a subquadratic isolated-domain estimate does not follow from the local hard threshold, bounded jets, standard product, and nonzero pure smoothing coefficients alone. A physical argument must additionally control the cross-normal mechanism or include and estimate the connected larger union.

## Enlarging the union

Including \(C_{12}\) removes the particular separation requirement (15). It does not produce a global complete boundary inside the controlled node chart. For example, on \(C_{12}\) one may let \(a\) vary and set

\[
b=\frac{\mu}{(1+c)a},\qquad
x=y=\sqrt{\mu/(1+c)}.
\tag{18}
\]

This is a zero-target path that reaches the boundary of any prescribed bounded node chart in the \(a\) direction. The source-controlled local graph must therefore be continued along the complete mixed component, with all its outer charts and intersections. The already known compactification of the two individual genus-two curves supplies no compactification or source estimate for this larger component.

In the actual problem, the complete proper graph already contains every such component. The unresolved issue is quantitative localization of its full preimage to a union where the source and current estimates are available. No complete physical neighborhood satisfying (4) was obtained in this task.

## Result of the boundary test

The new controlled quantity is the connecting target scale \(C\epsilon\sqrt{\mu}\) and its necessary inverse-radius cost (16). It is the boundary consequence of the cross-normal test, not a second proof of its normal coefficient.

The proposed generic construction of a complete genus-two target polydisk from the local hard graph is therefore stopped at this step. The physical alternatives remain: quantitatively bound the actual cross-normal constants, or estimate the entire connected excess union before applying the proper-pushforward inequality. Neither alternative is supplied by the local path calculation. The full genus-two proper-cluster pressure remains unresolved.
