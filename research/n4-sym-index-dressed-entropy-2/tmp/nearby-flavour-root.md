# Physical-flavour divisor interface

Date: 2026-10-28. Fifteenth analytic batch. This note records an inherited input and a simple proximity corollary. It is not a new pole-anchor or standard-determinant theorem.

## Inherited normalization

The [thirteenth-batch common-regulator theorem](../work/soft-regulator-pressure.md), equations (21)–(24), already proves that every actual nontrivial standard eigenvalue is an elliptic function of the physical flavour on the original compact torus, with zero degree at most \(4N\). Its exact pole residues and pole spacing give the normalized bound

\[
|\Lambda_\chi(\alpha)|
\ge e^{-CN\log(N+e)}
\prod_{z\in Z_\chi}
\min\{1,\operatorname{dist}_{E_\tau}(\alpha,z)\}.
\tag{1}
\]

The full proof, including all coincident pole terms and the original-torus Green normalization, is in [the existing selection companion](soft-regulator-selection.md). It is not rerun here. In particular, if \(d_\chi(\alpha)\) is the distance to the nearest actual flavour zero, capped at one, then

\[
\log^+\frac1{|\Lambda_\chi(\alpha)|}
\le CN\log(N+e)+4N\log\frac1{d_\chi(\alpha)}.
\tag{2}
\]

## Proximity corollary and its scope

For any phase and any retained set of at most \(T=144Q\) characters, a soft inverse sum at least \(\epsilon N^2\) would force, by (2), one actual spectral zero within

\[
\operatorname{dist}(\alpha,\alpha_c)
\le \exp[-\epsilon N/(4T)+C\log(N+e)]
\le e^{-\epsilon N/(8T)}
\tag{3}
\]

for sufficiently large \(N\). At either rational supporting centre, the inherited torsion clearance from \([j]^{-1}H\), for each fixed \(j\le4\), is at least \(c/(jNT)\). Thus such an exponentially nearby zero would be a regular flavour.

The current final regulator is instead

\[
\widetilde\alpha_N=\alpha_0+1/Q+t_N.
\]

Its complete standard determinants already have a subquadratic inverse bound. Hence the quadratic-dangerous premise of (3) cannot supply a nonvacuous new statement about that selected regulator. It must not be used to claim that the standard inverse-determinant problem is still open.

The genuinely new selected-flavour continuation uses the exact quartic spectral factorization and a direct scalar Rouché argument in [selected-theta-continuation.md](selected-theta-continuation.md). It works with the actual small soft values at \(\widetilde\alpha_N\), locates no flavour zero first, and changes neither the common phase nor the already completed standard estimate.
