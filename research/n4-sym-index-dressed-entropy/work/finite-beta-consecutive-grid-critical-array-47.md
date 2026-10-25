# Exact critical array from the consecutive grids

Date: 2026-10-25. The consecutive-grid pure-band construction has a nonsingular complete complex period map for every sufficiently large stage. The bare finite-element coercivity margin survives both the imaginary interface motion and every physical analytic source mode. This removes the finite determinant hypothesis from the pure-band particle construction.

Consequently exact trace-zero critical arrays exist at every sufficiently large integer rank. A slow stage diagonal gives the triangular empirical law and the complete critical-action limit. This is a critical-configuration theorem; original-cycle incidence and cancellation of complementary periods remain separate questions. The new deductions await independent review.

## Complete period nondegeneracy

Use the consecutive real grids

\[
a_p=\frac pM\quad(1\le p<M),
\qquad b_p=\frac p{M-1}\quad(1\le p<M-1),
\tag{1}
\]

with positive charges at the \(a_p\) and negative charges at the \(b_p\). There are \(J=2M-3\) true logarithmic seams. The wrapped point is regular; its two outer pieces form one cyclic band. The [construction theorem](finite-beta-consecutive-grid-positive-construction-47.md) supplies the positive complete contour at the physical regulator, with shortest band width comparable to \(M^{-2}\), mass one, trace zero, and its full source coefficients.

On endpoint vectors modulo common translation, let \(X\) be the finite-element strain norm on the real cyclic seam grid. The [bare circular inverse](finite-beta-pure-circular-period-inverse-47.md) proves

\[
\operatorname{Re}\langle U,B_M^{\rm bare}U\rangle_X
\ge c_*X(U)^2,
\qquad
c_*=1-\frac{1+\sqrt{1+\pi^2/6}}\pi>0.164.
\tag{2}
\]

This bound follows from the exact two-sawtooth representation. It assumes neither a positive signed charge metric nor a real spectrum.

The [complete period-response estimate](finite-beta-consecutive-grid-period-response-47.md) uses the actual moved interfaces and the complete source. For the translation-normalized complex period operator \(B_{M,\delta}^{\rm per}\), it proves

\[
\|B_{M,\delta}^{\rm per}-B_M^{\rm bare}\|_{X\to X}
\le0.016+o_M(1),
\tag{3}
\]

uniformly over the physical regulator interval. The geometry contribution tends to zero; the stated numerical bound controls the leading full-source derivative. The exact low-frequency gap at the real ideal interfaces improves the baseline source error, but is not incorrectly applied to arbitrary endpoint derivatives.

For all sufficiently large \(M\), equations (2)–(3) give, for example,

\[
\boxed{
\operatorname{Re}\langle U,B_{M,\delta}^{\rm per}U\rangle_X
\ge0.14X(U)^2,
\qquad
X((B_{M,\delta}^{\rm per})^{-1}V)\le\frac1{0.14}X(V).
}
\tag{4}
\]

The actual native seam matrix is related by the exact factorization in [the period-kernel theorem](finite-beta-pure-contour-period-kernel-46.md):

\[
B_{\rm per}=(I+D)^{-1}B_{\rm eff}=-Q^{-1}D\Psi,
\qquad
\Psi=(m_1,\ldots,m_{J-1},\mu),
\quad \mu=\int d\rho\,dz.
\tag{5}
\]

Both \(I+D\) and \(Q\) are invertible. Common translation changes only \(\mu\), with derivative one. Thus (4) proves nonsingularity of the full \(J\times J\) Jacobian \(D\Psi\), and hence of \(B_{\rm eff}\). In particular the complete native trace-zero weak kernel is trivial. Physical \(\delta=0\) still contains its analytic source throughout this argument.

## Every integer particle rank

