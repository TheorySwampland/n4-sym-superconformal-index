# Intrinsic RR preimage source difference

For the restricted left-preimage gauge probe, the product-TT intrinsic matter allocations have the exact projected difference

\[
\boxed{\Delta Y_{\rm intrinsic}
=k\left[-\frac{2228}{567}|R\rangle
+\frac{5\sqrt{70}}{567}|W\rangle\right].}
\tag{1}
\]

This includes the full zero-mode current-current allocation, the left $A$-sector tidal allocation, and the same-chirality connection allocation. It excludes center-of-mass derivatives, their frame derivatives and the remaining ghost/picture contributions. Equation (1) is a partial diagnostic for the complete Ward calculation; it is not a violation of that identity or a physical mass. The analytic ghost/picture cancellation closing the full test is recorded separately in [rr-analytic-preimage-ward.md](rr-analytic-preimage-ward.md).

## Gauge functional and source convention

At $cm=1$, use the explicit first-level matter map

\[
G_0=\begin{pmatrix}-\Gamma^0&1\\1&\Gamma^0\end{pmatrix},
\qquad U(v)=A(v)+B(\Gamma^0v),
\qquad (\Gamma^0)^2=-1.
\tag{2}
\]

If the source is $S=A(S_A)+B(S_B)$, its $G_0$ image has $B$ coefficient

\[
(G_0S)_B=S_A+\Gamma^0S_B=S_A-\widehat S_B,
\qquad \widehat S_B=(\Gamma^0)^{-1}S_B.
\tag{3}
\]

Thus, after the common rest Dirac conversion and the fixed BPZ/ghost phase are stripped, the restricted probe $\chi=B(\Gamma^0w)$ tests $S_A-\widehat S_B$. The right chiral side is kept in its canonical $B$ pairing. This note computes that left source difference, with final transverse gamma-traceless projections on both sides.

The full allowed preimage variation and its vanishing complete metric pairing are established in [rr-preimage-gauge-lift.md](rr-preimage-gauge-lift.md). Equation (3) does not replace that full BRST statement with an arbitrary matter quotient.

## Current-current allocation

The spatial rotations have the same common coefficient action on $A$ and canonically converted $B$. Their boost spin actions differ. If $K_{i,\rm spin}$ is the spin contribution to the converted $B$ boost,

\[
J_A^{0i}-\widehat J_B^{0i}=-2K_{i,\rm spin}.
\tag{4}
\]

The vector part cancels in this difference. The product-curvature current operator is

\[
U_{\rm cur}/k=-2\sum_{a=1}^4J_L^{0a}J_R^{0a}
+2\sum_{a<b\leq4}J_L^{ab}J_R^{ab}
-2\sum_{5\leq s<t\leq9}J_L^{st}J_R^{st}.
\tag{5}
\]

Equations (4)–(5) give the exact unprojected difference on the selected coefficient sector,

\[
\Delta U_{\rm cur}/k=4\sum_{a=1}^4K_{a,L,\rm spin}\widehat J_R^{0a}.
\tag{6}
\]

The right current is retained in full before the final projection. In its scalar pairing, its vector piece produces a temporal right index and vanishes; its spin piece uses the established cross-chiral overlap $r_a77/324$, with $r_a=-1$. Therefore

\[
\langle\widetilde R,\Delta U_{\rm cur}R\rangle
=4k\sum_{a=1}^4\left(-\frac{77}{324}\right)
=-\frac{308}{81}k.
\tag{7}
\]

The new factorized coefficient calculation also determines the entire physical image:

\[
\boxed{\Delta Y_{\rm cur}
=k\left[-\frac{308}{81}R+\frac{2\sqrt{70}}{81}W\right].}
\tag{8}
\]

There is no insertion of a physical projector between the two current actions. Only their final coefficient image is projected.

## Tidal allocation

The bosonic tidal operator acts on the $A$ oscillator sector and has no $B$-sector counterpart in this difference. Since $m^2\alpha'=4$, its rest action on a one-boson vector coefficient is

\[
\Delta U_{\rm tidal}=-2\sum_iH_{ii00}n_i.
\tag{9}
\]

For the product TT Hessian,

