# A real-coercivity barrier before outer stationarity

Date: 2026-10-25. Batch 37. The complete-product conditional branch has a numerically resolved loss of real energy coercivity near

\[
s_{\mathrm c}\simeq0.76629089,
\qquad
g_{\mathrm c}\simeq3.317420484+1.693199909i,
\qquad
b_{\mathrm c}\simeq0.748038181-0.727581976i.
\tag{1}
\]

Here \(s\) is the outer-residual continuation parameter of [batch 33](finite-beta-one-cut-continuation-33.md), not a physical charge. The crossing occurs while the outer stationary residual remains nonzero and before the vector-zero contact. Thus the positive-real-gas mechanism certified at the batch-36 conditional core cannot simply be propagated along the observed branch to its proposed outer saddle.

The crossing location is a floating-point diagnostic, not an interval-certified theorem about an exact continued solution. A separate theorem below proves an actual neighborhood obstruction: any regular contour approaching the triangular support in the specified \(C^1\) sense has an indefinite conditional real Hessian, for every fixed finite Gaussian head and all sufficiently small original regulators. The theorem does not assume that the certified branch actually converges to that support.

## Complete conditional problem

Use the benchmark parameters

\[
\beta=\pi/\sqrt{15},\quad \gamma=\pi/5,\quad
p=e^{-\beta-i\gamma},\quad t_\delta=e^{2i\gamma-\delta},\quad
v_\delta=pe^{4i\gamma+\delta/2},\quad
b_{\mathrm v}=\gamma-i\beta.
\tag{2}
\]

The full pair factor is

\[
W_\delta(z)=
\frac{\Gamma_e(t_\delta z;p,p)\Gamma_e(t_\delta/z;p,p)
\Gamma_e(v_\delta z;p,p)^2\Gamma_e(v_\delta/z;p,p)^2}
{\Gamma_e(z;p,p)\Gamma_e(1/z;p,p)}.
\tag{3}
\]

For a fixed head \(M\), remove exactly the modes \(1\le m\le M\):

\[
W_{>M,\delta}(e^{id})=W_\delta(e^{id})
\exp\!\left[-2\sum_{m=1}^M c_m(\delta)\cos(md)\right],
\quad
c_m(\delta)=\frac{(1-t_\delta^m)(v_\delta^m-p^m)(2-v_\delta^m-p^m)}{m(1-p^m)^2}.
\tag{4}
\]

The finite exponential changes no divisor. A fixed external field is linear in the measure and contributes no measure Hessian. Therefore the conditional real Hessian is determined by the kernel \(\log|W_{>M,\delta}|\), with every higher mode retained in (3).

At \(M=1\), the numerical path satisfies

\[
\mathcal F(b,a;g,0)=0,
\qquad
g-c_1(0)\mu_1(b,a)=(1-s)R_0,
\qquad
R_0=0.009238392047275-0.385740227205211i.
\tag{5}
\]

At \(s=0\), the nearby exact solution is the [certified batch-36 core](finite-beta-correlated-newton-36.md). No exact global continuation theorem from that ball to (1) is claimed here.

## New spectral continuation

For each represented equilibrium, let \(\chi\) transport the real semicircle measure to its positive-mass contour. Write

\[
K_R(x,y)=2\log\left|\frac{\chi(x)-\chi(y)}{x-y}\right|
+\operatorname{Re}W_{\mathrm{reg},>1}(\chi(x)-\chi(y)),
\quad
D_{kl}=\frac{\sqrt{kl}}4(K_R)_{kl}.
\tag{6}
\]

The notation \(W_{\mathrm{reg},>1}\) in (6) means the complete additive regular logarithm after removing the ordinary coincidence square, as in [the batch-34 diagnostic](finite-beta-pulledback-coercivity-34.md). For a real zero-mass perturbation, \(y_k=2\nu[T_k]/\sqrt{k}\), the fluctuation energy is \(y^T(I-D)y\). Thus positivity of \(I-D\) is precisely the real coercivity used by the regular-core theorem; it is not the complex force Jacobian.

