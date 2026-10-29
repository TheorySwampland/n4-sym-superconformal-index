# Partial hard transport and its resolved-end boundary

Date: 2026-10-28. Sixteenth analytic batch. Status: a quantitative partial-hard estimate on the regular genus-two locus and surrounding end boundaries, followed by an explicit obstruction to extending an ordinary low-dimensional hard graph through an admitted simultaneous-contact stratum. New derivations await independent review. The path was checked absent before writing. No scan, unchanged-proof review, or certificate rerun was used.

Every characteristic coefficient of a kernel-character block is an elliptic function with at most one double pole. A quantitative node anchor therefore gives a nonzero scalar jet of order at most two without paying the long-cylinder height. Determinant multilinearity turns that jet into a controlled hard minor, retaining at most two additional directions in a block that already contains a soft mode.

This gives at most \(3T\) retained directions on the regular locus, with subquadratic hard-density and transition costs. It does not extend through every resolved physical fiber. The simultaneous \((1,2,2)\) contact has \(M=N/d\) independent ratio-kernel directions for the ordinary resolved map. Its source vanishes, but a complete zero-target projector is still required before that vanishing can remove directions.

## Quantitative input

Put
\[
P=C\{Y+\log(NT+e)\},\qquad
\overline P=P+4(T+1)\log(N+e),\qquad T=144Q.
\tag{1}
\]
The [joint-hard theorem](genus-two-joint-hard-estimate.md) supplies at most \(T\) retained actual modes at the unchanged selected phase; every other normalized standard eigenvalue has modulus at least \(e^{-P}\). Its node graph contains all old genus-two nodes. Their smoothing exponent satisfies
\[
E_H\gg P+T\log(N+e).
\tag{2}
\]
Thus their balanced displacements remain smaller than the radii used here. The cost \(N\overline P=O(N\log^3N)=o(N^2)\) is uniform in the compact/transition region. The extra \(T\log N\) in (1) is explicit; a sharper \(NP\) bound in compact shape is not asserted.

Fix an old family with \(d=\operatorname{ord}\chi>2\), \(K=\ker\chi\), and \(M=N/d\). A nontrivial \(K\)-block has size \(d\); the trivial block has size \(d-1\) after removing the common SU direction. All blocks and copies remain.

The [source estimate](genus-two-source-estimate.md) supplies the actual root atlas with scale \(|\omega|e^{-CP}/N^3\), root jets of order at most three, and complete gamma/theta unit bounds. On the regular complement of the merged end boxes and their surrounding regular boundaries, differentiating the physical pair kernel at those root and flavour clearances bounds each block and its first two local logarithmic derivatives by \(e^{CP}\). On the long node annulus the same bound follows directly from the node section. These are original root frames: permutations and character carries are unitary. No theta frame with a \(d\log(1/|\rho|)\) cost is used.

## Coefficient anchor from a polynomial gap

Starting with \(\gamma_0=e^{-P}\), take
\[
\gamma_j=\gamma_0(N+e)^{-4j},\qquad j=0,\ldots,T+1.
\tag{3}
\]
One of the \(T+1\) disjoint bands contains no retained standard magnitude. Its upper edge \(\gamma\) gives a set \(J\) with
\[
\boxed{|J|\le T,\quad
|\lambda_{\rm hard}|\ge\gamma\ge e^{-\overline P},\quad
|\lambda_{\rm soft}|\le\gamma(N+e)^{-4}.}
\tag{4}
\]
Every old family direction stays in \(J\), by (2). No phase is changed.

For a block of size \(n_\psi\), let \(k_\psi\) count its \(J\)-directions and set \(r_\psi=n_\psi-k_\psi\). At the balanced old node, the block perturbation is much smaller than \(\gamma(N+e)^{-8}\). The hard spectral cluster retains dimension \(r_\psi\) and its product changes by a factor between \(1/2\) and \(2\). The separating circle \(|z|=\gamma/2\) has resolvent norm \(O(\gamma^{-1})\); the hard-product variation is \(O(n_\psi\|\Delta B_\psi\|/\gamma)\).

Let \(e_r(B)\) be the \(r\)th characteristic coefficient. Terms in \(e_{r_\psi}\) replacing \(j\) hard eigenvalues by soft ones have total relative modulus at most
\[
\sum_{j\ge1}\binom{k_\psi}{j}\binom{r_\psi}{j}
\bigl(C(N+e)^{-4}\bigr)^j<1/2.
\]
Hence
\[
\boxed{|e_{r_\psi}(B_\psi(b_*))|
\ge\tfrac14\prod_{\gamma\ {\rm hard\ in\ block}}|\lambda_\gamma|
\ge e^{-Cn_\psi\overline P}.}
\tag{5}
\]
Blocks with \(r_\psi=0\) are retained in full. Equation (5) uses no soft or cross-normal inverse.

