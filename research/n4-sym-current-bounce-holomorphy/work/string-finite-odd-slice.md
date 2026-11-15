# A finite local odd slice with its contact term

The localized frame does define a finite local supergeometry. In a Wess–Zumino coordinate slice whose even metric is independent of the odd parameters, the exact component action has only the two linear supercurrent couplings and one mixed left-right matter seagull. There is no additional ghost seagull. On each disjoint sampling disk, one odd linear form occurs in each chirality, so the local exponential has exactly four Grassmann coefficients.

The [full linear insertion estimate](string-ghost-insertion.md) therefore extends to the **whole finite local action**, including the mixed contact term, with an exponential bound on the family of all odd coefficients. A frozen local choice of the gravitino component representatives also makes the super-Beltrami antighost factors exactly the previously controlled body constraints. This is a local Berezinian density theorem, in a specified coordinate slice. It does not supply a global projection to ordinary moduli, a bound on changes between these slices, or a sewing-compatible integration cycle.

## Exact coordinate and antighost prescription

Fix a stable genus-zero body surface with \(n\) punctures, the fixed small intrinsic boundary length \(L\), and the puncture coordinates used in the existing matter and ghost estimates. Let

\[
k=n-3,\qquad
r_\pm=n_{{\rm NS},\pm}+\frac12n_{{\rm R},\pm}-2.
\tag{1}
\]

Exceptional low-point automorphism cases are treated by their usual fixed zero-mode insertions; the discussion below applies to nonnegative \(r_\pm\). The Ramond number is even in each chirality. The same sampling disks can be used for the two spin twists: the local sampling estimates have the same geometric constants, and the two bundles have independent local unitary frames.

Choose ordinary local metric coordinates \(m^a,\bar m^a\) around this body surface, with tangent representatives realizing the controlled body \(b\)-zero-mode saturation. Choose the Wess–Zumino gravitino **component** coordinates independently of those metric coordinates. Freeze the selected smooth representatives \(\widetilde\chi_\alpha^\pm\) in this local component trivialization and put

\[
e=e(m,\bar m),\qquad
\chi^+=\sum_{\alpha=1}^{r_+}\eta^\alpha
\widetilde\chi_\alpha^+,\qquad
\chi^-=\sum_{\alpha=1}^{r_-}\bar\eta^\alpha
\widetilde\chi_\alpha^-.
\tag{2}
\]

Here \(\eta,\bar\eta\) label independent left and right odd coordinates. “Freeze” specifies the local extension in field space. It is not Levi–Civita parallel transport of the normalized harmonic frame as \(m\) varies. At the center of the chart, the representatives are exactly the normalized localized dual frame already constructed. Linear independence of their odd cohomology classes and transversality of the even metric slice imply local transversality of (2); invertibility of the body tangent map is sufficient over the finite Grassmann algebra. Shrinking the ordinary chart preserves independence and the fixed geometric margins. No uniform lower bound on this chart's ordinary radius is asserted.

