# A mixed five-string cloud with a macroscopic core

Date: 2026-10-20. The interaction between a complete five-string and one core eigenvalue is an exact multiplicative finite difference, including the entire physical higher-mode source. On any cloud-center circle separated from the zeros and poles of its primitive, the cloud integral is an explicit positive factor times $1+O(N^{-1})$, uniformly for a macroscopic spectator core and bounded complex first-mode fields. The factor has logarithm $O(N\log N)$ on the balanced approach.

This extends [finite-beta-five-string-quotient.md](finite-beta-five-string-quotient.md) from an isolated five-string gas to a mixed residue stratum. It is a signed estimate after integrating the cloud with the core held fixed. It does not identify the contour incidence of the stratum, cover a contact at which the separation assumption fails, or give a relative estimate after an arbitrarily cancelling core integral. These new deductions await independent review.

## Physical primitive

Use the finite benchmark parameters

$$
\beta=\frac{\pi}{\sqrt{15}},\qquad
\zeta=e^{2\pi i/5},\qquad
t=\zeta e^{-\delta},\qquad
R=t^5=e^{-5\delta},\qquad
\delta=\frac{\beta}{N^2},
$$
$$
p=e^{-\beta-i\pi/5},\qquad
v=p\zeta^2e^{\delta/2},\qquad
h_m=1-\frac{(1-v^m)^2}{(1-p^m)^2},\qquad
g_m=(1-t^m)h_m.
\tag{1}
$$

For the physical conditional integral let $J=\{2,3,\ldots\}$. The choice $J=\{1,2,\ldots\}$ instead retains the full regular source without first-mode subtraction; all identities below hold for either choice.

Define, initially in its disk of convergence,

$$
H_{\delta,J}(x)
=\exp\left(\sum_{m\in J}\frac{h_mx^m}{m}\right).
\tag{2}
$$

For all modes its meromorphic continuation is

$$
H_{\delta,\mathrm{all}}(x)
=\prod_{k\ge0}
\left[
\frac{(1-p^{k+1}x)^2(1-v^2p^kx)}
{(1-vp^kx)^2(1-p^{k+2}x)}
\right]^{k+1}.
\tag{3}
$$

The conditional primitive is $H_{\delta,>1}(x)=e^{-h_1x}H_{\delta,\mathrm{all}}(x)$. The product converges normally on compact sets away from its indicated poles; its logarithmic tail is controlled by $\sum_k(k+1)|p|^k$. Cancellations among numerator and denominator factors are understood before discussing a zero or pole. Formula (3) follows by expanding $(1-p^m)^{-2}$ and is also the primitive of the pair product in [finite-beta-coupled-regular-source.md](finite-beta-coupled-regular-source.md).

The one-sided physical regular factor is exactly

$$
K_{\delta,J}(x)
=\frac{H_{\delta,J}(x)}{H_{\delta,J}(tx)}
=\exp\left(\sum_{m\in J}\frac{g_mx^m}{m}\right).
\tag{4}
$$

The first equality continues the second wherever the Fourier series itself no longer converges.

## Exact interaction with one spectator

Let the five-string be $\{u,tu,t^2u,t^3u,t^4u\}$, let $z$ be a core eigenvalue, and put $x=u/z$. The scalar cross-weight from the existing string formula is

$$
S_{5,1}(t;x)
=t^{-5}
\frac{(1-x)(1-t^4x)}
{(1-Rx)(1-t^{-1}x)}.
\tag{5}
$$

The regular cross-weight includes both orientations. Telescoping (4) gives

$$
\prod_{a=0}^4 K_{\delta,J}(t^ax)
=\frac{H_{\delta,J}(x)}{H_{\delta,J}(Rx)},
$$
$$
\prod_{a=0}^4 K_{\delta,J}(t^{-a}/x)
=\frac{H_{\delta,J}(t^{-4}/x)}{H_{\delta,J}(t/x)}.
\tag{6}
$$

Set

$$
D_\delta(x)=\frac{1-x}{1-t^{-1}x},\qquad
A_{\delta,J}(x)
=D_\delta(x)\frac{H_{\delta,J}(x)}{H_{\delta,J}(t/x)}.
\tag{7}
$$

Since $Rt^{-1}=t^4$ and $t/R=t^{-4}$, the complete scalar-plus-regular cross-weight is

