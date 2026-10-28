# Exact assembly of phase, gauge, degree, and shape restrictions

Date: 2026-10-28. Fourth analytic batch. Status: new common signed remainders with complete overlap bounds, awaiting independent review. The benchmark entropy and the universal proposition remain unresolved. The full entry and current report were reread. No numerical scan or independent review was used.

## Result

There is now one exact remainder combining all of the previously controlled phase and gauge restrictions with macroscopic degree and complete source count. At \(\alpha_*=(5,3,3,0)\), its discarded coefficient error is below

\[
\boxed{\frac{145}{24}<S_*:=\frac{\pi\sqrt{15}}2.}
\tag{1}
\]

On its original unitary gauge cycle and the \(t=1/2\) transverse torus, every retained term satisfies

\[
\boxed{
\begin{gathered}
\mathcal E_1>3/2,
\quad\operatorname{dist}(\theta_x,\pi+2\pi\mathbb Z)>1/100,
\quad\mathcal E_1|z_1|^2>3/2,\\
\text{scalar-translation matching defect}>1/20,\\
D>\lfloor2N^2/5\rfloor,
\qquad r>\lfloor N^2/10\rfloor.
\end{gathered}}
\tag{2}
\]

Here \(z_1=N^{-1}\operatorname{Tr}U\); \(D\) is the complete Hall–Littlewood degree, defined before the gauge restriction through an exact marker; and \(r\) counts insertions of the complete regular adjoint source. The first line also forces \(\operatorname{dist}(\theta_x,2\pi\mathbb Z)>1/6\) and \(|z_1|^2>27/80\). All original charges, source modes, and SU factors are retained.

The complete four-charge Gaussian error is below \(6.065<S_*\) for every fixed \(\kappa\ge16\). Thus the original benchmark assertion is equivalent to the same assertion for this one joint phase/gauge/degree/insertion remainder, with both original local rates and the stated order of limits.

A second exact assembly retains the stronger individual shape restrictions

\[
\boxed{
|\lambda|>31N^2/40,\qquad M_\lambda>e^{3N^2},
\qquad |\lambda|>7N^2/5\text{ inside the specified fifth-root box},}
\tag{3}
\]

while also removing both complete scalar arcs in (2). Its coefficient error is below \(6.073442<S_*\), and its Gaussian error is below \(6.074610<S_*\) for \(\kappa\ge32\). This improves the previously removable global degree cutoff \(73N^2/100\) to \(31N^2/40\).

These first two remainders have different strengths. Equation (2) includes the complete gauge cuts but only complete degree blocks. Equation (3) includes individual permutation-dimension restrictions and the fifth-root shape box, with the transverse and gauge integrals completed outside that box. Their intersection is not asserted.

A third completed assembly, [phase-current-filter.md](phase-current-filter.md), carries an analytic first-gauge-moment filter into the exact scalar-string current. It retains the phase region \(\mathcal R\), \(D>2N^2/5\), \(r>N^2/10\), and endpoint mass \(\mathfrak c(\nu)>N^2/16+2N\) in one signed current. Its coefficient error is below \(145/24\), and its Gaussian error is below \(6.065\) for \(\kappa\ge16\). This additional merger uses polynomial-insertion naturality, a subquadratic Laurent norm for the filter, and the marked endpoint norm; it does not transport the hard matching cut. The exact overlap proofs, rather than separate global coefficient bounds, determine all three assemblies.

## Original phase and gauge domain

Put \(n=N^2\), \(r_N=e^{-\tau/n}\), and impose \(q=xuv/p\). On the \(t=1/2\) torus, write the boundary phase variables

\[
X=e^{i\theta_x},\quad U_0=e^{i\theta_u},\quad
V_0=e^{i\theta_v},\quad P_0=e^{i\theta_p},\quad Q_0=XU_0V_0/P_0,
\]
\[
\mathcal E_1=
\operatorname{Re}\left[
(X-1)\frac{(2-U_0)(2-V_0)}{(2-P_0)(2-Q_0)}\right].
\tag{4}
\]

