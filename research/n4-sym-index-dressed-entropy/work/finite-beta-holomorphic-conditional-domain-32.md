# Holomorphic conditional domain with the complete source

Date: 2026-10-23. Batch 32. The fixed positive-real-source result extends to a nonempty open complex domain of leading one-body potentials and complete analytic pair interactions. On this domain the original full-circle conditional integral is nonzero for all sufficiently large ranks, its normalized logarithm converges locally uniformly to a holomorphic pressure, and its source derivatives converge. The one-body perturbation is multiplied by \(N\), so this is a domain for Gaussian fields of size \(N\), with infinitely many allowed leading Fourier coordinates.

The local domain is centered at one sufficiently large positive real source. The physical Gaussian saddle is quantitatively excluded from a sufficiently small such domain. Thus the conditional theorem supplies a starting domain for continuation, but does not establish the physical index pressure or its proposed entropy.

This note assembles the [uniform complex-core theorem](finite-beta-uniform-complex-core-32.md), the [global contour-access proof](finite-beta-complex-core-access-32.md), the [explicit transport construction](finite-beta-core-transport-constant-32.md), and the [leading-source parameter calculation](finite-beta-leading-source-domain-32.md). The exact physical reduction and the exclusion criterion are recorded below to keep the scope of the combined result explicit.

## Exact conditional object

Fix

\[
\alpha=\frac{2\pi}{5},\qquad
\zeta=e^{i\alpha},\qquad
q_N=\zeta e^{-\delta_N},\qquad
c_*N^{-A}\le\delta_N\le D/N,
\tag{1}
\]

where \(c_*,A,D>0\) are fixed and the collar is nonempty. It includes \(\delta_N=\beta/N^2\). Choose a fixed angular strip \(|\operatorname{Im}\theta|<\rho\), equivalently an annulus about the unit circle. Let \(h_N\) be holomorphic and uniformly bounded there. Let \(B\) be a bounded symmetric holomorphic function on the product strip, periodic in both angular variables. This global product domain includes mixed arguments with one variable near the complex core and one on the original real circle.

For a leading potential \(\phi\), define

\[
\begin{aligned}
\mathcal J_N(\phi,B;h_N)
={}&\frac1{N!}\int_{[-\pi,\pi]^N}
\det\left[\frac1{1-q_Ne^{i(\theta_i-\theta_j)}}\right]
\exp\left\{
N\sum_i\phi(\theta_i)+\sum_i h_N(\theta_i)
+\sum_{i<j}B(\theta_i,\theta_j)
\right\}\prod_i\frac{d\theta_i}{2\pi},\\
\mathcal F_N(\phi,B;h_N)
={}&(q_N;q_N)_Nq_N^{-N(N-1)/2}
\mathcal J_N(\phi,B;h_N).
\end{aligned}
\tag{2}
\]

For \(B=0\), \(\mathcal F_N\) is exactly the vacuum-normalized canonical Fredholm coefficient. With a pair bath, (2) is its exact finite-dimensional extension. Each variable has one contour differential; the determinant normalization is unchanged.

The factor \(q_N^{-N(N-1)/2}\) is essential even though its absolute logarithm is subquadratic: its phase is quadratic. Removing it leaves the scalar factor \((1-q_N)^{-N^2}\) in the local Cauchy formula. In contrast, with each logarithm chosen by radial continuation,

\[
\log(q_N;q_N)_N=O(N\log N)=o(N^2)
\tag{3}
\]

uniformly in the collar. The factors with fifth-divisible indices have polynomial lower bounds, and all other factors stay uniformly away from zero. At every physical \(q_N\), the canonical multiplier is nonzero. No finite-rank zero-free assertion is made on a \(q\)-disk containing \(\zeta\), where that multiplier vanishes.

## Open leading-source domain

For a fixed sufficiently large real \(g_*>0\), put

\[
\phi_*(\theta)=2g_*\cos\theta,
\qquad
\phi(\theta)=\phi_*(\theta)+v(\theta),
\tag{4}
\]

and use the weighted analytic space

\[
v(\theta)=\sum_{m\ge1}(u_me^{im\theta}+w_me^{-im\theta}),
\qquad
\|v\|_\rho=
\sum_{m\ge1}(|u_m|+|w_m|)e^{m\rho}.
\tag{5}
\]

