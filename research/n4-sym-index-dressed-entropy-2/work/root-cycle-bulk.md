# Complete root-cycle bulk and its regulator scale

Date: 2026-10-28. Seventh analytic batch. Status: exact all-mode orbital identities, analytic source and Gaussian Wiener bounds, and regulator-scale consequences. The Hardy correction and the completed canonical Gaussian average remain separate, unresolved parts of the full index estimate. The full entry and current report were reread. No numerical scan, delegation, report edit, commit, or independent review was performed.

## Result

Let \(\zeta\) be a primitive root of order \(d\), and put

\[
x=\zeta e^{-w},\qquad w=\delta-i\eta,
\qquad \delta>0,
\qquad \epsilon=\delta+|\eta|.
\]

Retain the physical source and balance

\[
q=xuv/p,\qquad
g_m=(1-x^m)h_m,
\qquad
h_m=1-\frac{(1-u^m)(1-v^m)}{(1-p^m)(1-q^m)},
\quad |u|=|v|=|p|=t<1.
\tag{1}
\]

For the balanced physical Gaussian potential of [small-source-signed-saddle.md](small-source-signed-saddle.md),

\[
V_\xi(z)=\sum_{m\ge1}\sqrt{g_m/m}
(\xi_mz^m+\overline{\xi_m}z^{-m}),
\qquad \mathbb E|\xi_m|^2=1,
\tag{2}
\]

define the complete orbital bulk

\[
A_d(z)=\exp W_d(z),\qquad
W_d(z)=\sum_{a=0}^{d-1}V_\xi(x^az).
\tag{3}
\]

Its exact effective covariance is

\[
\boxed{
g_m^{(d)}
=g_mS_d(x^m)S_d(x^{-m})
=(1-x^{dm})h_mS_d(x^{-m}),
\qquad S_d(y)=\sum_{a=0}^{d-1}y^a.}
\tag{4}
\]

There is no singular division at a root. Nonresonant modes \(d\nmid m\) start quadratically in \(w\), while resonant modes \(m=dk\) start linearly. After compressing the resonant Fourier variable and Hardy residue classes, the coarse scalar is

\[
\boxed{Y=x^{d^2},\qquad
\widehat g_k=\frac{g_{dk}^{(d)}}d
=(1-Y^k)\widehat h_k,
\quad
\widehat h_k=\frac1d h_{dk}S_d(x^{-dk}).}
\tag{5}
\]

Thus the resonant coarse activity tends to \(h_{dk}(\zeta)\), with geometric decay \(t^{dk}\). It is not the original source with the factor \(1-x^m\) removed.

For each fixed \(d\) and \(\epsilon_N=\delta_N+|\eta_N|\to0\), the complete orbital bulk has vanishing Gaussian Wiener pressure at every cost of the form \(\exp(cN\|W_d\|)\). No relation between angular width and inward displacement is required for this bulk statement. It holds in both regimes \(N\delta_N\to0\) and \(N\delta_N\to\infty\). Explicit bounds below retain all modes and all Gaussian fields. They do not remove the Hardy boundary correction or justify replacing the completed canonical determinant by its bulk alone.

More strongly, the all-phase source cover in equations (37)–(48) chooses \(d(\theta)\le\lceil\delta^{-1/3}\rceil\) on the entire scalar circle and proves a uniform Gaussian Wiener scale \(B_{d(\theta)}^2\le\mathfrak K_t\delta^{1/3}\). In particular, \(\delta_N=1/\log N\) gives zero full-circle orbital-source pressure with cycle length at most \(\lceil(\log N)^{1/3}\rceil\), for either orbital-shift convention. This is an all-source statement, not a canonical or full-index pressure theorem.

## Exact Fourier multiplier

For an arbitrary Laurent potential \(V(z)=\sum_{m\ne0}v_mz^m\),

\[
\sum_{a=0}^{d-1}V(x^az)
=\sum_{m\ne0}v_mS_d(x^m)z^m.
\tag{6}
\]

