# A smaller neutral band and its completed physical endpoint

Date: 2026-10-28. Twelfth analytic batch, baseline \(\texttt{0d46575}\). Status: a complete macroscopic part of the actual retained neutral-insertion band now has an original four-charge ceiling of half of gravity. The entire remaining band has an exact negative signed pressure at a genuine physical endpoint, and the complete closed region of stable external phases has a subgravity coefficient bound. The remaining finite band on unstable external phases is explicit and unestimated. No full-index entropy equality or counterexample is claimed. New derivations await independent review.

The unit entry and eleventh continuation were reread in full. The previous center cancellation, low packet, high tail, and small-source theorem are inputs. This batch does not differentiate the previous relative error through order \(N^2\), replace the band by another high-rate center packet, or identify its neutral marker with a weak-strength return. The two new companions are [the macroscopic neutral endpoint](../tmp/neutral-moment-asymptotic.md) and [the original-charge endpoint bound](../tmp/neutral-charge-endpoint.md). The Markdown style skill is used. No numerical scan, unchanged-proof review, report edit, or commit was performed.

## Actual retained current

Keep the exact physical source

\[
S_N(X,U)=\sum_{m\ge1}\frac{f_m(X)}m
\bigl(p_m(U)p_{-m}(U)-1\bigr),\qquad
q=xuv/p,
\]
\[
f=1-\frac{(1-x)(1-u)(1-v)}{(1-p)(1-q)}.
\tag{1}
\]

Here \(X=(x,u,v,p)\) has four independent charge variables. The all-mode zero-center weight and its neutral marker are exactly

\[
a_m=\Lambda\mathfrak q^m,\qquad
\mathfrak q=e^{-1/(20M)},\qquad
Q_N(U)=\sum_{m\ge1}\frac{a_m}{m}|p_m(U)|^2,
\]
\[
H_N(\zeta;X)
=\int_{SU(N)}e^{S_N(X,U)}
e^{-(1-\zeta)Q_N(U)}dU
=\sum_{k\ge0}\zeta^k H_{N,k}(X),
\]
\[
H_{N,k}(X)
=\int_{SU(N)}e^{S_N(X,U)}
e^{-Q_N(U)}\frac{Q_N(U)^k}{k!}\,dU.
\tag{2}
\]

The insertion degree \(k\) is not a physical charge. Every \(H_{N,k}\) below is this actual full-source gauge integral.

For

\[
\alpha_B=(1,B,B,0),\qquad
B\in\left\{\frac{1035}{21296},\frac{544}{3375}\right\},
\qquad A_B=1+2B,
\]
\[
S_{1035/21296}=\frac{\pi\sqrt{2115}}{968},
\qquad
S_{544/3375}=\frac{8\pi\sqrt2}{75},
\tag{3}
\]

the eleventh theorem retained \(BN^2/100<k\le\Theta N^2\), with the entire high tail above the fixed \(\Theta\) already controlled. The fixed choices include

\[
\frac{A_B}{10M}<\frac B{100},\qquad
\Lambda\ge2C_M,\qquad
C_M=\frac{10}{(1-e^{-3/(20M)})^2}.
\tag{4}
\]

## New original-charge endpoint

Define

\[
\boxed{
\kappa_B^\star=\frac{3\Lambda S_B^3}{2560A_B^2},
\qquad
K_N^\star=\lfloor\kappa_B^\star N^2\rfloor.}
\tag{5}
\]

The complete packet

\[
L_N^\star(X)=\sum_{0\le k\le K_N^\star}H_{N,k}(X)
\]

and the entire newly removed segment
\(BN^2/100<k\le K_N^\star\) both have original-window upper rate at most \(S_B/2\):

\[
\boxed{
s_+(L^\star;\alpha_B)\le S_B/2.}
\tag{6}
\]

This includes every gauge configuration and every degree in that macroscopic segment. Its endpoint is substantially larger than the old cutoff:

