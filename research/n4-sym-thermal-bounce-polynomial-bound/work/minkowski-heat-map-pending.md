# Pending Minkowski heat-map calculation

Work stopped at Owner's request after completion of [compact-conformal-heat-map.md](compact-conformal-heat-map.md). This note preserves the unfinished Minkowski calculation; it is not a theorem establishing the full heat-map inequality.

## Coherent-state test

In the four-dimensional free scalar Fock representation, put $T=e^{-bp}$ on the one-particle Hilbert space, so that $e^{-bH}=\Gamma(T)$. For a normalized coherent vector $W(h)\Omega$,

\[
\Gamma(T)W(h)\Omega
=e^{-(\|h\|^2-\|Th\|^2)/2}W(Th)\Omega.
\]

Let $E_B$ be real orthogonal projection onto the ball standard subspace, $\gamma=(q-1)/q$, and $f_\gamma$ the modular covariance margin from [free-local-renyi-upper.md](free-local-renyi-upper.md). The coherent displacement formula suggests the exact test exponent

\[
-\|h\|^2+\|Th\|^2
+2\|f_\gamma^{-1/2}E_B iTh\|^2
\]

for the logarithm of the local weighted $L^q$ norm of the unnormalized heat-damped coherent-vector functional. Scaling $h$ shows that a finite full range norm requires this quadratic form to be nonpositive. In quadratic-form language this is equivalent to

\[
\left\|2f_\gamma^{-1/2}E_B n_{2b}(p)E_B
f_\gamma^{-1/2}\right\|\leq1,
\qquad
n_{2b}(p)=\frac1{e^{2bp}-1}.
\]

This is the weighted thermal noise operator already controlled in the free local Rényi calculation. It is a coherent-input necessary condition, not a proof for arbitrary superpositions or all global vectors. The positive classical mixture extension, if used, also does not cover arbitrary Fock states. Constants, domain closure and matching to the full type-III range norm remain to be written carefully before treating this as a standalone result.

## Other unfinished lead

A preliminary factorization calculation considered the polar decomposition of

\[
M=\Delta_B^{-a}e^{-bP}.
\]

Its positive polar factor is a compact conformal heat operator for an effective radius depending on $a,b,R$. One would need weighted Schatten interpolation involving the ball and its commutant to transfer the completed compact-heat theorem to Minkowski heat. This transfer is not established. In particular, estimates on one modular-vector norm or on coherent inputs must not be promoted to the required full range norm.

A descendant also reported a possible positive theorem on the commuting time-zero field subalgebra using Hilbert-valued Nelson hypercontractivity. That calculation was interrupted before persistence or final verification. It does not establish the noncommutative full-ball inequality and remains pending.
