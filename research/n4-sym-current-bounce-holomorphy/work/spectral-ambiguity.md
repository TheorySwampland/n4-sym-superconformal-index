# Spectral ambiguity beyond the coupling expansion

The constructions below are positive thermal spectral models, not correlators constructed in planar N=4 SYM. They prove a limitation of inference from strip holomorphy, spectral positivity, frequency meromorphy, a fixed leading ultraviolet coefficient, and even a complete strong-coupling asymptotic expansion. They do not decide [the SYM proposition](../input/116-planar-n4-current-bounce-holomorphy.md).

## Construction

Use \(C(z)=\int_{\mathbb R}(d\nu/2\pi)e^{-i\nu z}f(\nu)\). Fix \(A>0\) and introduce even meromorphic functions

\[
f_\infty(\nu)=\frac{A\nu^2}{\cosh(\nu/2)-\cos(\nu/2)},\qquad
B(\nu)=\frac{A\nu^2}{\cosh(\nu/2)-1},\qquad
g(\nu)=f_\infty(\nu)-B(\nu).
\]

The removable values are \(f_\infty(0)=4A\) and \(B(0)=8A\). Both densities are positive on the real axis. The actual current benchmark has \(A=\pi^3/12\), as derived in [the classical calculation](classical-benchmark.md), but the construction works for any fixed positive \(A\).

For finite \(\lambda\geq1\), set

\[
d_\lambda=\lambda^{-3/4},\qquad \eta_\lambda=e^{-\lambda},
\]

\[
f^-_\lambda(\nu)=B(\nu)+\operatorname{sech}(d_\lambda\nu)g(\nu),\qquad
f^+_\lambda(\nu)=B(\nu)+e^{-\eta_\lambda\nu^2}
\operatorname{sech}(d_\lambda\nu)g(\nu).
\]

For real \(\nu\), both multipliers of \(g\) belong to \([0,1]\). Both densities are therefore convex combinations of \(B\) and \(f_\infty\), hence nonnegative. They are even and meromorphic in complex frequency, with no real poles, and have the same leading ultraviolet behavior \(2A\nu^2e^{-|\nu|/2}\).

Define ordinary Wightman and commutator densities by

\[
\widetilde W_\lambda(\nu)=e^{\nu/2}f_\lambda(\nu),\qquad
\rho_\lambda(\nu)=2\sinh(\nu/2)f_\lambda(\nu).
\]

Then \(\widetilde W_\lambda(-\nu)=e^{-\nu}\widetilde W_\lambda(\nu)\) and \(\rho_\lambda(\nu)\geq0\) for \(\nu>0\). The Fourier transforms are holomorphic on \(S\) by locally uniform absolute convergence. These are thermal two-point positivity and KMS statements; they do not supply four-dimensional locality, current Ward identities, or the full SYM OPE.

## Background continuation

For \(x>0\),

\[
B(x)=2Ax^2\sum_{n\geq1}n e^{-nx/2}.
\]

Its transform is therefore

\[
C_B(z)=\frac{2A}{\pi}\sum_{n\geq1}n
\left[\frac{1}{(n/2+iz)^3}+\frac{1}{(n/2-iz)^3}\right].
\]

The series converges normally away from \(z=\pm in/2\), since its tail is bounded on compact sets by a constant times \(\sum n^{-2}\). All poles lie on the imaginary axis, so \(C_B\) is holomorphic on every prescribed \(\Omega_\epsilon\).

## Displaced singularity

The positive-frequency expansion is

\[
g(x)=4Ax^2e^{-x}\bigl(\cos(x/2)-1\bigr)+O(x^2e^{-3x/2}).
\]

At each fixed \(d>0\), using \(\operatorname{sech}(dx)=2e^{-dx}+O(e^{-3dx})\),

\[
\operatorname{sech}(dx)g(x)
=8Ax^2e^{-(1+d)x}\bigl(\cos(x/2)-1\bigr)+r_d(x),
\]

\[
r_d(x)=O_d\!\left(x^2e^{-(1+d+\delta_d)x}\right),\qquad
\delta_d=\min\{1/2,2d\}>0.
\]

The remainder is bounded at finite frequency, so its even Fourier transform is holomorphic for \(|\operatorname{Im}z|<1+d+\delta_d\). The cosine term transforms into rational functions with third-order poles at \(z=\pm1/2\pm i(1+d)\). The nonoscillating term has poles only at \(\pm i(1+d)\), outside the corridor. Hence

