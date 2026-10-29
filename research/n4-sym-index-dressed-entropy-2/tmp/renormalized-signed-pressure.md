# Scalar-first precision and the signed boundary response

Date: 2026-10-28. Fourteenth analytic batch, starting from `937bbcf`. Status: the complete regular-source Gaussian has a uniform positive precision at the excluded maximizing phase, but its actual periodic-Schur boundary multiplier has an evaluated positive quadratic signed response after the scalar multiplier is subtracted. This response retains every mode, including a nonvanishing resonant boundary covariance. **No improved upper or lower rate for the actual renormalized current \(U_N\) is proved here.** The finite-rank determinant and canonical cancellations remain essential. New derivations await independent review.

The complete [entry](../ENTRY.md) and [fourteenth coordination](fourteenth-coordination.md) were reread. The [completed maximizing-root theorem](../work/maximizing-root-pressure.md) supplies the existing current, reference subtraction, and fixed-normal transfer. Those results are inputs and are not repeated as progress. The [native companion](renormalized-native-pressure.md) supplies the exact unshifted periodic-Schur interface. No subagent was delegated, old-unit file read, scan performed, shared report edited, or commit made. The Markdown style skill was already applied.

## Actual current and scalar-first conditioning

Retain the maximizing physical family
\[
\zeta=e^{2\pi i/5},\qquad
\beta=\frac\pi{\sqrt{15}},\qquad t=e^{-\beta},\qquad
p=t e^{-i\pi/5},\qquad u=v=\zeta^2p,
\]
\[
x=\zeta e^{-\delta},\qquad q=e^{-\delta}p=xuv/p,
\qquad
f_m=x^m+(1-x^m)h_m,
\]
\[
h_m=1-\frac{(1-u^m)(1-v^m)}{(1-p^m)(1-q^m)},
\qquad g_m=(1-x^m)h_m,
\qquad G=\sum_{m\ge1}\frac{g_m}{m}.
\tag{1}
\]
The already assigned complete current is
\[
U_N=I_N-\frac{A}{D_N},\qquad
D_N=\prod_{j=2}^N(1-x^j),\qquad
A=e^{-G}B_h,\qquad B_h=\prod_{m\ge1}(1-h_m)^{-1}.
\tag{2}
\]
No part of \(U_N\) is replaced below. The previous two-return cancellation, including its \(\pi^2/(150\tau)\) rate, is an input to this finite reference; no separately divergent infinite-product branch is resumed or discarded.

For \(|x|<1\), define the normalized complex scalar-Cauchy pairing
\[
d\mu_{N,x}(U)
=(x;x)_N\exp\left[\sum_{m\ge1}\frac{x^m}{m}|p_m(U)|^2\right]dU,
\]
\[
F_N^x(t^+,t^-)
=\int\exp\left[\sum_m(t_m^+p_m+t_m^-p_{-m})\right]d\mu_{N,x}(U).
\tag{3}
\]
The normalized scalar integral is one. This pairing is complex at the fifth root; no positivity or Haar covariance is assigned to it.

Use independent standard circular Gaussians and the same square root in both source slots,
\[
t_m^+=\sqrt{g_m/m}\,Z_m,\qquad
t_m^-=\sqrt{g_m/m}\,\overline Z_m.
\]
Its full scalar-Cauchy quadratic expression is
\[
Q_x(t)=\sum_m\frac{m t_m^+t_m^-}{1-x^m}
=\sum_m h_m|Z_m|^2.
\tag{4}
\]
At each fixed rank, the exact original Gaussian completion is
\[
P_N:=D_NI_N=e^{-G}\mathbb E F_N^x(t^+,t^-).
\tag{5}
\]
The scalar sequence \(x^m\), its finite-rank pairing, and the SU factor \(e^{-G}\) remain explicit.

When \(\operatorname{Re}(1-h_m)>0\), let \(\mathbb E_h\) denote the normalized product of complex Gaussian planes
\[
d\nu_h(Z)=\prod_m\frac{1-h_m}{\pi}
e^{-(1-h_m)|Z_m|^2}d^2Z_m.
\tag{6}
\]
The exact scalar-first form of the retained current is consequently
\[
\boxed{
D_NU_N
=A\,\mathbb E_h\left[e^{-Q_x(t)}F_N^x(t^+,t^-)-1\right].
}
\tag{7}
\]
Equation (7) is used only to locate the genuine conditional problem. The expression in brackets is the full finite-rank correction. No assertion that it is small follows from the precision in (6).

