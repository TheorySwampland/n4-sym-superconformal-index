# Finite-contact limitation for the leading-family bound

Date: 2026-10-25. Batch 46, starting from \(\texttt{91b79cd}\). The thermal analytic theorem proves removability of the complete mixed parameter divisor. This does not by itself justify replacing a continued spectator period by the integral of its canceled limiting kernel: a finite contact can survive even without a parameter pole.

Accordingly, the linearly growing leading-family coefficient bound remains a proved estimate for explicit candidate expressions. Its identification with actual long-cycle residues beyond the established two-spectator case still requires a finite-contact continuity theorem. An attempted promotion during this batch was withdrawn for this precise reason.

The [entry](../ENTRY.md) was reread in full. The style-markdown skill is used. No numerical computation is used.

## Proved statement

The [thermal analytic completion](macdonald-thermal-analytic-source-completion-46.md) constructs the whole physical second-nome germ by a normally convergent analytic-insertion expansion over the two-scalar Macdonald current. It proves that \(1-p t^{\ell+1}z=0\) is removable as a polar divisor of the complete period, including shared-vertex unions and confluent derivatives in its negative Laurent coefficients.

The [batch-45 finite-window estimate](macdonald-long-source-leading-family-bound-45.md) independently bounds the displayed leading-block candidates by \(e^{O(N\log N)}\), through all required normal coefficients and in the original quadratic nome/source window. It retains the literal central or diffuse filter and the full abelian normal dependence. Neither of these proved estimates is withdrawn.

## Finite contact at a removable pinch

For a contour enclosing \(w=0\) but not \(w=\delta\), and \(F\) holomorphic near zero,

\[
T_\delta[F]=\frac1{2\pi i}\oint
\frac{\delta F(w)}{w(w-\delta)}\,dw=-F(0).
\]

The period is holomorphic at \(\delta=0\) for every polynomial insertion. The rational integrand specialized pointwise to \(\delta=0\), away from the coincident poles, is nevertheless zero. Thus removability of the parameter divisor does not alone justify the canceled-integrand specialization.

Likewise,
\[
\frac{\delta}{S(S+\delta)}+\frac1{S+\delta}=\frac1S
\]
has no complete \(S+\delta\) divisor, while a finite contribution to the \(S\)-residue remains.

## Remaining continuity requirement

At \(u=p^2\), the generic long-cycle block–spectator kernel becomes constant as a meromorphic function of the gauge variables. The proposed rank reduction additionally requires that the continued spectator period specialize to the period of this constant kernel.

A sufficient route would be a nonempty open domain on the source divisor with a common nonsingular spectator cycle through the specialization, followed by meromorphic continuation. Alternatively, one may compute the complete finite contact correction and show that it vanishes. Absence of a polar parameter divisor alone supplies neither statement.

The [rank-reduction status note](macdonald-completed-long-source-reduction-46.md) retains this condition. The completed two-spectator result from batch 44 is unchanged. The separate stratified polar-current theorem remains available for a direct carrier estimate. No bound on the remaining actual positive-depth carrier or source-holomorphic remainder is claimed here.
