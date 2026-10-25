# Localizing Laurent tests and straightening the analytic flux

Date: 2026-10-25. This addendum supplies two analytic details for [the coarse weak Green identity](finite-beta-coarse-weak-green-injectivity-39.md): the continuity needed to turn global Laurent tests into a local distributional equation, and the order in which the flux may be straightened to the real circle.

The correct order is to regularize and continue \(g=\mathsf H_{\Gamma_M}q\) first. An arbitrary \(H^1\) flux on the original contour is not assumed to admit analytic contour deformation. Ordinary \(L^p\) Plemelj theory for \(q\) also does not, by itself, justify the distributional jump of the weak functional. The arguments below fill these two separate steps. They concern only the exact stationary coarse contour and retain the complete source.

## Admissible test space

Let
\[
W(\varphi)=\int_{\Gamma_M}q(z)(\mathcal L_M\varphi)(z)\,dz,
\qquad q=\rho u\in L^1(|dz|).
\tag{1}
\]

Use test functions that are smooth on every compact open arc and agree with a holomorphic function on a fixed neighborhood of each seam. They are periodic on the folded cylinder. For a fixed finite cover, equip this space with the supremum norms of the function and its first two complex tangential derivatives on the regular arc patches, and with the ambient holomorphic \(C^2\) norm on the seam patches. Denote their sum by \(\|\varphi\|_{\mathscr T^2}\).

The physical pair-Jacobian definition gives
\[
\boxed{
\|\mathcal L_M\varphi\|_{L^\infty(\Gamma_M)}
\le C_M\|\varphi\|_{\mathscr T^2}.
}
\tag{2}
\]

Here the exact stationarity of the contour is useful. Its averaged force equation gives
\[
\|\mathsf H_{\Gamma_M}\rho\|_\infty<\infty:
\tag{3}
\]
the conditional coordinate \(d\) is bounded, and every complete smooth-source convolution of \(\rho\) and \(d\rho\) is bounded.

To verify (2), the cotangent part of the displacement derivative has local integrand
\[
-2\pi^2\csc^2\pi(z-w)\,[\varphi(z)-\varphi(w)]\rho(w).
\]
On a common patch, subtract
\[
-2\pi\varphi'(z)\cot\pi(z-w)\rho(w).
\]
The remaining kernel is bounded by the local \(C^2\) norm of \(\varphi\), because
\[
\varphi(z)-\varphi(w)-\varphi'(z)(z-w)
=O(\|\varphi\|_{\mathscr T^2}|z-w|^2).
\]
This holds on a compact regular arc by complex tangential Taylor integration, and near a seam by the stipulated holomorphic extension of the test. The subtracted term is controlled by (3). Separated patches have bounded kernels. The Gaussian and complete source derivatives are bounded operators on bounded test differences. This proves (2), with a finite constant at the selected stage.

Consequently
\[
|W(\varphi)|
\le C_M\|q\|_{L^1(|dz|)}\|\varphi\|_{\mathscr T^2}.
\tag{4}
\]

In particular, \(W\) is a finite-order scalar distribution on every compact interior arc. No extension to arbitrary nonsmooth seam data is required. The logarithmic density and the vanishing mass-coordinate derivative at a seam are therefore not silently replaced by a smooth coordinate chart there.

## Laurent tests determine the interior distribution

Set \(w(z)=e^{2\pi iz}\), and define
\[
\mathcal C(\zeta)=W\!\left(\frac1{w-\zeta}\right),
\qquad \zeta\notin w(\Gamma_M).
\tag{5}
\]

The test in (5) is admissible. Equation (4) implies that \(\mathcal C\) is holomorphic in each complementary component. It also justifies termwise evaluation of its Laurent expansions, because these expansions converge with two derivatives uniformly in a neighborhood of the contour. If \(W(e_m)=0\) for every \(m\in\mathbb Z\), then
\[
\mathcal C(\zeta)=0
\tag{6}
\]
outside a sufficiently large disk and inside a sufficiently small disk. The folded contour is a Jordan curve surrounding the origin in the \(w\)-plane, so analytic continuation gives (6) on both complementary components.

For the local implication, fix a compact interior arc \(K\). Choose a real smooth cutoff \(\chi\), equal to one near \(K\), supported in a larger regular arc, and zero near every seam. Then
\[
\mathcal C(\zeta)
=W\!\left(\frac{\chi}{w-\zeta}\right)
+W\!\left(\frac{1-\chi}{w-\zeta}\right).
\tag{7}
\]

Both tests are admissible. The second term is holomorphic across a neighborhood of \(w(K)\): its denominator is canceled by the zero numerator near that arc, and (4) gives the necessary continuity. Thus the first term has zero distributional jump across \(w(K)\).

