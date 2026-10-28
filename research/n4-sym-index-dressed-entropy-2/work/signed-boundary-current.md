# Signed boundary current

Date: 2026-10-28. Eleventh exploration batch, baseline `036ef08`. **The two remaining marker segments have a completed signed kernel and a zero-pressure original-gauge contribution. Their complementary physical pressure remains unestimated.** A separate joint marker/field annulus has an evaluated positive quadratic rate, but its leading term is the zero-return term removed from the required higher-return functional.

The new completed-kernel estimate is uniform under every bounded, marker-independent original-gauge mask. It supplies an exact bridge between those masked marker currents and the corresponding physical gauge integrals, with a quantified subquadratic error. This does not provide a bridge to an arbitrary Gaussian-field or Fredholm-angle mask.

The full unit [entry](../ENTRY.md), both input files, and the [tenth continuation](../output/tenth-continuation.md) were read. The [boundary companion](../tmp/signed-marker-boundary.md) contains the coherent marker derivation and physical-profile cancellation. The [field companion](../tmp/signed-marker-field.md) contains the original-field estimate and evaluated joint annulus. The Markdown style skill is in use. No report edit, commit, numerical scan, or independent review was performed; the new derivations await separately commissioned review.

## Exact observable and current

Retain the original physical family
\[
x=ir_N,\qquad u=v=it,\qquad
p=te^{-i\pi/4},\qquad q=r_Np,
\qquad t\in\{1/4,2/9\},
\]
\[
\delta=\delta_N=\frac1{\log(N+e)},\qquad r_N=e^{-\delta},
\qquad \Omega_*=[0,11/10]+i[-1/20,1/2].
\tag{1}
\]
Write the complete letter as
\[
f_m=x^m+g_m,\qquad g_m=(1-x^m)h_m,
\qquad
h_m^{(\lambda)}=
\begin{cases}
h_m,&m\text{ even},\\
\lambda h_m,&m\text{ odd}.
\end{cases}
\tag{2}
\]
The marker changes only the odd regular pair source. The full original singlet subtraction is unmarked. With
\[
G=\sum_{m\ge1}\frac{g_m}{m},\qquad
D_N(x)=\prod_{j=2}^N(1-x^j),\qquad
Z_\lambda=\prod_{m\ge1}(1-h_m^{(\lambda)})^{-1},
\]
the exact normalized observable is
\[
H_N(\lambda)=\frac{e^GD_N(x)}{Z_\lambda}I_N^{(\lambda)}
=\frac{(x;x)_N}{Z_\lambda}
\int_{U(N)}\exp\left[\sum_{m\ge1}
\frac{f_m^{(\lambda)}}m|P_m|^2\right]dU,
\quad P_m=\operatorname{Tr}U^m.
\tag{3}
\]
Its canonical periodic-Schur representation is the original one from [canonical-return-growth.md](canonical-return-growth.md): the fieldwise Fredholm tail is formed first, its single canonical charge coefficient is then extracted, and only then are the Gaussian fields integrated. The inherited complete finite-return deletion is
\[
H_N(\lambda)=1+\mathscr R_{N,J}^{(\lambda)}
+O\left(\delta^{-1}e^{-N\delta/4}\right),\qquad
J=\left\lfloor\frac{N\delta}{40}\right\rfloor,
\tag{4}
\]
uniformly on \(\Omega_*\). No infinite sum of averaged returns is substituted for this ordered functional.

