# Charge-residual contour at the scalar regulator

Date: 2026-10-28. Status: complete analytic contour and upper-bound derivation; no evaluated improvement at the dressed benchmark. The unit entry, authoritative input, current report, and signed mode and remainder reductions were read. No numerical optimization or independent review was performed.

## Result

A deformation in the three transverse fugacity angles gives an actual signed coefficient estimate, uniformly at the scalar regulator \(x=e^{-\tau/N^2+i\theta_x}\). Its leading loss is the squared discrepancy between a configuration's transverse charge response and the three charges being extracted. The scalar source, scalar poles, gauge cycle, every regular mode, and the complete SU subtraction are retained.

For \(\beta=(\alpha_2,\alpha_3,\alpha_4)\), \(d(\alpha)=\alpha_2+\alpha_3+\alpha_4\), and \(\ell=-\log t\), the resulting bound is

\[
s_+(\alpha)\le
\max\left\{0,\ \ell d(\alpha)+
\sup_{\theta,\rho}
\left[\mathcal E_t(\theta,\rho)
-\frac\eta2\left|\mathcal R_t(\theta,\rho)-\beta\right|_2^2\right]\right\}.
\tag{1}
\]

Here \(\mathcal E_t\) is the full common-measure energy, including its possibly infinite negative scalar tail. The response \(\mathcal R_t\), the admissible positive step \(\eta\), and an explicit finite-rank estimate are given below. The step is independent of rank. Thus (1) is more than an action calculation on a proposed saddle: it follows from a homologous deformation of the complete coefficient integral and an inequality with a subquadratic prefactor.

A separate construction gives a legal adaptive **gauge** graph at this same regulator. A weighted graph Laplacian forces the displacement difference to be \(O(N^{-2})\) at every translated scalar contact, while allowing finite displacements elsewhere. Its Jacobian costs \(\exp[O(N\log N)]\). This resolves legality for that family, but no pressure estimate on its repaired contact region is established.

Neither result evaluates the benchmark \(\alpha_*=(5,3,3,0)\) below or at \(\pi\sqrt{15}/2\). A zero charge residual at an optimizing measure is an explicit remaining possibility for (1).

## Complete source and derivative bound

Put \(n=N^2\), use \(X=(x,u,v,p)\), and impose \(q=xuv/p\) before every derivative. Write

\[
f_m=x^m+g_m,\qquad
g_m=(1-x^m)
\frac{u^m+v^m-u^mv^m-p^m-q^m+p^mq^m}
{(1-p^m)(1-q^m)},
\tag{2}
\]
\[
S_N(U,X)=\sum_{m\ge1}\frac{f_m(X)}m\chi_m(U),
\qquad \chi_m(U)=|\operatorname{Tr}U^m|^2-1.
\tag{3}
\]

The notation in (3) is used only on the unchanged unitary gauge cycle. Let

\[
D=(u\partial_u,v\partial_v,p\partial_p).
\]

In particular \(D_pq=-q\), while \(D_uq=D_vq=q\). The pure scalar source has zero derivative in all three directions.

For \(0<T<1\), define

\[
b(s)=\frac{2(4s+2s^2)}{(1-s)^2},\qquad
\mathscr D=s\frac{d}{ds},
\]
\[
B_k(T)=3^k\sum_{m\ge1}m^{k-1}
(\mathscr D^k b)(T^m),\qquad k=0,1,2.
\tag{4}
\]

For \(k=0\), the prefactor is one and \(m^{k-1}=m^{-1}\). All these series converge. They are explicit conservative bounds, not optimized constants.

Whenever \(|x|\le1\) and \(|u|,|v|,|p|,|q|\le T\), expansion of the two geometric denominators in (2) gives

\[
|g_m|\le b(T^m),
\]
\[
\sum_{m\ge1}\frac{
|D_{v_1}\cdots D_{v_k}g_m|}{m}
\le B_k(T)\prod_{j=1}^k\|v_j\|_\infty,
\qquad k=1,2.
\tag{5}
\]

Indeed, a monomial of total degree \(r\) in the formal letters \(u,v,p,q\) has transverse logarithmic charge of \(\ell^1\) norm at most \(3r\), because the charge of \(q\) is \((1,1,-1)\). An Adams substitution contributes an additional factor \(m\) for each derivative. The factor \(|1-x^m|\le2\) is retained in \(b\). This proves (5) termwise by an absolutely convergent positive majorant.