Let \(\mathcal R\) be the phase region in the first line of (2), before imposing the first gauge moment. For a configuration with eigenangles \(\varphi_i\), let \(m_N\) be the largest size of a bipartite matching between two copies of these angles using edges

\[
\operatorname{dist}(\varphi_i-\varphi_j-\theta_x,2\pi\mathbb Z)
\le1/1000.
\]

Define the joint measurable mask

\[
\Gamma_N(\boldsymbol\theta,U)
=\mathbf1_{\mathcal R}(\boldsymbol\theta)
\mathbf1_{\{1-m_N/N>1/20\}}
\mathbf1_{\{\mathcal E_1|z_1|^2>3/2\}}.
\tag{5}
\]

The [phase cover](phase-cover.md) and [retained-phase theorem](retained-phase-pressure.md) already give an exact original-cycle remainder with mask (5). Its difference from the original coefficient array has upper rate at most

\[
E_{\rm pg}=
\max\left\{
6\log2+\frac32+T_0,
\quad6\log(5/2)+\frac9{20},
\quad\frac{42}{5}\log2+\frac3{125}
\right\},
\]
\[
T_0=\frac{68}{225}+\frac{2080}{35721}<\frac38.
\tag{6}
\]

The antipodal scalar fibers are estimated on the separate radius \(2/5\), with their complete transverse and gauge integrals retained. The scalar-fiber radius identity in the phase-cover proof justifies this. Every point surviving (5) is represented on the single radius \(t=1/2\). No shape projection is applied to the already discarded \(t=2/5\) fiber.

For reference, the elementary logarithm bound \(\log2<25/36\) gives

\[
6\log2+\frac32+T_0<\frac{145}{24}.
\]

The other two terms in (6) are below \(5.95\) and \(5.904\), respectively. Hence \(E_{\rm pg}<145/24\). This uses an actual gauge-sector bound, not a restriction inferred from the asymptotic energy of a proposed measure.

## Complete bivariate marker

Write the full physical source as

\[
f_m=x^m+g_m,
\qquad g_m=(1-x^m)h_m,
\quad G=\sum_{m\ge1}\frac{g_m}{m}.
\]

Use the scalar U factor

\[
S_N(x,U)=\exp\left(\sum_{m\ge1}
\frac{x^m}{m}|\operatorname{Tr}U^m|^2\right).
\]

The exact joint degree/source marker is

\[
\boxed{
\mathcal B_N(w,z;\boldsymbol\theta,U)
=e^{-wG}\exp\left(w\sum_{m\ge1}
\frac{z^m g_m}{m}|\operatorname{Tr}U^m|^2\right)
=\sum_{r,D\ge0}B_{N,r,D}w^rz^D.}
\tag{7}
\]

At \(w=z=1\), the original integrand is precisely \((1-x)S_N\mathcal B_N(1,1)\). At \(z=1\), \(w\) multiplies the complete regular adjoint source once, including its SU subtraction. At \(w=1\), \(z^m\) marks the pair-source Adams degree, and the entire singlet factor \(e^{-G}\) is unmarked in \(z\).

The [same-contour degree proof](common-degree-sector.md) establishes

\[
[z^D](1-x)\int S_N\mathcal B_N(1,z)\,dU
=\sum_{\substack{|\lambda|=D\\\ell(\lambda)\le N}}
\mathcal J_{N,\lambda}.
\tag{8}
\]

Thus \(D\) is exactly the complete Hall–Littlewood degree. After imposing a gauge mask, orthogonality need not survive; equation (7), before that mask, is the definition of the restricted degree block. It does not replace the restricted integral by a fictitious diagonal shape trace.

The double marker sum is absolutely convergent at \((w,z)=(1,1)\), uniformly over the original compact phase and gauge tori at every fixed rank. More precisely, with

\[
\mathcal G(s)=\frac{8s-2s^2}{(1-s)^2},
\qquad
C=14+\frac{40}{3}\left(\log2-\frac12\right)<\frac{50}{3},
\]

the complete physical source and all marker coefficients obey

\[
|g_m|\le\mathcal G(2^{-m}),
\qquad
\sum_{r,D\ge0}v^r\rho^D|B_{N,r,D}|
\le\exp\left(vC+vn\sum_{m\ge1}
\frac{\rho^m\mathcal G(2^{-m})}{m}\right).
\tag{9}
\]