Let \(g_1^0=A_t+iB_t\) be the root-limit source, with
\[
A_{1/4}=\frac{186-16\sqrt2}{321-136\sqrt2},\qquad
B_{1/4}=\frac{40+72\sqrt2}{321-136\sqrt2},
\]
\[
A_{2/9}=\frac{4100-288\sqrt2}{7873-3060\sqrt2},\qquad
B_{2/9}=\frac{1116+1764\sqrt2}{7873-3060\sqrt2}.
\tag{5}
\]
Both real constants are greater than one. Put
\[
L=\frac{11}{10},\quad d=\frac1{20},\quad
\alpha_t=\frac{1-dB_t}{A_t},\quad
\beta_t=\frac{LA_t-1}{B_t},
\]
\[
\lambda_- =\alpha_t-id,\qquad
\lambda_c=L-id,\qquad
\lambda_+=L+i\beta_t.
\tag{6}
\]
The remaining oriented path \(\Gamma\) goes from \(\lambda_-\) to \(\lambda_c\) along the bottom boundary and then to \(\lambda_+\) up the right boundary. Its actual higher-return current is
\[
\mathcal J_N^{\mathrm{rem}}
=\frac1{2\pi i}\int_\Gamma
\frac{\mathscr R_{N,J}^{(\lambda)}}{\lambda-1}\,d\lambda.
\tag{7}
\]
The inherited boundary theorem proves
\[
N^{-2}\log(1+|I_N^{(1)}|)
-N^{-2}\log(1+|\mathcal J_N^{\mathrm{rem}}|)\longrightarrow0.
\tag{8}
\]
These are fixed-slice added-one pressures. They are not the original four-charge coefficient-window rates.

## Completion before the gauge modulus

Use the original, unmarked odd source to define
\[
Q_N(U)=\sum_{m\text{ odd}}\frac{g_m}{m}|P_m|^2,
\qquad
E_{0,N}(U)=\sum_{m\ge1}\frac{x^m}{m}|P_m|^2
+\sum_{m\text{ even}}\frac{g_m}{m}|P_m|^2,
\]
\[
P_N(\lambda)=\prod_{m\text{ odd}}(1-\lambda h_m),\qquad
C_N=(x;x)_N\prod_{m\text{ even}}(1-h_m).
\tag{9}
\]
Thus \(H_N(\lambda)=C_N\int e^{E_{0,N}}P_N(\lambda)e^{\lambda Q_N}dU\). Define the completed two-segment kernel
\[
\mathcal K_N(Q)=\frac1{2\pi i}\int_\Gamma
\frac{P_N(\lambda)e^{\lambda Q}}{\lambda-1}\,d\lambda.
\tag{10}
\]
At each fixed rank, the complete source is summable and the gauge contour is compact. Therefore the actual fixed-rank interchange gives
\[
\mathcal J_N^H:=\frac1{2\pi i}\int_\Gamma
\frac{H_N(\lambda)}{\lambda-1}\,d\lambda
=C_N\int e^{E_{0,N}(U)}\mathcal K_N(Q_N(U))dU.
\tag{11}
\]

Let \(D\) be the oriented straight chord from \(\lambda_-\) to \(\lambda_+\). Its line is \(\operatorname{Re}(\lambda g_1^0)=1\). The positively oriented polygon \(\Gamma-D\) contains the pole at one exactly once, so the full signed kernel is
\[
\boxed{
\mathcal K_N(Q)=P_N(1)e^Q+
\frac1{2\pi i}\int_D
\frac{P_N(\lambda)e^{\lambda Q}}{\lambda-1}\,d\lambda.}
\tag{12}
\]
The physical residue is retained. Moving the path to the chord without this term would remove the unknown observable itself.

The complete source budget gives \(\sup_{\Omega_*}|P_N|\le e^{11/6}\), while
\[
\operatorname{dist}(1,D)\ge\eta_t
:=\frac{A_t-1}{|g_1^0|}>0.
\]
Since the real part of \(\lambda Q\) is affine along \(D\),
\[
|\mathcal K_N(Q)-P_N(1)e^Q|
\le\frac{e^{11/6}|D|}{2\pi\eta_t}
e^{\max\{\operatorname{Re}(\lambda_-Q),
\operatorname{Re}(\lambda_+Q)\}}.
\tag{13}
\]
This is a bound for the completed signed remainder. It is not an endpoint bound for either separate segment of \(\Gamma\).

## Uniform transfer for an original-gauge mask

