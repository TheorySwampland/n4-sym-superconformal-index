# Thermal inversion and the continued radial point

This route asks whether full spacetime locality and thermal inversion replace the signed OPE estimate in [problem 117](../input/117-finite-n-thermal-bounce-polynomial-bound.md) by a bounded integral of physical causal data. The thermal inversion formula is useful, but its integration region, large-boost assumption, and low-spin arcs do not currently provide that bound. The calculation below isolates these issues rather than identifying its Lorentzian discontinuity with the ordinary Gibbs spectral density. The related [monodromy criterion](monodromy-bound.md) is a direct sufficient estimate for the requested point.

## Kinematic distinction

Use dimensionless Euclidean coordinates with $\beta=1$, and write the full local two-point function as $g_N(\tau,x)$, where rotational invariance reduces the spatial separation to one coordinate $x$. The thermal inversion variables are

\[
z=\tau+ix,\qquad \bar z=\tau-ix,
\qquad z=rw,\qquad\bar z=r/w.
\]

Here $\bar z$ denotes the second independent complex variable after continuation; it need not be the complex conjugate of $z$. Initially $r>0$ and $|w|=1$ describe Euclidean separations at fixed radius. Continuing $w$ while holding $r$ fixed is an angular or boost continuation. It preserves $z\bar z=r^2$.

The path in #117 is different. At zero spatial separation it has

\[
z=\bar z=\gamma(s),\qquad w=1,
\qquad r=\gamma(s)
\]

with the radius understood on its continued branch. At the endpoint,

\[
z\bar z=z_b^2=-\frac i2,
\]

whereas the Lorentzian inversion starts at positive real $r^2$. An angular dispersion relation at fixed real radius therefore does not itself execute the required radial continuation.

## Four-dimensional kernel