$$
\boxed{
B_{\delta,J}(x)
=t^{-5}\frac{A_{\delta,J}(x)}{A_{\delta,J}(Rx)}.}
\tag{8}
$$

This is a meromorphic identity at the actual positive regulator. It keeps all modes, the finite scalar prefactor, and every core interaction. It makes the cancellation at $R=1$ explicit, but does not discard the nearby zero and pole pairs at $R<1$.

## Separated center circle

Let the core have $K$ eigenvalues $\mathbf z=(z_1,\ldots,z_K)$ and the cloud have $M$ five-strings, with $K+5M\le N$. Write their centers as

$$
u_i=\rho w_i,\qquad |w_i|=1,
\tag{9}
$$

where $\rho$ stays in a fixed compact subset of $(0,\infty)$. Fix $\eta>0$. Assume that, uniformly over the allowed core configurations and all sufficiently large $N$,

$$
w\longmapsto A_{\delta,J}(\rho w/z_j)
\tag{10}
$$

is holomorphic and nonzero on the closed annulus $e^{-\eta}\le|w|\le e^\eta$, with its modulus and reciprocal bounded by a common constant. The core itself may be macroscopic. Condition (10) only controls the core-cloud interaction; the core's internal factors need not satisfy a positivity assumption.

Let $\nu_j$ be the integer winding of (10) along the unit circle. The separation assumption bounds $|\nu_j|$ uniformly. On a slightly smaller annulus there is a Laurent expansion

$$
A_{\delta,J}(\rho w/z_j)
=c_jw^{\nu_j}e^{f_j(w)},\qquad
f_j(w)=\sum_{m\ne0}f_{j,m}w^m,
\tag{11}
$$

with uniformly exponentially decaying coefficients. One construction integrates the logarithmic derivative after subtracting $\nu_j/w$; its vanishing period makes the primitive single-valued. Normalizing the constant Laurent coefficient to zero fixes $c_j$.

Equation (8) becomes

$$
B_{\delta,J}(\rho w/z_j)
=R^{-(1+\nu_j)}
\exp[f_j(w)-f_j(Rw)].
\tag{12}
$$

The constant factor is positive real. It is determined by winding, not by an arbitrary branch of a logarithm. For some fixed $\eta'>0$ the nonconstant coefficients satisfy