The finite polynomial identities

\[
(1-y)S_d(y)=1-y^d,
\qquad
S_d(y^{-1})=y^{-(d-1)}S_d(y)
\tag{7}
\]

are used before taking any absolute values. The quotient notation \((1-y^d)/(1-y)\) is only a shorthand for this polynomial and is not evaluated by dividing two vanishing quantities.

For (2), choose a local branch of \(x^{(d-1)/2}\) and set

\[
z=x^{-(d-1)/2}z_0.
\]

The two Fourier coefficients then become equal:

\[
\boxed{
W_d(x^{-(d-1)/2}z_0)
=\sum_{m\ge1}c_{d,m}
(\xi_mz_0^m+\overline{\xi_m}z_0^{-m}),}
\tag{8}
\]
\[
c_{d,m}=\sqrt{g_m/m}\,
x^{-(d-1)m/2}S_d(x^m),
\qquad c_{d,m}^2=g_m^{(d)}/m.
\]

The covariance (4) is independent of this branch choice. At \(w=0\), nonresonant modes have \(S_d(\zeta^m)=0\), while resonant modes have \(g_{dk}=0\). Thus every coefficient in (8) vanishes and the balanced Gaussian bulk is exactly one.

The negative-shift convention has the identical centered bound: \(A_d^-(z)=A_d^+(x^{-(d-1)}z)\), and setting \(z=x^{+(d-1)/2}z_0\) gives precisely (8). Its original unit circle lands at the opposite radius in the same symmetric annulus, so all original-circle estimates below apply unchanged to both conventions.

An asymmetric Wick linearization gives the same physical covariance: if
\(V=\sum_m[(1-x^m)a_mz^m+b_mz^{-m}]/m\), with \(\langle a_mb_k\rangle=\delta_{mk}mh_m\), its orbital positive coefficient is \((1-x^{dm})a_m/m\) and its negative coefficient is \(S_d(x^{-m})b_m/m\). At the root it may retain a purely negative triangular potential. Therefore the statement \(A_d=1\) at the center refers specifically to the balanced realization (2); the branch-independent covariance statement (4) applies to both.

## Resonant coarse source

For \(m=dk\), put \(X=x^d\). Then \(x^{dk}=X^k\), and equation (4) gives (5). In the resonant part of (8), use the Fourier variable \(Z=z_0^d\):

\[
W_d^{\mathrm{res}}(z_0)
=\sum_{k\ge1}\sqrt{\widehat g_k/k}
(\xi_{dk}Z^k+\overline{\xi_{dk}}Z^{-k}).
\tag{9}
\]

The factor \(1/d\) in \(\widehat g_k\) is required by the Fourier denominator \(m=dk\).

The coarse scalar \(Y=x^{d^2}\) also follows from the free Hardy diagonal. The bulk cycle carries \(D_x^d=D_{x^d}=D_X\); on a residue class \(j=d\ell+r\),

\[
D_Xe_{d\ell+r}=X^rY^\ell e_{d\ell+r}.
\tag{10}
\]

This identifies the free scalar scale after Fourier compression. It does not assert that the full cycle operator, with its Hardy correction, splits into independent physical indices.

Let

\[
D_t=\frac6{(1-t)^2},\qquad
C_t=\frac{(1+t)^2}{(1-t)^3}.
\]

The complete physical source obeys

\[
|h_m(x)|\le D_tt^m,
\qquad
|h_m(x)-h_m(\zeta)|\le C_t m\epsilon t^m.
\tag{11}
\]

For the second inequality, differentiate the physical expression in (1) along \(x=\zeta e^{-sw}\), \(0\le s\le1\); the dependent \(q\) is differentiated as well. All denominators have modulus at least \(1-t^m\).

Consequently

\[
|\widehat h_k|
\le D_t\left[t^d e^{d(d-1)\delta}\right]^k,
\tag{12}
\]
\[
|\widehat h_k-h_{dk}(\zeta)|
\le dk\epsilon
\left(C_t+\frac{d-1}{2}D_t\right)
\left[t^d e^{d(d-1)\delta}\right]^k.
\tag{13}
\]

