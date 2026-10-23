# Physical Gaussian head and the conditional source domain

Date: 2026-10-23. A sufficiently small complex neighborhood of a large positive real conditional source contains no stationary point of the physical outer Gaussian integral. This follows from a phase constraint, not merely from the fact that the physical first-mode coefficient has bounded modulus. The constraint survives every Hubbard–Stratonovich balance, common radial gauge change, and finite-head choice, with the full higher-mode interaction retained.

The result is conditional only on the geometric conclusion supplied by the local conditional theorem: its limiting equilibrium is the pushforward of a positive probability measure under a holomorphic transport close to the real core interval. Under that conclusion, the exclusion below is an exact necessary condition for an outer saddle. It neither rules out other physical saddles nor proves a physical-index asymptotic.

The exact Gaussian reduction is from [rare-mode localization](replica-rare-mode-localization-30.md). The positive-real conditional starting theorem is [the fixed-source result](finite-beta-fixed-real-source-31.md). The current local extension allows a small analytic pair interaction and a small leading complex one-body perturbation. That pair interaction is essential here: it is of order $N^2$, and cannot be identified with the bounded one-body remainder in the earlier theorem.

## Exact holomorphic stationary equation

For the original four fugacities set

\[
Q=x_1,\qquad p=y,\qquad q_{\rm ang}=x_1x_2x_3/y,
\]
\[
c_m=\frac{1-Q^m}{m}
\left[1-\frac{(1-x_2^m)(1-x_3^m)}
{(1-p^m)(1-q_{\rm ang}^m)}\right].
\tag{1}
\]

Fix a finite head $1\le m\le M$. Integrate every higher Gaussian mode exactly and define

\[
\begin{aligned}
Z_{N,M}(u,w)=\int_{U(N)}\exp\bigg\{&
\sum_{m\ge1}\frac{Q^m}{m}P_mP_{-m}
+\sum_{m>M}c_mP_mP_{-m}\\
&+N\sum_{m\le M}(u_mP_m+w_mP_{-m})\bigg\}\,dU.
\end{aligned}
\tag{2}
\]

This is a $U(N)$ conditional integral. The full Gaussian average restores the original $SU(N)$ observable with the exact source-independent factor $I_1^{-1}$; changing the conditional integral to $SU(N)$ would change the head dependence.

Choose fixed nonzero $d_m$, independent of the fugacities, and complexify the two Cartesian head coordinates into independent variables $h_m,k_m$. Put

\[
u_m=(c_m/d_m)h_m,\qquad w_m=d_mk_m.
\tag{3}
\]

On any zero-free conditional domain define

\[
\Psi_{N,M}=N^{-2}\log Z_{N,M},\qquad
\mathcal A_{N,M}=-\sum_{m\le M}h_mk_m+\Psi_{N,M}(u,w).
\tag{4}
\]

The original Gaussian cycle is $k_m=\overline h_m$. The stationary equations concern its holomorphic complexification, and are not a maximization of the integrand's modulus. Exactly,

\[
\partial_{u_m}\Psi_{N,M}=\mu_{m,N},\qquad
\partial_{w_m}\Psi_{N,M}=\mu_{-m,N},\qquad
\mu_{m,N}=N^{-1}\langle P_m\rangle_{u,w}.
\tag{5}
\]

Consequently every stationary point obeys

\[
k_m=(c_m/d_m)\mu_{m,N},\qquad
h_m=d_m\mu_{-m,N},
\]
\[
\boxed{\quad u_m=c_m\mu_{-m,N},\qquad
w_m=c_m\mu_{m,N}.\quad}
\tag{6}
\]

The Cartesian form remains holomorphic at zeros of $c_m$. When $c_m\ne0$, the same action can be written as

\[
\mathcal A_{N,M}=\Psi_{N,M}-\sum_{m\le M}\frac{u_mw_m}{c_m}.
\tag{7}
\]

If the conditional logarithm converges locally uniformly and holomorphically, its derivatives converge by the Cauchy formula. Thus every sequence of outer saddles contained in a compact subset of that domain has a limiting solution

\[
u_m=c_m\mu_{-m},\qquad w_m=c_m\mu_m.
\tag{8}
\]

All moments in (5)–(8) belong to the conditional model with the complete deterministic interaction in (2). No small-tail omission appears in the derivation.

