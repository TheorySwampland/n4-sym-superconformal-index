# A finite-head descending local core

Date: 2026-10-25. Batch 41. Bounded invertibility of the complete analytic fluctuation Hessian is enough to construct a descending local many-particle contour. Positivity of the specific real soft-vector Schur complement from batch 38 is a sufficient special case, not a necessary extra hypothesis. The construction rotates a fixed finite collection of fluctuation coordinates, implements that rotation by an actual common particle flow, and retains its complete Jacobian and action.

At the exact terminal conditional equilibrium, batch 41 has proved invertibility of the full complex Hessian and of its holomorphic trace restriction. The theorem below therefore gives a nonzero local conditional core there, for sufficiently large rank, with the complete physical product and the original regulator. It gives local continuation in a terminal parameter neighborhood. It does not connect that local chain to the batch-36 core through the entire endpoint path, identify its coefficient in the original physical cycle, or solve outer stationarity.

The head size and the threshold rank are existential. No new numerical Hessian matrix, head cutoff, or path sweep is used. Once a suitable finite head is chosen, the displayed formulas specify the finite-rank contour explicitly.

## Finite-head congruence

Let

\[
H=I-D:\ell^2\longrightarrow\ell^2
\tag{1}
\]

be complex symmetric and boundedly invertible. Assume that \(D\) is the complete analytic pair operator: for some \(B>1\),

\[
|D_{kl}|\le C\sqrt{kl}\,B^{-k-l}.
\tag{2}
\]

The same argument applies on the coordinate space indexed by \(k\ge2\), needed below for fixed trace. Let \(P_M\) be its first \(M\) coordinate projection, and put

\[
A_M=P_MHP_M+(I-P_M)=I-P_MDP_M.
\tag{3}
\]

Compactness gives \(A_M\to H\) in operator norm. For sufficiently large \(M\), \(A_M\) is invertible and

\[
\|A_M^{-1}\|\le2\|H^{-1}\|.
\tag{4}
\]

The finite complex symmetric matrix \(H_M=P_MHP_M\) admits a Takagi factorization \(H_M=U_M\Sigma_MU_M^T\). Set

\[
R_M=\overline U_M\Sigma_M^{-1/2},
\qquad S_M=R_M\oplus I.
\tag{5}
\]

Then \(S_M^TA_MS_M=I\), and (4) bounds \(\|S_M\|\) uniformly as \(M\) increases. Consequently

\[
\|S_M^THS_M-I\|
\le\|S_M\|^2\|H-A_M\|\longrightarrow0.
\tag{6}
\]

Choose one fixed \(M\) with the right side less than \(1/2\). Writing \(S=S_M\),

\[
\boxed{\qquad \operatorname{Re}(S^THS)\ge\tfrac12I.\qquad}
\tag{7}
\]

The transformed compact operator \(D_S=I-S^THS\) still has analytic coefficient decay. Indeed, \(S-I\) has finite support, so the new finite block is polynomial and every cross row inherits the decay in (2). No infinite-dimensional whitening or unproved bounded similarity of unrelated function spaces is used.

Every invertible complex finite matrix has a matrix logarithm. Fix \(B_M\) with \(e^{B_M}=R_M\), and embed it as zero outside the chosen head. Its norm may be large; it is fixed independently of particle rank.

## Exact many-particle flow

Use the semicircle probability measure, normalized tests, and dual polynomial velocities

\[
d\mu(x)=\frac2\pi\sqrt{1-x^2}\,dx,
\quad f_k(x)=\frac{2T_k(x)}{\sqrt k},
\quad q_a(x)=\frac{U_{a-1}(x)}{2\sqrt a},
\]

