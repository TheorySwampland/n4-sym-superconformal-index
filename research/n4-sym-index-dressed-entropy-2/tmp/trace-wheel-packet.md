# The unestimated complete wheel packet

Date: 2026-10-28. Sixteenth analytic batch, starting from `5427491`. Status: **no complete soft proper-packet estimate was obtained**. The actual three-particle wheel and its source/hard scale are retained as inputs. The missing soft determinant or completed continuous current is identified below. The route is stopped rather than extended into a classification or further fixed-rank calibration.

The entry was reread in full on resumption. This record is new; the earlier [failed diagonal-target estimate](trace-signed-residue-estimate.md) remains unchanged. No agent was delegated, parameter scan performed, old proof rerun, report edited, or git action taken.

## Actual current to estimate

Let $M=N-3$. The [contact construction](trace-contact-action.md) gives an actual basic bulk of $M$ particles, deformed by a three-particle electric wheel with zero total forcing winding. Its full hard equations are solved, rather than evaluated at the undeformed bulk grid.

Use unscaled logarithmic coordinates
\[
\Omega=\log p,\qquad \eta=\log a,\qquad b=\pi i,
\]
and wheel coordinates
\[
C=q,\qquad B=q+\eta+w,\qquad
A=q+2\eta+\sigma w^2.
\tag{1}
\]
The actual resolved point is $q_0=b-\eta$, $w=0$. Bulk perturbations have fixed mean in the inherited basic lift frame; off this point, the original proper source is pulled back using ratios to the original bulk anchor.

The hard source and determinant, the exact coordinate/row factor $M$, the raw-to-log unit, and the original $SU(N)$ normalization are already controlled in the contact construction. After solving the fast wheel equation, the remaining two-form has a nonzero density $D_N$ with
\[
\log|D_N(q_0,0)|=P_0N^2+o(N^2).
\tag{2}
\]
Its fixed first jets relative to the central density are bounded by $e^{O(M)}$. Equation (2) is a source divided by the hard normal product. It is not the value of the remaining two-dimensional proper residue.

The required endpoint was the complete soft packet, including any continuous component and every attached end. An upper rate at most $P_0$, an evaluated rate at that scale, and especially a controlled $e^{-cN}$ suppression relative to the basic rank-$N$ amplitude would have been useful.

## Exact unresolved scalar

Let $T$ be the orthonormal mean-zero bulk frame and set
\[
H=T^{\mathsf T}[L_{\rm bulk}+\operatorname{diag}(k_E)]T,
\qquad R_h=TH^{-1}T^{\mathsf T},
\]
\[
k_{a,j}=K(t_a-u_j),\qquad
k_E=k_A+k_B+k_C,
\qquad K=\partial_x\log R.
\]
All $u_j$ here are the actual hard solution. Write
\[
P(z)=\prod_{j=1}^M R(z-u_j),\qquad
\sigma_*=c_{\rm int}P(q_0+2\eta),
\]
where
\[
R(\eta+s)=r_1s^2(1+a_1s+\cdots),\qquad
R(2\eta+s)=r_2s^{-1}(1+\cdots),\qquad
c_{\rm int}=r_1r_2.
\]
The exact Schur coefficients supplied by the contact calculation are
\[
\begin{aligned}
A&=\mathbf1^{\mathsf T}k_B-k_B^{\mathsf T}R_hk_E,\\
B&=2\sigma_*+2a_1+\mathbf1^{\mathsf T}k_B-k_B^{\mathsf T}R_hk_B,\\
C&=\mathbf1^{\mathsf T}k_E-k_E^{\mathsf T}R_hk_E.
\end{aligned}
\tag{3}
\]
After the first wheel equation is eliminated, the actual two-variable Jacobian is
\[
\boxed{\Delta_{{\rm soft},N}=A^2-BC.}
\tag{4}
\]
The symmetry identity $A=-M\lambda_w$ does not supply a lower bound for (4). In particular, $\sigma_*$ can have exponential size while $C$ is governed by a small bulk translation response. Their product must remain inside (4). No estimate here proves that it is negligible.

The known hard inverse bound and fixed-jet bounds give an exponential upper scale for the entries of (3). They give neither
\[
|\Delta_{{\rm soft},N}|\ge e^{-o(N^2)}
\tag{5}
\]
nor an exact all-rank elliptic identity $\Delta_{{\rm soft},N}\equiv0$.

If (5) and an isolated proper-packet assignment were proved, the ordinary residue would be exactly $D_N(q_0,0)/\Delta_{{\rm soft},N}$, with the orientation and units already included in $D_N$. Together with the available upper scale for (4), this would give quadratic rate $P_0$. This is a conditional implication only. Neither of its two missing hypotheses is supplied by the present calculation.

If (4) vanishes structurally, the required quantity is instead the completed normal-jet current of the resulting continuous component. The source value (2) cannot replace that jet. Its full component, end grouping, and separation from every other physical fiber piece would also have to be proved before a packet bound could be assigned.

## One diagnostic and its limit

A single exact algebraic test was used to reject a shortcut to nondegeneracy. In the formal trigonometric kernel
\[
R(z)=\frac{(1-a^2z)(1-z/a)^2}
{(1-z/a^2)(1-az)^2},
\]
take $M=1$ at the half-period wheel point and retain the complete $\sigma_*$ term in (3). Direct rational simplification gives
\[
A=-\frac{(a-1)^3}{(a+1)(a^2+1)},\qquad
B=A\frac{a^2-a+1}{a^2+a+1},\qquad
C=A\frac{a^2+a+1}{a^2-a+1}.
\tag{6}
\]
Thus $A^2-BC=0$ identically in this diagnostic. The calculation uses the same logarithmic derivative convention as (3), not a modulus or a numerical scan.

This does not prove vanishing for the actual elliptic kernel or for growing $M$. It shows why a nonzero $A$ and a large hard determinant do not establish a nonzero soft determinant. No further fixed-rank test or Bäcklund classification was pursued, because it would not close the named macroscopic packet estimate by itself.

## Outcome

The precise remaining estimate is the full nonlinear bulk response in $\sigma_*C$, combined with all the other terms in (4), or an exact structural replacement by a complete continuous proper packet with controlled first normal jet and ends. No such estimate or completed packet is obtained here.

Accordingly, neither a rate-$P_0$ wheel contribution nor an $e^{-cN}$ relative suppression is claimed. The action in (2) is not promoted to a lower or upper bound for the original remaining nonstandard trace. The whole supporting-index pressure and the original four-charge comparison remain unresolved.
