# Prospective scalar-response repair

Date: 2026-10-28. Status: a prospective construction for the next research direction. The calculations below concern positive densities, fugacity stationarity, and local nondegeneracy. They do not complete the scalar coefficient integral, establish its global dominant saddle, or prove an original index-pressure or coefficient-entropy statement. The final eighth-batch theorem files are unchanged.

This records the bounded follow-up to [the complete transverse period](../work/complete-transverse-period.md) and [its contour consequence](../work/coupled-charge-contour.md). No new proof search, numerical optimization, child assignment, or independent review was performed for this record.

## Positive density

Fix either transverse witness from the complete-period note. Write its low moment as \(z_1=\sqrt w\), with \(w<1/5\), its scalar phase as \(x_*=e^{i\theta_*}\), and its complete first-mode scalar response as

\[
R_0=wD_xf_1(X_*),\qquad \Delta=1-R_0.
\tag{1}
\]

For an integer \(M\ge3\), use the positive Poisson modulation

\[
P_\eta(s)=\frac{1-\eta^2}{1-2\eta\cos s+\eta^2}
=1+2\sum_{k\ge1}\eta^k\cos(ks),
\qquad 0<\eta<1,
\]
\[
\boxed{
d\rho_M(\varphi)=
\bigl(1+2\sqrt w\cos\varphi\bigr)
P_\eta(M\varphi)\frac{d\varphi}{2\pi}.}
\tag{2}
\]

The density is smooth, strictly positive, and normalized. Its first moment is preserved exactly, and its other positive moments are

\[
z_1=\sqrt w,\qquad
z_{kM}=\eta^k,\qquad
z_{kM-1}=z_{kM+1}=\sqrt w\,\eta^k
\quad(k\ge1),
\tag{3}
\]

with all remaining positive moments zero. The families in (3) do not overlap when \(M\ge3\). Thus no independent or infeasible selection of Fourier moments is used.

## Exact scalar response

Keep the original physical source \(f_m=x^m+g_m\), with \(q=xuv/p\). The logarithmic scalar derivative of its pure-scalar part removes the factor \(1/m\). The added scalar response of (2) is therefore exactly

\[
\begin{aligned}
\Delta R_{\rm sc}
&=\sum_{k\ge1}\eta^{2k}
\bigl(x^{kM}+w x^{kM-1}+w x^{kM+1}\bigr)\\
&=C(x,w)\frac{Q}{1-Q},
\end{aligned}
\]
\[
\boxed{C(x,w)=1+w(x+x^{-1}),\qquad Q=\eta^2x^M.}
\tag{4}
\]

For strict transverse fugacities bounded by \(T<1\), all added transverse responses and the added regular-source scalar response are \(O(T^{M-1})\). These estimates retain every regular mode. They follow from the full regular-source geometric derivative bounds, rather than replacing the physical source by its first mode.

At the original boundary point, \(C_*=C(x_*,w)\) is real and \(C_*>3/5\). The rational parameter bounds already recorded for the two transverse witnesses give

\[
\frac12<\operatorname{Re}\Delta<1,
\qquad 0<\operatorname{Im}\Delta<\frac5{48}.
\]

Hence the desired leading high-mode parameter

\[
\boxed{Q_0=\frac{\Delta}{C_*+\Delta}}
\tag{5}
\]

satisfies \(|Q_0|<3/4\). There is no positivity obstruction to supplying this response.

## Interior radius and local equation

To avoid using a scalar saddle exactly on its pole boundary, fix

\[
|x_M|=e^{-1/(10M)}.
\tag{6}
\]

Choose an integer phase branch so that

\[
\arg x_M=\theta_*+O(M^{-1}),
\qquad M\arg x_M\approx\arg Q_0,
\qquad
\eta^2\approx e^{1/10}|Q_0|<\frac56.
\tag{7}
\]