\[
\mu[f_k'q_a]=\delta_{ka},
\qquad
\xi_k(X)=\sum_i f_k(x_i)-N\mu[f_k].
\tag{8}
\]

For the unrestricted model, define the autonomous holomorphic vector field

\[
\boxed{\quad
\frac{dx_i}{dt}
=\frac1N\sum_{a,b\le M}q_a(x_i)(B_M)_{ab}\xi_b(X),
\qquad 0\le t\le1.
\quad}
\tag{9}
\]

All sums in the vector field are finite. Use the nested analytic neighborhoods and the fluctuation size \(\mathfrak L_N\) from the [batch-38 core theorem](finite-beta-collective-core-crossing-38.md). On a starting tube \(\mathfrak L_N\le R\), with \(R/N\) small enough, the flow exists on a fixed slightly larger analytic core and

\[
\max_i|x_i(t)-x_i(0)|\le C\frac RN,
\qquad
\xi_{\rm head}(X(t))=e^{tB_M}\xi_{\rm head}(X(0))
+O(R^2/N).
\tag{10}
\]

To see this, differentiate each selected statistic:

\[
\frac{d\xi_k}{dt}
=\sum_{a,b}(B_M)_{ab}\xi_b
\left[\delta_{ka}+\frac1N\nu_X[f_k'q_a]\right],
\qquad \nu_X=\sum_i\delta_{x_i}-N\mu.
\tag{11}
\]

The finitely many polynomial fluctuations on the right are initially \(O(R)\); the displacement estimate keeps them \(O(R)\). Gronwall's inequality closes both estimates in (10). The same reasoning applies to each fixed analytic test needed in the action expansion. If an analytic weighted statistic norm is used along the flow, one slightly smaller test domain absorbs the derivatives; all domains are fixed before \(N\to\infty\).

ODE uniqueness supplies a holomorphic inverse on the image, by reversing time. The map is permutation equivariant. Although the coefficients depend on the entire configuration, every particle follows the same time-dependent scalar field along a trajectory. Thus

\[
\frac{d}{dt}(x_i-x_j)
=(x_i-x_j)\frac1N\sum_{a,b}(B_M)_{ab}\xi_b
q_a[x_i,x_j].
\tag{12}
\]

The divided difference is holomorphic through coincidence. Its integral exponentiates to a nonzero factor, so collisions are preserved exactly, without a spacing lower bound. The \(O(R/N)\) displacement preserves the complete noncoincidence-divisor clearance of the terminal analytic core.

## Jacobian and complete action

The exact ambient divergence of (9) is

\[
\operatorname{div}V_N
=\frac1N\sum_{a,b}(B_M)_{ab}
\left[\xi_b\sum_iq_a'(x_i)+\sum_iq_a(x_i)f_b'(x_i)\right].
\tag{13}
\]

The first term is the logarithmic derivative of the product \(J_{\rm one}\) of one-particle derivatives, with the common coefficient path held fixed. The second is

\[
\operatorname{tr}B_M+
\frac1N\sum_{a,b}(B_M)_{ab}\nu_X[q_af_b'].
\tag{14}
\]

Liouville's formula gives the exact identity

\[
\frac{\det D\Psi_N}{J_{\rm one}}
=\exp\int_0^1\left[
\operatorname{tr}B_M+
\frac1N\sum_{a,b}(B_M)_{ab}\nu_{X(t)}[q_af_b']
\right]dt
=\det R_M\,e^{O(R/N)}.
\tag{15}
\]

The factor \(\det R_M\) is retained. General head rotations need not have determinant one.

The exact centered physical density is the batch-38 expression

\[
\omega_N(X)=\mathcal D_N\Delta(X)^2
\exp\left[-2N\sum_i x_i^2+\tfrac12\nu_X^{\otimes2}[K]\right]d^NX.
\tag{16}
\]

It follows from the exact Euler–Lagrange identity for the complete product. For any common time-dependent scalar particle flow, the ordinary Jacobian in (15) cancels exactly with the diagonal of the transformed divided-difference logarithm, just as in batch 38. The remaining infinitesimal action, with \(c=B_M\xi_{\rm head}\), is

\[
-\xi^THc+\operatorname{tr}B_M
+O((1+R)^3/N).
\tag{17}
\]

Here \(c\) has finite support, and \(Dc\) is analytic, so the displayed pairing is meaningful for empirical statistics even though \(\xi\notin\ell^2\). The error comes from the analytic quadratic empirical remainder and the \(O(R/N)\) part of (14). Equation (11) then integrates the quadratic term to the difference associated with \(S=e^{B_M}\oplus I\). Equivalently, one can apply the multivariable fixed-time Taylor expansion from batch 38; the three remainders have the same sizes \(N^2(R/N)^3\), \(NR(R/N)^2\), and \(R^2(R/N)\).

Define \(K_S\) by its positive Chebyshev coefficients

\[
(K_S)_{kl}=\frac4{\sqrt{kl}}(D_S)_{kl},
\qquad D_S=I-S^THS.
\tag{18}
\]

The final exact normal form on the tube is

\[
\boxed{\quad
\Psi_N^*\omega_N
=\mathcal D_N\det R_M\,\Delta(X)^2
\exp\left[-2N\sum_i x_i^2+
\tfrac12\nu_X^{\otimes2}[K_S]+\mathcal R_N(X)\right]d^NX,
\quad |\mathcal R_N|\le C\frac{(1+R)^3}{N}.
\quad}
\tag{19}
\]

Only the difference between the old and new compact quadratic forms is used in this derivation. A divergent empirical expression \(\xi^TH\xi\) is never assigned a value.

## Signed local noncancellation

By (7), the real reference model defined by \(K_S\) is strictly stable. It has the same semicircle equilibrium and, after choosing a sufficiently small fixed enlargement \(I=[-A,A]\), the same regular exterior gap used in batch 38. The [analytic quadratic Gaussian theorem](finite-beta-quadratic-gaussian-continuation-34.md) and its second-moment estimate apply.

Take \(R_N\to\infty\) with \(R_N^3/N\to0\), and let \(Z_N^{\rm loc}\) be the integral over the actual image \(\Psi_N(\mathfrak L_N<R_N)\). If \(Z_N^{S,R}\) denotes the positive real reference integral, then

\[
\boxed{\quad
\frac{Z_N^{\rm loc}}{\mathcal D_N Z_N^{S,R}}
=\det R_M\,[G_S+o(1)],
\qquad G_S\ne0.
\quad}
\tag{20}
\]

Indeed, (19) replaces the exact density by its reference with a uniform \(o(1)\) error. The omitted fluctuation tail has positive-reference probability \(O(R_N^{-2})\). The remaining analytic quadratic phase has a nonzero Gaussian limit. This proves signed noncancellation of an actual \(N\)-dimensional local conditional cycle.

The hypotheses are strict, so the same fixed \(S\) works in a sufficiently small compact parameter neighborhood of the terminal point. All constants and the lower bound in (20) are uniform there. The fluctuation coarea and ordinary endpoint Ward estimates from batch 38 then give, after one radius choice for each \(N\),

\[
\int\frac{J_N^{\rm fl}+J_N^{\rm end}}
{N^2|Z_N^{\rm loc}|}\,d\lambda
\le \frac CN+\frac C{NR_N^3}\longrightarrow0.
\tag{21}
\]

Thus the signed local pressure continues by the exact equilibrium envelope inside this terminal neighborhood.

The path \(e^{tB_M}\) used to build the final contour need not be accretive at intermediate \(t\). Formula (20) concerns the final descending contour. Geometric existence of that construction path does not identify its boundary current with a negligible current on the original unstable real tube. A continuation from the certified stable core would require a regular nondegenerate equilibrium path together with continuously chosen descending contours along that path; batch 41 has not certified those hypotheses on the entire batch-39 segment.

## Exact fixed-trace flow

The [trace-chart and Gaussian-splitting lemma](finite-beta-trace-fiber-core-41.md) supplies a real parameter hyperplane \(\sum_i x_i=0\), an exact holomorphic map to the physical angular trace fiber, and an effective analytic Hessian \(\widehat H\) on the coordinate space \(k\ge2\). The scalar trace susceptibility proves that \(\widehat H\) is boundedly invertible. The same lemma transfers the positive-reference Gaussian statement to this real hyperplane by exact separation of the Gaussian ensemble's center coordinate; no conditional local-limit theorem is assumed.

Apply (3)--(7) to \(\widehat H\), using a finite head of indices \(2\le a,b\le M\). These velocities satisfy \(\mu[q_a]=0\). Replace (9) by

\[
\boxed{\quad
\frac{dx_i}{dt}
=\frac1N\sum_{a,b\ge2}(B_M)_{ab}\xi_b
\left[q_a(x_i)-\overline q_a(X)\right],
\qquad \overline q_a(X)=\frac1N\sum_jq_a(x_j).
\quad}
\tag{22}
\]

The coordinate sum is conserved exactly. Since \(\overline q_a=O(R/N)\), the correction to each particle velocity is \(O(R^2/N^2)\). The leading fluctuation map and the action error in (10) and (19) are unchanged. The common correction is independent of the particle label, so it cancels from every collision difference in (12).

For completeness, let \(W_N\) be the raw field (9), and let \(P_0=I-\mathbf1\mathbf1^T/N\). The corrected field is \(P_0W_N\). Its divergence on the constant-sum hyperplane equals the ambient trace of \(P_0DW_N\), namely

\[
\begin{aligned}
\operatorname{div}_{\sum x_i=0}(P_0W_N)
={}&\frac1N\sum_{a,b}(B_M)_{ab}
\left[\sum_iq_af_b'
-\overline q_a\sum_i f_b'
+\left(1-\frac1N\right)\xi_b\sum_iq_a'\right].
\end{aligned}
\tag{23}
\]

Subtracting the frozen common one-particle divergence leaves \(\operatorname{tr}B_M+O(R/N)\). Thus the restricted Jacobian has the same nonzero leading factor \(\det R_M\). Its extra \(O(R/N)\) term, and the analytic nonzero trace-chart factor, enter the remainder already allowed in (19).

The proof of (19)--(20) now applies on the real trace hyperplane, with the hyperplane volume form and the trace-chart deterministic factor. It constructs an actual \((N-1)\)-dimensional signed local conditional cycle inside the exact holomorphic physical trace fiber, with a nonzero normalized Gaussian limit and the same \(O((1+R)^3/N)\) complete-action error.

The side-current estimate also persists. Gaussian center splitting transfers the uniform analytic second-moment bound to the growing truncated trace tube: on its thickening, the centered statistic norm of the traceless configuration is bounded by a fixed multiple of the ambient statistic norm, and the positive weights differ by the uniform error in (19). No estimate for the entire untruncated trace fiber is needed.

The coarea argument uses the gradient tangent to the hyperplane and the same bound \(|d\mathfrak L_N(W_N)|\le CN\). Include both the physical contour velocity and the radial vector field in the common radius-averaging argument. Apply the dilation Ward identity directly to the truncated trace tube. Its radial divergence is \(N-1\), so the Vandermonde and volume contributions total \(N^2-1\); the equilibrium cancellation leaves only the harmless constant \(-1\) and the controlled analytic fluctuations. Its extra fluctuation-face current is already bounded by the chosen coarea radius. On a face \(x_i=\pm A\), the radial outward normal component is \(A/\sqrt{1-1/N}\), uniformly separated from zero. Positivity of the endpoint flux then gives an integrated \(O(N)+O(N/R_N^3)\) bound. This proves (21) for the fixed-trace local chain as well, without silently removing its fluctuation boundary.

This trace version uses two additional proved ingredients: the exact base chart to the physical trace fiber, and the Gaussian center-splitting normalization. Merely projecting the limiting Hessian, or merely adding feedback to the vector field, would not by itself establish its finite-rank integral normalization.

## Terminal application and scope

The [even complex-Hessian theorem](finite-beta-terminal-complex-hessian-41.md), [odd Ward theorem](finite-beta-terminal-odd-ward-41.md), and [trace susceptibility certificate](finite-beta-terminal-odd-response-41.json) provide the required nondegeneracy. The [terminal CDF](finite-beta-terminal-cdf-40.md) and [mixed contour homotopy](finite-beta-terminal-contour-transfer-40.md) provide the exact equilibrium and complete-product domain. Therefore both the unrestricted local-core construction and its exact fixed-trace version apply at the terminal point and on a sufficiently small common endpoint/regulator neighborhood.

The original regulators \(\delta_N=\beta/N^2\) lie in that neighborhood for all sufficiently large ranks. No explicit cutoff \(M\), rank threshold, or neighborhood radius is asserted. The negative real direction from batch 40 remains valid; it is handled by the finite-head complex rotation, not removed from the model.

The result proves existence and local pressure continuation of a nonzero descending conditional core. It supplies no outer stationary source, no coefficient of this core in the original gauge cycle, and no signed estimate for the complementary physical cycle. Those remain the global requirements for the entropy question.