## Degree-two scalar space

At an ordinary contact, the actual opening Jacobian in one character block has determinant of order two. For an independent spectral parameter \(s\),
\[
(B_\psi-sI)J_{\rm op}=B_{\psi,\rm res}-sJ_{\rm op}
\]
is holomorphic. Thus \(\det(B_\psi-sI)\), and every coefficient in \(s\), has pole order at most two at the single primitive contact. Each coefficient is scalar under all root, kernel, and deck monodromy. There are no other physical poles, so
\[
\boxed{e_r(B_\psi)\in H^0(B,\mathcal O_B(2b_c)).}
\tag{6}
\]
The scalar coefficient statement extends across smooth projection limits by meromorphic continuation. It does not imply that the resolved matrix rank stays unchanged.

Use the source note's exact contact coordinate
\[
u=(A/A_c)^d,\quad q_B=t^d,\quad
P_B(u)=-D_u^2\log\theta_{q_B}(u),\quad D_u=u\partial_u.
\]
Every coefficient has the form
\[
f(u)=A_f+B_fP_B(u).
\tag{7}
\]
At the balanced node,
\[
|u_*|=|q_B|^{1/2}e^{O(dY)}.
\tag{8}
\]
Both \(u_*\) and \(q_B/u_*\) are exponentially small because \(E_H\gg P\).

On the middle annulus,
\[
P_B=u+q_B/u+O(|u|^2+|q_B/u|^2),
\]
\[
D_uP_B=u-q_B/u+\cdots,\qquad
D_u^2P_B=u+q_B/u+\cdots.
\]
After reducing by \(u\mapsto u^{-1}\) if necessary,
\[
\max(|D_uP_B|,|D_u^2P_B|)
\ge c(|u|+|q_B/u|),\qquad
|P_B|\le C(|u|+|q_B/u|).
\tag{9}
\]
The first right side is at least \(c|q_B|^{1/2}\). On the remaining fixed annulus, the leading function is \(u/(1-u)^2\); its first and second logarithmic derivatives have no common zero. The small theta tails preserve the comparison, with the contact pole retained.

Since \(f(u_*)=f(u)+B_f(P_B(u_*)-P_B(u))\), (8)–(9) give
\[
\boxed{\max_{0\le j\le2}|D_u^jf(u)|
\ge e^{-CdY}|f(u_*)|,\qquad u\ne1.}
\tag{10}
\]
No upper bound for \(B_f\) is needed. A large coefficient enlarges the derivative jet. Near \(u=1\), the cleared function \((1-u)^2f(u)/u\) has the corresponding second-jet anchor in ordinary \(u\)-derivatives: its leading basis is \((1-u)^2/u\) and \(1\). This remains a scalar statement.

Combining (5) and (10),
\[
\boxed{\max_{0\le j\le2}
|D_u^je_{r_\psi}(B_\psi)|
\ge e^{-Cn_\psi\overline P}}
\tag{11}
\]
on every regular chart, without a cylinder-height loss.

## Actual regular hard minor

Differentiating an \(r\)-minor \(j\le2\) times replaces at most \(j\) columns by differentiated columns. The actual block derivative bound therefore gives
\[
|D_u^je_r(B)|
\le e^{Cn_\psi P}
\prod_{\ell=1}^{\max(r-j,0)}s_\ell(B),
\tag{12}
\]
where \(s_1\ge\cdots\) are singular values. The combinatorics of all minors cost \(e^{Cn_\psi\log(n_\psi+e)}\), already included.

For \(r_\psi\ge3\), (11)–(12) imply
\[
\prod_{\ell=1}^{r_\psi-2}s_\ell(B_\psi)
\ge e^{-Cn_\psi\overline P}.
\]
The exterior-power Frobenius bound then supplies an actual coordinate minor with
\[
\boxed{|\det D_{\psi,h}|\ge e^{-Cn_\psi\overline P},
\qquad \|D_{\psi,h}^{-1}\|\le e^{Cn_\psi\overline P}.}
\tag{13}
\]
For \(r_\psi\le2\), retain the whole block. Thus a block already containing \(k_\psi>0\) soft directions needs at most \(k_\psi+2\) retained directions. The hard product is bounded directly, rather than by raising an individual inverse to the block dimension.

A block containing no retained direction is treated more strongly. Its full determinant is nonzero at the node, so the exact divisor gives \(C_\psi f_B\). The actual branch values have finite-edge representatives \(|A_e|^{\pm1}\le e^{CP}\), hence normalized coordinates within \(e^{\pm CdP}\). The degree-two theta product for \(f_B\), normalized at the balanced node, has lower bound \(e^{-Cd\overline P}\) away from the complete end boxes. The root/parameter clearance is the one already proved in the source note; coalescing zeros are kept in one box. On the long neck the normalized factor is bounded below by its constant term. Thus the full block has (13) without an extra retained direction.

