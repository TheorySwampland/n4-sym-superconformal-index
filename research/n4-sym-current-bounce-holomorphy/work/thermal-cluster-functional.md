# Direct thermal norm and the continued cluster

There is a useful direct norm for the complete current trace that avoids estimating individual thermal one-point functions: the positive spectral norm in the relativistic KMS tube. It controls the principal trace branch at every interior residue point of the complete angular reconstruction near the bounce. The full integration region still has no common margin, and this principal-branch bound does not control the prescribed wound branch.

A second result rules out a natural repair of the earlier screening argument. Deforming the beta-integration variable into the complex plane cannot put all residue points in directly damped spatial-transfer tubes. Every contour joining its two endpoints passes through a point requiring at least half a thermal unit of transfer damping at the bounce. The divergence for a smaller damping regulator follows from the positive current spectral measure and the full local vacuum scaling limit, already at each fixed finite \(N\).

These results sharpen the available positive norm and the obstruction to using it. Neither is a counterexample to the requested holomorphic continuation, and the exact thermal cluster norm remains unproved.

## Additional local input

The target assumes a planar limit only after spatial integration on the physical time strip. This note does not silently enlarge that assumption to a local complex-spacetime theorem.

For the first result, suppose the local Hermitian current components satisfy the relativistic KMS condition, with locally finite positive spectral Laplace norms. With \(\beta=1\), our ordering uses

\[
W_A(T,X)=\int e^{-i\omega T+ikX}\,d\rho_A(\omega,k),
\qquad d\rho_A\geq0,
\]

and its tube is

\[
T=t-i\sigma,\qquad X=x+i\eta,
\qquad |\eta|<\sigma<1-|\eta|.
\tag{1}
\]

Transverse real coordinates can be included; only one complex spatial direction is needed here. For local unsmeared fields, the statements can first be made with an insertion regulator and then with the usual distributional boundary prescription.

