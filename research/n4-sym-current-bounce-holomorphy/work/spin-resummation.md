# Sectorial continuation from complex spin

The small disk of convergence of a retarded OPE need not obstruct the selected bounce corridor. This note gives a conditional Sommerfeld–Watson representation that continues an even-spin family into a sector of positive real time. It accommodates logarithmically growing twist, provided the exact coefficients admit a controlled interpolation in complex spin. The required interpolation and the sum over all families have not been established for the exact finite-coupling planar current.

The fixed-twist alternative in [the thermal large-spin calculation](large-spin-thermal.md) is stronger when its Mellin representation is available: it sums the family by an elementary integral kernel. The theorem here treats moving trajectories.

## Exact interpolation hypothesis

Set \(\beta=1\), and suppose a separated even-spin contribution to the positive-time retarded germ has, near \(0<u<1/2\), the exact convergent representation

\[
R^{\mathrm{fam}}_\lambda(u)
=u^{-3}\sum_{n=N_\lambda}^{\infty}
(-1)^n(4u^2)^n H_\lambda(n,u).
\tag{1}
\]

The factor \((-1)^n\) is the even-spin part of the commutator discontinuity: for \(J=2n\), \(\Delta=J+\tau(J)\),

\[
\sin\pi(\Delta/2-3)
=(-1)^n\sin\pi(\tau(J)/2-3).
\]

The coefficient \(H_\lambda\) includes the remaining twist dependence, the causal integration weight, and the current tensor coefficient. All powers of \(u\) use the branch \(-\pi/2<\arg u<\pi/2\).

Assume that \(H_\lambda(s,u)\) is jointly holomorphic for \(s\) in an open neighborhood of

\[
\operatorname{Re}s\geq c_\lambda:=N_\lambda-\frac12
\]

and for \(u\) in the right half-plane. For every compact \(K\) in that half-plane and every \(\delta>0\), suppose

\[
|H_\lambda(s,u)|
\leq A_{\lambda,K,\delta}(1+|s|)^{p_{\lambda,K,\delta}}
\exp\!\left(\delta\max\{\operatorname{Re}s,0\}
+\kappa_\lambda|\operatorname{Im}s|\right),
\qquad u\in K,
\tag{2}
\]

where \(0\leq\kappa_\lambda<\pi\). The constants and the finite spin cutoff may depend on coupling. Condition (2) is subexponential growth in the positive real-spin direction and a specified exponential bound vertically. It is a condition on an exact interpolation, not a choice of an arbitrary interpolation through known coefficients.

## Contour representation

For

\[
|\arg u|<\frac{\pi-\kappa_\lambda}{2},
\tag{3}
\]

define

\[
\mathcal R_\lambda(u)
=-\frac{u^{-3}}{2i}
\int_{c_\lambda-i\infty}^{c_\lambda+i\infty}
\frac{H_\lambda(s,u)(4u^2)^s}{\sin\pi s}\,ds.
\tag{4}
\]

Here \(\log(4u^2)=\log4+2\log u\). On the vertical line, the absolute value of the integrand has the bound, up to a polynomial factor,

\[
\exp\!\left[-\left(\pi-\kappa_\lambda
-2|\arg u|\right)|\operatorname{Im}s|\right].
\]

Thus (4) converges normally on compact subsets of the sector (3), and is holomorphic there.

For sufficiently small \(u\) in that sector, close a finite vertical contour to the right. Choose the right boundary at a half-integer real part. The residues at \(s=n\geq N_\lambda\) of \(1/\sin\pi s\) are \((-1)^n/\pi\). The vertical segment is oriented upward, so closing to the right is clockwise; this accounts for the minus sign in (4). First send the horizontal boundaries to infinity using the vertical decay estimate, and then send the right boundary to infinity. The factor \(|4u^2|^{\operatorname{Re}s}\) beats (2), choosing \(\delta<-\log|4u^2|\). The right boundary vanishes and the residue sum is exactly (1).

The identity theorem therefore identifies (4) as the continuation of the original family. Within this single trajectory, a finite set of omitted low-spin contributions can be added separately when their own continuations are controlled. For the complete theory, finitely many omitted spin values can still contain infinitely many operator dimensions; that sector needs its own sum estimate.

This proof uses the complete function \(H_\lambda(s,u)\), including its growth and singularity information. An asymptotic series for integer-spin coefficients alone cannot justify the contour.

As a normalization and orientation check, take \(H=1\). Equation (4) must equal \(u^{-3}(-4u^2)^N/(1+4u^2)\). Direct 45-digit quadrature at \(u=(1+i)/2\), outside the original series disk, gave relative errors below \(1.4\times10^{-46}\) for \(N=0\) and \(N=2\). The contour argument above supplies the analytic proof.

## Common sector and the selected corridor

Suppose the same strict bound

\[
\kappa_\lambda\leq\kappa_*<\frac{\pi}{2}
\tag{5}
\]

holds for all sufficiently large finite couplings. The sector then contains a common neighborhood of the retarded bounce \(u_b=(1+i)/2\). After translating the upper part of the prescribed Wightman tube by \(-i/2\), its maximum angle is bounded by

\[
\theta_\epsilon
=\frac{\pi}{4}+\arcsin(\sqrt2\,\epsilon).
\tag{6}
\]

