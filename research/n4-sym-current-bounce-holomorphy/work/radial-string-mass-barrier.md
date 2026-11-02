# Massive channel in the black-brane exterior

The actual black-brane geometry changes the channel picture of the [stationary slab model](radial-string-stationary.md). A massive scalar at zero boundary momentum has a strictly increasing radial potential, from zero at the horizon to infinity at the AdS boundary. Every mass therefore has the same continuum threshold \(E=0\). The apparent highest-level threshold at a fixed radius is a radial turning point, not a new asymptotic scattering threshold.

For a source at fixed exterior radius \(R\), the absorptive massive resolvent has the controlled fixed-energy, large-mass behavior

\[
\operatorname{Im}\mathcal R_M^R(E;R,R')
\sim
\frac{\sinh(\beta E/2)}
{2\mu[F(R)F(R')]^{1/4}}
e^{-\mu[D(R)+D(R')]},
\quad
\mu=\sqrt{M^2+4/L^2},
\tag{1}
\]

where

\[
D(R)=\frac L2\operatorname{arcosh}\frac{R^2}{r_h^2}
\tag{2}
\]

is the proper exterior distance from the horizon. This gives a conditional summability criterion for an absorptive tower sourced away from the horizon. It does not suppress the local real part of the resolvent, and it is not uniform when the source reaches the horizon. The [horizon-source calculation](horizon-source-overlap.md) treats the latter case.

## Actual diagonal radial operator

Use

\[
ds_5^2=-F(r)dt^2+\frac{dr^2}{F(r)}
+\frac{r^2}{L^2}d\mathbf x^2,
\qquad
F(r)=\frac{r^2}{L^2}-\frac{r_h^4}{L^2r^2},
\qquad \beta=\frac{\pi L^2}{r_h}.
\]

Let \(x=r_*\), with \(dx/dr=F^{-1}\), and set the AdS boundary at \(x=0\). The horizon is at \(x=-\infty\). A minimally coupled scalar \(e^{-iEt}\phi(r)\) of mass \(M\) obeys

\[
\frac1{r^3}\partial_r(r^3F\partial_r\phi)
+\left(\frac{E^2}{F}-M^2\right)\phi=0.
\]

With \(\psi=r^{3/2}\phi\), this is

\[
H_M\psi=E^2\psi,
\quad H_M=-\partial_x^2+V_M,
\quad
\boxed{V_M=F\left[M^2+\frac{3F'}{2r}+\frac{3F}{4r^2}\right].}
\tag{3}
\]

Writing \(a=r_h^4/L^2\),

\[
V_M=
\left(M^2+\frac{15}{4L^2}\right)\frac{r^2}{L^2}
-\frac{a(M^2+3/(2L^2))}{r^2}
-\frac{9a^2}{4r^6}.
\tag{4}
\]

For \(M^2\ge0\), every term in \(dV_M/dr\) is positive. Thus \(V_M\) increases strictly from zero to infinity and has one turning point for every \(E>0\). There is no exterior trapping well in this scalar model.

At the boundary,

\[
V_M(x)=\frac{M^2L^2+15/4}{x^2}+o(x^{-2}),
\qquad
\psi\sim(-x)^{1/2\pm\sqrt{4+M^2L^2}}.
\tag{5}
\]

Equivalently \(\phi\sim r^{-2\mp\sqrt{4+M^2L^2}}\). Setting the massive boundary source to zero selects the normalizable branch. There is no massive flat out lead at the AdS boundary. At the other end, \(V_M\to0\), so each mass has a horizon continuum for every \(E>0\). A positive bulk mass is not a gap in the Killing-energy spectrum.

For comparison, the physical classical current uses \(\psi_J=\sqrt r\,A_x\) and

\[
H_J=-\partial_x^2+V_J,
\qquad
V_J=\frac{FF'}{2r}-\frac{F^2}{4r^2}.
\tag{6}
\]

The scalar operator is a definite heavy-channel model. A fixed-spin channel whose curvature terms remain bounded relative to \(M^2\) has the same leading mass barrier. This statement is not uniform over string states of growing spin or over their complete GS couplings.

## Exact sourced spectral kernel

Define

\[
\mathcal R_M^R(E)=[H_M-(E+i0)^2]^{-1}.
\]

Let \(u_M\) be the horizon-normalized ingoing solution, \(u_M\sim e^{-iEx}\), and let \(v_M\) be a real solution normalizable at the boundary. Set

\[
W_M=u_Mv_M'-u_M'v_M.
\]

The Green kernel is

\[
\mathcal R_M^R(E;x,x')
=-\frac{u_M(x_<)v_M(x_>)}{W_M}.
\]

The conserved horizon Wronskian gives the exact identity

\[
\boxed{
\operatorname{Im}\mathcal R_M^R(E;x,x')
=\frac{E}{|W_M|^2}v_M(x)v_M(x').}
\tag{7}
\]

For example, if \(v_M=A_Me^{-iEx}+A_M^*e^{iEx}\) at the horizon, then \(|W_M|^2=4E^2|A_M|^2\). The right side of (7) is a positive rank-one kernel for real \(E>0\).

For a canonical Schrödinger source \(j_M(x)\), the induced heavy horizon flux is therefore

\[
\boxed{
\langle j_M,\operatorname{Im}\mathcal R_M^R j_M\rangle
=\frac{E}{|W_M|^2}
\left|\int_{-\infty}^0v_M(x)j_M(x)dx\right|^2.}
\tag{8}
\]

This quantity has a direct sourced interpretation. It does not require assigning an oscillator out-state projector at a finite radius.

The source measure matters. If the covariant scalar equation has source \(j_{\mathrm{cov}}\), multiplying it into the canonical equation gives, up to the chosen sign,

\[
j_M=F r^{3/2}j_{\mathrm{cov}}.
\tag{9}
\]

This factor is essential when comparing optical-coordinate kernels with proper-volume operator bounds.

## Principal barrier action

For the leading mass potential \(M^2F\), let \(r_t\) solve \(M^2F(r_t)=E^2\). If \(R>r_t\), define

\[
S(M,E;R)=\int_{r_t}^{R}\frac{dr}{F(r)}
\sqrt{M^2F(r)-E^2}.
\tag{10}
\]

The zero-frequency action is \(MD(R)\), with (2). An exact evaluation is possible. Put

\[
Y=\frac{R^2}{r_h^2},\quad
\eta=\frac{EL}{Mr_h},\quad
c=\frac{\eta^2}{2},\quad d=\sqrt{1+c^2},\quad a=c+d,
\]

\[
t=\operatorname{arcosh}\frac{Y-c}{d},\qquad z=\tanh(t/2).
\]

For \(Y>a\),

\[
\boxed{
S=\frac{ML}{2}\left\{
t-\eta\left[
\arctan\frac{z(a+1)}{a\eta}
+\operatorname{arctanh}\frac{z(a-1)}{a\eta}
\right]\right\}.}
\tag{11}
\]

This follows from

\[
\frac{2S}{ML}
=\int_a^Y\frac{\sqrt{y^2-\eta^2y-1}}{y^2-1}\,dy
\]

by \(y=c+d\cosh t\). It is an action in the actual black-brane geometry, without an imposed switching profile.

There is also a useful global bound throughout the barrier regime:

\[
\boxed{
\max\{0,MD(R)-\beta E/4\}
\le S(M,E;R)\le MD(R).}
\tag{12}
\]

For completeness, write \(I=2S/(ML)\). Differentiation gives

\[
\partial_\eta I
=-\left[\arctan(zA)+\operatorname{arctanh}(zB)\right],
\quad
A=\frac{a+1}{a\eta},\quad B=\frac{a-1}{a\eta}.
\]

With \(v=1/A\), the function
\(f(a)=\arctan v-\operatorname{arctanh}(v/a)\)
has \(f(1)=0\) and
\(f'(a)=v(a+1)/[a(a^2+1)]>0\).
Hence \(-\pi/2\le\partial_\eta I\le0\). Integrating from \(\eta=0\), where \(I=\operatorname{arcosh}Y\), proves (12).

At fixed exterior \(R\) and small \(E/M\),

\[
S=MD(R)-\frac{\beta E}{4}
+\frac{E^2L^3}{4M\sqrt{R^4-r_h^4}}
+O_R(E^4/M^3).
\tag{13}
\]

In particular, \(e^{-2S}\le e^{-2MD+\beta E/2}\) whenever that bound is useful. Equation (12) is exact for the principal action; it is not by itself a theorem about all resolvent prefactors or all string channels.

## Controlled fixed-energy large-mass kernel

The asymptotic (1) can be obtained from the exact scalar equation, with control on compact exterior radius sets and compact positive energy intervals. Let

\[
D=D(r),\qquad
\kappa=\frac{F'(r_h)}2=\frac{2\pi}{\beta},\qquad
\omega=E/\kappa,\qquad
\chi=F^{1/4}\psi.
\]

Since \(r^2=r_h^2\cosh(2D/L)\), the proper-distance equation has logarithmic derivative

\[
P(D)=\partial_D\log(\sqrt F\,r^3)
=\frac4L\coth(4D/L).
\]

Removing this first derivative gives the exact equation

\[
\chi''=
\left[\mu^2-\frac{\omega^2+1/4}{D^2}+W_E(D)\right]\chi,
\quad \mu^2=M^2+4/L^2,
\tag{14}
\]

\[
\begin{aligned}
W_E(D)={}&-\frac4{L^2}\operatorname{csch}^2(4D/L)
-\frac{E^2L^2}{r_h^2}
\frac{\cosh(2D/L)}{\sinh^2(2D/L)}
+\frac{\omega^2+1/4}{D^2}.
\end{aligned}
\tag{15}
\]

The singular terms cancel at \(D=0\); \(W_E\) is bounded there and integrable at infinity. These properties are uniform for \(E\) in a compact positive interval.

The recessive reference solution is \(\sqrt D\,K_{i\omega}(\mu D)\), with companion \(\sqrt D\,I_{i\omega}(\mu D)\). Their [Wronskian](https://dlmf.nist.gov/10.28) and [large-argument bounds](https://dlmf.nist.gov/10.40) make the envelope-weighted Volterra kernel of the perturbation (15) \(O(1/\mu)\). Iterating that equation gives relative \(O((\mu L)^{-1})\) control on fixed exterior compacts and the same relative control on the nonzero horizon Frobenius coefficients. A pointwise relative estimate through the near-horizon zeros of \(K_{i\omega}\) is not needed.

The local horizon spectral kernel is normalized by

\[
\frac{\sinh(\pi\omega)}{\pi\kappa}
K_{i\omega}(\mu D)K_{i\omega}(\mu D').
\]

Transporting the recessive solution through the exact geometry and using
\(K_{i\omega}(z)\sim\sqrt{\pi/(2z)}e^{-z}\)
then gives

\[
\boxed{
\operatorname{Im}\mathcal R_M^R(E;R,R')
=\frac{\sinh(\beta E/2)}
{2\mu[F(R)F(R')]^{1/4}}
e^{-\mu[D(R)+D(R')]}
\left[1+O((\mu L)^{-1})\right].}
\tag{16}
\]

The error scope is fixed \(E\) in such a compact interval, fixed exterior compacts, and \(M\to\infty\). It is not uniform in \(E/M\), in growing spin, or in the fixed-coupling high-frequency limit. The positivity of the rank-one kernel remains exact independently of the approximation.

The local real diagonal has a different leading behavior,

\[
\operatorname{Re}\mathcal R_M^R(E;R,R)
\sim\frac1{2M\sqrt{F(R)}}.
\tag{17}
\]

It is the ordinary short-distance virtual propagator. The corresponding source operator has polynomial inverse-mass suppression, rather than the horizon exponential. The mass barrier therefore controls the absorptive part, not the entire heavy-channel Schur complement.

## Local turning point and high-level smoothing

At large \(E/T\), the normalizable branch near a simple turning point is described by the Airy approximation. If the principal turning point is at \(R\), then

\[
q_R:=\left.\frac{dV_M}{dx}\right|_R
\simeq E^2F'(R),
\qquad
z=\frac{V_M(R)-E^2}{q_R^{2/3}}.
\]

The leading spectral kernel on the diagonal is

\[
\operatorname{Im}\mathcal R_M^R(E;R,R)
\simeq\pi q_R^{-1/3}\operatorname{Ai}(z)^2.
\tag{18}
\]

This is the geometric-optics connection formula with the regular horizon normalization. In particular, it is finite at \(z=0\); the slab factor \(E/k_M(R)\) does not represent a real spectral singularity of the exterior problem.

The transition width in mass squared is

\[
\delta M^2\asymp
\frac{E^{4/3}F'(R)^{2/3}}{F(R)}.
\tag{19}
\]

For \(M_m^2=4m/\alpha'\),

\[
m_{\mathrm{crit}}(R)=\frac{\alpha'E^2}{4F(R)},
\qquad
\frac{\delta m}{m_{\mathrm{crit}}}
\asymp\left(\frac{F'(R)}E\right)^{2/3}.
\]

At fixed \(R/r_h>1\), this gives \(\delta m\asymp\nu^{4/3}/\sqrt\lambda\), while \(m_{\mathrm{crit}}\asymp\nu^2/\sqrt\lambda\). Many levels can lie in this smooth turning band. Equations (18)–(19) are leading analytic WKB statements, distinct from the exact monotonicity and exact identity (7). A full summed string estimate still needs uniform channel couplings and spin control.

## Current self-energy and boundary response

The massive channel can be connected to the current without introducing a flat massive lead. At a finite boundary regulator, write the canonical radial block system as

\[
\begin{pmatrix}
H_J-E^2&W_{JH}(E)\\
W_{HJ}(E)&H_H-(E+i0)^2
\end{pmatrix}
\begin{pmatrix}\psi_J\\\psi_H\end{pmatrix}=0,
\]

with zero massive boundary source and ingoing horizon conditions. Eliminating the heavy field gives

\[
\left[H_J-E^2-\Sigma^R(E)\right]\psi_J=0,
\qquad
\boxed{\Sigma^R=W_{JH}\mathcal R_H^R W_{HJ}.}
\tag{20}
\]

For a diagonal scalar approximation to the heavy block and Hermitian real-frequency mixing, its absorptive quadratic form is

\[
\langle\psi_J,\operatorname{Im}\Sigma^R\psi_J\rangle
=\sum_a\frac{E}{|W_a|^2}
\left|\int v_a(x)\,[W_{aJ}\psi_J](x)dx\right|^2\ge0.
\tag{21}
\]

This is a sum of actual sourced heavy-channel horizon fluxes. It is more specific than a local oscillator probability, but is not automatically the change in the full current spectral density: the current wave and its source normalization also change.

For example, normalize the unperturbed current solution to one at a finite radial boundary and let \(\Lambda_J(E)\) be its outward canonical derivative. Green's identity gives, at first order in \(\Sigma\),

\[
\delta\Lambda_J(E)
=-\int dx\,dx'\,
\psi_J(E,x)\Sigma^R(E;x,x')\psi_J(E,x').
\tag{22}
\]

This is an analytic bilinear expression, without complex conjugation, for the reciprocal scalar block displayed here. A general matrix system uses its left and right boundary Poisson maps. The physical current map requires restoring the \(\psi_J=\sqrt r\,A_x\) boundary factors and the standard local counterterms before removing the regulator. Equation (22) explains why positivity of (21) alone does not fix the sign or analytic structure of the full current correction.

The tidal calculation suggests the principal high-energy mixing

\[
W_{aJ}(E,r)\simeq
-\frac{2\alpha'^2E^2F(r)r_h^4}{L^2r^6}\,q_a.
\tag{23}
\]

It correctly reproduces the forward eikonal vertex. It is not the complete GS/current mixing operator, including derivative, polarization, and RR terms. In particular, a uniform Feshbach estimate cannot be obtained by silently replacing the actual operator by (23) at every level and frequency.

## Absorptive tower comparison and its limit

For fixed exterior source support with \(D\ge D_0>0\), (16) supplies an exponential factor \(e^{-2\mu D_0}\) for the diagonal absorptive form, multiplied by source and geometric powers. A conditional comparison with the flat Type-II density is useful:

\[
M_N^2\simeq\frac{4N}{\alpha'},\qquad
d_N\asymp N^{-11/2}e^{4\pi\sqrt{2N}},\qquad
\beta_H=2\sqrt2\pi\sqrt{\alpha'}.
\]

These flat-space formulas are given in [Kawamoto–Matsuo, appendix A.1](https://arxiv.org/html/1304.7488#A1.SS1) and [Canneti, equation (3.17)](https://arxiv.org/pdf/2406.08405). If this density is an upper majorant and individual source couplings grow only polynomially, a sufficient condition for the absorptive tower sum is

\[
\boxed{2D_0>\beta_H.}
\tag{24}
\]

For point support at \(R\), this is

\[
\frac R{r_h}>
\sqrt{\cosh(2\pi\sqrt2\,\lambda^{-1/4})}
=1+2\pi^2\lambda^{-1/2}+O(\lambda^{-1}).
\tag{25}
\]

The off-diagonal kernel requires \(D(R)+D(R')>\beta_H\); there is no extra factor of two. These are conditional density comparisons, not established level-uniform theorems for all excited strings in this geometry.

Two distinct limitations prevent turning (24) into the required current bound. First, the real local resolvent in (17) has only polynomial suppression, so (24) does not sum the full virtual self-energy. Second, the current-induced source in (23) extends to the horizon. Although it vanishes as \(F\), its support has \(D_0=0\); the heavy horizon layer can then produce polynomial rather than exponential mass suppression. The [horizon-source overlap](horizon-source-overlap.md) computes that effect and distinguishes the already inclusive four-oscillator weights from the full Hagedorn state count.

The actual-geometry result is therefore a sourced spectral kernel, a controlled fixed-radius mass barrier, and a boundary self-energy formula with the correct endpoint conditions. The remaining inputs are the physical weighted GS/current vertices, their behavior throughout the horizon layer, and uniform growing-frequency control of the full Schur map. Unitarity and this barrier alone do not bound the exact reflected current sector or settle the common-neighborhood proposition.

## Uniform comparison for a horizon-reaching source

The weighted Volterra equation can also control the layer \(D=O(1/\mu)\). After the correct horizon normalization, it transfers the leading overlap in [the horizon-source calculation](horizon-source-overlap.md) to the exact scalar black-brane operator. This section keeps \(\eta=E/\kappa\) in a fixed compact interval \(0<\eta_-\le\eta\le\eta_+<\infty\).

Use the exact proper-distance equation (14)–(15), and denote its bounded integrable remainder by \(\mathcal V_E(D)=W_E(D)\). Set

\[
f_\mu(D)=\sqrt D\,K_{i\eta}(\mu D),
\qquad
g_\mu(D)=\sqrt D\,I_{i\eta}(\mu D),
\qquad
\mathcal W_D(f_\mu,g_\mu)=1.
\]

The nonvanishing envelopes

\[
e_\mu(D)=\frac{\sqrt D\,e^{-\mu D}}{\sqrt{1+\mu D}},
\qquad
E_\mu(D)=e_\mu(D)e^{2\mu D}
\tag{26}
\]

obey \(|f_\mu|\le C e_\mu\), \(|g_\mu|\le C E_\mu\), uniformly for this compact order interval. In particular, no estimate divides by the oscillating \(K_{i\eta}\) itself.

The normalizable solution with the reference recessive normalization satisfies

\[
\chi(D)=f_\mu(D)+
\int_D^\infty\mathcal K_\mu(D,S)
\mathcal V_E(S)\chi(S)\,dS,
\]

\[
\mathcal K_\mu(D,S)
=f_\mu(D)g_\mu(S)-g_\mu(D)f_\mu(S).
\tag{27}
\]

For \(S\ge D\), its envelope quotient is bounded by

\[
\frac{|\mathcal K_\mu(D,S)|e_\mu(S)}{e_\mu(D)}
\le C\frac{S}{1+\mu S}
\left[1+e^{-2\mu(S-D)}\right]
\le\frac{2C}{\mu}.
\tag{28}
\]

The Volterra series therefore converges in this envelope norm for sufficiently large \(\mu\), giving

\[
|\chi(D)|\le C e_\mu(D),
\qquad
|\chi(D)-f_\mu(D)|
\le C\frac{\|\mathcal V_E\|_1}{\mu}e_\mu(D).
\tag{29}
\]

This first bound alone would give only an \(O(1/\mu)\) relative overlap error. The leading correction, however, is a common normalization that cancels from the spectral kernel.

To see the cancellation explicitly, define

\[
\mathcal A_\mu(D)=\int_D^\infty
g_\mu(S)\mathcal V_E(S)\chi(S)dS,
\qquad
\mathcal B_\mu(D)=\int_D^\infty
f_\mu(S)\mathcal V_E(S)\chi(S)dS.
\]

Equation (27) becomes

\[
\chi=f_\mu(1+\mathcal A_\mu)-g_\mu\mathcal B_\mu.
\]

The bounds above imply

\[
|\mathcal A_\mu(0)|\le
C\frac{\|\mathcal V_E\|_1}{\mu},
\qquad
|\mathcal B_\mu(0)|\le
C\frac{\|\mathcal V_E\|_\infty}{\mu^2}.
\tag{30}
\]

The small-\(D\) solution \(g_\mu\) has only the \(D^{1/2+i\eta}\) Frobenius power. The coefficient of the incoming power \(D^{1/2-i\eta}\) in \(\chi\) is therefore exactly that of \(f_\mu\), multiplied by

\[
Z_\mu=1+\mathcal A_\mu(0).
\]

For large \(\mu\), \(|Z_\mu|\ge1/2\). Define \(\widehat\chi=\chi/Z_\mu\); it has exactly the reference incoming horizon coefficient. The exact difference is

\[
\widehat\chi(D)-f_\mu(D)
=-\frac1{Z_\mu}\left[
f_\mu(D)\int_0^Dg_\mu\mathcal V_E\chi\,dS
+g_\mu(D)\int_D^\infty f_\mu\mathcal V_E\chi\,dS
\right].
\tag{31}
\]

Put \(z=\mu D\) and \(v_\infty=\|\mathcal V_E\|_\infty\). The two integrals in (31), after division by the corresponding envelope, are bounded by

\[
C\frac{v_\infty}{\mu^2}
\left[z-\log(1+z)
+e^{2z}\int_z^\infty\frac{t}{1+t}e^{-2t}dt\right].
\]

Consequently,

\[
\boxed{
|\widehat\chi(D)-f_\mu(D)|
\le C\frac{v_\infty}{\mu^2}
(1+\mu D)e_\mu(D).}
\tag{32}
\]

This estimate is uniform through the horizon layer and through every zero of the reference function. In \(D=O(1/\mu)\) it is an \(O(\mu^{-2})\) relative envelope estimate. At a fixed exterior \(D\), the extra factor \(1+\mu D\) leaves only \(O(\mu^{-1})\), consistently with (16).

Now take the actual unit-flux ingoing classical current on the same geometry. On a fixed small horizon neighborhood it has the regular Frobenius form

\[
\psi_J(D)=\frac{e^{i\vartheta_E}}{\sqrt E}
(\kappa D)^{-i\eta}b_E(D^2),
\qquad b_E(0)=1,
\tag{33}
\]

with uniformly smooth coefficients on the stated energy compact. Let the optical mixing be

\[
W_{MJ}=-F\,v(E)q\,a(D^2),
\qquad a(0)=1,
\tag{34}
\]

where the profile is fixed, smooth, and compactly supported in that neighborhood. The coupling is unrestricted in this single-channel statement; a tower estimate must separately control its level dependence.

The exact measure and field conversion are

\[
dx=\frac{dD}{\sqrt F},\qquad
\psi_M=F^{-1/4}\chi.
\]

After the normalization by \(Z_\mu\), the spectral quadratic form is

\[
\mathcal P_M^{(2)}
=\frac{\sinh\pi\eta}{\pi}
\left|
v q\int dD\,F^{1/4}
\widehat\chi(D)^* a(D^2)\psi_J(D)
\right|^2.
\tag{35}
\]

This normalization follows directly from (7): the incoming coefficient of \(F^{-1/4}\widehat\chi\) has modulus \(|\Gamma(i\eta)|/(2\sqrt\kappa)\). The conjugation in (35) changes only a constant phase when the boundary-normalizable solution is chosen real.

Since \(F^{1/4}=\sqrt{\kappa D}[1+O(D^2/L^2)]\), the leading integral in (35) is

\[
\mathcal I_0=
\frac{vq\sqrt\kappa}{\sqrt E}
e^{i\vartheta_E}\kappa^{-i\eta}
\mu^{-2+i\eta}2^{-i\eta}\Gamma(1-i\eta).
\tag{36}
\]

All remaining metric, source, and light-wave factors differ from their horizon values by \(O(D^2)\). The normalized envelope error (32) gives

\[
\int_0^\infty D^{1/2}
|\widehat\chi-f_\mu|\,dD
\le C\frac{v_\infty}{\mu^4}.
\]

The \(O(D^2)\) factors give the same \(\mu^{-4}\) absolute order, because their Mellin weight is \(D^3|K_{i\eta}(\mu D)|\). The compact-profile tail is exponentially small. Thus

\[
|\mathcal I_M-\mathcal I_0|
\le C|vq|\sqrt{\kappa/E}\,\mu^{-4},
\tag{37}
\]

where the dimensional constant contains the fixed geometric and profile scales. The leading gamma factor is bounded away from zero on the chosen positive energy compact. Using
\(|\Gamma(1-i\eta)|^2=\pi\eta/\sinh\pi\eta\)
in (35) proves

\[
\boxed{
\mathcal P_M^{(2)}
=\frac{|v(E)q|^2}{\mu^4}
\left[1+O((\mu L)^{-2})\right]
=\frac{|v(E)q|^2}{M^4}
\left[1+O((ML)^{-2})\right].}
\tag{38}
\]

The constants may depend on the fixed profile in units of \(L\). For a fixed finite-order source zero \(a(D^2)=a_kD^{2k}+O(D^{2k+2})\), the same weighted estimate transfers the corresponding \(M^{-4-4k}\) Mellin coefficient with relative \(O((ML)^{-2})\) error.

Equation (38) closes the local-to-global comparison for this scalar diagonal operator, smooth optical mass mixing, and unit-flux classical current at fixed positive energy. It neither makes the estimate uniform when energy or spin grows with mass nor identifies the full GS/current vertex. The mass-weighted tower condition in the horizon-source note is now applicable to this exact-geometry model once its couplings and error constants are controlled across the chosen channel family.

## A logarithmic real-energy window

An elementary estimate extends (38) to a restricted logarithmic window. It does not give the unrestricted large-order Bessel estimate that would be needed for every logarithmic cutoff in the analytic-continuation argument.

Let \(s=\mu L\), fix \(\eta_0>0\), and choose

\[
\boxed{\eta_0\le\eta=E/\kappa\le A\log s,
\qquad 0<A<2/\pi.}
\tag{39}
\]

Define the explicit order factor

\[
\gamma(\eta)=\frac1{|\Gamma(1+i\eta)|}
=\sqrt{\frac{\sinh\pi\eta}{\pi\eta}}.
\]

The [real-line integral for \(K\)](https://dlmf.nist.gov/10.32#E9) gives

\[
K_{i\eta}(z)=\int_0^\infty e^{-z\cosh t}\cos(\eta t)dt,
\qquad
|K_{i\eta}(z)|\le\frac{e^{-z}}\eta.
\]

The second estimate follows by integrating the cosine once by parts. Combining it with \(|K_{i\eta}|\le K_0\le C z^{-1/2}e^{-z}\) gives

\[
|K_{i\eta}(z)|\le C_{\eta_0}
\frac{e^{-z}}{\sqrt{1+z}}
\quad (z>0,\ \eta\ge\eta_0).
\tag{40}
\]

The [power series for \(I\)](https://dlmf.nist.gov/10.25#E2), together with
\(|(1+i\eta)_k|\ge k!\), gives

\[
|I_{i\eta}(z)|\le\gamma(\eta)I_0(z)
\le C\gamma(\eta)\frac{e^z}{\sqrt{1+z}}.
\tag{41}
\]

These bounds make every order-dependent constant in the preceding Volterra argument explicit. From (15),

\[
L\|\mathcal V_E\|_1+L^2\|\mathcal V_E\|_\infty
\le C(1+\eta^2).
\]

The envelope operator therefore has norm at most

\[
\alpha_s=C\,s^{-1}\gamma(\eta)(1+\eta^2)
=O_A\!\left(s^{-1+\pi A/2}(\log s)^{3/2}\right).
\tag{42}
\]

It tends to zero uniformly in (39), so \(|Z_\mu|\ge1/2\) and the normalized comparison remains valid. Keeping the single factor \(\gamma\) from (41) gives

\[
|\widehat\chi-f_\mu|
\le C\gamma(\eta)\frac{\|\mathcal V_E\|_\infty}{\mu^2}
(1+\mu D)e_\mu(D).
\tag{43}
\]

Division by the Mellin leading coefficient contributes one more factor \(\gamma\), since \(|\Gamma(1-i\eta)|=\gamma^{-1}\).

The actual current input introduces no hidden exponential in \(\eta\). On the fixed near-horizon support, its Jost equation for
\(f_E(x)=\sqrt E\,e^{iEx}\psi_J(x)\)
has kernel \((e^{2iE(x-y)}-1)/(2iE)\). For real \(E\ge\kappa\eta_0\), its modulus is at most \(1/E\), and
\(\int_{-\infty}^{x(D)}|V_J(y)|dy=O(D^2)\).
The resulting uniform amplitude bound and the geometric relation
\(x=\kappa^{-1}\log(\kappa D)+\mathrm{constant}+O(D^2)\)
give

\[
|b_E(D^2)-1|\le C(1+\eta)D^2/L^2.
\]

The source and metric error in the Mellin overlap is consequently bounded relatively by \(Cs^{-2}\gamma(\eta)(1+\eta)\). The normalized heavy error is bounded by the larger quantity \(Cs^{-2}\gamma(\eta)^2(1+\eta^2)\). Hence

\[
\boxed{
\mathcal P_M^{(2)}
=\frac{|v(E)q|^2}{M^4}
\left[1+O_A\!\left(s^{-2+\pi A}\log s\right)\right],
\qquad \eta_0\le E/\kappa\le A\log s,
\quad A<2/\pi.}
\tag{44}
\]

In particular, for sufficiently large mass there is a uniform polynomial bound
\(\mathcal P_M^{(2)}\le C|v(E)q|^2/M^4\)
throughout this window. The estimate permits the explicit polynomial frequency dependence of \(v(E)\); it does not assume that the vertex is bounded over a string tower.

The restriction \(A<2/\pi\) is a sufficient restriction imposed by these elementary envelopes, not an optimal physical threshold. At \(A=2/\pi\), (42) no longer tends to zero. No assertion for arbitrary fixed \(A\), for a complex-frequency contour, or for growing spin follows from this proof.

The conversion to a heavy-field expansion parameter is important. Since \(\nu=\beta E=2\pi\eta\) and \(\mu L\asymp h^{-1/2}\), (39) gives only

\[
\boxed{\nu\le K\log(1/h)+O(1),\qquad K<2.}
\tag{45}
\]

This does not close the full EFT/continuation interchange. For example, if a strip-tail estimate supplies \(e^{-\delta\nu}\), forcing an error \(O(h^p)\) from that tail generally requires a cutoff coefficient \(K>p/\delta\), before accounting for any additional mass weights. Such coefficients need not lie below two and become arbitrarily large as a compact set approaches the strip boundary. Moreover, the real-axis flux identity used here is not an estimate on the complex frequency line required by a contour argument. Equation (44) is therefore a proved narrower real-energy mass-weighted bound; extending it to the transfer requirements remains additional work.