The first estimate uses the finite sum \(d^{-1}S_d(x^{-dk})\); the second follows by subtracting its value one at the root and summing its exact first variation. These estimates include every resonant mode.

## Complete analytic source norm

For an auxiliary annulus \(e^{-a}\le|z_0|\le e^a\), assume

\[
T:=t\exp[(d-1)\delta+2a]<1.
\tag{14}
\]

The source Wiener quantity relevant to (8) is

\[
\mathcal V_d(a)
=\sum_{m\ge1}\frac{|g_m^{(d)}|}{m}e^{2am}.
\tag{15}
\]

This is an auxiliary Fourier norm at fixed physical scalar phase. The same bounds hold with the transverse coefficient Wiener norm in \((u,v,p)\) replacing the pointwise modulus of \(h_m\). They do not assert a scalar-coefficient Wiener estimate: taking absolute scalar coefficients would destroy the root cancellation in \(1-x^{dm}\).

The exact finite sums satisfy \(|S_d(x^m)|\le d\). On resonant modes \(|1-x^{dk}|\le dk\epsilon\), so

\[
\boxed{
\mathcal V_d^{\mathrm{res}}(a)
\le D_td^2\epsilon\frac{T^d}{1-T^d}.}
\tag{16}
\]

For \(d\ge2\), let

\[
\sigma_d=2\sin(\pi/d),\qquad
J=\left\lfloor\frac{\sigma_d}{2\epsilon}\right\rfloor.
\tag{17}
\]

If \(d\nmid m\) and \(m\le J\), then

\[
|1-x^m|\ge|1-\zeta^m|-|x^m-\zeta^m|
\ge\sigma_d/2.
\]

Use (7) together with the physical factor before bounding:

\[
|g_m|\,|S_d(x^m)|^2
=|h_m|\frac{|1-x^{dm}|^2}{|1-x^m|}
\le\frac{2d^2m^2\epsilon^2}{\sigma_d}|h_m|.
\tag{18}
\]

For all remaining modes, the unconditional bound is
\(|g_m|\,|S_d(x^m)|^2\le2d^2|h_m|\). Therefore

\[
\boxed{
\mathcal V_d^{\mathrm{nr}}(a)
\le\frac{2D_t}{\sigma_d}d^2\epsilon^2
       \frac{T}{(1-T)^2}
+\frac{2D_td^2T^{J+1}}{(J+1)(1-T)}.}
\tag{19}
\]

The second term is an explicit all-mode tail, not an omitted source. Since \(\sigma_d\ge4/d\), the first term is \(O_t(d^3\epsilon^2)\) on a strict annulus; when \(d\epsilon\to0\), the tail is exponentially small in \(1/(d\epsilon)\).

The resonant source can also be frozen at the root while retaining its coarse scalar factor. From (13),

\[
\sum_{k\ge1}\frac{e^{2adk}}k
\left|\widehat g_k-(1-Y^k)h_{dk}(\zeta)\right|
\le d^3\epsilon^2
\left(C_t+\frac{d-1}{2}D_t\right)
\frac{T^d}{(1-T^d)^2}.
\tag{20}
\]

This is an exact norm error for the whole resonant source. It is not, by itself, a signed determinant or coefficient error estimate.

## Radial improvement and normal jet

For \(\eta=0\), no high-mode split is necessary. The exact inequality

\[
|1-r^m\zeta^m|\ge r^{m/2}|1-\zeta^m|
\]

holds for every nonresonant mode. With

\[
T'=t\exp[(d-1/2)\delta+2a]<1,
\]

equation (18) improves to the all-mode bound

\[
\boxed{
\mathcal V_d^{\mathrm{nr}}(a)
\le\frac{D_t}{\sigma_d}d^2\delta^2
\frac{T'}{(1-T')^2}.}
\tag{21}
\]

