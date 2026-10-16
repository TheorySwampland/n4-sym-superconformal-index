# Scalar boundary layer for the complex small-charge saddle

This note reduces the proposed small-charge boundary layer to one scalar integral equation, computes its exact Fourier factorization and real-space kernel, and identifies the local exponent forced by a collision of the endpoints with the first matter pole. The algebraic kernel identities are exact. The passage from the full finite-\(\beta\) saddle to the boundary-layer equation is a conditional matched asymptotic reduction; no exact complex saddle or contour participation is established.

The starting pair interaction and the reason modes of order \(\beta^{-1}\) matter are recorded in [instanton.md](instanton.md). The complex endpoint and Fourier-convergence issue are treated in [complex-instanton.md](complex-instanton.md). [Choi–Jeong–Kim, §5.1](https://arxiv.org/html/2103.01401v3#S5.SS1) supplies the limiting triangle and explains the nonuniformity of its finite-cutoff expansion. The calculations below are deductions from the untruncated kernel, not claims imported from that leading approximation.

## Convention

Set \(\xi=-e^{-\beta}\), initially with real \(\beta>0\), and define

$$
b_{\rm e}(t)=\frac{2\sinh^3t}{\sinh^2(3t/2)},\qquad
b_{\rm o}(t)=\frac{2\sinh^3t}{\cosh^2(3t/2)}.
$$

Use the Fourier convention

$$
\widehat f(k)=\int_{\mathbb R}f(s)e^{iks}\,ds,
\qquad
f(s)=\frac1{2\pi}\int_{\mathbb R}\widehat f(k)e^{-iks}\,dk.
$$

Convolutions involving linearly growing profiles are understood as tempered distributions with the affine matching data stated separately. Principal values or finite parts are used at the diagonal. Analytic continuation to complex occupied contours requires keeping track of poles crossed by the deformation; the real-axis Fourier calculation alone does not authorize that continuation.

## Coupled local equation

The triangle has two nonanalytic regions, at the central cusp and at the closing gap. Introduce full local profiles by

$$
\rho(\beta s)=\frac1\pi+\beta v_0(s)+\cdots,
\qquad
\rho(\pi+\beta s)=\beta v_\pi(s)+\cdots.
$$

The leading outer slopes are

$$
v_0(s)\sim-\frac{|s|}{\pi^2},\qquad
v_\pi(s)\sim\frac{|s|}{\pi^2}.
$$

These slope conditions do not yet fix their constant intercepts. Those depend on the outer density at order \(\beta\).

Let \(K_{\rm s}\) and \(K_{\rm o}\) denote the same-region and opposite-region scaled kernels from [instanton.md](instanton.md). Their exact Fourier symbols, for \(t=|k|\), are

$$
\widehat K_{\rm s}(k)=\frac\pi t[b_{\rm e}(t)+b_{\rm o}(t)],
\qquad
\widehat K_{\rm o}(k)=\frac\pi t[b_{\rm e}(t)-b_{\rm o}(t)].
$$

Suppose that a single-cut saddle has the stated leading action, that the central patch remains fully occupied, and that its density and contour admit the local expansion above. The exact cut potential is \(2E=O(\beta^3)\). Its order-\(\beta^2\) stationary equation therefore becomes

$$
K_{\rm s}*v_0+K_{\rm o}*v_\pi=0
$$

on the central patch, and

$$
K_{\rm o}*v_0+K_{\rm s}*v_\pi=0
$$

on the occupied portions of the endpoint patch. The endpoint profile vanishes on the intervening empty gap. This is the reduced stationary problem, rather than an equation for arbitrary trial perturbations.

The triangle itself has \(v_0=-|s|/\pi^2\), \(v_\pi=|s|/\pi^2\). Substitution gives the nonzero opposite boundary spikes found in [instanton.md](instanton.md), so it does not solve these equations.

## Elimination of the central profile

The ratio of the two symbols simplifies exactly:

$$
\frac{b_{\rm e}(t)-b_{\rm o}(t)}{b_{\rm e}(t)+b_{\rm o}(t)}
=\operatorname{sech}(3t).
$$

Consequently the occupied central equation gives

$$
v_0=-P*v_\pi,
\qquad
P(s)=\frac16\operatorname{sech}\!\left(\frac{\pi s}{6}\right).
$$

The remaining endpoint equation is scalar:

$$
\boxed{\quad K*v_\pi=0\quad\text{on the occupied endpoint rays},\quad}
$$

with exact symbol

$$
\boxed{\displaystyle
\widehat K(k)
=\frac{4\pi b_{\rm e}(|k|)b_{\rm o}(|k|)}{|k|[b_{\rm e}(|k|)+b_{\rm o}(|k|)]}
=\frac{8\pi\sinh^3 k}{k\cosh3k}.}
$$

Its two relevant limits are

$$
\widehat K(k)=8\pi k^2[1-4k^2+O(k^4)]\quad(k\to0),
\qquad
\widehat K(k)\sim\frac{2\pi}{|k|}\quad(|k|\to\infty).
$$

Thus the missing problem has a logarithmic short-distance interaction and a double zero in its long-wavelength symbol. The latter produces matching freedom that cannot be discarded when determining the gap.

## Exact real-space kernel

For positive real \(s\), put \(a=\pi s/6\). The additive constant can be fixed by \(K(s)\to0\) as \(s\to+\infty\). Fourier inversion then gives

$$
\boxed{\displaystyle
K(s)=-2\log\tanh\frac a2
+3\log\frac{\cosh a-\frac12}{\cosh a+\frac12}.}
$$

The even real kernel and its complex continuation follow by the corresponding logarithm branches. Its derivative is unambiguous away from poles:

$$
K'(s)=-\frac\pi3\operatorname{csch}a
+\frac\pi2\frac{\sinh a}{\sinh^2a+\frac34}.
$$

For a direct check, rewrite the Fourier symbol as

$$
\widehat K(k)=\frac{2\pi}{k}
\left[\tanh3k-\frac{3\sinh k}{\cosh3k}\right]
$$

and use the elementary Fourier transforms of the hyperbolic functions. The logarithmic singularities nearest the real axis are

$$
K(s)=-2\log s+O(1)\quad(s\to0),
\qquad
K(s)=3\log(s-2i)+O(1)\quad(s\to2i),
$$

with the reflected singularity at \(-2i\). In particular, two endpoints separated by \(2i\) in the scaled coordinate are coupled by the first matter pole. A contour deformation through this separation cannot be treated by the regular real-axis equation without additional continuation data.

The substitution \(w=e^{\pi s/6}\) rationalizes the interaction:

$$
e^{-K(s)}
=\left(\frac{w-1}{w+1}\right)^2
\left(\frac{w^2+w+1}{w^2-w+1}\right)^3.
$$

It therefore gives a concrete Riemann–Hilbert formulation in terms of a resolvent and its six rotations. For a suitably subtracted resolvent

$$
R(w)=\int v_\pi(t)\frac{w}{w-e^{\pi t/6}}\,dt,
$$

the force is proportional to

$$
-2R(w)+2R(-w)
-3R(e^{2\pi i/3}w)-3R(e^{-2\pi i/3}w)
+3R(e^{\pi i/3}w)+3R(e^{-\pi i/3}w).
$$

Each individual resolvent requires a subtraction because the profile grows linearly. The displayed combination cancels the common divergent part. The occupied-contour equation uses the principal value of its unrotated term; jumps recover the density. The rotated cuts and endpoint conditions still have to be specified and solved.

## Wiener–Hopf factorization

Write

$$
\widehat K(k)=8\pi k^2q(k),\qquad
q(k)=\frac{\sinh^3k}{k^3\cosh3k}.
$$

An explicit factorization is

$$
q(k)=q_+(k)q_-(k),\qquad q_-(k)=q_+(-k),
$$

$$
\boxed{\displaystyle
q_+(k)=
e^{i(3\log3/\pi)k}
\frac{\Gamma(\frac12-\frac{3ik}\pi)}
{\sqrt\pi\,\Gamma(1-\frac{ik}\pi)^3}.}
$$

The gamma reflection identities prove the product formula. The plus factor is analytic and zero free in the upper half-plane, with

$$
q_+(0)=1,\qquad
q_+'(0)=i\ell,\qquad
\ell=\frac{3\log12}{\pi}.
$$

Stirling asymptotics in an upper-half-plane sector give

$$
q_+(k)\sim\frac12(-ik)^{-3/2}.
$$

The exponential factor removes the spurious exponential growth of the unbalanced gamma quotient. A corresponding factorization of the complete symbol is

$$
\widehat K(k)
=\big[\sqrt{8\pi}(-ik)q_+(k)\big]
\big[\sqrt{8\pi}(ik)q_-(k)\big].
$$

This solves the scalar factorization needed for a Wiener–Hopf approach. It does not by itself solve the two-endpoint problem.

For example, the canonical single half-line solution with unit linear growth has

$$
\widehat v_+(k)=\frac1{(-ik)^2q_+(k)}.
$$

Its potential is supported on the opposite half-line, since \(\widehat K\widehat v_+=-8\pi q_-\). But it has

$$
v_+(s)\sim s+\ell\quad(s\to+\infty),
\qquad
v_+(s)\sim\frac2{\sqrt{\pi s}}\quad(s\downarrow0).
$$

This is a hard-edge profile with an inverse-square-root divergence. It is not the regular soft endpoint of the desired single cut. Treating the two endpoint rays as independent half-line problems therefore loses an essential endpoint condition; their coupling must be retained.

## Gap-potential formulation and matching freedom

The inverse symbol also has an elementary form:

$$
\frac1{\widehat K(k)}
=\frac{k}{8\pi}\left[4\coth k+\coth k\operatorname{csch}^2k\right].
$$

Choosing the even finite-part inverse at \(k=0\), its real-space kernel is

$$
\boxed{\displaystyle
G(s)=\frac{s^2-8}{64}\operatorname{csch}^2\frac{\pi s}{2}
-\frac{s}{16\pi}\coth\frac{\pi s}{2}.}
$$

The identities follow by differentiating the transform of \(\coth k\). They imply

$$
G(s)\sim-\frac{|s|}{16\pi}\quad(|s|\to\infty),
\qquad
G(s)=-\frac1{2\pi^2s^2}
+\frac1{24}-\frac1{16\pi^2}+O(s^2)
\quad(s\to0).
$$

Let \(W=K*v_\pi\). In the reduced problem, \(W\) vanishes on the occupied rays and is supported on the empty gap. Formally, for an inversion-symmetric gap \(\mathcal G\),

$$
v_\pi(s)=\int_{\mathcal G}G(s-t)W(t)\,dt+B,
$$

where the odd affine homogeneous term is removed by symmetry. Matching the slope \(|s|/\pi^2\) requires

$$
\int_{\mathcal G}W(t)\,dt=-\frac{16}{\pi}.
$$

The empty-gap condition becomes the finite-part integral equation

$$
\boxed{\displaystyle
\operatorname{FP}\int_{\mathcal G}G(s-t)W(t)\,dt=-B,
\qquad s\in\mathcal G.}
$$

The constant \(B\) is outer matching data. Convergence to the leading triangle does not imply \(B=0\): an outer density correction of order \(\beta\) can change it. Thus an endpoint obtained by imposing a zero intercept without further analysis would add an unjustified condition. At complex endpoints, this formulation additionally needs a contour prescription and control of the poles at differences \(\pm2i\).

## Conditional touching exponent

There is a sharp local test at the candidate collision with endpoints at \(s=\pm i\). Assume inversion-related occupied rays depart from the endpoints, with local densities

$$
v_\pi(i+u)\sim C u^\alpha,
\qquad
v_\pi(-i-u)\sim C u^\alpha.
$$

The equality of amplitudes is in matching ray coordinates; it uses inversion symmetry. Near the upper endpoint, put \(s=i+z\). The nonanalytic force contribution is

$$
-2\operatorname{PV}\int_0^\infty\frac{C u^\alpha}{z-u}\,du
+3\int_0^\infty\frac{C u^\alpha}{z+u}\,du.
$$

The first term comes from the diagonal logarithm and the second from the matter pole at separation \(2i\). Mellin finite parts give its nonanalytic coefficient as

$$
-\pi C\frac{2\cos(\pi\alpha)+3}{\sin(\pi\alpha)}z^\alpha.
$$

The Mellin integrals converge directly for \(-1<\operatorname{Re}\alpha<0\). For a vanishing endpoint, subtracting the analytic large-\(u\) terms gives their continuation and the same nonanalytic coefficient. A necessary local condition is therefore

$$
\boxed{\cos(\pi\alpha)=-\frac32.}
$$

Equivalently, if the density exponent is written \(\alpha=1\pm b\), then \(\cos(\pi b)=3/2\). The first integrable vanishing candidates are

$$
\alpha=1\pm\frac{i}{\pi}\operatorname{arcosh}\frac32.
$$

In particular, a nonzero generic square-root density cannot persist exactly at this collision: \(\alpha=1/2\) fails the indicial equation. The conclusion depends on the stated mirror amplitudes and continuation prescription. It is a necessary local asymptotic condition, not an existence proof for a touching solution. Analytic force terms, the linear combination of the two local powers, global matching, and contour admissibility remain unresolved.

## Consequence for the next calculation

The central density is now eliminated exactly within the reduced model, and both the scalar kernel and its Wiener–Hopf factors are explicit. A useful next calculation can therefore target the finite-gap scalar Riemann–Hilbert problem with the outer intercept retained, or a touching-pole problem with the derived non-square-root local exponent. Continuing a regular square-root finite-cutoff ansatz through the first matter pole does not supply either solution. A negative instanton action and the four-charge coefficient statement remain unproved.
