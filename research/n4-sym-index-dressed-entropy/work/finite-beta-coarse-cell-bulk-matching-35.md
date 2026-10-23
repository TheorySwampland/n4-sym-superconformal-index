# Optical matching on the corrected coarse contour

Date: 2026-10-23. The varying-coupling continuation theorem yields actual finite-particle arrays with the prescribed rational color densities, the corrected coarse contour, and optical cancellation throughout the bulk of each stage. For every fixed stage and every positive tolerance, their complete normalized mean force is eventually below that tolerance, up to an explicitly vanishing remainder. No denominator subsequence is needed.

The construction retains every physical source mode at \(\delta_N\), exact trace zero, a vector-divisor guard of order \(1/(N\log N)\) at fixed stage, and the triangular limit under slow stage growth. Its maximum force is not proved to vanish. The seam correction and a global inverse remain necessary for a nonlinear critical-point theorem. The new deduction awaits separate independent review.

The inputs are the [coarse contour and cell continuation](finite-beta-varying-coupling-cell-continuation-35.md), the [seam geometry](finite-beta-seam-clearance-optical-scale-35.md), and the [original optical matching identity](finite-beta-acoustic-microcell-assembly-34.md). The [strip theorem](finite-beta-cell-imaginary-axis-strip-35.md) gives additional local seam control, but its real-interval global coercivity is not applied to the complex contour here.

## Fixed-stage statement

Fix \(M\ge8\), and put

\[
L=4M,\qquad
x_p=\frac{p+1/2}{M},\qquad
n_p=2(2M-2p-1),\qquad k_p=2(2p+1).
\tag{1}
\]

Let \(\zeta>0\). The contour-detour theorem supplies, for every sufficiently large integer \(N\), a positive coarse law with one-period contour \(v_N(t)\), such that

\[
v_N(1-t)=1-v_N(t),\qquad
\|\overline f[v_N]\|_\infty\le\zeta,
\qquad
\max_t|\operatorname{Im}v_N(t)|\le\frac2M.
\tag{2}
\]

The adjustment is supported away from the seams, and the original logarithmic endpoint contour is unchanged there. The source and matching coupling are recomputed from this actual adjusted law at \(\delta_N\). For each \(p\), choose a closed nondegenerate cell family along that coupling path. Use centered logarithmic positions

\[
q_{p,s,N}(t),\qquad 0\le s<L,
\qquad\sum_s q_{p,s,N}(t)=0,
\tag{3}
\]

and fixed lift labels \(\epsilon_{p,s}\in\{0,1\}\), with exactly \(k_p\) labels equal to one. Number the positions at zero coupling so that

\[
q_{p,s,N}(0)=q_{p,s,N}(1)=s-\frac{L-1}{2}=:q_s^0.
\tag{4}
\]

The color word in (4) may depend on \(p\). The position set is always the same uniform polygon. The cell families and all their compact-interior derivatives are bounded uniformly for sufficiently large \(N\). At both seams, holomorphy in coupling and the logarithmic coupling scale give

\[
q_{p,s,N}(t)-q_s^0
=O_M\!\left(\frac1{1+|\log d_t|}\right),
\qquad d_t=\min(t,1-t).
\tag{5}
\]

All fixed orders of their derivatives on \([\eta,1-\eta]\) grow at most as a fixed power of \(\eta^{-1}\) and \(1+|\log\eta|\). The implicit constants may depend on the chosen detour and stage; no uniform bound as \(M\to\infty\) is assumed.

There are actual arrays \(r^{(N)}\in\mathbb C^N\), for all sufficiently large integer \(N\), and constants \(c_M,C_M,A_M>0\), such that

\[
\begin{gathered}
\sum_i r_i^{(N)}=0,\qquad
\max_i|\operatorname{Im}r_i^{(N)}|
\le\frac2{M^2}+\frac{C_M}{N},\\
\operatorname{dist}(r_i^{(N)}-r_j^{(N)},\mathbb Z)
\ge\frac{c_M}{N[1+M^{-1}\log N]}
\quad(i\ne j),
\end{gathered}
\tag{6}
\]

and their complete physical forces satisfy

\[
\boxed{
\frac1N\sum_i|f_{N,i}(r^{(N)})|
\le\zeta
+\frac{C_M}{(\log N)^4}
+C_MN^{-1/3}(\log N)^{A_M}.
}
\tag{7}
\]

Their transport distance from the adjusted coarse law is at most \(C_M/N\). Bounds (6)–(7) are stagewise qualitative estimates with an explicit dependence on the rank. They do not assert an effective size for \(C_M\) or the starting rank.

## Placement and integer remainder

Use the global mass grid

\[
u_j=\frac{j+1/2}{N},\qquad0\le j<N,
\]

and the periodic folded contour

\[
\Phi_N(u)=\frac{p+v_N(t)}M,
\qquad p=\lfloor Mu\rfloor,\quad t=Mu-p.
\tag{8}
\]

