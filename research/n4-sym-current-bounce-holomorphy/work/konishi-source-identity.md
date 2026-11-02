# Konishi source and thermal field rescaling

## Result

A field-rescaling Schwinger–Dyson identity does not set the scalar Konishi thermal one-point function to zero. It makes the complete equation-of-motion insertion, including its measure Jacobian and contact terms, redundant. A variation of the matter Kähler coefficient alone is different: after canonical field normalization it becomes a combined gauge-coupling and superpotential-coupling variation. Extracting the conformal-primary scalar \(\mathcal S_K\) then requires matching the source to the renormalized Konishi multiplet.

This distinction applies to the actual three adjoint chiral multiplets and vector multiplet of \(\mathcal N=4\) SYM. It retains the gauge and Yukawa sectors and uses the ordinary thermal path integral with antiperiodic fermions. No thermal supersymmetry Ward identity is assumed.

The scalar in [the local Ward remainder](local-ward-remainder.md) has dimension \(\Delta_K+2=4+\gamma_K\), where \(\gamma_K=\Delta_K-2>0\) at an interacting point. Its source probes a long-multiplet direction. Varying \(\lambda\) along the \(\mathcal N=4\) conformal line instead inserts a protected dimension-four operator. The former one-point is consequently not determined by the latter derivative of the ordinary \(\mathcal N=4\) thermal free energy.

## Thermal change of variable

Start at a finite regulator on \(S^1_\beta\times S^3_R\), or in a flat periodic spatial box with the infrared issues regulated. Write all bosonic, fermionic, auxiliary and ghost integration variables collectively as \(\Psi\). Let \(\mathcal R\) be the even change of variable that rescales each of the three chiral multiplets and its conjugate by the same real constant. Gauge fields remain unchanged. A gauge choice independent of the matter normalization can be used; any regulator and counterterms are included in \(S\).

If \(\mathcal J_{\mathcal R}\) is the logarithmic Jacobian of the regulated measure, the change-of-variable formula is

\[
0=\left\langle
\mathcal R X+X\mathcal J_{\mathcal R}-X\mathcal R S
\right\rangle_\beta.
\tag{1}
\]

Thus

\[
\boxed{
\langle(\mathcal R S-\mathcal J_{\mathcal R})X\rangle_\beta
=\langle\mathcal R X\rangle_\beta.}
\tag{2}
\]

For \(X=1\), the complete insertion on the left has zero mean. For a localized rescaling parameter and a product of local insertions, the right side is supported at those insertions. This is the equation-of-motion contact identity. Neither \(\mathcal R S\) nor one term in it can be set to zero separately.

Constant multiplication preserves every component's periodic or antiperiodic boundary condition. It does not transform a boson into a fermion. Hence (1) is valid for the thermal ensemble even though an ordinary constant supersymmetry transformation does not preserve its boundary conditions. The latter distinction is explicit in [Caron-Huot, section 1](https://arxiv.org/html/0808.0155#S1); here only the even change of integration variables is used.

The rescaling anomaly is a local ultraviolet effect. In a local heat-kernel regulator, the difference between periodic and antiperiodic temporal conditions comes from nonzero winding sectors, which at regulator mass \(M\) have suppression \(e^{-\beta^2M^2w^2/4}\). They do not change the local anomaly coefficient as \(M\to\infty\) at fixed \(\beta\). This argument concerns the ultraviolet Jacobian; it says nothing about the thermal finite parts of the operator expectations in (2).

## Kähler coefficient as a source

Use a holomorphic vector normalization and introduce a common positive matter coefficient \(Z=e^\eta\). Define the source action by

\[
S(\eta,f_h,y)
=e^\eta I_K+I_g(f_h,\bar f_h)
+yI_B+\bar y I_{\bar B}+S_{\rm reg},
\tag{3}
\]

\[
I_K=\int d^4x\,d^4\theta
\sum_{I=1}^3\Phi_I^\dagger e^{2V_{\rm adj}}\Phi_I,
\qquad
I_B=\int d^4x\,d^2\theta\,operatorname{Tr}\Phi_1[\Phi_2,\Phi_3],
\]

\[
I_g=\frac1{16}\int d^4x\,d^2\theta\,f_hW^aW^a
+\text{h.c.}
\]

These are definitions of the coupling coordinates and integral normalizations in this section. The gauge-covariant Kähler term includes matter–gauge interactions, and the chiral term includes the superpotential Yukawa and auxiliary-field interactions. Auxiliary-field elimination must be performed after varying the source, or with its induced source dependence retained.

For three adjoints, the change \(\Phi_{\rm old}=e^{-\eta/2}\Phi_c\) gives

\[
\boxed{
y_c=y e^{-3\eta/2},\qquad
f_{h,c}=f_h-A\eta,\qquad
A=\frac{3N}{8\pi^2}.}
\tag{4}
\]

