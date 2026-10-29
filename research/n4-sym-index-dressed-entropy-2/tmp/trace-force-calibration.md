# Force calibration did not close the trace estimate

Date: 2026-10-28. Sixteenth analytic batch, starting from `5427491`. Status: the admitted sharp calibration estimate was not obtained. This record closes the attempted mechanism; it is not a new bound for the original trace. The entry, sixteenth coordination, and report's completion requirement were read in full. No parameter scan, unchanged-proof rerun, report edit, or git operation was used.

The named target was a whole remaining proper-trace bound at or below the basic rate $P_0$, preferably a strict gap, by estimating its complete finite-target canonical source mass. The proposed new ingredient was a force calibration of the periodic source, retaining every contact concentration. The exact trace and the completed standard and three-coset estimates were inputs.

The attempt produced no quantitative debit strong enough to control the four positive source modes. Its integrated form retains an unestimated transverse flux and a finite-rank contact defect. Neither a new full supporting-index ceiling nor a signed remainder estimate is claimed.

## Exact finite-rank force error

Use the complete kernels and normalization of [the periodic-source identity](nonstandard-periodic-potential.md):
\[
k_N(z)=\log|\mathcal R_N(z)|,\qquad
w_N(z)=\log|\mathcal W_N(z)|-
\frac{\operatorname{Im}z}{\operatorname{Im}\tau_N}k_N(z),
\]
\[
A_i=\prod_{j\ne i}\mathcal R_N(z_i-z_j),\qquad
\prod_{i=1}^N A_i=1.
\]
For any bounded real test $a_N$ on the elliptic curve,
\[
\boxed{
\sum_{i<j}[a_N(z_i)-a_N(z_j)]k_N(z_i-z_j)
=\sum_{i=1}^N a_N(z_i)\log|A_i|.}
\tag{1}
\]
This identity includes the omitted reference row. On the actual target polydisk $|\kappa_i-1|\le r_N<1/4$, $i<N$,
\[
\log|A_i|=-\log|\kappa_i|=O(r_N),\qquad
\log|A_N|=\sum_{i<N}\log|\kappa_i|=O(Nr_N).
\]
Subtracting $a_N(z_N)$ from the test in (1) removes the reference term and gives the complete bound
\[
\boxed{
\left|\sum_{i<j}(a_N(z_i)-a_N(z_j))k_N(z_i-z_j)\right|
\le C N r_N\|a_N\|_\infty.}
\tag{2}
\]
For bounded tests this is negligible at quadratic speed. It does not justify a limit involving unbounded contact tests or replace a signed trace by its source action.

## Why a pointwise calibration cannot suffice

At an actual scalar contact, write $z=2\alpha_N+t$ in a convenient local lift and set $\gamma_N=\operatorname{Im}\alpha_N/\operatorname{Im}\tau_N=1/(2Q_N)$. The full local source and multiplier give
\[
w_N(2\alpha_N+t)=(2\gamma_N-1)\log|t|+O(1),
\qquad k_N(2\alpha_N+t)=-\log|t|+O(1).
\tag{3}
\]
Suppose one bounded the calibrated pair kernel
\[
w_N(z-z')+[a_N(z)-a_N(z')]k_N(z-z')
\]
uniformly from above by a finite constant. Equation (3) would require
\[
a_N(z+2\alpha_N)-a_N(z)\le2\gamma_N-1<0
\tag{4}
\]
at every scalar-contact translate. For an integrable periodic test, integrating (4) against invariant Haar measure gives $0<0$. Thus this pointwise certificate cannot work. At the limiting eighteenth-root shift, summing (4) around its full eighteen-point orbit gives the same contradiction.

This test does not rule out an integrated calibration of the actual near-fiber current. It explains why the whole orbit and its contact resolution must be retained rather than selecting favorable pair representatives.

## The attempted integrated debit

