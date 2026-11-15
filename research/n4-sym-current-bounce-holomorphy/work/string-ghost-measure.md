# Hyperbolic ghost measure factor

Two previously missing ghost factors can be controlled uniformly in valence in an explicit punctured-hyperbolic normalization. The normalized \(b\)-zero-mode saturation equals the Weil–Petersson volume form exactly, and the Serre-dual nonzero determinant has an exponential upper bound. Smooth odd-moduli constraints also remove the point-evaluation conditioning responsible for the PCO obstruction in [the valence calculation](string-background-valence.md): an orthonormal constraint frame selects only the global \(\beta\) zero modes, while the negative-weight Dolbeault inverse has a topology-independent curvature gap.

These are actual determinant and operator factors. They do not yet bound the complete geometric Type-II top-form. The accompanying [grafted metric comparison](grafted-metric-comparison.md) proves a uniform core-norm estimate and bounds the integrated matter/canonical-antighost product directly by punctured WP volume, without a grafting-Jacobian bound. The puncture/local-coordinate trivializations and the off-shell boundary-state norms still have to be matched. Localization and gluing of the smooth odd slice, and its supercurrent top coefficient, remain unproved.

## Punctured hyperbolic convention

Let \(X\) be a complete genus-zero hyperbolic surface with \(n\geq3\) labeled cusps. Write its metric as \(ds^2=\rho(z)|dz|^2\), and let \(m=n-3\). The \(L^2\) holomorphic quadratic differentials have at most simple poles at the cusps and form a complex vector space \(\mathcal Q(X)\) of dimension \(m\).

For a basis \(\phi_a(z)dz^2\) and harmonic Beltrami representatives \(\mu_j\,d\bar z/dz\) of local moduli tangent vectors, define

\[
G_{ab}=\int_X\frac{\phi_a\overline{\phi_b}}{\rho}\,d^2z,
\qquad
B_{ja}=\int_X\mu_j\phi_a\,d^2z.
\tag{1}
\]

The harmonic representatives are linear combinations of \(\overline{\phi_a}/\rho\). Consequently their WP metric matrix is

\[
H_{\rm WP}=BG^{-1}B^\dagger.
\tag{2}
\]

This is the complete punctured-surface WP metric, denoted \(\omega_{\rm WP}^{\rm cusp}\) below. It is not silently identified with the WP metric on the bordered surfaces used to define hyperbolic string vertices.

## Antighost zero-mode determinant

Expand the holomorphic antighost zero mode as \(b_0(z)=\sum_a\beta_a\phi_a(z)\), with Grassmann coefficients \(\beta_a\). Normalize its Berezin measure using the \(L^2\) metric \(G\). The holomorphic saturation of the \(m\) insertions \(b(\mu_j)=\int\mu_jb\) is then

\[
\int[d\beta]_{L^2}\prod_{j=1}^m b_0(\mu_j)
=\frac{\det B}{\sqrt{\det G}}.
\tag{3}
\]

For example, changing to an orthonormal quadratic-differential basis multiplies the Grassmann coefficient measure by the inverse determinant of the basis change, giving precisely the denominator in (3). The antiholomorphic sector gives its conjugate. Thus

\[
\boxed{
\frac{|\det B|^2}{\det G}=\det H_{\rm WP}.
}
\tag{4}
\]

Multiplying the coordinate volume form yields

\[
\boxed{
(\text{normalized }b\text{-zero top form})
=\frac{(\omega_{\rm WP}^{\rm cusp})^m}{m!}.
}
\tag{5}
\]

Fixed \(2\pi\) choices for each insertion multiply this by a constant to the power \(m\), which is harmless for a valence radius. There is no \(m!\) loss from estimating each insertion separately. In orthonormal tangent and dual quadratic-differential frames the determinant factor is exactly one.