The completion has a useful consequence beyond one particular gauge region. Let \(\sigma_N(U)\) be any measurable, marker-independent multiplier with \(|\sigma_N|\le1\), and set
\[
\mathcal J_N^\sigma
=C_N\int\sigma_N e^{E_{0,N}}\mathcal K_N(Q_N)dU,
\]
\[
I_N^\sigma
=e^{-\sum_m f_m/m}
\int\sigma_N e^{E_{0,N}+Q_N}dU.
\tag{14}
\]
These definitions use the original physical gauge integrand and the original singlet. At the physical marker, put
\[
M_N=\frac{e^GD_N(x)}{Z_1}.
\tag{15}
\]
Then (12) gives an exact difference between \(\mathcal J_N^\sigma\) and \(M_NI_N^\sigma\).

Both complete endpoint actions in (13) have critical first-mode comparison activity at the boundary root. The finite regulator obeys
\[
\operatorname{Re}(\lambda_\pm g_1(r_N))
\le1+\frac{121}{36}\delta,
\tag{16}
\]
using \(|\lambda_\pm|<5/4\) and
\(|g_1(r)-g_1^0|\le(121/45)(1-r)\). All higher modes remain in the positive Haar comparison product
\[
\prod_{m\ge2}
\left(1-[\operatorname{Re}f_m^{(\lambda_\pm)}]_+\right)^{-1}
\le e^3(r_N^4;r_N^4)_\infty^{-1}.
\tag{17}
\]
Clip the first comparison activity at \(1-N^{-2}\), use \(|P_1|\le N\), and then apply the positive power-sum norm inequality. The first factor costs at most
\(N^2\exp[(121/36)\delta N^2+1]\); the complete resonant product costs at most \(\exp[\pi^2/(24\delta)]\). Together with \(|C_N|\le\exp[\delta^{-1}+8/15]\), (13) proves the mask-uniform estimate
\[
\boxed{
\sup_{|\sigma_N|\le1}
|\mathcal J_N^\sigma-M_NI_N^\sigma|
\le K_tN^2
\exp\left[
\frac{121}{36}\delta N^2
+\left(1+\frac{\pi^2}{24}\right)\delta^{-1}\right].}
\tag{18}
\]
The supremum is over marker-independent measurable multipliers. The bound is uniform because the modulus of the mask was discarded only after the exact signed completion. The same endpoint domination controls every point of the chord; no new scalar contour or pole is introduced.

The normalizing factor satisfies \(|\log|M_N||=O(\delta^{-1})\). Consequently (18) gives
\[
\boxed{
N^{-2}\log(1+|\mathcal J_N^\sigma|)
-N^{-2}\log(1+|I_N^\sigma|)\longrightarrow0,}
\tag{19}
\]
uniformly over these masks. Thus upper and lower added-one pressures transfer for any specified original-gauge partition. This is not a relative asymptotic when either masked amplitude is subquadratic, and it does not imply convergence of either pressure separately.

## A controlled complementary wedge

Write \(Q=X+iY\). The physical residue can dominate both endpoint exponentials only in
\[
\mathcal W_t=
\left\{X>0:\quad
\frac{L-1}{\beta_t}X<Y<\frac{1-\alpha_t}{d}X\right\}.
\tag{20}
\]
Indeed, these are precisely the two strict inequalities
\(\operatorname{Re}[(\lambda_\pm-1)Q]<0\). Their common solution has \(X>0\), because \(A_t>1\). Define the marker-independent original-gauge regions
\[
\mathcal S_N=\{U:Q_N(U)\notin\mathcal W_t\},\qquad
\mathcal W_N=\{U:Q_N(U)\in\mathcal W_t\}.
\tag{21}
\]
On \(\mathcal S_N\), the residue and the chord term in (12) are both bounded by the sum of the two endpoint exponentials. The same complete comparison used in (18) proves
\[
|\mathcal J_N^{\mathcal S}|
\le K_tN^2
\exp\left[
\frac{121}{36}\delta N^2
+\left(1+\frac{\pi^2}{24}\right)\delta^{-1}\right],
\tag{22}
\]
and
\[
\boxed{
N^{-2}\log(1+|\mathcal J_N^{\mathcal S}|)\longrightarrow0,
\qquad
N^{-2}\log(1+|I_N^{\mathcal S}|)\longrightarrow0.}
\tag{23}
\]
The original gauge mask is center invariant and retains every odd mode. It may be further intersected with any other marker-independent original-gauge mask, since the proof is uniform before such a mask is discarded.

