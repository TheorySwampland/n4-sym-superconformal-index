# Physical cross-coupling estimate boundary

Date: 2026-10-28. Sixteenth analytic batch, starting from `5427491`. Status: a scoped failed lower-bound mechanism. The actual two-pair coefficient and its hard-channel upper bound are explicit, but no cross-normal lower bound, finite-jet anchor, or complete two-pair target trace was obtained. The new joint hard theorem was used as an input, without review. The target path was checked absent before writing. No scan, finite-rank calibration, or unchanged certificate was run.

The required estimate was a lower bound for the actual interaction of two distinct inverse pairs after eliminating only quantitatively hard characters. The calculation below retains the physical theta kernel and both exchange channels. It does not supply the noncancellation missing from the separate self-cubic anchors. No pressure result is claimed.

## Actual character expansion

Keep the current selected flavour, the complete standard subgroup $H$, and the normalized spectrum

\[
\lambda_a=2\pi i\omega\Lambda_a.
\]

For the original physical pair multiplier $R_\alpha(u)$ define

\[
K_j(h)=\omega^{j+1}
\left.\partial_u^{j+1}\log R_\alpha(u)\right|_{u=h},
\qquad j=0,1,2.
\tag{1}
\]

Thus $K_0,K_2$ are even and $K_1$ is odd. The sums below include every $h\in H$; the factors $1-a(h)^{-1}$ remove the physical self-direction without deleting another mode.

Use quotient-displacement amplitudes

\[
x_i=\sum_a x_a a(h_i),
\qquad
G_a=N^{-1}\sum_i a(h_i)^{-1}G_i.
\]

Passing to unit character vectors changes only the explicit powers of $\sqrt N$. Introduce

\[
D_a=\sum_{h\in H}K_1(h)a(h)^{-1},
\qquad
\nu_a=\sum_{h\in H}K_2(h)(1-a(h)^{-1}).
\tag{2}
\]

Parity gives $D_{a^{-1}}=-D_a$, $\nu_{a^{-1}}=\nu_a$, and $D_1=\nu_1=0$. The exact quadratic tensor is

\[
\boxed{B(a,b)=D_{ab}-D_a-D_b.}
\tag{3}
\]

Indeed it equals $\sum_hK_1(h)(1-a(h)^{-1})(1-b(h)^{-1})$. The full physical expansion is

\[
G_c=\lambda_c x_c
+\frac12\sum_{ab=c}B(a,b)x_ax_b
+\frac16\sum_{abe=c}C(a,b,e)x_ax_bx_e+\cdots,
\tag{4}
\]

where $C(a,b,e)=\sum_hK_2(h)(1-a^{-1})(1-b^{-1})(1-e^{-1})$, with the character values evaluated at $h$.

For distinct inverse pairs $a,a^{-1}$ and $b,b^{-1}$, the direct cubic coefficient in the $a$ row is

\[
\boxed{C(a,b,b^{-1})
=2\nu_a+2\nu_b-\nu_{ab}-\nu_{a/b}.}
\tag{5}
\]

All terms are values of the complete physical kernel, rather than coefficients of an auxiliary normal form.

## Only hard exchange channels are divided

Let $J_H$ be the actual retained set from [the new joint hard estimate](genus-two-joint-hard-estimate.md). It has at most $T$ characters. Only its complement is eliminated.

If $c=ab\notin J_H\cup\{1\}$, its quadratic hard response is

\[
x_{ab}=-\frac{B(a,b)}{\lambda_{ab}}x_ax_b+O(\|x\|^3).
\tag{6}
\]

The exchange identity $B(b^{-1},ab)=-B(a,b)$ fixes the sign of its contribution to the retained $a$ row. The other channel $a/b$ behaves in the same way. Consequently the actual coefficient of $x_ax_bx_{b^{-1}}$ after this hard elimination is

\[
\boxed{
g_{ab}=2\nu_a+2\nu_b-\nu_{ab}-\nu_{a/b}
+\mathbf1_{ab\notin J_H\cup\{1\}}
\frac{B(a,b)^2}{\lambda_{ab}}
+\mathbf1_{a/b\notin J_H\cup\{1\}}
\frac{B(a,b^{-1})^2}{\lambda_{a/b}}.}
\tag{7}
\]

