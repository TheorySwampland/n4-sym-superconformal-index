# Detouring the cell parameter on the exact coarse contour

Date: 2026-10-25. A compact detour of the microscopic cell coupling can replace the geometric coarse-contour detour in the matching construction. The coarse contour, mass law, color probabilities, and exact pointwise averaged equilibrium remain the original ones. The price is an explicit optical force with zero conditional cell average. Its maximum is controlled by the detour size, while its contribution to the scalar coarse weak-Jacobian vanishes.

This supplies a way to use the [exact-contour weak injectivity theorem](finite-beta-coarse-weak-green-injectivity-39.md) in the [fixed-stage compactness argument](finite-beta-variable-cell-compactness-39.md), provided the selected detoured cell path satisfies the full frozen Bloch condition. No claim is made that an arbitrarily small detour can avoid the full union of nonzero-Bloch spectral zeros. Avoiding the finite ordinary-cell discriminant is easier and is already available. The new construction deduction awaits separate independent review.

## Exact coarse geometry and detoured cell

Fix a stage \(M\ge8\) and the original regulator \(\delta_N\). Keep the exact inverse-cumulative coarse contour \(\Phi_{M,N}\), with tangent \(a(t)\), conditional color coefficient \(c_{p,s}=x_p-\epsilon_{p,s}\), and physical matching coupling

\[
\lambda(t)=a(t)\mathfrak a(t),
\qquad \sum_{s=0}^{l-1}c_{p,s}=0,
\qquad l=4M.
\tag{1}
\]

Here \(2\pi i\mathfrak a\) is the exact difference coefficient of the smooth force between the two lifts, including the Gaussian and complete modular source. The tangent obeys \(a=1/\rho\). The conditional averaged force of this unchanged coarse law is exactly zero.

Choose a smooth coupling path

\[
\widetilde\lambda_p(t)=\lambda(t)+\Delta_p(t),
\qquad
\operatorname{supp}\Delta_p\Subset(0,1),
\qquad
\Delta_p(1-t)=\Delta_p(t).
\tag{2}
\]

The compact support may be fixed at each stage. The reflected path is retraced, so a selected cell branch returns to the same uniform endpoint polygon. Solve the ordinary cell equation along this new path:

\[
\frac{2\pi}{l}\sum_{r\ne s}
\cot\frac{\pi(q_{p,s}-q_{p,r})}{l}
+2\pi i\widetilde\lambda_p(t)c_{p,s}=0,
\qquad \sum_s q_{p,s}=0.
\tag{3}
\]

For the finite ordinary-cell exceptional set, such arbitrarily small detours exist by planar path avoidance and the established algebraic continuation. A further nonzero-Bloch condition remains an explicit hypothesis on the resulting branch.

Use exactly the previous particle placement, replacing its cell coordinates by (3):

\[
R_{c,s}=\Phi_{M,N}(u_c)+\frac{a(t_c)}Nq_{p,s}(t_c).
\tag{4}
\]

Keep the integer remainder pattern, endpoint joins, scalar seam correction, and common trace centering. Since (2) vanishes in fixed endpoint neighborhoods, their local limiting models are unchanged. At each fixed stage, all new interior branch constants are finite before the rank threshold is chosen.

## Exact optical mismatch

The local repeated-cell cotangent force from (3) is

\[
-\frac{2\pi i\widetilde\lambda_p(t_c)}{a(t_c)}c_{p,s}.
\]

The actual smooth optical force is still
\(2\pi i\mathfrak a(t_c)c_{p,s}=2\pi i\lambda(t_c)c_{p,s}/a(t_c)\).
Thus the only new persistent force is

\[
\boxed{
b_{p,s}(t)
=-\frac{2\pi i\Delta_p(t)}{a(t)}c_{p,s},
\qquad
\frac1l\sum_s b_{p,s}(t)=0.
}
\tag{5}
\]

The sign and factor follow directly from the [bulk matching identity](finite-beta-coarse-cell-bulk-matching-35.md), equations (18)–(19). No change has been made to the physical coupling, source, or regulator in the particle force itself.