The exact covariance normal jets, with the physical fugacities held fixed except for \(q=xuv/p\), are

\[
g_m^{(d)}
=d^2m h_m(\zeta)w+O(w^2)
\qquad(d\mid m),
\]
\[
g_m^{(d)}
=\frac{d^2m^2\zeta^m}{1-\zeta^m}
h_m(\zeta)w^2+O(w^3)
\qquad(d\nmid m).
\tag{22}
\]

They follow directly from the finite polynomial in (4). At fixed \(d\), the jets may be summed in every strict auxiliary annulus, by the geometric source majorant. The source covariance is analytic in \(w\); a chosen square-root Gaussian realization need not have an analytic branch through its zero, and no such branch assumption is used.

## Gaussian Wiener bound with every field retained

Write \(\|\cdot\|_{\mathcal W_a}\) for the Laurent coefficient norm \(\sum_k|v_k|e^{a|k|}\). Put

\[
b_m=e^{am}\sqrt{|g_m^{(d)}|/m},
\qquad
B=\sum_{m\ge1}b_m,
\qquad
Y_d=2\sum_{m\ge1}b_m|\xi_m|.
\tag{23}
\]

Then the full infinite series converges normally almost surely, and

\[
\|W_d\|_{\mathcal W_a}\le Y_d,
\qquad
\|A_d\|_{\mathcal W_a}\le e^{Y_d}.
\tag{24}
\]

The first statement concerns the centered form (8). Uniform deterministic majorants for the \(b_m\) may be substituted in (23), giving bounds simultaneous in all physical transverse phases.

The resonant and nonresonant contributions satisfy

\[
\boxed{
B_{\mathrm{res}}
\le d\sqrt{D_t\epsilon}\,
\frac{T^{d/2}}{1-T^{d/2}},}
\tag{25}
\]
\[
\boxed{
\begin{aligned}
B_{\mathrm{nr}}\le{}&
d\epsilon\sqrt{\frac{2D_t}{\sigma_d}}
\frac{\sqrt T}{(1-\sqrt T)^{3/2}}\\
&+d\sqrt{2D_t}\,
\frac{T^{(J+1)/2}}{\sqrt{J+1}(1-\sqrt T)}.
\end{aligned}}
\tag{26}
\]

For (26), use Cauchy–Schwarz in the elementary sum
\(\sum_{m\ge1}\sqrt m\,y^m\le y/(1-y)^{3/2}\), and use the full geometric tail for \(m>J\). In the radial case, (21) gives the simpler bound

\[
\boxed{
B_{\mathrm{nr}}
\le d\delta\sqrt{\frac{D_t}{\sigma_d}}
\frac{\sqrt{T'}}{(1-\sqrt{T'})^{3/2}}.}
\tag{27}
\]

These explicit scales also control the rare-field tail. For every nonzero \(B\),

\[
\boxed{\mathbb E\exp\left(\frac{Y_d^2}{8B^2}\right)\le e.}
\tag{28}
\]

Indeed, \(Y_d^2\le4B\sum_m b_m|\xi_m|^2\). The Gaussian quadratic moment product has factors \((1-b_m/(2B))^{-1}\), whose logarithms sum to at most one. Monotone convergence handles the complete infinite product. If \(B=0\), the field is identically zero.

Young's inequality now gives, for \(c\ge0\),

\[
\frac1{N^2}\log\mathbb E e^{cNY_d}
\le\frac1{N^2}+2c^2B^2.
\tag{29}
\]

The resonant and nonresonant fields use disjoint Gaussian coordinates. Bounding them separately improves the complete bulk estimate to

\[
\boxed{
\frac1{N^2}\log\mathbb E
\|A_d\|_{\mathcal W_a}^{cN}
\le\frac2{N^2}
+2c^2(B_{\mathrm{res}}^2+B_{\mathrm{nr}}^2).}
\tag{30}
\]

