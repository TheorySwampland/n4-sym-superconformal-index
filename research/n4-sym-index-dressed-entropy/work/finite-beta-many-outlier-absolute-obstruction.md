# A many-outlier obstruction to an absolute cap gap

Date: 2026-10-20. The physical shortest-path cycle has a cap contact region whose absolute mass grows exponentially relative to the strip baseline when there are at least nine unrestricted outliers over the frozen triangular core. Thus the absolute complement estimate proved for two outliers cannot extend to every fixed number of outliers. This is an obstruction to that estimate, not a lower bound for a signed fiber integral or for the index. This new derivation awaits independent review.

The construction retains the complete pair kernel, the motion of one core variable, the finite regulator, and the full holomorphic Jacobian. A separate [signed star calculation](finite-beta-scalar-star-signed-collapse.md) addresses cancellation after completing the transverse fibers.

## Statement

Use the fugacity family, full pair kernel \(W_\delta\), and radial profile from [the two-outlier contact estimate](finite-beta-two-outlier-contact-gap.md). In particular,

$$
\beta=\frac{\pi}{\sqrt{15}},\qquad
\gamma=\frac{\pi}{5},\qquad
\nu=\frac{\sqrt{15}}4,\qquad
L=-\beta-i\gamma,\qquad
\delta=\frac{\beta}{N^2},\qquad C=C_0N^4.
\tag{1}
$$

Fix an integer \(m\ge9\), and put \(K=N-m\). The frozen core \(w_j=p^{r_j}\), \(p=e^L\), uses the triangular midpoint lift with \(K\) vertices. Define

$$
\mathcal W_K(\mathbf w)=\prod_{i<j}W_\delta(w_i/w_j),
\qquad
F_K(z)=\prod_{j=0}^{K-1}W_\delta(z/w_j),
\qquad b=\beta/\gamma.
\tag{2}
$$

For the complete physical graph over the core and \(m\) outlier angles, write

$$
\omega_{\rm phys}^{(m)}
=
\frac{\mathcal W_{K+m}(\mathbf z)}{\mathcal W_K(\mathbf w)}
\frac{\det J}{(b+i)^K}
\prod_{\ell=1}^{m}\frac{d\vartheta_\ell}{2\pi i},
\qquad
J_{ij}=\partial_{\theta_j}u_i+i\delta_{ij}.
\tag{3}
$$

For every

$$
0<c<\frac{5\pi\nu}{32}(m-8),
\tag{4}
$$

there are angular boxes \(\Omega_N\), a fixed exponent \(A\), and \(N_0\), such that

$$
\boxed{
\int_{\Omega_N}|\omega_{\rm phys}^{(m)}|
\ge N^{-A}e^{cK}|F_K(1)|^m
\qquad(N\ge N_0).
}
\tag{5}
$$

One outlier in \(\Omega_N\) has angle tending to \(3\gamma\), strictly inside the cap. Hence \(\Omega_N\) lies in the cap complement of the strip plus sufficiently short fixed endpoint arcs. In particular, no bound of the form

