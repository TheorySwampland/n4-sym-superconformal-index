# Renormalized root current and the remaining contact cancellation

Date: 2026-10-28. Fourteenth analytic batch, starting at `937bbcf`. **The assigned signed-rate target was not achieved.** The actual maximizing-phase rate of \(U_N\) remains unknown, and its inherited complete cap below \(7/4\) is not improved. The new work proves a uniformly convergent all-mode scalar-first Gaussian representation, then identifies a growing complete boundary response and a failure of termwise absolute contact summation. These results remove a plausible contraction mechanism; they are not a new rate for the original current. New derivations await independent review.

The full [entry](../ENTRY.md) and [fourteenth coordination](../tmp/fourteenth-coordination.md) were reread. The exact zero-pressure reference, the native inverse-kernel representation, and the fixed inward interval/full normal maximum transfer from [maximizing-root-pressure.md](maximizing-root-pressure.md) are inputs. They are not offered again as this batch's endpoint. The two new companions are [the signed conditional calculation](../tmp/renormalized-signed-pressure.md) and [the complete contact calculation](../tmp/renormalized-native-pressure.md). No old proof or numerical certificate is rerun; no main report, prior parent, or repository instruction is edited, and no commit is made. The Markdown style skill is applied.

## Actual current and required rate

Retain the physical maximizing family

\[
\zeta=e^{2\pi i/5},\qquad
\beta=\frac\pi{\sqrt{15}},\qquad t=e^{-\beta},
\qquad p=t e^{-i\pi/5},\qquad u=v=\zeta^2p,
\]
\[
x=\zeta e^{-\delta},\qquad q=e^{-\delta}p=xuv/p,
\qquad
\frac{\tau}{N^2}\le\delta\le\frac{2\tau}{N^2},
\quad \tau>0\text{ fixed}.
\tag{1}
\]

Every physical mode remains

\[
f_m=x^m+g_m,\qquad g_m=(1-x^m)h_m,\qquad
h_m=1-\frac{(1-u^m)(1-v^m)}{(1-p^m)(1-q^m)}.
\tag{2}
\]

The assigned current is

\[
U_N=I_N-\frac{A}{D_N},\qquad
D_N=\prod_{j=2}^N(1-x^j),
\]
\[
A=e^{-G}B_h,\qquad G=\sum_mg_m/m,\qquad
B_h=\prod_m(1-h_m)^{-1}.
\tag{3}
\]

Its original four-charge lower and upper local and complete Gaussian pressures equal those of \(I_N\), by the preceding zero-pressure reference theorem. On (1), its full normal maximum is also pressure-equivalent to the actual signed interval maximum. Neither identity supplies the missing value. The required benchmark canonical allowance remains \(P_*=3\beta/2\), while the known upper cap remains strictly below \(7/4\) and above \(P_*\).

The scalar Szegő cost \(\pi^2/(150\tau)\) remains accounted for by the preceding complete two-return cancellation. It is not removed anew by the argument below, and the ordinary-dual prefactor is unchanged.

## A uniform complete regular Gaussian

Let \(d\mu_{N,x}\) be the normalized complex scalar-Cauchy pairing,

\[
d\mu_{N,x}(U)
=(x;x)_N\exp\left[\sum_{m\ge1}\frac{x^m}{m}|p_m(U)|^2\right]dU.
\tag{4}
\]

It has total integral one, but it is not a positive measure at the nonreal root. For independent linear slots set

\[
F_N^x(t^+,t^-)
=\int\exp\sum_m(t_m^+p_m+t_m^-p_{-m})\,d\mu_{N,x},
\]
\[
t_m^+=\sqrt{g_m/m}\,Z_m,\qquad
t_m^-=\sqrt{g_m/m}\,\overline Z_m,
\qquad
Q_x=\sum_m\frac{m t_m^+t_m^-}{1-x^m}
=\sum_mh_m|Z_m|^2.
\tag{5}
\]

The same complex square root appears in the two slots. At the maximizing root, the new exact bounds are

\[
\boxed{
\operatorname{Re}h_1<\frac34,\qquad
\operatorname{Im}h_1>3,\qquad
|h_2|<\frac23,\qquad
|h_m|<\frac12\quad(m\ge3).
}
\tag{6}
\]

The signed companion derives them from the complete physical rational letters, with exact rational certificates for the finite head and a geometric bound for the entire tail. Source differentiation then gives, uniformly on a small fixed inward neighborhood,

\[
\boxed{\operatorname{Re}(1-h_m)\ge\frac15\qquad(m\ge1).}
\tag{7}
\]

Thus the normalized complex Gaussian product

\[
d\nu_h(Z)=\prod_m\frac{1-h_m}{\pi}
e^{-(1-h_m)|Z_m|^2}d^2Z_m
\tag{8}
\]