$$
\sum_{m\ne0}
e^{\eta'|m|}
\left|(1-R^m)f_{j,m}\right|
\le C\delta.
\tag{13}
$$

Indeed, $|1-e^{-5m\delta}|\le5|m|\delta e^{5|m|\delta}$, and the exponential coefficient decay absorbs the extra factor for sufficiently small $\delta$.

Multiplying over the core and cloud gives the exact expression

$$
\prod_{i=1}^M\prod_{j=1}^K B_{\delta,J}(\rho w_i/z_j)
=R^{-M(K+\sum_j\nu_j)}
\exp\left(\sum_{m\ne0}d_m p_m(\mathbf w)\right),
$$
$$
d_m=(1-R^m)\sum_{j=1}^K f_{j,m},\qquad
\sum_{m\ne0}e^{\eta'|m|}|d_m|\le CK\delta.
\tag{14}
$$

Thus the nonconstant field induced by a macroscopic core is $O(N^{-1})$ per cloud eigenvalue.

## Signed cloud estimate

Let $\mathbb E_{M,R}$ be the positive scalar probability measure at rank $M$ and real fugacity $R$, as in [finite-beta-five-string-quotient.md](finite-beta-five-string-quotient.md). The scalar weight of the cloud alone has integral

$$
Z_{M,\delta}=\frac{t^{-10M^2}}{(R;R)_M}>0.
\tag{15}
$$

Retain the original first-mode field $Nc(P_1+P_{-1})$, where $c$ ranges over a fixed compact subset of $\mathbb C$. Its cloud part is

$$
X_1=a_Np_1+b_Np_{-1},
$$
$$
a_N=Nc\rho A_5(t),\qquad
b_N=Nc\rho^{-1}t^{-4}A_5(t),\qquad
A_5(t)=\frac{1-R}{1-t},
\tag{16}
$$

so $|a_N|+|b_N|\le CN\delta$. Combine it with the nonconstant spectator field:

$$
X=X_1+\sum_{m\ne0}d_mp_m
=\sum_{m\ne0}q_mp_m,\qquad
\sum_{m\ne0}|q_m|\le CN\delta.
\tag{17}
$$

Rotational invariance gives $\mathbb E X=0$. It also removes every mixed covariance with unequal Fourier degrees. Using the canonical scalar variance $\mathbb E|p_m|^2\le M$,

$$
\mathbb E|X|^2
=\sum_{m\ne0}|q_m|^2\mathbb E|p_m|^2
\le CMN^2\delta^2=O(N^{-1}).
\tag{18}
$$

Moreover $|X|\le CMN\delta=O(1)$. Therefore

$$
\left|\mathbb E e^X-1\right|
\le\frac12e^{\sup|X|}\mathbb E|X|^2
=O(N^{-1}).
\tag{19}
$$

The cloud's internal physical regular source, including every diagonal term, is

$$
T=\sum_{m\in J}
\frac{g_mA_5(t^m)A_5(t^{-m})}{m}|p_m|^2.
\tag{20}
$$

The all-mode estimate already proved in the five-string quotient note gives

$$
\sup|T|\le CM^2\delta^2,\qquad
\mathbb E|T|\le CM\delta^2=O(N^{-3}).
\tag{21}
$$

The common radius $\rho$ cancels from (20). Hence

$$
\mathbb E e^{X+T}
=\mathbb E e^X+O(N^{-3})
=1+O(N^{-1}).
\tag{22}
$$

Let $\mathcal F_{M,N}(\mathbf z)$ denote integration of the cloud variables with coefficient $1/M!$, including the cloud scalar weight, its internal physical source, its original first-mode field, and every scalar and regular cross-interaction with the fixed core. It excludes the core's own scalar weight and source. Combining (14)–(22) proves

$$
\boxed{
\mathcal F_{M,N}(\mathbf z)
=\frac{t^{-10M^2}}{(R;R)_M}
R^{-M(K+\sum_{j=1}^K\nu_j)}
\left[1+O(N^{-1})\right].}
\tag{23}
$$

The error is uniform over all separated core configurations in (10), $K+5M\le N$, and bounded complex $c$. In particular, the leading factor is positive; the fiber's phase tends uniformly to zero. Because $|\nu_j|\le C$,

$$
\log\left[
\frac{t^{-10M^2}}{(R;R)_M}
R^{-M(K+\sum_j\nu_j)}
\right]
=O(N\log N).
\tag{24}
$$

A separated five-string cloud cannot supply an additional order-$N^2$ action while the core is held fixed.

## A concrete nested chamber

A sufficient condition with no winding bookkeeping is

$$
\boxed{
\rho e^\eta\le |z_j|
\le\rho e^{\beta-\eta},
\qquad 0<2\eta<\beta.}
\tag{25}
$$

For all sufficiently large $N$, a fixed smaller collar satisfies (10) and $\nu_j=0$. Indeed, $|x|<1$ and $|t^{-1}x|<1$ keep the scalar factor $D_\delta(x)$ nonzero and analytic, while both $H_{\delta,J}(x)$ and $H_{\delta,J}(t/x)$ are given by convergent exponential series with a uniform margin. Each has a single-valued logarithm there.

In this chamber (23) reduces to

$$
\boxed{
\mathcal F_{M,N}(\mathbf z)
=\frac{t^{-10M^2}R^{-MK}}{(R;R)_M}
\left[1+O(N^{-1})\right].}
\tag{26}
$$

There is an exact scalar-only identity beneath this estimate. If the first-mode field and regular source are both absent, then $S_{5,1}(t;\rho w/z_j)/t^{-5}$ is holomorphic in a disk larger than the unit disk, with constant coefficient one. The product over all cloud centers has only nonnegative total cloud degree. Rotational invariance annihilates every positive degree, so

$$
\boxed{
\mathbb E_{M,R}
\prod_{i,j}S_{5,1}(t;\rho w_i/z_j)
=R^{-MK}.}
\tag{27}
$$

Thus the scalar spectator interaction is integrated exactly before the weak complex fields are added.

Condition (25) requires the core's radial span to be less than $\beta$ with a fixed margin. The more general meromorphic collar condition (10) can apply outside that Fourier chamber, but does not follow from the broader span bound $S<2\beta$ used by the contact-local contour.

## Core integration and contact

Suppose the winding sum is constant on a chosen core cycle, let $C_{M,N}$ be the positive prefactor in (23), and let $d\mu_K$ be the complete signed core integrand, retaining its rank-$K$ scalar weight, original field $Nc$, and full physical regular source. Then

$$
\left|
\int \mathcal F_{M,N}\,d\mu_K
-C_{M,N}\int d\mu_K
\right|
\le
\frac{C\,C_{M,N}}N\|\mu_K\|_{\mathrm{TV}}.
\tag{28}
$$

A bounded core ratio $\|\mu_K\|_{\mathrm{TV}}/|\int d\mu_K|$, for example from a fixed phase sector, converts (28) into an integrated relative $1+O(N^{-1})$ estimate. More generally a ratio $o(N)$ gives a relative $1+o(1)$ estimate. No such bound is assumed or proved here. Uniform pointwise relative control cannot by itself be passed through an arbitrarily cancelling core integral.

At a contact, the annular collar in (10) can encounter a zero or pole of $A_{\delta,J}$. Its multiplicative difference in (8) then has a nearby zero and pole separated by the factor $R=1-O(N^{-2})$. The logarithmic field bound (13) is no longer uniform, and the winding can change when the contact is crossed. Those changes require the corresponding residue cycles; a fixed-separation estimate cannot delete them.

## Local contact residue

The finite-difference form also fixes the local residue when a collar boundary is crossed. Let $a\ne0$ be an isolated zero or pole of $A_{\delta,J}$ of order $r$, and let $\chi(x)$ be the remaining holomorphic test factor. All derivatives below act on this complete test factor, including any spectator source.

First suppose

$$
A_{\delta,J}(x)=(x-a)^{-r}G(x),
\tag{29}
$$

where $G$ is holomorphic and nonzero near $a$. Set

$$
\Phi(x)=\frac{G(x)}{G(Rx)}\frac{\chi(x)}x.
\tag{30}
$$

The pole of the fused ratio is at $x=a$, and the binomial expansion gives the exact logarithmic residue

$$
\boxed{
\mathop{\rm Res}_{x=a}
B_{\delta,J}(x)\chi(x)\frac{dx}{x}
=t^{-5}R^r
\sum_{j=1}^r
\binom rj
\left[-\frac{a(1-R)}R\right]^j
\frac{\Phi^{(j-1)}(a)}{(j-1)!}.}
\tag{31}
$$

If instead $A_{\delta,J}(x)=(x-a)^rG(x)$, the fused pole is at $b=a/R$. With the same definition (30),

$$
\boxed{
\mathop{\rm Res}_{x=b}
B_{\delta,J}(x)\chi(x)\frac{dx}{x}
=t^{-5}R^{-r}
\sum_{j=1}^r
\binom rj
[b(1-R)]^j
\frac{\Phi^{(j-1)}(b)}{(j-1)!}.}
\tag{32}
$$

Thus an order-$r$ primitive contact produces a differential operator of order at most $r-1$, whose $j$th displayed coefficient is $O(\delta^j)$ for contact locations in a fixed compact subset of $\mathbb C^\times$. These factors arise after the complete five-string cancellation; they are not estimates for an unfused physical pair residue.

For any fixed small $\varepsilon>0$ and sufficiently small $\delta$, the primitive zeros and poles in the radial band $e^{-2\beta+\varepsilon}<|x|<e^{2\beta-\varepsilon}$ are the scalar simple zero and pole at $1,t$, and the nearest regular double zeros at $p^{-1},tv$ and double poles at $v^{-1},tp$. This follows directly from (3) and (7). The conditional exponential multiplier introduces no further zeros or poles. Hence the relevant operators in this band have order zero or one.

The small coefficients in (31)–(32) do not alone bound a dense contact component. The remaining factor can contain cloud scalar poles $u_i=Ru_j$. Near a captured cluster these poles and their derivatives can supply inverse powers of $\delta$, so they cannot be treated as uniformly bounded spectators in either residue formula. The separated fiber theorem controls the region where this compensation is excluded; the contact boundary requires a joint treatment of the capture operators and the interacting cloud.

The signed-contact problem exposed by [finite-beta-contact-local-cycle.md](finite-beta-contact-local-cycle.md) is therefore reduced, for this class of mixed strata, to control of these shrinking collars and of the remaining signed core integral. The full higher-mode source and macroscopic spectator count are already retained in (23); neither needs to be replaced by a scalar-only approximation.
