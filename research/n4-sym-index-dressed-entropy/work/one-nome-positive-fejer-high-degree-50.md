# Degree-48 positive-density test at radius nine tenths

Date: 2026-10-27. The requested single higher-degree search at the actual complete profile and $r=0.9$ found no positive-action Fejér candidate. Its best computed action was

$$
\boxed{\mathscr E_{c(0.9)}(\rho_{\rm candidate})\approx-0.543053263567.}
$$

This is an approximate lower test, not a global upper bound or a certified obstruction. The previous degree-24 best value was approximately $-0.552025870022$. The modest improvement does not distinguish a loose covariance relaxation from a density branch that this search did not find.

The [new code](one-nome-positive-fejer-high-degree-50.py) and [recorded candidate](one-nome-positive-fejer-high-degree-50.json) preserve the earlier degree-24 files unchanged. One numerical thread handled one radius, one degree, and six fixed starts. No covariance SDP, particle-rank scan, or broader grid was run. The worker exited successfully.

## Candidate class and actual source

The calculation uses degree $48$ positive Fejér mixtures on the same $96$ full-circle angles as the [degree-24 search](one-nome-positive-fejer-obstruction-search-50.md). Both the cosine and sine first-moment constraints are imposed. Thus the optimization permits complex moments and asymmetric positive densities.

The phase is the actual boundary-profile value,

$$
\psi_{47}(0.9)=0.05163733830950318\ldots,
\qquad y=0.48897846576946197\ldots.
$$

The circle height was not varied. The objective includes the scalar, linear, complete quadratic-kernel representation, and Haar term. Physical-factor computational cutoffs remain $p^n$ through $150$, $q^n$ through $3$, and both chiral families with $a\le150$, $b\le3$; the scalar source sum runs through $m=100$. The analytic physical-source remainder formula in the earlier note applies with $h_D=\sum_{k=2}^{48}1/k$.

The six starts were the uniform density, the previous degree-24 mixture weights, a positive sampling and smoothing of the degree-24 density, one antipodal mixture, and two rotated threefold mixtures. The last three include asymmetric starts. Every solve reported successful termination and converged to an action within about $10^{-10}$ of the displayed best value. The selected candidate had nonnegative reported weights, first-moment and normalization residual below $8.7\times10^{-14}$, and largest imaginary moment about $2.6\times10^{-6}$.

## Remaining scope

Neither the floating weights nor the coefficient arithmetic were converted into an outward certificate. No positive candidate appeared to trigger construction of an exact feasible measure with certified positive full-source action.

Agreement among six starts does not establish global optimality. The test does not bound all degree-48 mixtures, arbitrary centered measures, or the whole physical center cycle. The degree-24 and degree-48 kernels also define different finite candidate classes, so their comparison is not a proof of monotone convergence with degree.

The completed finding is limited: allowing these additional Fourier modes at the actual $r=0.9$ profile did not reveal a positive centered-shape obstruction. The covariance upper bound and the negative density tests remain separated by an unresolved gap.