The phase displacement is available for every large \(M\); no irrationality assumption on \(\theta_*/(2\pi)\) is needed. The bound on \(\eta\) keeps (2) uniformly positive.

The existing nondegenerate complex transverse equations solve the three transverse fugacities near their original values, absorbing the \(O(M^{-1})\) scalar displacement and the exponentially small new transverse response. In the two real coordinates \((\eta,M\arg x_M)\), the remaining scalar equation is a small perturbation of

\[
R_0+C_*\frac{Q}{1-Q}=1.
\]

Its limiting derivative is \(C_* /(1-Q_0)^2\ne0\). This supplies a local implicit-function route to the exact four fugacity stationarity equations for large fixed \(M\), within the original strict scalar chamber.

The leading scalar phase Hessian has positive real coefficient

\[
M\operatorname{Re}\left(
C_*\frac{Q_0}{(1-Q_0)^2}\right)
=M\operatorname{Re}\left(\Delta+\frac{\Delta^2}{C_*}\right)>0.
\tag{8}
\]

The transverse block retains its established positive real Hessian, and its coupling to the scalar direction is bounded. Thus the prospective repaired saddle is locally nondegenerate for large \(M\). This is a local statement; no scalar-period asymptotic is supplied here.

## Action cost and order

The added pure-scalar/Haar action is

\[
\sum_{k\ge1}\eta^{2k}
\left[
\frac{x^{kM}-1}{kM}
+w\frac{x^{kM-1}-1}{kM-1}
+w\frac{x^{kM+1}-1}{kM+1}
\right].
\tag{9}
\]

For \(\eta^2\le5/6\) and the interior scalar radius (6), this is \(O(M^{-1})\). The regular tail is exponentially small. The low-mode action and transverse Cauchy weight change by \(O(M^{-1})\), and the scalar Cauchy weight at intensive scalar charge one adds \(1/(10M)\). The total leading action is consequently within \(O(M^{-1})\) of the above-gravity transverse witness value.

Choose \(M\) large but fixed before taking the rank limit. The density and interior scalar radius are then fixed, and no assertion about a growing-frequency, rank-dependent saddle is required. Arbitrarily small action cost means choosing larger fixed \(M\) after prescribing the desired tolerance.

## Remaining gap

High-frequency modulation has small action amplitude but order-one scalar derivative. It can create a nondegenerate local scalar saddle without making that saddle globally dominant. Competing scalar saddles, the full scalar-circle complement, cancellation among their amplitudes, and a filter compatible with the original shrinking charge window remain uncontrolled. A nonzero local contribution would not by itself lower-bound the complete scalar coefficient.

Gauge stationarity also remains absent. The density in (2) is positive everywhere, preserves \(z_1\ne0\), and the nearby physical point retains \(\operatorname{Im}f_1\ne0\). The full-support Fourier criterion in [stationary-gauge-moment.md](../work/stationary-gauge-moment.md), equation (9), therefore excludes a signed gauge saddle. High Fourier modes cannot cancel that nonzero first-harmonic force.

The pinned cache [common-moment obstruction](https://github.com/TheorySwampland/research-atlas-cache/blob/3849a09b2b61bb6bf30c028093dedc8b27f6e213/problem/0081-n4-sym-index-dressed-entropy/attempt/20261027-common-moment-obstruction/work/common-moment-obstruction.md) uses a degree-four positive density. The pinned [common-moment hierarchy](https://github.com/TheorySwampland/n4-sym-superconformal-index/blob/fa83ee2114784bf15feb4deebdc192b9a7d71d37/research/n4-sym-index-dressed-entropy/work/scalar-common-moment-hierarchy-65.md) controls the \(1/m\)-weighted energy, not weak continuity of its scalar logarithmic derivative. Neither result rules out this response repair or completes its scalar integral.

This proposal provides a direction for completing the scalar coefficient before gauge modulus. It is not proof of the full conditional four-charge pressure or the original signed index entropy.