At most \(T\) blocks contain a retained mode. Therefore
\[
\boxed{\text{retained regular dimension}\le3T.}
\tag{14}
\]
Since \(\sum_\psi n_\psi=N-1\), the product of the chosen hard minors has inverse logarithm at most \(CN\overline P\). The complete source estimate, original frame factors, and local implicit-function theorem give
\[
\boxed{
|\mathcal A_{\rm hard}|\le|\mathcal Z_H|e^{CN\overline P},\qquad
\log^+\|D_{\rm hard}^{-1}\|
+\log^+\|\text{transition}\|\le CN\overline P.}
\tag{15}
\]
These are bounds on the complete regular locus and surrounding regular boundaries of merged end groups. A chosen minor can change between charts; its source, equation, and soft-coordinate transitions remain. No \(C_F\) or \(C_\psi\) is assumed nonzero in a block containing retained modes. This is not a hard-graph construction on every resolved end interior.

## Explicit simultaneous-contact ratio kernel

The [complete end chart](genus-two-end-estimate.md) includes the physical \((1,2,2)\) profile. In each original \(K\)-copy, fix the middle root at \(\alpha\) and write the endpoint deviations
\[
x_1=v,\quad x_2=vr,\qquad y_1=vs,\quad y_2=v\tau.
\tag{16}
\]
The two lower roots are at \(x_i\), the upper roots at \(2\alpha+y_j\). The actual endpoint-row units at the ramified contact are \(1/2\) and \(2\), and the middle unit is one. Every cross-copy/background unit at \(v=0\) depends only on the collapsed centers, not on \(r,s,\tau\).

The physical equations on that exceptional divisor are
\[
(1-s)(1-\tau)=2,\qquad (r-s)(r-\tau)=2r^2,
\]
\[
(s-1)(s-r)=2s^2,\qquad
(\tau-1)(\tau-r)=2\tau^2,\qquad
\left(\frac r{s\tau}\right)^2=1.
\tag{17}
\]
For generic \(r\), they have the exact one-parameter solution
\[
\boxed{s+\tau=-(1+r),\qquad s\tau=-r.}
\tag{18}
\]
The actual genus-two ratio limit is \(r=-1,s=i,\tau=-i\). The quadratic discriminant is nonzero there, so \(s(r),\tau(r)\) are holomorphic on a neighborhood. Equation (18) gives an analytic curve in the resolved physical target fiber.

Make (16) independently for all \(h\in K\). At \(v_h=0\), every original root position is independent of \(r_h\). All cross-copy and background rows consequently keep their known physical value. Thus the full resolved fiber contains
\[
\boxed{
\{v_h=0,\ s_h+\tau_h=-(1+r_h),\
s_h\tau_h=-r_h\}_{h\in K},
\qquad \dim_{\mathbb C}\ge M.}
\tag{19}
\]
The \(M\) vectors \(\partial_{r_h}\) are independent kernel vectors of the resolved logarithmic Bethe derivative. The common SU translation removes none: all original positions are fixed at \(v_h=0\). Finite Weyl, reference, and deck quotients preserve this dimension.

Consequently
\[
\boxed{\operatorname{corank}DG_{\rm resolved}\ge M=N/d.}
\tag{20}
\]
An ordinary constant-target hard implicit-function graph covering this stratum must retain at least \(M\) directions. If \(M\gg T\), a global \(O(T)\) ordinary hard graph cannot pass through it.

## Current qualification

The source has a compensating zero. In an ordinary projective chart the local top form contains \(v^3\) times a holomorphic coefficient; the nested charts keep that positive outer power after the complete scalar-pole cancellation. For all copies this gives \(\prod_hv_h^3\), with the proper-source modifications and finite Weyl grouping retained by the end theorem.

That vanishing is not a zero-current theorem. It must be compared with the complete transformed target equations, residual Jacobians, and first normal operation. A Weyl/saturation projector might reduce the effective current despite (20), but such a projector is an additional result. Finite grouping and on-divisor source values alone do not supply it. No generic vanishing argument is attempted here.

The obstruction is conditional on actual occurrence of a \((1,2,2)\) contact with \(M\) copies. Its realization at infinitely many ranks of the finally selected sequence has neither been proved nor excluded. Nontorsion flavour does not itself exclude it, and the current setup explicitly retains this end type. Equation (20) therefore blocks an unconditional ordinary transport argument from the existing hypotheses; it does not claim that every selected family has large excess or that this exceptional fiber has nonzero physical contribution.

The completed result is the quantitative regular-locus bound (15), with at most \(3T\) retained modes and explicit subquadratic cost, together with the resolved-end rank lower bound (20). A global complete-packet estimate still needs a quantitative exclusion of that exceptional case or a complete zero-target projector controlling its \(M\)-dimensional ratio fiber.