## Invariant under a source-coordinate change

Changing $d_m$ changes the auxiliary coordinates, but does not change (6). A common gauge-coordinate change $z=a\widetilde z$ sends

\[
u_m\longmapsto a^mu_m,\qquad
w_m\longmapsto a^{-m}w_m.
\tag{9}
\]

Therefore $u_mw_m$, and in particular the first-mode strength

\[
g^2=u_1w_1=c_1^2\mu_1\mu_{-1},
\tag{10}
\]

are unchanged. A common radial homotopy keeps every pair ratio fixed, so it does not cross pair divisors. It can balance the first two Laurent coefficients when they are nonzero, but cannot change the resulting $g^2$. This statement makes no claim about independent deformations of the individual gauge circles.

For a reflection-symmetric first-mode saddle, $u_1=w_1=g$, and the Gaussian radial coordinate is $y=g^2/c_1$. Reparameterizing or rotating its contour does not change the stationary value of $g$. Finite Cartesian Gaussian shifts can place such a candidate on an auxiliary contour, as in [the two-mode analysis](finite-beta-two-mode-resummation.md); they do not supply its conditional asymptotic or its contribution to the original integral.

## Geometric moment bound

Suppose the conditional limiting equilibrium is the pushforward of a positive probability measure $\nu$ by a contour $\theta=\chi(x)$ satisfying

\[
|\operatorname{Re}\chi(x)|\le a,\qquad
|\operatorname{Im}\chi(x)|\le\tau.
\tag{11}
\]

Here $a$ denotes a containing rectangle after transport; for a reference interval of half-width $a_0$, one may take $a=a_0+\|\chi-\mathrm{id}\|_\infty$. Define

\[
\mu_m=\int e^{im\chi(x)}d\nu(x),\qquad
R_m=\mu_m\mu_{-m}.
\]

Symmetrizing the two integration variables gives the exact identity

\[
R_m=\iint\cos\big(m[\chi(x)-\chi(y)]\big)
d\nu(x)d\nu(y).
\tag{12}
\]

For $2ma<\pi/2$, positivity of $\nu$ yields

\[
\boxed{\begin{aligned}
|\mu_{\pm m}|&\le e^{m\tau},\\
\operatorname{Re}R_m&\ge\cos(2ma)>0,\\
|\operatorname{Im}R_m|&\le\sin(2ma)\sinh(2m\tau).
\end{aligned}}
\tag{13}
\]

Indeed $\operatorname{Re}\cos(A+iB)=\cos A\cosh B$, while the imaginary part has modulus $|\sin A\sinh B|$. Both bounds hold pointwise on the containing rectangle. The positive pushforward property, rather than positivity of a complex density relative to straight-line measure, is what permits integration of these inequalities.

In particular,

\[
|\arg R_1|\le
\omega(a,\tau):=\arctan\big(\tan(2a)\sinh(2\tau)\big).
\tag{14}
\]

No reflection symmetry is required. The transport premise and these bounds were independently checked against the local conditional construction.

## Exclusion of the physical head

Consider a complex conditional domain centered at the positive real first-mode source $g_0$, with

\[
|u_1-g_0|\le\varepsilon,\qquad
|w_1-g_0|\le\varepsilon<g_0.
\tag{15}
\]

Every number in this disk has argument at most $\arcsin(\varepsilon/g_0)$ in modulus. Equations (8), (10), and (14) therefore give the necessary phase condition

\[
\boxed{\quad
\operatorname{dist}_{2\pi}(2\arg c_1,0)
\le 2\arcsin(\varepsilon/g_0)+\omega(a,\tau).
\quad}
\tag{16}
\]

Failure of (16) excludes a limiting outer Gaussian saddle in this domain. The independent amplitude condition is

\[
\boxed{\quad g_0-\varepsilon\le |c_1|e^\tau.\quad}
\tag{17}
\]

These inequalities are unchanged by Hubbard–Stratonovich balancing or a common radial gauge change. With a strict margin and locally uniform holomorphic conditional asymptotics, they also exclude finite-$N$ outer saddles in compact subsets for all sufficiently large $N$.

There is a second obstruction when $M\ge2$. From (8) and (13), for $4a<\pi/2$,

