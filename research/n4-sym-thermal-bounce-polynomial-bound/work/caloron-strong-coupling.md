# Caloron size at strong coupling

The \(\rho^4\) coefficient in the leading D\((-1)\) probe potential is proportional to the thermal marginal one-point function. Using the first string correction to the black-brane dilaton gives

\[
\boxed{
\Delta S_{D(-1)}\big|_{\rho^4}
=\frac{45\pi^2\zeta(3)}8\,
N\lambda^{-5/2}(\pi\rho T)^4.
}
\tag{1}
\]

Its sign is suppressive at real size. Along \(\lambda_N=\sqrt N\), its coefficient is \(O(N^{-1/4})\), rather than the \(4N\) coefficient of the weak-coupling factor in [caloron-determinant.md](caloron-determinant.md). This is a quantitative comparison of controlled leading descriptions, not an all-coupling result for the complete instanton measure or the bounce amplitude.

## Probe potential

Use the problem's convention

\[
g_{\rm YM}^2=4\pi g_s,\qquad
\lambda=g_{\rm YM}^2N.
\]

For a unit D-instanton, the leading Dirac-Born-Infeld plus axion action is

\[
S_{D(-1)}=2\pi e^{-\Phi}-2\pi i C_0,
\qquad
S_0=\frac{2\pi}{g_s}=\frac{8\pi^2N}{\lambda}.
\tag{2}
\]