Equation (4) gives \(\mathcal J_N^{\mathrm{rem}}-\mathcal J_N^H=O_t(1)\). This comparison is made before any gauge mask is inserted. Therefore the actual complete physical pressure is carried by
\[
\boxed{
\mathcal J_N^{\mathcal W}
=C_N\int_{\mathcal W_N}e^{E_{0,N}(U)}
\mathcal K_N(Q_N(U))dU,}
\tag{24}
\]
with
\[
N^{-2}\log(1+|I_N^{(1)}|)
-N^{-2}\log(1+|\mathcal J_N^{\mathcal W}|)\longrightarrow0.
\tag{25}
\]
Inside this wedge the physical residue remains essential. Neither (18) nor (23) estimates its full signed integral.

## Evaluated marker cancellation on a physical profile

The two original segments can cancel by a strictly positive quadratic exponent. This statement is established on an explicit smooth positive gauge-density profile, not by a schematic contour deformation.

Write the actual fifth root-limit coefficient as
\(g_5^0=c_t-is_t\), where \(c_t>0\) and
\[
\frac34t^5<s_t<2t^5.
\tag{26}
\]
The boundary companion gives the exact rational functions of \(t^5\) and \(\sqrt2\). Put
\[
\varepsilon_t^2=\frac{s_t}{72B_t},\qquad
d\rho_t(\theta)=
\frac{1+2\varepsilon_t\cos\theta+\tfrac12\cos5\theta}{2\pi}
\,d\theta.
\tag{27}
\]
This density is strictly positive; its only nonzero positive Fourier moments are \(\rho_1=\varepsilon_t\), \(\rho_5=1/4\). There are determinant-one empirical spectra through all sufficiently large ranks with this limiting measure, and complete source summability gives
\[
\frac{Q_N(U_N)}{N^2}\longrightarrow q_t
=g_1^0\varepsilon_t^2+\frac{g_5^0}{80},
\qquad
\operatorname{Im}q_t=\frac{s_t}{720}>0.
\tag{28}
\]
Their phase lies strictly below the wedge (20), and
\[
\operatorname{Re}(\lambda_-q_t)
<\operatorname{Re}q_t
<\operatorname{Re}(\lambda_+q_t)
<\operatorname{Re}(\lambda_cq_t).
\tag{29}
\]
Writing \(\mathcal K_{N,\mathrm B}\), \(\mathcal K_{N,\mathrm R}\) for the separate segment kernels, endpoint integration gives
\[
\mathcal K_{N,\mathrm B}(Q_N)
\sim\frac{P_N(\lambda_c)e^{\lambda_cQ_N}}
{2\pi iQ_N(\lambda_c-1)},\qquad
\mathcal K_{N,\mathrm R}(Q_N)
\sim-\frac{P_N(\lambda_c)e^{\lambda_cQ_N}}
{2\pi iQ_N(\lambda_c-1)}.
\tag{30}
\]
The completed kernel has its leading endpoint at \(\lambda_+\). Thus the exact cancellation rate is
\[
\boxed{
\lim_NN^{-2}\log\left|
1+\frac{\mathcal K_{N,\mathrm R}(Q_N)}
{\mathcal K_{N,\mathrm B}(Q_N)}\right|
=-\Delta_t,\qquad
\Delta_t=\frac{(\beta_t+d)s_t}{720}
>\frac{t^5}{19200}.}
\tag{31}
\]
The example has a nonzero macroscopic first trace and a positive first-mode real-energy term. Its complete real gauge energy is negative because of the fifth mode. Hence (31) is an evaluated signed cancellation of the actual marker kernels on legal gauge spectra; it does not remove a positive full-energy saddle or lower-bound a signed Haar integral.

## Original field and joint annulus