In each stage interval, partition consecutive mass-grid sites into complete groups of length \(L\), leaving fewer than \(2L\) sites adjacent to its endpoints. For a complete group, let \(u_c\) be the mean of its mass coordinates and \(t_c=Mu_c-p\). Its folded particle coordinates are

\[
\boxed{
R_{c,s}
=\Phi_N(u_c)
+\frac{v_N'(t_c)}Nq_{p,s,N}(t_c).
}
\tag{9}
\]

The actual lift is \(R_{c,s}-\epsilon_{p,s}\). Place each leftover site at \(\Phi_N(u_j)\) with either lift, and finally subtract the average of all actual lifts. There are only \(O_M(1)\) leftover sites. Their precise lift choices change the transport and trace estimates by \(O_M(N^{-1})\), and they are included in the force cap below.

Each complete group has the correct color proportion \(k_p/L=x_p\). The map \(\Phi_N\) has a bounded derivative, and the cell positions in (3) are bounded. Matching each group to its corresponding coarse mass interval therefore proves

\[
W_1(\mu_N,\nu_{M,N})\le\frac{C_M}{N}.
\tag{10}
\]

The coarse trace is zero, so the final trace correction is also \(O_M(N^{-1})\). It does not change any pair difference. This proves the height and transport assertions and handles every integer rank without requiring \(ML\mid N\).

## Pair clearance

There are two elementary local comparisons.

On a compact interior part of a stage, sufficiently close groups are small variations of the same frozen periodic cell, scaled by \(v_N'(t_c)/N\). Its pair differences modulo \(L\) are bounded away from zero by the continuation theorem. The derivative \(v_N'\) is nonzero there. For groups separated by sufficiently many cell lengths, the coarse chord dominates the bounded microscopic offsets in (9).

Near a seam, (5) makes (9) a small relative perturbation of the ordinary contour quantiles. The linearization error for those quantiles also has relative size \(O_M(1/|\log d_t|)\), including the first complete group: the endpoint expansion gives

\[
v_N'(t)=O_M(|\log t|^{-1}),\qquad
v_N''(t)=O_M(t^{-1}|\log t|^{-2}).
\tag{11}
\]

For a group a bounded number of mass spacings from the seam, Taylor's integral remainder in (9), divided by the local quantile gap, is \(O_M(1/\log N)\). Farther from the seam it is smaller than a constant times the group width divided by \(t|\log t|\). The color-cell correction divided by that gap is controlled by (5). The same argument applies across two neighboring stages because both endpoint position sets in (4) are uniform and the coarse endpoint tangent agrees under reflection. Leftover quantile sites obey the same comparison.

The seam theorem supplies a lower bound for every translated coarse chord, not merely for its real projection. In a sufficiently small fixed seam neighborhood its tangents lie in a fixed acute cone about their limiting direction. Summing the preceding adjacent-gap perturbations therefore preserves that chord bound. On the remaining compact set, the first local comparison applies.

Combining these comparisons gives a useful stronger form of (6). Let \(d_{ij}\) be the circular distance between the original mass labels, so \(d_{ij}\) is an integer multiple of \(1/N\). Then, after decreasing \(c_M\),

\[
\boxed{
\operatorname{dist}(R_i-R_j,\mathbb Z)
\ge
\frac{c_M d_{ij}}
{1+M^{-1}\log(2/d_{ij})}.
}
\tag{12}
\]

For pairs only a bounded number of cell lengths apart, the frozen-cell minimum supplies the constant in (12); for all more distant pairs, the coarse chord supplies it. Smooth variation allows the same constants throughout the intermediate overlap. The bounded logarithmic branch coordinates can alter the required number of nearby cell lengths, but that number is fixed at each stage. Taking \(d_{ij}\ge1/N\) proves (6).

## Complete force cap

The cotangent is bounded by a constant plus a constant divided by the distance to its integer poles on the fixed source tube. Equation (12), and the fact that at most two mass labels have each circular distance \(m/N\), give

\[
\begin{aligned}
\frac1N\sum_{j\ne i}
|\cot\pi(R_i-R_j)|
&\le C_M
\sum_{m=1}^{\lfloor N/2\rfloor}
\frac{1+M^{-1}\log(2N/m)}m\\
&\le C_M(1+\log N)^2.
\end{aligned}
\tag{13}
\]

The Gaussian and complete modular source are uniformly bounded on the same fixed tube. The trace shift is bounded as well. Hence

\[
\boxed{\max_i|f_{N,i}|\le C_M(1+\log N)^2.}
\tag{14}
\]

No cancellation is used in this cap. Its purpose is to control the small fraction of particles near the seams, rather than to provide a maximum-norm stationarity estimate.

## Bulk force matching

Set

\[
\eta_N=(\log N)^{-6},\qquad h_N=N^{-1/3}.
\tag{15}
\]

Consider a particle belonging to a complete cell whose center satisfies \(t_c\in[\eta_N,1-\eta_N]\). Derivatives of the contour and the frozen cell family on this region are bounded by a fixed power of \(\log N\). Separate interactions at mass-label distance \(h_N\), moving the cutoff to a cell boundary if necessary.

Inside this window, replace the actual array by the infinite periodic frozen cell at \(t_c\), with tangent \(a=v_N'(t_c)\). Taylor expansion gives a coordinate error of order

\[
C_M(\log N)^{A_M}
\left(\frac{|m|+1}{N^2}+\frac{m^2}{N^2}\right)
\]

at label offset \(m\). The frozen pair guard controls the derivative of each singular kernel. After the force normalization \(1/N\) and summation over \(|m|\le Nh_N\), its total contribution is bounded by

\[
C_M(\log N)^{A_M}
\left(h_N+\frac{\log N}{N}\right).
\tag{16}
\]

Replacing the physical cotangent by its rational singular part in this local window gives a smaller error of the same type. The tail of the frozen lattice differs from the corresponding symmetric continuum principal value by at most \(C_M(\log N)^{A_M}/(Nh_N)\). This follows by pairing the positive and negative cell translates; the leading \(1/m\) terms cancel, and the remaining tail is \(O(m^{-2})\). The displacement of the evaluation particle within its cell changes the cutoff contribution by the same bound.

Outside the window, the kernel is smooth. The transport estimate (10), the lower chord bound, and a derivative bound at distance \(h_N\) give an error at most

\[
\frac{C_M(\log N)^{A_M}}{Nh_N^2}.
\tag{17}
\]

The source terms require no singular splitting. Their empirical-to-coarse difference is \(O_M(N^{-1})\), retaining all modes. The trace correction contributes the same order.

The infinite frozen rational sum at the selected particle is exactly

\[
\frac{2\pi}{aL}
\sum_{s'\ne s}
\cot\frac{\pi(q_{p,s}-q_{p,s'})}{L}
=-\frac{2\pi i\lambda(t_c)}a
(x_p-\epsilon_{p,s}).
\tag{18}
\]

The self-color term in the periodic rational sum is understood by symmetric summation; its nonzero translates cancel.

At the same folded position the smooth force differs from its conditional color average by

\[
[2\pi i+\omega(t_c)](x_p-\epsilon_{p,s}).
\tag{19}
\]

The exact matching relation \(\lambda=F a\), with \(F=1+\omega/(2\pi i)\), cancels (18) and (19). What remains is the coarse conditional averaged force in (2), plus the errors (16)–(17). With (15), this proves the actual particle estimate

\[
\boxed{
|f_{N,i}|
\le\zeta+C_MN^{-1/3}(\log N)^{A_M}
}
\tag{20}
\]

throughout this bulk set. This is an optical force cancellation on actual finite coordinates, rather than an identity only for tested force moments.

## Mean force and slow stage growth

The excluded seam set contains at most \(2\eta_NN+O_M(1)\) particles. Multiplying this fraction by (14), and using (20) for the remaining particles, proves (7).

Choose any sequence \(\zeta_M\downarrow0\), and choose each contour detour small enough to meet it. Every fixed stage has a finite starting rank and finite constants in (6)–(7). A sufficiently slow, nondecreasing stage function \(M(N)\to\infty\) can therefore ensure simultaneously that

\[
\frac1N\sum_i|f_{N,i}|\longrightarrow0,
\qquad
\max_i|\operatorname{Im}r_i|\longrightarrow0,
\qquad
\mu_N\Longrightarrow(1-|r|)\mathbf1_{[-1,1]}dr,
\tag{21}
\]

while every stage-dependent clearance and coordinate constant is \(N^{o(1)}\). In particular the vector guard can be retained as \(N^{-1-o(1)}\). This diagonal choice applies to every sufficiently large integer \(N\), because the construction already includes all integer remainders.

The earlier flat coarse array also had a vanishing mean force after slow stage growth. The new point is that its retained mesoscopic acoustic defect has been removed before matching, and the individual bulk optical terms cancel against the corrected varying density. The remaining force is an arbitrarily small coarse detour error plus an explicit discretization and seam remainder at each fixed stage.

No inverse estimate for this entire complex array is proved here. In particular, the local strip-cell inverse cannot be transferred as an unrotated Hermitian coercivity bound after multiplication by the varying complex tangent \(v_N'\). A phase-sensitive global complement estimate, sharper seam control for maximum-norm Newton, and original-cycle incidence remain open.

The separate [endpoint quadrature correction](finite-beta-endpoint-quadrature-inner-correction-35.md) and [infinite optical join](finite-beta-infinite-optical-join-35.md) identify the local seam corrections omitted from the cap (14). Their fixed-index conclusions do not yet replace that cap uniformly over all particles in the seam region.