On the compact detour support define

\[
\varepsilon_M
=2\pi\max_{p,t}\left|\frac{\Delta_p(t)}{a(t)}\right|.
\tag{6}
\]

Since \(|c_{p,s}|\le1\), its maximum force is at most \(\varepsilon_M\). The tangent is bounded away from zero on this compact set, so \(\varepsilon_M\) can be made arbitrarily small whenever the required cell-path avoidance can be achieved with arbitrarily small \(\Delta_p\).

The existing near/far matching estimates apply to the new smooth bounded cell family, with changed fixed-stage constants. They give \(f_{N,i}=b_{p,s}(t_c)+o_M(1)\) in the compact bulk. Outside the detour support the former estimates apply directly. The endpoint joining windows eventually lie in the unchanged neighborhoods. Remote microscopic offsets alter their smooth far contributions by \(o_M(1)\); the endpoint local force limits and seam inverse are therefore unchanged.

After the same partial exact seam solve,

\[
\boxed{
f_{N,I}=0,
\qquad
\limsup_{N\to\infty}\|f_N\|_\infty
\le \varepsilon_M+\eta_M,
}
\tag{7}
\]

where \(\eta_M\) is the previously adjustable endpoint-matching tolerance. In particular choosing both tolerances to tend to zero preserves the all-integer-rank vanishing maximum-force construction under slow stage growth. The exact coarse geometry also retains the previous divisor clearance and triangular weak limit.

## Frozen Jacobian and coarse weak limit

The position derivative of the explicit coupling term in (3) is zero. Therefore the leading repeated-cell physical Jacobian at the positions (4) is exactly

\[
\boxed{
\frac{N}{a(t)^2}
J^{\rm fr}_{p,\widetilde\lambda_p(t)}(\theta).
}
\tag{8}
\]

This is the stationary coefficient-pencil symbol of the detoured parameter, with the actual exact-contour tangent. The mismatch (5) does not add a leading microscopic Hessian term. The physical source Jacobian remains the same bounded lower-order operator used in the compactness proof.

Assume the symbols in (8) have no nonzero-Bloch zero on every compact bulk patch, with only the ordinary translation zero at the acoustic endpoints. The localization, bounded commutator, and seam-nonconcentration arguments then give the same fixed-stage strong mass-\(L^2\) compactness.

For a fixed folded Laurent test, the local cell-dependent response has zero cell mean even though (5) is nonzero pointwise. One way to see this is the exact finite Fourier identity: the additional term is the test derivative times the bounded force mismatch. Within a complete cell the test derivative varies by \(O_M(N^{-1})\), and (5) has zero mean. Its cell-averaged contribution therefore tends to zero. The remaining moment terms depend only on the empirical coarse measure, which is still the exact law. Equivalently, in the paired local Hessian sum the color-constant optical response has zero sum and the surviving acoustic part is the coarse kernel.

Consequently the scalar weak limit is exactly the operator \(\mathcal L_M\) of the original exact contour. It has no geometric-detour evaluation term and no persistent \(\Delta_p\)-dependent addition. The finite Fourier identity also supplies the required uniform bound on the test response because (7) is bounded at fixed stage. Strong mass convergence then justifies averaging against a possible near-kernel field, while seam nonconcentration removes endpoint collars.

The [weak Green theorem](finite-beta-coarse-weak-green-injectivity-39.md) now eliminates that scalar limit. Thus, under the displayed frozen Bloch hypothesis for the selected detoured cells,

\[
\boxed{
\exists B_M,N_M<\infty:\quad
\left\|\left.J_N\right|_{\sum_i v_i=0}^{-1}\right\|_{2\to2}
\le B_M
\quad(N\ge N_M).
}
\tag{9}
\]

This removes the separate exact-to-geometrically-detoured coarse-domain problem for this construction. It does not bound \(B_M\) uniformly in the stage, prove the specified complementary compression invertible, or turn a finite ordinary-cell discriminant argument into nonzero-Bloch path avoidance. Those remain substantive independent requirements.