In particular, the nonresonant multiplicative factor alone has pressure controlled by \(2c^2B_{\mathrm{nr}}^2+N^{-2}\). No Gaussian field cutoff is made in these estimates.

To bound the original circle \(|z|=1\), rather than the centered circle, choose

\[
a\ge\frac{d-1}{2}\delta.
\tag{31}
\]

Then its image in the variable \(z_0\) lies in the controlled annulus. With \(a=(d-1)\delta/2+a_0\), the sufficient condition in (14) is
\(t\exp[2(d-1)\delta+2a_0]<1\). This is an analytic norm comparison; no unproved bounded similarity of Hardy operators is inferred from the centering change of variable.

## Explicit quarter-cycle bulk

Take \(d=4\), \(t=2/9\), \(\eta=0\), and use (31) with \(a=3\delta/2\). If

\[
0<\delta\le\frac2{13}\log\frac98,
\]

then \(T'=(2/9)e^{13\delta/2}\le1/4\), and \(T\le T'\). Since \(D_{2/9}=486/49\), (25) and (27) give

\[
B_{\mathrm{res}}^2\le\frac{864}{1225}\delta,
\qquad
B_{\mathrm{nr}}^2
\le16\sqrt2\,D_{2/9}\delta^2
<\frac{11664}{49}\delta^2.
\tag{32}
\]

Thus on the original auxiliary circle, uniformly over every physical transverse phase,

\[
\boxed{
\frac1{N^2}\log\mathbb E
\|A_4\|_{\mathcal W_0(|z|=1)}^{N}
\le\frac2{N^2}
+\frac{1728}{1225}\delta
+\frac{23328}{49}\delta^2.}
\tag{33}
\]

The notation in (33) means the ordinary Fourier Wiener norm on the original \(z\) circle, bounded through the annulus (31). This is an explicit all-mode, all-field orbital-bulk estimate. It has zero quadratic pressure for every \(\delta_N\to0\), including \(\delta_N=N^{-1/2}\).

## Growing inward regulator

For fixed \(d\) and \(|\eta_N|=O(\delta_N)\), equations (25)–(30) give

\[
B_{\mathrm{res}}^2=O_t(d^2\delta_Nt^d),
\qquad
B_{\mathrm{nr}}^2=O_t(d^3\delta_N^2)
 +O_t\left(d^2e^{-c_t/(d\delta_N)}\right),
\tag{34}
\]

where a fixed strict annulus is understood and its radius can modify the geometric \(t^d\) factor to a fixed \(T^d\), \(t<T<1\). More generally, the bounds are uniform for growing \(d_N\) if a strict \(T<1\) remains available and \(d_N^{3/2}(\delta_N+|\eta_N|)\to0\). In particular, \(d_N=O(\log N)\), \(\delta_N=N^{-b}\), \(b>0\), is admissible.

The relevant coarse scales are explicit. If a Hardy residue block has rank approximately \(N/d\), then

\[
\left(\frac Nd\right)^2[-\log|Y|]
=N^2\delta,
\qquad
\frac Nd[-\log|Y|]=Nd\delta.
\tag{35}
\]

The first is the compact unit-root source parameter; the second is the Fermi-wall scale. At \(\delta=\tau/N^2\), the latter tends to zero for fixed \(d\). At a fresh inward regulator such as \(\delta_N=N^{-1/2}\), it diverges. The complete bulk norm estimate remains valid in both regimes; the existing compact-parameter canonical asymptotic need not.

Any \(r_N=e^{-\delta_N}\to1\) remains a legal scalar Cauchy radius. On a fixed intensive charge window, its normalized inverse-monomial cost is \(\alpha_1\delta_N+o(1)\to0\). This is a fresh upper-bound choice and does not assert fixed-patch pressure equivalence with a previous regulator. The scalar normalizers can also be tracked explicitly:

\[
\log(r_N;r_N)_N^{-1}
\le\min\left\{
N\log(1+1/\delta_N),\frac{\pi^2}{6\delta_N}
\right\},
\tag{36}
\]