Since \(|\chi_m|\le n-1\), (5) bounds the corresponding derivatives of \(S_N/n\), independently of rank, scalar phase, and scalar radius up to one.

## Exact transverse graph

Fix \(\tau>0\), \(0<t<1\), and

\[
r_N=e^{-\tau/n},\qquad
|x|=r_N,\quad |u|=|v|=|p|=t,\quad |q|=r_Nt.
\tag{6}
\]

Fix a compact set of target charges with
\(\|(a_2,a_3,a_4)/n\|_\infty\le A\). Set

\[
T=\sqrt t,\qquad
R=B_1(T)+A,
\qquad
0<\eta\le
\min\left\{\frac{\ell}{6R},\frac1{B_2(T)}\right\}.
\tag{7}
\]

An arbitrary positive bound may replace the first quotient if \(R=0\). For a unitary matrix and the four original physical phases, define the real vector

\[
b_N(U,\theta;a)=
\operatorname{Re}\frac{DS_N(U,X)}n
-\beta_N,
\qquad
\beta_N=\frac{(a_2,a_3,a_4)}n.
\tag{8}
\]

Deform the complete transverse Cauchy torus by

\[
(\theta_u,\theta_v,\theta_p)
\longmapsto
(\theta_u,\theta_v,\theta_p)+is\eta b_N,
\qquad 0\le s\le1,
\tag{9}
\]

with the gauge variable and scalar phase fixed. The source and the target in (8) are evaluated on the original torus, so the vector is fixed during each straight homotopy.

By (5), \(\|b_N\|_\infty\le R\). Thus the logarithmic radius change of each of \(u,v,p\) is at most \(\ell/6\), while that of \(q\) is at most \(\ell/2\). Throughout (9),

\[
|u|,|v|,|p|,|q|\le\sqrt t<1.
\tag{10}
\]

The scalar fugacity and the scalar factors \(1-xz_i/z_j\) are unchanged. All other factors remain in their strict defining chamber, and no pole crosses the integration cycle. The graph is smooth and periodic; its real part is the original transverse angle vector. Holomorphic Stokes, for each fixed unitary matrix, therefore proves equality of the complete Cauchy integral with its pullback under (9). Integrating this identity over SU(N) preserves the original normalized Haar measure exactly.

Let \(h=\eta b_N\). The real part of the logarithm of the integrand, including the coefficient monomial, changes by

\[
\begin{aligned}
&\operatorname{Re}S_N(U,x,ue^{-h_u},ve^{-h_v},pe^{-h_p})
+(a_2,a_3,a_4)\cdot h
-\operatorname{Re}S_N(U,X)\\
&\hspace{12mm}\le
-n\eta|b_N|_2^2
+\frac n2B_2(T)\eta^2\|b_N\|_\infty^2
\le-\frac{n\eta}{2}|b_N|_2^2.
\end{aligned}
\tag{11}
\]

The first-order term is exactly the charge residual, not a bound on an absolute source. Equation (5) bounds the entire Taylor remainder on the actual homotopy.

The derivative of (8) in the three original transverse angles is

\[
D_\theta b_N=-\operatorname{Im}\frac{D^2S_N}{n}.
\]

It is real symmetric. Its operator norm is at most \(B_2(T)\): apply (5) to \(D_v^2\) and use \(\|v\|_\infty\le|v|_2\). Consequently the complete transverse Jacobian satisfies

\[
|\det(I+i\eta D_\theta b_N)|
\le(1+\eta^2B_2(T)^2)^{3/2}
\le2^{3/2}.
\tag{12}
\]

Dependence of the graph on the fixed gauge configuration or scalar phase adds no determinant factor: the deformation is applied to the three-dimensional transverse torus before those remaining integrations. Equivalently, the full Jacobian is block triangular.

Equations (9)–(12) give the finite-rank signed estimate

\[
\boxed{
|c_N(a)|\le
2^{3/2}r_N^{-a_1}t^{-(a_2+a_3+a_4)}
\int_{SU(N)}dU\int_{\mathbb T^4}
\exp\left\{\operatorname{Re}S_N
-\frac{n\eta}{2}|b_N|_2^2\right\}
\frac{d^4\theta}{(2\pi)^4}.}
\tag{13}
\]