This is stronger than ordinary KMS. [Bros–Buchholz, equation (4)](https://arxiv.org/html/hep-th/9511022) state the corresponding tube, with the reversed ordering convention. Their [thermodynamic construction](https://arxiv.org/html/hep-th/9807099) requires phase-space control and control of boundary effects in the thermal limit. Those hypotheses and planar uniformity have not been proved for this unit's current from the stated physical-strip inputs. The use below is therefore an explicitly conditional additional local estimate.

The second result uses a different set of finite-\(N\) local inputs already natural in [thermal angular analyticity](thermal-angular.md): spatial reflection positivity, the causal screening bound, and full Euclidean vacuum short-distance scaling of a normalized current component. Its proof does not assume the first result or any uniformity in \(N\).

## Positive functional for the principal trace

Positivity gives the exact bound

\[
|W_A(t-i\sigma,x+i\eta)|
\leq\mathcal N_A(\sigma,\eta),
\qquad
\mathcal N_A(\sigma,\eta)
=\int e^{-\sigma\omega-k\eta}\,d\rho_A(\omega,k).
\tag{2}
\]

The Euclidean trace is a finite signed sum of these Hermitian-component functions, with the fixed temporal Wick phase retained. Thus \(\mathcal N=\sum_A\mathcal N_A\) bounds the full trace. Equation (2) is a bound on the complete current spectrum, with no sum over exchanged primary one-point functions. Cauchy estimates give bounds for its derivatives on smaller tube compacts.

Use the inversion coordinates

\[
z=\tau+iX,\qquad\bar z=\tau-iX,\qquad T=-i\tau.
\]

Then \(\operatorname{Re}z=\sigma-\eta\), \(\operatorname{Re}\bar z=\sigma+\eta\), so (1) is exactly

\[
\boxed{0<\operatorname{Re}z<1,
\qquad0<\operatorname{Re}\bar z<1.}
\tag{3}
\]

This is a direct physical-time thermal domain, distinct from the auxiliary screening tubes \(\operatorname{Im}z>0,\operatorname{Im}\bar z<0\) and its reverse. The two cannot be conflated, but both can be used where their physical branches agree.

## Interior residue bound through the bounce

The complete angular reconstruction in [KMS angular projection](kms-angular-projection.md) has residue coordinates

\[
z=2iut,\qquad\bar z=2iub,
\qquad t>0,\ b>0,\ t+b\leq1.
\tag{4}
\]

Let \(y=\operatorname{Im}u>0\). Translate both coordinates by the thermal period one. On the principal branch, (3) becomes

\[
0<1-2yt<1,\qquad0<1-2yb<1,
\]

or simply

\[
\boxed{0<y<\frac1{2\max(t,b)}.}
\tag{5}
\]

In particular, the retarded bounce \(u_b=(1+i)/2\) lies strictly inside this domain for every interior point of the triangle. This improves the available principal-branch estimate: the bound comes from the complete positive thermal spectral functional (2), rather than a thermal-to-radial norm comparison. No constraint on \(\operatorname{Re}u\) is imposed by this tube calculation.

For a trimmed triangle \(t,b\geq d>0\), \(t+b\leq1\), one has \(\max(t,b)\leq1-d\). The common direct domain is therefore

\[
0<\operatorname{Im}u<\frac1{2(1-d)}.
\tag{6}
\]

The precise distance of the translated coordinates from the four faces of (3) is

\[
m(u,t,b)
=\min\{2y\min(t,b),\ 1-2y\max(t,b)\}.
\tag{7}
\]

At the bounce, \(m\geq d\). On a compact interval \(0<y_-\leq y\leq y_+<1/[2(1-d)]\), it is bounded below by \(\min(2y_-d,1-2y_+(1-d))>0\). Consequently (2) controls the principal complete trace and its derivatives uniformly over the trimmed triangle, at each fixed finite \(N,\lambda\).

The full triangle has no such strict margin. For every \(y>1/2\), an open endpoint region with \(t>1/(2y)\) lies outside (3). Its size tends to zero as \(y\downarrow1/2\), but any open neighborhood of the bounce contains such values of \(y\). Therefore the direct tube alone supplies no full-neighborhood integral majorant.

This estimate also does not identify the branch needed by the reconstruction. The primitive there contains two paths differing by a winding around a lightcone image. The product of strips (3) is simply connected and excludes the image hyperplanes around which those paths wind. Thermal translation carries the loop to another image; it does not contract it. Applying (2) to the endpoint coordinate of a wound branch would discard precisely the analytic information that the primitive retains.

## Complex beta contour obstruction

One might instead deform the beta variable so that every residue point lies in a directly damped auxiliary screening tube. There is a quantitative obstruction even when the beta path is allowed to be complex.

Fix \(u\) with \(r=\operatorname{Re}u>0\), and first consider the outer primitive endpoint, where

\[
z(t)=2iut,\qquad\bar z(t)=2iu(1-t).
\tag{8}
\]

Let \(t:[0,1]\to\mathbb C\) be any continuous contour with \(t(0)=0\), \(t(1)=1\). The continuous real function \(f=\operatorname{Re}(ut)\) runs from zero to \(r\), hence attains \(r/2\). At such a point,

\[
\operatorname{Im}z=\operatorname{Im}\bar z=r.
\tag{9}
\]

Both imaginary parts have the same strictly positive sign, so neither direct screening ordering applies. This argument uses no restriction on the shape or length of the complex contour.

The obstruction is not confined to the measure-zero outer endpoint of the primitive. Keep its original real integration parameter \(0<s<1\), so \(b=s(1-t)\). On every beta contour, \(f\) passes through \(sr/(1+s)\), where

\[
\operatorname{Im}z=\operatorname{Im}\bar z
=r_s:=\frac{2sr}{1+s}.
\tag{10}
\]

As \(s\uparrow1\), \(r_s\uparrow r\). There is thus no uniform repair by a complex beta contour while retaining the original real primitive parameter. This does not rule out every possible joint deformation of both integrations or a different representation of the correlator.

## Minimal positive transfer regulator

For a reflected Hermitian current component, write the auxiliary positive spectral representation as

\[
G_A(z,\bar z)
=\int e^{iq_+z-iq_-\bar z}\,d\mu_A,
\qquad q_\pm=\frac{E\pm P}{2}\geq0.
\tag{11}
\]

At (9), the absolute value of the exponential is \(e^{-rP}\). Inserting a positive Euclidean transfer damping \(e^{-\delta E}\) gives the norm candidate

\[
\mathcal Q_A(\delta,r)
=\int e^{-\delta E-rP}\,d\mu_A.
\tag{12}
\]

For \(\delta>r\), the cone support implies

\[
\mathcal Q_A(\delta,r)
\leq\int e^{-(\delta-r)E}\,d\mu_A,
\tag{13}
\]

which is a separated positive local norm. For \(0\leq\delta<r\), (12) diverges under the finite-\(N\) current UV assumptions specified below. Reversing the ordering replaces \(P\) by \(-P\), with the same conclusion.

Equation (10) gives the corresponding requirement \(\delta\geq r_s\) for each inner primitive point. Since \(r_s\to r\), any direct-positive-norm strategy of this kind needs at least \(\delta\geq\operatorname{Re}u\) uniformly over the complete integral. At the bounce,

\[
\boxed{\delta\geq\tfrac12.}
\tag{14}
\]

Restoring units, this is a transfer distance at least \(\beta/2\). It is not an arbitrarily small ultraviolet insertion regulator. Strict inequality guarantees the elementary estimate; the borderline value is not asserted finite. A fixed ordering or a poorly chosen beta path can require still more damping.

## Current ultraviolet proof of divergence

Choose a current component tangent to the reflection plane and transverse to the compact direction. Include the two noncompact transverse momenta in its positive measure. The auxiliary vacuum current density, in the normalization \(C_J=1\), is

\[
d\mu_a^{\rm vac}
=\frac{E^2-P^2-|\mathbf p_\perp|^2+p_a^2}{96\pi}
\mathbf1_{E>\sqrt{P^2+|\mathbf p_\perp|^2}}
\,dE\,dP\,d^2\mathbf p_\perp.
\tag{15}
\]

Only strict positivity on an interior timelike cone shell is needed. For completeness, (15) follows from the separated Euclidean identity

\[
\frac{\delta_{ab}-2x_ax_b/x^2}{(x^2)^3}
=\frac1{12}(\delta_{ab}\partial^2-\partial_a\partial_b)(x^2)^{-2},
\]

the renormalized Fourier transform \(\mathcal F[(x^2)^{-2}]=-\pi^2\log p^2\), and its timelike discontinuity. With \(G=\int(d^4p/(2\pi)^4)e^{-iEt+i\mathbf p\cdot\mathbf x}\widetilde G\), the Wightman tensor is \((\pi^3/6)\mathbf1_{E>0}\mathbf1_{E^2>|\mathbf p|^2}(p_ap_b+\delta_{ab}(E^2-|\mathbf p|^2))\). Direct integration of (15) against \(e^{-sE}\) gives \(s^{-6}\), as required by the normalized Euclidean component at transfer separation \(s\).

At fixed finite \(N,\lambda\), assume the full local Euclidean scaling limit

\[
R^{-6}G_A(s/R,\mathbf x/R)
\longrightarrow G_A^{\rm vac}(s,\mathbf x),
\qquad s>0,
\tag{16}
\]

and positive spectral support in \(E\geq\sqrt{P^2+|\mathbf p_\perp|^2}\). The latter follows from the screening mass bound and ordinary Lorentz invariance in the uncompactified auxiliary directions. Equation (16) is the full identity-OPE scaling statement, not merely the diagonal estimate \(G_A(s,0)\sim s^{-6}\).

Define the scaled measure \(\mu_R(A)=R^{-6}\mu_A(RA)\). Although compact momentum is discrete before scaling, its rescaled spacing tends to zero. The scaling limit (16) and positivity imply vague convergence \(\mu_R\to\mu_A^{\rm vac}\) on compact cone shells. One direct proof is to damp by \(e^{-s_0E}\): the damped measures have convergent total masses, and their tails satisfy

\[
\int_{E>L}e^{-s_0E}\,d\mu_R
\leq e^{-s_0L/2}R^{-6}G_A(s_0/(2R),0).
\tag{17}
\]

They are tight, using the cone support to control all momentum components. Every subsequential limit has the Laplace–Fourier transforms fixed by (16), which uniquely determine the damped vacuum measure. Removing the fixed damping on compact sets proves the asserted vague convergence.

For \(\delta<r\), choose a compact interior cone shell \(A\) with \(P<0\) and

\[
\delta E+rP<-c<0.
\]

It exists by taking \(-P/E\in(\delta/r,1)\) and sufficiently small transverse momentum. Equation (15) assigns it positive measure. Therefore

\[
\begin{aligned}
\mathcal Q_A(\delta,r)
&\geq e^{cR}\mu_A(RA)\\
&=e^{cR}R^6\left[\mu_A^{\rm vac}(A)+o(1)\right]
\longrightarrow\infty.
\end{aligned}
\tag{18}
\]

This establishes divergence of the proposed positive norm, not divergence of the analytically continued correlator. Oscillatory continuation or a different representation can remain finite even when this particular Laplace integral does not exist.

Finite trace or spin grouping cannot repair a bound obtained by applying the triangle inequality to the separate reflected components at these points: one of the positive norms is already infinite. A bound exploiting cancellations before the positive estimate is a different possible route, and is not excluded by (18).

## Consequence for the grouped thermal functional

The current trace can be bounded directly without thermal one-point sums on the principal relativistic KMS branch. For a cluster or angular contour contained in a compact subset of that branch, (2) and Cauchy estimates provide the needed complete-function bound. This is a useful alternative to a thermal radial Hilbert-space norm, conditional on the local relativistic KMS input.

Two unresolved estimates remain when applying it to the actual reconstruction:

* A comparison between the prescribed transported monodromy branch and a positive local thermal norm. The required comparison must keep the branch word; equality of endpoint coordinates is insufficient.
* A crossed endpoint estimate that survives the complete \((t,b)\) triangle and the planar limit. The direct physical-time tube loses its margin there, while a complex beta deformation cannot make the auxiliary positive norm usable with a vanishing transfer regulator.

Neither problem is solved by diagonalizing or grouping the QSC spectrum. The matrix-moment theorem in [finite-coupling spin domain](finite-coupling-spin-domain.md) remains a valid alternative if its exact thermal operator norm can be proved. The new results identify a direct positive functional for the interior and a quantitative restriction on how positive transfer estimates can approach the remaining endpoint. The yes-or-no target remains open; these derivations have not undergone a separately commissioned independent review.