The second shift is the rescaling Jacobian, in the convention \(T({\rm adj})=N\). [Arkani-Hamed–Murayama, section 4, equations (4.1)–(4.5)](https://arxiv.org/html/hep-th/9707133v1#S4) derive its holomorphic gauge term and distinguish regulator-suppressed local D-terms. The cubic factor in (4) follows directly from the three powers of \(\Phi\). The one-loop-exact coefficient of this Wilsonian Jacobian is not a claim that renormalized unintegrated Konishi composite mixing is one-loop exact.

Let \(\mathfrak f=-(\beta V)^{-1}\log\mathcal Z\). Let \(\partial_s\) shift both \(f_h\) and \(\bar f_h\) by the same real amount, and put \(\mathcal Y=y\partial_y+\bar y\partial_{\bar y}\). Differentiating the regulated change of variables at \(\eta=0\) gives

\[
\boxed{
\left.\partial_\eta\mathfrak f\right|_{f_h,y}
=-A\partial_s\mathfrak f-\frac32\mathcal Y\mathfrak f
+\mathcal C_{\rm reg}.}
\tag{5}
\]

Here \(\partial_\eta\mathfrak f=(\beta V)^{-1}\langle I_K+\partial_\eta S_{\rm reg}\rangle\). The term \(\mathcal C_{\rm reg}\) retains the derivative of the additional local regulator action and the normalization of the measure under the same change of variables. It must be carried through source renormalization; (5) does not discard all D-terms merely because the holomorphic Jacobian is known. Finite source counterterms specify the corresponding local insertion in the renormalized identity.

In this language, the compensated direction

\[
\mathscr R
=\partial_\eta+A\partial_s+\frac32\mathcal Y
\tag{6}
\]

is the redundant field-coordinate direction, with the regulator terms compensated as well. The direction \(\partial_\eta\) at fixed \(f_h,y\) is not redundant. Equation (5) is the precise sense in which the integrated Kähler insertion becomes coupling derivatives. Its right side involves the thermal theory with gauge and superpotential couplings varied independently, rather than just the restriction to the \(\mathcal N=4\) locus.

Equivalently, under \(\Phi\mapsto e^\epsilon\Phi\), the displayed action varies as \(2\epsilon I_K+3\epsilon(yI_B+\bar yI_{\bar B})\), before the local regulator terms. Equation (2) equates this full variation to its Jacobian. Setting only \(I_K\) to zero would omit both the matter self-interaction and the anomalous measure term.

## Conformal composite matching

The source insertion in (5) must not be identified with a conformal eigenoperator by its bare monomial alone. This can already be seen at the chiral level. In the separate conventions of [Eden, equations (6)–(12)](https://arxiv.org/html/0911.4884v2#S1), set

\[
B=\operatorname{Tr}\phi^1[\phi^2,\phi^3],\qquad
F=\operatorname{Tr}\lambda^\alpha\lambda_\alpha,
\qquad
\lambda_\alpha=\frac1{4g}\bar D^2(e^{gV}D_\alpha e^{-gV}).
\]

The classical relation is \(-\bar D^2\mathcal K/4=-3gB\). The renormalized Konishi descendant and protected descendant instead have the distinct mixtures

\[
K_{10}=Z_BB+\frac{gN}{32\pi^2}Z_FF,
\qquad O_{10}=F-4gB.
\tag{7}
\]

The \(Z_F\) factor needs higher-loop poles and finite terms in that scheme. The field-strength and trace conventions in (7) are not those used to define the Wilsonian coefficient in (3), so their numerical coefficients must not be interchanged. The purpose of (7) is to exhibit the two separate conformal eigenoperators.

[Eden–Jarczak–Sokatchev–Stanev, equations (2)–(3) and section 2](https://arxiv.org/html/hep-th/0501077v2#S2) explain the renormalized interpretation: in a superconformal scheme, the right side of the Konishi anomaly equation is the long descendant itself, with its protected admixture removed by diagonalization. The classical and quantum bare pieces do not separately have the desired conformal transformation law. Integrated-superpotential nonrenormalization does not make the corresponding unintegrated composite protected.

After the remaining two supersymmetry variations and subtraction of translation descendants, the R-singlet scalar part is \(\mathcal S_K\). In a source scheme matched to the renormalized Konishi superfield, its homogeneous one-point is proportional to that of the scalar top, with the chosen descendant normalization. R-nonsinglet components have zero expectation in the selected state. This construction is different from inserting the complete equation-of-motion operator of (2).

An invariant way to specify the scalar source is

\[
S_{\rm ren}\longmapsto S_{\rm ren}
+\kappa\int d^4x\,\mathcal S_K(x),
\qquad [\kappa]=-\gamma_K,
\]

\[
\boxed{
\left.\partial_\kappa\mathfrak f_{\rm ren}(T;\lambda,\kappa)\right|_{\kappa=0}
=\langle\mathcal S_K\rangle_\beta
=b_S(\lambda,N)T^{4+\gamma_K}.}
\tag{8}
\]

Equation (8) concerns a linear source insertion; no ultraviolet completion of a finite irrelevant deformation is needed to define that derivative. Its normalization and local counterterms are fixed by the vacuum conformal-primary convention. A finite-temperature-dependent subtraction would change the operator and is not part of this definition.

For a dimensionless Kähler source defined at a renormalization scale \(\mu\), the general scalar matching has the form

\[
\mathcal O_\eta^{\rm ren}
=a_K\mu^{-\gamma_K}\mathcal S_K
+a_\lambda\mathcal L_\lambda
+\partial_\mu V^\mu+\mathcal E+c\mathbf1
+\text{R-nonsinglet terms}.
\tag{9}
\]

Here \(\mathcal L_\lambda\) is the protected marginal insertion, \(\mathcal E\) denotes equation-of-motion/contact representatives, and the coefficients depend on the source convention. This formula assumes that the Konishi-superfield origin of the source has been preserved; an arbitrary component source can require additional long-operator mixing. A pure Konishi source has \(a_\lambda=0\). In a raw source scheme the protected component can instead be removed by vacuum conformal orthogonality before extracting \(b_S\). Vacuum identity counterterms and contact representatives must be treated in the same scheme, not dropped inside (5) first.

The non-null separated two-point function of \(\mathcal S_K\) at interacting coupling distinguishes it from an equation-of-motion contact insertion. Its dimension distinguishes it from \(\mathcal L_\lambda\). These are operator statements, so they do not require the thermal state to preserve supersymmetry.

The source derivative and cutoff removal must also be matched. If \(\mathcal K_R=Z_{\mathcal K}\mathcal K_0\), a source coupled to \(\mathcal K_R\) carries the inverse transformation of its coupling relative to the bare operator basis. A finite bare Kähler-normalization change followed by flow to a conformal theory is therefore not automatically the renormalized derivative in (8). Its irrelevant response can be suppressed under that flow while a marginal-coordinate shift remains. This is another reason that differentiating only a family of continuum \(\mathcal N=4\) theories does not measure the long source response.

## Tangent and long source direction

To make the distinction in (9) precise, use the conformal coordinate \(\lambda\) and a dimensionless matched source \(u=\mu^{\gamma_K}\kappa\). Linearized conformal perturbation theory gives

\[
\beta_\lambda=0\quad\text{on the conformal line},
\qquad
\beta_u=\gamma_Ku+O(u^2).
\tag{10}
\]

The positive eigenvalue is fixed by \(\Delta_{\mathcal S_K}-4=\gamma_K\). Thus the matched source is a transverse long-multiplet direction, whereas a tangent to the conformal line has eigenvalue zero. A compensated field redefinition has no noncontact operator at all. These three directions cannot be identified at an interacting point.

If the \(\mathcal N=4\) locus in a chosen renormalized coupling chart is \(c^a=c^a(\lambda)\), then

\[
\frac{d}{d\lambda}\mathfrak f_{\mathcal N=4}
=\dot c^a(\lambda)\partial_{c^a}\mathfrak f,
\tag{11}
\]

whereas (5), after the matching (9), probes another vector in the enlarged source space. Knowing the restriction \(\mathfrak f_{\mathcal N=4}(T,\lambda)\) supplies the tangent derivative (11), but no normal derivative. In particular the vanishing of the \(\mathcal N=4\) beta function does not imply that (8) vanishes. It constrains the stress-tensor trace and the marginal flow, rather than an arbitrary long-multiplet thermal expectation.

## Contact and limit qualification

At the regulator, (2) is the exact identity with the full action and Jacobian. In the continuum, it remains an identity of renormalized distributions with the associated contact terms. A one-point in a homogeneous flat state kills translation derivatives, but does not remove identity mixing by itself. A vacuum conformal normalization fixes the latter; an equivalent thermal-minus-vacuum comparison must use the same local scheme and background before taking the flat limit.

The sphere regulator also allows local curvature counterterms. Their limit must be taken in the prescribed order at fixed \(N,\lambda,\beta\); no estimate uniform in rank follows from the field-redefinition identity. Removing a local equation-of-motion contact does not justify discarding the Yukawa or gauge operators to which the Kähler source was related.

The exact result therefore leaves \(b_S\) as a dynamical thermal coefficient. It supplies a route to calculating it from a fully matched off-locus source response, and rules out the shortcut that declares the scalar top zero by field-rescaling redundancy. It does not determine that coefficient, its sign, or a bound on the long-multiplet remainder.