\[
\boxed{
\kappa_B^\star>\frac{2500}{3}B>\frac B{100},
\qquad
\frac{\kappa_B^\star}{a_1}<\frac3{10240}<\frac14.}
\tag{7}
\]

The exact remaining band is

\[
\boxed{
\mathcal B_N^\star(X)
=\sum_{K_N^\star<k\le\lceil\Theta N^2\rceil}H_{N,k}(X).}
\tag{8}
\]

Its multiplier on the original unitary gauge cycle is nonnegative and at most one. Its original coefficients are still signed. Since the previously controlled high tail is unchanged, the original target tests transfer above the discarded ceiling:

\[
\boxed{
\max\{s_\pm(c;\alpha_B),S_B/2\}
=\max\{s_\pm(c^{\mathcal B^\star};\alpha_B),S_B/2\}.}
\tag{9}
\]

In particular, the original gravity equality is equivalent to that for (8). This is not equality of arbitrary rates below \(S_B/2\).

The new endpoint is obtained by a full joint marker and four-charge bound. On the entire physical torus

\[
|x|=|u|=|v|=e^{-\delta},\qquad
|p|=|q|=e^{-3\delta/2},
\tag{10}
\]

the exact balanced numerator gives

\[
|f_m(X)|\le C_\delta e^{-m\delta},
\qquad
C_\delta=\frac{10}{(1-e^{-3\delta/2})^2}.
\]

For \(\delta\ge1/(10M)\), use the complete neutral-marker disk

\[
|\zeta|\le R_\delta:=1-C_\delta/\Lambda\ge1/2.
\]

Every coefficient \(f_m-(1-\zeta)a_m\) has nonpositive real part there. Normalized Haar measure therefore bounds the entire signed \(H_N\), including its SU subtraction, by a constant independent of rank. Cauchy's formula for both the complete marker coefficient and the complete physical torus gives

\[
s_+\left(\sum_{k\le\kappa N^2}H_{N,k};\alpha_B\right)
\le A_B\delta-\kappa\log(1-C_\delta/\Lambda).
\tag{11}
\]

No positivity of the physical coefficients is used.

For \(1/(10M)\le\delta\le1/3\),

\[
C_\delta\le\frac{640}{81\delta^2},
\qquad
-\log(1-C_\delta/\Lambda)
\le\frac{1280}{81\Lambda\delta^2}.
\]

Analytic minimization supplies

\[
\boxed{
s_+\left(\sum_{k\le\kappa N^2}H_{N,k};\alpha_B\right)
\le\left(\frac{320A_B^2\kappa}{3\Lambda}\right)^{1/3},}
\tag{12}
\]

whenever the minimizing
\(\delta=(2560\kappa/(81A_B\Lambda))^{1/3}\) lies in the stated interval. At (5), it is

\[
\boxed{\delta_B^\star=\frac{S_B}{3A_B}.}
\tag{13}
\]

The external Cauchy cost is \(S_B/3\), and the neutral-marker cost is at most \(S_B/6\). This proves (6). The [charge companion](../tmp/neutral-charge-endpoint.md) gives the finite-rank bounds, the original window order, and the algebra proving (7). All constants are fixed before rank grows.

## Exact pressure of the entire band at a physical endpoint

For any \(0<r<1\), take the genuine positive physical point

\[
X_r=(r,r,r,r^{3/2}),\qquad p=q=r^{3/2},
\]
\[
c_m(r)=1-f_m(X_r)
=\frac{(1-r^m)^3}{(1-r^{3m/2})^2}.
\tag{14}
\]

The sequence \(c_m\) strictly increases, while \(a_m\) strictly decreases. Thus

\[
0<f_m(X_r)<1,\qquad
\frac{c_m}{a_m}>\frac{c_1}{a_1}\quad(m\ge2).
\tag{15}
\]