$$
\int_{\text{cap complement}}|\omega_{\rm phys}^{(m)}|
\le N^{A'}e^{-gK}|F_K(1)|^m,\qquad g>0,
\tag{6}
$$

can hold for this physical fiber and these fixed \(m\).

## Positive component potential

Use the dimensionless coordinate \(T=\theta/\gamma\), height \(H=h/\beta\), and normalized full-source potential

$$
G(T,H)=
\frac{V((\beta H+i\gamma T)/L)-B}{2\pi\nu},
\qquad B=3\beta.
\tag{7}
$$

The full piecewise polynomial expression for \(G\) is derived in [the two-cap component calculation](finite-beta-two-cap-component-potential.md). At the two points needed here,

$$
G(1,\tfrac12)=\frac5{64},
\qquad
G(3,\tfrac12)=-\frac58.
\tag{8}
$$

Take one core vertex at its limiting strip endpoint \(T_c=1\), one cap outlier at \(T_a=3\), and \(m-1\) strip outliers at \(T_j=1\). Their original heights are respectively \(1,\frac12,1\). The zero-cost scalar edges run from the cap vertex to every strip vertex, including the core. The corrected height is \(\frac12\) at all \(m+1\) vertices. Therefore the sum of normalized potential changes is

$$
\boxed{
\sum_{\ell\in\mathcal C}G(T_\ell,H_\ell)
=m\frac5{64}-\frac58
=\frac5{64}(m-8).
}
\tag{9}
$$

The moved core is essential to this count: there are \(m\) strip targets, comprising \(m-1\) outliers and one core vertex. Its original potential was \(B\), so its gain must enter the pair-ratio comparison.

For \(m=2\), equation (9) reproduces the sharp negative example in the two-cap estimate. At \(m=8\), the component has zero continuum loss despite an interior cap angle. For \(m\ge9\), it has positive gain. The next step realizes the positive case without coincident points.

## Actual finite-rank star

The triangular midpoint lift is

$$
s_j=\frac{j+1/2}{K},\qquad
\epsilon_j=
\left\lfloor\frac{(j+1)^2}{2K}\right\rfloor
-\left\lfloor\frac{j^2}{2K}\right\rfloor,
\qquad r_j=s_j-\epsilon_j.
\tag{10}
$$

Choose the first index \(j_c\) with \(\epsilon_{j_c}=1\). It satisfies \(j_c=\sqrt{2K}+O(1)\), and its dimensionless angle is

$$
T_c=-r_{j_c}=1-O(K^{-1/2}).
\tag{11}
$$

Distinct core angles modulo \(\gamma\) have spacing \(\gamma/K\). Choose fixed positive numbers \(u,e_1,\ldots,e_{m-1}\), all sufficiently small, with the \(m\) numbers \(u,e_1,\ldots,e_{m-1}\) pairwise distinct. Set

$$
\vartheta_a=\theta_c+2\gamma+\frac{u}{C},
\qquad
\vartheta_j=\theta_c+\frac{u+e_j}{C}.
\tag{12}
$$

Allow these parameters to vary in a small fixed product box which preserves their positivity, separation, and smallness. This is the box \(\Omega_N\) in angular coordinates; its volume is a fixed positive constant times \(C^{-m}\).

For large \(N\), the satellites in (12) remain in the open strip. The cap outlier stays near \(3\gamma\). The only useful edges in this component are the scalar edges from the cap root to its \(m\) targets. Their costs are \(\delta/2+u\) for the core and \(\delta/2+e_j\) for the free strip satellites. Thus the exact corrected heights are

$$
h_a=h(\vartheta_a),\qquad
u_c=h_a+\frac{\delta}{2}+u,\qquad
u_j=h_a+\frac{\delta}{2}+e_j.
\tag{13}
$$

The original strip heights are near \(\beta\), while \(h_a\) is near \(\beta/2\). By choosing the constants small, each edge strictly improves its target. Reverse scalar edges and the phase-one and phase-three edges are separated by fixed angular distances. The other phase-two base has larger radial cost and cannot improve (13).

No different core vertex enters the component. Every useful edge has angular deviation \(O(C^{-1})\) from an integer multiple of \(\gamma\). The folded core separation \(\gamma/K\gg C^{-1}\) excludes such an edge from any star vertex to a second core vertex. Core-to-core useful edges are likewise absent. Therefore (13) is the actual shortest-path solution, with every other core height unchanged.

The fixed radial differences \(e_i-e_j\) and \(e_j-u\) keep the strip vertices distinct as their angles coalesce in the large-\(N\) limit. The positive parameters also keep each cap-target pair off the scalar pole. Taking the parameter box smaller if needed avoids every remaining zero and pole of the finitely many internal pair factors.

The piecewise polynomial potential is Lipschitz on this compact region. Consequently,

$$
\Delta_N
:=
\sum_{\text{outlier }\ell}[V(\log z_\ell/L)-B]
+[V(\log z_c/L)-B]
=
\frac{5\pi\nu}{32}(m-8)
+O_m(\max(u,e_1,\ldots,e_{m-1}))
+O_m(K^{-1/2}+\delta+C^{-1}).
\tag{14}
$$

For a prescribed \(c\) satisfying (4), choose the fixed parameter box sufficiently close to the origin, then take \(N\) large. Equation (14) gives \(\Delta_N>c\) with a fixed margin throughout the box.

## Complete pair comparison

The spectator comparison here is two-sided. All phases of the zero and pole divisors of \(W_\delta\) are integer multiples of \(\gamma\). For a moving star vertex and a core vertex other than \(j_c\), folded angular separation from each such phase is at least \(c_0/K\), uniformly throughout the box. Hence both zero and pole clearances are polynomial in \(N^{-1}\).

The triangular empirical distribution has discrepancy \(O(K^{-1})\). Truncating each of the finitely many logarithmic divisor factors below its polynomial clearance gives variation \(O(\log N)\); the normally convergent remainder is smooth. The same integration-by-parts comparison used for the [two-outlier fiber](finite-beta-two-outlier-contact-gap.md) therefore gives, now with both inequalities,

$$
\sum_{k\ne j_c}\log|W_\delta(z/w_k)|
=K V(\log z/L)+O_m(\log N)
+O_m(K\delta|\log\delta|)
\tag{15}
$$

for every moving vertex. The original core factors divided out have the same two-sided comparison with potential \(B\). So does \(F_K(1)\), whose midpoint separation prevents a zero. All internal star factors have finite nonzero limits on the chosen box, and their inverses are uniformly bounded. It follows that

$$
\boxed{
\log
\frac{|\mathcal W_{K+m}(\mathbf z)|}
{|\mathcal W_K(\mathbf w)|\,|F_K(1)|^m}
=K\Delta_N+O_m(\log N)
+O_m(K\delta|\log\delta|).
}
\tag{16}
$$

The error \(K\delta|\log\delta|\) tends to zero. This comparison includes the changed interactions of the moved core with every spectator, rather than estimating just the cap and the free satellites.

## Full Jacobian

Let \(a=-b/4\) be the cap slope. Order the affected vertices with the cap root first, followed by its \(m\) targets. On the box, the cap-to-core angular offset is positive and every cap-to-free-satellite offset is negative. Write these signs as

$$
\sigma_c=+1,\qquad \sigma_j=-1.
\tag{17}
$$

The root row has diagonal entry \(a+i\). Each target row has root-column entry \(a+C\sigma_j\) and its own diagonal entry \(i-C\sigma_j\), with no other nonzero entries. The unaffected core rows are diagonal with entry \(b+i\). Therefore

$$
\boxed{
\frac{\det J}{(b+i)^K}
=\frac{a+i}{b+i}
\prod_{j\in\{\text{core and free targets}\}}(i-C\sigma_j).
}
\tag{18}
$$

In particular,

$$
\left|\frac{\det J}{(b+i)^K}\right|
=\frac{|a+i|}{|b+i|}(1+C^2)^{m/2}.
\tag{19}
$$

This is the projected full top-form Jacobian, including derivatives with respect to the frozen core angle before restriction to the fiber. Dropping that core row would miss one factor of order \(C\).

The angular coordinate change in (12) has determinant \(C^{-m}\). Thus the Jacobian growth cancels the small angular volume up to fixed positive constants. Combining (14), (16), and (19) proves (5).

## Scope

The result rules out an all-fixed-\(m\) extension of the two-outlier absolute cap suppression. It does not disprove the proposed entropy formula, nor does it determine the signed \(m\)-outlier integral. A signed contour deformation can cancel this absolute peak against adjacent portions of the same transverse cycle.

In particular, the [scalar-star signed collapse](finite-beta-scalar-star-signed-collapse.md) requires the completed paired transverse fibers. An individual one-sign box \(\Omega_N\) is only a portion of those fibers, so its exponentially large total variation is compatible with that cancellation mechanism. Estimating many-outlier sectors must retain their signed contour geometry.