For clarity, this last jump can be reduced directly to the real-line distributional Cauchy formula. Parametrize the larger arc analytically as \(w=\gamma(s)\), with \(\gamma'(s)\ne0\), and let \(T\) be the compactly supported scalar distribution obtained from \(W\chi\). In a sufficiently small complex chart,
\[
\frac1{\gamma(t)-\gamma(\sigma)}
=\frac1{\gamma'(t)(t-\sigma)}+R(t,\sigma),
\tag{8}
\]
where \(R\) is smooth in \(t\), holomorphic in \(\sigma\), and regular across \(t=\sigma\). The term involving \(R\) has no jump. The remaining term is the Cauchy transform of the finite-order distribution \(\gamma'^{-1}T\). Its two boundary values differ by \(2\pi i\,\gamma'^{-1}T\), up to the choice of orientation.

This distributional boundary formula follows first for smooth densities from
\[
\frac1{t-(s\pm i0)}
=\operatorname{PV}\frac1{t-s}\pm i\pi\delta(t-s),
\]
and then for a finite-order distribution by writing it locally as derivatives of continuous functions and integrating by parts. Since \(\gamma'\) is nonzero, the zero jump implies \(T=0\) near \(K\).

Hence
\[
\boxed{
W(\varphi)=0
\quad\text{for every smooth test compactly supported in an open arc}.
}
\tag{9}
\]

This conclusion is local. It does not infer any seam trace or seam-supported distribution from a degenerating mass chart. The local transpose identification and exact flux factorization in the Green note then give
\[
-2\pi\partial_z\mathsf H_{\Gamma_M}q+\mathcal E_dq=0
\quad\text{on every open arc}.
\tag{10}
\]
All multipliers used in that local identification, including \(\rho\), are analytic and nonzero on the compact arc.

## Continue \(g\) before moving \(q\)

Put \(g=\mathsf H_{\Gamma_M}q\). The initial \(q\in L^p\), \(1<p<2\), and fixed-contour Cauchy boundedness place \(g\) in the same \(L^p\) space. Equation (10) gives
\[
g'_j(z)=\frac1{2\pi}(\mathcal E_dq)_j(z)
\tag{11}
\]
on arc \(j\).

The right side extends holomorphically through the whole cell deformation region. Indeed, every source convolution is analytic on the fixed source tube, \(q,dq\in L^1\), and on this arc \(d_j(z)=z-x_j\) is affine. Choose a simply connected region containing the original arc, its straight real interval, and the seam-preserving deformation between them, inside that source tube. This is the same geometric deformation used for the exact coarse density.

Integrating (11) gives a holomorphic function \(G_j\) on that region whose restriction to the original arc equals \(g\). The integration constant is fixed on any compact subarc. Its derivative is bounded up to both endpoints, so \(G_j\) has finite endpoint values. Different neighboring \(G_j\)'s may have different endpoint values.

The zero flux mean and the Cauchy identity give
\[
q=-\mathsf H_{\Gamma_M}g.
\tag{12}
\]

Now deform the Cauchy integral of the piecewise-holomorphic functions \(G_j\), not an arbitrary \(H^1\) representative of \(q\). Its two Cauchy boundary functions have average \(\mathsf H_{\Gamma_M}g\) and differ by the usual residue multiple of \(G_j\). Subtracting the appropriate \(G_j\) on either side constructs the analytic continuation of the average across the open arc. During the deformation the Cauchy transform changes by exactly that residue term whenever the evaluation point crosses the swept arc. Thus the continued average is the principal-value Cauchy average on the new arc.

At the final real circle, define
\[
g_{\mathbb R}(x)=G_j(x),\qquad z_j<x<z_{j+1}.
\]
The transferred flux is therefore
\[
\boxed{q_{\mathbb R}=-\mathsf H_{\mathbb R}g_{\mathbb R}.}
\tag{13}
\]

There is no unproved \(H^1\) contour-transfer claim in (13). The deformed density in the Cauchy integral was piecewise holomorphic with bounded endpoint values. Its Cauchy transform has at most logarithmic endpoint growth. The analytic continuation of \(q\) consequently has the same logarithmic bound, so its endpoint indentation integrals tend to zero. This then permits deformation of the analytic source integrals of \(q\) and \(dq\) as well; the affine factor \(d_j\) is carried on its own arc. The complete source series converges normally on the deformation tube.

## The real logarithm and regular remainder

Let
\[
\Delta_j=g_{\mathbb R}(z_j+)-g_{\mathbb R}(z_j-),
\qquad
B_j(x)=\{x-z_j\}-\frac12.
\tag{14}
\]

The periodic sawtooth \(B_j\) has jump \(-1\) at \(z_j\) and slope \(1\) elsewhere. Hence
\[
g_{\rm reg}=g_{\mathbb R}+\sum_j\Delta_jB_j
\tag{15}
\]
is continuous and piecewise analytic with bounded derivative. It belongs to \(H^1(\mathbb R/\mathbb Z)\). A periodic piecewise constant function with all the jumps of \(g_{\mathbb R}\) need not exist, because the sum of those jumps need not vanish; the sawtooth correction in (15) handles the nonzero-sum case.

For the convention \(\mathsf H e_m=-i\operatorname{sgn}(m)e_m\),
\[
L_j(x)=\log|2\sin\pi(x-z_j)|,
\qquad
\mathsf HL_j=\pi B_j,
\qquad
\mathsf HB_j=-L_j/\pi.
\tag{16}
\]

Equations (13)–(16) give the explicit decomposition
\[
\boxed{
q_{\mathbb R}(x)
=-\sum_j\frac{\Delta_j}{\pi}L_j(x)+r(x),
\qquad
r=-\mathsf H g_{\rm reg}\in H^1(\mathbb R/\mathbb Z).
}
\tag{17}
\]

This proves the claimed logarithmic regularity before the Green identity is applied. The two-sided finite parts exist because the regular remainder is continuous. Under a contour deformation, a logarithm's branch-dependent additive constant is the same for \(q\) and the corresponding multiple of \(\rho\); it cancels in \(q-u_j\rho\). Their finite-part difference is therefore preserved when that cancellation is made before continuing through the endpoint.

The two potential gaps in the short proof are thus resolved by specifying the mixed test topology in (2)–(4), using the distributional jump in (8), and deforming the analytically continued \(g\) before invoking real-circle \(H^1\) regularity. No assertion about the selected compact detour or a stage-uniform inverse follows from this addendum.
