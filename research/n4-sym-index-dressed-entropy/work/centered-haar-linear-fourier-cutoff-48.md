# Linear Fourier cutoff for the actual constrained correction

Date: 2026-10-27. Batch 48, baseline `410cdb5`. The exploration entry was reread in full. On every fixed compact part of the physical center cycle, the Fourier radius in the actual constrained Haar projection can be reduced from $\exp(O(N))$ to $O(N)$, with an arbitrarily prescribed error $e^{-\eta N^2}$. The existing Laurent degree cutoff, all its physical coefficients, and the coarea factor are retained.

The estimate controls the signed Fourier tail before taking its modulus. An eigenangle contour deformation supplies damping, while Haar repulsion suppresses the two regions where that damping vanishes. It applies even where the Hermitian part of the transported quadratic kernel has an eigenvalue above one. No Gaussian replacement, stable quadratic assumption, or finite-mode source truncation is made.

The remaining Fourier interval has length $O(N)$. Its signed value, and hence the complete compact correction, remain unresolved. The new derivation awaits separate review.

## The fixed physical projection

Use the complete normalized insertion $F_N(c;w)$ and the positive centered measure from [batch 47](centered-haar-finite-projection-47.md):

$$
d\sigma_N(w)=(N^2-|P_2(w)|^2)\delta^{(2)}(P_1(w))\,d\mu_N(w).
\tag{1}
$$

Fix $0\le r\le r_0<1$ on the complete physical center profile $c(r)$. The earlier explicit annulus gives constants $\rho>1$ and

$$
M_N=\exp(m_0+m_1N+m_2N^2)
\tag{2}
$$

such that $|F_N(c;w)|\le M_N$ whenever $\rho^{-1}\le|w_j|\le\rho$. The constants in (2) are the convergent complete-source products in that note, equation (7). They depend on $r_0$ and the fixed physical source, not on rank.

Write its Laurent coefficients as $a_\alpha(c)$, so

$$
|a_\alpha(c)|\le M_N\rho^{-|\alpha|_1}.
\tag{3}
$$

Keep the same balanced projection and degree cutoff as batch 47:

$$
P_{N,D}(c;w)=
\sum_{\substack{\sum_j\alpha_j=0\\|\alpha|_1\le2D}}
a_\alpha(c)w^\alpha,
\qquad D=D_N^{\mathrm{shape}}=O(N^2).
\tag{4}
$$

For a prescribed $\eta>0$, the cutoff there gives

$$
\sup_{r\le r_0}
\left|\int(F_N-P_{N,D})\,d\sigma_N\right|
\le\frac12e^{-\eta N^2}.
\tag{5}
$$

Set

$$
u=\frac12\log\rho>0,\qquad
S_v=\frac{v+1}{v-1},\qquad
\widehat M_N=M_NS_{\sqrt\rho}^{N}.
\tag{6}
$$

On the smaller annulus $e^{-u}\le|w_j|\le e^u$, equation (3) proves

$$
\boxed{|P_{N,D}(c;w)|\le\widehat M_N.}
\tag{7}
$$

This bound is uniform in $D$: sum $M_N(\rho e^{-u})^{-|\alpha|_1}$ over all integer multi-indices. In particular, the new Fourier estimate applies to the actual retained coefficient matrix without estimating its Schur change of basis. The balanced rotation average of the full $F_N$ satisfies the smaller bound $M_N$, so all results below also apply directly to the complete insertion.

## Two-cluster Haar estimate

The elementary positive integral needed for the contour estimate is

$$
Z_N^{(2)}(a)=\mathbb E_{\mathrm{CUE}(N)}
\exp\left[-aN\sum_{j=1}^N\sin^2\theta_j\right].
$$

For $a\ge\pi^2/4$,

$$
\boxed{Z_N^{(2)}(a)\le
\left(\frac{\pi^2}{2a}\right)^{N^2/4}.}
\tag{8}
$$

Here is a finite-rank proof. Divide the circle into the two half-circles centered at $0$ and $\pi$. In either half use the offset $x\in[-\pi/2,\pi/2]$. Then $\sin^2\theta\ge4x^2/\pi^2$. For particles in the same half-circle,

$$
|e^{ix_i}-e^{ix_j}|\le|x_i-x_j|,
$$

while every cross-half distance is at most two. If the two populations are $k$ and $l=N-k$, extend their offset integrals to the real line. With $b=4aN/\pi^2$, the Gaussian Vandermonde integral is

