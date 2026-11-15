# Local sphere vertex with Ramond punctures

The covariance identification in [the local all-NS theorem](string-local-sphere-vertex.md) extends to mixed NSNS/RR punctures in the native pictures already used by the ghost-boundary estimate. Combining that identification with [the Ramond cap bound](string-ramond-cap-bound.md) gives a complete pointwise local coefficient bound in this specified module. It includes the global intrinsic beta zero modes. It does not introduce an unrestricted Ramond zero-to-zero block or identify an arbitrary picture convention with the chosen one.

## Domain and state

Take \(m\) NSNS and \(2r\) RR punctures on a stable sphere, with \(n=m+2r\geq3\) and odd dimension \(s=m+r-2\geq0\) in each chirality. Use incoming NS picture \(-1\) and incoming R picture \(-1/2\), the prescribed sphere BPZ ground pairing, and the original graft coordinate at every puncture. The Ramond coefficient module has \(\gamma_0\) as a creation variable and \(\beta_0\) as an annihilator. Its positive beta creation indices start at one. Thus the boundary matrix is the positive-input matrix of [string ghost boundary](string-ghost-boundary.md), including its gamma zero row; it contains no zero-to-zero beta input block.

Let \(F_R^2\cong\mathcal O(D_R)\). The negative odd bundle and its full cokernel are

\[
E_\gamma=K^{-1/2}F_R^{-1}(-D_N),
\qquad
Q_\beta=H^0(K^{3/2}F_R(D_N)),
\]

\[
\deg E_\gamma=1-m-r\leq-1,
\qquad\dim Q_\beta=s.
\tag{1}
\]

The even bundle is \(T(-D_N-D_R)\), of degree \(2-n<0\). All bundle and puncture orders are those of the mixed scalar calculation. At an R puncture the physical gamma field has the half-order behavior corresponding to a regular coefficient in \(E_\gamma\); it is not subjected to the extra NS zero condition. Its dual beta field has a half pole, and its global \(L^2\) zero-mode expansion starts at positive cylinder frequency one.

The reference physical matter polarization and its entire oscillator module are included in the already bounded NS/R free-matter tensor. A spin block may vanish for a polarization; no division by it is made.

## Same constrained Gaussian

Choose the even WP-normalized core representatives and the complete localized beta frame at the body point, then use an adapted frozen Wess–Zumino chart as in the all-NS theorem. The Ramond profiles vanish on the puncture collars, so the local branch and picture data are unchanged at every odd order.

The sphere ghost system with those twist vacua is still a free Gaussian system. Its local Ward equation is the ordinary Cauchy equation in a local spin frame, with exactly the puncture orders in (1). Decompose the antighost as \(Qb_0+\mathfrak b_\perp\). The smooth constraints give

\[
b_0=-F^\dagger\mathfrak b_\perp,
\qquad Q^\dagger F=I,
\tag{2}
\]

in both the commuting delta integral and the fermionic zero-mode saturation. Every intrinsic \(H^1(V)\) direction is part of \(Q\); the shift (2) does not omit any of them. Hence the normalized sphere covariance satisfies

\[
DK_{\rm sph}=I-FQ^\dagger,
\qquad K_{\rm sph}D=I.
\tag{3}
\]

The compact degree in (1), equivalently the negative-weight cusp gap, gives \(\ker D=0\). The normalized solution in the stipulated domain is therefore unique:

\[
\boxed{K_{\rm sph}=G(I-FQ^\dagger)=G_F.}
\tag{4}
\]

This repeats the identification argument in a different actual puncture domain, rather than declaring all pictures equivalent. Native graft-coordinate coefficient extraction gives the same matrix \(-T_tG_FE_t\) as the mixed boundary theorem. Its gamma zero row is controlled because it is coupled to positive input modes and the matrix has strict contraction. The positive auxiliary Gaussian norm consequently sums its zero-row occupations as well as positive oscillator grades.

An external BPZ-dual R module with a beta zero creation variable is a different presentation. Its unrestricted zero-to-zero partition sum is not asserted finite. When such a leg is used as a restricted source or sewing output, retain the finite zero-mode selection and operators proved in [Ramond sewing kernel](ramond-sewing-kernel.md).

## Exact scalar cancellation

Let \(\mathcal Z_{N,R}\) be the common normalized finite-action coefficient family in (4), including the full free matter block, ghost insertions, and mixed matter contact. The finite odd-slice proof already treats these NS/R patterns and bounds every odd coefficient by \(A_L^n\) with the established real and complex momentum factors.

The scalar sphere-to-canonical ghost ratio is

\[
R_{\rm gh}^{N,R}
=\frac{\mathcal D_\gamma}{\mathcal D_c}\,
\mathfrak G_{N,R},
\tag{5}
\]

where \(\mathfrak G_{N,R}\) includes the pairwise Ramond factors, all beta Gram columns, and the local primary factors displayed in [the cap theorem](string-ramond-cap-bound.md). Multiplying by the canonical body scalar \(\mathcal D_c/\mathcal D_\gamma\) cancels the spectral ratio exactly. Thus

\[
\boxed{
\Xi_{\mathcal S,N,R}^{\rm sph}
=\mathfrak G_{N,R}\,
\mathcal Z_{N,R}\,dV_{\rm WP}
[d^s\theta\,d^s\bar\theta].}
\tag{6}
\]

No additional spin determinant or inverse matter block is inserted. The specified RR ground factor has total zero-momentum weight \(-1+3/8+5/8=0\) in each chirality, while all nonzero momenta and descendants retain their native coordinate factors.

The scalar bound \(\mathfrak G_{N,R}\leq e^{C_Ln}\) gives, for one fixed positive oscillator weight,

\[
\boxed{
\sum_{I,J}\|[\theta_I\bar\theta_J]
\Xi_{\mathcal S,N,R}^{\rm sph}\|_t
\leq A_L'^n
e^{-a_L\alpha'\sum_i|\operatorname{Re}p_i|^2
B_Ln\alpha'|\eta|^2}\,dV_{\rm WP}.}
\tag{7}
\]

The complex momentum configuration is the established pair of opposite current shifts. The statement is pointwise at the center of each adapted chart and uses the native positive-input Ramond coefficient module described above. GSO and level-matching restrictions do not enlarge it.

## Limitation

The result assembles the mixed scalar and covariance estimates into one local sphere convention relevant to NSNS metric and RR flux backgrounds. It does not supply a global section with controlled transitions, a bounded complete BV chain, an unrestricted picture-changing inverse, or a massless long-cylinder estimate. The fixed-chart collective derivative and pairwise bridge estimates also do not by themselves construct that global chain. Covariant background transport and the exact all-frequency current continuation remain outside (7).
