# Macroscopic clump gap on the original contour

Date: 2026-10-16. This note isolates the part of the original gauge torus that can be bounded absolutely without losing the central contribution. It proves a quantitative gap for configurations with no large clump at the same equal-angular fugacities as [clump-contour.md](clump-contour.md). The configurations with a large clump and a small exceptional set remain the substantive contour problem. This new derivation awaits independent review.

## Exact letter estimate

Use

\[
\tau=\frac{\beta}{2\pi}\left(-\frac1{\sqrt3}+i\right),
\qquad \Delta_a=\frac{1+2\tau}{3},
\qquad a=1+\frac{i}{\sqrt3},\qquad \omega=e^{2\pi i/3}.
\]

Thus \(p=q=e^{-a\beta}\), \(x_a=\omega e^{-2a\beta/3}\), and the exact letter coefficient is

\[
f_m=1-\frac{(1-\omega^m e^{-2a\beta m/3})^3}
{(1-e^{-a\beta m})^2}.
\tag{1}
\]

There is an absolute constant \(C\) such that, for \(0<\beta\leq1\),

\[
\boxed{\quad
\operatorname{Re}f_m
=\frac{9\sqrt3}{4\beta^2m^2}\sin\frac{2\pi m}{3}+r_m,
\qquad \sum_{m\geq1}\frac{|r_m|}{m}\leq\frac C\beta.
\quad}
\tag{2}
\]

For \(t=\beta m\leq1\), Taylor expansion of (1), uniform over the three possibilities for \(\omega^m\), gives

\[
f_m=-\frac{(1-\omega^m)^3}{a^2t^2}+O(t^{-1}).
\]

The leading real part is the one in (2), since \(a^{-2}=3/8-3\sqrt3 i/8\). When \(3\mid m\), the leading term vanishes and the same error bound remains valid. For \(t\geq1\), the exact letter has modulus at most \(C e^{-2t/3}\), and the leading approximation has modulus at most \(C/t^2\). Hence

\[
\sum_{m\leq1/\beta}\frac{C}{\beta m^2}
+\sum_{m>1/\beta}\frac{C e^{-2\beta m/3}}m
+\sum_{m>1/\beta}\frac{C}{\beta^2m^3}
\leq C/\beta.
\]

All estimates precede the large-rank limit.

## Pointwise loss

For \(u\in\mathbb R/\mathbb Z\), let \(d(u)=\min_{\ell\in\mathbb Z}|u-\ell|\in[0,1/2]\). The equal-phase kernel in [cardy-phase.md](cardy-phase.md) is

\[
K(u)=\frac32\left[B_3(1/3+u)+B_3(1/3-u)\right],
\qquad K(0)=\frac19,
\]

with periodic \(B_3\). Its explicit deficit is

\[
g(d):=K(0)-K(d)
=\frac32d^2-\frac92(d-1/3)_+^2
\geq d^2\qquad(0\leq d\leq1/2).
\tag{3}
\]

For \(d\leq1/3\) this is immediate. For \(1/3\leq d\leq1/2\), the difference \(g(d)-d^2=-4d^2+3d-1/2\) is nonnegative; its roots are \(1/4\) and \(1/2\).

The Fourier identity for \(B_3\) gives

\[
\sum_{m\geq1}\frac{\sin(2\pi m/3)}{m^3}\cos(2\pi m u)
=\frac{2\pi^3}{9}K(u).
\tag{4}
\]

Let \(u_1,\ldots,u_N\) be physical real eigenvalue coordinates and \(p_m(U)=\sum_i e^{2\pi i m u_i}\). The non-Haar factor in the SU index is

\[
W_N(U)=\exp\sum_{m\geq1}\frac{f_m}{m}
\left(|p_m(U)|^2-1\right).
\]

Using (2)–(4), with ordered pairs in the following sum, gives the uniform pointwise estimate

\[
\boxed{\quad
\log|W_N(U)|
\leq \frac{\pi^3}{6\sqrt3\beta^2}(N^2-1)
-\frac{\sqrt3\pi^3}{2\beta^2}\sum_{i,j}g(d(u_i-u_j))
+\frac{C(N^2+1)}\beta.
\quad}
\tag{5}
\]

