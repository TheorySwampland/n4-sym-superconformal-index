# Formal stability at the fifth-root onset

Date: 2026-10-18. This note computes the formal phase and radius Hessians exactly at the finite-temperature onset $s=2$. The formal saddle is a strict local phase maximum with a substantial complex Gaussian margin. These statements do not extend the exact-index pressure theorem to this temperature: that extension still requires control of the compact oscillatory integral and the rest of the phase torus. The computations below are exact algebraic identities and await independent review.

## Coordinate

Use the independent additive potentials $v=(\Delta_1,\Delta_2,\Delta_3,\sigma)$ and set

$$
\tau=\Delta_1+\Delta_2+\Delta_3-\sigma-1,
\qquad
F(v)=-\frac{\pi i\Delta_1\Delta_2\Delta_3}{\sigma\tau}.
\tag{1}
$$

The $s=2$ onset from [plateau-approach.md](plateau-approach.md) is

$$
\beta=\frac\pi{\sqrt{15}},\qquad
v_*=
\left(
\frac15,
\frac3{10}+\frac{i}{2\sqrt{15}},
\frac3{10}+\frac{i}{2\sqrt{15}},
-\frac1{10}+\frac{i}{2\sqrt{15}}
\right).
\tag{2}
$$

In particular $\sigma_* =\tau_*$, the first scalar phase is $e^{2\pi i/5}$, and the independent logarithmic radii are $(0,\beta,\beta,\beta)$. Direct substitution and differentiation give

$$
F(v_*)=\frac\pi{10}(\sqrt{15}+7i),
\qquad
\frac{\nabla_vF(v_*)}{2\pi i}=(4,3,3,0).
\tag{3}
$$

Thus the formal pressure is $P_*=\pi\sqrt{15}/10=1.21673360279208\ldots$, and its stationary charge is the intended onset $\alpha_0=(4,3,3,0)$.

## Phase Hessian

Physical phases are $\theta=2\pi\operatorname{Re}v$. Write

$$
H=-\frac{F_{vv}(v_*)}{4\pi^2}=R+iJ.
\tag{4}
$$

The real and imaginary parts are

$$
R=\frac{\sqrt{15}}{32\pi}
\begin{pmatrix}
160&120&120&-60\\
120&120&105&-60\\
120&105&120&-60\\
-60&-60&-60&120
\end{pmatrix},
\qquad
J=\frac1{32\pi}
\begin{pmatrix}
-480&-480&-480&60\\
-480&-360&-375&60\\
-480&-375&-360&60\\
60&60&60&-120
\end{pmatrix}.
\tag{5}
$$

The four leading principal minors of $R$ are, respectively,

$$
\frac{5\sqrt{15}}\pi,
\qquad
\frac{1125}{16\pi^2},
\qquad
\frac{50625\sqrt{15}}{1024\pi^3},
\qquad
\frac{132890625}{65536\pi^4}.
\tag{6}
$$

All are positive, so $R$ is positive definite. The real formal action therefore has a strict local maximum in all four phase directions. This is a finite-temperature conclusion; no small-$\beta$ remainder is used.

The complex determinant and the Gaussian cancellation ratio are

$$
\det H=\frac{1265625}{256\pi^4},
\qquad
\kappa_4=
\left(\frac{\det R}{|\det H|}\right)^{1/2}
=\frac{\sqrt{105}}{16}=0.640434\ldots.
\tag{7}
$$

Fixing the scalar phase leaves the last three coordinates. Denote the corresponding principal blocks by $H_3,R_3$. Their determinants are

$$
\det H_3=\frac{3375(11\sqrt{15}-45i)}{256\pi^3},
\qquad
\det R_3=\frac{556875\sqrt{15}}{4096\pi^3},
\tag{8}
$$

and hence

$$
\kappa_3=
\left(\frac{\det R_3}{|\det H_3|}\right)^{1/2}
=\frac{\sqrt{165}}{16}=0.802827\ldots.
\tag{9}
$$

These positive ratios show that the formal Gaussian extraction itself has no degeneracy at the benchmark. They do not bound the error of replacing the actual index amplitude by its formal Gaussian amplitude.

## Radius Hessian

Let $w=2\pi i v=-b+i\theta$ denote the four independent logarithmic fugacities. By (4), $F_{ww}(w_*)=H$. The implicit function theorem gives a local phase maximum $\theta_*(b)$ and a local formal pressure $P(b)=\operatorname{Re}F(-b+i\theta_*(b))$ near $b_*=(0,\beta,\beta,\beta)$, including its formal extension to a negative first radius.

Differentiating the phase-stationarity equations gives

$$
\nabla_bP(b_*)=-\alpha_0,
\qquad
D_b^2P(b_*)=R+JR^{-1}J.
\tag{10}
$$

The second matrix is exactly

$$
D_b^2P(b_*)=
\frac{\sqrt{15}}\pi
\begin{pmatrix}
72/7&52/7&52/7&-2\\
52/7&50/7&93/14&-2\\
52/7&93/14&50/7&-2\\
-2&-2&-2&4
\end{pmatrix}.
\tag{11}
$$

It is positive definite because $R$ is positive definite and $JR^{-1}J$ is positive semidefinite. Its full determinant and its transverse principal determinant are

$$
\det D_b^2P(b_*)=\frac{84375}{7\pi^4},
\qquad
\det D_{b_{\rm tr}}^2P(b_*)
=\frac{2475\sqrt{15}}{7\pi^3}>0.
\tag{12}
$$

Thus the local formal map from three transverse radii and one scalar dressing parameter to the four independent charges has full rank at this onset. This removes a local geometric degeneracy as a possible explanation for the finite-temperature analytic obstruction. It does not establish global geometric support or the signed coefficient lower bound.

## Analytic scope

The established small-temperature argument requires a compact source estimate and suppression outside the dominant compact core. At $s=2$, the existing individual-moment completion method has a concrete width incompatibility: a core avoiding the first scalar wall has halfwidth $D<1/10$, whereas its extreme zero-FI Gaussian moment is close to its completed value only beyond $D>4/15$ in the large-rank limit. The exact derivation and the general onset threshold are recorded in [finite-beta-compact.md](finite-beta-compact.md).

Consequently (3)–(12) identify a stable formal benchmark rather than a proof of the finite-temperature index asymptotic. The width obstruction concerns the current sufficient moment estimate. Large individual moment errors alone do not determine the determinant or the signed index, so they also do not refute that asymptotic.