The [new script](finite-beta-outer-stability-37.py) first evaluates this quantity along the saved batch-33 continuation, without rerunning that continuation:

| \(s\) | Minimum real eigenvalue | Even-sector minimum | Odd-sector minimum |
| ---: | ---: | ---: | ---: |
| 0.20 | 0.274635084 | 0.274635084 | 0.384153231 |
| 0.40 | 0.190374851 | 0.190374851 | 0.320632783 |
| 0.60 | 0.094082136 | 0.094082136 | 0.246645481 |
| 0.80 | -0.021404124 | -0.021404124 | 0.153837388 |
| 0.85 | -0.055251009 | -0.055251009 | 0.124567192 |

The data are in [the stability output](finite-beta-outer-stability-37.json). The unstable direction preserves inversion symmetry; it cannot be excluded merely by restricting to the even equilibrium family.

The new local continuation resolves the transition using density basis 64, 128 semicircle nodes, and a 64-mode Hessian block. It then uses density basis 96, 256 nodes, and a 128-mode block at three new points:

| \(s\) | Refined minimum eigenvalue | Minimum in the first eight modes | Straight-cut relative force residual |
| ---: | ---: | ---: | ---: |
| 0.750000000 | 0.01000374835 | 0.01012530578 | \(1.21\times10^{-14}\) |
| 0.766290894 | \(-5.44\times10^{-9}\) | 0.00012428354 | \(1.11\times10^{-14}\) |
| 0.780000000 | -0.00858465212 | -0.00845965269 | \(8.86\times10^{-15}\) |

The two resolutions change the displayed minimum by at most \(2.9\times10^{-8}\); the sources change by less than \(3.8\times10^{-15}\). At \(s=0.78\), negativity is already present in an eight-mode test space, so resolving an infinite negative tail is unnecessary to identify this numerical instability. The positive endpoint of the bracket still requires an infinite-tail bound to become a theorem. Neither sign is interval-certified here.

At the approximate crossing,

\[
\begin{aligned}
g-c_1\mu_1&\simeq0.00215909635-0.09015100384i,\\
\frac{dg}{db}&\simeq-1.051227835-0.299168828i,\\
\frac{d(g-c_1\mu_1)}{dg}&\simeq0.864105326+0.681901573i.
\end{aligned}
\tag{7}
\]

The density/source linear system has condition number about 3.404. The sampled distance from the positive-mass contour difference to the nearest vector zero is 0.03605. The omitted-product logarithm bound is below \(7.9\times10^{-20}\). These are different diagnostics: the first two show no numerical force-map degeneracy, the third is only sampled geometric clearance, and the last controls product truncation alone. The straight-cut force residual does not itself certify the curved-contour transport or the exact infinite-dimensional solution.

The [crossing data](finite-beta-outer-stability-crossing-37.json) retain the represented densities, eigenvectors, response, and resolution information. Thus the observed barrier is a loss of the real comparison measure's stability, while the complex stationary equations remain numerically regular. No absence of a complex descending cycle follows.

## A complex shear across the soft mode

A targeted final calculation keeps the imaginary kernel as well as its real part. Write the complete complex Gaussian Hessian as

\[
H=I-D_R-iD_I.
\tag{7a}
\]

Let \(v\) be the normalized real eigenvector of \(I-D_R\) with the lowest eigenvalue, and split the real fluctuation space into \(\mathbb Rv\oplus v^\perp\). In this basis write

\[
H=\begin{pmatrix}a&h^T\\h&C\end{pmatrix},
\qquad
\sigma=a-h^TC^{-1}h
=\frac1{v^TH^{-1}v}.
\tag{7b}
\]

The [complex-stiffness output](finite-beta-outer-complex-stiffness-37.json), using the refined density and 256-node, 128-mode kernel, gives:

| \(s\) | Smallest singular value of \(H\) | \(\sigma\) | Real gap on \(v^\perp\) |
| ---: | ---: | --- | ---: |
| 0.766290894 | 0.311229548 | \(0.219113804-0.286467040i\) | 0.171668876 |
| 0.780000000 | 0.303627111 | \(0.210847481-0.282203590i\) | 0.164568265 |