Let \(D_1=a_1+c_1(r)\) and \(\lambda_1=a_1/D_1<1\). For every sequence \(k_N/N^2\to\kappa\) with
\(0<\kappa<D_1/4\), the actual neutral coefficient has exact ordinary signed pressure

\[
\boxed{
\lim_{N\to\infty}N^{-2}\log H_{N,k_N}(X_r)
=\kappa\log\lambda_1<0.}
\tag{16}
\]

More strongly, for every fixed \(0<\nu<D_1/4\) and every \(\Theta>\nu\),

\[
\boxed{
\lim_{N\to\infty}N^{-2}
\log\left(\sum_{\nu N^2<k\le\Theta N^2}H_{N,k}(X_r)\right)
=\nu\log\lambda_1.}
\tag{17}
\]

The complete infinite upper tail has the same pressure. At \(X_r\), the actual integrands are positive, so (16)–(17) are nonvanishing signed amplitudes at that physical point. They are not moduli of a different source.

The upper estimate includes every insertion degree at once. For each fixed

\[
1<s<1+c_1/a_1,
\]

the complete marked source has coefficients
\(g_m(s)=f_m+a_m(s-1)\in(0,1)\). The finite-rank Schur bound gives

\[
0<H_N(s;X_r)
\le e^{-\sum_m f_m/m}
\prod_{m\ge1}(1-g_m(s))^{-1}
=C_s<\infty.
\tag{18}
\]

The exact SU integral equals the normalized U integral here because the source is invariant under common gauge rotation. Hence

\[
\sum_{k\ge K}H_{N,k}(X_r)\le C_s s^{-K}.
\]

Take all integer ranks first and then \(s\uparrow1+c_1/a_1\). No finite-rank pole is crossed or replaced by a stable-product residue.

The matching lower bound uses an actual strictly positive density with only
\[
|s_1|^2=\kappa/D_1<1/4
\]
occupied. Its quantile boxes have Haar rate \(-|s_1|^2\), full source rate \(f_1|s_1|^2\), and \(Q_N/N^2\to a_1|s_1|^2\). Stirling's formula then gives exactly \(\kappa\log\lambda_1\). This includes the complete original gauge integral and supplies a lower bound through every rank. The [moment companion](../tmp/neutral-moment-asymptotic.md) gives this derivation and the uniformity on positive real physical neighborhoods.

Apply (17) to the new retained band (8). Inequality (7) ensures
\(\kappa_B^\star<D_1/4\) for every \(r\in(0,1)\). In particular, at the positive endpoint of the same optimized torus (13), put

\[
r_B^\star=e^{-\delta_B^\star},\qquad
c_B^\star=\frac{(1-r_B^\star)^3}
{(1-(r_B^\star)^{3/2})^2}.
\]

Then

\[
\boxed{
\lim_{N\to\infty}N^{-2}\log\mathcal B_N^\star(X_{r_B^\star})
=-\kappa_B^\star
\log\left(1+\frac{c_B^\star}{a_1}\right)
\le-\frac{S_B^4}{20480A_B^3}<0.}
\tag{19}
\]

The displayed gap is independent of increasing the fixed strong-filter strength. Indeed \(\delta_B^\star<1/3\) gives \(c_B^\star\ge\delta_B^\star/4\), while \(a_1\ge c_B^\star\), \(\mathfrak q<1\), and
\(\log(1+t)\ge t/(1+t)\) give the last inequality. The add-one gauge pressure is zero; (19) records the stronger ordinary pressure.

## Complete macroscopic endpoint function

The positive physical endpoint also has a full variational answer beyond the explicitly Gaussian interval. For a probability measure \(\rho\) with moments \(s_m\), define

\[
C_r(\rho)=\sum_{m\ge1}\frac{c_m(r)}m|s_m|^2,
\qquad
q_a(\rho)=\sum_{m\ge1}\frac{a_m}{m}|s_m|^2,
\]
\[
\boxed{
F_r(\kappa)=\sup_\rho
\left\{-C_r(\rho)-q_a(\rho)
+\kappa\log\frac{q_a(\rho)}{\kappa}+\kappa\right\}.}
\tag{20}
\]