There is no omitted mode or asymptotic contour error in (13).

## Continuous radial flow

The same construction also permits a continuous adaptive flow with an exact decrease identity. Let \(h_s\in\mathbb R^3\) solve

\[
\dot h_s=
\operatorname{Re}\frac{DS_N(U,x,ue^{-h_{s,u}},ve^{-h_{s,v}},pe^{-h_{s,p}})}n
-\beta_N,
\qquad h_0=0.
\tag{13a}
\]

For every fixed \(0\le s\le s_*:=\ell/(6R)\), the bound \(|\dot h_s|_\infty\le R\) keeps the flow in (10). Standard finite-dimensional ODE existence applies uniformly on that compact strict transverse domain. The flow is smooth and periodic in the three original transverse phases, so it again defines a homologous Cauchy graph. Along it, the entire real coefficient action obeys the exact identity

\[
\operatorname{Re}S_N(Xe^{-h_s})
+n\beta_N\cdot h_s
=\operatorname{Re}S_N(X)
-n\int_0^s|\dot h_\sigma|_2^2\,d\sigma.
\tag{13b}
\]

Only the three transverse coordinates are scaled in this notation. Put \(B=B_2(T)\). Differentiating (13a) in the three initial phases gives
\(\|D_\theta h_s\|_2\le e^{Bs}-1\), by Grönwall's inequality. Thus the Jacobian is at most \(e^{3Bs}\), independently of rank. Also
\(d\dot h_s/ds=-(\operatorname{Re}D^2S_N/n)\dot h_s\), so

\[
\int_0^s|\dot h_\sigma|_2^2\,d\sigma
\ge\kappa_s|b_N|_2^2,
\qquad
\kappa_s=\frac{1-e^{-2Bs}}{2B}>0.
\tag{13c}
\]

Consequently every later estimate remains valid with \(\eta/2\) replaced by \(\kappa_s\), and its fixed Jacobian allowance replaced by \(e^{3Bs}\). The path integral in (13b) can be retained instead of the simpler lower bound (13c). This version has no Taylor remainder and does not require \(s\le1/B\). A zero initial residual is still a stationary radial flow, so it does not remove the limitation discussed below.

## Full Haar energy and finite-rank prefactor

For \(0<r<1\), let the original physical torus have radii \((r,t,t,t)\), and let \(g_{m,r}\) denote (2) on it. For a probability measure \(\rho\) on the eigenvalue circle write \(z_m=\int e^{im\varphi}\,d\rho\). Define

\[
\mathcal E_{t,r}(\theta,\rho)=
\sum_{m\ge1}\frac{\operatorname{Re}g_{m,r}}m|z_m|^2
-\sum_{m\ge1}\frac{r^m(1-\cos m\theta_x)}m|z_m|^2,
\tag{14}
\]
\[
\mathcal R_{N,t,r}(\theta,\rho)=
\operatorname{Re}\sum_{m\ge1}\frac{Dg_{m,r}}m
\left(|z_m|^2-\frac1n\right).
\tag{15}
\]

Both series in (14) converge at \(r<1\); (15) converges uniformly even at \(r=1\).

The elementary pointwise identity

\[
|1-rz|^2=r|1-z|^2+(1-r)^2\ge r|1-z|^2
\quad(|z|=1)
\]

gives, for the Weyl Vandermonde and \(E_N=N(N-1)/2\),

\[
|\Delta(U)|^2\le
r^{-E_N}\exp\left[-\sum_{m\ge1}\frac{r^m}{m}
\bigl(|\operatorname{Tr}U^m|^2-N\bigr)\right].
\tag{16}
\]

This is the same pointwise smoothing used in the old [complete Haar transfer](../../n4-sym-index-dressed-entropy/work/scalar-haar-physical-coefficient-transfer-63.md). Applying it after (13), rather than before deforming the signed Cauchy integral, retains the new penalty. The scalar singlet factor has modulus \(|1-x|\le2\), and the regular singlet factor costs at most \(e^{B_0(t)}\). Thus