The D-brane tension convention, specialized to \(p=-1\), is given in [Green and Gutperle, hep-th/0002011, Eq. (2.3)](https://arxiv.org/abs/hep-th/0002011). The ordinary \(\theta=0\) black-brane background has constant axion. At the two-derivative level its dilaton is also constant, so (2) has no radial potential.

Write \(\Phi=\Phi_0+\varphi\) and

\[
w=(r_h/r)^4,\qquad
\gamma=\frac{\zeta(3)}{8\lambda^{3/2}}.
\]

The corrected dilaton of [Gubser, Klebanov and Tseytlin, hep-th/9805156v4, Eqs. (40)–(41)](https://arxiv.org/html/hep-th/9805156) is

\[
\varphi(r)=-\frac{45}{8}\gamma
\left(w+\frac{w^2}{2}+\frac{w^3}{3}\right)
\tag{3}
\]

at the displayed order. Their older gauge-coupling normalization has \(2\lambda_{\rm GKT}=\lambda\); the \(\gamma\) written here already uses the problem's convention. Expanding \(e^{-\varphi}\) in (2) gives the DBI-plus-dilaton contribution

\[
\boxed{
\Delta S^{(\alpha'^3)}_{D(-1)}(w)
=\frac{45\pi^2\zeta(3)}8\,
N\lambda^{-5/2}
\left(w+\frac{w^2}{2}+\frac{w^3}{3}\right).
}
\tag{4}
\]

For the real Euclidean exterior, \(0\leq w\leq1\). Therefore

\[
0\leq\Delta S^{(\alpha'^3)}_{D(-1)}(w)
\leq\frac{165\pi^2\zeta(3)}{16}N\lambda^{-5/2}.
\tag{5}
\]

Along the chosen sequence, the total vacuum action is \(8\pi^2\sqrt N\), while this entire displayed exterior thermal potential is \(O(N^{-1/4})\). It favors the boundary at this order but supplies no rank-growing localization potential on the exterior.

## Size dictionary

With the inverse-radius coordinate \(z=L^2/r\),

\[
w=(\pi Tz)^4
\tag{6}
\]

to the accuracy required in (4). The correction to the relation between \(r_h\) and \(T\) affects (4) only at higher order. The equality \(z=\rho\) is the vacuum instanton dictionary: the boundary profile sourced by a bulk D-instanton has the BPST form with size equal to its AdS radial position; see [Balasubramanian, Kraus, Lawrence and Trivedi, hep-th/9808017, Section 3](https://arxiv.org/abs/hep-th/9808017).

At finite temperature, only the leading near-boundary identification \(\rho/z\to1\) is used here. It gives (1). A relative \(O((\rho T)^4)\) change between the Schwarzschild inverse radius, a Fefferman–Graham coordinate, and a size defined by the boundary profile first changes the displayed potential at order \(\rho^8\). No global identification of the Harrington–Shepard size with \(z\) through the horizon is established.

## Marginal one-point function

Define the coupling operator with an explicit Euclidean-action convention,

\[
\mathcal O_\Phi=\frac{\partial\mathcal L_E}{\partial\Phi_0},
\qquad \Phi_0=\log\lambda+\text{constant at fixed }N.
\]

For the thermal-minus-vacuum free-energy density \(f\),

\[
\langle\mathcal O_\Phi\rangle_{\beta-\mathrm{vac}}
=\partial_{\log\lambda}f.
\tag{7}
\]

An operator defined with a positive source in the generating functional instead has the opposite sign. Equation (7) fixes the convention used below.

Let \(\Phi(z)=\Phi_0+\Phi_4z^4+\cdots\). The Euclidean bulk kinetic term, with
\(L^3/(2\kappa_5^2)=N^2/(8\pi^2)\) at leading planar order, gives

\[
\langle\mathcal O_\Phi\rangle_{\beta-\mathrm{vac}}
=-\frac{N^2}{2\pi^2}\Phi_4.
\tag{8}
\]

The sign follows from the outward normal at the small-\(z\) boundary. State-independent counterterms cancel in the thermal difference. The fixed-\(N\) Einstein-frame normalization is not differentiated as if \(N\) changed with \(\Phi_0\).

The strong-coupling free energy is

\[
f=-\frac{\pi^2N^2T^4}{8}
\left[1+\frac{15\zeta(3)}{8}\lambda^{-3/2}+\cdots\right].
\]

Hence

\[
\langle\mathcal O_\Phi\rangle
=\frac{45\pi^2\zeta(3)}{128}
N^2T^4\lambda^{-3/2}+\cdots,
\]

which agrees with (8) and
\(\Phi_4=-45\zeta(3)(\pi T)^4\lambda^{-3/2}/64\) from (3). Combining (2), (7), and (8) gives the useful leading-probe relation

\[
\boxed{
\Delta S_{D(-1)}\big|_{\rho^4}
=\frac{16\pi^4}{N\lambda}\rho^4
\langle\mathcal O_\Phi\rangle
=\frac{16\pi^4}{N}\rho^4\partial_\lambda f.
}
\tag{9}
\]

Thus the proposed \(N\lambda^{-5/2}\) power follows from two factors: the \(N/\lambda\) instanton action and the \(\lambda^{-3/2}\) thermal dilaton response. It is not obtained by protecting the ordinary thermal correlator.

## Weak-coupling comparison

There is a nontrivial coefficient check. In the same modern coupling convention, [Andersen, Du, Strickland and Tantary, 2111.12160v2, Eqs. (1) and (20)](https://arxiv.org/html/2111.12160) uses the above strong-coupling normalization and gives

\[
f=-\frac{\pi^2(N^2-1)T^4}{6}
+\frac{(N^2-1)\lambda T^4}{4}
+O(\lambda^{3/2}).
\tag{10}
\]

Formally inserting its leading planar derivative into (9) gives

\[
\frac{16\pi^4}{N}\rho^4\partial_\lambda f
=4N(\pi\rho T)^4+o(N).
\tag{11}
\]

This is exactly the leading small-size exponent of the nonzero-mode-plus-orientation factor calculated in [caloron-determinant.md](caloron-determinant.md). The matching is evidence for organizing the local size potential through the marginal operator. It is not a derivation of an all-coupling identity for the full caloron measure: (9) was derived from the leading bulk probe, while the weak calculation concerns specified determinant and saturation factors. The core zero modes, insertions, and the complete measure have not been equated by this check.

Protection of the vacuum marginal two-point normalization does not by itself protect a fixed-size instanton insertion. R symmetry also permits other singlets, including Konishi and scalar mixtures, whose absence from a proposed small-instanton OPE would need a separate argument. The one-loop quadratic cancellation in the known weak weight is not an all-coupling exclusion of those channels. No scope-matching protection theorem for (9) as a complete thermal-measure identity was identified.

In particular, the weak expression \(N F(x)\sim4Nx^4\) cannot be continued by keeping its coefficient independent of \(\lambda\). Within the leading strong-coupling probe potential, a formal quartic width would be

\[
x_{\rm formal}\sim N^{-1/4}\lambda^{5/8}.
\]

For \(\lambda=\sqrt N\), this grows as \(N^{1/16}\) and exits the small-size regime. This is a failure of that proposed UV-localization argument, not a determination of the actual large-size saddle. More generally, the displayed coefficient changes from growing to shrinking when a trajectory \(\lambda=N^a\) crosses \(a=2/5\).

## Compact complex region

Equation (4) also gives a precise fixed-order statement after radial complexification. On any fixed compact \(w\)-domain with \(|w|\leq R\),

\[
\left|\Delta S^{(\alpha'^3)}_{D(-1)}(w)\right|
\leq\frac{45\pi^2\zeta(3)}8
N^{-1/4}\left(R+\frac{R^2}{2}+\frac{R^3}{3}\right)
\tag{12}
\]

along \(\lambda_N=\sqrt N\). Therefore the exponential of this displayed potential tends uniformly to one on that compact domain. It cannot itself generate amplification of the form \(e^{cN}\) there. The same consequence would hold for a full probe potential only if its omitted terms had a suitable uniform remainder bound; the first-order background calculation does not supply that theorem.

This does not control radial regions whose \(|w|\) grows with \(N\), the string-curvature region, or the contour of the complete instanton integral. It also does not identify the external insertion continuation \(\gamma\) with a particular radial D-instanton path. An exponential found by continuing a weak-coupling BPST model is consequently not an exact SYM counterexample merely because its bare instanton factor is \(e^{-8\pi^2\sqrt N}\).

## Remaining scope

The known \(\alpha'^2\) D-brane curvature terms of [Bachas, Bain and Green, hep-th/9903210](https://arxiv.org/abs/hep-th/9903210) require worldvolume tangent contractions and vanish for a pointlike D\((-1)\) on the constant-leading-dilaton background. This supports using (2) at that order, but is not an all-order theorem excluding additional disk or flux couplings. Local covariance also makes the dilaton the natural linear dimension-four scalar response: a point probe has no tangent tensor with which to couple linearly to a traceless stress-tensor mode. Neither observation determines the entire thermal measure.

The calculation establishes the coefficient, sign, and rank scaling of the DBI-plus-corrected-dilaton potential, its marginal-one-point interpretation, and its agreement with the leading weak coefficient. It supplies a quantitative reason not to extrapolate the weak \(e^{-NF(x)}\) factor unchanged to \(\lambda_N=\sqrt N\). Establishing an all-coupling small-instanton OPE, the remaining measure and vertex factors, and a uniform continuation estimate remains necessary for a conclusion about #117.
