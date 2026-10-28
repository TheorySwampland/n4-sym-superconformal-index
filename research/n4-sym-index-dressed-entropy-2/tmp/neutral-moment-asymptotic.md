# Actual macroscopic neutral moment at a physical endpoint

Date: 2026-10-28. Twelfth analytic batch. Status: the actual neutral coefficient at every degree \(k/N^2\to\kappa\) in a nonzero macroscopic interval has an exact ordinary signed pressure on a positive physical fugacity family. More strongly, the entire retained finite band has an exact strictly negative signed pressure there, with its complete upper degree range included. This is an endpoint theorem for the original full-source gauge integral. It does not estimate the complete four-phase coefficient integral, and it gives no original coefficient-window rate. New derivations await independent review.

The unit entry and eleventh continuation were read in full. The [previous finite-band construction](../work/filter-partition-pressure.md) and [conditional source theorem](filter-frame-wall.md) are inputs. The proof below does not differentiate an \(O(e^{-cN})\) error a number of times proportional to \(N^2\), and does not replace the retained band by a new center packet. The Markdown style skill is applied. No numerical scan, unchanged-proof review, report edit, or commit is performed.

## Result

Keep

\[
S_N(X,U)=\sum_{m\ge1}\frac{f_m(X)}m
\bigl(p_m(U)p_{-m}(U)-1\bigr),\qquad q=xuv/p,
\]
\[
f=1-\frac{(1-x)(1-u)(1-v)}{(1-p)(1-q)}.
\tag{1}
\]

For the fixed all-mode filter of the previous batch, write

\[
a_m=\Lambda\mathfrak q^m,\qquad 0<\mathfrak q<1,
\qquad
Q_N(U)=\sum_{m\ge1}\frac{a_m}{m}|p_m(U)|^2,
\]
\[
H_{N,k}(X)
=\int_{SU(N)}e^{S_N(X,U)}
e^{-Q_N(U)}\frac{Q_N(U)^k}{k!}\,dU.
\tag{2}
\]

These are the actual neutral-insertion coefficients, with every physical and filter mode retained.

Evaluate them on the genuine positive physical family

\[
X_r:\qquad x=u=v=r,\qquad p=q=r^{3/2},
\qquad 0<r<1.
\tag{3}
\]

Put

\[
c_m(r)=1-f_m(X_r)
=\frac{(1-r^m)^3}{(1-r^{3m/2})^2},
\qquad
D_1=a_1+c_1(r),
\]
\[
\zeta_*=\frac{D_1}{a_1}>1,
\qquad
\lambda_*=\frac{a_1}{D_1}<1,
\qquad
\kappa_{\rm fs}=\frac{D_1}{4}.
\tag{4}
\]

For every sequence of nonnegative integer degrees with
\(k_N/N^2\to\kappa\), where \(0<\kappa<\kappa_{\rm fs}\),

\[
\boxed{
\lim_{N\to\infty}\frac1{N^2}\log H_{N,k_N}(X_r)
=\kappa\log\lambda_*
=-\kappa\log\left(1+\frac{c_1(r)}{a_1}\right)<0.}
\tag{5}
\]

The limit is through every integer rank. The integral in (2) is strictly positive at (3), so its ordinary signed pressure is well defined. No modulus is substituted into an integral at another physical phase.

There is also a complete-band statement. Let \(0<\nu<\kappa_{\rm fs}\) and \(\Theta>\nu\) be fixed, with no upper restriction on \(\Theta\). Then

\[
\boxed{
\lim_{N\to\infty}\frac1{N^2}
\log\!\left[
\sum_{\nu N^2<k\le\Theta N^2}H_{N,k}(X_r)
\right]
=\nu\log\lambda_*<0.}
\tag{6}
\]

The same result holds when the complete infinite upper tail
\(k>\nu N^2\) replaces the finite upper endpoint. Thus every degree above the lower endpoint is included in the upper estimate; no unknown macroscopic \(k\)-range is omitted.