$$
\int_{\mathbb R^k}e^{-b\sum x_i^2}|\Delta(x)|^2\,dx
=k!\,\pi^{k/2}2^{-k(k-1)/2}b^{-k^2/2}
\prod_{j=0}^{k-1}j!.
\tag{9}
$$

It follows by writing the Vandermonde in monic Hermite polynomials, whose Gaussian squared norms are $\sqrt\pi\,2^{-j}j!$, and integrating the two determinants. Empty products have value one.

The population factor $\binom Nk$, the Haar factor $1/N!$, and the two factorials in (9) cancel. Put $q_k=k^2+l^2\ge N^2/2$ and use

$$
\prod_{j=0}^{k-1}j!\prod_{j=0}^{l-1}j!
\le N^{(q_k-N)/2},\qquad kl\le N^2/4.
$$

After collecting powers of two and $\pi$, the contribution of each population is at most

$$
(2\pi N)^{-N/2}2^{N^2/4}
\left(\frac{\pi^2}{4a}\right)^{q_k/2}.
$$

The base in the last power is at most one. Sum over the $N+1$ populations and use $(N+1)(2\pi N)^{-N/2}\le1$ to obtain (8). Thus the zero set of the damping potential does not remove its quadratic-rank gain: putting particles near either zero still incurs their mutual Haar repulsion.

## Deforming the actual Fourier integral

For any balanced insertion $P$ holomorphic on the smaller annulus, define

$$
\mathscr B_P(t)=\int_{U(N)}
(N^2-P_2P_{-2})P(U)
e^{it(P_1+P_{-1})/2}\,d\mu_N(U).
\tag{10}
$$

Deform each eigenangle by

$$
\theta_j\longmapsto\theta_j-iu\sin\theta_j.
\tag{11}
$$

The corresponding eigenvalue has modulus $e^{u\sin\theta_j}$, so the entire deformation stays in the smaller annulus. Its homotopy is pole-free. Periodicity cancels the sides of the angle rectangles, and the complete physical insertion is holomorphic throughout the product annulus. Hence the integral in (10) is unchanged.

The oscillatory factor acquires the modulus

$$
\exp\left[-t\sum_j\sin\theta_j\sinh(u\sin\theta_j)\right]
\le\exp\left[-tu\sum_j\sin^2\theta_j\right].
\tag{12}
$$

The Jacobian contributes at most $e^{Nu^2/2}$. For a pair of angles, put $x=(\theta_i-\theta_j)/2$. Since $|\sin\theta_i-\sin\theta_j|\le2|\sin x|$ and $\sinh(uv)\le v\sinh u$ for $0\le v\le1$,

$$
\frac{\left|\sin\left[x-\frac{iu}{2}
(\sin\theta_i-\sin\theta_j)\right]\right|^2}{\sin^2x}
\le\cosh^2u.
\tag{13}
$$

The quotient is understood continuously at collisions. The complete Vandermonde distortion is therefore at most $e^{N(N-1)u^2/2}$. Together with the Jacobian its cost is at most $e^{N^2u^2/2}$.

On the deformed contour,

$$
|N^2-P_2P_{-2}|\le N^2(1+e^{4u}).
$$

If $|P|\le\widehat M_N$ there, (8) and (12)--(13) prove the actual signed-transform bound

$$
\boxed{
|\mathscr B_P(t)|
\le N^2(1+e^{4u})\widehat M_Ne^{u^2N^2/2}
\left(\frac{\pi^2N}{2ut}\right)^{N^2/4},
\qquad t\ge\frac{\pi^2N}{4u}.
}
\tag{14}
$$

The cancellation in the original oscillatory integral is used through its contour deformation before the modulus is taken. A bound of the original integrand by its modulus would give no decay in $t$.

## Explicit linear cutoff and retained finite coefficients

For consistency with the previously established coarea inversion, take $N\ge7$. Set

$$
\nu_N=\frac{N^2}{4},\qquad
A_N=\frac{N^2(1+e^{4u})\widehat M_Ne^{u^2N^2/2}}
{2\pi(\nu_N-2)}.
\tag{15}
$$

The discarded part of the exact constrained Fourier integral obeys

