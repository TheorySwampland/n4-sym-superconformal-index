# Complete eight-derivative quadratic kernel for the cubic KK scalar

## Result

The four direct lower-derivative functions left open in [kk-scalar-background.md](kk-scalar-background.md), equation (16), are now evaluated. In a horizon-regular, equation-reduced AF/Einstein field convention they are

\[
\boxed{
\begin{aligned}
d_r(w)&=-90w^2+336w^3,\\
d_t(w)&=54w^2+192w^3,\\
d_x(w)&=1014w^2-1600w^3,\\
d_0(w)&=-4050w^2+3456w^3+\frac{135}{4}w^4.
\end{aligned}}
\tag{1}
\]

Here $w=(r_h/r)^4$, $f=1-w$, $F=r^2f$, and

\[
\gamma=\frac{\mathfrak E_{3/2}(\tau)}{16(4\pi N)^{3/2}}.
\tag{2}
\]

The tree value is $\zeta(3)/(8\lambda^{3/2})$. All formulas are first order in this protected eight-derivative interaction. They are not an all-order string equation or an exact finite-rank SYM estimate.

For the unit-vacuum-normalized boundary-source field $\phi$, with leading action coefficient $\kappa_3=\pi^2/4$, the complete corrected quadratic action at fixed horizon radius is

\[
\boxed{
\begin{aligned}
I^{(2)}=\frac{\kappa_3}{2}\int dr\,r^3\Bigg\{
&[1+\gamma a_r(w)]F\,|\phi'|^2\\
&+\left[
[1+\gamma a_t(w)]\frac{\omega^2}{F}
+[1+\gamma a_x(w)]\frac{k^2}{r^2}
-3+\gamma a_0(w)
-48\gamma w^2\frac{k^4}{r^4}
\right]|\phi|^2\Bigg\}+O(\gamma^2),
\end{aligned}}
\tag{3}
\]

with the Fourier measure understood, and

\[
\begin{aligned}
a_r&=-75w-165w^2+501w^3,\\
a_t&=75w+129w^2+27w^3,\\
a_x&=1014w^2-1720w^3,\\
a_0&=-4050w^2+3816w^3+\frac{135}{4}w^4.
\end{aligned}
\tag{4}
\]

The known GKT metric-background contribution has been included exactly once in (4). The remaining functions (1) include the complete metric/five-form Hessian, the second curvature and volume jets, and the nonlinear singlet field conversion. The four functions depend on the chosen equation-reduced field coordinates; (3), its source convention, and its boundary prescription specify the result together.

This is a new explicit fixed-order response kernel for the actual dimension-three $[0,3,0]$ mode, subject to separate review. It retains every frequency and spatial momentum as a perturbative insertion. Treating the truncated fourth-spatial-derivative action as a nonperturbative ultraviolet theory would exceed its scope.

## Linear-supercurvature input

The actual scalar lift and normalization are in [kk-scalar-lift.md](kk-scalar-lift.md). Its compact metric representative has

\[
h_{\mu\nu}=-3qYg_{\mu\nu},\qquad
h_{ab}=q\mathsf H_{ab},\qquad
\mathsf H_{ab}=6Yg_{ab}+\nabla_a\nabla_bY,
\tag{5}
\]

and the standard-IIB potential perturbation is $a_4=2(Y*_5dq-q*_SdY)$. The scalar satisfies $(\Box_5+3)q=0$, and $-\Box_SY=21Y$. Normalize $\int Y^2=1$ in the formulas below. The geometric scalar kinetic coefficient is $240P$, where $P=N^2/(8\pi^5)$.

Write $H_{\mu\nu}=\nabla_\mu\nabla_\nu q$. In a local orthonormal frame, split the external directions into the time/radial plane $A$ and the three boundary spatial directions $B$. Define

\[
\begin{gathered}
\mathcal B=\operatorname{tr}_B H,\qquad
\mathcal W=H_{Ai}H^{Ai},\\
g_A=(\nabla_Aq)^2,\qquad g_B=(\nabla_Bq)^2,
\qquad \operatorname{tr}_AH=-3q-\mathcal B.
\end{gathered}
\tag{6}
\]