This is an actual local slice of torsion-constrained supervielbeins, not merely a list of tangent cohomology classes. The independent fields in Wess–Zumino gauge are \(e,\chi\) and the auxiliary scalar; the latter is eliminated in the component action below. The construction and its limitations are described in [Witten, sections 3.5–3.6](https://arxiv.org/html/1209.5461), while the explicit component and super-Beltrami formulas are in [D'Hoker–Phong, sections 2.1–2.3 and Appendix B.4](https://arxiv.org/html/hep-th/0110283).

In the latter convention, with \(B=\beta+\theta b\),

\[
H_A=\bar\theta(\mu_A-\theta\chi_A),\qquad
\mu_a=e_{\bar z}{}^m\partial_a e_m{}^z,\qquad
\chi_a=\partial_a\chi^+,\qquad
\mu_\alpha=-e_{\bar z}{}^m\partial_{\eta^\alpha}e_m{}^z,
\qquad
\chi_\alpha=\partial_{\eta^\alpha}\chi^+.
\tag{3}
\]

These are the components of the exact supervielbein expression

\[
(H_A)_-{}^z=(-1)^{A(M+1)}
E_-{}^M\frac{\partial E_M{}^z}{\partial m^A}.
\tag{4}
\]

Thus, for (2), to every odd order,

\[
\mu_\alpha=0,\quad \chi_a=0,\qquad
H_a=\bar\theta\mu_a,\quad
H_\alpha=-\bar\theta\theta\widetilde\chi_\alpha^+.
\tag{5}
\]

The exact antighost factor is consequently

\[
\mathcal P_+
=\prod_{a=1}^{k}\langle\mu_a,b\rangle
\prod_{\alpha=1}^{r_+}
\delta\!\left(\langle\widetilde\chi_\alpha^+,\beta\rangle\right),
\tag{6}
\]

and similarly for the other chirality, with fixed sign conventions for ordered odd products. The sign in an argument of a delta function changes only the fixed orientation convention.

Before any odd integration, the local object is the Berezinian density

\[
\begin{split}
\Xi_{\mathcal S}
={}&[d^km\,d^k\bar m\mid
d^{r_+}\eta\,d^{r_-}\bar\eta]\\
&\times
\int D(\text{matter},b,c,\beta,\gamma,\text{right ghosts})\,
\mathcal P_+\mathcal P_-\,
\mathcal V_{\rm ext}\,
e^{-I_{\rm m}-I_{\rm gh}}.
\end{split}
\tag{7}
\]

Equation (7) retains all its odd coefficients. No extra finite-dimensional superdeterminant is dropped: the delta factors use the tangent representatives of this very slice. A superdeterminant is required if they are replaced by a different tangent basis, for example point-supported antighost constraints or a slice adapted to another projection.

At the chart center, \(\mathscr LQ=I\) makes the beta-zero-mode Jacobian exactly one. The nonzero-mode contraction is exactly the same \(G_F\) as in the previous note, and the even antighost determinant has the canonical Weil–Petersson Gram interpretation. The canonical scalar determinant, external puncture conversion, and any unresolved normalization of those factors remain separate, exactly as before. Expanding the finite interaction about this free constrained Gaussian automatically includes the odd dependence of its ghost determinant; there is no justification for adding a second ghost determinant computed in the deformed geometry.

## Finite component action

Use one consistent component convention throughout. In the convention of D'Hoker–Phong's equations (2.8), (2.14), and (2.15), the interactions are

\[
\begin{split}
I_{\rm m}-I_{\rm m}^0
&=-\frac1{2\pi}\int
\left(\chi^+S_{\rm m}
+\chi^-\overline S_{\rm m}
+\frac14\chi^+\chi^-\psi_+\cdot\psi_-\right)d^2z,\\
I_{\rm gh}-I_{\rm gh}^0
&=-\frac1{2\pi}\int
\left(\chi^+S_{\rm gh}
+\chi^-\overline S_{\rm gh}\right)d^2z,\\
S_{\rm m}&=-\frac12\psi_+\cdot\partial x,\\
S_{\rm gh}&=\frac12b\gamma-\frac32\beta\,\partial c
-(\partial\beta)c.
\end{split}
\tag{8}
\]

The overall \(\alpha'\) conventions only change fixed constants in the estimates below. The displayed ordering defines the seagull sign; moving barred Grassmann quantities past unbarred ones changes intermediate sign formulas. The proof will keep the magnitude of that term and does not use a claimed cancellation.

The full component supercurrent in (8) has the same finite field and derivative structure as the current used in the previous Gaussian estimate. Its different fixed numerical coefficients do not change that argument. In particular, the action has no omitted ghost term quadratic in the gravitini. Eliminating the auxiliary component fields has already produced the matter seagull in (8).

Write both chiral frames in the same \(M\le C_Ln\) disjoint supports:

\[
\chi^+=\sum_{j=1}^{M}\Theta_j\chi_j^+,\quad
\Theta_j=\sum_\alpha\eta^\alpha\Lambda^+_{\alpha j},
\qquad
\chi^-=\sum_{j=1}^{M}\bar\Theta_j\chi_j^-,
\quad
\bar\Theta_j=\sum_\alpha\bar\eta^\alpha\Lambda^-_{\alpha j}.
\tag{9}
\]

A nonzero local product of two profile functions in opposite chiralities has the same disk index. Every local product with two same-chirality odd factors vanishes, including terms with derivatives of the fixed profiles:

\[
(\Theta_j)^2=(\bar\Theta_j)^2=0.
\tag{10}
\]

Define \(A_j,B_j\) to be the integrated total left and right supercurrents with the factors \(1/(2\pi)\) in (8), and \(C_j\) the ordered integrated matter seagull. The action exponential is exactly

\[
\begin{split}
e^{-(I-I^0)}
&=\prod_{j=1}^{M}
\left[
1+\Theta_j A_j+\bar\Theta_jB_j
+\Theta_j\bar\Theta_j(C_j-A_jB_j)
\right].
\end{split}
\tag{11}
\]

Here \(A_j,B_j\) are odd operators and all odd parameters have been put to the left. The minus sign multiplying \(A_jB_j\) follows from that ordering. Before contraction, every term of \(A_jB_j\) has at most four elementary matter or ghost fields and at most two derivatives. There is at most one supercurrent in each chirality on one disk.

This truncation is local. Products of currents on different disks, and their nonlocal Wick contractions, remain present in (11). They were precisely the reason for proving a collective Gaussian bound rather than estimating each contraction separately.

## Mixed contact and auxiliary norm

There is one new matter insertion relative to the linear theorem:

\[
W=\sum_{\mu=1}^{10}
\psi_{-1/2}^{\mu}\bar\psi_{-1/2}^{\mu}|0\rangle,
\qquad (h,\bar h)=\left(\frac12,\frac12\right),
\qquad \|W\|=\sqrt{10}.
\tag{12}
\]

It represents the seagull. Although its smooth smearing is generally an infinite descendant sum, it has a uniform weighted norm. In a normalized support coordinate \(|w|\le\kappa<q<1\), primary translation gives

\[
\left\|q^{-L_0-\bar L_0}
e^{wL_{-1}+\bar w\bar L_{-1}}W\right\|
\le
\frac{\sqrt{10}}{q}
\frac{1}{1-(\kappa/q)^2}.
\tag{13}
\]

Therefore

\[
\boxed{
\|C_j\|
\le
\frac{\sqrt{10}}{8\pi q}
\frac{\int|\chi_j^+\chi_j^-|\,d^2w}
{1-(\kappa/q)^2}
\le C_L.}
\tag{14}
\]

The local metric and bundle normalization factors are uniformly bounded on these fixed disks. The final inequality also follows from the normalized bumps and Cauchy–Schwarz. This estimate uses a reserved fixed level margin \(q\), not a margin that shrinks with \(n\).

The other mixed contribution is \(A_{{\rm m},j}B_{{\rm m},j}\). The supersymmetric Wick prescription includes the distributional \(\partial x(z)\bar\partial x(w)\) contact. On a sphere there is no harmonic one-form block. Its local delta term produces another smeared \(\psi_+\cdot\psi_-\) insertion of the form (14), with a fixed coefficient. The normal-ordered remainder is the tensor product of the left and right supercurrent states. Thus both terms are bounded. Keeping both the contact and the seagull avoids relying on the sign-sensitive cancellation used in some chiral-splitting formulas.

For ghost choices in \(A_jB_j\), the two chiral ghost systems are independent in the free Gaussian. There is still at most one \(bc\) field and one \(\beta\gamma\) field of each chirality per disk. No new same-chirality coincident ghost contraction arises. Adjoining the finite field/derivative slots in both chiralities therefore uses the already controlled mixed and core covariance blocks. Their fixed auxiliary rescaling costs a constant for each occupied slot. The seagull uses only matter slots. This extends the finite-slot proof directly; it does not turn the superghost identity module into an additional arbitrary external Fock leg.

For each independent disk-coefficient pattern \(I,J\subset\{1,\ldots,M\}\), let \(\mathcal W_{I,J}\) be the coefficient of \(\Theta_I\bar\Theta_J\) after Wick contraction with the external states. At the chart center, with scalar determinants and the body zero-mode density factored out,

\[
\boxed{
\|\mathcal W_{I,J}\|_t
\le
A_L^{\,n+M}
\exp\!\left[
-a_L\alpha'\sum_i|p_i|^2
+B_Ln\alpha'|\xi|^2
\right].}
\tag{15}
\]

Here \(t>0\) is one fixed external oscillator weight. For real Euclidean momenta set \(\xi=0\). For the previously specified two complex probe legs, their imaginary parts are \(\pm\xi\); all other momenta are real. Zero-momentum additional matter insertions do not alter that charge-energy argument. The fixed finite choices within each occupied disk change \(A_L\), not the valence dependence.

## Pullback of the full coefficient family

The two matrices in (9) satisfy

\[
\|\Lambda^\pm\|\le c_L^{-1/2}.
\tag{16}
\]

For a fixed row subset \(K\), \(|K|=s\), Cauchy–Binet gives

\[
\sum_{|I|=s}|\det\Lambda_{K,I}|
\le
\binom Ms^{1/2}
\det(\Lambda_K\Lambda_K^\dagger)^{1/2}
\le
\binom Ms^{1/2}c_L^{-s/2}.
\tag{17}
\]

Summing over all \(K\) costs at most

\[
2^{r_\pm+M/2}\max(1,c_L^{-1/2})^{r_\pm},
\tag{18}
\]

which is exponential because \(r_\pm,M=O_L(n)\). Apply (17) independently in the two chiralities. Combining it with (15), and absorbing the at most \(4^M\) independent disk-coefficient patterns, proves

\[
\boxed{
\sum_{K,H}
\left\|
[\eta_K\bar\eta_H]\,
\mathcal Z_{\mathcal S}(\eta,\bar\eta)
\right\|_t
\le
\widetilde A_L^{\,n}
\exp\!\left[
-a_L\alpha'\sum_i|p_i|^2
+B_Ln\alpha'|\xi|^2
\right].}
\tag{19}
\]

\(\mathcal Z_{\mathcal S}\) is the canonical normalized expectation in (7), including the exact action and constraints of the frozen slice. The sum is over every odd coefficient, not just the top one. Berezin integration selects one of these coefficients; no factor \(r_+!r_-!\) is introduced. The result also supplies bounded lower coefficients needed in a future coordinate-overlap calculation, but it gives no bounds on their even-modulus derivatives.

Equation (19) is the substantive extension beyond the linear theorem. It holds at every body surface in an adapted frozen local chart with the same constants depending only on the fixed geometric margins. Continuity permits a neighborhood version after relaxing those constants. The construction gives neither a valence-uniform chart radius nor a controlled number of charts.

For all-NS punctures, the [canonical spectral factor estimate](string-spectral-factor.md) supplies \(e^{-C_Ln}\le D_c/D_\gamma\le e^{C_Ln}\). In each adapted frozen chart, the sum of coefficient norms in (19), multiplied by this specified scalar factor and the body WP density, consequently obeys the pointwise bound

\[
\frac{D_c}{D_\gamma}
\sum_{K,H}\|[\eta_K\bar\eta_H]\mathcal Z_{\mathcal S}\|_t
\,dV_{\rm WP}
\le
\widehat A_L^{\,n}
\exp\!\left[
-a_L\alpha'\sum_i|p_i|^2
+B_Ln\alpha'|\xi|^2
\right]dV_{\rm WP}.
\tag{19a}
\]

This extends the displayed canonical linear majorant to the full local finite-action coefficient family relative to WP measure. An arithmetic average of these chartwise bounds is not a physical global integral: the transition and Berezinian terms below remain. The separate Gram/puncture conversion is also not included in (19a). No mixed-Ramond spectral determinant bound is inferred.

## Moving frame, even shift, and remaining measure problem

A different statement results if one declares the normalized frame itself to vary with the metric:

\[
\chi^+(m,\eta)=\sum_\alpha\eta^\alpha
\widetilde\chi_\alpha^+(m).
\]

The exact formula (3) then gives

\[
\langle H_a,B\rangle
=\langle\mu_a,b\rangle
-\sum_\alpha\eta^\alpha
\langle\partial_a\widetilde\chi_\alpha^+,\beta\rangle.
\tag{20}
\]

Equation (20) cannot be replaced by its body value using the \(L^2\) frame bound alone. The pointwise operator bound on \(F(m)\) does not bound \(\partial_aF(m)\), and the latter is a derivative in moduli, not the spatial derivative controlled in the core-jet estimate.

A varying invertible linear recombination inside one fixed span is harmless after the corresponding change of odd coordinates. Its triangular tangent change has Berezinian one after its diagonal odd-coordinate Jacobian is included. A change by exact representatives is different: already at quadratic order, an odd gauge parameter \(y\) changes the even Beltrami field by \(y\chi\). The primitive \(y\) is global even when \(\chi\) has disjoint compact supports, so (10) does not kill this even shift.

The resulting change of local top coefficient is visible with one even coordinate and two odd coordinates:

\[
m'=m+a(m)\eta^1\eta^2,\qquad
\eta'=\eta,\qquad
\Upsilon'_2=\Upsilon_2-\partial_{m'}(a\Upsilon_0).
\tag{21}
\]

Thus keeping the full density (7) matters. Equation (19) bounds \(\Upsilon_0\) as well as \(\Upsilon_2\), but it does not bound the derivative in (21), justify discarding it, or provide a partition of unity on supermoduli with controlled descent terms. These are the precise remaining coordinate-measure tasks. They are separate from the finite component action and local geometry, which no longer require a conjectural nonlinear remainder.

The [frame patching and sewing note](string-frame-sewing.md) proves that affine convex patching preserves the normalized dual and external ghost contraction, and isolates the extra odd direction of Ramond sewing. Its linear patching result does not eliminate (20)–(21).

## NS and Ramond scope

For a chirality with Ramond divisor \(D_{\rm R}\), the odd line bundle obeys

\[
\mathcal R^2\simeq T(-D_{\rm R}),\qquad
\widehat{\mathcal R}=\mathcal R(-D_{\rm NS}),
\qquad
Q_\beta=H^0(K\otimes\widehat{\mathcal R}^{-1}).
\tag{22}
\]

Riemann–Roch on a stable sphere gives (1). The ghost superfield has the corresponding Ramond divisor twist; it must not be assigned the untwisted NS domain. These puncture rules and the extension of the gravitino-slice formalism are given in [Witten, sections 5.3–5.4](https://arxiv.org/html/1209.5461#S5.SS3).

All profile functions in (2) vanish on fixed puncture collars. Hence the finite deformation leaves the NS and Ramond local models, the external picture prescription, and the already chosen cusp operator domains unchanged there. No zero Fourier mode is added to the \(L^2\) beta frame at a Ramond cusp. The local proof uses neither a picture-\(+1/2\) Ramond replacement nor inversion of its zero-momentum kernel. Zero-momentum RR backgrounds therefore cause no new local-action obstruction in (19); their native external zero-mode prescription remains an input, and their sewing channel still needs its own odd gluing parameter.

The result is confined to the flat critical free RNS worldsheet and the specified auxiliary norm. It has not identified a curved AdS black-brane source map, constructed massless degeneration subtraction, or established the target thermal continuation. Its useful output is a finite **local** Type-II superdensity majorant with the actual contact term and actual local antighost constraints, together with an explicit location of the remaining transition and sewing problem.
