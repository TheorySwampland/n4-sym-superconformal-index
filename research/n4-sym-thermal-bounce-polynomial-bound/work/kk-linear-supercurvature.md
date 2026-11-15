# Complete linear supercurvature of the cubic KK mode

## Result

The compact-gauge lift of the actual $k=3$ metric–five-form scalar now gives an evaluated, angular-integrated expression for the complete quadratic term $6\mathscr Q_0^2\mathscr Q_1^2$ of the protected superinvariant. This includes all external derivative orders in the **linear** supercurvature, not only its previously computed null principal symbol.

Use unit AdS and sphere radii, the geometric amplitude $q$, an angular normalization $\int_{S^5}Y^2=1$, and the thermal Weyl parameter $w=(z/z_h)^4$. The orthonormal external frame has directions $0,1$ in the time/radial plane and $i=2,3,4$ in the boundary-spatial plane. Put $q_A=\nabla_Aq$ and $q_{AB}=\nabla_A\nabla_Bq$. Define

\[
\begin{gathered}
A=-q_{00}+q_{11},\qquad B=q_{22}+q_{33}+q_{44},
\qquad A+B=-3q,\\
U=q_{00}^2+q_{11}^2-2q_{01}^2-\frac{A^2}{2},\\
V=\sum_iq_{ii}^2+2\sum_{i<j}q_{ij}^2-\frac{B^2}{3},\\
W=\sum_i(q_{1i}^2-q_{0i}^2),\qquad
G_A=-q_0^2+q_1^2,\qquad G_B=\sum_iq_i^2.
\end{gathered}
\tag{1}
\]

The trace relation uses the actual leading equation $(\Box_5+3)q=0$. The quantities in (1) are Lorentzian bilinear invariants; complex Euclidean modes are obtained by analytic continuation and polarization of the quadratic expression.

In the normalization $\mathcal W_0=180w^4$, the answer is

\[
\boxed{
\begin{aligned}
\int_{S^5}\mathcal W_{11}
=w^2\big[&720U+720V-2400W+2520B^2+36720qB\\
&+(281880+9720w^2)q^2-23040G_A+38400G_B\big].
\end{aligned}}
\tag{2}
\]

Here $\mathcal W_{11}$ is the quadratic Taylor coefficient arising from $6\mathscr Q_0^2\mathscr Q_1^2+\mathrm{c.c.}$, not the entire quadratic coefficient of $\sqrt g\,\mathcal W$. The nonlinear curvature term and the volume variation are separate pieces. The second functional derivative is twice the quadratic Taylor coefficient.

For the actual mode, the irreducibly projected variation of the algebraic $F_5^2$ tensor vanishes, while the full derivative-five-form contribution does not. The latter gives the complete completion contribution at this quadratic order:

\[
\boxed{
\begin{aligned}
\int_{S^5}\mathcal W_{11,F}
=w^2\big[&252U+252V-840W+882B^2+12852qB\\
&+98658q^2-14976G_A+24960G_B\big].
\end{aligned}}
\tag{3}
\]

The pure-curvature portion of $\mathcal W_{11}$ is obtained by subtracting (3):

\[
\begin{aligned}
\int_{S^5}\mathcal W_{11,C}
=w^2\big[&468U+468V-1560W+1638B^2+23868qB\\
&+(183222+9720w^2)q^2-8064G_A+13440G_B\big].
\end{aligned}
\tag{4}
\]

Equations (2)–(4) are reproduced by [kk-linear-supercurvature.py](kk-linear-supercurvature.py), with rational output in [kk-linear-supercurvature.json](kk-linear-supercurvature.json). The new calculation remains subject to separate review. It does not yet perform the final radial integration by parts, source conversion, or continued thermal response.

## Full moving-frame five-form

Write the compact metric lift as