The symbol $\mathcal W$ in (6) is a Hessian cross contraction, not the eight-derivative invariant itself. Lorentzian tangent contractions are analytically continued with the scalar and five-form together to the Euclidean kernel (3).

The exact angular calculation in [kk-linear-supercurvature.md](kk-linear-supercurvature.md) gives the first-supercurvature-variation square

\[
\begin{aligned}
\mathcal I_{11}={}&w^2\big[
720H_{\mu\nu}H^{\mu\nu}
-3840\mathcal W+1920\mathcal B^2+34560q\mathcal B\\
&\hspace{20mm}+278640q^2-23040g_A+38400g_B\big]
+9720w^4q^2.
\end{aligned}
\tag{7}
\]

This includes both curvature and derivative-five-form terms. The projected algebraic $F_5^2$ first variation vanishes for this mode; the derivative-five-form part does not. The full finite result is saved in [kk-linear-supercurvature.json](kk-linear-supercurvature.json), with its reproducible script. Equation (7) is obtained from that result using the on-shell trace in (6), not by extrapolating the earlier null principal coefficient.

## Second metric jet and volume

The second-supercurvature term and the determinant variation must be included in addition to (7). In the compact **linear** metric path $g_\varepsilon=g+\varepsilon h$, their combined angular integral is

\[
\boxed{
\mathcal I_{20+\mathrm{vol}}=-14040w^4q^2.
}
\tag{8}
\]

There is no residual gradient or $qH$ term in this sum. The exact calculation is [kk-metric-second-jet.py](kk-metric-second-jet.py). It uses ordered covariant sphere jets from [kk-sphere-jet.md](kk-sphere-jet.md), rather than treating higher derivatives of the harmonic as commuting flat derivatives.

Here are details fixing the metric path and contractions in (8). At a product Riemann-normal point, the background coordinate metric obeys

\[
g_{ab,cd}=-\frac13(R_{acbd}+R_{adbc}).
\tag{9}
\]

The conversion of the covariant second jet of $h$ includes both derivatives of the connection acting on its tensor indices. The exact lower-index curvature on a linear metric path has its second coefficient from the two first-connection factors. Converting to an orthonormal frame also contributes the inverse-square-root metric expansion on each of the four curvature indices. Taking the ten-dimensional Weyl projection then gives $C_1,C_{[2]}$ in that transported frame.

Let $v_1=\tfrac12\operatorname{tr}h$ and $v_{[2]}=\tfrac18(\operatorname{tr}h)^2-\tfrac14\operatorname{tr}h^2$. The piece calculated in (8) is precisely

\[
D\mathcal W_4[C_{[2]}]
+v_1D\mathcal W_4[C_1]+v_{[2]}\mathcal W_4(C_0).
\tag{10}
\]

The term quadratic in $C_1$ is already in (7) and is not added twice. The background first derivative in the five-form completion vanishes, so no independent second five-form jet is required; see [kk-eight-derivative-hessian.md](kk-eight-derivative-hessian.md).

All local data are rational at the four exact zonal quadrature points. The code first scales to integer tensors and then contracts with exact rational normalization. It tests the allowed quadratic external-jet basis and the degree-three/four polynomial in $w$. As a normalization check, a constant ten-dimensional conformal rescaling gives the expected $-6\alpha^2\mathcal W_0$ in (10), which cancels the omitted $+6\alpha^2\mathcal W_0$ first-jet-square piece. Thus the full density has zero quadratic coefficient under that constant rescaling, as required by its ten-dimensional conformal weight.

## Nonlinear singlet conversion

A compact linear metric path is not yet the AF/Einstein scalar coordinate system in which the background-shift kernel was stated. Only singlet components of its quadratic field conversion can pair with the homogeneous thermal tadpole. Both required singlet maps are now explicit in [kk-breathing-conversion.md](kk-breathing-conversion.md).

With $A=\langle Y^2\rangle_{S^5}$, the compact breathing conversion is

\[
\nu_{\rm compact}=\nu_{\rm AF}+\frac{159}{20}Aq^2.
\tag{11}
\]