The expression is \(-\infty\) for \(q_a=0\) or \(C_r=\infty\). The companion proves, for every fixed \(\kappa>0\),

\[
\lim_{N\to\infty}N^{-2}\log H_{N,k_N}(X_r)=F_r(\kappa)
\quad(k_N/N^2\to\kappa).
\tag{21}
\]

All modes and the whole gauge measure occur in (20). Finite-head moment bounds partition the upper estimate; positive Poisson smoothing and quantile boxes complete the lower estimate.

The function obeys

\[
F_r(\kappa)=\kappa\log\lambda_1
\quad(0<\kappa\le D_1/4),
\]
\[
F_r(\kappa)<\kappa\log\lambda_1
\quad(\kappa>D_1/4),
\]
\[
F_r(\kappa_2)
\le\frac{\kappa_2}{\kappa_1}F_r(\kappa_1)
<F_r(\kappa_1)
\quad(0<\kappa_1<\kappa_2).
\tag{22}
\]

The strict inequality beyond \(D_1/4\) is a physical density constraint: equality would require all higher moments to vanish and \(|s_1|>1/2\). Scaling a measure toward the uniform density proves the final monotonicity. Consequently the pressure of the entire actual band with any lower endpoint \(\nu>0\) is \(F_r(\nu)\), independently of its fixed upper cutoff. The implicit value beyond \(D_1/4\) is not assigned a closed formula.

## A complete closed external phase region is below gravity

The endpoint calculation is not extended to the whole complex torus. There is, however, an exact full-phase deletion on the same torus \(R_B^\star\) from (13).

Write \(X=R_B^\star e^{i\theta}\) and define the closed set

\[
\mathcal C_B
=\{\theta\in\mathbb T^4:
\operatorname{Re}f_m(X)\le1\text{ for every }m\ge1\},
\qquad
\mathcal U_B=\mathbb T^4\setminus\mathcal C_B.
\tag{23}
\]

Only finitely many modes can determine this partition. The uniform strict-chamber bound
\(|f_m(X)|\le C_{\delta_B^\star}e^{-m\delta_B^\star}\)
gives a fixed \(J_B\) such that \(|f_m|\le1/2\) for \(m>J_B\). Thus \(\mathcal U_B\) is precisely the union of the finitely many open sets
\(\operatorname{Re}f_m>1\), \(m\le J_B\).

The entire band multiplier is between zero and one on the unitary cycle. For \(\theta\in\mathcal C_B\), put
\[
h_m(X)=\max(\operatorname{Re}f_m(X),0)\in[0,1].
\]
The exact SU subtraction costs a uniform constant. For \(N\ge2\), write
\[
\sum_m\frac{h_m}{m}|p_m|^2
=\sum_m\frac{(1-N^{-2})h_m}{m}|p_m|^2
+N^{-2}\sum_m\frac{h_m}{m}|p_m|^2.
\]
The final sum is bounded uniformly by \(\sum_m h_m/m\). Applying the finite-rank Schur bound to the first sum gives

\[
\int_{U(N)}
\exp\left[\sum_m\frac{h_m}{m}|p_m|^2\right]dU
\le C\prod_m\bigl(1-(1-N^{-2})h_m\bigr)^{-1}
\le C' N^{2J_B}.
\tag{24}
\]

The finite head contributes at most \(N^{2J_B}\); the complete tail product is uniformly bounded because \(h_m\le1/2\) there and decays geometrically. This estimate includes the boundary where one or more \(\operatorname{Re}f_m=1\). There is no omitted critical phase layer.

Consequently

