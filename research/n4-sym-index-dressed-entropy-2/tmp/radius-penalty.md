# All-radius obstruction for the published charge penalty

Date: 2026-10-28. Status: analytic derivation, not independently reviewed. This is a lower bound on an upper estimator, not a signed-index lower bound.

The squared charge-response penalty in [contour-flow.md](../work/contour-flow.md), with the step range proved there, cannot reach the dressed benchmark at any transverse radius. The obstruction does not require a zero-response witness at every radius.

Let \(\beta=(3,3,0)\), \(\ell=-\log t\), and

\[
 V_{t,\eta}(\beta)=\sup_{\theta,\rho}
 \left\{\mathcal E_t(\theta,\rho)
 -\frac\eta2|\mathcal R_t(\theta,\rho)-\beta|_2^2\right\}.
\]

For any \(A\ge3\) and every permitted step

\[
 0<\eta\le
 \min\left\{\frac{\ell}{6(B_1(\sqrt t)+A)},
                  \frac1{B_2(\sqrt t)}\right\},
 \tag{1}
\]

the following uniform bound holds:

\[
 \boxed{
 \inf_{0<t<1}\{6\ell+V_{t,\eta(t)}(3,3,0)\}
 \ge6.10327079
 >\frac{61}{10}
 >\frac{\pi\sqrt{15}}2+\frac3{280}.}
 \tag{2}
\]

The same lower floor applies to the simplified continuous-flow functional obtained by replacing \(\eta/2\) by the coefficient \(\kappa_s\) in contour-flow equation (13c). It does not bound the exact path-integrated loss in equation (13b), and does not automatically apply to a supremum restricted to the phase region left by the earlier mixed-radius exclusions.

## Input and exact witness