The soft-direction quadratic coefficient \(a\) itself is approximately \(-0.008584652-0.213011190i\) in the second row. Integrating its coupling to the stable complement changes the effective coefficient to \(\sigma\), whose real part is positive. The phase is continued on the sampled grid before transformation; its maximum adjacent step is below 0.623 radians and its symmetry error below \(1.6\times10^{-14}\). These remain finite-block floating-point diagnostics, not a verified branch or infinite inverse.

The associated constructive algebra is exact. Define the complex shear

\[
S=\begin{pmatrix}1&0\\-C^{-1}h&I\end{pmatrix}.
\]

Then

\[
\boxed{\quad S^THS=\begin{pmatrix}\sigma&0\\0&C\end{pmatrix},
\qquad \det S=1.\quad}
\tag{7c}
\]

Whenever \(\operatorname{Re}C\ge\kappa I\) and \(\operatorname{Re}\sigma\ge\kappa_0>0\), the Gaussian on \(S\mathbb R^J\) is absolutely convergent with real gap at least \(\min(\kappa,\kappa_0)\) in the preimage coordinates. No additional scalar rotation is needed for the two displayed numerical blocks. This explicitly distinguishes the lost real product contour from a degenerate complex Gaussian.

There is a precise infinite-dimensional sufficient condition. On the real fluctuation Hilbert space, suppose

* \(D_R,D_I\) are real symmetric trace-class operators on a common parameter neighborhood;
* one continuous real unit vector \(v\) separates the only potentially unstable real mode, and the compression \(C\) obeys \(\operatorname{Re}C\ge\kappa I\) uniformly;
* the exact Schur coefficient in (7b) obeys \(\operatorname{Re}\sigma\ge\kappa_0>0\) uniformly.

Then \(C^{-1}\) is bounded, \(h\in\ell^2\), and (7c) defines a bounded invertible rank-one shear. Its inverse has the opposite off-diagonal block. The Fredholm determinant satisfies

\[
\det H=\sigma\det C\ne0,
\qquad \det S=1,
\tag{7d}
\]

and the transformed Gaussian has a uniformly accretive quadratic form. Indeed, the off-diagonal part of \(S-I\) is nilpotent of order two; the block multiplication proving (7c) remains valid for bounded operators, and the determinant identity follows by trace-class multiplicativity. Accretivity gives the inverse of \(C\) and its nonzero determinant. A square-root branch can then be followed continuously from the certified stable side. These are sufficient Gaussian operator conditions, not established properties of the exact branch at (1).

Lifting this Gaussian operation to the actual conditional integral requires a further, concrete transport theorem: construct a holomorphic deformation of the \(N\)-eigenvalue core whose induced linear-statistic fluctuation map tends to \(S\); keep the full product divisors separated; control its Jacobian and all terms beyond the quadratic action uniformly; and bound the finite-core boundary current. The deformation must connect to the already certified core cycle. Without these requirements, (7c) assigns a convergent Gaussian contour but does not identify a contribution of the original integral. The outer condition \(g=c_1\mu_1\), and the exterior/cap estimates for the full gauge cycle, remain separate even if this local shear is constructed.

## Original regulator

For \(\delta_N=\beta/N^2\), recompute the reference conditional solution at \(g_0(\delta_N)=c_1(\delta_N)-1/4\), and denote its residual by \(R_0(\delta_N)\). Continue to

\[
g-c_1(\delta_N)\mu_1=0.22R_0(\delta_N).
\tag{8}
\]

Thus the same \(s=0.78\) definition is used at each regulator, with its complete product and moving scalar poles.

| Regulator rank | Endpoint | Minimum real eigenvalue |
| ---: | --- | ---: |
| 20 | \(0.744407145-0.730304909i\) | -0.00851977110 |
| 50 | \(0.744470728-0.730277334i\) | -0.00857427012 |
| Limiting regulator | \(0.744482843-0.730272062i\) | -0.00858465212 |