has uniformly bounded total variation, including every higher field. This is a genuine improvement in the conditioning of the Gaussian weight: its fifth-multiple precision does not soften. It is not a contraction of the complex scalar pairing.

At fixed canonical rank, the exact scalar-first identity is

\[
\boxed{
D_NU_N
=A\,\mathbb E_h\left[e^{-Q_x}F_N^x(t^+,t^-)-1\right].
}
\tag{9}
\]

All mode limits are justified before the rank asymptotic. The bracket is the complete finite-rank correction. In particular, \(\operatorname{Re}h_m<1\) controls the integration weight in (8); it does not show that this bracket is small. Also \(|h_1|>3\), so an absolute activity expansion is unavailable.

## The full boundary covariance survives

The actual unshifted periodic-Schur boundary multiplier is

\[
\mathcal F(z)
=\exp\sum_{m\ge1}
\frac{t_m^+z^m-t_m^-z^{-m}}{1-x^m}.
\tag{10}
\]

For two lists of contact slots put

\[
\mathcal A_m=\sum_i(z_i^m-w_i^m),\qquad
\mathcal B_m=\sum_i(z_i^{-m}-w_i^{-m}).
\]

The complete Gaussian integration gives

\[
\boxed{
\mathbb E_h\prod_i\frac{\mathcal F(z_i)}{\mathcal F(w_i)}
=\exp\left[-\sum_{m\ge1}C_m(x)\mathcal A_m\mathcal B_m\right],
\qquad
C_m(x)=\frac{h_m}{m(1-h_m)(1-x^m)}.
}
\tag{11}
\]

The minus sign is essential. The full-Laurent conjugator of \(M_VD_x\) has a different negative slot and an extra \(x^m\) in its covariance. It cannot replace the boundary multiplier (10). The original canonical charge selection and the weighted Hardy correction remain in the actual formula.

For every resonant mode, physical balance cancels the apparent soft divisor exactly:

\[
\boxed{
C_{5k}(x)=\frac{p^{5k}}{5k(1-p^{5k})},
\qquad \delta>0.
}
\tag{12}
\]

This term does not vanish as \(\delta\downarrow0\), even though \(h_{5k}\to0\). Freezing the source to zero before forming (10) would lose a genuine normal response. For the nonresonant modes, the frozen covariance is

\[
C_m(\zeta)
=-\frac{2p^m(1+\zeta^m)+\zeta^{4m}p^{2m}}
{m(1-\zeta^{2m}p^m)^2},\qquad 5\nmid m.
\tag{13}
\]

The complete series is normally convergent on a fixed ratio annulus, and its change on the inward ray is \(O(\delta)\) in that norm. Thus no resonant cutoff or omitted derivative tail enters the following response.

## Evaluated conditional growth after scalar matching

The exact physical first covariance and entire odd tail satisfy

\[
\boxed{
\operatorname{Re}C_1(\zeta)<-\frac7{10},\qquad
\sum_{\substack{m\ge3\\m\text{ odd}}}|C_m(\zeta)|<\frac15.
}
\tag{14}
\]

Define the complete complex exponent

\[
\Lambda_*=-4\sum_{m\text{ odd}}C_m(\zeta),
\qquad \operatorname{Re}\Lambda_*>2.
\tag{15}
\]

For \(\ell\) opposite conditional slots, the entire scalar-matched Wick response is therefore

\[
\boxed{
\mathbb E_h\left[
\left\{\frac{\mathcal F(1)}{\mathcal F(-1)}\right\}^{\ell}-1\right]
=e^{\Lambda_*\ell^2}-1.
}
\tag{16}
\]

Its ordinary signed rate at speed \(\ell^2\) is exactly \(\operatorname{Re}\Lambda_*>2\). The whole Gaussian field domain and every physical mode have been integrated. The scalar multiplier has already been subtracted.

Repeated slots in (16) are only a multiplier calculation. The companion also places all \(2\ell\) slots distinctly on the permitted nested circles in \((e^{-\delta/4},e^{\delta/4})\), with the two angular groups close to zero and \(\pi\). Normal convergence gives an exponent error \(O((\epsilon+\delta)\ell^2)\). Thus a strictly positive conditional rate persists on a nonempty open set of legitimate contact configurations. When \(\ell/N\to\nu>0\) on (1), the radial error is only \(O(1)\).

This is not a lower bound for \(U_N\). The determinant can vanish at repeated points; at distinct points its complete Cauchy factors, contact weights, canonical projection, and signed summation still have to be included. Equation (16) proves that the stable Gaussian precision in (7) cannot supply a uniformly contractive conditional correction by itself.

## Why the full current still needs correlated cancellation

The native companion retains the unshifted canonical correlations and both Cauchy determinants before taking a modulus. The complete averaged exponential has coefficient

\[
\frac{x^m}{m(1-x^m)}+C_m
=\frac{f_m}{m(1-f_m)}.
\tag{16a}
\]

