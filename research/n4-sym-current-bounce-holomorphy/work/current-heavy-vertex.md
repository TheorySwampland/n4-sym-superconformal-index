# Heavy scalar coupling to the physical current

A fixed canonical AdS\(_5\) vertex \(g_\Delta\varphi_\Delta F^2/4\) gives a current-current-scalar OPE coefficient with exponential factor \(2^{-\Delta}\), multiplied by a polynomial and an inverse mixing sine. Combining it formally with the classical black-brane \(\alpha_\Delta\varphi_\Delta W^2\) one-point function gives the favorable product exponent

\[
\log\frac{\pi}{2\sqrt2}=0.105009115\ldots.
\tag{1}
\]

This calculation fixes a current-specific kinematic factor; it does not bound the actual IIB tower couplings or their thermal completion. It concerns scalar exchange and therefore does not establish the high-spin family representation. The inverse sine factors and mixing cannot be discarded in any proposed complete sum.

## Canonical normalization

Take unit AdS radius, Euclidean Poincaré metric \(ds^2=(dz^2+dx^\mu dx_\mu)/z^2\), and action

\[
S=\int d^5X\sqrt g\left[
\frac14F_{MN}F^{MN}
+\frac12(\partial\varphi)^2+\frac12\Delta(\Delta-4)\varphi^2
+\frac{g_\Delta}{4}\varphi F_{MN}F^{MN}
\right].
\tag{2}
\]

The coupling \(g_\Delta\) refers to canonically normalized bulk fields. It can carry the usual \(N^{-1}\) factor; no assumption about its dependence on the string level is made.

In the standard source convention, the scalar bulk-to-boundary coefficient and boundary vacuum norm are

\[
c_\Delta=\frac{\Gamma(\Delta)}{\pi^2\Gamma(\Delta-2)},
\qquad
\mathcal C_\Delta=(2\Delta-4)c_\Delta,
\tag{3}
\]

and the Maxwell current has

\[
\langle J_\mu(x)J_\nu(0)\rangle
=\frac6{\pi^2}\frac{I_{\mu\nu}(x)}{|x|^6}.
\tag{4}
\]

