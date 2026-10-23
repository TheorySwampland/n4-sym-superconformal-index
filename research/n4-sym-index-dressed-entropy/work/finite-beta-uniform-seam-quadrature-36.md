# Uniform acoustic control through the seam

Date: 2026-10-23. The cotangent quadrature defect of the exact coarse contour obeys a uniform inverse-label bound throughout a fixed seam neighborhood. This extends the fixed-label endpoint calculation to every growing label range and overlaps the existing bulk estimate. With a sufficiently slowly growing cutoff of the bounded half-lattice correction, the maximum acoustic defect tends to zero over the whole seam region.

The argument concerns the acoustic cotangent discretization. It does not remove the color-dependent optical force or produce an exact finite-rank critical point. The original regulator and complete smooth modular source are retained. The deduction awaits separate independent review.

The inputs are [the coarse contour](finite-beta-exact-coarse-contour-correction-34.md), [its endpoint defect and bounded inner inverse](finite-beta-endpoint-quadrature-inner-correction-35.md), [the translated seam guard](finite-beta-seam-clearance-optical-scale-35.md), and [the bulk construction](finite-beta-coarse-cell-bulk-matching-35.md).

## Uniform quadrature theorem

Fix a coarse stage \(M\). Let \(Y_N\) be the periodically extended coarse cumulative inverse, retaining \(\delta_N=\beta/N^2\). The proof also permits the compact interior detours used in the bulk construction, provided they retain its established nondivisor chord bound and are unchanged in a fixed neighborhood of each seam. All constants below may depend on the fixed stage and chosen detour.

Use one period of the translated uniform grid
\[
t_j=\frac{j+\nu}{K}\pmod1,\qquad 0<\nu<1.
\tag{1}
\]
For a grid point \(t\), define
\[
\begin{aligned}
\Delta_{K,\nu}(t)
={}&\frac1K\sum_{t_j\ne t}
2\pi\cot\pi(Y_N(t)-Y_N(t_j))\\
&-\operatorname{PV}\int_0^1
2\pi\cot\pi(Y_N(t)-Y_N(s))\,ds.
\end{aligned}
\tag{2}
\]
The principal value is symmetric in the parameter at \(s=t\). Write
\[
d(t)=\operatorname{dist}(t,\mathbb Z).
\]
There are constants \(C_M\) and \(K_M\), independent of the grid phase, such that
\[
\boxed{
|\Delta_{K,\nu}(t)|
\le\frac{C_M}{K\,d(t)}
}
\tag{3}
\]
for every grid point away from a seam and every sufficiently large \(K\).

In signed seam labels \(a=Kt\in\mathbb Z+\nu\), this becomes
\[
\boxed{
|\Delta_{K,\nu}(a/K)|\le\frac{C_M}{|a|},
\qquad 0<|a|\le\eta_MK,
}
\tag{4}
\]
for some fixed \(\eta_M>0\). The same constant works at every seam of the fixed stage after taking a finite maximum. In particular, for any \(A_K\to\infty\) with \(A_K\le\eta_MK\),
\[
\sup_{A_K\le|a|\le\eta_MK}
|\Delta_{K,\nu}(a/K)|\le\frac{C_M}{A_K}\longrightarrow0.
\tag{5}
\]
This includes polynomial label ranges and the entire overlap up to \(t=(\log K)^{-6}\). No endpoint expansion uniform up to such large labels is required.

The constant in (3) is independent of \(\nu\). The bound itself correctly worsens when a point is arbitrarily close to a seam: a phase approaching zero does not supply a phase-independent lower bound on \(|a|\).

## Density estimates used in the proof

