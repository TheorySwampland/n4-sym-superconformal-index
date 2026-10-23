# Analytic strain control before microscopic matching

Date: 2026-10-23. A periodic analytic displacement with small derivative changes the complete finite-rank Jacobian by a small relative energy form, even when the displacement itself is much larger than the particle spacing. The estimate is exact, applies to an arbitrary nondivisor array, and does not use its total variation or periodic cell structure. It also preserves every vector-divisor distance by a relative factor.

Poisson regularization of the necessary acoustic correction gives height \(O(M^{-2})\) and strain \(O(M^{-1/2})\) when its harmonic cutoff is \(K=e^{\sqrt M}\). This makes the correction compatible with microscopic divisor clearance and transfers any already established energy inverse. As an unconditional example, the complete Jacobian at the analytically deformed balanced folded grid is coercive at every rank, with Euclidean inverse norm below \(0.077\) for \(M\ge16\).

The estimate does not establish the missing inverse on the variable-cell microscopic complement. Nor does the continuum regularization estimate below assert a bound for the full discrete force. Those remain separate from the geometry and Jacobian comparison proved here. The new deduction awaits separate independent review.

## Intrinsic comparison energy

Fix any trace-zero nondivisor configuration \(r=(r_1,\ldots,r_N)\), with \(N\ge2\), and keep the original regulator \(\delta_N=\beta/N^2\). Define the positive symmetric edge weights

$$
a_{ij}(r)=\frac2N\sum_{m\in\mathbb Z}
\frac1{|r_i-r_j-m|^2},\qquad i\ne j,
\tag{1}
$$

and the real positive graph Laplacian

$$
(\mathcal A_r v)_i=\sum_{j\ne i}a_{ij}(r)(v_i-v_j).
\tag{2}
$$

It is strictly positive on \(\mathbf1^\perp\). Every norm and inverse involving \(\mathcal A_r^{\pm1/2}\) below is restricted to that trace-zero section. The energy is

$$
\langle v,\mathcal A_rv\rangle
=\sum_{i<j}a_{ij}(r)|v_i-v_j|^2.
\tag{3}
$$

This is the absolute edge comparison of the actual cotangent Jacobian. No ordering, real-part gap, or bound on microscopic cell condition numbers is needed to define it.

If \(|\operatorname{Im}(r_i-r_j)|\le Y\), choosing an integer nearest to the real part of each pair gives

$$
a_{ij}(r)\ge\frac2{N(1/4+Y^2)}.
$$

Since \(\sum_{i<j}|v_i-v_j|^2=N\|v\|_2^2\) on trace zero,

$$
\boxed{
\lambda_r:=\lambda_{\min}^+(\mathcal A_r)
\ge\frac2{1/4+Y^2}.
}
\tag{4}
$$

This lower bound is uniform in rank and independent of microscopic divisor clearance.

## Periodic analytic displacement

Let \(u\) be one-periodic and holomorphic on a horizontal strip containing every \(r_i\), and suppose

$$
\sup|u|\le U,\qquad \sup|u'|\le\kappa<1
\tag{5}
$$

there. Form the actual new physical positions

$$
\widetilde r_i=r_i+u(r_i)-\frac1N\sum_j u(r_j).
\tag{6}
$$

They have exact trace zero. For every integer \(m\), the segment from \(r_j+m\) to \(r_i\) lies in the same strip. Periodicity and integration along this segment imply

$$
|u(r_i)-u(r_j)|
\le\kappa|r_i-r_j-m|.
\tag{7}
$$