The finite-regulator calculations use density basis 64, 192 nodes, and a 96-mode Hessian block; their straight-cut force residuals are below \(4.6\times10^{-11}\). The [collar data](finite-beta-outer-stability-collar-37.json) describe continuum equilibria at these original regulator values, not finite-rank matrix-integral evaluations. They show that the observed sign is not created by setting the regulator to zero before doing the calculation.

## A neighborhood obstruction theorem

The next statement is analytic and does not use the preceding eigenvalue calculations.

**Theorem.** Fix any finite head \(M\). There are \(\delta_*>0\) and \(\eta_*>0\) with the following property. Let an inversion-symmetric regular contour admit the angular parametrization

\[
\theta(s)=b_{\mathrm v}\psi(s),\qquad -1\le s\le1,
\qquad \psi(-s)=-\psi(s),\qquad
\|\psi-\mathrm{id}\|_{C^1}<\eta_*.
\tag{9}
\]

Assume its physical pair factor is free of noncoincidence divisors and that a proposed reference measure has a positive density on every compact interior subinterval. For every \(0\le\delta\le\delta_*\), the real conditional measure Hessian for (4) has both signs on admissible even zero-mass perturbations. Consequently this contour cannot support the strictly coercive real comparison model required by the batch-36 regular-core argument. The conclusion holds for \(\delta_N\) at every sufficiently large integer rank.

Only the contour on a fixed compact subset of \((-1,1)\) containing the test-function supports is needed in (9). Endpoint asymptotics and a uniform lower density bound are not required.

**Boundary witness.** At \(\psi(s)=s\), fold \(s=x+k\), \(0<x<1\), and write the density by its fold \(\rho\) and lift moment \(\kappa\). The complete real pair energy is exactly

\[
\mathcal E_\delta(\rho,\kappa)
=\frac12\iint K_\delta(x-y)\rho(x)\rho(y)\,dx\,dy
+\int\kappa(x)(r_\delta*\rho)(x)\,dx.
\tag{10}
\]

Here \(r_\delta(s)=\log|R_\delta(p^s)|\) is the full elliptic-period multiplier. The [folded-Hessian calculation](finite-beta-triangular-folded-hessian.md) proves that its convolution operator has infinite rank at \(\delta=0\). More explicitly, with \(\epsilon_0=e^{-\pi\sqrt{15}/2}\), every odd sine coefficient is

\[
b_m(0)=
\frac{2(-1)^{(m-1)/2}\epsilon_0^m
(1-\epsilon_0^{4m})(1+\epsilon_0^{2m})^2}
{m(1+\epsilon_0^{10m})}\ne0.
\tag{11}
\]

Choose real compactly supported smooth \(f,g\) with

\[
f(1-x)=f(x),\quad g(1-x)=-g(x),\quad \int f=0.
\tag{12}
\]

Let \(\nu_f\) have density \(f/2\) on each of the two branches, and let \(\nu_g\) have densities \(g,-g\). Both are even on \((-1,1)\). Impose that each variation has zero moments against \(p^{\pm ms}\), \(1\le m\le M\). These are finitely many real linear constraints. The convolution maps the symmetric cosine modes to antisymmetric sine modes, with infinitely many nonzero coefficients (11). Its bilinear form therefore cannot vanish on the product of the two constrained finite-codimensional spaces. Compactly supported approximations and fixed moment corrections preserve this fact. We may consequently choose fixed \(f,g\) satisfying all constraints such that

\[
B_0=\int g(x)(r_0*f)(x)\,dx\ne0.
\tag{13}
\]

On their two-dimensional span the full real Hessian is

\[
H_\delta=
\begin{pmatrix}A_\delta&B_\delta\\ B_\delta&0\end{pmatrix},
\qquad \det H_0=-B_0^2<0.
\tag{14}
\]

The finite-head subtraction contributes zero on this span because the selected moments vanish. Thus (14) is also the conditional Hessian. Uniform convergence of the multiplier expansion gives \(B_\delta\to B_0\) and continuity of \(A_\delta\); it is uniformly indefinite for sufficiently small \(\delta\). Fix unit coefficient vectors in this plane witnessing each sign, with a fixed nonzero margin.