Together with the two Cauchy factors, its quadratic angular precision is controlled by \(1/[m(1-f_m)]\). Smooth opposite first-harmonic trial densities retain the negative first real precision while making every higher off-diagonal trial moment vanish. Every higher diagonal term, including the resonant modes, stays present.

For the full-source order-\(\ell\) absolute contact integral, including its factorial normalization, the resulting bound is

\[
\log\mathcal T^f_{N,\ell}(\delta)
\ge\frac{\ell^2}{40}
-\frac{\pi^2}{75\delta}\ell
-2\ell\log(\ell+1)
-O\!\left(\ell\log(1/\delta)+N\delta\ell+\ell\right).
\tag{16b}
\]

The positive quadratic rate survives the actual scalar-matched density by a conditioned Jensen argument. In the precise order of limits proved in the companion,

\[
\boxed{
\liminf_{\ell\to\infty}\ell^{-2}
\log\mathcal T^{\rm ren}_{N,\ell}(\delta)>\frac1{40},
\qquad N,\delta\text{ fixed},
}
\tag{16c}
\]

for every sufficiently small fixed inward \(\delta>0\). Thus the integrated absolute contact terms fail to be summable even after both Cauchy factors and the complete Gaussian average. The statement concerns this contact expansion, not the value of its prescribed ordered Fredholm completion.

The thermal diagonal term \(-\pi^2\ell/(75\delta)\) in (16b) is essential. On the physical interval (1) it cannot be neglected when \(\ell\) is proportional to \(N\). The limit in (16c) takes contact order to infinity at fixed physical rank and regulator; it is not a signed \(N^2\)-pressure lower bound for \(U_N\).

There is a separate obstruction directly in the original renormalized gauge integral. Equation (3) has the exact realization

\[
\boxed{
U_N=(1-x)e^{-G}
\int_{U(N)}
e^{\sum_mx^m|p_m|^2/m}
\left[e^{\sum_mg_m|p_m|^2/m}-B_h\right]dU.
}
\tag{17}
\]

The full scalar term subtracted inside this integral has total variation \(e^{O(N\log N)}\) on (1). Indeed \(\operatorname{Re}x^m\le|x|^m\), and its complete positive-scalar integral is \((|x|;|x|)_N^{-1}\). The inherited diffuse total-variation witness therefore survives the subtraction by the reverse triangle inequality: its rate remains greater than \(P_*+209/1000\). This uses the unchanged complete diffuse certificate at its recorded status; it is not rerun. Consequently taking the gauge modulus after subtracting \(B_h\) still cannot give the desired \(P_*\) upper bound.

The two failures address different possible estimates. Equation (17) rules out a sharp direct gauge-modulus estimate for this same renormalized current. Equations (11)–(16), together with the integrated contact result, rule out using only the favorable scalar-first Gaussian precision or an absolute term-by-term contact bound. Neither failure is a lower bound on the signed index.

## Coordination and retained boundary

The weighted contact interface was exchanged with [the native contact route](native-contact-operator.md). Its positive-base four-step determinant is a different object; a product of four rank determinants cannot replace one correlated canonical extraction. The one-rank Laguerre expansion can be used algebraically at the present source, but its stable fixed-degree limit from the slow native regulator does not extend to (1). Already the first scalar moment gives

\[
\mathbb E_{\mu_{N,x}}|p_1|^2
=\frac{1-x^N}{1-x},
\tag{18}
\]

and \(x^N\to\zeta^{N\bmod5}\), rather than zero. The oscillatory finite-rank wall must stay in that expansion.

The fresh cohomological route also supplies the exact full-residual first-grade identity

\[
[H=1]U_N
=-\frac{x^N}{D_N}
\left(u+v-p-\frac{xuv}{p}\right),
\qquad H=a_2+a_3+a_4.
\tag{19}
\]

It rules out a proposed \(N^2\) minimum regular-grade gap for the whole residual; the displayed layer itself has zero quadratic pressure. The [cohomological record](cohomological-residual-pressure.md) retains its separate complete scalar-boundary asymptotic and its narrower scope. No boundary coefficient or individual collision sector is imported as the rate on (1).

The separable field-dependent displacement class is also already controlled by [scalar-coherent-residual.md](scalar-coherent-residual.md); its optimized absolute envelope returns the original unstable real activity. That mechanism was not repeated here. The unresolved operation is the genuinely correlated determinant/canonical cancellation after all source fields have been included.

The strongest actual rate statement for \(U_N\) on the maximizing interval is still the inherited bound below \(7/4\). No value at \(3\beta/2\), improved original benchmark cap, coefficient lower rate, equality region, or counterexample has been obtained. A new estimate must act on the completed weighted contact operator or its full signed sum, retaining the original canonical projection and all normal orders; the now-regular Gaussian covariance alone is insufficient.