\[
|u_2|+|w_2|\ge2\sqrt{|u_2w_2|}
\ge2|c_2|\sqrt{\cos(4a)}.
\tag{18}
\]

Thus a perturbation norm controlling the sum of the two second-mode Laurent coefficients must accommodate this nonzero size. Enlarging only the allowed first-mode phase is insufficient. If $M=1$, the same nonzero physical coefficient remains in the deterministic pair interaction instead; changing the head cutoff cannot make both occurrences disappear.

## Physical collar certificate

At the benchmark retain

\[
\beta=\pi/\sqrt{15},\quad
\zeta=e^{2\pi i/5},\quad
p=e^{-\beta-i\pi/5},\quad
t=\zeta e^{-\delta},\quad
v=p\zeta^2e^{\delta/2},
\]
\[
c_m(\delta)=\frac{1-t^m}{m}
\left[1-\frac{(1-v^m)^2}{(1-p^m)^2}\right].
\tag{19}
\]

The limiting values are

\[
\begin{aligned}
c_1(0)&=3.426135947962322+1.415266519319636i,\\
|c_1(0)|&=3.706937665327919,\qquad
\arg c_1(0)=0.391730709701981,\\
c_2(0)&=-0.325547098569384+0.393241299164213i.
\end{aligned}
\tag{20}
\]

Take the concrete containing rectangle and source tolerances

\[
a=\pi/10,\qquad \tau=\varepsilon=1/20,\qquad g_0\ge1.
\tag{21}
\]

The [interval arithmetic script](finite-beta-physical-head-domain-32.py) verifies

\[
2\arcsin(\varepsilon/g_0)+\omega(a,\tau)<0.173,
\tag{22}
\]

whereas uniformly for the entire collar $0\le\delta\le0.21$,

\[
0.576<2\arg c_1(\delta)<1.216.
\tag{23}
\]

Since $\beta<0.84$, this collar includes the original $\delta_N=\beta/N^2$ for every $N\ge2$. The strict phase mismatch is already present at the physical finite-regulator coefficients; its use to exclude finite-$N$ saddles requires the conditional asymptotic stated after (17), rather than a positivity assertion about finite-$N$ signed expectations.

The same interval calculation gives

\[
|c_1(\delta)|e^{1/20}<4.55,
\qquad
2|c_2(\delta)|\sqrt{\cos(2\pi/5)}>0.367
\tag{24}
\]

throughout this collar. At $\delta=0$ the corresponding quantities are $3.8969964236\ldots$ and $0.5675769396\ldots$. Consequently a sufficiently large real-source center also fails (17), and a sufficiently small second-mode perturbation fails (18). The numerical rectangle in (21) is an exclusion criterion for any conditional domain with that geometry; it does not assert that the local theorem has already proved that particular domain size.

Run the certificate with

```sh
uv run --with mpmath python research/n4-sym-index-dressed-entropy/work/finite-beta-physical-head-domain-32.py
```

Equations (16)–(18) also apply directly to the full four-fugacity coefficient (1). Their strict inequalities persist in an open neighborhood of the benchmark, including independent phase variations for which the conditional construction and coefficient decay remain uniform. No fifth-divisible-mode cancellation is used.

## Required continuation

The existing full-source triangular candidate has

\[
g_{\triangle}
=c_1\left[\frac{2\sinh(\log p/2)}{\log p}\right]^2
=3.36964768004823+1.73842880994353i,
\tag{25}
\]

so $|g_{\triangle}|=3.7916566584\ldots$ and $\arg g_{\triangle}=0.4762930104\ldots$. Its self-consistent first moment is explicit, but [the full-source calculation](finite-beta-full-source-critical-core.md) and [its Gaussian domain audit](finite-beta-full-source-gaussian-domain.md) do not prove that this singular candidate is a contributing physical saddle. Its internal vector-zero geometry is outside the smooth near-real core covered here.

The conditional result therefore needs continuation to moderate complex first-mode strength, finite higher-head coefficients, and the corresponding critical geometry before it can evaluate the physical rare-Gaussian integral. A legal auxiliary contour shift or a different Gaussian balance does not supply that continuation. A complete solution must then control the complementary outer contour and the signed contribution of the continued saddle. The present deduction establishes a quantitative separation between the available local conditional theorem and that required target, with every physical source mode retained.