\[
h_{\mu\nu}=-3qYg_{\mu\nu},\qquad
h_{\mu a}=0,\qquad
h_{ab}=qH_{ab},\qquad
H_{ab}=6Yg_{ab}+Y_{ab},
\tag{5}
\]

where $v_a=\nabla_aY$, $Y_{ab}=\nabla_a\nabla_bY$, and $\operatorname{tr}H=9Y$. The standard IIB four-form perturbation is $a_4=2(Y*_5dq-q*_SdY)$, as established in [kk-principal-vertex.md](kk-principal-vertex.md). Its coordinate five-form variation has pure components $-6qY\,\mathrm{vol}_5$ and $42qY\,\mathrm{vol}_S$ on the scalar equation.

The symmetric vielbein change subtracts one half of $h$ on every covariant index. Since the two metric traces are $-15qY$ and $9qY$, the full orthonormal-frame variation is

\[
\begin{aligned}
F^{(1)}_{\mu\nu\rho\sigma\lambda}
&=24qY\epsilon_{\mu\nu\rho\sigma\lambda},\qquad
F^{(1)}_{abcde}=24qY\epsilon_{abcde},\\
F^{(1)}_{\mu\nu\rho\sigma a}
&=2v_a\epsilon_{\mu\nu\rho\sigma\lambda}q^\lambda,\qquad
F^{(1)}_{\mu abcd}=-2q_\mu\epsilon_{abcde}v^e.
\end{aligned}
\tag{6}
\]

Thus the full frame variation, not merely its high-frequency part, is self-dual. The factors in (6) use $F_5^{(0)}=4(\mathrm{vol}_5+\mathrm{vol}_S)$; using the reduced LMRS five-form without restoring its factor four would change the result.

Let $D_{A;I_1\ldots I_5}=\delta(\nabla_AF_{I_1\ldots I_5})$ in this moving frame. The exact connection formula is

\[
D_{A;I_1\ldots I_5}
=\nabla_AF^{(1)}_{I_1\ldots I_5}
+\sum_{j=1}^5\delta\omega_{A I_j C}\eta^{CD}
F^{(0)}_{I_1\ldots D\ldots I_5},
\quad
\delta\omega_{ABC}=\frac12(\nabla_Ch_{AB}-\nabla_Bh_{AC}).
\tag{7}
\]

The plus sign follows either from the covector connection or by substituting $F^{(1)}_{\rm coord}=F^{(1)}_{\rm frame}+\frac12h\cdot F^{(0)}$ in the coordinate variation $\nabla F^{(1)}_{\rm coord}-\delta\Gamma\cdot F^{(0)}$. Within-plane spin rotations annihilate the corresponding background volume form. Only the mixed rotations in (7) contribute.

The independent derivative components are consequently

\[
\begin{aligned}
D_{\mu;\nu_1\cdots\nu_5}&=24q_\mu Y\epsilon_{\nu_1\cdots\nu_5},&
D_{a;\nu_1\cdots\nu_5}&=24qv_a\epsilon_{\nu_1\cdots\nu_5},\\
D_{\mu;b_1\cdots b_5}&=24q_\mu Y\epsilon_{b_1\cdots b_5},&
D_{a;b_1\cdots b_5}&=24qv_a\epsilon_{b_1\cdots b_5},\\
D_{\mu;\nu\rho\sigma\lambda a}
&=2v_a\epsilon_{\nu\rho\sigma\lambda\kappa}
(q_\mu{}^\kappa+3q\delta_\mu{}^\kappa),\\
D_{b;\mu\nu\rho\sigma a}
&=2(Y_{ba}+H_{ba})\epsilon_{\mu\nu\rho\sigma\lambda}q^\lambda,\\
D_{\mu;\nu abcd}
&=-2(q_{\mu\nu}+3qg_{\mu\nu})\epsilon_{abcde}v^e,\\
D_{b;\mu acde}
&=-2q_\mu\epsilon_{acdef}(Y_b{}^f+H_b{}^f).
\end{aligned}
\tag{8}
\]

