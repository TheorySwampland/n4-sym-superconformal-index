# Caloron determinant and orientation weight

## Result

The full one-loop nonzero-mode determinant, combined with the orientation saturation already computed in [caloron-orientation.md](caloron-orientation.md), has an explicit rank-dependent size factor. Put $x=\pi\rho/\beta$. For these two factors, normalized separately to their zero-temperature expressions at the same size,

\[
\boxed{
Z_{\rm nz}(x)\,R_\nu(x)
=\frac{\exp\{4[B_a(x)-B_p(x)]\}}{(1+2x^2)^4}
\exp[-N F(x)],
\qquad
F(x)=4x^2-2\log(1+2x^2).
}
\tag{1}
\]

Here $B_p,B_a$ are the rank-independent scalar-determinant functions defined in the primary source below. The spectator fermionic and bosonic orientation Jacobian ratios are one in the same ADHM coordinates, as proved in [caloron-gram.md](caloron-gram.md). Thus they do not restore a rank-leading quadratic term in (1).

The rank-leading quadratic terms cancel, while

\[
F(x)>0\quad(x>0),\qquad
F(x)=4x^4+O(x^6).
\tag{2}
\]

This is a concrete one-loop, weak-coupling size-weight result. It does not evaluate the full cubic insertion, the moduli integral, or its prescribed complex continuation. The zero-temperature vacuum instanton partition function itself vanishes because its core fermion modes are unlifted; equation (1) compares the indicated nonzero-mode and orientation factors, not a ratio to that vanishing partition function.

## Nonzero-mode determinant

In a self-dual gauge background, the nonzero gauge-plus-ghost determinant reduces to one inverse adjoint scalar determinant. The six real scalars supply three further inverse determinants. Four adjoint Weyl species supply four scalar determinants with their antiperiodic boundary condition, after their kinetic zero modes have been excluded. Consequently the ordinary thermal $\mathcal N=4$ nonzero-mode factor is

\[
Z_{\rm nz}=
\left[
\frac{\det_a(-D_{\rm adj}^2)}{\det_p(-D_{\rm adj}^2)}
\right]^4,
\tag{3}
\]

with free-background and zero-temperature normalization understood consistently. This spectral reduction does not cancel the distinct thermal boundary conditions.

[Korthals Altes–Sastre, arXiv:1406.6911v2, equations (34)–(36)](https://arxiv.org/pdf/1406.6911) gives the normalized scalar log determinants for an $SU(2)$ doublet and triplet:

\[
\begin{aligned}
\Delta\log\det_{1/2,\eta}&=A(x)+\frac\eta3x^2,\\
\Delta\log\det_{1,\eta}&=4A(x)+B_\eta(x)+\frac{4\eta}{3}x^2,
\end{aligned}
\qquad
\eta_p=1,\quad\eta_a=-\frac12.
\tag{4}
\]

The source's $\delta_x$ notation includes integration from zero to $x$, as specified by its equation (10); (4) is not an unintegrated derivative. Its variable is the size variable $x$, not the gauge-theory 't Hooft coupling.

Under the embedded $SU(2)$,

\[
\operatorname{adj}SU(N)
=\mathbf3\oplus2(N-2)\,\mathbf2
\oplus(N-2)^2\,\mathbf1.
\tag{5}
\]

The singlets cancel against their free-background normalization. Subtracting periodic from antiperiodic expressions in (4), and applying (3), gives exactly

\[
\boxed{
\log Z_{\rm nz}(x)
=4[B_a(x)-B_p(x)]-4Nx^2.
}
\tag{6}
\]

All $A(x)$ terms cancel. The remaining $B$ dependence comes from the single triplet and is independent of rank. Equation (6), rather than a Debye-mass-only estimate, is the determinant input in (1). No small-$x$ fit for either $B$ function is needed for the rank-dependent conclusion.

## Orientation combination

The exact embedding-mode action has coefficient

\[
a_\nu(x)=a_\nu(0)(1+2x^2).
\]

There are $8(N-2)$ Grassmann embedding coordinates. Their vacuum saturation selects the power $a_\nu^{2N-4}$, hence

\[
R_\nu(x)=(1+2x^2)^{2N-4}.
\tag{7}
\]

Combining (6) and (7) gives (1). The separate spectator Gram calculation includes the gauge projection of bosonic orientation variations and the antiperiodic fermion norm, so neither spectator Jacobian adds a thermal factor to (7). Core mode normalizations and other rank-independent factors are separate from this cancellation.

For real size,

\[
F'(x)=\frac{16x^3}{1+2x^2},\qquad F(0)=0,
\]

which proves (2) and the suppression $e^{-NF(x)}\leq1$. The formal width selected by this rank-dependent factor near zero is $x\sim N^{-1/4}$. This is a statement about the displayed weight, not a theorem locating the saddle or dominant size of the complete correlator integral; insertion profiles and the remaining measure must be included first.

An insertion that absorbs embedding coordinates reduces the selected power of $a_\nu$. For fixed-degree insertions such as the cubic pair, this changes (7) by a bounded number of powers of $1+2x^2$, rather than its coefficient proportional to $N$. It does not determine the insertion overlap or prevent cancellations between Wick terms.

## Remaining scope

The result uses a one-loop expansion around the real Harrington–Shepard caloron at fixed rank and weak coupling. No remainder estimate transfers it to $\lambda_N=\sqrt N$. The scalar-action core lifting, core Jacobians, all four cubic Wick/profile terms, thermal partition normalization, and the full moduli contour still have to be combined in one convention before evaluating the physical correction.

In particular, $F(x)\geq0$ is a real-size inequality. Continuing the external insertion can require a deformation of collective-coordinate contours, as described in [caloron-insertion.md](caloron-insertion.md); it does not supply an absolute bound on that continued integral. Equation (1) is therefore a useful dynamical mechanism in the weak-coupling measure, not a proof of the bounce proposition.

Already $F(x)=4x^4+O(x^6)$ changes the sign of its real part under a sufficiently large complex rotation of $x$. The prescribed continuation can therefore require a saddle and contour calculation in regions where the real-size suppression argument no longer applies. This is a specific remaining calculation, not evidence of endpoint growth by itself; the weak-'t Hooft expansion still has no controlled remainder along the fixed sequence.
