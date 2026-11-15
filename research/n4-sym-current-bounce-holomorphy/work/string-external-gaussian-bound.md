# External Fock norm of the diffuse matter Gaussian

An internal determinant estimate does not alone bound the external string state. There is nevertheless a direct completion when the actual boundary source maps retain a fixed amount of stub smoothing. A Bargmann integral controls every bosonic oscillator simultaneously, while an auxiliary CAR estimate bounds the unnormalized low-spin polynomial. The result has exponential valence growth, without a lower bound on the small spin eigenvalues or an extra factorial from external insertions.

This note gives the precise Gaussian theorem and its application to the all-NS matter sector. Its geometric inputs are the annular source maps in [the boundary-source calculation](string-external-source-map.md). The [nonchiral contact calculation](string-nonchiral-matter-schur.md) supplies the actual scalar-integrated action, and [the diffuse determinant](string-diffuse-gaussian.md) and [spin-minor bound](string-spin-minor-bound.md) supply its high and low internal factors. The final section combines the separately derived ghost factor. Ramond spin insertions, zero-mode momentum integration, and odd sewing remain separate. In particular, an oscillator estimate at fixed target zero modes does not remove the existing complex-momentum frequency restriction.

## Exact Gaussian structure

First impose finite internal and external oscillator cutoffs. Represent the rescaled odd coordinates and external fermion coherent variables by exterior creation operators. Their common Hilbert space is

\[
\mathcal E=\Lambda\mathbb C^R\widehat\otimes\mathcal F_{
\rm ext,F},\qquad R\leq c n.
\tag{1}
\]

All coefficients below act by multiplication in this exterior algebra. Even coefficients commute; odd ones have their actual Grassmann signs. No trace over the dimension \(2^R\) is taken.

After the scalar field is integrated, the fermion-dependent coherent wavefunction has the form

\[
\mathcal Z(z)=\mathcal P_n
e^{z^TN_0z/2+S_0}
\int d\psi\,
\exp\left(\frac12\psi^TA\psi+\psi^Tj(z)\right).
\tag{2}
\]

Here \(z\) is the complex boson Bargmann coordinate, \(S_0\) includes the fixed external fermion normal-ordering term, and \(\mathcal P_n\) retains the other body scalar factors in the chosen cap convention. The exact annular-source identity fixes these factors; (2) does not set a vacuum determinant to one. Scalar source self-contractions have been combined with the polar normal-ordering term in the physical bosonic matrix \(N_0\).

The operator \(A=F+C\) is the actual skew spin operator after scalar integration. Split its body at a fixed singular value \(\mu>0\):

\[
\mathcal H_F=\mathcal H_<\oplus\mathcal H_>,
\qquad d:=\dim\mathcal H_<\leq c_\mu n,
\qquad \|F_>^{-1}\|\leq\mu^{-1}.
\tag{3}
\]

The physical odd coordinates have been replaced by \(\epsilon\eta\), with one fixed \(\epsilon>0\). The collective smooth-profile estimate gives

\[
\|C\|\leq C_1\epsilon^2=:\delta,
\qquad\delta<\mu/2.
\tag{4}
\]

Consequently the high inverse and the low Schur matrix obey

\[
T=(F_>+C_{>>})^{-1},\qquad \|T\|\leq2/\mu,
\]

\[
A_{\rm eff}=F_<+C_{<<}-C_{<>}TC_{><},
\qquad
\|A_{\rm eff}\|\leq\mu+\delta+2\delta^2/\mu.
\tag{5}
\]

These are operator bounds on the spin Hilbert space tensored with \(\mathcal E\). They are not formal nilpotent invertibility statements.

## Boundary source and smoothing budget

Use a diagonal positive boson smoothing operator \(D_B\), with

\[
\|D_B\|=q<1,
\qquad\operatorname{Tr}D_B^2\leq c_B n,
\qquad N_0=D_B\widetilde N_0D_B,
\qquad\|\widetilde N_0\|\leq1.
\tag{6}
\]

The last inequality is the ordinary body matter contraction, with sufficient stub length reserved before the requested external oscillator weight is imposed. It concerns the physical matrix after the polar counterterm in (2), rather than a bare annular Green pairing.