For the actual retained band of the eleventh batch, take \(\nu=B/100\). On its second physical torus's positive endpoint \(r=e^{-1/(10M)}\), the full retained band's exact ordinary pressure is

\[
\boxed{
-\nu
\log\left[
1+\frac{(1-e^{-1/(10M)})^3}
{\Lambda e^{-1/(20M)}(1-e^{-3/(20M)})^2}
\right]<0.}
\tag{7}
\]

The same formula applies to the larger lower cutoff supplied by the twelfth-batch charge estimate,

\[
\nu_{\rm ch}
=\frac{3\Lambda S_B^3}{2560(1+2B)^2}.
\tag{8}
\]

Indeed \(S_B<1/2\), \(1+2B>1\), and \(\mathfrak q>1/2\) imply

\[
\frac{\nu_{\rm ch}}{a_1}
=\frac{3S_B^3}{2560(1+2B)^2\mathfrak q}
<\frac3{10240}<\frac14,
\]

so \(\nu_{\rm ch}<\kappa_{\rm fs}\). This merely checks applicability of (6); the original-charge ceiling used to choose (8) belongs to the parent route.

The added-one pressure of either complete band is zero. Formula (7) concerns the entire actual band current at this endpoint; it is not the pressure of a selected high-rate auxiliary packet.

## Why the first trace mode controls this endpoint

For \(0<t<1\), set

\[
c(t)=\frac{(1-t)^3}{(1-t^{3/2})^2}.
\]

Its logarithmic derivative is

