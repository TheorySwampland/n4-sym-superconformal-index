# Radius optimization of the charge-response bound

Date: 2026-10-28. Status: analytic obstruction for the published full-phase upper functional; not independently reviewed. The original dressed coefficient-window entropy proposition remains unresolved.

Optimizing the transverse radius does not make the squared charge-response bound in [contour-flow.md](contour-flow.md) reach the dressed benchmark. Its infimum, over every radius and every step allowed by the proved contour estimate, remains at least \(6.10327079\), strictly above \(\pi\sqrt{15}/2\). This conclusion does not assume that the old degree-four witness has zero response error. It bounds its nonzero penalty directly.

A separate algebraic family supplies exact response \((3,3,0)\) at every radius \(9/11\le t<1\). Those witnesses are stationary even for the continuous radial flow with its exact path-integrated loss. Both conclusions concern the full phase supremum. They do not determine the supremum restricted to the region left by [phase-cover.md](phase-cover.md), and they do not establish an all-radius obstruction for the exact integrated flow loss.

## Functional and input

Let \(\beta=(3,3,0)\), \(\ell=-\log t\), and use the complete common-measure energy and response from contour-flow equations (18)–(20):

\[
 V_{t,\eta}(\beta)=\sup_{\theta,\rho}
 \left\{\mathcal E_t(\theta,\rho)
 -\frac\eta2|\mathcal R_t(\theta,\rho)-\beta|_2^2\right\}.
 \tag{1}
\]

The measure is a genuine circle probability measure. Every Adams mode, the full scalar tail, and the physical balance relation \(q=xuv/p\) are retained. The original-window upper bound is obtained by adding the Cauchy cost \(6\ell\) and taking the maximum with zero.

For any \(A\ge3\), the established step range is

\[
 0<\eta\le
 \min\left\{\frac{\ell}{6(B_1(\sqrt t)+A)},
                  \frac1{B_2(\sqrt t)}\right\}.
 \tag{2}
\]