\[
\boxed{
\begin{aligned}
|c_N(a)|\le{}&
\frac{2^{5/2}e^{B_0(t)}}{N!\,r_N^{E_N}(1-r_N)^N}
r_N^{-a_1}t^{-(a_2+a_3+a_4)}\\
&\times\exp\left\{
n\sup_{\theta,\rho}\left[
\mathcal E_{t,r_N}(\theta,\rho)
-\frac\eta2
|\mathcal R_{N,t,r_N}(\theta,\rho)-\beta_N|_2^2
\right]\right\}.
\end{aligned}}
\tag{17}
\]

The ratio-dependent SU integral can be written as the U(N) eigenvalue integral when using (16); the common center variable integrates to one. The full SU subtraction is already included in (15) and in the displayed singlet allowance. Every logarithm outside the large exponential in (17), apart from the transverse Cauchy weight, is \(O_{t,\tau}(N\log(N+1))\) on a fixed quadratic charge window.

## Scalar boundary and original window

At \(|x|=1\), set

\[
\mathcal E_t(\theta,\rho)=
\sum_{m\ge1}\frac{\operatorname{Re}g_m}m|z_m|^2
-\sum_{m\ge1}\frac{1-\cos m\theta_x}m|z_m|^2,
\tag{18}
\]
\[
\mathcal R_t(\theta,\rho)=
\operatorname{Re}\sum_{m\ge1}\frac{Dg_m}m|z_m|^2.
\tag{19}
\]

The second series in (18) is nonnegative before subtraction and is allowed to diverge, giving energy \(-\infty\). This is a definition of the limiting variational energy; no original index integral is evaluated on the scalar pole circle.

The regular source and response converge uniformly as \(r\uparrow1\), by (5) and finite-mode continuity. Also (15) differs from its version without \(-1/n\) by at most \(\sqrt3 B_1(t)/n\). Hold the regular source and response at their boundary values while letting the negative scalar sum in (14) approach (18). The resulting continuous functions decrease on the compact space \(\mathbb T^4\times\operatorname{Prob}(\mathbb T)\). Their suprema decrease to the supremum of (18) minus the continuous residual penalty. A convergent subsequence of maximizers proves this statement, including when the limiting scalar sum diverges.

Therefore, uniformly for \(\beta_N\) tending to \(\beta\), the supremum in (17) tends to

\[
V_{t,\eta}(\beta)=
\sup_{\theta,\rho}\left[
\mathcal E_t(\theta,\rho)
-\frac\eta2|\mathcal R_t(\theta,\rho)-\beta|_2^2
\right].
\tag{20}
\]

The dependence on \(\beta\) is locally Lipschitz, since (19) is uniformly bounded. A fixed charge window has only \(O(N^8)\) lattice points. Applying (17) separately to each original signed coefficient, then taking the prescribed rank and shrinking-window limits, proves (1). The maximum with zero retains the add-one convention. The estimate holds through all integer ranks.

For the dressed benchmark it reads

\[
s_+(5,3,3,0)\le
\inf_{0<t<1}
\max\left\{0,\ -6\log t+V_{t,\eta(t)}(3,3,0)\right\},
\tag{21}
\]

for any steps permitted by (7), chosen uniformly on a small charge neighborhood.

## Finite moment certificate and limitation

The new variational expression has a convergent finite certificate. Define

\[
\epsilon_{0,M}=\sum_{m>M}\frac{b(t^m)}m,
\qquad
\epsilon_{1,M}=3\sqrt3\sum_{m>M}(\mathscr Db)(t^m),
\]

and truncate (18) and (19) after \(M\) modes, obtaining \(\mathcal E_t^{[M]}\) and \(\mathcal R_t^{[M]}\). The positive source tail is at most \(\epsilon_{0,M}\), while
\(|\mathcal R_t-\mathcal R_t^{[M]}|_2\le\epsilon_{1,M}\). Hence

\[
V_{t,\eta}(\beta)\le
\epsilon_{0,M}+
\max_{\substack{\theta\in\mathbb T^4\\
T_M(z)\succeq0,\ z_0=1}}
\left\{\mathcal E_t^{[M]}
-\frac\eta2
\left[|\mathcal R_t^{[M]}-\beta|_2-\epsilon_{1,M}\right]_+^2
\right\}.
\tag{22}
\]

The finite Toeplitz PSD constraint is exactly the first-\(M\)-moment cone of probability measures. The right sides of (22) converge to (20): the residual error vanishes uniformly and compactness handles the decreasing negative scalar tail. They need not themselves be monotone; taking the minimum of the first \(M\) certificates gives a decreasing convergent sequence. No such finite optimization has been evaluated here.