Indeed the leading double sum has coefficient \(\sqrt3\pi^3/(2\beta^2)\), and the adjoint subtraction removes precisely the same kernel at zero. The error uses \(\big||p_m(U)|^2-1\big|\leq N^2+1\). The Haar probability measure is kept intact; its Vandermonde is not replaced by an unnormalized volume factor.

## Large-clump alternative

Fix \(0<\delta<1/2\) and \(0<\kappa<1\). Let \(\mathcal B_{N,\delta,\kappa}\) be the set on which no circular ball of radius \(\delta\), with arbitrary center, contains at least \((1-\kappa)N\) eigenvalues. On this set the ball centered at each eigenvalue leaves more than \(\kappa N\) other eigenvalues outside. Therefore

\[
\sum_{i,j}d(u_i-u_j)^2\geq\kappa\delta^2N^2.
\tag{6}
\]

Combining this with (3) and integrating (5) against normalized Haar measure proves

\[
\boxed{\quad
\left|\int_{\mathcal B_{N,\delta,\kappa}}W_N(U)\,dU\right|
\leq
\exp\left[
\frac{\pi^3}{6\sqrt3\beta^2}(N^2-1)
-\frac{\sqrt3\pi^3\kappa\delta^2}{2\beta^2}N^2
+\frac{C(N^2+1)}\beta
\right].
\quad}
\tag{7}
\]

This is a bound for an actual measurable part of the original contour, valid before any contour deformation. Its leading loss is macroscopic. In contrast, applying the same argument to one exceptional eigenvalue gives only an \(O(N/\beta^2)\) loss, while the uniform error in (5) is \(O(N^2/\beta)\). Thus (7) deliberately leaves the small exceptional set for cancellation-preserving conditional integration.

## Comparison with the actual central contribution

Let \(I_{N,\mathrm{central}}\) be the actual single compact SU chart in [clump-contour.md](clump-contour.md), with its width fixed first and sufficiently small. That note's exact scalar normalization is, up to an orientation phase,

\[
I_{N,\mathrm{central}}
=\frac1{\sqrt N}
\exp\left[-\frac{\pi i(N^2-1)\Delta^3}{\tau^2}
+\frac{5\pi i(N^2-1)}{12}\right]J_{N,\delta_0}.
\tag{8}
\]

The measure convention in \(J\) is the induced Euclidean measure on the trace hyperplane and includes \(1/N!\). The factor \(1/\sqrt N\) converts it to independent SU coordinates. The additional vector, Pochhammer, and chiral scalar terms cancel. In particular,

\[
A(\beta):=\operatorname{Re}\left(-\frac{\pi i\Delta^3}{\tau^2}\right)
=\frac{\pi^3}{6\sqrt3\beta^2}-\frac{\pi^2}{3\beta}+\frac{4\beta}{27}.
\tag{9}
\]

The compact-clump estimate gives \(|J_{N,\delta_0}|=\sqrt N|F_N|(1+O(e^{-cN\delta_0^2/\beta^2}))\), where \(|F_N|\geq1/2\) uniformly in rank after choosing \(\beta\) small enough. Thus

\[
\log|I_{N,\mathrm{central}}|=(N^2-1)A(\beta)+O(1),
\tag{10}
\]

uniformly for large \(N\) at this fixed \(\beta\). Combining (7), (9), and (10), and then decreasing \(\beta\) depending on \(\delta,\kappa\), proves

\[
\boxed{\quad
\frac{\left|\int_{\mathcal B_{N,\delta,\kappa}}W_N\,dU\right|}
{|I_{N,\mathrm{central}}|}
\leq C\exp\left[-\frac{\sqrt3\pi^3\kappa\delta^2}{4\beta^2}N^2\right].
\quad}
\tag{11}
\]

This eliminates a macroscopic diffuse region from the full-contour problem. It does not control all configurations possessing a large clump, nor establish a lower bound for the complete index. The order of choices is essential: the angular potential is fixed independently of rank, but sufficiently small after the geometric clump parameters have been fixed.