For example, \(D_B e_m=e^{-\sigma m}e_m\), \(m\geq1\), gives \(\operatorname{Tr}D_B^2=(e^{2\sigma}-1)^{-1}\) per puncture and bosonic component. For NS fermions, \(D_Fe_r=e^{-\sigma r}e_r\), \(r\in\tfrac12+\mathbb N\), has trace square \(e^{-\sigma}/(1-e^{-2\sigma})\) per component. The finite number of target and chiral components changes only the constants.

Write \(v=\|D_Bz\|\). The geometric source map gives

\[
j(z)=j_F+j_B(z),
\tag{7}
\]

where the external fermion source is a weighted linear CAR creation map and the boson-induced source has the form \(\epsilon M_\chi H_BD_Bz\). Here \(H_B\) maps the boundary boson data to its scalar classical derivative on the core. The required estimates are

\[
\|j_F\|_c+\|j_F\|_r\leq C\sqrt n,
\qquad
\|j_B(z)\|_c+\|j_B(z)\|_r\leq C\epsilon v.
\tag{8}
\]

For an operator-valued source column, the two norms mean

\[
\|j\|_c^2=\left\|\sum_a j_a^\dagger j_a\right\|,
\qquad
\|j\|_r^2=\left\|\sum_a j_a j_a^\dagger\right\|.
\tag{9}
\]

These definitions retain the exterior-operator norm, not a sum over exterior basis states. A fermion boundary map of Hilbert–Schmidt square \(O(n)\) implies the first estimate by the CAR. For the second, the pointwise inequalities

\[
\|\eta(\chi(x))^\dagger\eta(\chi(x))\|,
\ \|\eta(\chi(x))\eta(\chi(x))^\dagger\|
\leq\sum_\alpha|\chi_\alpha(x)|^2\leq C
\tag{10}
\]

and the bounded core derivative map \(H_B\) give (8) after integration. Projection to either spin spectral block preserves both bounds. No inverse scalar gap enters this derivative map.

The body external fermion term obeys

\[
\|S_0\|\leq C n.
\tag{11}
\]

For completeness, a coefficient matrix factoring as \(D_F K D_F\), with \(\|K\|\leq C\), has this property: the weighted CAR row and column each have norm at most \((\operatorname{Tr}D_F^2)^{1/2}\). Its quadratic creation operator is therefore bounded by \(C\operatorname{Tr}D_F^2/2\). This argument also works for even exterior-operator coefficients.

## Integrating high spin modes

With the Berezin ordering fixed, the high integral gives exactly

\[
\mathcal Z(z)=\mathcal D_n\,
e^{z^TN_0z/2+S_0+Q_H(z)}
\int d\psi_<\,
e^{\psi_<^TA_{\rm eff}\psi_</2+\psi_<^Tj_{
\rm eff}(z)},
\tag{12}
\]

where \(\mathcal D_n=\mathcal P_n\operatorname{Pf}(F_>+C_{>>})\), and the source terms are, up to the single consistent Berezin sign,

\[
Q_H(z)=\pm\frac12j_>(z)^TTj_>(z),
\qquad
j_{\rm eff}(z)=j_<(z)-C_{<>}Tj_>(z).
\tag{13}
\]

The sign in \(Q_H\) is irrelevant to the following absolute bound but must remain the one selected by the action. Equations (5), (8), and operator Cauchy–Schwarz give

\[
\|Q_H(z)\|
\leq C\left(n+\epsilon\sqrt n\,v+\epsilon^2v^2\right),
\]

\[
\|j_{\rm eff}(z)\|_c+\|j_{\rm eff}(z)\|_r
\leq C\left(\sqrt n+\epsilon v\right).
\tag{14}
\]

For the effective-source row estimate, use skewness: \(T^T=-T\) and \(C_{<>}^T=-C_{><}\). Its transposed product therefore uses the other already bounded blocks of the same skew operator. Both source row and column estimates are included in (8). No general norm-preserving property of partial transposition for operator-valued matrices is assumed.

The determinant result is used precisely as