An indicator in (7) specifies the actual hard graph. It does not set a soft channel to zero. If $ab$ or $a/b$ is retained, its equation and the quadratic forcing in (4) remain in the joint map. The trivial channel contributes nothing because $B(b,b^{-1})=0$ exactly.

For comparison, the coefficient of $x_a^2x_{a^{-1}}$ is

\[
\gamma_a=\frac12(4\nu_a-\nu_{a^2})
+\frac12\mathbf1_{a^2\notin J_H\cup\{1\}}
\frac{B(a,a)^2}{\lambda_{a^2}}.
\tag{8}
\]

A retained second harmonic stays in (4). If additional low-degree character relations are present, the corresponding resonant monomials also remain; the two action variables below do not describe that whole retained map.

When the four-mode quartic sector has no such retained exchange or resonant terms, put $I_a=x_ax_{a^{-1}}$, $I_b=x_bx_{b^{-1}}$. Its action part is

\[
\frac12\gamma_a I_a^2+g_{ab}I_aI_b+\frac12\gamma_b I_b^2.
\tag{9}
\]

The unresolved cross-normal quantity is therefore the actual scalar

\[
\boxed{\Delta_{ab}=\gamma_a\gamma_b-g_{ab}^2,}
\tag{10}
\]

with (7)–(8), not an arbitrarily chosen four-variable model.

## Completed theta evaluation and available bound

These coefficients can all be evaluated by the exact completed character trace

\[
T_a(z)=e^{\kappa_a z}
\frac{\theta_1'(0)\theta_1(z+\eta_a)}
{\theta_1(z)\theta_1(\eta_a)}.
\tag{11}
\]

Retain its actual unreduced period data and set $S_a=T_a+T_{a^{-1}}$, $A_a=T_a-T_{a^{-1}}$, and $\mathcal L f=f(2\beta)-2f(\beta)$. Then

\[
\boxed{
D_a=\mathcal L A_a',\qquad
\nu_a=2E_1''(2\beta)-4E_1''(\beta)-\mathcal L S_a''.}
\tag{12}
\]

The trivial character in (12) is interpreted by (2), rather than by substituting a singular Kronecker parameter. The affine carry in the trivial norm cancels from these combinations.

The actual joint hard theorem gives $|\lambda_c|\ge e^{-CP}$ on every divided channel, where $P=C\{Y+\log(NT+e)\}$. The full physical derivative bounds give the same exponential upper scale for (2). Hence, uniformly in rank, character order, and every retained-mode pattern,

\[
\boxed{|g_{ab}|+|\gamma_a|+|\gamma_b|+|\Delta_{ab}|\le e^{CP}.}
\tag{13}
\]

This upper bound keeps only quantified hard inverses and introduces no power proportional to the character order. It is not the lower bound required to control the complete cross-normal constant.

The Kronecker product identity

\[
T_aT_b=(c_a+c_b)T_{ab}-T_{ab}',
\qquad c_a=\kappa_a+E_1(\eta_a),
\tag{14}
\]

for nontrivial $ab$ reduces the derivative expressions further, with the actual product-character period carry retained. In this calculation it did not produce a nonzero factorization or a finite-jet lower anchor for (10). Separate nonzero self coefficients do not bound their cancellation with $g_{ab}^2$.

## Reassessment

No uniform lower bound for (10), no exact physical degeneracy with an evaluated complete target trace, and no bound through that degeneracy was obtained. Equation (13) alone does not improve the known joint hard-density estimate. A further genus-three theta representation would not presently change that estimate and was not pursued.

The remaining physical information is precise: control the cancellation in (10) when the two exchange channels are hard, or retain and estimate the forced quadratic channels in (4) when they are soft. This must include the full source, the completed first normal jet, every target root and excess component, and the original proper-trace grouping. The calculation does not remove any of those obligations or establish a new positive pressure statement.