Suppress the subscript \(N\). Near the left endpoint,
\[
\rho(z)=c\log z+d_0+O_M(z^2\log z),
\qquad
c=-\frac{i\gamma}{\pi}\ne0.
\]
The complete-source estimates at fixed stage are uniform in the original regulators. Put
\[
P(t)=\frac1{Y'(t)}=\rho(Y(t)),
\qquad
\psi(t)=\frac{t}{Y(t)},
\qquad
e(t)=P(t)-\psi(t).
\tag{6}
\]
The endpoint normal form gives, after choosing a sufficiently small fixed \(\eta_M\),
\[
\begin{gathered}
|e(t)|\le C_M,\qquad |t\psi'(t)|\le C_M,\\
|\psi(t)|+|P(t)|\asymp_M1+\log(1/t),\\
|\psi(t)-\psi(s)|\le C_M|\log(t/s)|,
\qquad 0<t,s\le\eta_M.
\end{gathered}
\tag{7}
\]
For example,
\[
t\psi'(t)=\psi(t)\frac{e(t)}{P(t)},
\]
and \(e(t)\to c\). The derivative estimates needed near a target are
\[
\begin{aligned}
|Y'(t)|&\asymp_M[1+\log(1/t)]^{-1},\\
|Y''(t)|&\le\frac{C_M}{t[1+\log(1/t)]^2},\\
|Y'''(t)|&\le\frac{C_M}{t^2[1+\log(1/t)]^2}.
\end{aligned}
\tag{8}
\]
These follow by differentiating \(Y'=1/\rho(Y)\). Reflection gives the signed extension \(Y(-t)=-Y(t)\) in a seam neighborhood, so \(Y'\) is even there.

The logarithmic scale is effectively scalar in this small neighborhood: \(\psi(t)/(c\log t)\to1\). Thus its complex phase remains in a fixed cone, and ratios at comparable positive parameters are uniformly close to the corresponding real ratios. This supplies the denominator comparisons below. Away from the seam, the compact chord guard supplies them directly.

## Pole subtraction and total variation

At a target \(t\), subtract the exact parameter-circle singularity:
\[
R_t(s)
=2\pi\cot\pi(Y(t)-Y(s))
-2\pi P(t)\cot\pi(t-s).
\tag{9}
\]
Its removable value is
\[
R_t(t)=\frac{Y''(t)}{Y'(t)^2}.
\tag{10}
\]
The decisive estimate is
\[
\boxed{
|R_t(t)|+\operatorname{TV}(R_t)
\le\frac{C_M}{d(t)}.
}
\tag{11}
\]
Here total variation is on one parameter circle. In particular, no factor \(\log K\) occurs in this bound.

It suffices to prove (11) for \(0<t<\eta_M/4\). The diagonal estimate follows immediately from (8). For the derivative estimate, first replace \(2\pi\cot\pi z\) by its rational singular part \(2/z\) in the fixed seam neighborhood. Its regular remainder and the remote compact region will be estimated at the end. The derivative of the rational difference is
\[
2\left[
\frac{Y'(s)}{(Y(t)-Y(s))^2}
-\frac{P(t)}{(t-s)^2}
\right].
\tag{12}
\]

Near the target, \(t/2\le s\le2t\), Taylor's formula with integral remainder gives
\[
Y(s)-Y(t)=Y'(t)(s-t)[1+(s-t)A_t(s)],
\]
where, by (8),
\[
|A_t(s)|\le\frac{C_M}{t[1+\log(1/t)]},
\qquad
|A_t'(s)|\le\frac{C_M}{t^2[1+\log(1/t)]}.
\]
Hence
\[
\frac1{Y(s)-Y(t)}-\frac{P(t)}{s-t}
=-\frac{P(t)A_t(s)}{1+(s-t)A_t(s)}
\]
has derivative bounded by \(C_M/t^2\). The integral of (12) over this region is therefore \(O_M(t^{-1})\). The same estimate holds on the reflected comparable region \(-2t\le s\le-t/2\), using the nonsingular plus denominators.

For \(0<s<t/2\), put \(u=s/t\), \(A=\psi(s)\), \(B=\psi(t)\). The bracket in (12), after multiplication by \(t^2\), is
\[
B\left[
\frac{B/(A+e(s))}{(1-uB/A)^2}
-\frac{1+e(t)/B}{(1-u)^2}
\right].
\tag{13}
\]
The denominators are uniformly bounded away from zero. Equations (7) imply
\[
\begin{aligned}
|B|\,\left|1-\frac{B}{A+e(s)}\right|
&\le C_M[1+\log(t/s)],\\
|B|\,u\left|1-\frac BA\right|
&\le C_Mu\log(t/s).
\end{aligned}
\]
It follows that
\[
|R_t'(s)|
\le\frac{C_M}{t^2}[1+\log(t/s)]
\qquad(0<s<t/2)
\tag{14}
\]
for the singular comparison. Its integral is \(O_M(t^{-1})\). The negative interval \(-t/2<s<0\) has the same estimate with the corresponding plus denominators.

For \(s>2t\), write \(r=t/s\), \(A=\psi(s)\), \(B=\psi(t)\). The bracket in (12), multiplied by \(s^2\), is
\[
\frac{A^2/P(s)}{(1-rA/B)^2}
-\frac{P(t)}{(1-r)^2}.
\tag{15}
\]
Keep the subtraction before estimating. The algebraic identity
\[
\frac{A^2}{P(s)}
=A-e(s)+\frac{e(s)^2}{P(s)}
\]
and (7) give
\[
\left|\frac{A^2}{P(s)}-P(t)\right|
\le C_M[1+\log(s/t)].
\]
The change between the two denominator factors costs at most
\[
C_M|P(t)|r|A/B-1|
\le C_Mr\log(s/t).
\]
After decreasing the seam neighborhood if necessary, the denominators are uniformly separated; a fixed comparable interval can alternatively be included in the preceding Taylor region. Thus
\[
|R_t'(s)|
\le\frac{C_M}{s^2}[1+\log(s/t)]
\qquad(2t<s<\eta_M).
\tag{16}
\]
The integral is again \(O_M(t^{-1})\). The same argument applies at negative \(s\), with plus denominators.

Finally, the analytic remainder
\[
2\pi\cot\pi z-\frac2z
\]
has bounded derivatives on the small seam domain. Its contribution to total variation is at most
\[
C_M[1+|P(t)|]=O_M(1+\log(1/t)).
\]
The part of the circle outside the fixed seam neighborhood obeys this same estimate by compact separation from the integer poles and bounded contour derivatives. Since \(1+\log(1/t)\le C/t\), these terms fit inside (11).

## Uniform-grid quadrature

For every translated uniform grid, independently of its phase,
\[
\frac1K\sum_{t_j\ne t}2\pi\cot\pi(t-t_j)=0,
\qquad
\operatorname{PV}\int_0^1 2\pi\cot\pi(t-s)\,ds=0.
\]
Therefore the exact identity is
\[
\Delta_{K,\nu}(t)
=\left[\frac1K\sum_jR_t(t_j)-\int_0^1R_t(s)\,ds\right]
-\frac1K R_t(t).
\tag{17}
\]
Each node can be taken as the center of a circular interval of length \(1/K\), even when the grid is not centered at the seam. The bounded-variation quadrature inequality gives
\[
\left|\frac1K\sum_jR_t(t_j)-\int_0^1R_t(s)\,ds\right|
\le\frac{\operatorname{TV}(R_t)}K.
\]
Equation (11) proves (3).

This proof also explains why the self-value term cannot be dropped. It has exactly the size \(1/(K\,d(t))\) near the seam and produces part of the nonzero fixed-label limit found in batch 35.

## Maximum acoustic defect after the midpoint correction

Now take the midpoint phase \(\nu=1/2\). Let \(H\) and \(h\) be the profiles from the endpoint theorem:
\[
\mathcal Lh=-H,\qquad
\|h\|_\infty<\infty,\qquad
|H(a)|\le\frac{C}{1+|a|},
\]
where
\[
(\mathcal Lh)(a)
=\sum_{b\ne a}\frac{h(a)-h(b)}{(a-b)^2}.
\]
The profile \(h\) is odd and tends to opposite quarter-shifts.

There exists a nondecreasing cutoff radius \(R_K\to\infty\), with
\[
R_K\le(\log K)^{1/4},
\tag{18}
\]
such that the corrected coordinates
\[
\boxed{
\widetilde Y_a
=Y(a/K)+\frac{C_N}{K\Lambda_K^2}
h(a)\chi(a/R_K),
\qquad C_N=-\frac{i\pi}{\gamma_N},
}
\tag{19}
\]
satisfy
\[
\boxed{
\sup_{0<|a|\le\eta_MK}
\left|
\frac1K\sum_{b\ne a}
2\pi\cot\pi(\widetilde Y_a-\widetilde Y_b)
-\operatorname{PV}\int_0^1
2\pi\cot\pi(Y(a/K)-Y(s))\,ds
\right|
\longrightarrow0.
}
\tag{20}
\]
Here \(\chi\) is an even smooth cutoff equal to one on \([-1,1]\) and zero outside \([-2,2]\), and
\[
\Lambda_K=\log K+\log\log K+O_M(1)
\]
uses the actual regulated contour. Equation (20) is a maximum over all seam particles, not merely a fixed-label limit.

The cutoff in (18) is chosen by a diagonal threshold argument. No asserted polynomial rate for \(R_K\) is needed. The same construction works for every sufficiently large integer \(K\), rather than a selected subsequence.

To prove this, first fix a radius \(R\). The endpoint theorem gives convergence at every fixed label to
\[
-\frac2{C_N}\bigl[H+\mathcal L(h\chi_R)\bigr],
\qquad \chi_R(a)=\chi(a/R).
\tag{21}
\]
The convergence is uniform on any fixed finite set of labels and uniform over the original regulators at this stage.

The limiting residual is uniformly small when \(R\) is large. Directly,
\[
\mathcal L(h\chi_R)(a)
=\chi_R(a)\mathcal Lh(a)
+\sum_{b\ne a}
\frac{h(b)[\chi_R(a)-\chi_R(b)]}{(a-b)^2}.
\]
Since
\[
|\chi_R(a)-\chi_R(b)|
\le C\min\{|a-b|/R,1\},
\]
boundedness of \(h\) gives
\[
\boxed{
\sup_a|H(a)+\mathcal L(h\chi_R)(a)|
\le C\frac{\log(2R)}R.
}
\tag{22}
\]
Indeed the uncut part \((1-\chi_R)H\) is \(O(R^{-1})\), and the commutator is bounded by
\[
C\|h\|_\infty
\sum_{n\ne0}\frac{\min(|n|/R,1)}{n^2}
=O(\log(2R)/R).
\]
This controls both the inner set and the cutoff annulus.

For targets outside a fixed sufficiently large multiple \(A_MR\), the correction is identically zero at the target. The original acoustic defect is at most \(C_M/|a|\) by (4). The displaced points lie in \(|b|\le2R\). The endpoint comparisons give
\[
|Y(a/K)-Y(b/K)|
\ge c_M\frac{|C_N|\,|a|}{K[1+\log(K/|a|)]}.
\]
Consequently their total nonlinear cotangent effect is bounded, for large \(K\), by
\[
C_M\frac{R}{a^2}
\left(\frac{1+\log(K/|a|)}{|\Lambda_K|}\right)^2
\le C_M\frac{R}{a^2}.
\tag{23}
\]
The compact remote part gives a smaller contribution. Thus the corrected defect outside this multiple of \(R\) is uniformly \(O_M(R^{-1})\), including labels growing proportionally to \(K\) within the fixed seam neighborhood.

For each fixed \(R\), the remaining set \(|a|\le A_MR\) is finite. Apply the uniform fixed-label nonlinear convergence there, then choose a rank threshold above which its error is at most \(R^{-1}\). Increase these thresholds so that \(R\le(\log K)^{1/4}\) at each step. Let \(R_K\) be the resulting nondecreasing integer staircase. Equations (21)–(23) prove (20).

The local and global vector guard survives. The maximum displacement in (19) is
\[
O_M((K\log^2K)^{-1}),
\]
whereas the uncorrected minimum gap is \(\asymp_M(K\log K)^{-1}\). Thus the relative change is \(O_M((\log K)^{-1})\). Common trace recentering does not affect any force or pair difference.

This proof uses the actual nonlinear cotangent sum. On the finite inner set its quadratic remainder is the one controlled in the endpoint theorem; outside it, the displacement-to-chord ratio in (23) tends uniformly to zero. No full-array inverse is assumed.

## Direct physical grid and all-integer rank

The same total-variation proof applies directly to the full folded contour
\[
\Phi_M(u)=\frac{p+Y(Mu-p)}M,
\qquad p=\lfloor Mu\rfloor,
\qquad \Phi_M(u+1)=\Phi_M(u)+1.
\]
For a target \(u\), subtract
\[
\frac{2\pi}{\Phi_M'(u)}\cot\pi(u-v)
\]
from the actual physical cotangent kernel. Its uniform-grid sum and principal-value integral again vanish exactly. Near the target seam, the change of variable \(t=M(u-p/M)\) gives precisely (6)–(16); the other seams are remote from the target and their bounded first derivative suffices for the variation estimate.

Write \(d_M(u)=\min_{p\in\mathbb Z}|u-p/M|\). For the actual \(N\)-point global mass grid, with any nondivisor offset, the physical cotangent quadrature defect therefore satisfies
\[
\boxed{
|\Delta_N^{\rm physical}(u)|
\le\frac{C_M}{N\,d_M(u)}.
}
\tag{24}
\]
This argument does not require \(M\mid N\), identical per-block grid phases, or the cotangent replica identity. Integer lift colors leave the physical cotangent kernel unchanged. In the local label \(a=N(u-p/M)\), the right side is \(C_M/|a|\), exactly as in (4).

## Phase catalog

The uniform estimate (3) is valid for every phase \(0<\nu<1\). A fixed-stage global mass-grid offset can keep every seam phase a definite distance from zero for every integer particle count.

For the global grid
\[
u_j=\frac{j+\alpha_M}{N},
\qquad
\alpha_M=\frac1{2M},
\]
the signed labels relative to seam \(p/M\) are
\[
j+\alpha_M-\frac{Np}{M}.
\]
Their fractional parts belong to the finite catalog
\[
\boxed{
\nu_p\in
\left\{\frac1{2M},\frac3{2M},\ldots,\frac{2M-1}{2M}\right\}.
}
\tag{25}
\]
Every phase is at least \(1/(2M)\) from either integer endpoint. Relative to the midpoint grid, this changes each mass coordinate by at most \(1/(2N)\), and the corresponding physical position by \(O_M(N^{-1})\), because the coarse map has bounded derivative.

Thus near-zero phases are avoidable at every integer \(N\). Formula (25) does not imply that the bounded midpoint profile \(h\) can be reused for a different phase. The appropriate phase-dependent endpoint equation has its own inverse; generic phases can require logarithmic growth of that inverse. The uniform quadrature results (3) and (24), and the outer estimate (5), apply to the entire catalog without alteration.

More generally, the cutoff argument above applies to a phase-dependent profile satisfying
\[
\mathcal Lh_\nu=-H_\nu,\qquad
|H_\nu(a)|\le\frac{C_\nu}{1+|a|},\qquad
|h_\nu(a)|\le C_\nu\log(2+|a|),
\]
together with a uniform logarithmic difference bound
\[
|h_\nu(a+n)-h_\nu(a)|\le C_\nu\log(2+|n|).
\]
Its cutoff commutator costs \(O_\nu(\log^2(2R)/R)\), and its outer effect costs \(O_\nu(R\log(2R)/a^2)\). A sufficiently slow diagonal cutoff still gives a vanishing maximum defect, with \(\log R_K/\log K\to0\) preserving the gap. This is a transfer statement; the construction of the nonmidpoint inverse is a separate input.

## Complete source and overlap with the bulk

All source estimates use the original \(\delta_N\). At a fixed stage, normal convergence bounds every required derivative of the complete smooth source on the protected strip. Ordinary quadrature and bounded color discrepancy therefore give a uniform \(O_M(K^{-1})\) error, and the correction (19) changes the smooth force by at most
\[
O_M((K\log^2K)^{-1}).
\tag{26}
\]
These errors vanish in maximum norm. They do not alter the singular estimate or conceal an omitted modular harmonic.

The existing bulk theorem starts at \(d(t)\ge(\log N)^{-6}\). Since this tends to zero, it eventually lies inside the fixed neighborhood in (4). On its seam-side overlap,
\[
K\,d(t)\ge K(\log N)^{-6}\longrightarrow\infty,
\]
so (3) already gives a vanishing uncorrected acoustic defect there. The inner correction has support at \(d(t)\le2R_K/K\), far inside that overlap scale.

The acoustic discretization therefore has a complete maximum-norm route: correct the first slowly growing set of labels, use the inverse-label estimate on the rest of the seam, and use the established bulk estimate farther away. Matching the optical correction across these same regions remains an additional step. This note does not infer exact stationarity, a global Newton inverse, or physical-cycle incidence from the acoustic result.