The coefficients \(u_m,w_m\) are independent complex variables. Constants can also be added to \(v\); they shift the pressure by that constant. Let \(\|B\|_{\rho,\rho}\) denote the supremum norm on the product strip.

There are positive constants \(\varepsilon_v,\varepsilon_B\), independent of \(N\), such that the domain

\[
\mathcal D=
\{\|v\|_\rho<\varepsilon_v,
\ \|B\|_{\rho,\rho}<\varepsilon_B\}
\tag{6}
\]

has the following properties. The choices of \(g_*\), the radii, and the first admissible rank depend on the fixed analytic bound for \(h_N\), on the strip, and on the collar constants.

For every compact subdomain of \(\mathcal D\), \(\mathcal F_N\) is nonzero there for all sufficiently large \(N\). Compatible source-domain logarithms satisfy

\[
\frac1{N^2}\log\mathcal F_N(\phi,B;h_N)
\longrightarrow \Psi(\phi,B)
\tag{7}
\]

locally uniformly. The limit is holomorphic in the leading source and pair interaction together. It is independent of the uniformly bounded sequence \(h_N\).

Every fixed source or pair derivative converges locally uniformly. In particular, if \(\mu_{\phi,B}\) is the transported complex equilibrium functional of mass one, then

\[
D_\phi\Psi[\psi]=\mu_{\phi,B}[\psi],\qquad
D_B\Psi[J]=\frac12\mu_{\phi,B}^{\otimes2}[J].
\tag{8}
\]

The same conclusions hold for \(B_N\to B\) in the stated analytic norm, uniformly on compact source subdomains. The complete physical tail can therefore vary with the regulator.

In (5), every perturbation contributes \(N\sum_i v(\theta_i)\). It is an order-\(N^2\) change of action. Likewise, the entire pair bath contributes at order \(N^2\). Neither is being absorbed into the bounded one-body remainder.

## Proof mechanism and pressure

Choose a fixed real core interval \(I=[-a,a]\), with \(0<a<\alpha/4\), containing the reference equilibrium support strictly in its interior. Define the complete regular scalar kernel by

\[
\begin{aligned}
W_q(\theta,\eta)&=\log A_q(\theta-\eta),\\
A_q(x)&=
\frac{4\sin^2(x/2)}{x^2}
\frac{(1-q)^2}{(1-qe^{ix})(1-qe^{-ix})},
\qquad A_q(0)=1.
\end{aligned}
\tag{9}
\]

There is a fixed complex neighborhood of \(I\) on which both denominators stay uniformly separated from zero throughout a fixed disk about \(q=\zeta\). At \(q=\zeta\), \(A_\zeta(x)>0\) for real \(|x|\le2a\). The real reference is therefore a positive strongly confined logarithmic gas after removal of the explicit scalar phase.

The endpoint and Tricomi equations give a unique regular complex equilibrium for parameters in (6). Cumulative-density inversion supplies a holomorphic map \(T\), uniformly close to the identity on the whole fixed interval \(I\), pushing the fixed positive reference equilibrium \(\mu_*\) onto that complex equilibrium. The [transport note](finite-beta-core-transport-constant-32.md) provides fixed, rank-independent constants for this extension through both soft edges and out to the original core endpoints.

On the transported contour \(\Gamma=T(I)\), the exact complex Euler–Lagrange identity cancels the order-\(N\) linear fluctuation of the imaginary action. The coordinate Jacobian cancels the diagonal divided-difference term. What remains is a small analytic quadratic form in the centered empirical measure, together with a bounded linear statistic. Uniform real core correlation bounds and the phase estimate then give

\[
|\mathcal J_N(\Gamma)|
\ge c_{\rm core}\frac{Z_N^\Gamma}{N!},
\qquad c_{\rm core}>0,
\tag{10}
\]

where \(Z_N^\Gamma\) is the integral of the absolute value of the same core integrand. This is the finite-rank noncancellation input; a formal complex stationary measure alone would not imply (10).

The global access proof retains every exterior configuration. A two-stage Cauchy minor expansion removes only exterior rows and columns. The retained principal minor has no near-pole entries involving the removed variables. Its original interval can then be deformed to \(\Gamma\), with both endpoint connectors included exactly. The complete bath is split only for bounds, retaining its full interaction among the good variables. Near-pole costs are polynomial in the collar; each exterior or connector variable pays a strictly positive leading source gap. Hence