This is the genuine zero-mode factor of the punctured \(L^2\) Dolbeault complex for vector fields vanishing at the cusps. Its cokernel is \(\mathcal Q(X)\); its kernel is zero. The relevant kernel and cokernel description is given in [Albin–Rochon, arXiv:0801.2127, section 3](https://arxiv.org/html/0801.2127#S3).

In the original sphere-CFT prescription, by contrast, one has external \(c\)-insertions and the three conformal Killing modes. Moving to the punctured \(L^2\) complex absorbs that data into a determinant-line and puncture trivialization. Equation (5) does not discard those factors or prove that their absolute norm is one in the earlier oscillator convention.

## Nonzero determinant upper bound

Specify the Serre-dual spectral prescription

\[
\mathcal D_{bc}(X):=\det{}'_{\rm Teo}\Delta_2,
\tag{6}
\]

where \(\Delta_2\) is the quadratic-differential Laplacian and its regularized determinant includes the continuous spectrum. This is a concrete choice of the nonzero ghost determinant normalization.

[Teo, arXiv:2104.00895, Theorem 6.2 and Eq. (6.6)](https://arxiv.org/html/2104.00895#S6) gives

\[
\mathcal D_{bc}(X)=C_2(n)Z_X(2).
\tag{7}
\]

For a torsion-free genus-zero surface, the constant in that convention simplifies to

\[
C_2(n)=8e^{\kappa(n-2)}(3/2)^{A/2},
\qquad
\kappa=\tfrac12\log(128\pi^3)
+2\zeta_{\mathbb R}'(-1)-\tfrac94,
\tag{8}
\]

\[
0\leq A=\operatorname{Tr}(I-\Phi(1/2))\leq2n,
\qquad \kappa\approx1.562267673333.
\]

Here \(\Phi\) is the cusp scattering matrix. Its value on the unitary symmetry line has the required involution eigenvalues for the displayed bound. The Selberg product is

\[
Z_X(2)=\prod_{\{\gamma\}_{\rm primitive}}\prod_{k\geq0}
(1-e^{-(2+k)\ell(\gamma)}).
\tag{9}
\]

All factors lie in \((0,1)\), and the product converges absolutely at \(s=2\). Hence

\[
\boxed{
0<\mathcal D_{bc}(X)
\leq 8e^{\kappa(n-2)}(3/2)^n
\leq e^{C_{bc}n}
}
\tag{10}
\]

for a fixed \(C_{bc}\). This upper bound does not need a systole hypothesis. In particular, it applies throughout any thick elementary region. A reciprocal bound would require extra geometry; it is not needed for the positive determinant power of this \(bc\) factor.

With the zero-mode convention in (3) and the explicit dual spectral prescription (6), the canonical scalar antighost factor is therefore bounded by

\[
\mathcal D_{bc}(X)\,
\frac{(\omega_{\rm WP}^{\rm cusp})^{n-3}}{(n-3)!}
\leq
e^{C_{bc}n}\,
\frac{(\omega_{\rm WP}^{\rm cusp})^{n-3}}{(n-3)!}.
\tag{11}
\]

This is an actual normalized measure factor, not a bound postulated for an unknown \(n\)-point coefficient.

Two normalization qualifications remain. First, equality of nonzero \(L^2\) spectra under Serre duality does not by itself equate renormalized continuous-spectrum determinants in arbitrary cusp schemes. [Albin–Rochon, section 7.2, Eqs. (7.45)–(7.46)](https://arxiv.org/html/0801.2127#S7.SS2) exhibits cusp contributions from renormalized traces of commutators. Equation (6) fixes the dual convention rather than overlooking that issue. Second, its determinant-line normalization is not automatically the sphere-CFT normalization used for the earlier matter tensor. A coherent Weyl-anomaly and puncture conversion is still needed.

## Uniform negative-weight inverse

There is also a direct operator estimate relevant to both the \(c\) and \(\gamma\) ghosts. Let

\[
\mathcal L=K_X^{-a}\otimes\mathcal F,\qquad a>0,
\]

where \(\mathcal F\) is unitary flat; a spin bundle is chosen when \(a\) is half integral. Equip it with the hyperbolic metric and take the closed \(L^2\) Dolbeault operator \(D=\bar\partial_{\mathcal L}\) generated by compactly supported smooth sections. Normalize the Kähler form so that its Chern curvature is \(iF_{\mathcal L}=-a\omega\).

The Kodaira commutator identity on sections gives

\[
\|D u\|^2
=\|\partial_{\mathcal L}u\|^2+a\|u\|^2
\geq a\|u\|^2.
\tag{12}
\]

One can verify the sign directly in an upper-half-plane chart: for \(K^k\), the section norm is proportional to \(\int|u|^2y^{2k-2}dx\,dy\), while the Chern \((1,0)\) derivative is \(\partial u-ik\,u/y\); integration by parts gives \(\|\bar\partial u\|^2-\|\partial_Ku\|^2=-k\|u\|^2\). Set \(k=-a\).

Compact support eliminates boundary terms. Completeness and closure extend the inequality to the graph domain. A unitary flat twist changes no curvature term, so the constant is independent of topology, valence, and the spin monodromy. In particular,

\[
\boxed{
\|(D^\dagger D)^{-1}D^\dagger\|
\leq a^{-1/2}.
}
\tag{13}
\]

The inverse is the reduced Green operator from the range of \(D\), extended by zero on its cokernel. It obeys \(KD=1\) and \(DK=1-\Pi_{\operatorname{coker}D}\).

For \(c\), \(a=1\). For \(\gamma\), \(a=1/2\), giving the bound \(\sqrt2\) in this convention. These are curvature gaps for negative-weight **worldsheet ghost** bundles. They do not assume a scalar Laplacian gap or a spacetime mass gap.

The boundary domain is part of the statement. In the ordinary NS cusp description, the \(L^2\) condition makes a holomorphic \(c\) vector field vanish at each puncture and makes a holomorphic \(\gamma\) section vanish to the corresponding spin order. Ramond monodromy is represented by the unitary twist and its parabolic boundary order. A different external-state or inverse-picture prescription must be compared with this domain rather than automatically assigned the bound (13).

## Integrated odd-mode constraint

For a sphere with \(n_{\rm NS}\) NS and even \(n_{\rm R}\) R punctures, the odd-moduli dimension in one chirality is

\[
r=n_{\rm NS}+\tfrac12n_{\rm R}-2.
\tag{14}
\]

In the corresponding \(L^2\) spin complex, the global \(\beta\) zero modes form \(\operatorname{coker}D_\gamma\). Their local orders are the familiar simple-pole NS and half-pole R orders; the spin/parabolic Riemann–Roch count gives (14). These global zero modes are different from the local Ramond \(\beta_0,\gamma_0\) Fock pair at an external string puncture.

Choose an \(L^2\)-orthonormal basis \(q_\alpha\) of this cokernel and dual smooth harmonic gravitino representatives \(\chi_\alpha\). Decompose

\[
\beta=\sum_{\alpha=1}^r b_\alpha q_\alpha+\beta_\perp,
\qquad
\ell_\alpha(\beta):=\langle\chi_\alpha,\beta\rangle=b_\alpha.
\tag{15}
\]

The integrated constraints then satisfy the exact finite-dimensional identity

\[
\boxed{
\int\prod_{\alpha=1}^r db_\alpha\,
\prod_{\alpha=1}^r\delta(\ell_\alpha(\beta))=1.
}
\tag{16}
\]

The complex conjugate sector has the same normalized Jacobian. There is no point-evaluation matrix and no factorial. In an arbitrary frame the determinant of that matrix is compensated by the odd-coordinate Berezin change of frame; using orthonormal frames makes its modulus one.

More strongly, these constraints annihilate only the zero-mode variables. They do not change the nonzero covariance to an ill-conditioned conditional inverse. The remaining \(\gamma\)-Green operator is exactly (13) on the orthogonal complement, with norm at most \(\sqrt2\) in every valence. The linearly growing lowest covariance in the clustered point-PCO example is therefore not forced by the global odd-mode constraint itself.

This is a concrete local replacement for the delta-supported gravitino gauge. Smooth gravitino slices and their relation to PCOs are described in [Witten, arXiv:1209.5461, section 3](https://arxiv.org/html/1209.5461#S3). It does not yet give a completed odd-moduli integral: integrating the odd parameters also inserts the smeared supercurrents and the nonlinear gauge-slice corrections. Equations (13) and (16) do not bound their full top-degree coefficient.

Nor does the use of a unitary Ramond twist invert a spacetime zero-momentum picture-changing map. The RR cohomology issue recorded in the preceding note remains separate.

## Where the off-shell comparison is still needed

The results resolve the factorial count of the canonical \(b\)-zero determinant and give actual exponential/nonzero-mode and uniform/Green bounds. They do not identify these factors with a scalar multiplying the prior geometric vertex for three concrete reasons.

First, hyperbolic string vertices are parametrized by bordered surfaces of fixed boundary length \(L\), then grafted to punctured Riemann surfaces. Their natural parameter volume in the previous note was \((\omega_{\rm WP}^{\rm border})^{n-3}/(n-3)!\). The present identity uses \(\omega_{\rm WP}^{\rm cusp}\) of the complete punctured uniformization. Grafting is a homeomorphism in the cited construction, not an established WP isometry. A valence-controlled Jacobian for

\[
\operatorname{gr}_\infty^*
\frac{(\omega_{\rm WP}^{\rm cusp})^{n-3}}{(n-3)!}
\quad\text{relative to}\quad
\frac{(\omega_{\rm WP}^{\rm border})^{n-3}}{(n-3)!}
\tag{17}
\]

would be required to compare these two densities pointwise. For a global positive upper bound, however, this comparison can be bypassed: the grafted elementary vertex is a subset of punctured moduli counted once, so its integral is bounded directly by \(V_{0,n}(0)\). The complete argument and the resulting \(n!A^n\) matter/canonical-antighost estimate are given in [the integrated metric-comparison corollary](grafted-metric-comparison.md#an-integrated-bound-without-a-grafting-jacobian). Thus (17) is not a missing prerequisite for that integrated bound.

Second, the sphere-CFT ghost prescription has external \(c\) states, local-coordinate primary factors, and a metric-independent conformal block normalization. The hyperbolic determinant prescription has a Quillen/cusp trivialization. Their difference must be combined coherently with the matter and superghost anomaly factors. The formal cancellation of the total central charge does not by itself bound arbitrary separate absolute factors in mismatched norms.

Third, a section of the local-coordinate bundle has vertical tangent components. The associated off-shell \(b\)-insertions act on nonzero external oscillator modes; (5) controls the intrinsic moduli zero-mode determinant, not those extra insertions. Similarly harmonic \(\chi_\alpha\) are global rather than supported away from the coordinate disks. Their localization, boundary/Fock trace map, and sewing behavior have not been estimated. Pointwise bounded \(L^2\) Green operators do not imply a contracted oscillator Gaussian without those maps.

## Cusp tail factor for the geometric comparison

One part of the proposed comparison (17) can already be evaluated exactly. On a cusp cylinder \(w=s+iy\), \(y\sim y+L\), take the metric \((s+a)^{-2}|dw|^2\), \(s\geq0\), with \(a>0\). An integrable quadratic differential has no constant Fourier term:

\[
q(w)=\sum_{k\geq1}a_k e^{-2\pi kw/L}.
\]

Its squared WP norm on the cusp is

\[
\|q\|_{\rm cusp}^2
=L\sum_{k\geq1}|a_k|^2
\left(\frac{a^2}{\kappa_k}
+\frac{2a}{\kappa_k^2}
+\frac2{\kappa_k^3}\right),
\qquad \kappa_k=\frac{4\pi k}{L}.
\tag{18}
\]

If the same differential is holomorphic through the adjacent coordinate band \(-d<s<0\), its flat band norm is

\[
\|q\|_{\rm band,flat}^2
=L\sum_{k\geq1}|a_k|^2
\frac{e^{\kappa_kd}-1}{\kappa_k}.
\]

Termwise comparison gives the valence-independent bound

\[
\boxed{
\|q\|_{\rm cusp}^2
\leq
\frac{a^2+2a/\kappa_1+2/\kappa_1^2}
{e^{\kappa_1d}-1}
\|q\|_{\rm band,flat}^2.
}
\tag{19}
\]

A uniform comparison of the band metric with the flat cylinder metric turns this into a collar-WP bound. Disjoint collars allow summation over all punctures without another factor of \(n\). The calculation establishes the tail estimate; it does not establish the needed metric comparison or the derivative of grafting.

The [grafted metric comparison](grafted-metric-comparison.md) supplies an explicit curvature barrier and the resulting valence-independent comparison of a punctured quadratic differential's full norm with its bordered-core restriction. A pointwise density estimate of the form (17) would still require the actual differential of grafting, including boundary parametrization and the fixed-boundary-length cotangent conditions. A metric comparison alone does not imply such a Jacobian estimate. It is unnecessary for the global integral bound just described, while it could remain useful for estimates with nonuniform integrands or specified tangent representatives.

These are sharper remaining requirements than an unspecified full-measure constant. A compatible cusp-to-boundary determinant and trace construction, with the odd constraints chosen as in (15), would connect the proved factors; the integrated supercurrent coefficient remains a further step. No further independent check of the already established matter valence bound is needed. The finite background radius and the thermal-current continuation proposition remain unproved.
