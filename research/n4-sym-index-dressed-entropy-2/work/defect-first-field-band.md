# A fixed macroscopic first-field band for the complete defect current

Date: 2026-10-28. Twelfth analytic batch. Status: evaluated complete low and high first-field families on both full quarter-root arcs, with an exact retained current. All transverse phases, the original radial masks, and every remaining contact are included. The retained band's signed value remains unknown.

The whole current from the eleventh batch can be restricted to

\[
\boxed{\frac{N}{13}<|Z_1|<4N}
\tag{1}
\]

without increasing its common raw error allowance \(12/625\). The deleted low-field contribution has cap \(1201/67431<12/625\); the original high-field contribution has zero upper pressure. After the previously evaluated complete contact families are subtracted, the exact contact remainder has the same low cap and high cap at most \(4/243\).

This removes a complete macroscopic family of the retained current. It is not a new source insertion, a selected matching branch, or a transport of a hard gauge mask.

## Physical domain and original field

Use

\[
x=r e^{i(\sigma\pi/2+\eta)},\quad
r=e^{-\delta},\quad
\sigma\in\{1,-1\},\quad |\eta|\le\delta/4,
\]
\[
|u|=|v|=|p|=t\le1/4,\qquad q=xuv/p,
\]
\[
f_m=x^m+g_m,\qquad
g_m=(1-x^m)h_m,\qquad
G=\sum_m g_m/m.
\tag{2}
\]

Take \(0<\delta\le1/100\), then \(\delta_N=1/\log(N+e)\). Retain the original independent standard complex fields \(Z_m\) and the asymmetric source

\[
\exp\left[
\sum_m\sqrt{h_m/m}
\big((1-x^m)Z_mP_m+\overline Z_mP_{-m}\big)
\right].
\tag{3}
\]

Let \(\chi\) be any measurable function of their radii, \(|\chi|\le1\), including the original full-norm annulus. It can depend on the physical phases. Write \(s=|Z_1|\).

The gauge insertion used below is

\[
F_0=1-e^{-64P_1P_{-1}}.
\tag{4}
\]

It is entire on the nonzero gauge coordinates, center-invariant, and satisfies \(0\le F_0\le1\) on the original unitary contour. The original \(SU(N)\) subtraction remains
\((1-x)e^{-G}\), whose modulus is bounded by \(2e^{16/3}\).

The original-unitary estimates below use only \(0\le F_0\le1\). They therefore hold for any center-invariant insertion \(F\) with \(0\le F\le1\) on that contour. Their later contact transfer additionally requires that \(F\) be holomorphic on the actual deformation and have \(e^{o(N^2)}\) growth there. The complete Poisson packets in [completed-defect-occupation.md](completed-defect-occupation.md) satisfy both conditions; a hard gauge mask does not follow from this statement.

## Complete higher-bath bound

The [entire-filter theorem](extensive-defect-filter.md), equations (7)–(8), proves on precisely (2)

\[
\beta_m:=\max\{\operatorname{Re}x^m+|g_m|,0\}
\le1-\frac{1-r^m}{16},\qquad m\ge2,
\]
\[
\beta_m\le r^m+16t^m.
\tag{5}
\]

These bounds include every resonant scalar mode and every transverse phase. Put

\[
b=\max(\operatorname{Re}x,0)\le\delta/4,
\qquad
\mathcal Z_\delta=(1-b)^{-1}
\prod_{m\ge2}(1-\beta_m)^{-1}.
\tag{6}
\]

The same complete-product estimate gives

\[
\log\mathcal Z_\delta
=O(\delta^{-1}\log(1/\delta))
=o(N^2).
\tag{7}
\]

No higher Gaussian mode is restricted.

Conditional integration of the original Gaussian angles produces the exact first-mode Bessel factor
\(I_0(2\sqrt{g_1}\,s|P_1|)\).
Choose the square root with \(a=\operatorname{Re}\sqrt{g_1}\ge0\). Its angular integral gives