This holds for \(v\ge0\), \(0\le\rho<2\). It includes every Adams mode, the insertion factorials, and the full singlet factor. It remains an upper bound after any bounded measurable mask depending on \((r,D,\boldsymbol\theta,U)\).

The scalar reference total variation has only subquadratic logarithm, uniformly in scalar phase:

\[
\int|S_N(x,U)|\,dU
\le\exp\left[\frac\tau2-N\log(1-r_N)\right]
=\exp[O_\tau(N\log(N+1))].
\tag{10}
\]

The proof applies the same smoothed Haar inequality as the phase cover and uses \(\operatorname{Re}x^m\le r_N^m\) before summing. This scalar estimate holds after any gauge restriction by domination by its complete total variation.

## Uniform overlap estimate

For \(D\le K_N:=\lfloor2n/5\rfloor\), use \(v=1\), \(\rho=1/32\) in (9). The complete marked activity has the exact bound

\[
\sum_{m\ge1}\frac{32^{-m}\mathcal G(2^{-m})}{m}
\le\frac{14}{32}+\frac{40}{3}
\frac{(1/64)^2}{2(1-1/64)}
=\frac{83}{189}.
\tag{11}
\]

Consequently, every selected complete degree block with \(D\le K_N\), on any joint phase/gauge subset and with any insertion-order selection, has coefficient upper rate at most

\[
E_D=8\log2+\frac{83}{189}<6.04.
\tag{12}
\]

For \(r\le R_N:=\lfloor n/10\rfloor\), use \(v=1/100\), \(\rho=1\). The raw rate is at most \(C/100+\log100/10<2/3\), and the benchmark coefficient rate is below

\[
E_r<6\log2+\frac23<\frac{73}{15}.
\tag{13}
\]

This estimate allows an arbitrary degree selection. Equations (12)–(13) therefore control exactly the overlap with (5), rather than an unrelated global shape array. The original coefficient weight on this torus is \(r_N^{-a_1}2^{a_2+a_3+a_4}\); the scalar cost is bounded on every quadratic charge window, and the number of lattice points is polynomial. The companion note proves the entire-charge versions needed for the Gaussian transfer.

## One phase and gauge remainder

Let \(\mathcal C_{N,a}^{1/2}[\Phi]\) denote the original Cauchy phase integral on \((r_N,1/2,1/2,1/2)\), followed by the normalized gauge integral, with the exact scalar factor \((1-x)S_N\) included and regular factor \(\Phi\). Define

\[
\boxed{
\mathfrak r_N^{\mathrm{gauge}}(a)
=\mathcal C_{N,a}^{1/2}\left[
\Gamma_N\sum_{\substack{D>K_N\\r>R_N}}B_{N,r,D}
\right].}
\tag{14}
\]

All sums and integrals in (14) are completed before the coefficient absolute value. The exact difference from the previous phase/gauge remainder is

\[
\begin{aligned}
&\mathcal C_{N,a}^{1/2}[\Gamma_N\mathcal B_N(1,1)]
-\mathfrak r_N^{\mathrm{gauge}}(a)\\
&\quad=\mathcal C_{N,a}^{1/2}
\left[\Gamma_N\sum_{D\le K_N,\ r\ge0}B_{N,r,D}\right]
+\mathcal C_{N,a}^{1/2}
\left[\Gamma_N\sum_{D>K_N,\ r\le R_N}B_{N,r,D}\right].
\end{aligned}
\tag{15}
\]

The two removed classes are disjoint. Equation (12) controls the first on its actual domain; equation (13) controls the second on precisely its high-degree subfamily. Adding the earlier phase and gauge error gives

\[
\boxed{
\lim_{\epsilon\downarrow0}\limsup_N\frac1n
\log\left(1+\sum_{a\in W_{N,\epsilon}(\alpha_*)}
|c_N(a)-\mathfrak r_N^{\mathrm{gauge}}(a)|\right)
\le\max\{E_{\rm pg},E_D,E_r\}<\frac{145}{24}.}
\tag{16}
\]