\[
\mathcal J_N(\mathbb T)
=\mathcal J_N(\Gamma)\,[1+O(e^{-cN})]
\tag{11}
\]

uniformly on a smaller domain. The absolute comparison preceding (11) is with \(Z_N^\Gamma\); (10) supplies the required relative signed estimate. No estimate on an unexpanded absolute full-circle complement is used.

To record the pressure without a moving logarithmic singularity, put

\[
\begin{aligned}
K_T(x,y)={}&
2\log\frac{T(x)-T(y)}{x-y}
+W_\zeta(T(x),T(y))+B(T(x),T(y)),\\
C_*={}&\iint\log|x-y|\,d\mu_*(x)d\mu_*(y).
\end{aligned}
\tag{12}
\]

All regular logarithms are continued from the real reference. Then

\[
\boxed{
\Psi(\phi,B)=
-\Log(1-\zeta)+\mu_*[\phi\circ T]
+C_*+\frac12\mu_*^{\otimes2}[K_T].}
\tag{13}
\]

The fixed real logarithmic energy is isolated in \(C_*\); all parameter-dependent terms are holomorphic. The real core partition asymptotic and (10) identify (13) with the actual integral logarithm. The global estimate (11) and the subquadratic canonical normalization then prove (7). Cauchy's formula on a smaller parameter ball proves derivative convergence and (8).

At \(v=B=0\), this agrees with the [fixed-real-source pressure](finite-beta-fixed-real-source-31.md):

\[
\Psi(2g\cos\theta,0)
=-\Log(1-\zeta)
+2g-\frac12\log(2g)-\frac34
+\frac{5+\sqrt5}{20g}+O(g^{-2})
\tag{14}
\]

as the real reference value \(g\to\infty\). The existence of the open domain is for one fixed reference, and does not assert a uniform continuation radius down to moderate \(g\).

## Complete Gaussian tail and exact physical reduction

For the original four fugacities, distinguish the scalar channel \(q=x_1\) from the angular nomes \(p=y\) and \(r=x_1x_2x_3/y\). The regular Gaussian covariance is

\[
c_m=
\frac{1-q^m}{m}
\left[1-
\frac{(1-x_2^m)(1-x_3^m)}
{(1-p^m)(1-r^m)}\right].
\tag{15}
\]

The factor \(1/m\) is already included in \(c_m\). In the benchmark collar these coefficients have uniform exponential decay. Choose a fixed finite head \(1\le m\le M\), and define

\[
\begin{aligned}
B_{M,N}(\theta,\eta)
&=\sum_{m>M}c_m
\left(e^{im(\theta-\eta)}+e^{-im(\theta-\eta)}\right),\\
C_{M,N}&=\sum_{m>M}c_m.
\end{aligned}
\tag{16}
\]

Every higher Gaussian mode has been integrated exactly. In particular,

\[
\sum_{m>M}c_mP_mP_{-m}
=N C_{M,N}+\sum_{i<j}B_{M,N}(\theta_i,\theta_j).
\tag{17}
\]

If \(|c_m|\le C e^{-\kappa m}\) uniformly, choose \(2\rho<\kappa\). Then

\[
\|B_{M,N}\|_{\rho,\rho}
\le2\sum_{m>M}|c_m|e^{2m\rho}
\le
\frac{2C e^{-(\kappa-2\rho)(M+1)}}
{1-e^{-(\kappa-2\rho)}}.
\tag{18}
\]

Taking \(M\) sufficiently large places the entire infinite tail inside the pair ball. This tail has not been dropped from the conditional integral.

Choose fixed positive \(d_m\), independent of the fugacities, and use head coordinates \(x_m,y_m\) with the original Gaussian cycle \(y_m=\overline{x_m}\). Set

\[
\phi_{x,y}(\theta)=
\sum_{m=1}^{M}
\left(\frac{c_m}{d_m}x_me^{im\theta}
+d_my_me^{-im\theta}\right).
\tag{19}
\]

The rare-field scaling is the original Gaussian coordinate \(\xi_m=Nx_m\). The exact full physical index is

\[
\boxed{
\mathcal I_N^{SU}
=\frac{I_1^{-1}}{(q_N;q_N)_N}
\left(\frac{N^2}{\pi}\right)^M
\int_{\mathbb C^M}
e^{-N^2\sum_m|x_m|^2}
e^{N C_{M,N}}
\mathcal F_N(\phi_{x,\overline x},B_{M,N};0)
\,d^{2M}x.}
\tag{20}
\]

