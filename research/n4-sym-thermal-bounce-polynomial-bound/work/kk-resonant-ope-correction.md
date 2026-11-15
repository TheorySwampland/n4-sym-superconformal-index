# First effective correction to the dimension-eight resonance

The completed probe kernel fixes a new branch-sensitive low-order coefficient. In the same vacuum normalization and fixed-temperature convention as the radial calculation, the displayed classical and first protected eight-derivative contributions are

\[
\boxed{
H(z)\big|_{z^8\log z}
=\pi^8\left[-\frac1{280}+\frac{23775}{308}\gamma\right]z^8\log z.
}
\tag{1}
\]

The first term reproduces the supplied classical integer-dimension resonance. The second is the contribution of the computed effective interaction, including its direct scalar vertex, corrected classical wavefunction and fixed-temperature conversion. It is not an exact finite-rank thermal OPE coefficient: other bulk-loop and effective-action contributions remain outside this calculation.

This result concerns the full scalar response at the displayed effective orders, without assigning the coefficient to a separately normalized stress-sector subseries. It does not bound the rest of the thermal OPE at the bounce radius.

## Ultraviolet input

The exact Bessel calculation in [kk-ultraviolet-insertion.md](kk-ultraviolet-insertion.md) gives the terms at thermal order $r_0^8$, with $r_0=\pi/\beta$, $p^2=\omega_E^2+k^2$ and $v=\omega_E^2/p^2$:

\[
G_{E,r_0^8}^{(0)}
=\frac{4\pi^2r_0^8}{35}
\left(\frac{272\omega_E^4}{p^{10}}
-\frac{216\omega_E^2}{p^8}+\frac{21}{p^6}\right),
\tag{2}
\]

\[
\delta_\gamma G_{E,r_0^8}
=\frac{24\pi^2\gamma r_0^8}{77}
\left(\frac{125872\omega_E^4}{p^{10}}
-\frac{135496\omega_E^2}{p^8}+\frac{44263}{p^6}\right).
\tag{3}
\]

The solution correction in that note is essential at this order; retaining only the explicit local insertion would not give (3). The factor converting fixed horizon to fixed temperature is also included.

## Fourier transform through the resonance

With inverse measure $d^4p/(2\pi)^4$, analytic continuation of the radial Fourier integral gives

\[
\int\frac{d^4p}{(2\pi)^4}e^{ipx}(p^2)^{-\alpha}
=\frac{\Gamma(2-\alpha)}{4^\alpha\pi^2\Gamma(\alpha)}
(x^2)^{\alpha-2}.
\tag{4}
\]

At the positive integer values used here, the logarithmic finite terms are

\[
\begin{aligned}
\mathcal F^{-1}(p^{-6})&\supset\frac{x^2\log x^2}{128\pi^2},\\
\mathcal F^{-1}(p^{-8})&\supset-\frac{(x^2)^2\log x^2}{3072\pi^2},\\
\mathcal F^{-1}(p^{-10})&\supset\frac{(x^2)^3\log x^2}{147456\pi^2}.
\end{aligned}
\tag{5}
\]

Infrared extensions of these ultraviolet terms can change the accompanying polynomials, not the displayed short-distance logarithmic coefficients. A scale in $\log(\mu^2x^2)$ likewise changes only that polynomial part.

Factors of $\omega_E^2$ act as $-\partial_\tau^2$. At $\mathbf x=0$, the logarithmic coefficient of the combination

\[
A\omega_E^4p^{-10}+B\omega_E^2p^{-8}+Cp^{-6}
\]

is therefore

\[
\boxed{
\frac{\tau^2\log\tau^2}{\pi^2}
\left(\frac{5A}{2048}+\frac B{256}+\frac C{128}\right).
}
\tag{6}
\]

For example, the factors $360$ and $12$ from differentiating $\tau^6\log\tau^2$ four times and $\tau^4\log\tau^2$ twice give (6). Terms in which a derivative hits the logarithm contribute only to the nonlogarithmic coefficient at this degree.

The angular combinations in (2) and (3) are respectively

\[
-\frac1{64},\qquad \frac{7925}{64}.
\tag{7}
\]

After including their prefactors and $\log\tau^2=2\log\tau$, the zero-spatial-separation result is

\[
G_E(\tau,0)\big|_{\tau^2\log\tau}
=r_0^8\left[-\frac1{280}+\frac{23775}{308}\gamma\right]
\tau^2\log\tau.
\tag{8}
\]

Multiplication by $z^6\beta^6$, with $\tau=\beta z$, proves (1). The extra $\log\beta$ is part of the nonlogarithmic $z^8$ coefficient. The independent recovery of the classical $-\pi^8/280$ coefficient is a normalization check on this new Fourier calculation, not a new audit of the supplied baseline paper.

## Prescribed branch difference

For this single low-order term, the regular comparison point $-z_b$ has argument $-\pi/4$, while the inherited endpoint has argument $3\pi/4$. Since $z_b^8=(-z_b)^8=1/16$,

\[
\log^\gamma z_b-\log(-z_b)=i\pi.
\]

Its contribution to the branch difference is consequently

\[
\boxed{
\Delta H_{[8],\log}(z_b)
=i\pi^9\left[-\frac1{4480}+\frac{23775}{4928}\gamma\right].
}
\tag{9}
\]

The accompanying even-power analytic term cancels in this comparison. This displays explicitly how the calculated correction enters the resonance rather than vanishing at integer external dimension.

Along the requested sequence, the tree part has $\gamma=\zeta(3)N^{-3/4}/8$, so this fixed low-order correction decreases with rank. That fact does not control a growing set of thermal OPE dimensions, the full signed sum, or its remainder at $|z_b|=1/\sqrt2$. In particular, equation (9) is not a bound on the complete branch difference and cannot decide the original proposition by itself.

The exact rational Fourier combinations are reproduced by the final part of [kk-ultraviolet-insertion.py](kk-ultraviolet-insertion.py). The statement retains the same effective-order limitations as the radial kernel from which it was derived.