This proves the common remainder (2). The old gauge cuts are not applied to a globally integrated shape head; the completed degree blocks are restricted directly in their original common integrand. This is the missing overlap control.

For \(\kappa\ge16\), all \(t=1/2\) removed pieces gain the Gaussian correction \(3\log^22/(4\kappa)\), while the already removed antipodal fiber uses \(3\log^2(5/2)/(4\kappa)\). The exact bounds in the companion notes imply

\[
\limsup_N\frac1n\log
\|c_N-\mathfrak r_N^{\mathrm{gauge}}\|_{N,\kappa,\alpha_*}
<6.065<S_*.
\tag{17}
\]

In particular, no finite physical charge cutoff is imposed on the marker tail. A sharp phase restriction can mix infinitely many scalar and transverse Fourier coefficients; \(D\) in (14) remains unbounded above, even when the requested original charge window is bounded.

## Stronger degree on a different torus

The same marker proof gives a larger complete degree exclusion at \(t=4/5\). Its first activity is \(\mathcal G(4/5)=128\); for \(m\ge2\),

\[
\mathcal G((4/5)^m)\le\frac{1400}{27}(4/5)^m.
\]

At marker radius \(1/160\),

\[
A\le\frac45+\frac{1400}{27}
\frac{(1/200)^2}{2(1-1/200)}
=\frac45+\frac7{10746}.
\]

Therefore complete degree blocks with \(D\le31n/40\), including any same-torus phase/gauge mask, have coefficient error at most

\[
\boxed{
E_{4/5}=6\log\frac54+\frac{31}{40}\log160
+\frac45+\frac7{10746}
<6.073442<S_*.}
\tag{18}
\]

The [exact certificate](common-degree-sector.md) uses only finite positive \(\operatorname{arctanh}\) sums to bound \(\log2\) and \(\log(5/4)\). The whole Gaussian cap is below \(6.074610\) for \(\kappa\ge32\). This is a new complete degree theorem, not a new saddle estimate.

The \(t=1/2\) phase/gauge energy cut is not transplanted to this different torus. Equation (18) instead improves the separate global shape assembly: remove the complete degree head first, then remove the high-degree part of the class \(M_\lambda\le e^{3n}\), whose entire-charge bound applies to every shape subfamily. The two removals are disjoint and leave (3) globally before adding its local fifth-root restriction.

## Scalar phase and individual shape

There is an independent exact reason why the strong individual shape restriction can be combined with scalar arcs. If \(F\) has an entire weighted coefficient norm at \((\rho,t,t,t)\), then for any measurable scalar phase set \(A\), with the complete inner transverse coefficient retained,

\[
\boxed{
|\mathcal Q_{A,a}[F]|
\le\rho^{-a_1}t^{-(a_2+a_3+a_4)}\|F\|_{\rho,t}.}
\tag{19}
\]

The proof sums the whole scalar Fourier series absolutely before restricting its phase. The inner transverse coefficient is independent of its common radius for every fixed \(x\), so a different legal radius can be used for each complete shape head. This does not authorize a transverse-phase or gauge restriction. The improved complete degree head in (18) also admits (19)'s scalar-cut consequence directly from its same-torus pointwise marker estimate, without needing an additional coefficient norm.

Let \(S\) be the union of the complete unit arc \(|\theta_x|\le1/6\) and antipodal arc of half-width \(1/100\). Define

\[
F_N^{\mathrm{lo}}=
\sum_{\substack{\ell(\lambda)\le N\\D\le31n/40}}\mathcal J_{N,\lambda},
\qquad
F_N^{\mathrm{perm}}=
\sum_{\substack{\ell(\lambda)\le N\\D>31n/40\\M_\lambda\le e^{3n}}}
\mathcal J_{N,\lambda},
\]
\[
F_{N,\mathscr H}=I_N-F_N^{\mathrm{lo}}-F_N^{\mathrm{perm}}.
\tag{20}
\]

The first sum is finite; the second converges in the entire weighted norm established in [fifth-root-nonresonant.md](fifth-root-nonresonant.md). Equation (20) defines the remaining analytic function without assuming convergence of an unbounded individual-shape sum at large activities.