These are the ordinary tree-level AdS source normalizations; the general three-point normalization framework is given by [Freedman–Mathur–Matusis–Rastelli](https://arxiv.org/abs/hep-th/9804058). In particular the physical vacuum-normalized current is \(j_\mu=J_\mu/\sqrt{6/\pi^2}\), while the scalar is divided by \(\sqrt{\mathcal C_\Delta}\). Bulk field redefinitions or different choices of a cubic coefficient must be translated to (2) before comparing exponential factors.

## Transverse Maxwell integral

Put the scalar boundary insertion at infinity. Its bulk profile is \(c_\Delta z^\Delta\). For a transverse current source with Euclidean momentum \(p=|\mathbf p_4|>0\), the Maxwell profile and derivative are

\[
A_\mu(z,p)=a_\mu(p)\,pzK_1(pz),
\qquad
\partial_z[pzK_1(pz)]=-p^2zK_0(pz).
\tag{5}
\]

The vertex therefore changes the transverse quadratic boundary kernel by a factor proportional to

\[
g_\Delta c_\Delta p^{2-\Delta}\,I_\Delta,
\qquad
I_\Delta=\int_0^\infty dt\,t^{\Delta+1}
\left[K_0(t)^2+K_1(t)^2\right].
\tag{6}
\]

The relative coefficient of the two Bessel terms is fixed by the covariant \(F^2\) vertex. It is not a scalar-probe substitute for the Maxwell field.

For \(a=\Delta/2+1\), the Bessel integral is

\[
\boxed{
I_\Delta
=2^{\Delta-1}\frac{\Gamma(a)^4}{\Gamma(2a)}
\frac{2a-1}{a-1}.}
\tag{7}
\]

For example, this follows by applying

\[
\int_0^\infty t^{\rho-1}K_\nu(t)^2dt
=2^{\rho-3}
\frac{\Gamma(\rho/2)^2\Gamma(\rho/2+\nu)\Gamma(\rho/2-\nu)}{\Gamma(\rho)}
\]

to \(\rho=\Delta+2\) and \(\nu=0,1\). The integral converges for \(\operatorname{Re}\Delta>0\).

## OPE coefficient

The required Fourier transform is

\[
\int\frac{d^4p}{(2\pi)^4}e^{ipx}(p^2)^{-\Delta/2}
=\frac{\Gamma(2-\Delta/2)}{2^\Delta\pi^2\Gamma(\Delta/2)}
|x|^{\Delta-4}
\equiv c_0(\Delta)|x|^{\Delta-4}.
\tag{8}
\]

Acting with the transverse tensor gives

\[
\begin{aligned}
&\mathcal F^{-1}\!\left[
(\delta_{\mu\nu}-p_\mu p_\nu/p^2)p^{2-\Delta}\right]\\
&\quad=-c_0(\Delta)(\Delta-4)(\Delta-3)|x|^{\Delta-6}
\left[
\delta_{\mu\nu}
-\frac{\Delta-6}{\Delta-3}\frac{x_\mu x_\nu}{|x|^2}
\right].
\end{aligned}
\tag{9}
\]

The tensor is precisely the conserved scalar-exchange structure in [the current OPE calculation](current-ope.md). Initially one may use \(2<\operatorname{Re}\Delta<4\), where the source normalization and Fourier manipulations overlap, and then continue meromorphically. Local polynomial ambiguities do not affect the separated coefficient.

Let \(f_{jj\mathcal O}(\Delta)\) multiply the bracket in (9), with both the current and scalar vacuum normalized. For \(W=-S_{\mathrm{on\ shell}}\), the result is

\[
\boxed{
f_{jj\mathcal O}(\Delta)
=-\frac{g_\Delta\sqrt{\Delta-1}}{6\sqrt2\pi}
\frac{\Delta-3}{\Delta}
\frac{\Gamma(\Delta/2+1)^3\Gamma(3-\Delta/2)}{\Gamma(\Delta)}.}
\tag{10}
\]

Changing the overall source or scalar sign changes the sign assigned to \(g_\Delta\), without affecting the estimates below. The apparent degeneration of the delta-tensor coefficient at \(\Delta=3\) is due to the chosen tensor basis and is irrelevant for its large-dimension behavior.

For real large \(\Delta\), away from its poles, reflection and duplication yield

\[
\boxed{
f_{jj\mathcal O}(\Delta)
=-\frac{\sqrt\pi}{96}\,
g_\Delta\,\frac{\Delta^5\,2^{-\Delta}}{\sin(\pi\Delta/2)}
\left[1+O(\Delta^{-1})\right].}
\tag{11}
\]

Indeed, putting \(x=\Delta/2\),

\[
\Gamma(x+1)^3\Gamma(3-x)
=\frac{\pi x(x-1)(x-2)\Gamma(x+1)^2}{\sin(\pi x)},
\qquad
\frac{\Gamma(x+1)^2}{\Gamma(2x)}
\sim2\sqrt\pi\,x^{3/2}2^{-2x}.
\]

The inverse sine has actual poles at the allowed large even dimensions in this probe coefficient. They reflect mixing with current double traces and cannot be bounded by a dimension-independent constant on the full real spectrum. A physical mixed-operator block must be treated before assigning a uniform bound.

## Conditional thermal product

For a separate probe interaction \(\alpha_\Delta\varphi W^2\) on the classical planar AdS\(_5\) black brane, [Grinberg–Maldacena, equation (4.9) and Appendix F](https://arxiv.org/html/2011.01004) gives, after extracting powers and fixing \(\beta=1\), the scale

\[
b_\Delta
\sim\alpha_\Delta\,\operatorname{poly}(\Delta)
\frac{(\pi/\sqrt2)^\Delta}{\sin(\pi\Delta/4)}.
\tag{12}
\]

The scalar's physical normalization changes polynomial factors, not this exponential rate. Combining the two specified probe vertices gives

\[
f_{jj\mathcal O}(\Delta)b_\Delta
\sim g_\Delta\alpha_\Delta\,\operatorname{poly}(\Delta)
\frac{[\pi/(2\sqrt2)]^\Delta}
{\sin(\pi\Delta/2)\sin(\pi\Delta/4)}.
\tag{13}
\]

Thus the growth of the probe one-point function alone overestimates the growth of its current OPE product. The vacuum current vertex supplies a compensating \(2^{-\Delta}\). In canonical large-\(N\) variables, the factors in \(g_\Delta\) and \(\alpha_\Delta\) must also be paired; the familiar \(N^{-1}\) cubic coupling can combine with an \(O(N)\) black-brane source to give a finite planar product.

If, additionally, all these scalar states obeyed the same probe formulas uniformly, the coupling product and inverse sine factors had a combined exponential bound \(e^{\kappa\Delta}\), and their density had rate \(s_H\), the absolute scalar-product shell rate would be at most

\[
s_H+\kappa+\log\frac{\pi}{2\sqrt2}.
\tag{14}
\]

The available margin below \(\tfrac12\log2\) would then be

\[
s_H+\kappa<0.241564475\ldots;
\]

for the full width \(1/8\), the corresponding margin is \(0.078785388\ldots\). These numbers are conditional diagnostics. They are not estimates for actual SYM data or for the complete inversion measure.

## Limit of the diagnostic

The coupling functions \(g_\Delta\) and \(\alpha_\Delta\) are not determined by Hagedorn state counting. Uniform separation from the two resonance sets is also unavailable. Most decisively, the large-mass saddle underlying (12) reaches string-scale curvature: at string level \(n\), its derivative-expansion parameter is of order \(\alpha'm^2\sim n\), as derived in [the string-tower discussion](current-ope.md). A fixed \(\varphi W^2\) vertex is therefore not a controlled thermal approximation to the complete fixed-coupling tower.

Equation (11) is a precise result for the canonical current vertex (2). Equation (13) explains why the combined kinematic exponent can be favorable. Neither supplies the missing thermal matrix-element or signed inversion-measure estimate isolated in [the Hagedorn norm analysis](hagedorn-thermal-norm.md), and the scalar calculation leaves high-spin families and their mixing untreated.

As a calculation check, direct 50-digit quadrature of (6) at \(\Delta=2.7,3.4\) agrees with (7) to the working precision. The ratio of (10) to the leading expression (11) is approximately \(0.7883,0.9107,0.9695\) at \(\Delta=40.5,100.5,300.5\), respectively, consistent with the stated inverse-dimension correction. These checks test the displayed probe calculation only.