\[
\frac{c'(t)}{c(t)}
=-\frac3{1-t}+\frac{3\sqrt t}{1-t^{3/2}}
=\frac{3(\sqrt t-1)}
{(1-t)(1-t^{3/2})}<0.
\tag{9}
\]

Since \(r^m\) decreases with \(m\), \(c_m(r)\) strictly increases, while \(a_m\) strictly decreases. Hence

\[
0<c_1<c_2<\cdots<1,\qquad
0<f_m(X_r)<1,
\]
\[
\boxed{
\frac{c_m(r)}{a_m}>
\frac{c_1(r)}{a_1}\quad(m\ge2).}
\tag{10}
\]

The first original trace mode is the unique minimum of the ratio in (10). This is an exact all-mode inequality, not a finite-mode check.

## Full upper bound at every insertion degree

Use the exact neutral marker

\[
H_N(s;X_r)
=\sum_{k\ge0}s^k H_{N,k}(X_r)
=e^{-\Gamma_r}
\int_{SU(N)}
\exp\left[
\sum_{m\ge1}\frac{g_m(s)}m|p_m|^2
\right]dU,
\tag{11}
\]

where

\[
\Gamma_r=\sum_{m\ge1}\frac{f_m(X_r)}m,
\qquad
g_m(s)=f_m(X_r)+a_m(s-1).
\]

For any fixed real \(s\) satisfying

\[
1<s<\zeta_*=1+\frac{c_1}{a_1},
\tag{12}
\]

equation (10) gives

\[
0<g_m(s)<1
\quad\text{for every }m,\qquad
\sum_m g_m(s)<\infty.
\tag{13}
\]

Because the source in (11) is invariant under a common gauge rotation, its normalized SU integral equals its normalized U integral exactly. There is no extra U(1) theory or omitted SU subtraction.

For completeness, the finite-rank Schur bound gives

\[
\int_{U(N)}
\exp\left[
\sum_m(\xi_mp_m+\overline{\xi_m}p_{-m})
\right]dU
\le \exp\left[\sum_m m|\xi_m|^2\right].
\tag{14}
\]

Indeed the left side is a sum of \(|s_\lambda|^2\) restricted to partitions with at most \(N\) rows, while the unrestricted Cauchy sum is the right side. Apply (14) to independent centered complex Gaussians of variance \(g_m(s)/m\). Their exact Gaussian identity generates the double traces in (11). Integrating the right side of (14) gives

\[
\boxed{
0<H_N(s;X_r)
\le e^{-\Gamma_r}
\prod_{m\ge1}(1-g_m(s))^{-1}
=:C_s<\infty.}
\tag{15}
\]

The product is normally convergent at each fixed \(s\) in (12). One can first use finitely many modes and then pass to the full expression by monotone convergence in the gauge integral. Every mode of the original source is included in the final expression.

At the physical endpoint (3), each \(H_{N,k}\) is nonnegative. Therefore the bound (15) implies, simultaneously for every \(N\) and every degree,

\[
H_{N,k}(X_r)\le C_s s^{-k},
\]
\[
\boxed{
\sum_{k\ge K}H_{N,k}(X_r)\le C_s s^{-K}.}
\tag{16}
\]

The second inequality uses the entire sum in (11), not a separate bound multiplied by the number of degrees. For \(k_N/N^2\to\kappa\), or \(K_N/N^2\to\nu\), it gives the respective upper rate \(-\kappa\log s\) or \(-\nu\log s\). Taking \(s\uparrow\zeta_*\) after the all-rank limit proves the upper halves of (5) and (6), including the complete upper tail.

The rank-independent product in (15) may diverge as \(s\uparrow\zeta_*\). Its divergence does not alter the argument because \(s\) is fixed before \(N\to\infty\). No finite-rank pole is crossed and no stable-product residue is used.

## Lower bound from an actual positive gauge density

Fix \(0<\kappa<\kappa_{\rm fs}\) and set

\[
\sigma^2=\frac{\kappa}{D_1},
\qquad 0<\sigma<1/2.
\]

Use the strictly positive analytic density

\[
\rho_\sigma(\theta)
=\frac{1+2\sigma\cos\theta}{2\pi}.
\tag{17}
\]

Its moments are

\[
s_1=\sigma,\qquad s_m=0\quad(m\ge2).
\tag{18}
\]

Place the \(N\) eigenangles in boxes of polynomially small width around quantiles of (17). The density has a fixed positive lower bound, so neighboring quantiles are separated at order \(N^{-1}\). The logarithm of the normalized Haar mass of these boxes is

\[
-N^2\sigma^2+O(N\log N).
\tag{19}
\]

To see the rate directly, the Vandermonde logarithm converges to the logarithmic energy

\[
\iint\log|e^{i\theta}-e^{i\phi}|
\rho_\sigma(\theta)\rho_\sigma(\phi)
\,d\theta\,d\phi
=-\sum_{m\ge1}\frac{|s_m|^2}{m}
=-\sigma^2.
\tag{20}
\]

The omitted diagonal and the box volume cost \(O(N\log N)\). This gives a lower bound through every integer rank, not only a sequence of special quantile ranks.

On these boxes, uniform convergence of the complete source and filter gives

\[
N^{-2}S_N(X_r,U)\longrightarrow f_1(X_r)\sigma^2,
\qquad
N^{-2}Q_N(U)\longrightarrow a_1\sigma^2.
\tag{21}
\]

The exact SU subtraction is \(O(1)\). Every higher moment tends to zero; the geometrically decaying source and filter tails justify passage through the full mode sums. Nothing has been truncated from the physical source.

For \(k_N/N^2\to\kappa\), Stirling's formula gives

\[
\frac1{N^2}\log\frac{Q_N^{k_N}}{k_N!}
\longrightarrow
\kappa\log\frac{a_1\sigma^2}{\kappa}+\kappa.
\tag{22}
\]

The integrand is positive at (3), so restricting the actual integral (2) to these boxes is a legitimate lower bound. Combining (19)–(22) yields

\[
\liminf_{N\to\infty}\frac1{N^2}\log H_{N,k_N}(X_r)
\ge
-(a_1+c_1)\sigma^2
+\kappa\log\frac{a_1\sigma^2}{\kappa}
+\kappa.
\]

The choice \(\sigma^2=\kappa/D_1\) reduces this exactly to

\[
\boxed{\kappa\log(a_1/D_1).}
\tag{23}
\]

Together with (16), this proves (5).

For the full band, choose the single degree
\(k_N=\lfloor\nu N^2\rfloor+1\), which lies in the band for every sufficiently large rank. Its lower bound (23) matches the complete upper-tail estimate (16). This proves (6), including every other retained degree.

## Complete endpoint pressure beyond the Gaussian interval

There is an exact variational pressure for every fixed \(\kappa>0\), including degrees above the full-support threshold. For a probability measure \(\rho\) on the circle, let \(s_m(\rho)\) be its moments, and put

\[
C_r(\rho)=\sum_{m\ge1}\frac{c_m(r)}m|s_m(\rho)|^2,
\qquad
q_a(\rho)=\sum_{m\ge1}\frac{a_m}{m}|s_m(\rho)|^2.
\]

The first sum may be infinite; the second is continuous in the weak topology and lies in \([0,A_\Lambda]\), where \(A_\Lambda=\sum_m a_m/m\). Define

\[
\boxed{
F_r(\kappa)
=\sup_\rho\left\{
-C_r(\rho)-q_a(\rho)
+\kappa\log\frac{q_a(\rho)}{\kappa}+\kappa
\right\}.}
\tag{24}
\]

The expression is \(-\infty\) when \(C_r=\infty\) or \(q_a=0\). Then, through every integer rank and every sequence \(k_N/N^2\to\kappa>0\),

\[
\boxed{
\lim_{N\to\infty}N^{-2}\log H_{N,k_N}(X_r)
=F_r(\kappa).}
\tag{25}
\]

Here is a direct route to the complete upper bound. The real linear Schur estimate (14), with linear sources of size \(N\), gives finite-head moment exponential bounds with rate
\(\sum_{m\le J}|s_m|^2/m\). Exponential Chebyshev followed by a finite cover of the compact first-\(J\)-moment body therefore gives the corresponding Haar upper bound. The physical source and \(q_a\) are uniform limits of finite-head functions. One first restricts to \(q_a\ge\delta\), where the logarithm in (24) is continuous, and then lets the head length tend to infinity. The discarded region \(q_a<\delta\) has arbitrarily negative exponent as \(\delta\downarrow0\), uniformly for \(\kappa\) in compact subsets of \((0,\infty)\). This proves the upper bound with the full energy
\[
-\sum_m|s_m|^2/m+\sum_m f_m|s_m|^2/m=-C_r.
\]
The construction retains all modes; the finite head only partitions an estimate.

For the lower bound, take any \(\rho\) with finite \(C_r\) and positive \(q_a\), and convolve it with a Poisson kernel of radius \(t<1\). Its moments become \(t^m s_m\), its density is analytic and strictly positive, and both \(C_r\) and \(q_a\) converge to their original values as \(t\uparrow1\). Quantile boxes for this density give the lower bound exactly as in (19)–(22). First take the all-rank limit at fixed \(t\), then take \(t\uparrow1\), and finally take the supremum over \(\rho\). This proves (25).

The same proof is uniform for \(\kappa\) in compact subsets of \((0,\infty)\). In particular \(F_r\) is continuous: on a compact \(\kappa\)-interval, a maximizing measure cannot have \(q_a\) arbitrarily close to zero, and the dependence on \(\kappa\) is uniformly continuous on the remaining compact \(q_a\)-range.

The minimization in (10) gives

\[
C_r(\rho)\ge \frac{c_1}{a_1}q_a(\rho),
\]

so

\[
F_r(\kappa)\le\kappa\log\lambda_*<0.
\tag{26}
\]

Equality holds for \(0<\kappa\le D_1/4\), including the endpoint by approximation from strictly positive densities. For \(\kappa>D_1/4\), the inequality is strict:

\[
\boxed{
F_r(\kappa)<\kappa\log\lambda_*
\qquad(\kappa>D_1/4).}
\tag{27}
\]

Indeed the upper-semicontinuous functional in (24) attains its finite maximum on the compact probability-measure space. Equality in the first inequality requires every \(s_m\) with \(m\ge2\) to vanish, by the strict ratio gap (10). The corresponding probability measure is necessarily the density
\((1+2\operatorname{Re}(s_1e^{-i\theta}))/(2\pi)\), so \(|s_1|\le1/2\). Equality in the remaining scalar maximization requires
\(q_a=\kappa a_1/D_1\), which exceeds \(a_1/4\) when \(\kappa>D_1/4\). The two equality conditions are incompatible.

The whole endpoint pressure is strictly decreasing. For \(0<\kappa_1<\kappa_2\), scale a maximizing measure for \(\kappa_2\) toward the uniform measure:
\[
\rho_t=(1-t)\rho_{\rm unif}+t\rho,\qquad
t^2=\kappa_1/\kappa_2.
\]
Both \(C_r\) and \(q_a\) are multiplied by \(t^2\). Substitution in (24) yields

\[
\boxed{
F_r(\kappa_2)
\le\frac{\kappa_2}{\kappa_1}F_r(\kappa_1)
<F_r(\kappa_1).}
\tag{28}
\]

Uniformity of (25), the polynomial number of degrees in a finite band, and (28) now give, for every \(0<\nu<\Theta\),

\[
\boxed{
\lim_{N\to\infty}N^{-2}
\log\left(\sum_{\nu N^2<k\le\Theta N^2}H_{N,k}(X_r)\right)
=F_r(\nu).}
\tag{29}
\]

The unrestricted upper tail has the same pressure. Its degrees above an arbitrarily large fixed \(\Theta N^2\) have upper rate \(-\Theta\log s\) by (16), which tends to \(-\infty\) as \(\Theta\to\infty\). Thus (29) is a complete endpoint pressure for the actual band even when its lower endpoint lies beyond the explicit Gaussian interval. The implicit variational quantity there is not assigned a closed algebraic value.

## Uniformity and the remaining phase contribution

The pressure (5) is uniform for \(r\) in a compact subinterval of \((0,1)\) and \(\kappa\) in a compact interval strictly inside the corresponding full-support bound \(\kappa<\kappa_{\rm fs}(r)\). The bounds in (9)–(16), the source tails, and the density lower bound in (17) can all be chosen uniformly. The complete-band result has the same uniformity when its lower endpoint stays below \(\kappa_{\rm fs}(r)\).

More generally, the argument applies to any positive real physical fugacity family with \(0<f_m<1\) and

\[
(1-f_m)/a_m\ge(1-f_1)/a_1,
\]

provided the first ratio is a strict isolated minimum. These conditions persist in a sufficiently small positive real fugacity neighborhood of (3): a finite head has a strict gap by (10), while the tail ratios tend uniformly to infinity. The full source remains positive in such a neighborhood. This is an open set within the positive real physical locus, not a statement on a complex four-torus.

The original coefficient test still requires integration over all four independent phases. On those other phases, the individual neutral coefficients need not be positive and (16) does not supply the needed absolute bound. The exact full four-charge band coefficient is retained without change:

\[
c_N^{\rm band}(a)
=\frac1{(2\pi i)^4}
\int_{\mathcal T_R}
X^{-a}\!
\left(\sum_{\nu N^2<k\le\Theta N^2}H_{N,k}(X)\right)
\frac{d^4X}{X}.
\tag{30}
\]

The present theorem evaluates its actual complete band integrand at the physical endpoint (3), and on the stated positive real locus. The remaining phase integral in (30) is unestimated. In particular, the negative pressure (7) is not a bound on the original signed coefficient window, and no change in the original target equality is inferred.