\[
|I_0(2\sqrt{g_1}\,sT)|\le I_0(2asT),
\qquad T=|P_1|.
\tag{8}
\]

Furthermore,

\[
a^2=\frac{|g_1|+\operatorname{Re}g_1}{2}
\le|g_1|\le4.
\tag{9}
\]

The last bound uses \(|h_1|\le8t\le2\) and \(|1-x|\le2\). After applying \(|\chi|\le1\), all other Gaussian radii can be integrated completely as in the source theorem, giving the gauge factor
\(\exp[\sum_{m\ge2}|g_m||P_m|^2/m]\).
The event in \(s\) is retained exactly.

Thus, for any radial set \(A\subset[0,\infty)\),

\[
\begin{aligned}
|I_N[\chi\mathbf1_{\{s\in A\}};F_0]|
\le{}&2e^{16/3}\int_A2s e^{-s^2}
\int_{U(N)}
e^{bT^2+\sum_{m\ge2}\beta_m|P_m|^2/m}
I_0(2asT)\,dU\,ds.
\end{aligned}
\tag{10}
\]

This is a bound in the original field convention. It does not identify a restricted integral with a different Gaussian completion.

## Entire low-field family

Positive Gaussian linearization and the Haar strong Szegő inequality imply

\[
\boxed{
\int_{U(N)}
e^{bT^2+\sum_{m\ge2}\beta_m|P_m|^2/m}
I_0(2asT)\,dU
\le\mathcal Z_\delta
\exp\left[\frac{a^2s^2}{1-b}\right].
}
\tag{11}
\]

To obtain it, use the common gauge rotation to write the Bessel factor as a first linear source. Linearize the nonnegative quadratic coefficients, apply the linear Haar bound, and complete the first Gaussian with its shifted mean. Its integral is exactly
\((1-b)^{-1}\exp[a^2s^2/(1-b)]\); all higher modes give the remaining product in (6). The bound holds at every canonical rank. Finite-mode approximants pass to the complete bath by (5)–(7).

Since \(b\le1/400\) and \(a^2\le4\),

\[
\frac{a^2}{1-b}-1
\le\frac{1201}{399}.
\tag{12}
\]

Equations (10)–(12) give, for any fixed \(c>0\),

\[
|I_N[\chi\mathbf1_{\{s\le cN\}};F_0]|
\le
2e^{16/3}\mathcal Z_\delta c^2N^2
\exp\left[\frac{1201}{399}c^2N^2\right].
\tag{13}
\]

Taking \(c=1/13\) proves

\[
\boxed{
\limsup_NN^{-2}\log
(1+\sup_X|I_N[\chi\mathbf1_{\{s\le N/13\}};F_0]|)
\le
\frac{1201}{67431}
<\frac{12}{625}.
}
\tag{14}
\]

The family includes all remaining Gaussian fields and gauge configurations. Its first-field radius grows linearly with \(N\), rather than as \(N\sqrt{\delta_N}\).

## Entire exterior

For the exterior, keep the exact gauge trace bound \(T\le N\). Equation (8) gives

\[
I_0(2asT)\le e^{4Ns}.
\]

Bounding only the first scalar contribution by \(e^{bN^2}\), then integrating the full higher positive bath, gives

\[
\begin{aligned}
|I_N[\chi\mathbf1_{\{s\ge4N\}};F_0]|
\le{}&2e^{16/3}\mathcal Z_\delta e^{bN^2}
\int_{4N}^{\infty}2s e^{-s^2+4Ns}\,ds.
\end{aligned}
\tag{15}
\]

The last integral is at most two. Indeed, translating \(v=s-2N\) gives

\[
e^{4N^2}\left[
e^{-4N^2}
+4N\int_{2N}^{\infty}e^{-v^2}\,dv
\right]\le2.
\]

Because \(b\le\delta_N/4\to0\), (15) proves

\[
\boxed{
\limsup_NN^{-2}\log
(1+\sup_X|I_N[\chi\mathbf1_{\{s\ge4N\}};F_0]|)
\le0.
}
\tag{16}
\]