All these identities are first made at finite mode section and fixed canonical rank. The regular coefficients have a uniform geometric majorant near the root. The scalar pairing is a finite complex measure for each inward point, and \(|p_m|\le N\) gives an integrable linear-field Gaussian majorant. Multiplication by the factors in (6) and by \(e^{-Q_x}\) restores precisely the standard Gaussian weight in (5). Thus the all-mode limit in (7) is justified before any rank asymptotic. It does not interchange a Gaussian average with an untruncated grand-rank determinant.

## Uniform complete regular precision

At the maximizing root,
\[
\boxed{
\operatorname{Re}h_1<\frac34,\qquad
\operatorname{Im}h_1>3,\qquad
|h_2|<\frac23,\qquad |h_m|<\frac12\quad(m\ge3).
}
\tag{8}
\]
In particular \(|h_1|>3\), so an absolute activity contraction is unavailable even though the real Gaussian precision is positive.

Here is a direct certificate for the new first-mode bounds. Put
\[
c=\frac{1+\sqrt5}{4},\quad C=\frac{\sqrt5-1}{4},\quad
s=\sin(\pi/5),\quad S=\sin(2\pi/5),
\]
\[
R=1-t/2-ct^2,\qquad B=t(s+S)-st^2,
\qquad d=1-2ct+t^2.
\]
Then
\[
1-h_1=\frac{(R-iB)^2}{d^2},
\qquad
\operatorname{Re}(1-h_1)=\frac{R^2-B^2}{d^2}>\frac14,
\qquad
\operatorname{Im}h_1=\frac{2RB}{d^2}>3.
\tag{9}
\]
The inequalities use the established \(111/250<t<4/9\) and the rational enclosures
\[
2236067/10^6<\sqrt5<2236068/10^6,
\quad 587785/10^6<s<587786/10^6,
\quad 951056/10^6<S<951057/10^6.
\]
They were checked once by exact rational arithmetic for this new precision estimate.

For the second mode, \(|1-\zeta^4|=2s\) and
\[
|h_2|
\le\frac{2s t^2(2+2t^2)}{1-2Ct^2+t^4}<\frac23.
\tag{10}
\]
For example, the rational upper bound obtained with \(s<3/5\), \(C<5/16\), and \(t^2\le81/400\) is already below \(2/3\). For every \(m\ge3\), the complete physical bound
\[
|h_m|\le\frac{4t^m+2t^{2m}}{(1-t^m)^2}
\tag{11}
\]
is below \(1/2\). At the exact root the resonant activities vanish, but this is not used to delete their normal response.

Uniform geometric control of the source derivative preserves, on a fixed small inward neighborhood,
\[
\boxed{\operatorname{Re}(1-h_m)\ge\frac15\quad\text{for all }m.}
\tag{12}
\]
The complete product measure (6) therefore has bounded total variation, uniformly in the normal regulator: the finite head has this strict margin, and the tail of
\(\prod_m|1-h_m|/\operatorname{Re}(1-h_m)\) converges geometrically. This is a true all-mode statement. It concerns the integration weight, not the finite-rank correction inside (7).

## The correct boundary multiplier and its sign