The geometric and Jacobian estimates below need only the pair-relative inequality (7) and a uniform displacement bound; holomorphy is one way to obtain them. In particular, let a complex-valued one-periodic function \(u\) on the real axis satisfy \(\sup_{x\in\mathbb R}|u(x)|\le U\) and \(\sup_{x\in\mathbb R}|u'(x)|\le\kappa\). The alternative displacement \(\delta_i=u(\operatorname{Re}r_i)\) obeys, for every integer image \(m\),

$$
|\delta_i-\delta_j|
\le\kappa|\operatorname{Re}r_i-\operatorname{Re}r_j-m|
\le\kappa|r_i-r_j-m|.
\tag{7a}
$$

Thus (8)–(19) also hold for \(\widetilde r_i=r_i+\delta_i-N^{-1}\sum_j\delta_j\), with the same source-domain requirement. Equal-real-part particles receive identical corrections. This statement compares the actual physical Jacobians at the two resulting configurations; it does not differentiate the real-argument placement rule as a holomorphic coordinate change.

Consequently

$$
\boxed{
|\widetilde r_i-\widetilde r_j-m|
\ge(1-\kappa)|r_i-r_j-m|.
}
\tag{8}
$$

The same guard holds along the straight interpolation in (6). In addition,

$$
\max_i|\operatorname{Im}\widetilde r_i|
\le\max_i|\operatorname{Im}r_i|+2U,
\qquad
W_1(\widetilde\mu_N,\mu_N)\le2U.
\tag{9}
$$

The comparison energies themselves satisfy the form inequalities

$$
(1+\kappa)^{-2}\mathcal A_r
\le\mathcal A_{\widetilde r}
\le(1-\kappa)^{-2}\mathcal A_r.
\tag{10}
$$

These assertions allow \(NU\) to diverge. In particular, an acoustic displacement of order \(M^{-2}\) need not fit inside a ball of radius \(N^{-1}\) to preserve the microscopic vector guard.

## Exact relative Jacobian estimate

The cotangent Jacobian has off-diagonal edge weight

$$
w_{ij}(r)=\frac2N\sum_{m\in\mathbb Z}
\frac1{(r_i-r_j-m)^2},
\tag{11}
$$

and negative row-sum diagonal. The partial fraction identity in (11) is exact at finite rank. Set

$$
\alpha(\kappa)=(1-\kappa)^{-2}-1.
\tag{12}
$$

For \(|z|\le\kappa\), the absolutely convergent power series for \((1+z)^{-2}\) gives
\(|(1+z)^{-2}-1|\le\alpha(\kappa)\). Applying (7) term by term yields

$$
|w_{ij}(\widetilde r)-w_{ij}(r)|
\le\alpha(\kappa)a_{ij}(r).
\tag{13}
$$

Both Jacobians retain their zero-row-sum edge structure. Thus Cauchy–Schwarz in (3) proves, for arbitrary trace-zero complex vectors \(v,z\),

$$
|\langle v,[J^{\cot}(\widetilde r)-J^{\cot}(r)]z\rangle|
\le\alpha(\kappa)
\langle v,\mathcal A_rv\rangle^{1/2}
\langle z,\mathcal A_rz\rangle^{1/2}.
$$

Equivalently,

$$
\boxed{
\left\|\mathcal A_r^{-1/2}
[J^{\cot}(\widetilde r)-J^{\cot}(r)]
\mathcal A_r^{-1/2}\right\|_2
\le\alpha(\kappa).
}
\tag{14}
$$

There is no factor of \(N\), total variation, or logarithm of rank in this bound. It compares the Jacobians in the original physical particle coordinates; it is not a pullback Hessian with unrecorded coordinate-chain-rule terms.

Retain the complete force

$$
F_\delta(s)=2\pi\cot\pi s+2\pi is+S_\delta(s),
\qquad S_\delta=h_\delta+s h_\delta'+v_\delta'.
\tag{15}
$$

Suppose the pair interpolation stays in a common source domain with
\(\sup|S_{\delta_N}''|\le B_2\). The source Jacobian is a complex symmetric normalized Laplacian. Its change has absolute row and column sums bounded by \(4B_2U\), hence Euclidean operator norm bounded by the same number. The Gaussian derivative is unchanged on trace zero. Therefore the actual complete physical Jacobians obey

$$
\boxed{
\left\|\mathcal A_r^{-1/2}
[J(\widetilde r)-J(r)]
\mathcal A_r^{-1/2}\right\|_2
\le\eta:=\alpha(\kappa)+\frac{4B_2U}{\lambda_r}.
}
\tag{16}
$$

Every modular mode and the original regulator occur in \(B_2\). No source Fourier truncation is used.

For example, the established complete-source coefficient bounds give \(B_2<20\) on \(|s|\le17/8\), \(|\operatorname{Im}s|\le1/16\). If the original array has pair size at most \(33/16\), pair height at most \(1/32\), and \(U\le0.085/M^2\), then for \(M\ge4\) the whole pair interpolation stays in this domain. Equation (4) gives the convenient consequence

$$
\boxed{\eta<\alpha(\kappa)+\frac{0.86}{M^2}.}
\tag{17}
$$

## Transfer of an inverse or a subspace estimate

Assume the actual base Jacobian is invertible and put

$$
K_r=\|\mathcal A_r^{1/2}J(r)^{-1}\mathcal A_r^{1/2}\|_2.
\tag{18}
$$

If \(K_r\eta<1\), the exact resolvent identity gives

$$
\boxed{
\|\mathcal A_r^{1/2}J(\widetilde r)^{-1}\mathcal A_r^{1/2}\|_2
\le\frac{K_r}{1-K_r\eta}.
}
\tag{19}
$$

The same perturbation norm applies after compression to any subspace in these energy coordinates, including a rank-dependent complement of a selected acoustic band. Thus an already proved complementary inverse or coercivity margin transfers under the identical condition. This observation does not supply that initial complementary inverse.

An unweighted maximum-norm inverse bound by itself does not furnish a rank-uniform \(K_r\): multiplying by \(\mathcal A_r^{1/2}\) can lose microscopic powers of rank. Equation (19) states precisely the energy estimate that is needed, instead of silently converting a periodic maximum-norm inverse into one for the staged array.

## Regularized acoustic correction

Use the complete acoustic symbol from [the triangular Jacobian calculation](finite-beta-triangular-acoustic-jacobian-32.md), at the original \(\delta_N\):

$$
\sigma_n=-4\pi^2n+2\pi i-4\pi inC_n+4\pi^2n^2V_n,
\qquad |\sigma_n|\ge0.99(4\pi^2n).
\tag{20}
$$

The necessary unsmoothed correction is identified in [the mesoscopic obstruction](finite-beta-mesoscopic-newton-obstruction-33.md). For a regularization parameter \(K\ge1\), define its Poisson regularization by

$$
u_{M,K}(z)=\sum_{k\ge1}
e^{-k/K}\frac{2i(1-kMC_{kM})}{kM\,\sigma_{kM}}
\sin(2\pi kMz).
\tag{21}
$$

This function is one-periodic and holomorphic on
\(|\operatorname{Im}z|<1/(2\pi MK)\). On the closed half-strip

$$
|\operatorname{Im}z|\le\frac1{4\pi MK},
\tag{22}
$$

the factor \(e^{-k/K}\) absorbs the exponential growth of sine and cosine. The exact coefficient bounds \(|nC_n|\le1.02/400\) and (20) yield

$$
\boxed{
\|u_{M,K}\|_\infty<\frac{0.085}{M^2},
\qquad
\|u_{M,K}'\|_\infty
<\frac{0.323\log(1+2K)}{M}.
}
\tag{23}
$$

For the first estimate use \(\sum k^{-2}=\pi^2/6\). For the second use
\(\sum e^{-k/(2K)}/k=-\log(1-e^{-1/(2K)})\le\log(1+2K)\). The numerical constants are enclosed in [the new scalar certificate](finite-beta-analytic-strain-stability-34.py) and [its result](finite-beta-analytic-strain-stability-34.json).

On the real axis the leading derivative has the regularized logarithm

$$
u_{M,K}'(x)
=\frac{i}{2\pi M}
\log\left(1-2e^{-1/K}\cos(2\pi Mx)+e^{-2/K}\right)
+\mathcal R_{M,K}(x),
\qquad
\|\mathcal R_{M,K}\|_\infty<\frac{0.1}{M^2}.
\tag{24}
$$

The remainder bound follows from the absolutely summable derivative remainder in the unsmoothed calculation; Poisson multiplication only decreases that sum. Formula (24) resolves the boundary logarithm on width of order \((MK)^{-1}\).

In particular, choose

$$
\boxed{K=e^{\sqrt M}.}
\tag{25}
$$

Then \(U=O(M^{-2})\), \(\kappa=O(M^{-1/2})\), and \(\eta=O(M^{-1/2})\) in (17). If the base microscopic array has height \(H_N\le N^{-1+o(1)}\) and uses the existing slow stage choice \(M\log M\le\log N\), then \(Me^{\sqrt M}=N^{o(1)}\). Hence (22) contains every base particle for all sufficiently large ranks. The resulting array has

$$
\max_i|\operatorname{Im}\widetilde r_i|
\le H_N+\frac{0.17}{M^2},
\qquad
d_{\rm vector}(\widetilde r)
\ge(1-O(M^{-1/2}))d_{\rm vector}(r).
\tag{26}
$$

Its empirical measure has the same triangular limit whenever the base array does. A uniform bound for (18) would transfer its full inverse through this acoustic adjustment. More generally, the transfer holds whenever \(K_r\eta\to0\); this is an explicit remaining condition, not a consequence of the slow stage choice alone.

The analytic strip in (22) is an input domain for the one-time map (6). Its image can have larger imaginary height. No iteration of the same Fourier map on that image is presumed.

## Regularization error in the continuum model

For completeness, the difference from the unsmoothed corrector on the real circle satisfies

$$
\|u_M-u_{M,K}\|_\infty
<\frac{0.052[1+\log(2K)]}{M^2K}.
\tag{27}
$$

Indeed,
\(\sum_{k\ge1}(1-e^{-k/K})/k^2\le[1+\log(2K)]/K\), by integrating \(-\log(1-e^{-t})\) between zero and \(1/K\).

Let the continuum acoustic operator act with multiplier \(\sigma_{|n|}\), and let its coarse sawtooth force have the coefficients specified in the mesoscopic obstruction. After applying (21), the residual coefficients are the original ones multiplied by \(1-e^{-k/K}\). Parseval and

$$
\sum_{k\ge1}\frac{(1-e^{-k/K})^2}{k^2}
\le\frac{2\log2}{K}
\tag{28}
$$

give

$$
\boxed{
\|f_M+\mathcal L_{\rm ac}u_{M,K}\|_{L^2(\mathbb R/\mathbb Z)}
<\frac{1.67}{M\sqrt K}.
}
\tag{29}
$$

To prove (28), differentiate its left side as a function of \(t=1/K\); the derivative is \(2\log(1+e^{-t})\le2\log2\), and the expression vanishes at zero. Equation (29) concerns the defined continuum acoustic model. It does not discard the finite-rank optical response or establish a complete-force residual estimate.

## An unconditional nonperiodic all-rank example

Take the actual [balanced binary lift of the uniform folded grid](finite-beta-balanced-fold-linear-step.md), with its trace exactly centered, and apply (6) using \(u_{M,e^{\sqrt M}}\), \(M\ge16\). The resulting geometry is an analytically deformed folded grid with the retained nonconstant lift word. No repetition of a fixed rational microscopic cell is assumed.

At the real starting grid, the comparison Laplacian in (2) is exactly the positive cotangent Laplacian, whose nonzero eigenvalues are

$$
\frac{4\pi^2m(N-m)}N,
\qquad1\le m<N.
$$

Thus \(\lambda_r\ge2\pi^2\) for every \(N\ge2\). The Gaussian part is purely imaginary, while the complete source has Euclidean operator norm at most its established row bound \(2.26\). Therefore (14) and (16) imply

$$
\begin{aligned}
-\operatorname{Re}\langle v,J(\widetilde r)v\rangle
\ge\left[
1-\frac{2.26}{2\pi^2}
-\alpha(\kappa)-\frac{80U}{2\pi^2}
\right]\langle v,\mathcal A_rv\rangle.
\end{aligned}
\tag{30}
$$

The complete source interpolation lies in the tube used for \(B_2<20\): its original pairs have size below two and zero imaginary part, and \(2U<0.000665\) when \(M\ge16\). The function \(M^{-1}\log(1+2e^{\sqrt M})\) decreases: with \(t=\sqrt M\), the numerator of its derivative has the sign of \(2te^t/(1+2e^t)-2\log(1+2e^t)<-t\). Thus the worst displayed constants occur at \(M=16\). Arb arithmetic encloses

$$
\kappa<0.094927,
\qquad
1-\frac{2.26}{2\pi^2}-\alpha(\kappa)-\frac{80U}{2\pi^2}
>0.6633945.
$$

Consequently this actual complete Jacobian satisfies

$$
\boxed{
-\operatorname{Re}\langle v,J(\widetilde r)v\rangle
\ge0.66\langle v,\mathcal A_rv\rangle,
\qquad
\|J(\widetilde r)^{-1}\|_{2\to2}<0.077,
\quad N\ge2,\ M\ge16.
}
\tag{31}
$$

The sharper inverse number in (31) uses the enclosed coefficient \(0.6633945\), rather than rounding it down to \(0.66\). This is a uniform inverse for a fully interacting deformed configuration, retaining all physical source modes and the regulator at every integer rank.

The same coercivity gives the intrinsic energy inverse
\(\|\mathcal A_r^{1/2}J(\widetilde r)^{-1}\mathcal A_r^{1/2}\|_2<1.508\). This directly supplies the norm used in (19), without converting an unweighted maximum-norm estimate.

The balanced starting grid still has an order-one microscopic force. Equation (31) is not a stationarity claim, and it does not replace the rational-cell matching construction. It demonstrates that the required mesoscopic height is compatible with an actual all-rank global Jacobian estimate when the appropriate energy comparison is available. For the staged variable-cell array, establishing that energy inverse on its remaining microscopic and interface complement is the unresolved input.