\[
\|\mathcal D_n\|\leq e^{C_Dn},
\tag{15}
\]

in the stated common finite prescription. The exact body spin scalar has been split into its high determinant and low integral. No coarse upper bound for the full vacuum determinant is multiplied by a normalized inverse low minor. In the matter application the nonspin factors here are the scalar zero-mode and nonzero determinant factors, controlled by the cap scalar small-eigenvalue estimate. The ghost determinant is attached separately. If the full cap scalar identity is used instead to organize these factors, its ghost quotient is included only once.

## Bounding the unnormalized low integral

Introduce auxiliary low-spin creation operators \(a_1^\dagger,\ldots,a_d^\dagger\) and set

\[
\mathcal B(z)=\frac12\sum_{a,b}a_a^\dagger a_b^\dagger
\otimes(A_{\rm eff})_{ab}
+\sum_a a_a^\dagger\otimes(j_{\rm eff}(z))_a.
\tag{16}
\]

All tensor products are graded; the complete displayed terms are even. The top auxiliary coefficient of \(e^{\mathcal B(z)}\) is exactly the low Berezin integral in (12), up to its fixed orientation sign. Projection onto that coefficient has norm one.

The CAR row and column bounds give

\[
\|\mathcal B(z)\|
\leq\frac d2\|A_{\rm eff}\|
+\sqrt d\,\|j_{\rm eff}(z)\|_c
\leq Cn+C\epsilon\sqrt n\,v.
\tag{17}
\]

This estimate is deliberately on the unnormalized integral. It remains finite when any or every low spin eigenvalue vanishes. It also controls all low/high mixing already present in (5) and (13). The factor \(\sqrt n\) in the linear bosonic source is harmless after Gaussian integration; replacing it by a separate estimate for each coefficient would obscure that fact.

## The full Bargmann integral

Combining (6), (11), (14)–(17), and acting on the external fermion/odd vacuum gives

\[
\|\mathcal Z(z)\|_{
\mathcal E}^2
\leq\exp\left[
C_2n+(1+C_3\epsilon^2)v^2
+C_4\epsilon\sqrt n\,v\right].
\tag{18}
\]

Choose one \(\theta>0\) and then \(\epsilon>0\), depending on the fixed stub margin and geometric constants, so that

\[
c:=1+\theta+C_3\epsilon^2,
\qquad c q^2<1.
\tag{19}
\]

Young's inequality bounds the last term in (18) by \(\theta v^2+C_4^2\epsilon^2n/(4\theta)\). The finite-dimensional complex Gaussian identity then gives

\[
\begin{aligned}
\|\mathcal Z\|_{
\mathcal F_{\rm ext,B}\otimes\mathcal E}^2
&\leq e^{C_5n}
\int e^{c\|D_Bz\|^2}\,d\gamma(z)\\
&=e^{C_5n}\det(1-cD_B^2)^{-1}\\
&\leq\exp\left[C_5n+
\frac{c\operatorname{Tr}D_B^2}{1-cq^2}\right]
\leq e^{C_6n}.
\end{aligned}
\tag{20}
\]

Here \(d\gamma=\pi^{-M}e^{-|z|^2}d^{2M}z\) at boson cutoff \(M\). Constants are independent of \(M\), of the spin cutoff, and of the odd-coordinate count apart from \(R=O(n)\). The use of \(D_B\), rather than an unsmoothed identity matrix, is essential: a bound by \(e^{c\|z\|^2}\) would have an infinite mode-count cost.

Restoring the original odd coordinates costs at most \(\max(1,\epsilon^{-1})^R\). Converting their coefficient \(\ell^2\) norm to the sum of external Hilbert norms costs \(2^{R/2}\). Thus

\[
\boxed{
\sum_I\left\|[\eta_I]\mathcal Z\right\|_{
\mathcal F_{\rm ext,B}\otimes\mathcal F_{\rm ext,F}}
\leq A_L^n.}
\tag{21}
\]

The external oscillator weights have already been included in the boundary maps and stub budget. Equation (21) therefore sums arbitrary levels and every odd coefficient, rather than bounding a fixed list of external states.