No first-field or higher-field tail has been dropped. The endpoints of the radial cuts have Gaussian measure zero.

## Transfer to the whole contact remainder

For any original radial mask \(\psi\), the completed eleventh hierarchy gives the exact inserted identity

\[
I_N[\psi;F_0]
=\mathcal Q_N[\psi;F_0]
+\mathcal U_N^\le[\psi;F_0]
+\mathcal D_N^{\rm new}[\psi;F_0].
\tag{17}
\]

Here \(\mathcal Q_N\) and \(\mathcal U_N^\le\) are the two complete evaluated contact families. On their actual bounded-height string contours,

\[
|F_0|\le1+\exp[O(\delta_N^2N^2)].
\]

Consequently both families in (17) retain cap \(4/243\) for every \(\psi\), including either first-field radial event above. This uses an entire insertion with its proven growth bound; no hard gauge selection is transported.

The remaining current of the previous batch is precisely

\[
\mathcal D_N^{(11)}[\psi]
=\mathcal D_N^{\rm new}[\psi;F_0].
\tag{18}
\]

Subtracting the two evaluated sums in (17) from (14) and (16) gives

\[
\boxed{
\begin{aligned}
\limsup_NN^{-2}\log
(1+\sup_X|\mathcal D_N^{(11)}
[\chi\mathbf1_{\{s\le N/13\}}]|)
&\le\frac{1201}{67431},\\
\limsup_NN^{-2}\log
(1+\sup_X|\mathcal D_N^{(11)}
[\chi\mathbf1_{\{s\ge4N\}}]|)
&\le\frac4{243}.
\end{aligned}
}
\tag{19}
\]

The first maximum uses \(4/243<1201/67431\). These are bounds for the whole signed contact sum: every old occupation, new occupation, deformed bulk, and crossing endpoint in (18) is present.

Define

\[
\mathcal D_N^{(12)}[\chi]
=\mathcal D_N^{\rm new}
\left[\chi\mathbf1_{\{N/13<s<4N\}};F_0\right].
\tag{20}
\]

Then

\[
\boxed{
\mathcal D_N^{(11)}[\chi]
=\mathcal D_N^{(12)}[\chi]+\mathcal L_N[\chi],
\qquad
\limsup_NN^{-2}\log(1+\sup_X|\mathcal L_N[\chi]|)
\le\frac{1201}{67431}.
}
\tag{21}
\]

The discarded current \(\mathcal L_N\) is exactly the sum of the two completed radial pieces in (19). No return-order mask or new field variable is used.

## Original coefficient consequence

Set \(\chi=\chi_{\rm ann}\), retaining the original full-field event. On the two quarter-root arcs outside the previously controlled phase union, replace the current in [extensive-defect-pressure.md](extensive-defect-pressure.md), equation (21), by (20). Outside the arcs, retain its original-unitary current unchanged.

The error in (21) is strictly below \(12/625\), so the common decomposition still has

\[
I_N=\mathcal E_N^{(12)}+\mathcal R_N^{(12)},\qquad
\limsup_NN^{-2}\log(1+\|\mathcal E_N^{(12)}\|_\infty)
\le\frac{12}{625}.
\tag{22}
\]

At \(\alpha_\star=(1,544/3375,544/3375,0)\), the previously proved original four-charge transfer therefore keeps the local gap \(39/5000\) and the complete Gaussian gap \(621/320000\) for \(\kappa\ge256\). Every original charge tail is included. This is a direct Cauchy consequence of the same slow torus and requires no pressure-transport assertion.

The native first-field route has sharper outer constants on its specific physical slice and marker domain. They are not substituted into (20): the present result is uniform over both complete quarter-root arcs and all transverse phases. Its positive discarded allowance also differs from a zero-pressure native carrier theorem.

The retained current (20) still contains the entire non-clock deformation and signed occupation problem. Its pressure is not estimated by this band restriction.