$$
\boxed{
\left|\frac1{2\pi}\int_T^\infty t\mathscr B_P(t)\,dt\right|
\le A_N\left(\frac{\pi^2N}{2u}\right)^{\nu_N}
T^{2-\nu_N},\qquad T\ge\frac{\pi^2N}{4u}.
}
\tag{16}
$$

Choose the explicit radius

$$
\boxed{
T_N^{\mathrm{lin}}=
\max\left\{\frac{\pi^2N}{4u},
\left[2A_Ne^{\eta N^2}
\left(\frac{\pi^2N}{2u}\right)^{\nu_N}
\right]^{1/(\nu_N-2)}\right\}.
}
\tag{17}
$$

Then (16) is at most $e^{-\eta N^2}/2$. Equations (2) and (6) show directly that

$$
\boxed{T_N^{\mathrm{lin}}=O_{r_0,\eta}(N).}
\tag{18}
$$

Indeed, the logarithm in (17) is $\log N+O(1)$: its $O(N^2)$ source bound is divided by $\nu_N-2=\Theta(N^2)$. No numerical claim that the implicit constant is small is made, especially when $r_0$ is close to one.

Keep the exact coefficient matrix $\beta_{\lambda\mu}(c)$ from batch 47, obtained by expanding $(N^2-P_2P_{-2})P_{N,D}$ in Schur pairs. Define

$$
\mathcal T_N^{\mathrm{lin}}(c)=\frac1{2\pi}
\int_0^{T_N^{\mathrm{lin}}}t
\sum_{\lambda,\mu}\beta_{\lambda\mu}(c)
\det[J_{\lambda_i-\mu_j-i+j}(t)]_{i,j=1}^N\,dt.
\tag{19}
$$

Equations (5), (7), and (16)--(17) give

$$
\boxed{
\sup_{0\le r\le r_0}
\left|\int F_N(c(r);w)\,d\sigma_N(w)
-\mathcal T_N^{\mathrm{lin}}(c(r))\right|
\le e^{-\eta N^2}.
}
\tag{20}
$$

Thus the retained degree $D_N^{\mathrm{shape}}$, its complete physical coefficients, and the finite-rank determinant restrictions are unchanged. Only the unnecessary large Fourier interval is removed, with its signed contribution bounded explicitly. The finite Bessel/antiderivative module still has $N+2$ components.

## Consequence for the compact correction

Let $\Delta_N^{\mathrm{fin}}$ be the actual finite correction in [batch 47](compact-center-finite-rank-correction-47.md), with the same target exponent and compact radius. Replace only its old Fourier endpoint by (17), and call the result $\Delta_N^{\mathrm{lin}}$. Both projected shape functionals approximate the same exact coarea integral, and each Fourier error alone is at most $e^{-\eta N^2}/2$. Hence, with

$$
J_0=\sup_{0\le r\le1}|1+ir\psi'(r)|,
$$

their actual signed difference satisfies

$$
\boxed{
|\Delta_N^{\mathrm{fin}}-\Delta_N^{\mathrm{lin}}|
\le\pi J_0r_0^2e^{-\eta N^2}.
}
\tag{21}
$$

The same estimate holds for any fixed subinterval of the compact center range, using its smaller radial area. In particular, it controls the removed Fourier band throughout a middle annulus; it is not limited to a shrinking neighborhood of the origin.

Combining (20) with the existing actual outer-center bound and exact Gaussian endpoint gives the previous physical reduction with the new, linear Fourier cutoff:

$$
\boxed{
|R_N-1-\Delta_N^{\mathrm{lin}}|
\le(1+\pi J_0r_0^2)e^{-\eta N^2}
+|H(c(r_0)^2)|e^{-4r_0^2N^2/5}.
}
\tag{22}
$$

Here $H(x)=(1+x)/(1-x)+xa'(x)/a(x)$ is the known scalar Gaussian endpoint factor; the original complete profile and its batch-46 certificate are unchanged.

Equation (21) is a new signed estimate for a substantial part of the actual finite correction. Equation (22) leaves a finite Fourier interval of length $O(N)$ whose signed value is still open. The [lowest-wall calculation](physical-lowest-rank-wall-coefficient-48.md) supplies a complementary concrete limitation: an actual retained wall summand over the compact disk has only linear-rank decay and a rotating complex phase, so termwise quadratic suppression of all wall summands cannot be assumed. Neither result is a bound on the complete $\Delta_N^{\mathrm{lin}}$ or a proof of physical zero pressure. No old certificate was rerun and no new numerical computation was used.