\[
\boxed{
\sup_{\theta\in\mathcal C_B}
|\mathcal B_N^\star(R_B^\star e^{i\theta})|
\le C' N^{2J_B}.}
\tag{25}
\]

Let \(b_N^{\mathcal C}(a)\) be the complete original Cauchy contribution over \(\mathcal C_B\), including its boundary, and let \(b_N^{\mathcal U}(a)\) be the complementary contribution over \(\mathcal U_B\). Then

\[
c_N^{\mathcal B^\star}(a)
=b_N^{\mathcal C}(a)+b_N^{\mathcal U}(a)
\]

exactly, and the external Cauchy cost on \(R_B^\star\) gives

\[
\boxed{
s_+(b^{\mathcal C};\alpha_B)
\le A_B\delta_B^\star=S_B/3.}
\tag{26}
\]

The set \(\mathcal C_B\) contains a genuine open neighborhood of the positive phase, where every inequality in (23) is strict. It need not exhaust the torus. In fact \(\mathcal U_B\) is explicitly nonempty. At

\[
x=u=v=-ir,\qquad
p=q=e^{i\pi/4}r^{3/2},
\qquad r=r_B^\star>1/2,
\tag{27}
\]

physical balance holds and \(\operatorname{Re}f_1>1\). To verify the sign, the real numerator of
\((1+ir)^3/(1-e^{i\pi/4}r^{3/2})^2\), after multiplication by the conjugate denominator, is

\[
(1-r)\left[
(1-r)^2(1+r)^3
-\sqrt2\,r^{3/2}(r^2+4r+1)
\right]<0.
\tag{28}
\]

For \(r\ge1/2\), the first term in the bracket decreases from \(27/32\), while the second increases from \(13/8\). Since \(f_1=1\) minus this ratio, (28) proves the stated strict instability. The retained phase current is therefore not empty by definition.

## Remaining original coefficient

Combine the new complete low-degree packet, the inherited complete high tail, and the completed stable phase region:

\[
c_N(a)
=b_N^{\mathcal U}(a)
+c_N^{L^\star}(a)
+b_N^{\mathcal C}(a)
+c_N^{\rm high}(a).
\tag{29}
\]

Every term is an actual original four-charge Cauchy current. The three discarded terms have respective upper rates at most \(S_B/2\), at most \(S_B/3\), and an arbitrarily negative ordinary coefficient-error exponent. Therefore

\[
\boxed{
\max\{s_\pm(c;\alpha_B),S_B/2\}
=\max\{s_\pm(b^{\mathcal U};\alpha_B),S_B/2\}.}
\tag{30}
\]

The precise retained current is

\[
\boxed{
b_N^{\mathcal U}(a)
=\frac{(R_B^\star)^{-a}}{(2\pi)^4}
\int_{\mathcal U_B}
e^{-ia\cdot\theta}
\int_{SU(N)}e^{S_N(R_B^\star e^{i\theta},U)}
e^{-Q_N(U)}
\sum_{K_N^\star<k\le\lceil\Theta N^2\rceil}
\frac{Q_N(U)^k}{k!}\,dU\,d^4\theta.}
\tag{31}
\]

The bounds preserve all integer ranks before shrinking the original charge window, and absolute values are taken only after the signed coefficients or signed Cauchy contributions are formed. No gauge or scalar contour moved. The whole phase boundary in (23) is included in the controlled piece.

The [joint-charge calculation](../tmp/neutral-charge-endpoint.md) identifies a specific obstruction to completing (31) with an isolated Gaussian mode pole. On the stated unit-scalar phase branch, matching either target would require a one-mode squared moment greater than \((41/45)^3>3/4\), beyond the positive full-support limit \(1/4\). This is a restriction on that branch, not a proof against a mode collision, another phase branch, or a completed gapped-density saddle.

The entire actual band now has a completed canonical endpoint, and a much larger part of its original coefficient integral is controlled. The signed rate of (31), and hence the universal entropy equality, remains unresolved.