[Iliesiu, Koloğlu, Mahajan, Perlmutter and Simmons-Duffin, arXiv:1802.10266v2](https://arxiv.org/html/1802.10266v2#S3), §3, derives a dimension coefficient function $a_N(\Delta,J)$ from a discontinuity on

\[
0<\bar z<1,\qquad 1<z<1/\bar z.
\]

Its poles and residues encode thermal OPE data. In the source convention, define

\[
h=\frac{\Delta-J}{2},\qquad
\bar h=\frac{\Delta+J}{2}.
\]

For four dimensions and external dimension three, the general kernel simplifies substantially:

\[
F_J(u)=u^{J+2}\,{}_2F_1(J+2,1;J+2;u^2)
=\frac{u^{J+2}}{1-u^2},
\qquad K_J=\frac1{4\pi}.
\]

Substitution in the source's Eq. (3.16) gives

\[
\boxed{
a_N(\Delta,J)=\frac{1+(-1)^J}{4\pi}
\int_0^1d\bar z\int_1^{1/\bar z}dz\,
(z-\bar z)z^{1-\bar h}\bar z^{2-h}
\operatorname{Disc}g_N(z,\bar z)
+a_{N,\mathrm{arc}}(\Delta,J).
}
\tag{1}
\]

The arc term is present for spins at or below the source's large-$w$ growth threshold $J_0$ and vanishes above that threshold under its stated assumptions. The discontinuity is a single oriented discontinuity, not a positive vacuum four-point double discontinuity. At integer external dimension, lightcone terms may be distributions rather than ordinary integrable functions. Known singular terms must be treated or subtracted before applying an absolute integral estimate.

Equation (1) is a simplified representation, not a new rank-uniform theorem. It still needs the convergence and continuation assumptions used to derive the original formula. Moreover, the source's integral exits the convergent crossed-channel OPE region when $z>2$. A large-spin estimate of the contribution from that region does not control low spins or the full local reconstruction.

## Which Lorentzian data enter

The Lorentzian interpretation of (1) comes from Wick-rotating a noncompact **spatial** coordinate. In this quantization the original thermal circle is spatial. With states on $S^1_\beta\times\mathbb R^2$, the Euclidean correlator has the representation

\[
g_N(\tau,x)
=\langle0|O_N(0)e^{-xH_{\rm KK}+i\tau P_{\rm KK}}O_N(0)|0\rangle,
\qquad x>0.
\tag{2}
\]

This is a vacuum matrix element of the compactified theory. It is not the ordinary Hamiltonian spectral representation of the Gibbs two-point function with real spatial separation. The two quantizations describe the same Euclidean function in their common domain, but their positive spectral representations have different convergence domains.

The source's analyticity argument in §3.4 uses a lower bound on $H_{\rm KK}\pm P_{\rm KK}$ and controls a domain with

\[
\operatorname{Im}z>0,\qquad
\operatorname{Im}\bar z<0.
\tag{3}
\]

At the target endpoint, both imaginary parts are $+1/2$, so it lies outside this domain. The additional spatial quantization gives genuine information about a larger several-variable region; it does not place the selected local point inside a positive-energy tube.

The lower spectral bound used in that source is itself stated as a physical assumption rather than a general proof. Even granting it, one would still need its rank dependence. A bound on a compactified Hamiltonian at each finite rank does not imply a uniform polynomial constant for the family.

## The zero-separation limit of the KK norm

Spatial regularization makes the domain issue explicit. In a simultaneous spectral basis, the absolute weights in (2), at $\tau=u+iy$, are

\[
e^{-xE-yP}.
\]

Even if one grants the stronger inequality $E\geq|P|$, the usual positive estimate is assured only for $|y|<x$. Sending $x\to0$ at fixed nonzero $y$ removes this damping. The vector $O_N(0)|0\rangle$ is not normalizable without a short-distance regulator; one cannot obtain an off-strip local estimate simply by declaring $e^{-yP_{\rm KK}}$ positive.

The free charged-cubic benchmark gives an actual local four-dimensional example of the distinction. Its normalized propagator at $\beta=1$ is

\[
g_{\rm free}(\tau,x)
=\left[
\frac{\pi}{x}
\frac{\sinh(2\pi x)}{\cosh(2\pi x)-\cos(2\pi\tau)}
\right]^3.
\tag{4}
\]

This follows by summing the four-dimensional massless scalar image propagator and using the same cubic Wick contractions as in [sym-control.md](sym-control.md). For $\tau=iy$ and real $x>|y|$, (4) is positive. There is a lightcone pole at $x=|y|$. Its analytically continued zero-spatial-separation value is instead

\[
g_{\rm free}(iy,0)
=-\frac{\pi^6}{\sinh^6(\pi y)}<0
\qquad(y\ne0).
\tag{5}
\]

The finite value (5) cannot equal a convergent positive KK norm. The raw mode sum has left its convergence domain; the continued function is a different mathematical operation. This example is not the interacting coupling sequence in #117 and is not a counterexample to its proposition. It directly illustrates why local analytic continuation cannot inherit positivity from an unregulated compact-direction exponential.

## Arc and radial reconstruction

The large-$w$ condition needed to remove the inversion arcs is a bound of the form

\[
|g_N(rw,r/w)|\leq C_N(r)|w|^{J_{0,N}}
\]

in the required complex directions. The original source's §3.5 does not prove a universal growth exponent. A targeted check of later thermal dispersion formulations likewise found growth conditions used as reconstruction hypotheses, rather than a supplied uniform estimate for this SYM family. The values of the exponent, coefficient, and onset all matter to a rank-dependent bound.

Even a uniform finite $J_0$ leaves low-spin arc functions. They encode infinitely many dimensions at those spins; they are not a finite list of numbers merely because only finitely many spins are affected. In particular, the scalar and spin-two resonances discussed in [resonant-block.md](resonant-block.md) cannot be dropped when reconstructing the full local correlator.

There is a second analytic-continuation cost even if all arcs were known. A formal inverse-Mellin reconstruction contains terms of the form

\[
\int_{\operatorname{Re}\Delta=\sigma}
\frac{d\Delta}{2\pi i}\,a_N(\Delta,J)r^\Delta.
\]

On the prescribed radius $r=r_be^{i\theta_b}$ and $\Delta=\sigma+i\nu$,

\[
|r^\Delta|=r_b^\sigma e^{-\theta_b\nu},
\qquad\theta_b=3\pi/4.
\tag{6}
\]

An absolute estimate of the discontinuity integral in (1) gives no compensating exponential decay in $\nu$: on its positive real integration variables, the imaginary-dimension powers have modulus one. Thus the elementary inversion norm does not justify taking absolute values and continuing this Mellin integral to the selected point. Appropriate exponential Mellin control, a deformed contour with controlled residues and tails, or a cancellation-preserving reconstruction would be additional input. Equation (6) identifies the missing cost; it is not a claim that no more refined dispersive method can supply it.

## Consequence

Full spacetime inversion provides a nontrivial way to organize thermal OPE coefficients and high-spin asymptotics. It does not presently express the requested endpoint as a rank-uniform bounded functional of the ordinary physical-strip correlator alone. The additional tasks are a uniform bound on the relevant compactified-theory discontinuity, arc control, and a justified radial continuation with quantified tails.

The strongest direct boundary criterion found in this route is instead the [monodromy-weighted coefficient bound](monodromy-bound.md). It targets the difference between the selected branch and the regular point $-z_b$, and suppresses exact even dimensions before taking absolute values. Unlike the naive KK norm or angular kernel estimate, that criterion keeps the particular radial monodromy of #117 explicit. Its SYM coefficient estimate remains unproved.