\[
z_\lambda=\frac12+i(1+d_\lambda),\qquad
C^-_\lambda(z)=\frac{4iA}{\pi}(z-z_\lambda)^{-3}
+\text{a holomorphic function near }z_\lambda.
\]

No other term cancels this pole. The old point \(z_b=1/2+i\) is regular at every finite coupling. But for every allowed \(\epsilon>0\), \(z_\lambda\in\Omega_\epsilon\) once \(d_\lambda<\epsilon\). The displayed continuation connects to \(S\) through the prescribed corridor, so uniqueness excludes a holomorphic extension on that \(\Omega_\epsilon\). This model satisfies the logical negation of the common-neighborhood statement.

The coefficient \(4iA/\pi\) differs from the classical coefficient \(2iA/\pi\). This is consistent: \(\delta_d\to0\), and additional singularities from the expansion of \(\operatorname{sech}\) approach the same point. A Laurent coefficient at a moving isolated pole need not commute with this limit.

## Common continuation

At fixed finite coupling, the correction \(f^+_\lambda-B\) has Gaussian decay on the real axis. Its Fourier transform is entire, since arbitrary time derivatives remain integrable uniformly on compact subsets of complex time. Thus

\[
C^+_\lambda(z)=C_B(z)+E_\lambda(z),\qquad
E_\lambda\in\operatorname{Hol}(\mathbb C).
\]

The poles of \(C_B\) lie outside \(\Omega_{1/8}\). This family has the desired common continuation with \(\epsilon=1/8\) and \(\lambda_0=1\). Bounds on \(E_\lambda\) may diverge as \(\lambda\to\infty\), as the question permits.

## Equality to all perturbative orders

Choose \(h<1/2\). Since \(1-e^{-\eta x^2}\leq\eta x^2\) for real \(x\) and \(0<\operatorname{sech}(dx)\leq1\), every nonnegative integer \(k\) satisfies

\[
\sup_{|\operatorname{Im}z|\leq h}
\left|\partial_z^k(C^-_\lambda-C^+_\lambda)(z)\right|
\leq\frac{e^{-\lambda}}\pi\int_0^\infty
x^{k+2}|g(x)|e^{hx}\,dx
=O_{k,h}(e^{-\lambda}).
\]

The integral is finite because \(g\) is bounded near zero and \(g(x)=O(x^2e^{-x})\) at infinity. Thus the difference is smaller than every inverse power of coupling on the physical strip, including every time derivative. Both families converge locally uniformly to \(C_\infty\) there by dominated convergence.

Write

\[
\operatorname{sech}y=\sum_{n=0}^{N}c_n y^{2n}
+O_N(y^{2N+2}),\qquad y\geq0.
\]

The remainder bound holds on the whole positive real axis: every real derivative of \(\operatorname{sech}\) is bounded, so Taylor's integral remainder applies. Multiplication by \(g(x)\) gives integrable moments of every order. Since \(d_\lambda^2=\lambda^{-3/2}\), both transforms have the same complete strong-coupling asymptotic expansion,

\[
C^\pm_\lambda(z)\sim C_\infty(z)
+\sum_{n\geq1}c_n\lambda^{-3n/2}
\int_{\mathbb R}\frac{d\nu}{2\pi}
\nu^{2n}e^{-i\nu z}g(\nu),
\]

locally uniformly on \(S\), with remainder \(O_N(\lambda^{-3(N+1)/2})\) after order \(N\). The series need not converge. Its coefficients, and therefore their unique continuations wherever available, are identical for the two exact families.

This is not an assertion that the SYM expansion equals this model expansion. It shows that complete perturbative data without a uniqueness condition for the nonperturbative completion need not determine the answer.

## Scope of the obstruction

At fixed finite coupling, both models also have the same formal algebraic large-frequency expansion of \(e^{x/2}f_\lambda(x)\): the leading term is \(2Ax^2\), and all remaining terms are exponentially small. Actual finite-coupling SYM can have algebraic thermal corrections. A proof for SYM must analytically control the full relevant OPE background, as discussed in [the finite-coupling evidence](finite-coupling-evidence.md).

The Gaussian construction improves on a compact frequency cutoff by retaining even complex-frequency meromorphy. It does not impose zero-free meromorphy, a specified entire-function growth order, the thermal product formula, or local-CFT realizability. The Gaussian factor specifically changes complex-frequency growth. Those stronger properties require additional physical input and separate analysis.

The proved result is the insufficiency of the listed analytic data, not a counterexample to the exact theory. It explains why commuting a coupling expansion with analytic continuation is unjustified even after positivity and frequency meromorphy have been imposed.