At the limiting parameters, the exact periodic source has only four positive Fourier modes, together with their conjugates: horizontal frequency $h=1$ and transverse frequency $j=0,1,2,3$. The complete nonpositive Fourier remainder includes the logarithmic contact part. The positivity reduction follows from
\[
|\tan(\pi\alpha_\infty h)|>|h|\log4
\]
as a necessary condition when the source factor is nonzero. Modes with $18\mid h$ have zero source factor; all other $|h|\ge9$ fail, and the remaining integer cases leave only $|h|=1$. No source mode is truncated by this statement.

The unconstrained positive-part bound is about $0.34$. It was not pursued or promoted: an elementary original-gauge modulus ceiling is already smaller, so this would not supply the admitted estimate even if its finite-rank transfer were completed.

The real force constraint would require, for every test frequency $\ell$,
\[
\sum_n\widehat k(n)\widehat\mu(n)
\overline{\widehat\mu(n+\ell)}=0.
\tag{5}
\]
The zero test frequency is automatic by oddness. The attempted estimate needed the nonzero constraints and positivity of the moment matrix to force enough negative source energy to debit the four positive modes. No such quantitative inequality reaching $P_0$ was obtained.

A further integrated test writes $V=G_{\tau_\infty}*\mu$ for the periodic Green potential and $u=k_\infty*\mu$. Horizontal translation commutes with a test depending only on the transverse coordinate. Under the regularity needed to integrate the complete force identity by parts, these tests make the transverse flux
\[
\mathcal F(y)=\int_0^1u(x,y)
\bigl(\partial_y-\operatorname{Re}\tau_\infty\partial_x\bigr)V(x,y)\,dx
\tag{6}
\]
constant. The source energy contains a nonpositive Green-difference term and this flux. Constancy does not bound its value.

The full thirty-six-orbit step calibration was also retained. Its orbit operator is the skew circulant
\[
D=T^2+2T^{-1}-T^{-2}-2T,
\]
and the step multiplier is $A=\operatorname{diag}(0,1,\ldots,35)$. Its quadratic commutator has zero trace on the nontrivial orbit subspace and cannot itself provide a positive debit. Combining it with the nonpositive Coulomb form still leaves the exact wrap-edge flux unestimated. No wrap edge was discarded, and no impossibility theorem for every stronger integrated calibration is inferred from this failure.

## The contact limit remains part of the gap

The limiting scalar shift is $2\alpha_\infty=1/18$ modulo the real period. For a macroscopic mass vector $m_j$ on one complete orbit, the leading quadratic contribution at a common logarithmic scale has form
\[
Q_{18}(m)=\sum_{j=0}^{17}m_j^2-
\sum_{j=0}^{17}m_jm_{j+1}
=\frac12\sum_{j=0}^{17}(m_j-m_{j+1})^2\ge0.
\tag{7}
\]
An unbalanced orbit therefore has a nonpositive divergent contribution in this common-scale boundary model. Formula (7) is the mass-level quadratic coefficient, not a finite-particle pole count: the omitted diagonal contributes an additional term of order $N$ before normalization, which matters at sufficiently small contact scales. A uniform complete orbit has exact zero self and cross kernel after the full multiplication identity $\sum_{j=0}^{17}w_\infty(z+j/18)=0$.

These observations do not control an arbitrary finite-rank, multiscale contact sequence. In particular, the detuning $\alpha_N-\alpha_\infty=O(1/Q_N)$ can be comparable to its internal contact scale, and balanced orbit masses can conceal canceling logarithmic defects. The full canonical-volume/current contribution of those layers was not bounded here. No logarithmic uniform-integrability assumption is silently added to (1)–(2).

Consequently the weak equation $k_\infty*\mu=0$ on the support of $\mu$ is not asserted for every retained finite-rank current, and the regular flux calculation is not substituted for the missing contact estimate. The existing bounded-density full-support result is a closed input and was not repeated as an endpoint.

## Decision

The pointwise calibration fails by the exact translation contradiction (4). The stronger integrated calibration remains unproved at the required constant, with the wrap-edge flux and finite-rank contact defect explicit. The mechanism is stopped at this boundary rather than extended into another Fourier or conserved-current representation.

The original complete signed remainder, its supporting pressure, and the original four-charge entropy comparison remain unresolved. This record supplies no new original upper or lower rate.