while \(N^{-2}\log|x^{-N(N-1)/2}|\le\delta_N/2\). Thus every polynomial inward scale \(\delta_N=N^{-b}\), \(b>0\), has subquadratic free-scalar and Cauchy costs. The bounds do not omit the original singlet exponential, which remains outside the Gaussian bulk assembly with its complete source.

## All-phase cycle source cover

The preceding root estimates give a uniform source bound on the **entire scalar circle** after choosing a cycle length by elementary rational approximation. This assertion concerns the orbital source and its Gaussian Wiener moments; it does not require or assert a canonical determinant estimate.

Fix \(t<1\), and define

\[
\gamma=\delta^{1/3},\qquad
Q=\lceil\gamma^{-1}\rceil,\qquad
a_0=\frac14\log(1/t),\qquad
T_0=t^{1/4},\qquad \ell_0=|\log T_0|=a_0.
\tag{37}
\]

It is enough to take

\[
0<\gamma\le\gamma_0:=
\min\left\{\frac12,\frac{\sqrt{\ell_0}}2\right\}.
\tag{38}
\]

For every scalar phase \(\theta\), Dirichlet's elementary approximation gives a reduced root \(\zeta=e^{2\pi ia/d}\), \(1\le d\le Q\), and a signed angular displacement \(\eta\) such that

\[
x=e^{-\delta+i\theta}=\zeta e^{-\delta+i\eta},
\qquad d|\eta|\le\frac{2\pi}{Q}.
\tag{39}
\]

For completeness, among \(0,\theta,\ldots,Q\theta\) modulo \(2\pi\), two points occupy the same one of \(Q\) equal arcs. Their difference gives (39); reducing the rational can only improve its last inequality. Choosing the least admissible denominator and then numerator gives a measurable cycle selection.

Put \(\omega=d\epsilon=d(\delta+|\eta|)\). Since \(Q\le2/\gamma\),

\[
\omega\le Q\delta+\frac{2\pi}{Q}
\le2\gamma^2+2\pi\gamma
\le c_*\gamma,
\qquad c_*=2+2\pi.
\tag{40}
\]

Use the centered annulus
\(a=(d-1)\delta/2+a_0\), which controls the fixed original annulus \(|\log|z||\le a_0\) for either shift convention. Its source parameter is

\[
T=t\exp[2(d-1)\delta+2a_0]
\le T_0^2e^{4\gamma^2}\le T_0<1,
\tag{41}
\]

by (38). Thus the analytic domain is uniform in the chosen denominator.

Here are explicit constants for the resulting bound. Put

\[
F_t^2=\frac{T_0}{(1-\sqrt{T_0})^3},
\quad
K_1=\frac{T_0}{(1-T_0)^2(1-\sqrt{T_0})^2},
\quad
K_2=\frac{T_0(1+T_0)}{(1-T_0)^3(1-\sqrt{T_0})^2},
\]
\[
\mathfrak K_t
=3D_t\left[
K_2+2\pi K_1
+(8+4\pi^2)F_t^2
+\frac{2c_*^3}{\ell_0^2(1-\sqrt{T_0})^2}
\right].
\tag{42}
\]

Then the complete Gaussian Wiener scale in (23) obeys

\[
\boxed{
\sup_{\theta,\,\arg u,\arg v,\arg p}
B_{d(\theta,\delta)}^2
\le\mathfrak K_t\,\delta^{1/3}.}
\tag{43}
\]

The proof uses the all-mode estimates already established, rather than a new mode cutoff. First, (25) gives

\[
B_{\mathrm{res}}^2
\le D_t\left[\delta K_2+\frac{2\pi}{Q}K_1\right]
\le D_t(K_2+2\pi K_1)\gamma.
\tag{44}
\]

The constants \(K_1,K_2\) bound the geometric sums with factors \(d\) and \(d^2\), respectively. This also handles \(d=1\), where there are no nonresonant modes.

For \(d\ge2\), the first term of (26), denoted \(B_{\mathrm{nr},0}\), satisfies