The field companion keeps the scalar pair kernel exact. The original Gaussian variables are
\[
a_m=\sqrt{m g_m^{(\lambda)}}Z_m,\qquad
b_m=\sqrt{m g_m^{(\lambda)}}\overline{Z_m},
\]
\[
d\nu_\lambda
=\prod_m(1-h_m^{(\lambda)})
e^{\sum_mh_m^{(\lambda)}|Z_m|^2}\,d\gamma,
\tag{32}
\]
with the same square root in each pair. Their canonical conjugating function is
\[
\mathcal F(z)=\exp\left[
\sum_{m\ge1}\frac{(-1)^{m-1}(a_mz^m-b_mz^{-m})}
{m(1-x^m)}\right].
\tag{33}
\]
On the original reciprocal scalar contours \(|z|=e^{\delta/4}\), \(|w|=e^{-\delta/4}\), the complete source obeys
\[
\sup_{z,w}\log|\mathcal F(z)/\mathcal F(w)|
\le13T(Z),\qquad
T(Z)=\sum_{m\ge1}(3/5)^m|Z_m|.
\tag{34}
\]
For every fourth-multiple mode, the coefficient in (33) is real, so its contribution uses a \(\sinh(m\delta/4)\) difference. The identity
\[
\frac{2\sinh(y/4)}{\sqrt{1-e^{-y}}}
=e^{y/4}\sqrt{\tanh(y/4)}\le e^{y/4}
\]
keeps the resonant scalar factor inside (34), without an inverse-power loss in \(\delta\).

Consequently the actual complete higher-return contribution from
\(T(Z)\le N\delta/104\), including canonical extraction before averaging, is at most
\[
C\delta^{-1/2}\exp[-(N\delta)^2/160].
\tag{35}
\]
This is a valid original-field decomposition. The independent cylindric route now gives a stronger deletion of the full sublinear first-field cylinder with all higher fields unrestricted; its scope is discussed below.

There is also a finite admissible bend of the first Gaussian product contour. Phase average \(a_1=\sqrt w e^{i\varphi}\), \(b_1=\sqrt w e^{-i\varphi}\) first; the conditional scalar gauge integral is then entire in \(w\). The original ray can therefore be replaced on a finite initial portion by
\[
0\longrightarrow(1-x)^2\frac{N^2}{4096}
\longrightarrow(1-x)^2\frac{N^2}{1024}
\longrightarrow4g_1^{(\lambda)}N^2,
\tag{36}
\]
followed by the original ray. No gauge variable moves and no scalar pair contact is crossed. Every joining segment is retained.

On the middle segment write
\[
w=(1-x)^2y,\qquad
\frac{N^2}{4096}\le y\le\frac{N^2}{1024},\qquad
S(Z):=\sum_{m\ge2}(3/5)^m|Z_m|\le\frac{N\delta}{256}.
\tag{37}
\]
All higher modes are present on this explicitly stated field region; its complement stays in the exact integral. The first source in (33) is purely imaginary on the unit circle. Its contour oscillation and the full higher-source contribution together are less than \(N\delta/8\). The canonical gap therefore differs from one by
\(O(\delta^{-1/2}e^{-N\delta/4})\), uniformly on this region.

Put
\[
\mathsf C_N=\frac{(x;x)_N}{(x;x)_\infty},\qquad
b_N(\lambda)=\frac{(1-x)(1-\lambda h_1)}{\lambda h_1},
\qquad \phi_N(\lambda)=-b_N(\lambda).
\tag{38}
\]
The exact source-normalized first radial measure on (37) is
\(b_Ne^{-b_Ny}dy\,d\varphi/(2\pi)\). The higher tilted Gaussian mass of the region in (37) is
\(1+O(e^{-(N\delta)^2/589824})\). The full signed contribution \(\mathcal A_N(\lambda)\) of this joint field region is therefore
\[
\mathcal A_N(\lambda)=\mathsf C_N
\left[e^{-b_NN^2/4096}-e^{-b_NN^2/1024}\right]
[1+O(\epsilon_N)],
\]
\[
\epsilon_N=\delta^{-1/2}e^{-N\delta/4}
+e^{-(N\delta)^2/589824}.
\tag{39}
\]
The error is relative and uniform on a neighborhood of \(\Gamma\). In particular \(\operatorname{Re}b_N<-6/5\) there eventually; the outer endpoint dominates.