The coefficient of the five-dimensional Ricci scalar before the Einstein rescaling is

\[
Z(q)=\left\langle
\det(1+q\mathsf H)^{1/2}(1-3qY)^{3/2}
\right\rangle
=1-78Aq^2+O(q^3),
\tag{12}
\]

so $g_{5,\mathrm{compact}}=(1+52Aq^2)g_{5,E}$ is the corresponding massless metric conversion. In deriving (12), the five-form is kept in its physical constrained variables; substituting a self-dual ansatz into the pseudo-action before varying is not the derivation.

The Euclidean eight-derivative tadpole on these two shifts gives the contributions to the scalar operator

\[
\Delta d_0^{\rm metric}=117w^4,
\qquad
\Delta d_0^{\rm breathing}=-\frac{477}{4}w^4,
\qquad
\Delta d_0^{\rm total}=-\frac94w^4.
\tag{13}
\]

There is no gradient contribution in this compact convention. The sum in (13) is equivalent to **adding** $270w^4q^2$ to the invariant density, since the Euclidean correction is $-P\gamma\int\mathcal W$ while the scalar quadratic prefactor is $120P$.

Combining (7), (8), and (13) therefore gives the complete same-frame on-shell insertion density before external integration by parts:

\[
\boxed{
\begin{aligned}
\mathcal I_{
\rm direct}={}&w^2\big[
720H_{\mu\nu}H^{\mu\nu}
-3840\mathcal W+1920\mathcal B^2+34560q\mathcal B\\
&\hspace{20mm}+278640q^2-23040g_A+38400g_B\big]
-4050w^4q^2.
\end{aligned}}
\tag{14}
\]

The new term in (13) is a direct-vertex field conversion. It is not another copy of the GKT background shift. The equivalence between nonlinear sourced-solution differentiation and the separate background insertion is fixed by the source-response identity in the Hessian note.

## Horizon-regular equation reduction

There is a useful order of operations. On an Einstein factor with $R_{\mu\nu}=-4g_{\mu\nu}$ and $\Box q=-3q$, the weighted Bochner identity gives

\[
\int\sqrt g\,a H_{\mu\nu}H^{\mu\nu}
=\int\sqrt g\left(7a+\frac12\Box a\right)(\nabla q)^2
\tag{15}
\]

up to the displayed regular-source boundary terms. For $a=w^2$,

\[
\Box w^2=32w^2-64w^3.
\tag{16}
\]

Apply (15) to (14) before using the radial equation to eliminate further derivatives. Eliminating $q''$ first leads to an equivalent but horizon-singular intermediate field redefinition and obscures the regular normal form.

For a Fourier mode at Euclidean $(\omega,\mathbf k)$, put $v=q'$ and write the bilinear of opposite Fourier momenta. The remaining contractions are

\[
\begin{aligned}
\mathcal B&=-\frac{k^2}{r^2}q+\frac{3F}{r}v,\\
\mathcal W&=\frac{\omega^2k^2}{Fr^2}q^2
+\frac{k^2F}{r^2}(v-q/r)^2,\\
g_A&=\frac{\omega^2}{F}q^2+Fv^2,
\qquad g_B=\frac{k^2}{r^2}q^2.
\end{aligned}
\tag{17}
\]

After (15), the density is $A v^2+Bqv+Cq^2$. Retain the frequency-independent part $A_0v^2$, where

\[
A_0=F(10800w^2-40320w^3),
\qquad
A-A_0=-3840k^2w^2F/r^2.
\tag{18}
\]

The coefficient $(A-A_0)/F=-3840k^2w^2/r^2$ is smooth at the horizon. Integrate the $Bqv$ term once, and use the leading equation