Here \(I_1=e^{\sum_{m\ge1}c_m}/(1-q_N)\) is the exact rank-one factor. Formula (20) follows from the canonical identity and the convergent finite-rank Gaussian integration; it holds before any asymptotic replacement. The conditional object is a \(U(N)\) integral. The complete Gaussian average, followed by the displayed rank-one factor, restores the physical \(SU(N)\) observable. Replacing the conditional object itself by an \(SU(N)\) source integral would change (20).

For fixed \(M\), the explicit prefactors and diagonal term in (20) have subquadratic logarithms. However, the conditional theorem applies only to the preimage of (6), not to the whole Gaussian cycle. It therefore cannot be inserted uniformly into (20) without further contour and complement control.

## Outer stationary condition and obstruction

On the local conditional domain, complexify \(x,y\) independently. The limiting outer action is

\[
\mathcal A(x,y)=
\Psi(\phi_{x,y},B_M)-\sum_{m=1}^{M}x_my_m.
\tag{21}
\]

Let \(u_m=(c_m/d_m)x_m\) and \(w_m=d_my_m\) denote the total Laurent source coefficients in (19), including the first-mode center. Equation (8) gives the exact limiting stationary condition

\[
\boxed{
u_m=c_m\mu[e^{-im\theta}],\qquad
w_m=c_m\mu[e^{im\theta}].}
\tag{22}
\]

When \(c_m\ne0\), (21) can equivalently be written as \(\Psi-\sum_m u_mw_m/c_m\). There is no additional factor of \(m\). The Cartesian formulation remains regular if a coefficient vanishes.

The positive reference measure transported by \(T\) supplies a necessary geometric restriction. If its image is contained in

\[
|\Re\theta|\le a_1,\qquad |\Im\theta|\le\tau,
\qquad 2a_1<\pi/2,
\tag{23}
\]

then, writing \(R=\mu[e^{i\theta}]\mu[e^{-i\theta}]\),

\[
\Re R\ge\cos(2a_1),\qquad
|\Im R|\le\sin(2a_1)\sinh(2\tau),\qquad
|\mu[e^{\pm i\theta}]|\le e^\tau.
\tag{24}
\]

These follow by integrating \(\cos(\theta-\eta)\) against the positive product of the reference measures. If \(|u_1-g_*|,|w_1-g_*|\le\epsilon<g_*\), every outer stationary point must therefore satisfy

\[
\begin{aligned}
\operatorname{dist}_{2\pi}(2\arg c_1,0)
&\le2\arcsin(\epsilon/g_*)
+\arctan\!\big(\tan(2a_1)\sinh(2\tau)\big),\\
g_*-\epsilon&\le |c_1|e^\tau.
\end{aligned}
\tag{25}
\]

At the original benchmark,

\[
c_1(0)=3.426135947962322+1.415266519319636i,
\qquad \arg c_1(0)=0.391730709701981.
\tag{26}
\]

The [physical-head note and interval certificate](finite-beta-physical-head-domain-32.md) give a uniform strict phase separation across the original regulator collar. For example, any domain with \(a_1=\pi/10\), \(\tau=\epsilon=0.05\), and \(g_*\ge1\) has the right side of (25) below \(0.173\), while \(2\arg c_1\) is above \(0.576\) for \(0\le\delta\le0.21\). This geometric example is an exclusion test; it does not claim that the conditional construction has established that particular domain radius. A sufficiently small actual domain around the large real reference satisfies an even stronger separation. The amplitude bound also excludes sufficiently large \(g_*\).

Thus the new open domain does not itself contain a physical outer Gaussian saddle. Local uniform derivative convergence excludes sequences of finite-rank saddles in compact subsets with the same strict separation. Changing the Hubbard–Stratonovich balance or making a common radial gauge change preserves \(u_1w_1=c_1^2R\), so neither removes this obstruction.

The remaining problem is continuation to moderate complex first-mode strength and finite higher-mode sources, followed by control of the outer integration cycle and its signed complement. The present result proves a complete conditional complex domain with the full analytic tail and collar, while also locating precisely why that domain is not yet the physical rare-source asymptotic.