Fix one such stage \(M\), and set \(\delta_N=\beta/N^2\), \(\beta=\pi/\sqrt{15}\). Apply the [global-phase quantile construction](finite-beta-pure-band-quantile-residual-46.md) to its positive contour. A largest-gap choice of one common mass-grid phase keeps every quantile a fixed number of label units away from every seam, at every integer rank. Band counts differ from their expected masses by at most one. Common translation centers the trace without changing a pair force or divisor.

For the resulting array \(r_N^0\), retain the actual adjacent folded gaps \(g_i\) and define

\[
X_N(u)=\left\|\frac{u_{i+1}-u_i}{g_i}\right\|_{\ell^2},
\qquad
Y_N(f)=\|Ng_i f_i\|_{\ell^2}.
\tag{6}
\]

The complete residual satisfies

\[
Y_N(F_N(r_N^0))\le\frac{C_M}{1+\log N}.
\tag{7}
\]

This estimate includes every logarithmic tip and every band of width \(O(M^{-2})\). It permits order-one force at the first few microscopic labels; their actual gap weights supply the decay in (7).

The [actual particle inverse](finite-beta-pure-band-particle-inverse-46.md) applies because (5) has now established its native weak-injectivity hypothesis. Its scalar bulk estimate and slow logarithmic seam estimate give

\[
X_N(J_N^{-1}f)\le C_MY_N(f)
\tag{8}
\]

on trace-zero displacements and zero-sum forces, for every \(N\ge N_M\). The complete nonlinear force has the rank-uniform quadratic estimate
\(Y_N(Q_N(u))\le C_MX_N(u)^2\), with its polarized version. Pair antisymmetry preserves zero total force. Therefore the Newton map is a contraction for all sufficiently large integer ranks.

There are exact trace-zero arrays \(r_N^*=r_N^0+u_N\) such that

\[
\boxed{
F_N(r_N^*)=0,
\qquad
X_N(u_N)\le\frac{C_M}{1+\log N},
\qquad
\|u_N\|_\infty
\le\frac{C_M}{\sqrt N(1+\log N)}.
}
\tag{9}
\]

No parity or divisibility subsequence is used. The strain ball preserves all pair divisors and the complete source tube. Its Jacobian stays invertible, so these are nondegenerate critical configurations on the trace fiber. A separate finite-window junction solve is not needed for this conclusion.

## Stage diagonal and complete action

All sufficiently large stages satisfy (4). Choose their particle thresholds successively and increase \(M=M(N)\) only after the fixed-stage force, measure, and action errors have become sufficiently small. This gives \(M(N)\to\infty\) at every integer rank and

\[
\boxed{
\frac1N\sum_{i=1}^N\delta_{r_{N,i}^*}
\rightharpoonup
(1-|r|)\mathbf1_{[-1,1]}(r)\,dr.
}
\tag{10}
\]

The action input is verified for the consecutive grids in the construction theorem: bounded colored weak \(L^2\) convergence, compact logarithmic and ordered contact kernels, and normally convergent complete source sums. The [complete action-limit theorem](finite-beta-positive-band-action-limit-46.md) therefore gives the raw quantile action and its stability under (9). On its explicitly continued contact sheet,

\[
\boxed{
\mathcal A_{N,\delta_N}(r_N^*)
\longrightarrow
S_0=\frac{\pi\sqrt{15}}{10}+\frac{7\pi i}{10}.
}
\tag{11}
\]

Here \(\mathcal A\) is the normalized complete logarithm defined in that theorem. The physical Cartan and scalar factors are retained. Adding the Weyl and trace-volume normalization changes its value only by \(O(N\log N)/N^2\). In particular the limiting real action is \(\pi\sqrt{15}/10\), independently of the continued logarithmic sheet.

The conclusion establishes exact critical configurations, their limiting distribution, and their complete action. It does not show that the original gauge cycle has a nonzero invariant intersection with their ascending cycles, nor that a local critical period survives cancellation against the actual complementary chain. Those global signed-integral obligations remain unresolved.