For \(\epsilon\leq1/8\), this follows by taking the largest angle subtended by the radius-\(\epsilon\) disk around \(u_b\); the rest of the translated segment has a smaller angle. Hence every width satisfying

\[
0<\epsilon\leq\frac18,\qquad
\epsilon<
\frac1{\sqrt2}\sin\!\left(\frac{\pi}{4}-\frac{\kappa_*}{2}\right)
\tag{7}
\]

fits in the common sector. If \(\kappa_*=0\), the full permitted width \(1/8\) fits.

This establishes continuation of the separated family. To infer the actual proposition, the complete retarded response must be represented by finitely many such terms or a normally convergent sum of them, plus a controlled background, with the correct physical strip-edge boundary identity. Under those additional conditions, [the KMS gluing theorem](retarded-continuation.md) transfers the continuation to \(C_\lambda\). No amplitude bound uniform in \(\lambda\) is needed. The family sum must nevertheless converge for each fixed finite coupling on the same domain.

## Logarithmic twist trajectory

The exact harmonic weight from [causal integration](causal-integration.md) is

\[
W_{\Delta,J}
=2\sin\pi(\Delta/2-3)\,
\pi2^{\Delta-3}(J+1)
\frac{\Gamma((\Delta+J-2)/2)
\Gamma((\Delta-J-4)/2)}
{\Gamma(\Delta-2)}.
\]

For an even-spin trajectory \(\Delta=J+\tau(J)\), remove its factor \((-1)^{J/2}2^J\). The remaining gamma-function factor is

\[
2^{\tau(J)-2}\pi(J+1)
\sin\pi(\tau(J)/2-3)
\Gamma(\tau(J)/2-2)
\frac{\Gamma(J+\tau(J)/2-1)}
{\Gamma(J+\tau(J)-2)}.
\tag{8}
\]

For the actual current it multiplies the effective coefficient in [the conserved tensor calculation](current-tensor.md); that calculation makes its tensor normalization explicit.

Suppose, as an additional complex-spin hypothesis, a trajectory satisfies

\[
\tau(J)=a_\lambda\log J+b_\lambda
+O_\lambda(J^{-\eta}),
\qquad a_\lambda>0,\quad\eta>0,
\tag{9}
\]

uniformly in a right half-plane at large \(|J|\), with \(a_\lambda,b_\lambda\) real and the principal logarithm. This is stronger than an asymptotic statement on positive real integer spin. Move the finite cutoff far enough right that the gamma factors and the exact trajectory are holomorphic there.

Uniform Stirling expansion gives

\[
\log\frac{\Gamma(J+\tau/2-1)}
{\Gamma(J+\tau-2)}
=(1-\tau/2)\log J
+O_\lambda((\log|J|)^2/|J|).
\tag{10}
\]

Consequently the logarithm of the absolute size of (8), including \(u^{\tau(J)}\) on any fixed compact subset of the right half-plane, has leading behavior

\[
-\frac{a_\lambda}{2}(\log|J|)^2
+O_{\lambda,K}\!\left(\log|J|\log\log|J|\right).
\tag{11}
\]

The imaginary part of \(\log J\) is bounded by \(\pi/2\); hence the sine factor contributes a coupling-dependent constant rather than an exponential in \(|\operatorname{Im}J|\). The gamma factor with argument \(\tau/2-2=O(\log J)\) contributes the \(\log|J|\log\log|J|\) term. Rational tensor factors likewise add no exponential vertical type.

Thus, under the stronger hypothesis (9), logarithmic twist itself does not create a positive vertical exponential type. If the exact projected thermal coefficient has a polynomial or subexponential interpolation in the same half-plane, the high-spin family can meet (2) with \(\kappa_\lambda=0\). Its retarded sum would then continue throughout the right half-plane even though its original radial series typically has radius \(1/2\).

Equation (11) is a complex-spin estimate conditional on (9). The known real-spin cusp behavior does not automatically prove (9), nor does it bound the thermal coefficient at complex spin.

## Dynamical gap

The missing information has become more specific.

* Thermal inversion can provide a canonical Mellin interpolation at fixed twist under its discontinuity and convergence hypotheses. Following a moving pole in the dimension variable requires uniform control of residue extraction and of the trajectory in complex spin.
* At zero momentum, charge conservation reduces the positive-time current response to one third of the retarded continuation of the Euclidean current trace. Thus only the traced thermal coefficient needs the interpolation bound; separate control of both tensor structures is a stronger sufficient condition. The trace admits the same harmonic inversion kernel as a scalar-valued thermal function once the angular analyticity and growth hypotheses are justified. Those hypotheses, and suitable local planar control, are not part of the stipulated integrated physical-strip limit.
* Knowing the leading large-spin asymptotics does not exclude exponentially small terms whose complex-spin growth changes the contour representation.
* An infinite sum over twists or trajectories can develop a singularity even when each fixed family has the above continuation. A bound on that sum, including the infinitely many dimensions at low spin and the lightcone-supported and logarithmic sectors, remains necessary. [The complete-inversion analysis](complete-inversion.md) derives a quantitative measure bound and a continued-discontinuity alternative.

The sectorial route therefore removes a misleading inference from the small OPE disk: a disk of radius \(1/2\) is compatible with a completely regular bounce corridor. It provides a concrete additional hypothesis capable of proving continuation for moving high-spin families, but it is not yet a theorem for the complete finite-coupling SYM response.