Let \(\mathcal B_N\) be the existing fixed fifth-root box at transverse radius \(4/5\). It is disjoint from the scalar arcs \(S\), and its separate pointwise bound controls the selected finite class

\[
L_N^5=\sum_{\substack{\lambda\in\mathscr H_N\\D\le7n/5}}
\mathcal J_{N,\lambda}.
\]

The second common remainder is

\[
\boxed{
\mathfrak r_N^{\mathrm{shape}}(a)
=\mathcal Q_{S^c,a}[F_{N,\mathscr H}]
-\mathcal C_{\mathcal B_N,a}[L_N^5].}
\tag{21}
\]

Its exact error is

\[
\begin{aligned}
c_N(a)-\mathfrak r_N^{\mathrm{shape}}(a)
={}&\mathcal Q_{S,a}[I_N]
+\mathcal Q_{S^c,a}[F_N^{\mathrm{lo}}]
+\mathcal Q_{S^c,a}[F_N^{\mathrm{perm}}]\\
&+\mathcal C_{\mathcal B_N,a}[L_N^5].
\end{aligned}
\tag{22}
\]

The full proof and radius choices are in [scalar-phase-shape.md](scalar-phase-shape.md). The improved degree head has cap (18); the permutation head has scalar-cut cap at most six; the unit and antipodal arcs have the previous complete-index caps; and the fifth-root selected class has its original cap below \(6.0532\). Thus the error in (22) has coefficient rate below \(6.073442\) and Gaussian rate below \(6.074610\) for \(\kappa\ge32\).

The earlier version with cutoff \(73n/100\) remains a useful alternative: it has the smaller coefficient ceiling \(<6.06\) and Gaussian ceiling \(<6.065\) for \(\kappa\ge16\). The stronger degree cutoff trades some error margin for a smaller surviving shape class.

## Original rate and remaining task

For each explicit remainder \(\mathfrak r_N\), including the filtered-current remainder linked above, let \(E<S_*\) be its proved coefficient error ceiling and define its two local rates exactly as in the input. The two triangle inequalities give

\[
\max\{E,s_\pm(\alpha_*)\}
=\max\{E,s_\pm^{\mathfrak r}(\alpha_*)\}.
\tag{23}
\]

Thus both original rates equal \(S_*\) if and only if both remainder rates do. This uses every integer rank, the added one, and the prescribed order of limits. Minkowski's inequality gives the corresponding Gaussian comparison with the displayed error ceilings before the strong-localization limit.

Equations (14) and (21) are concrete completed signed arrays. They cannot be intersected freely: the permutation-dimension estimate still does not control an arbitrary gauge cut, and the \(t=4/5\) degree cutoff is not a bound on the \(t=1/2\) gauge torus. Likewise, the new complete degree estimate is not an arbitrary individual-shape estimate within one degree.

The completed [filtered-current merger](phase-current-filter.md) uses the exact scalar contour-crossing formula only with a symmetric Laurent polynomial gauge insertion. Its small-endpoint error has an entire restored coefficient norm, so its same-torus phase and marker overlaps are controlled. Bethe residue identities require their own complete periodic cycle; the masks in (5) generally introduce boundary terms and have not been transferred into those formulas. A sharp scalar-phase cut similarly destroys the naive finite scalar-coefficient budget: it can mix arbitrarily distant scalar powers. These restrictions are why the full sums remain in the remainders above.

The separate [Riemann–Hilbert source reduction](integrable-signed-trace.md) removes weighted higher-mode bath degree above \(4N^2\) in its own fixed root box and on its different balanced radius. It keeps the first regular mode restored. That bound is not inserted into the \(t=1/2\) remainders here. A valid later combination would first remove its complete bath tail, then control degree, insertion, and endpoint overlaps on the retained bath subfamilies at that same radius. No claim is made that its tail estimate survives an arbitrary first-mode or source-order projection.

The new coefficient consequence is the controlled common remainder itself, together with the improved global degree cutoff. Neither remainder's pressure has yet been evaluated at the gravitational target, and neither provides a benchmark lower bound or a counterexample.