Let \(J(t)=\sup\mathcal E_t\). Always \(V_{t,\eta}(\beta)\le J(t)\). Compactness also gives the exact strictness criterion

\[
V_{t,\eta}(\beta)<J(t)
\quad\Longleftrightarrow\quad
\mathcal R_t(\theta,\rho)\ne\beta
\text{ at every maximizer of }\mathcal E_t.
\tag{23}
\]

The reverse implication uses compactness and upper semicontinuity: a sequence whose penalized energy tends to \(J(t)\) must converge along a subsequence to an unpenalized maximizer with zero residual. Conversely, a matching maximizer makes the penalty exactly zero.

This is a substantive limitation. An interior minimizing chemical potential with a differentiable, symmetric maximizing branch can already have exactly the requested transverse charge response. In that case the new contour does not improve that optimized modulus value. At the scalar boundary it also cannot use an unfulfilled scalar charge equation, because the deformation intentionally leaves \(x\) fixed. Establishing a uniform residual gap or controlling the remaining gauge oscillation is still necessary to improve the benchmark.

## Pole-aware gauge graph

The following separate construction handles the legality problem for gauge-angle deformation at the scalar regulator. It was developed with the scalar-pole specialist assigned to this exploration; it is a construction, not an independent review of the preceding bound.

Let \(\varepsilon=\tau/N^2\), \(x=e^{-\varepsilon+i\theta_x}\), and let \(v(\varphi)\in\mathbb R^N\) be a \(C^1\), permutation-equivariant, common-translation-invariant field satisfying

\[
\sum_i v_i=0,\qquad
\|v\|_\infty\le V,\qquad
2V<\ell,\qquad
\|Dv\|_2\le K_N,
\tag{24}
\]

where \(K_N\) grows at most polynomially. An explicit complete-source choice is a sufficiently small fixed multiple of the regular imaginary force

\[
v_i=-2c\sum_{m\ge1}\operatorname{Im}g_m\,
\operatorname{Im}\bigl(e^{im\varphi_i}\overline{z_m}\bigr),
\qquad z_m=N^{-1}\sum_j e^{im\varphi_j}.
\tag{24a}
\]

The bounds on \(g_m\) make this field and its derivative bounded independently of rank, and choosing \(c>0\) small enough gives (24). This choice does not assert that the full scalar-plus-Haar action decreases.