\[
\begin{aligned}
B_{\mathrm{nr},0}^2
&\le\frac{D_t}{2}d^3\epsilon^2F_t^2\\
&\le D_tF_t^2
\left(Q^3\delta^2+\frac{4\pi^2}{Q}\right)\\
&\le D_t(8+4\pi^2)F_t^2\gamma.
\end{aligned}
\tag{45}
\]

Here \(\sigma_d\ge4/d\), \(\epsilon^2\le2\delta^2+2\eta^2\), and (39) were used. This is the uniform \(O(\delta^{1/3})\) nonresonant estimate even when \(d\) is as large as \(Q\).

The complete high-mode tail in (26), denoted \(B_{\mathrm{nr},\infty}\), remains controlled as well. Since

\[
J+1>\frac{\sigma_d}{2\epsilon}\ge\frac2\omega,
\]

its squared bound is at most

\[
B_{\mathrm{nr},\infty}^2
\le\frac{4D_tc_*}{(1-\sqrt{T_0})^2}
\gamma^{-1}
\exp\left[-\frac{2\ell_0}{c_*\gamma}\right]
\le\frac{2D_tc_*^3}{\ell_0^2(1-\sqrt{T_0})^2}\gamma.
\tag{46}
\]

The final inequality is the elementary \(e^y\ge y^2/2\). Finally,
\(B^2\le3(B_{\mathrm{res}}^2+B_{\mathrm{nr},0}^2+B_{\mathrm{nr},\infty}^2)\), proving (43). The exponential form in the first bound of (46) is available when a sharper tail estimate is useful.

Applying (28)–(29) with this uniform scale gives the full-circle natural-cycle source estimate

\[
\boxed{
\sup_{\theta,\,\arg u,\arg v,\arg p}
\frac1{N^2}\log\mathbb E
\|A_{d(\theta,\delta)}^{\pm}\|_{\mathcal W_{a_0}}^{cN}
\le\frac1{N^2}+2c^2\mathfrak K_t\delta^{1/3},
\qquad c\ge0.}
\tag{47}
\]

The expectation in (47) is evaluated for each deterministic physical phase and then bounded uniformly; no interchange with an unproved expectation of a phase supremum is used. Every Fourier mode and Gaussian field is retained.

In particular, the fresh Cauchy choice

\[
\delta_N=\frac1{\log N},\qquad
d(\theta,\delta_N)\le\lceil(\log N)^{1/3}\rceil
\tag{48}
\]

has zero full-circle orbital-source pressure, with the explicit rate \(O_t((\log N)^{-1/3})\) for every fixed \(c\). Its scalar inverse-monomial and free-scalar costs are also subquadratic by (36). The selected coarse scalar \(x^{d^2}\) need not approach one uniformly in every case of this arithmetic cover; the resonant source bound remains valid because its activity decays geometrically in \(d\).

Equation (47) is a source and Gaussian-Wiener theorem. It does not bound the variable-cycle Hardy correction or identify the canonical coefficient of the full operator with the orbital symbol. Those are additional operations in the completed signed index.

## Scope for the completed determinant

Equations (4), (16), (19), and (30) control the complete orbital bulk, with the physical scalar factor preserved before taking norms. The resonant part is an exact coarse unit-root source of rapidly decaying activity, and the nonresonant covariance is a quantitatively smaller all-mode remainder. The original contour can therefore use stronger inward radii without creating a quadratic cost from this bulk estimate alone.

The product of Hardy-compressed factors is not identical to the Toeplitz operator with symbol \(A_d\). Its exact Hardy/Hankel correction is a separate operator and depends on the original fields, which need not be small near a nontrivial root. Likewise, a bound on \(\mathbb E\|A_d\|^{cN}\) is useful only once the canonical extraction and the complete correction have been related to such a cost. No replacement of the original signed determinant by its orbital symbol, no grand-rank/Gaussian interchange, and no full rational-patch pressure theorem is asserted.