The single-time periodic-Schur boundary multiplier is
\[
\boxed{
\mathcal F(z)
=\exp\left[\sum_{m\ge1}
\frac{t_m^+z^m-t_m^-z^{-m}}{1-x^m}\right]
=\exp\left[\sum_{m\ge1}
c_m(Z_mz^m-\overline Z_m z^{-m})\right],
\qquad c_m^2=\frac{h_m}{m(1-x^m)}.
}
\tag{13}
\]
The same multiplier appears in the unshifted canonical correlation formula. This is the specialization of [Betea–Bouttier, equations (3.12) and (3.15)](https://arxiv.org/html/1807.09022v2#S3), used through the complete interface in the [native companion](renormalized-native-pressure.md). No shift-mixing factor is added here.

For two lists of contour slots define
\[
\mathcal A_m=\sum_i z_i^m-\sum_i w_i^m,
\qquad
\mathcal B_m=\sum_i z_i^{-m}-\sum_i w_i^{-m}.
\]
Gaussian integration on (6) gives the exact complete signed expression
\[
\boxed{
\mathbb E_h\prod_i\frac{\mathcal F(z_i)}{\mathcal F(w_i)}
=\exp\left[-\sum_{m\ge1}C_m(x)\mathcal A_m\mathcal B_m\right],
\qquad
C_m(x)=\frac{h_m}{m(1-h_m)(1-x^m)}.
}
\tag{14}
\]
The minus sign comes from the negative Fourier slot in (13). In particular, on the unit circle \(\mathcal B_m=\overline{\mathcal A_m}\); a **negative** real part of \(C_m\) produces growth.

The full-Laurent conjugator for \(M_VD_x\) has a different negative slot, proportional to \(-x^m\overline Z_mz^{-m}\). Its covariance has an extra factor \(x^m\). That conjugator cannot replace (13) inside the periodic-Schur boundary correction. The distinction is essential at the maximizing phase.

## Every boundary covariance is retained

For a nonresonant mode at the root, put \(z=\zeta^m\), \(P=p^m\). Since \(z^5=1\), direct factorization gives
\[
\boxed{
C_m(\zeta)
=-\frac{2p^m(1+\zeta^m)+\zeta^{4m}p^{2m}}
{m(1-\zeta^{2m}p^m)^2},
\qquad 5\nmid m.
}
\tag{15}
\]
Indeed \(h_m/(1-h_m)=(1-P)^2/(1-z^2P)^2-1\), and division by \(1-z\) uses \(1+z+z^2+z^3=-z^4\).

For a resonant mode, the exact physical balance gives instead
\[
h_{5k}=\frac{(1-x^{5k})p^{5k}}{1-x^{5k}p^{5k}},
\qquad
1-h_{5k}=\frac{1-p^{5k}}{1-x^{5k}p^{5k}}.
\]
Therefore
\[
\boxed{
C_{5k}(x)=\frac{p^{5k}}{5k(1-p^{5k})}
}
\tag{16}
\]
for **every** inward regulator on (1). This nonzero boundary covariance survives even though \(h_{5k}\to0\). It retains the scalar normal response; replacing the resonant source by zero before forming the boundary multiplier would change (14).

Equations (15)–(16) give a normally convergent covariance series on a fixed ratio annulus about the unit circle. Moreover,
\[
\sum_m|C_m(x)-C_m(\zeta)|R^{2m}=O_R(\delta)
\tag{17}
\]
for a fixed sufficiently small \(R>1\). The resonant difference is exactly zero. For nonresonant modes the scalar denominator is uniformly separated from zero on the radial ray, and differentiation of the physical source gives a summable geometric majorant. Thus no cutoff remainder or uncontrolled near-resonant tail enters the following calculation.

## An evaluated scalar-matched conditional response

The first covariance has a strict negative real part:
\[
\boxed{\operatorname{Re}C_1(\zeta)<-\frac7{10}.}
\tag{18}
\]
For an explicit certificate, set
\[
R_1=1+2Ct-ct^2,\qquad J_1=2St(1+Ct).
\]
Equation (15) becomes
\[
-\operatorname{Re}C_1
=\frac{ct(4-t)R_1+st^2J_1}{(1+2Ct+t^2)^2}>\frac7{10}.
\tag{19}
\]
The rational bounds used in (9) certify (19) directly.

The complete odd tail cannot reverse this sign. For every \(m\ge3\), including the resonant modes,
\[
|C_m(\zeta)|
\le\frac{4t^m+t^{2m}}{m(1-t^m)^2}.
\]
Consequently
\[
\begin{aligned}
\sum_{\substack{m\ge3\\m\ \mathrm{odd}}}|C_m(\zeta)|
&\le\frac1{(1-t^3)^2}
\left\{\frac{4t^3}{3(1-t^2)}
+\frac{t^6}{3(1-t^4)}\right\}\\
&\le\frac{1524445920000}{8111927279599}<\frac15,
\qquad t\le9/20.
\end{aligned}
\tag{20}
\]
Define the full complex exponent
\[
\boxed{
\Lambda_*=-4\sum_{\substack{m\ge1\\m\ \mathrm{odd}}}C_m(\zeta),
\qquad \operatorname{Re}\Lambda_*>2.
}
\tag{21}
\]
This absolutely convergent series is an exact all-mode quantity. The inequality follows from (18) and (20), not from a finite numerical source approximation.

First take \(n\) coincident conditional slots at \(z=1\) and \(w=-1\); this is a calculation of the multiplier, not a determinant with repeated rows. Then \(\mathcal A_m\mathcal B_m=4n^2\) for odd \(m\) and is zero for even \(m\). Equation (14) proves
\[
\boxed{
\mathbb E_h\left[\left\{\frac{\mathcal F(1)}{\mathcal F(-1)}\right\}^n-1\right]
=e^{\Lambda_*n^2}-1
}
\tag{22}
\]
at the root limit. Its ordinary signed quadratic rate is exactly \(\operatorname{Re}\Lambda_*>2\). The entire Gaussian field domain has been integrated, and the scalar multiplier \(1\) has already been subtracted. No small-field or first-mode approximation is used.

The phenomenon is not confined to repeated or inadmissible slots. For the actual inward family choose all \(2n\) radii strictly nested in \((e^{-\delta/4},e^{\delta/4})\), with the required alternating order, each \(z_i\)-angle near zero, and each \(w_i\)-angle near \(\pi\). The points can all be distinct. Normal convergence and (17) show that the real exponent in (14) differs from \(\operatorname{Re}\Lambda_*n^2\) by at most
\[
O(\epsilon n^2+\delta n^2),
\tag{23}
\]
where \(\epsilon\) is the fixed angular width. Choose \(\epsilon>0\) sufficiently small. Throughout a nonempty open set of these legitimate nested configurations, the scalar-matched expression in (14), minus one, then has modulus at least
\[
\boxed{\exp(15n^2/8)}
\tag{24}
\]
for all sufficiently large \(n\) and sufficiently small \(\delta\). A harmless reduction of the strict constant absorbs the subtraction of one. Every resonant and nonresonant mode remains.

In particular, if \(n/N\to\nu>0\) and \(\delta=s/N^2\), \(s\in[\tau,2\tau]\), the radius correction in (23) is only \(O(1)\), uniformly on the fixed normal interval. For the limiting opposite slots the exact signed rate at speed \(N^2\) is \(\nu^2\operatorname{Re}\Lambda_*\); for nearby distinct nested slots a strictly positive rate persists. This is a conditional signed Gaussian evaluation on the actual boundary multiplier, not a pressure assigned to the original index.

## Consequence for the attempted saddle

The central precision (12) is favorable and genuine. Equations (21)–(24) show why it does not supply a uniformly contractive or uniformly small finite-rank correction in (7). Even after the scalar multiplier is matched, the complete all-mode Gaussian average can amplify boundary configurations at quadratic speed. Moving the radii by the legal normal-scale amount does not remove that amplification.

This conclusion does **not** give a lower bound for \(U_N\). The actual current still contains the full elliptic Cauchy factor, every finite-rank contact and tail, and the original unshifted canonical extraction. Their zeros, weights, and signed sum have not been estimated by the multiplier calculation. In particular, a repeated-slot multiplier is not identified with a nonzero Fredholm determinant, and a favorable contour configuration is not promoted to a signed integral lower bound. The [native companion](renormalized-native-pressure.md) treats the additional canonical and Cauchy structure separately.

Nor is a new reference subtraction or normal transfer being offered as the endpoint. The assigned \(U_N\), its original charge coefficients, and its complete complement remain unchanged. Its known upper cap below \(7/4\), zero-pressure reference equivalence, and fixed-inward-interval/full-normal transfer are still only the inherited bounds. This route has not produced the required actual signed saddle or a new value of that pressure.

The precise remaining estimate is the complete determinant/canonical cancellation **after** the scalar-first normal ordering. A proof based solely on \(\operatorname{Re}h_m<1\), or on a multiplier with the extra \(x^m\) from a different conjugation, would miss the positive response (22). Any successful conditional theorem must control that response together with the full unshifted finite-rank correction.