The implementation checks the full linear Bianchi identity $D_{[A;I_1\ldots I_5]}=0$ and self-duality in the five antisymmetric indices, including the lower-derivative terms in (8).

## Algebraic completion and curvature variation

The algebraic completion simplifies for a structural reason. Equation (6) is the sum of $6qYF_5^{(0)}$ and an infinitesimal Lorentz rotation of the Freund–Rubin five-form, with mixed rotation parameter proportional to $q_\mu v_a$. The irreducible $1050^+$ projection of $F_5^{(0)}F_5^{(0)}$ is zero. Covariance and homogeneity imply that its first variation vanishes along both scaling and Lorentz-orbit directions. Thus

\[
\delta\big(F_5^2\big)_{1050^+}=0
\tag{9}
\]

for this scalar. This is stronger than dropping the term because its background value is zero. The Clifford contraction verifies (9) coefficientwise for the complete linear mode.

The derivative part of the completion is imaginary in the real Lorentzian metric/five-form convention of the superspace invariant. Its cross term with the real curvature variation cancels between the invariant and its complex conjugate. Therefore the only nonzero quadratic completion piece is its squared derivative contribution. The preceding [Hessian reduction](kk-eight-derivative-hessian.md) already proves that the first derivative of the invariant with respect to the completion tensor vanishes on the neutral background, so no second completion jet or volume-times-first-completion term has been omitted from (3).

The moving-frame curvature variation is also finite in terms of the same harmonic jets. Denote the background external Riemann tensor by $R^{(0)}_{\mu\nu\rho\sigma}$, including its thermal Weyl part. The independent components are

\[
\begin{aligned}
R^{(1)}_{\mu\nu\rho\sigma}
={}&-\frac32Y(g_{\mu\sigma}q_{\nu\rho}+g_{\nu\rho}q_{\mu\sigma}
-g_{\mu\rho}q_{\nu\sigma}-g_{\nu\sigma}q_{\mu\rho})
+3qY R^{(0)}_{\mu\nu\rho\sigma},\\
R^{(1)}_{\mu\nu\rho a}
={}&-\frac32v_a(g_{\nu\rho}q_\mu-g_{\mu\rho}q_\nu),\\
R^{(1)}_{\mu a\nu b}
={}&\frac32qg_{\mu\nu}Y_{ab}-\frac12q_{\mu\nu}H_{ab},\\
R^{(1)}_{\mu abc}
={}&\frac52q_\mu(v_cg_{ab}-v_bg_{ac}),\\
R^{(1)}_{abcd}
={}&3q(g_{ad}Y_{bc}+g_{bc}Y_{ad}-g_{ac}Y_{bd}-g_{bd}Y_{ac})
-6qY R^{(0)}_{abcd}.
\end{aligned}
\tag{10}
\]

The sphere Hessian part of $H_{ab}$ is an infinitesimal sphere diffeomorphism and does not change the orthonormal constant-curvature sphere tensor. Also $\nabla_cH_{ab}-\nabla_bH_{ac}=5(v_cg_{ab}-v_bg_{ac})$. These identities remove apparent third and fourth harmonic derivatives from (10). The script checks that the Ricci contraction of (10) equals the standard-IIB linear flux stress tensor from (6) for unrestricted nontrivial external jets obeying $\Box q=-3q$.

## Exact angular reduction

The superform uses the same calibrated Clifford/exterior-algebra engine as the principal calculation. At fixed $w$, substitute (6), (8), and (10) into

\[
\mathscr Q_1=(\vartheta\Gamma^{MNP}\vartheta)
(\vartheta\Gamma^{QRS}\vartheta)
\left[\frac18\eta_{PS}R^{(1)}_{MNQR}
+\frac{i}{48}D_{M;NPQRS}
+\frac1{384}\delta(F_{MNPTU}F_{QRS}{}^{TU})\right].
\tag{11}
\]

