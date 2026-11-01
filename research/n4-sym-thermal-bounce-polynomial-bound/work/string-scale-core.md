# String-scale core

The next approximation beyond [string-reflection.md](string-reflection.md) retains the full transverse geometry in string units. It yields a definite Kasner asymptotic and a nonzero leading type-II correction. A formal larger-duality chain relates its classical exponents to compactified eleven-dimensional Milne space, but does not give an exact sigma model or a scattering bound for #117. The global geometry and the transformed probe prevent interpreting the flat covering metric as a solution of the research problem.

## Scaling limit

Use the string-frame convention \(L=r_h=1\), and write

\[
\epsilon=\alpha'/L^2=\lambda^{-1/2}=N^{-1/4},
\qquad g_s=\frac{\epsilon^2}{4\pi}.
\]

In the classical black-brane metric set

\[
r=\epsilon^{1/4}y,\qquad
t=\epsilon^{3/4}T,\qquad
\mathbf x=\epsilon^{1/4}\mathbf X,
\qquad \boldsymbol\theta=\boldsymbol\theta_0+\epsilon^{1/2}\mathbf Y,
\]

where \(\boldsymbol\theta\) are local coordinates on \(S^5\). Direct substitution gives

\[
\frac{ds_s^2}{\alpha'}=
\frac{1-\epsilon y^4}{y^2}dT^2
-\frac{y^2}{1-\epsilon y^4}dy^2
+y^2d\mathbf X^2+d\mathbf Y^2+O(\epsilon).
\]

At fixed scaled coordinates, the limiting classical metric is

\[
d\hat s_0^2=-y^2dy^2+y^{-2}dT^2+y^2d\mathbf X^2+d\mathbf Y^2.
\]

Putting \(\tau=y^2/2\), and absorbing constant factors in spatial coordinates, gives a ten-dimensional Ricci-flat Kasner metric with exponents

\[
(p_1,\ldots,p_9)=(-1/2,1/2,1/2,1/2,0,0,0,0,0),
\qquad \sum p_i=\sum p_i^2=1.
\]

It is curved:

\[
\hat R_{abcd}\hat R^{abcd}=
\frac{9}{2\tau^4}=\frac{72}{y^8}.
\]

Thus at fixed \(y=O(1)\), no power of \(\epsilon\) suppresses additional string derivative corrections. The weak-curvature overlap is \(1\ll y\ll\epsilon^{-1/4}\), rather than the entire core.

## Flux and probe

In a convention where the NSNS action carries \(e^{-2\Phi}\) and the RR kinetic term does not, the classical flux is

\[
F_5=\frac{4L^4}{g_s}
(\operatorname{vol}_{AdS_5}+\operatorname{vol}_{S^5}).
\]

Its pullback to the scaled patch has

\[
\frac{F_5}{\alpha'^2}=
\frac{4\sqrt\epsilon}{g_s}
\left[y^3dT\wedge dy\wedge d^3X+d^5Y+O(\epsilon)\right].
\]

Although this raw field normalization grows as \(\epsilon\to0\), the combination that couples to the local string equations is \(e^\Phi F_5/\alpha'^2=O(\sqrt\epsilon)\), and its stress is \(O(\epsilon)\). The local limit does not remove the globally quantized flux; it dilutes it in string units. Write \(\Phi=\log g_s+\varphi\). Schematically, the surviving NSNS tree action is

\[
S_{\rm tree}\sim g_s^{-2}
\int\sqrt{-\hat g}\,e^{-2\varphi}
\left[\hat R+4(\partial\varphi)^2+
\text{all string derivative terms}\right].
\]

Genus corrections are formally weighted by \(g_s^2=O(N^{-1})\). Their uniform suppression would still require control of the corrected dilaton and of the continued amplitudes. Small asymptotic \(g_s\) alone does not provide that control.

The Fourier source scales as

\[
e^{-i\omega t+i\mathbf k\cdot\mathbf x}
=e^{-i\Omega T+i\mathbf K\cdot\mathbf X},
\quad \Omega=\epsilon^{3/4}\omega,
\quad \mathbf K=\epsilon^{1/4}\mathbf k.
\]

Fixed core momenta reproduce \(\omega\sim N^{3/16}\), \(k\sim N^{1/16}\), and \(k\sim\omega^{1/3}\). Since \(T\) is spacelike inside the horizon, \(\Omega\) is a Kasner spatial momentum, not a positive scattering energy. At the classical scalar level,

\[
\phi''+y^{-1}\phi'+(\Omega^2y^4+K^2)\phi=0.
\]

The fixed bulk mass has \(m^2\alpha'=-3\epsilon\to0\), and an \(l=3\) sphere harmonic has local Laplacian eigenvalue \(21\epsilon\to0\). Its local variation vanishes, but the metric/RR polarization and the vacuum-normalized outer matching of the chiral-primary vertex remain essential. A locally constant harmonic does not identify the full string vertex with a free scalar.

## Explicit correction

The first known type-II correction supplies a concrete obstruction to treating \(\hat g_0\) with constant dilaton as an exact background. In the conventional Einstein-frame scheme of [Gubser, Klebanov and Tseytlin, hep-th/9805156v4, Eqs. (17), (20), (40), (41)](https://arxiv.org/html/hep-th/9805156), the correction contains \(\gamma e^{-3\varphi/2}W\), with

\[
\gamma=\gamma_0\epsilon^3,\qquad
\gamma_0=\frac{\zeta(3)}8,\qquad
W=180r^{-16}.
\]

The scaled invariant is \(\hat W=\epsilon^4W=180y^{-16}\). The dilaton equation in the overlap therefore has the nonzero source

\[
\hat\Box\varphi=\frac32\gamma_0\hat W
=270\gamma_0 y^{-16}.
\]

For a function of \(y\), the leading operator is
\(\hat\Box f=-y^{-3}(yf')'\). Hence the matching tail is

\[
\boxed{\varphi(y)=-\frac{15\gamma_0}{8}y^{-12}+\cdots.}
\]

It is precisely the limit of the \(\gamma r^{-12}\) term in the known corrected black-brane dilaton. The terms \(\gamma r^{-8}\) and \(\gamma r^{-4}\) vanish in this scaling. The leading correction thus survives as a function of \(y\); it is not small in \(\epsilon\).

The full ten-dimensional completion in the same source's note added, Eqs. (72)–(74), has an Einstein-frame sphere breathing mode

\[
\nu(y)=\frac{15\gamma_0}{32}y^{-12}+\cdots.
\]

Frame conversion matters. The string-frame spectator factor is \(e^{2\nu+\varphi/2}\), whose displayed \(y^{-12}\) coefficient cancels. In the source's five-dimensional radial gauge, the corresponding string-frame metric tail is

\[
\begin{aligned}
d\hat s_s^2={}&y^{-2}\left[1+\frac{85\gamma_0}{2}y^{-12}+\cdots\right]dT^2\\
&-y^2\left[1-\frac{575\gamma_0}{2}y^{-12}+\cdots\right]dy^2\\
&+y^2\left[1-\frac{5\gamma_0}{2}y^{-12}+\cdots\right]d\mathbf X^2
+d\mathbf Y^2+\cdots.
\end{aligned}
\]

The numerical metric coefficients depend on radial gauge and field convention. The relevant conclusion is the nonzero source and the surviving correction, not an invariant significance for each coefficient. These expressions are asymptotic data at large \(y\), not a resummation valid at \(y=O(1)\) or a proof that the dilaton remains bounded deeper in the core. Field redefinitions can redistribute the corrections; no exact background or vertex follows by setting them to zero in a convenient variable.

## Duality connection

Factorized T-duality alone only reverses selected Kasner exponents and shifts the dilaton. More generally, for a diagonal homogeneous NSNS metric with constant dilaton, the leading generalized-metric invariant

\[
\frac{\operatorname{Tr}(D\mathcal S)^4}
{[\operatorname{Tr}(D\mathcal S)^2]^2}
=\frac{\sum_i p_i^4}{2(\sum_i p_i^2)^2}
\]

equals \(1/8\) here, whereas ordinary flat Milne with exponents \((1,0,\ldots,0)\) gives \(1/2\). Thus a constant \(O(d,d)\) transformation does not map this asymptotic directly to flat Milne. This is not an obstruction to a larger chain including S-duality and an eleven-dimensional lift.

Indeed such a larger chain works algebraically at the classical level. Let \(q=d\Phi/d\log\tau\), and temporarily suppose the required directions are spatial circles. T-dualize the negative-exponent direction \(T\) and one spectator \(Y_1\), keeping the theory IIB. Then apply IIB S-duality, T-dualize the five spectator directions, and lift the resulting IIA background:

| Stage | Spatial exponent | Dilaton exponent \(q\) |
| --- | --- | --- |
| Initial IIB | \((-1/2,1/2^3,0^5)\) | \(0\) |
| \(T_{T,Y_1}\) | \((1/2^4,0^5)\) | \(1/2\) |
| S-duality, new proper time | \((1/3^4,-1/3^5)\) | \(-2/3\) |
| \(T_{Y_1\cdots Y_5}\), IIA | \((1/3^9)\) | \(1\) |

The S step uses \(d\sigma\propto\tau^{-1/4}d\tau\), so \(\sigma\propto\tau^{3/4}\). For the final IIA fields, the standard lift

\[
ds_{11}^2=e^{-2\Phi_A/3}ds_{10,s}^2+e^{4\Phi_A/3}d\chi^2
\]

has nine static spatial scale factors and a circle linear in eleven-dimensional proper time. Its covering geometry is flat Milne. Compactified Kasner duality is the setting of [Banks, Fischler and Motl, hep-th/9811194](https://arxiv.org/abs/hep-th/9811194). The isotropic ten-dimensional endpoint above is also the classical reduction of the compactified Milne background studied by [Niz and Turok, 0704.1727](https://arxiv.org/html/0704.1727); their perturbative corrected-field analysis does not determine passage through the singularity.

## Parameter and charge

The formal chain does not lose its compactification parameters. To see this, assign period \(2\pi\) to the auxiliary coordinates and initial scale factors

\[
a_T=A\tau^{-1/2},\qquad
a_{X_i}=B_i\tau^{1/2},\qquad
a_{Y_j}=C_j,\qquad e^\Phi=g.
\]

Define \(G=g/(AC_1)\) and \(E=(\prod_j C_j)/C_1^2\). After the first T-duality and S-duality, the proper time is
\(\sigma=(4/3)G^{-1/2}\tau^{3/4}\). After the last five T-dualities,

\[
e^{\Phi_A}=\frac34\frac{G^2}{E}\,\sigma
=\frac{3g^2}{4A^2\prod_j C_j}\,\sigma.
\]

The eleven-dimensional result can be written

\[
ds_{11}^2=-dU^2+ds_{9,\mathrm{static}}^2
+\left(\frac{g^2}{2A^2\prod_j C_j}\right)^2 U^2d\chi^2,
\qquad \chi\sim\chi+2\pi.
\]

Its boost identification has rapidity \(\pi g^2/(A^2\prod_jC_j)\). Thus the local exponent algebra supplies no intrinsic Milne-quotient parameter until auxiliary radii are specified. In particular, declaring the covering metric flat does not remove the shrinking-circle fixed point.

The probe also changes. In an auxiliary torus model, a nonzero momentum quantum along \(T\), representing the scaled \(\Omega\), follows the charge chain

\[
P_T\ \xrightarrow{T_T}\ {m F1}(T)
\ \xrightarrow{S}\ {m D1}(T)
\ \xrightarrow{T_{Y_1\cdots Y_5}}\ {m D6}(T,Y_1,\ldots,Y_5)
\ \xrightarrow{M}\ {m KK\ monopole}.
\]

This is a charge-tracking statement in the compactified model, not a construction of the transformed \(O_3\) vertex. The D6/eleven-dimensional monopole relation is described by [Townsend, hep-th/9501068](https://arxiv.org/abs/hep-th/9501068). Even the simple momentum component of the probe therefore does not become a free eleven-dimensional graviton.

## Scope of the connection

* The five \(Y_j\) are tangent directions in a local sphere patch, not five global torus isometries of \(S^5\). The original \(T\) descends from noncompact boundary time; it is spacelike only inside the horizon. Compactifying it is not an innocuous regulator of the prescribed thermal state. The three boundary spatial directions are also noncompact.
* The exponent and parameter transformations above are exact algebra for the classical toroidal ansatz. They are not an all-order duality construction of the corrected black-brane core. T-duality and uplift require corrected field maps; S-duality also reorganizes string perturbation theory. The nonzero original IIB tree-level \(R^4\) source cannot be identified solely with a local eleven-dimensional curvature term on the flat cover. Wrapped states, quotient effects, and different perturbative orders are not removed by the classical chain. There is no contradiction between that source and the formal flat lift.
* A flat boost-orbifold cover does not guarantee finite interacting amplitudes. [Berkooz, Craps, Kutasov and Rajesh, hep-th/0212215](https://arxiv.org/abs/hep-th/0212215) find divergent scattering contributions tied to backreaction in a boost orbifold. This is an obstruction to a shortcut based on flatness, not a counterexample to #117.
* Symmetry-based all-order homogeneous actions can organize background corrections, but leave undetermined string coefficients and do not determine general finite-frequency fluctuations. These limitations are explicit in [Gürsoy, Marto and Préau, 2604.21447, Section 2](https://arxiv.org/html/2604.21447#S2). No inspected source provides the required corrected Kasner sigma model together with the thermal state, transformed vertex, and selected complex cycle.

The full core scaling does explain the candidate polynomial prefactor: the classical \(\Delta=3\) spectral weight \(\omega^2\) supplies \(\epsilon^{-3/2}\), and \(d\omega\,d^3k\) supplies another \(\epsilon^{-3/2}\). If the reflected contribution had a uniformly integrable core limit with controlled outer matching and remainder, its endpoint would scale as \(\epsilon^{-3}=N^{3/4}\asymp c_N^{3/8}\). The required integrability and remainder estimate remain unproved. The substantive result of this batch is the corrected asymptotic problem and its formal duality connection, not the polynomial bound.