**Continuity through the vector-zero limit.** The [exact divisor factorization](finite-beta-collinear-endpoint-current-33.md) gives, on a fixed neighborhood of the collinear difference interval,

\[
W_\delta(e^{id})=
d^2(d^2-b_{\mathrm v}^2)^2(d^2-4b_{\mathrm v}^2)^2G_\delta(d),
\tag{15}
\]

where \(G_\delta\) is holomorphic and nonzero, uniformly for \(0\le\delta\le\beta/4\). The finite head is another smooth, nonzero factor. For compactly supported bounded test densities, the logarithmic bilinear forms obey

\[
\left|B_{\psi,\delta}(u,v)-B_{\mathrm{id},\delta}(u,v)\right|
\le C_{u,v,M}\eta\,[1+|\log\eta|],
\qquad \eta=\|\psi-\mathrm{id}\|_{C^1},
\tag{16}
\]

uniformly in that regulator interval. To see this, the ordinary diagonal is controlled by the uniformly nonzero divided difference \((\psi(s)-\psi(t))/(s-t)\). For an internal zero, put \(h=\psi(s)-\psi(t)-1\). Outside \(|s-t-1|\le C\eta\), the difference of logarithms is bounded by \(C\eta/|s-t-1|\); its integral is \(O(\eta|\log\eta|)\). Inside that strip, \(\partial_t\operatorname{Re}h\) stays bounded away from zero, so the negative logarithmic singularity has uniformly integrable size \(O(\eta[1+|\log\eta|])\). The same argument treats the opposite zero. The endpoint differences \(\pm2\) stay separated on these compact test supports, and the \(G_\delta\) and finite-head terms change by \(O(\eta)\). This proves (16).

Push the fixed boundary test densities forward by (9). Their mass and parity remain exact. Their first moments need not stay zero, but the resulting finite-head Hessian correction tends continuously to its zero boundary value; it is already included in (16). For small \(\eta\), the two strict signs from (14) therefore persist. The positive interior reference density makes small multiples of each fixed signed test variation admissible in both directions. This proves the theorem.

## Consequence for the continuation strategy

The theorem strengthens the boundary isotropic-space observation: strict real stability fails in a whole neighborhood of the triangular geometry, rather than only at the singular endpoint. It applies to any fixed finite Gaussian head, so enlarging the conditioned prefix by a fixed amount cannot repair this particular continuation mechanism.

Together with [the exact triangular analytic obstruction](finite-beta-triangular-analytic-obstruction-37.md), it separates two failures that a successful bridge must address. A branch converging to the triangle loses the uniformly analytic one-cut representation, and its nearby real comparison Hessian is already indefinite. The numerical crossing in (1) identifies this second issue substantially before the sampled vector-zero distance vanishes. Complex force invertibility, real comparison stability, and physical outer stationarity are different conditions.

The remaining gap is exact continuation from the certified core to an actual outer stationary configuration, or a different construction of such a configuration, followed by signed cycle and remainder control. The present theorem does not exclude another smooth outer stationary point, does not prove that this branch reaches the triangle, and does not decide the exact signed coefficient-window entropy. A continuation based on complex steepest-descent coordinates could in principle cross the real-Hessian sign change; the current positive-real-core Gaussian theorem supplies no such step.

Reproduce only the new calculations with

~~~sh
uv run research/n4-sym-index-dressed-entropy/work/finite-beta-outer-stability-37.py
uv run research/n4-sym-index-dressed-entropy/work/finite-beta-outer-stability-37.py --locate
uv run research/n4-sym-index-dressed-entropy/work/finite-beta-outer-stability-37.py --collar
uv run research/n4-sym-index-dressed-entropy/work/finite-beta-outer-stability-37.py --complex
~~~

The script sets the numeric thread counts to one. All outputs are diagnostics unless explicitly identified as analytic deductions above; no unchanged batch-35 or batch-36 certificate was rerun.