The use of the unprojected Riemann tensor is legitimate in (11): the Grassmann contraction performs the Weyl and $1050^+$ projection. It is not an assumption that the Ricci variation vanishes away from principal order.

Choose the real zonal harmonic proportional to $Y(t)=8t^3-3t$, $t=n_1$ on the unit $S^5$. In a tangent frame aligned with $\nabla t$,

\[
v_1=(24t^2-3)\sqrt{1-t^2},\qquad
Y_{11}=48t(1-t^2)-t(24t^2-3),\qquad
Y_{aa}=-t(24t^2-3)\quad(a>1).
\tag{12}
\]

Every rotationally contracted quadratic expression is an even polynomial in $t$ of degree at most six. The uniform-sphere moments are $1,1/6,1/16,1/32$ for $1,t^2,t^4,t^6$, while $\mathbb E(Y^2)=1/2$. Exact evaluation at $t=0,3/5,4/5,1$ therefore integrates all such expressions with weights

\[
\left(\frac{7145}{13824},\frac{53125}{96768},
-\frac{3125}{32256},\frac{143}{4608}\right),
\tag{13}
\]

followed by division by $\mathbb E(Y^2)=1/2$. This is a polynomial quadrature identity, not a numerical angular approximation. At the two interior nodes all harmonic jets have common denominator 125; rescaling them before the Clifford contraction leaves exact Gaussian-integer coefficients, and the final rescaling is rational.

Algebraic $SO(1,1)\times SO(3)$ symmetry reduces the external quadratic expression on the scalar equation to the eight invariants in (1). The script evaluates a basis for those invariants. The only dependence of $\mathscr Q_1$ on the background Weyl amplitude is the last term of the first line of (10), linear in $w$ and in $q$. Hence three exact values of $w$ determine the residual degree-two polynomial after the common factor $w^2$ from $\mathscr Q_0^2$ is stripped. Its odd term is zero; its quadratic coefficient is the $9720w^2q^2$ shown in (2) and (4).

For an integration-by-parts calculation, (2) has the useful equivalent local form

\[
\begin{aligned}
\frac1{w^2}\int\mathcal W_{11}
={}&720\|\nabla\nabla q\|^2-3840W+1920B^2+34560qB\\
&+(278640+9720w^2)q^2-23040G_A+38400G_B.
\end{aligned}
\tag{14}
\]

For a scalar weight $F$ and suitable boundary conditions, the weighted Bochner identity on the same Einstein background gives, using the leading scalar equation,

\[
\int\sqrt g\,F\|\nabla\nabla q\|^2
=\int\sqrt g\left[
\left(4F+\frac12\Box F\right)(\nabla q)^2
+\left(9F+\frac32\Box F\right)q^2\right]
\tag{15}
\]

up to its explicit integration-by-parts boundary form. Equations (14)–(15) are offered to assemble the radial kernel; dropping the boundary form without the source/counterterm prescription would change a boundary correlator.

## Scope

The Einstein, Bianchi and self-duality checks test the newly added full linear jets. They do not repeat the completed principal-symbol exploration. The null principal limit of (2) is consistent with the earlier $5760w^2Q^2q^2$ result, while (3) contains the earlier $2016$ five-form part.

The remaining pure-curvature nonlinear jet and determinant variation must be added before multiplying by the action coefficient $-P\gamma_{[8]}$, $P=N^2/(8\pi^5)$. The canonical field conversion is $\varphi_{\rm can}=\sqrt{240P}\,q$. The nonlinear/source conversion, corrected background contribution, and radial integrations by parts must be kept in the same field convention. Equations (2)–(4) alone are not the full corrected scalar kernel and supply no rank-uniform bounce bound.

Run `uv run research/n4-sym-thermal-bounce-polynomial-bound/work/kk-linear-supercurvature.py` to reproduce the exact contraction and regenerate the rational output.