## Removing the cutoff and physical scope

For the external cutoff, setting omitted boson and fermion coherent coordinates to zero gives the lower-cutoff wavefunction. These coefficient restrictions are compatible. The uniform bound (20) therefore bounds the sum of squares of every finite set of Fock coefficients and defines the full external Fock vector. Weighted fermion rows converge because their tail Hilbert–Schmidt norms vanish. The internal high inverse and renormalized determinant have the limits established in the cited high/low Gaussian calculations. The low spin space has finite dimension at every fixed surface, including its zero modes. These facts justify the cutoff limit; nilpotence alone would not.

The new conclusion is that the diffuse matter external state introduces no further valence factorial or small-spin denominator once the actual annular source maps, the body contraction, and the internal Gaussian are placed in the same prescription. Those are concrete ingredients of the all-NS sphere calculation. The proof does not identify a capped finite trace with an unspecified punctured string-field regulator, so the physical finite-prescription comparison remains a condition of using (21) in that formulation.

Fixed target zero modes are parameters in (2). A nonzero deterministic scalar source adds its known body factor and a linear fermion source \(\epsilon\chi\,dh\); its norm can be retained through (8) and (14). Optimizing the resulting momentum damping, or integrating target momenta, requires the existing momentum/position estimate with the same conventions. Equation (21) by itself does not assert such an optimized bound or all-frequency holomorphy.

The ordinary all-NS spin Gaussian is the physical setting here. Ramond spin insertions require their actual twisted domain and polarization blocks, not merely the replacement of one determinant power. The sewing-compatible odd integration chain is also absent from this matter theorem. The planar-current proposition remains undecided.

## Assembly with the diffuse ghost state

The [ghost determinant](string-diffuse-ghost.md) and [weighted ghost boundary theorem](string-diffuse-ghost-boundary.md) control the ghost functional in the same frozen smooth constraint slice. Matter and ghost quadratic actions factor at fixed odd coordinates. If their coefficient families are \(M_I\) and \(G_J\), with their external Hilbert factors distinct, then

\[
\sum_K\left\|[\eta_K](M\otimes G)\right\|
\leq\left(\sum_I\|M_I\|\right)
\left(\sum_J\|G_J\|\right).
\tag{22}
\]

Only disjoint subsets contribute to a coefficient; their Grassmann signs do not increase this estimate. Thus common odd coordinates introduce no additional pairing factorial. The exact body scalar is organized once as

\[
C_0C_{\rm cap}^n\,
\frac{\widehat D_b}{\widehat D_\beta}
\left(\frac{\widehat A}{\widehat D_0}\right)^5
\widehat D_{1/2}^{,5},
\tag{23}
\]

with its selected puncture and zero-mode conventions from [the cap identity](string-cap-deligne.md). The spin factor in (23) remains split into the high vacuum factor and the unnormalized low polynomial until the matter insertions are integrated. The ghost theorem contributes its relative determinant and boundary deformation; its reference scalar is the ghost factor already present in (23).

Equations (21)–(23) therefore give an \(A_L^n\) coefficient bound for the complete diffuse **all-NS frozen local Gaussian**, in the specified common cap/heat prescription and with fixed target zero modes. This extends the earlier disjoint-profile local bound to genuinely overlapping intrinsic profiles. It includes arbitrary external oscillator levels at the fixed weight. It does not by itself bound additional moving-frame source slots, identify every finite prescription, reconstruct Ramond matter spin fields, or impose odd sewing compatibility. Those are separate steps needed to turn this local functional into the required global BV family.

The [finite-prescription theorem](string-finite-prescription.md) controls the remaining scalar comparison for its explicitly stated standard local class. Conformal heat weights and the conformal Hadamard member give the same finite linear trace. A fixed bounded angular point split or bounded local normal-ordering term instead multiplies (21) by an exterior scalar whose coefficient norm, and inverse coefficient norm, are \(A_L^n\). This preserves the complete frozen local bound without changing its external momentum normalization. The comparison first fixes the same covariance, projector, and low-mode split; it is not a replacement for identifying a separately specified BV functional or its sewing transport.