The marker integral itself is also evaluated. Define
\[
u_t=\frac{B_t-d(A_t^2+B_t^2)}{A_t},\qquad
\mathcal J_N^{\mathrm{ann}}
=\frac1{2\pi i}\int_\Gamma
\frac{\mathcal A_N(\lambda)}{\lambda-1}\,d\lambda.
\]
The real part of \(\phi_N\) decreases strictly on the bottom segment and increases strictly on the right; the first endpoint exceeds the last by a fixed positive margin. The corner terms cancel when the two segments are completed. Endpoint integration gives
\[
\boxed{
\mathcal J_N^{\mathrm{ann}}
=\frac{\mathsf C_N
e^{N^2\phi_N(\lambda_-)/1024}}
{2\pi i(N^2/1024)(\lambda_--1)\phi_N'(\lambda_-)}
\left[1+O(N^{-2}+\epsilon_N)\right],}
\tag{40}
\]
where \(\phi_N'=(1-x)/(h_1\lambda^2)\). Thus, through every sufficiently large integer rank,
\[
\boxed{
\lim_NN^{-2}\log|\mathcal J_N^{\mathrm{ann}}|
=\frac1{1024}\left(1+\frac{2u_t}{1+u_t^2}\right)
\in\left(\frac{49}{25600},\frac1{512}\right).}
\tag{41}
\]
This is a signed amplitude of a specified joint contour piece with its full conditional scalar kernel and every regular source mode retained.

Its leading term is nevertheless the zero-return term. Replacing the complete gap by its actual higher-return tail after \(J\) on the same annulus gives only
\[
\left|\frac1{2\pi i}\int_\Gamma
\frac{\mathcal A_N^{\mathrm{ret}}(\lambda)}{\lambda-1}\,d\lambda\right|
\le\frac{C\delta^{-1/2}}{N^2}
\exp\left[
\frac{N^2}{1024}\operatorname{Re}\phi_N(\lambda_-)
-\frac{(N\delta)^2}{160}\right].
\tag{42}
\]
The relative gain \(e^{-(N\delta)^2/160}\) is subquadratic on (1). It does not remove the positive quadratic allowance in (41). The full zero-return Gaussian integral is exactly known, and its radial antiderivative cancels the growing segment in (39) against the joining and outer contour pieces. Thus the evaluated positive annulus is not an amplitude of the required high-return carrier. The analogous full high-return cancellation remains unknown.

## Compatibility with the remaining annulus

The independent [higher-return theorem](higher-return-asymptotic.md), using [higher-return-functional.md](higher-return-functional.md), proves that the same actual higher tail has zero added-one pressure on every original cylinder \(|Z_1|\le L_N=o(N)\), with all \(m\ge2\) fields unrestricted. Its original outer tail \(|Z_1|>5N\) has a strict negative quadratic upper rate. A separately proved near-neutral return-angle family is absolutely integrable before Gaussian averaging, so its restriction may legally be deleted after the field partition. This leaves the bounded original-field annulus
\[
N\sqrt\delta<|Z_1|\le5N
\tag{43}
\]
with nonresonant return contrast and all higher Gaussian fields unrestricted.

That theorem strengthens (35) in the original radial direction. The annulus in (37), however, lies on a finite bent product contour; it is not simply a subregion of (43). Its connecting segments and higher-field exterior cannot be dropped using a bound proved for the original radial cycle.

Likewise, the original-gauge mask in (21) is not a Fredholm-angle mask or a first-Gaussian-field mask. The uniform bridge (18) permits bounded original-gauge selections, but it does not identify them with masks in a different representation. The coarse-mismatch completion from the cylindric route also retains a terminal ordered tail and has a separately stated scope; it is not automatically supported on (43).

The saved signed progress is therefore the uniform completed-kernel transfer (18), the controlled physical gauge contribution (23), the exact physical-profile cancellation (31), and the evaluated joint annulus (40). The remaining original-gauge current (24), or an exact equivalent full bounded-field current, still needs a signed asymptotic. No full slice-pressure cap below the target allowance, transverse-phase theorem, original coefficient-window rate, or conclusion about the universal entropy equality follows from the present results.