\[
(r^3Fq')'=r^3\left(\frac{\omega^2}{F}+\frac{k^2}{r^2}-3\right)q
\tag{19}
\]

to remove only $(A-A_0)v^2$. The final integrated density is

\[
\begin{aligned}
\mathcal I_{\rm reduced}={}&F(10800w^2-40320w^3)v^2\\
&+\Bigg[
(-6480w^2-23040w^3)\frac{\omega^2}{F}
+(-121680w^2+192000w^3)\frac{k^2}{r^2}\\
&\hspace{8mm}+486000w^2-414720w^3-4050w^4
+5760w^2\frac{k^4}{r^4}\Bigg]q^2.
\end{aligned}
\tag{20}
\]

There are no $\omega^4$ or $\omega^2k^2$ terms. Multiplying (20) by $-1/120$ to convert $-P\gamma\mathcal I$ to the canonical quadratic operator proves (1) and recovers the already computed principal coefficient $-48$.

The integrations by parts are performed for smooth Euclidean solutions, with regularity at the cigar tip and the fixed AdS source. They produce no separated-point contribution at either endpoint. Near the boundary, the coefficients vanish at least as $w^2$ and the source behaves as $r^{-1}$; the boundary fluxes vanish. At the horizon, regular Cartesian cigar fields make the Bochner boundary flux vanish. The remaining radial integration-by-parts coefficients in (18) are smooth, and their boundary terms vanish for every regular Matsubara mode, including the static mode.

The assembly and reduction are reproduced by [kk-lower-kernel.py](kk-lower-kernel.py). It reads the saved exact first-variation coefficients, adds the separately specified second-jet and field-conversion terms, and verifies the cancellation of the two temporal quartic structures and all four polynomials in (1).

## Two-point insertion and temperature

Let $K_{\omega,k}$ solve the uncorrected regular radial equation with $K\sim r^{-1}$ for a unit boundary source. At fixed $r_h$, the correction to the quadratic on-shell coefficient is the single finite radial integral

\[
\begin{aligned}
\delta\mathcal Q_{[8]}(\omega,k)
=\kappa_3\gamma\int_{r_h}^{\infty}dr\,r^3
\Bigg[&a_rF(K')^2\\
&+\left(a_t\frac{\omega^2}{F}
+a_x\frac{k^2}{r^2}+a_0
-48w^2\frac{k^4}{r^4}\right)K^2\Bigg].
\end{aligned}
\tag{21}
\]

For $\log Z=-I_{\rm ren}$, the Euclidean connected two-point correction is $-\delta\mathcal Q_{[8]}$. Source normalizations and contact conventions are those of the background note. No additional ultraviolet counterterm divergence is introduced by the insertion in (21).

The direct coefficients obey

\[
d_r(1)=d_t(1)=246.
\tag{22}
\]

After the background is included, $a_r(1)=261$ and $a_t(1)=231$, so the ratio of horizon temporal and radial kinetic coefficients is $1-30\gamma+O(\gamma^2)$. This is consistent with the physical temperature $T=r_h(1+15\gamma)/\pi$. At fixed physical temperature, the response also includes the known dilation term

\[
15\gamma(\pi T)^2
\left(\hat\omega\partial_{\hat\omega}
+\hat{\mathbf k}\cdot\partial_{\hat{\mathbf k}}-2\right)\mathcal G_0,
\tag{23}
\]

with $\hat p=p/(\pi T)$. Equations (21) and (23) specify the complete first-order kernel at the stated effective-action order.

## Scope of completion

The calculation closes the fixed-order quadratic-vertex task for the specified actual KK probe. The linear metric/five-form lift, angular integration, completion terms, nonlinear singlet conversion, source normalization, background shift, and fixed-temperature correction are retained. The constrained five-form is handled through its physical leading fields and the first-order on-shell action variation; no independent correction is obtained by substituting $F=*F$ into the two-derivative pseudo-action before varying.

The four functions are not invariant under additional finite local equation-based field redefinitions. The convention fixed by (14)–(20) preserves the source and uses a horizon-regular reduction. A different convention must transport its boundary terms and response at the same time.

This is still a derivative expansion at one order. At large frequencies or in the complex black-hole core, omitted effective interactions can compete with it. In particular the lower-derivative terms in (1) contain powers of curvature that are not negligible merely because they have fewer external derivatives. Neither (3) nor (21) supplies a controlled value at the classical bounce or a rank-uniform all-order continued remainder. The original polynomial bound remains unresolved.