\[
H_{ii00}=-\frac{k}{35}(j_i+29),
\qquad j_i=(1_4,-1_5).
\tag{10}
\]

The one-chiral vector marginal of the unit scalar is $1/9$ in each spatial direction, so

\[
\langle\widetilde R,\Delta U_{\rm tidal}R\rangle
=\frac{2k}{315}\sum_i(j_i+29)=\frac{104}{63}k.
\tag{11}
\]

After the endpoint gamma-traceless projection, its complete image is

\[
\boxed{\Delta Y_{\rm tidal}
=k\left[\frac{104}{63}R+\frac{2\sqrt{70}}{315}W\right].}
\tag{12}
\]

This is the tidal term in the left gauge functional, not a newly nonzero tidal term in the original canonical $B\otimes B$ diagonal pairing.

## Same-chirality connection allocation

The [connection-mode calculation](rr-connection-mode.md) gives

\[
S_A=-Dv,\qquad S_{B,\rm spatial}=\Gamma^0Dv,
\qquad
D_i=\frac{k}{10}(9+j_i).
\tag{13}
\]

Equation (3) therefore leaves $-2Dv$ on the left. The temporal $B$ output and the gamma-trace part are retained until the final physical gauge-probe projection; they do not contribute to this projected functional. The right connection allocation has identical common left $A/B$ factors and cancels in the difference. Thus

\[
\boxed{\Delta Y_{\rm sc}
=k\left[-\frac{16}{9}R-\frac{\sqrt{70}}{45}W\right].}
\tag{14}
\]

The scalar sign follows directly from $-2\operatorname{tr}D/9=-16k/9$. It is the opposite-sign $A$ output of (13), rather than another copy of the previously computed positive canonical $B$ projection, that enters the gauge functional.

## Entire projected coefficient identity

Let $E_A,E_S,E_0$ be the three paired chiral subgroup projectors of [rr-subgroup-decomposition.md](rr-subgroup-decomposition.md). The new computation gives the following full source multipliers, all divided by $k$:

| Channel | Current difference | Tidal difference | Same connection difference | Sum |
| --- | ---: | ---: | ---: | ---: |
| $A$ | $-32/9$ | $12/7$ | $-2$ | $-242/63$ |
| $S$ | $-4$ | $8/5$ | $-8/5$ | $-4$ |
| $0$ | $-304/81$ | $524/315$ | $-82/45$ | $-2218/567$ |

The previously fixed normalized packet satisfies

\[
\sqrt{70}W=(10E_A-8E_S+2E_0)R.
\tag{15}
\]

The table and (15) prove (8), (12), (14), and their sum (1). The script verifies the reconstructed sum against every projected $160\times160$ coefficient, rather than comparing only its scalar overlap. In particular,

\[
\|\Delta Y_{\rm intrinsic}\|^2=\frac{4965734}{321489}k^2,
\qquad
\|(1-P_R^{\rm scalar})\Delta Y_{\rm intrinsic}\|^2
=\frac{250}{45927}k^2.
\tag{16}
\]

The off-scalar component is in the already specified $W$ direction; no new invariant packet is needed for these allocations.

## Reproduction and Ward boundary

Run `uv run research/n4-sym-thermal-bounce-polynomial-bound/work/rr-intrinsic-preimage-defect.py`. The new exact factorized calculation uses doubled Gaussian-integer currents and separate integer-scaled tidal and connection differences. It outputs scalar contributions $-308/81$, $104/63$, $-16/9$ and sum $-2228/567$ in units of $k$, together with the table and full coefficient reconstruction. The command exits with code zero. It does not import or rerun an earlier full-background, flux or four-point script.

The admissible preimage Ward identity concerns the completed metric amplitude. Center-of-mass derivatives can act on the momentum-dependent image, dual and constraints; they have not been discarded from that identity, only excluded from this bounded intrinsic calculation. The [analytic preimage Ward result](rr-analytic-preimage-ward.md) retains the off-shell ghost allocation before the metric momentum derivatives act and obtains a zero full picture image. That complete cancellation is consistent with the nonzero matter allocations (1); the latter cannot be promoted to a standalone Ward violation.