Choose a nonnegative even periodic bump \(\psi_N\) that is one at circle distance at most \(\delta_N\), zero beyond \(2\delta_N\), and satisfies \(|\psi_N'|\le C_b/\delta_N\). Put

\[
W_N=\frac{N(1+V)^2}{\varepsilon^2},
\quad
w_{ij}=W_N\left[
\psi_N(\varphi_i-\varphi_j-\theta_x)
+\psi_N(\varphi_i-\varphi_j+\theta_x)\right],
\]
\[
h=(I+L_w)^{-1}v,
\qquad
\zeta_i(s)=\varphi_i+is h_i.
\tag{25}
\]

Here \(L_w\) is the nonnegative weighted graph Laplacian. Its maximum principle and constant eigenvector imply

\[
\|h\|_\infty\le V,\qquad \sum_i h_i=0.
\]

Its energy identity gives

\[
\sum_{i<j}w_{ij}(h_i-h_j)^2
=h\cdot v-\|h\|_2^2
\le\frac{\|v\|_2^2}{4}
\le\frac{NV^2}{4}.
\tag{26}
\]

On either inner scalar-contact collar,

\[
|h_i-h_j|\le\frac{\varepsilon V}{2(1+V)}<\frac\varepsilon2.
\tag{27}
\]

The scalar factor satisfies

\[
xe^{i(\zeta_i(s)-\zeta_j(s))}
=e^{-\varepsilon-s(h_i-h_j)}
e^{i(\theta_x+\varphi_i-\varphi_j)}.
\]

A scalar pole therefore requires simultaneously
\(\varphi_i-\varphi_j=-\theta_x\pmod{2\pi}\) and
\(h_i-h_j=-\varepsilon/s\), which (27) excludes. The regular source is holomorphic because \(te^{2V}<1\). The sum-zero condition preserves SU exactly. Thus (25) deforms the whole original gauge cycle without any residue term.

For \(\varepsilon\le1\), each scalar denominator on an inner collar is bounded below by \(\tfrac14\sqrt{\varepsilon^2+d^2}\), where \(d\) is its angular distance from that contact. Outside the inner collar it is at least \(\sin\delta_N\), uniformly over the radial displacement. Hence its global lower bound is

\[
\min\{\varepsilon/4,\sin\delta_N\}>0.
\tag{28}
\]

Let \(B\) be an oriented complete-graph incidence matrix, so \(\|B\|_2^2=N\). Differentiating (25) gives

\[
Dh=(I+L_w)^{-1}\left[
Dv-B^{\mathsf T}
\operatorname{diag}\bigl(w'_{ij}(h_i-h_j)\bigr)B
\right],
\]
\[
\|Dh\|_2\le K_N+\frac{4C_bVN W_N}{\delta_N}.
\tag{29}
\]

If \(\delta_N=N^{-k}\) for fixed \(k>0\), every factor on the right grows polynomially. Consequently

\[
|\det_{\mathbf1^\perp}(I+iDh)|
\le(1+\|Dh\|_2)^{N-1}
=\exp[O(N\log N)].
\tag{30}
\]

The real part of the graph remains the identity. A lower bound on its complex volume Jacobian is not needed for the whole-cycle equality or an upper estimate.

There is an optional scalar remainder estimate. Choose \(\delta_N=\varepsilon\) and add

\[
\frac1N\left[
k_\varepsilon(\varphi_i-\varphi_j-\theta_x)
+k_\varepsilon(\varphi_i-\varphi_j+\theta_x)\right],
\qquad
k_\varepsilon(a)=\frac1{\varepsilon^2+4\sin^2(a/2)},
\tag{31}
\]

to the weights. The preceding legality and polynomial derivative bounds persist. If \(F_{\rm sc}(s)\) is the logarithmic modulus of the entire scalar pair denominator inverse, then

\[
|F_{\rm sc}''(s)|\le N^2V^2,
\qquad
F_{\rm sc}(s)\le F_{\rm sc}(0)+sF_{\rm sc}'(0)
+\frac12s^2N^2V^2.
\tag{32}
\]

For each ordered factor the second derivative is at most
\(4(h_i-h_j)^2k_\varepsilon(\varphi_i-\varphi_j\pm\theta_x)\); (26) with (31) sums this bound. This controls the scalar part only. The Haar deformation cost and the sign of the complete first variation are not bounded by (32).

In particular, shrinking the repair collars does not justify deleting their contribution. They can carry an exponential amount of the deformed integral, despite their small angular width and the subquadratic Jacobian allowance. A pressure computed from the unmodified graph away from those collars would not yet bound the completed cycle.

## Fixed-graph restriction and continuation

The regulator makes an unadapted graph genuinely restrictive. For a fixed product graph \(h_i=H(\varphi_i)\), subtracting its mean to preserve SU if needed, scalar-contact legality at every sufficiently large rank forces

\[
H(t+\theta_x)=H(t).
\tag{33}
\]

Indeed, at a contact it first forces \(H(t-\theta_x)\ge H(t)\) as \(\varepsilon\downarrow0\); integrating the difference around the circle forces equality. For a fixed odd convolution graph \(h_i=N^{-1}\sum_jH(\varphi_i-\varphi_j)\), place all remaining angles at one arbitrary point and take the large-rank limit to obtain the same inequality and conclusion. If \(\theta_x/(2\pi)\) is irrational, continuity makes \(H\) constant. At a rational phase of denominator \(d\), only Fourier modes divisible by \(d\) survive. This restriction concerns these fixed graph families; (25) escapes it by depending on the actual contact configuration and on rank.

The completed transverse contour bound (17) and its original-window consequence (1) are the usable signed estimates from this note. They do not need the retained-tail jet of [signed-remainder.md](signed-remainder.md), because all derivatives and the Taylor error are controlled on the full regular source. The Laplacian graph provides a distinct legal family for the next gauge calculation. A useful continuation would control its full Haar-plus-source energy, including the repaired region, or prove a charge-residual gap in (23) on a relevant phase-and-moment sector. No benchmark equality, benchmark separation, or coefficient lower bound is claimed.