The inherited input is the pinned [common-moment obstruction](https://github.com/TheorySwampland/research-atlas-cache/blob/3849a09b2b61bb6bf30c028093dedc8b27f6e213/problem/0081-n4-sym-index-dressed-entropy/attempt/20261027-common-moment-obstruction/work/common-moment-obstruction.md), linked by its pinned attempt report. It supplies the actual positive density

\[
 d\rho_4(\varphi)
 =\frac{|1+e^{i\varphi}|^8}{70}\,\frac{d\varphi}{2\pi},
 \qquad
 (z_1,z_2,z_3,z_4)
 =\left(\frac45,\frac25,\frac4{35},\frac1{70}\right),
 \qquad z_m=0\ (m>4),
 \tag{3}
\]

and the physical phase family

\[
 c(t)=\frac{1-it}{1+it},\qquad
 x=c(t)^2,\quad u=v=-it,\quad p=q=itc(t).
 \tag{4}
\]

It proves, by a recorded exact rational certificate,

\[
 F_4(t):=-6\log t+E_4(t)>6.15327079
 \qquad(0<t<1),
 \tag{5}
\]

where \(E_4=\mathcal E_t(\theta(t),\rho_4)\). That certificate is imported at its stated evidence status and is not rerun here.

The energy and response of (3)–(4) are complete finite-mode expressions. Put \(w_m=z_m^2\) and

\[
 A_m=\frac{(1-x^m)(1-u^m)^2}{(1-p^m)^2},
 \qquad a_m=-\operatorname{Re}A_m,
\]
\[
 d_m=\operatorname{Re}\left[
 A_m\left(\frac{u^m}{1-u^m}-\frac{p^m}{1-p^m}\right)\right].
 \tag{6}
\]

The physical logarithmic derivatives keep \(q=xuv/p\). The symmetry \(u=v\), \(p=q\) gives

\[
 E_4(t)=\sum_{m=1}^4\frac{w_ma_m}{m},
 \qquad
 \mathcal R_t(\theta(t),\rho_4)=(R(t),R(t),0),
 \qquad R(t)=\sum_{m=1}^4w_md_m.
 \tag{7}
\]

Thus the penalty at this witness is exactly \(\eta(R-3)^2\). The witness need not have \(R=3\); no charge-stationarity claim is made.

## Response bound

Write \(\varepsilon=1-t\). Direct simplification in the first mode gives

\[
 A_1=\frac{4it(1+it)^2}{(1-t^2)^2},\qquad
 a_1=\frac{8t^2}{(1-t^2)^2},\qquad
 d_1=\frac{8t^2}{(1-t^2)^3}.
 \tag{8}
\]

For all other retained modes,

\[
 |d_m|\le
 \frac{4t^m(1+t^m)^2}{(1-t^m)^3}.
 \tag{9}
\]

This follows from \(|1-x^m|\le2\), the two numerator factors, and
\(|u^m/(1-u^m)-p^m/(1-p^m)|\le2t^m/(1-t^m)\).

The following elementary bounds convert (8)–(9) into a uniform estimate:

\[
 \varepsilon^3w_1d_1
 =\frac{128}{25}\frac{t^2}{(1+t)^3}\le\frac{16}{25},
\]
\[
 \varepsilon^3w_2|d_2|
 \le\frac{16}{25}\frac{t^2(1+t^2)^2}{(1+t)^3}
 \le\frac8{25},
\]
\[
 \varepsilon^3w_3|d_3|
 \le\frac{64}{1225}
 \frac{t^3(1+t^3)^2}{(1+t+t^2)^3}
 \le\frac{256}{33075},
\]
\[
 \varepsilon^3w_4|d_4|
 \le\frac1{1225}
 \frac{t^4(1+t^4)^2}{(1+t+t^2+t^3)^3}
 \le\frac4{1225}.
 \tag{10}
\]

For the first line, \(t^2/(1+t)^3\) increases on \((0,1)\) and is at most \(1/8\). The second uses \(1+t^2\le1+t\) and \(2t^2\le1+t\). The third uses \(1+t+t^2\ge3t\). The last bound simply drops the denominator and uses \(t^4\le1\), \((1+t^4)^2\le4\).

Adding (10) proves

\[
 \boxed{
 |R(t)|\le\frac{32116}{33075}\varepsilon^{-3}
 <\varepsilon^{-3}.}
 \tag{11}
\]

This estimate retains every response mode; there is no tail after the fourth for the actual measure (3).

## Step bound

The complete-source majorant in contour-flow is

\[
 b(s)=\frac{8s+4s^2}{(1-s)^2},\qquad
 \mathscr D=s\frac d{ds},\qquad
 B_2(r)=9\sum_{m\ge1}m(\mathscr D^2b)(r^m).
\]

Its first term alone gives the explicit lower bound

\[
 \mathscr D^2b(s)=
 \frac{8s(1+6s+2s^2)}{(1-s)^4},
\]
\[
 \boxed{
 B_2(r)\ge\frac{72r(1+6r+2r^2)}{(1-r)^4}.}
 \tag{12}
\]

The right side increases with \(r\in(0,1)\), either by its positive power series or by differentiating its positive-factor expression.

## Middle radius interval

On \(1/4\le t\le3/4\), the witness penalty is less than \(1/20\). The following three rational comparisons prove this without optimizing a radius:

| Radius interval | Response-residual bound | Lower bound for \(B_2(\sqrt t)\) | Penalty bound |
| --- | --- | --- | --- |
| \([1/4,1/2]\) | \(|R-3|\le11\) | \(B_2(1/2)\ge2592\) | \(121/2592<1/20\) |
| \([1/2,5/8]\) | \(|R-3|\le593/27\) | \(B_2(2/3)\ge22896\) | \((593/27)^2/22896<1/20\) |
| \([5/8,3/4]\) | \(|R-3|\le67\) | \(B_2(3/4)\ge91584\) | \(4489/91584<1/20\) |

The response bounds are (11) with the smallest \(1-t\) in each interval. The lower radii \(1/2,2/3,3/4\) are valid because their squares are at most the corresponding left endpoints. Equation (1) supplies \(\eta\le B_2(\sqrt t)^{-1}\).

Combining the table with the inherited global floor (5) yields

\[
 \boxed{
 6\ell+V_{t,\eta}(3,3,0)
 >6.15327079-\frac1{20}=6.10327079
 \quad(1/4\le t\le3/4).}
 \tag{13}
\]

## Small radius

For \(0<t\le1/4\), use the uniform circle measure instead of (3). It has every nonzero Fourier moment equal to zero, so its exact energy and response are both zero, at any physical phase. Therefore

\[
 V_{t,\eta}(3,3,0)\ge-9\eta.
\]

The first restriction in (1), together with \(A\ge3\), gives \(9\eta\le\ell/2\). Thus

\[
 \boxed{
 6\ell+V_{t,\eta}(3,3,0)
 \ge\frac{11}{2}\ell\ge11\log2>\frac{759}{100}.}
 \tag{14}
\]

The last comparison uses \(\log2>69/100\), for example from the first two positive terms of its \(\operatorname{arctanh}\) series.

## Large radius

For \(3/4\le t<1\), the same degree-four witness has a much larger energy. For \(m\ge2\),

\[
 \frac{1+t^m}{1-t^m}
 =\frac{1+t^m}{1+t+\cdots+t^{m-1}}\varepsilon^{-1}
 \le\varepsilon^{-1}.
\]

Consequently, using (8) and the elementary bound \(|a_m|\le2(1+t^m)^2/(1-t^m)^2\),

\[
 E_4(t)\ge\varepsilon^{-2}
 \left\{\frac{128}{25}\frac{t^2}{(1+t)^2}
 -\frac4{25}-\frac{32}{3675}-\frac1{9800}\right\}
 >\frac3{4\varepsilon^2}.
 \tag{15}
\]

For a direct rational comparison, the positive term is at least \(1152/1225>15/16\), and the three subtractions have sum below \(7/40\). Their difference is therefore greater than \(61/80>3/4\).

The penalty is also explicit. Put \(r=\sqrt t\). Equations (11)–(12) imply

\[
 \eta(R-3)^2
 \le\frac{(1+3\varepsilon^3)^2}
 {72r(1+r)^4\varepsilon^2}
 \le\frac{4489}{2074464}\varepsilon^{-2}
 <\frac1{100\varepsilon^2}.
 \tag{16}
\]

Here \(\varepsilon\le1/4\), \(r\ge3/4\), and only the weaker first-term lower bound \(B_2(r)\ge72r/(1-r)^4\) is needed. Thus

\[
 \boxed{
 6\ell+V_{t,\eta}(3,3,0)
 >\frac{37}{50\varepsilon^2}\ge\frac{296}{25}
 \quad(3/4\le t<1).}
 \tag{17}
\]

The positive Cauchy cost was simply omitted in this lower bound.

## Uniform conclusion and continuous surrogate

The three radius regions cover \((0,1)\). Equations (13), (14), and (17) prove the first bound in (2). For the comparison with gravity,

\[
 \frac{\pi\sqrt{15}}2<\frac{341}{56},\qquad
 \frac{61}{10}-\frac{341}{56}=\frac3{280},
\]

using \(\pi<22/7\) and \(\sqrt{15}<31/8\). The gap is uniform over the radius and over every permitted step. Taking the maximum with zero in the coefficient upper estimator does not change the conclusion.

For the simplified continuous-flow estimate, replace \(\eta/2\) by

\[
 \kappa_s=\frac{1-e^{-2B_2(\sqrt t)s}}{2B_2(\sqrt t)},
 \qquad
 0<s\le\frac{\ell}{6(B_1(\sqrt t)+A)}.
\]

Since \(2\kappa_s\le B_2(\sqrt t)^{-1}\), the middle- and large-radius proofs are unchanged. For the uniform measure at small radius, the loss is \(18\kappa_s\le18s\le\ell\). This gives \(6\ell-18\kappa_s\ge5\ell\ge10\log2>69/10\), again well above the middle-radius floor. Therefore the same all-radius conclusion holds for this continuous surrogate.

The exact integral \(\int_0^s|\dot h_\sigma|^2d\sigma\) retained in contour-flow equation (13b) can exceed the quadratic lower surrogate. This note does not control that extra decrease. Likewise, the high-radius trial family approaches the antipodal scalar phase, so the all-radius statement for the full phase supremum cannot be silently transferred to an estimator in which a prior mixed-radius argument has removed that phase region.

The construction uses no numerical optimization and no new execution of an inherited certificate. Its new arithmetic consists only of the displayed rational inequalities. It establishes an obstruction to the published conservative charge penalty, not a failure of the proposed signed coefficient entropy.