The inherited [common-moment obstruction](https://github.com/TheorySwampland/research-atlas-cache/blob/3849a09b2b61bb6bf30c028093dedc8b27f6e213/problem/0081-n4-sym-index-dressed-entropy/attempt/20261027-common-moment-obstruction/work/common-moment-obstruction.md), linked by the pinned attempt report, supplies the positive density

\[
 d\rho_4(\varphi)=\frac{|1+e^{i\varphi}|^8}{70}\frac{d\varphi}{2\pi},
 \qquad
 (z_1,z_2,z_3,z_4)=\left(\frac45,\frac25,\frac4{35},\frac1{70}\right),
 \qquad z_m=0\quad(m>4),
 \tag{3}
\]

and the physical phase family

\[
 c(t)=\frac{1-it}{1+it},\qquad
 x=c(t)^2,\qquad u=v=-it,\qquad p=q=itc(t).
 \tag{4}
\]

Its complete energy \(E_4(t)\) has the certified floor

\[
 -6\log t+E_4(t)>m_0,
 \qquad m_0=6.15327079,
 \qquad 0<t<1.
 \tag{5}
\]

This exact rational certificate is imported at its recorded evidence status and was not rerun. The new estimates below are elementary inequalities for its response and the permitted contour step. Their expanded derivation is in [radius-penalty.md](../tmp/radius-penalty.md).

## All-radius obstruction

For every radius and every step satisfying (2),

\[
 \boxed{
 \inf_{0<t<1}\{6\ell+V_{t,\eta(t)}(3,3,0)\}
 \ge m_0-\frac1{20}=6.10327079
 >\frac{61}{10}
 >\frac{\pi\sqrt{15}}2+\frac3{280}.}
 \tag{6}
\]

The lower floor is uniform in the allowed choice of \(\eta(t)\). It is a lower bound on the limiting upper estimator, not on the signed index or its coefficients.

### Response estimate

On (3)–(4), the physical response is \((R(t),R(t),0)\). With \(w_m=z_m^2\), set

\[
 A_m=\frac{(1-x^m)(1-u^m)^2}{(1-p^m)^2},\qquad
 a_m=-\operatorname{Re}A_m,
\]
\[
 d_m=\operatorname{Re}\left[
 A_m\left(\frac{u^m}{1-u^m}-\frac{p^m}{1-p^m}\right)\right].
\]

Then \(E_4=\sum_{m=1}^4w_ma_m/m\) and \(R=\sum_{m=1}^4w_md_m\). In particular, the witness penalty is exactly \(\eta(R-3)^2\); it need not vanish.

The first mode simplifies to

\[
 a_1=\frac{8t^2}{(1-t^2)^2},\qquad
 d_1=\frac{8t^2}{(1-t^2)^3}.
 \tag{7}
\]

For the other modes,

\[
 |d_m|\le\frac{4t^m(1+t^m)^2}{(1-t^m)^3}.
 \tag{8}
\]

Writing \(\varepsilon=1-t\), the four weighted bounds are

\[
 \varepsilon^3w_1d_1\le\frac{16}{25},\qquad
 \varepsilon^3w_2|d_2|\le\frac8{25},\qquad
 \varepsilon^3w_3|d_3|\le\frac{256}{33075},\qquad
 \varepsilon^3w_4|d_4|\le\frac4{1225}.
\]

For example, the third uses \(1+t+t^2\ge3t\), and the second uses \(1+t^2\le1+t\) and \(2t^2\le1+t\). Thus

\[
 \boxed{|R(t)|\le\frac{32116}{33075}(1-t)^{-3}<(1-t)^{-3}.}
 \tag{9}
\]

There is no unestimated response tail: the measure has no moments after the fourth.

### Step estimate and middle interval

The complete-source majorant is \(b(r)=(8r+4r^2)/(1-r)^2\). Its first mode already gives

\[
 \boxed{
 B_2(r)\ge
 \frac{72r(1+6r+2r^2)}{(1-r)^4}.}
 \tag{10}
\]

This lower bound increases with \(r\). Equations (2), (9), and (10) give the following rational bounds:

| Radius interval | Bound on \(|R-3|\) | Lower bound on \(B_2(\sqrt t)\) | Upper bound on \(\eta(R-3)^2\) |
| --- | --- | --- | --- |
| \([1/4,1/2]\) | \(11\) | \(2592\) | \(121/2592<1/20\) |
| \([1/2,5/8]\) | \(593/27\) | \(22896\) | \((593/27)^2/22896<1/20\) |
| \([5/8,3/4]\) | \(67\) | \(91584\) | \(4489/91584<1/20\) |

The lower comparison radii in (10) are respectively \(1/2,2/3,3/4\). Their squares are at most the left endpoints of the listed intervals. The inherited floor (5) therefore remains above \(m_0-1/20\) throughout \([1/4,3/4]\).

### Endpoint interval

For \(0<t\le1/4\), use the uniform circle measure. Its energy and response are zero, so

\[
 6\ell+V_{t,\eta}(3,3,0)\ge6\ell-9\eta
 \ge\frac{11}{2}\ell\ge11\log2>\frac{759}{100}.
 \tag{11}
\]

Here (2) and \(A\ge3\) give \(9\eta\le\ell/2\).

For \(3/4\le t<1\), return to the degree-four density. Since

\[
 \frac{1+t^m}{1-t^m}\le\frac1{1-t}\quad(m\ge2),
\]

its exact first mode and bounded remaining modes give

\[
 E_4(t)\ge\varepsilon^{-2}
 \left\{\frac{128}{25}\frac{t^2}{(1+t)^2}
 -\frac4{25}-\frac{32}{3675}-\frac1{9800}\right\}
 >\frac3{4\varepsilon^2}.
 \tag{12}
\]

The positive term is at least \(1152/1225>15/16\), and the three subtractions sum to less than \(7/40\). On the same interval, (9)–(10) imply

\[
 \eta(R-3)^2
 \le\frac{(1+3\varepsilon^3)^2}
 {72\sqrt t(1+\sqrt t)^4\varepsilon^2}
 \le\frac{4489}{2074464\varepsilon^2}
 <\frac1{100\varepsilon^2}.
 \tag{13}
\]

Hence the estimator is greater than

\[
 \frac{37}{50\varepsilon^2}\ge\frac{296}{25}.
 \tag{14}
\]

The three intervals prove (6). The final comparison with gravity follows from \(\pi\sqrt{15}/2<341/56\) and \(61/10-341/56=3/280\).

### Continuous quadratic surrogate

The continuous-flow surrogate replaces \(\eta/2\) by

\[
 \kappa_s=\frac{1-e^{-2B_2(\sqrt t)s}}{2B_2(\sqrt t)},
 \qquad
 0<s\le\frac{\ell}{6(B_1(\sqrt t)+A)}.
 \tag{15}
\]

Because \(2\kappa_s\le B_2(\sqrt t)^{-1}\), the middle and large intervals are unchanged. For the uniform measure, \(18\kappa_s\le18s\le\ell\), so the small-radius estimator is at least \(5\ell\ge10\log2>69/10\). Thus (6) holds for this surrogate as well.

This argument uses an upper bound on the possible quadratic debit. It does not provide an upper bound on the exact path integral \(\int_0^s|\dot h_\sigma|^2d\sigma\), which can exceed the quadratic lower estimate used to prove the contour bound.

## Exact response family at high radius

A different construction controls the exact radial evolution on \([9/11,1)\). Put

\[
 h=\frac{1-t}{1+t},\qquad w=kh,\qquad
 \chi=2\arctan w,
\]
\[
 u=v=-it,\qquad p=q=te^{i\chi},\qquad x=-e^{2i\chi},
 \tag{16}
\]

and fix the strictly positive density

\[
 d\rho(\varphi)
 =\left(1+\frac{99}{100}\cos\varphi\right)\frac{d\varphi}{2\pi}.
 \tag{17}
\]

Its only nonzero positive Fourier moment is \(z_1=99/200\). Write \(\kappa=99/100\) and \(C(w)=(1-w)(1+w)^2\). The complete one-mode energy and response are

\[
 \mathcal E_t=\frac{\kappa^2a}{4},\qquad
 \mathcal R_t=\left(\frac{\kappa^2d}{4},\frac{\kappa^2d}{4},0\right),
\]
\[
 a=\frac{2C(kh)(k-h)}{h^2(1+k^2)^2},\qquad
 d=\frac{C(kh)(1-h^2)
 [k(3-k^2)+h(3k^2-1)]}{2h^3(1+k^2)^3}.
 \tag{18}
\]

The derivative defining \(d\) is the physical derivative at fixed phases, before inserting \(w=kh\). Differentiating along the radius-dependent phase family would give a different quantity.

For every \(0<h\le1/10\), choose a real root of

\[
 \kappa^2C(kh)(1-h^2)
 [k(3-k^2)+h(3k^2-1)]
 =24h^3(1+k^2)^3.
 \tag{19}
\]

An intermediate-value argument supplies a root in \((1,2)\) for \(h\le1/12\), and in \((1,7/4)\) for \(1/12\le h\le1/10\). At \(k=1\), the response quantity \(d\) exceeds \(405/4>12/\kappa^2\). At the other endpoints it is respectively negative or less than \(1600/147<12\). Taking the smallest root in the stated interval specifies the family without assuming uniqueness.

It follows that the response is exactly \((3,3,0)\). The energy estimates are also explicit:

\[
 \mathcal E_t\ge\frac{\kappa^2(1-h)}{25h^2}
 \quad(0<h\le1/12),
\]
\[
 \mathcal E_t\ge\frac{224\kappa^2}{4225}
 \left(h^{-2}-\frac1{4h}-\frac34\right)
 \quad(1/12\le h\le1/10).
 \tag{20}
\]

Adding \(-6\log t\ge12h\), each lower bound is minimized at the right endpoint of its interval. This proves

\[
 \boxed{
 \mathcal R_t=(3,3,0),\qquad
 -6\log t+\mathcal E_t>
 \frac{617}{100}
 >\frac{\pi\sqrt{15}}2+\frac{113}{1400},
 \quad\frac9{11}\le t<1.}
 \tag{21}
\]

The [expanded algebraic proof](../tmp/radius-positive-family.md) gives the response factorization, endpoint inequalities, and energy comparison. This family has no omitted mode or scalar tail. Its exact response makes the continuous radial ODE stationary by uniqueness, so its path-integrated loss is zero for every time for which that flow is defined. At each fixed strict radius, the finite scalar regulator and full \(SU(N)\) correction change the response by \(O_t(N^{-2})\); no uniform moving-radius assertion is made.

## Scope for the retained benchmark

The proof makes no zero-response assumption for the old degree-four witness, including at the radius minimizing (5). It uses only its bounded residual and the actual permitted step. The degree-five witness at \(t=1/2\) in [charge-residual-witness.md](charge-residual-witness.md), and the new family (16)–(21), enforce the response equation directly.

These conclusions exclude radius optimization of the published full-phase quadratic estimator. They also exclude exact radial-flow improvement at the high-radius stationary witnesses. They leave two distinct possibilities:

* The exact integrated transverse flow can decrease the intermediate-radius witness more than the quadratic surrogate. No uniform bound on that extra decrease has been established here.
* The earlier phase exclusions can remove configurations that enforce the full-phase floor. In particular, the high-radius family approaches the antipodal scalar phase as \(t\uparrow1\), eventually entering the fixed excluded arc. A radius change for the already restricted signed remainder must keep its actual phase constraints and justify the corresponding contour change; the full-phase obstruction alone does not settle it.

The all-radius conclusion concerns the limiting variational expression with the established step range. It is not an additional finite-rank theorem for arbitrary rank-dependent radii, and it does not cover larger steps made legal by a new sharper contour argument.

The unit entry and current report were reread before this batch. No numerical optimization, old-certificate rerun, report edit, or commit was performed for this note. The result is an explicit limitation of one proved upper-bound mechanism, not a signed-index lower bound or an entropy counterexample.
