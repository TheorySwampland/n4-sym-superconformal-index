# Scalar resolvent gluing and the contour distinction

Date: 2026-10-20. The scalar critical equation has an exact two-cut resolvent representation. At the fifth root, its two cuts are real translations of the eigenvalue arc by $\pm\pi/5$. This gives a useful distinction: a curved critical arc can remain separated from both of its scalar-pole translates while already being too wide to embed in an admissible common radial contour. Thus the product-contour obstruction does not imply the disappearance of the local critical solution.

The same scalar model was solved parametrically in terms of elliptic functions by Hoppe, Kazakov and Kostov, [*Dimensionally Reduced SYM$_4$ as Solvable Matrix Quantum Mechanics*](https://arxiv.org/abs/hep-th/9907058), §4 and Appendix A. Their paper explicitly leaves an equivalence of two integration prescriptions as an open question. Its local solution therefore does not supply the missing contour or noncancellation theorem here. The identities below are derived directly in this unit's normalization; no printed elliptic branch choice is imported.

## Exact normalization

Put

$$
q=e^{-B},\qquad \lambda=2c,
\qquad
K_q(u)=\frac{2-2\cos u}{1-2q\cos u+q^2}.
\tag{1}
$$

The scalar partition function used in this unit is

$$
\mathcal H_N^0(N^2c^2;q)
=\frac{(1-q)^{-N}}{N!}
\int\prod_{j=1}^N\frac{d\theta_j}{2\pi}\,
e^{N\lambda\sum_j\cos\theta_j}
\prod_{i<j}K_q(\theta_i-\theta_j).
\tag{2}
$$

For the circle prescription, the integral in the cited paper is exactly

$$
\mathcal Z_N(B,\lambda)
=q^{N(N-1)/2}(1-q)^N
\mathcal H_N^0(N^2c^2;q).
\tag{3}
$$

Indeed, for each ordered difference $u$,

$$
\frac{\sin(u/2)}{\sin((u+iB)/2)}
=q^{1/2}\frac{1-e^{iu}}{1-qe^{iu}}.
\tag{4}
$$

The unordered product of the two rational factors is $K_q(u)$. On $B=\beta/N^2-i\alpha$, $\alpha=2\pi/5$, the factor in (3) does not change the limiting real $N^2$ rate. It does change the complex phase, so it must be retained in a signed identity.

## Gluing identity

Let $d\rho$ be a normalized complex critical differential on a smooth arc $\Gamma$, and assume $\Gamma$ and its translates by $\pm iB$ are disjoint. The logarithmic derivative of the pair kernel is

$$
\frac{d}{du}\log K_q(u)
=\cot\frac u2
-\frac12\cot\frac{u+iB}{2}
-\frac12\cot\frac{u-iB}{2}.
\tag{5}
$$

Define

$$
W(z)=\frac12\int_\Gamma
\cot\frac{z-\theta}{2}\,d\rho(\theta).
\tag{6}
$$

The stationary equation and the Plemelj boundary values give

$$
\lambda\sin\theta
=W_+(\theta)+W_-(\theta)
-W(\theta+iB)-W(\theta-iB),
\qquad \theta\in\Gamma.
\tag{7}
$$

Now set

$$
\begin{aligned}
G(z)
&=-2\cos z
 +\frac{4i\sinh(B/2)}{\lambda}
 \bigl[W(z+iB/2)-W(z-iB/2)\bigr]\\
&=-2\cos z
-\frac{4\sinh^2(B/2)}{\lambda}
\int_\Gamma
\frac{d\rho(\theta)}{\cos(z-\theta)-\cosh(B/2)}.
\end{aligned}
\tag{8}
$$

The second line follows from the cotangent subtraction identity. The factor in the first line is $+4i\sinh(B/2)/\lambda$ in the convention (6); this sign can be checked without referring to an elliptic parametrization.

The two cuts of $G$ are $\Gamma+iB/2$ and $\Gamma-iB/2$. Pair their opposite boundary sides. Subtracting the values yields

$$
\begin{aligned}
G(\theta+iB/2)-G(\theta-iB/2)
&=4i\sinh(B/2)\sin\theta\\
&\quad+\frac{4i\sinh(B/2)}{\lambda}
\bigl[W(\theta+iB)+W(\theta-iB)
-W_+(\theta)-W_-(\theta)\bigr]\\
&=0.
\end{aligned}
\tag{9}
$$

Thus the critical equation identifies opposite sides of the shifted cuts. The normalization is still an independent condition:

$$
\frac1{2\pi i}\oint_\Gamma W(z)\,dz=1,
\tag{10}
$$

where the integration contour winds once positively around the eigenvalue arc and no translate. Equations (8)--(10) isolate the analytic continuation and period data needed by an elliptic approach. They do not choose which saddle contributes to (2).

## Cut separation versus contour nesting

At the exact fifth root, $B=-i\alpha$, so the two shifted cuts are

$$
\Gamma+\frac\alpha2,
\qquad
\Gamma-\frac\alpha2.
\tag{11}
$$

For a real interval $\Gamma=[-a,a]$, their first contact occurs at $a=\alpha/2$. For a curved arc $\theta(x)=u(x)+iv(x)$ whose imaginary coordinate $v$ is strictly monotone, however, the cuts in (11) cannot intersect: an intersection would require two points of $\Gamma$ to have the same imaginary coordinate and different real coordinates separated by $\alpha$. Strict monotonicity forbids this. This argument does not require the projected width $\max u-\min u$ to be smaller than $\alpha$.

The numerical physical branch in [finite-beta-scalar-critical-curve.md](finite-beta-scalar-critical-curve.md) has precisely this monotone profile at its sampled points. Its projected endpoint reaches $\operatorname{Re}a=\alpha/2$ at $y\simeq9.942841535$, while direct scalar-pole separations remain nonzero. These are numerical observations; strict monotonicity across the full parameter interval is not certified by that computation.

The common radial-contour requirement is stronger. The nesting argument of [finite-beta-scalar-contour-rigidity.md](finite-beta-scalar-contour-rigidity.md) forces an admissible radial graph to become fifth-root invariant as the regulator vanishes. A wide critical arc with different radial heights at angles separated by $\alpha$ violates that requirement even when its two translated spectral cuts remain disjoint. Conversely, the rigorously constructed short arc at $y=16$ in [finite-beta-complex-cut.md](finite-beta-complex-cut.md) can be extended to a fifth-root-invariant common contour.

Consequently, continuation of the local elliptic or singular-integral solution through the projected-width threshold would resolve neither the integration-cycle problem nor finite-rank cancellation. A use of that continuation in the relevant wide-arc band still needs an admissible contour construction, residue accounting, or another representation of the original integral. The radial-graph obstruction does not exclude non-star-shaped common contours or coupled cycles. The certified finite-rank values in [finite-beta-scalar-toda.md](finite-beta-scalar-toda.md) provide evidence about that integral independently of the local contour construction; they do not identify its large-rank cycle decomposition.
