# Integrated Gaussian bound on a Schur phase tube

Date: 2026-10-28. Eighth analytic batch. Status: an evaluated complete Gaussian bound for the actual signed canonical integral on a new Schur phase tube across the entire scalar circle. A narrower full-circle tube and a wider quarter-root subregion have exponentially decreasing original macroscopic Gaussian annuli. The derivation awaits independent review. The complementary transverse phases remain uncontrolled; no complete four-phase pressure theorem or entropy counterexample is claimed.

The root guide, full unit entry, and current report at `650409a` were reread. The exact radial-cutoff transport is recorded in [integrated-canonical-exterior.md](integrated-canonical-exterior.md). The original Gaussian normalization and retained annulus are those of [gaussian-boundary-pressure.md](gaussian-boundary-pressure.md) and [gaussian-phase-remainder.md](gaussian-phase-remainder.md). No numerical scan, report edit, commit, deletion, or independent review was performed. The Markdown style skill was applied.

## Evaluated region

Retain the physical variables

\[
|u|=|v|=|p|=t\le\frac14,\qquad q=xuv/p,
\]
\[
h_m=1-\frac{(1-u^m)(1-v^m)}{(1-p^m)(1-q^m)},
\qquad g_m=(1-x^m)h_m,
\quad G=\sum_{m\ge1}\frac{g_m}{m}.
\tag{1}
\]

Write

\[
x=e^{-\delta+i\theta},\qquad
0<\delta\le\frac1{10},\qquad
\theta\in\mathbb R,
\tag{2}
\]

and impose the Schur phase tube

\[
\boxed{\left|\arg(u/p)\right|_{\mathbb T}\le\epsilon.}
\tag{3}
\]

Every scalar phase and every phase of \(p\) and \(v\) remains free. The tube (3) is independent of the previously controlled conjugate-flavor tube \(|\arg u+\arg v|_{\mathbb T}\le1/25\); it includes points outside that tube. Interchanging \(u\) and \(v\) gives the same theorem on \(|\arg(v/p)|_{\mathbb T}\le\epsilon\).

Let the \(Z_m\) be the original independent standard circular complex Gaussians and retain their original radial norm

\[
W_0=\sum_{m\ge1}\sqrt{|h_m|/m}\,|Z_m|.
\tag{4}
\]

Let \(I_N^\Psi\) be the contribution to the original \(SU(N)\) Gaussian completion with a bounded measurable radial insertion \(\Psi((|Z_m|)_{m\ge1})\). For every \(R\ge0\), assume

\[
|\Psi|\le\mathbf1_{\{W_0\ge R\}}.
\tag{5}
\]

The completed estimate is

\[
\boxed{
|I_N^\Psi|
\le C_t\exp\left[A_t(\delta)+7\epsilon^2N^2-\frac{R^2}{32}\right],}
\tag{6}
\]

where one may take

\[
C_t=2\exp\left[16\log\frac1{1-t}+\frac27\right],
\]
\[
A_t(\delta)
=16\sum_{m\ge1}
\frac{r^m+(128/7)t^m}{1-r^m},
\qquad r=e^{-\delta}.
\tag{7}
\]

The series in (7) is finite, with the explicit bound

\[
\boxed{
\begin{aligned}
A_t(\delta)\le{}&
\frac{16}{\delta}\left(3+\log\frac2\delta\right)\\
&+\frac{2048}{7}
\left[\frac{t}{1-t}
+\frac1\delta\log\frac1{1-t}\right].
\end{aligned}}
\tag{8}
\]

At the legal direct-Cauchy radius \(\delta_N=1/\log(N+e)\), the completed index therefore has upper added-one quadratic pressure at most \(7\epsilon^2\) on the entire scalar circle. In particular, \(\epsilon=1/20\) gives

\[
\boxed{7\epsilon^2=\frac7{400}<\frac{12}{625}<\frac{27}{1000}.}
\tag{8a}
\]

The middle quantity is the existing discarded pressure cap in [gaussian-phase-remainder.md](gaussian-phase-remainder.md). Adding this new tube does not increase that cap.

For the exact original annulus

\[
\Psi=\mathbf1_{\{N/200<W_0<10N\}},
\]

equation (6) gives

\[
\boxed{
\limsup_{N\to\infty}\frac1{N^2}
\log\sup_{\text{region (2)--(3)}}|I_N^\Psi|
\le7\epsilon^2-\frac1{1280000}.}
\tag{9}
\]

At \(\epsilon=1/4000\), the right side of (9) is \(-11/32000000\), so this narrower tube has an exponentially decreasing original annulus on the entire scalar circle. At \(\epsilon=0\), the complete Schur slice has zero full pressure and annulus upper rate \(-1/1280000\).

There is a wider region with the same strict annulus decay. If

\[
x=\omega e^{-\delta+i\eta},\qquad
\omega\in\{i,-i\},\qquad |\eta|\le\delta/4,
\qquad \kappa(g_1):=\frac{|g_1|+\operatorname{Re}g_1}{2}\le\frac45,
\tag{9a}
\]

the term \(7\epsilon^2N^2\) in (6) can be omitted. The Schur tube of width \(1/20\) lies inside this source domain, as proved below. Thus both quarter-root arcs have zero full pressure and annulus upper rate \(-1/1280000\) throughout (9a), including points outside the Schur tube. The logarithms in the negative-rate annulus statements have no added one; their added-one pressures are zero. These are full inward arcs, rather than root-center evaluations.

## Original radial cutoff and balanced field

For \(P_m=\operatorname{Tr}U^m\), the asymmetric field in the original completion is

\[
V_{\rm as}(U;Z)
=\sum_{m\ge1}\sqrt{h_m/m}
\left[(1-x^m)Z_mP_m+\overline{Z_m}\,\overline{P_m}\right].
\tag{10}
\]

At fixed rank, the original \(SU(N)\) contribution is exactly

\[
I_N^\Psi
=(1-x)e^{-G}
\int_{U(N)}dU\,
e^{\sum_{m\ge1}x^m|P_m|^2/m}
\mathbb E\left[\Psi e^{V_{\rm as}(U;Z)}\right].
\tag{11}
\]

The auxiliary \(U(N)\) integral in (11), together with its displayed prefactor, is the exact fixed-rank representation of the original \(SU(N)\) observable. The complete singlet subtraction remains present.

The signed restricted Gaussian average in (11) is unchanged if (10) is replaced by

\[
V_{\rm bal}(U;Z)
=\sum_{m\ge1}\sqrt{g_m/m}
\left[Z_mP_m+\overline{Z_m}\,\overline{P_m}\right].
\tag{12}
\]

This is the radial-cutoff lemma in [integrated-canonical-exterior.md](integrated-canonical-exterior.md), not a pointwise identification of Gaussian fields. Conditional on every radius \(\rho_m=|Z_m|\), the angle average of a single mode is

\[
\sum_{k\ge0}\frac{\left(g_m\rho_m^2|P_m|^2/m\right)^k}{(k!)^2}
\tag{13}
\]

in both conventions. The insertion \(\Psi\) depends only on these radii, so it is preserved. The fixed-rank full-mode passage follows by dominated convergence; both field exponentials have a common bound of the form \(e^{3NW_0}\), which is Gaussian integrable at each fixed rank. In finite-mode approximants the insertion remains the original \(\Psi\), including its dependence on the full \(W_0\).

This step is essential for (9). A balanced-field tail estimate alone would not control an unrelated cutoff in the asymmetric variables. Here the equality of the actual signed radial-cutoff integrals supplies the required bridge before any modulus is taken.

## Complete Gaussian quadratic tilt

The physical source satisfies the all-mode bound

\[
|h_m|\le8t^m.
\tag{14}
\]

Indeed, with \(s=t^m\le1/4\), subtraction of the numerator and denominator products in (1), using \(p^mq^m=x^mu^mv^m\), gives

\[
|h_m|\le\frac{4s+2s^2}{(1-s)^2}\le8s.
\]

Define deterministic weights

\[
\overline w_m=\sqrt{8t^m/m},\qquad
B_*=2\sqrt2,\qquad
\lambda=\frac1{32},\qquad
\varepsilon_m=\lambda B_*\overline w_m.
\tag{15}
\]

Since

\[
\sum_m\overline w_m
\le\sqrt8\frac{\sqrt t}{1-\sqrt t}\le B_*,
\qquad
\sup_m\overline w_m\le\sqrt2,
\]

weighted Cauchy–Schwarz gives

\[
\lambda W_0^2\le\sum_m\varepsilon_m|Z_m|^2,
\qquad
0\le\varepsilon_m\le\frac18,
\qquad
\sum_m\varepsilon_m\le\frac14.
\tag{16}
\]

Put \(\kappa(z)=(|z|+\operatorname{Re}z)/2=(\operatorname{Re}\sqrt z)^2\). Gaussian integration of the real part of (12) now gives the complete fixed-gauge bound

\[
\begin{aligned}
\mathbb E\exp\left[\lambda W_0^2+
\operatorname{Re}V_{\rm bal}(U;Z)\right]
&\le\prod_{m\ge1}(1-\varepsilon_m)^{-1}\\
&\quad\times\exp\left[
\sum_{m\ge1}\frac{\kappa(g_m)}{m(1-\varepsilon_m)}|P_m|^2
\right].
\end{aligned}
\tag{17}
\]

Every mode is included. The Gaussian normalization satisfies

\[
\prod_m(1-\varepsilon_m)^{-1}
\le\exp\left[\frac{\sum_m\varepsilon_m}{1-1/8}\right]
\le e^{2/7}.
\tag{18}
\]

Consequently the effective real Haar activities are

\[
\beta_m=\operatorname{Re}x^m+
\frac{\kappa(g_m)}{1-\varepsilon_m}.
\tag{19}
\]

The following estimates control these activities across the scalar circle and give a strict margin on the quarter-root source domain.

The activity estimates below use only \(\sup_m\varepsilon_m\le1/8\) and \(\sum_m\varepsilon_m\le1/4\). Thus they also apply to another radial Gaussian quadratic tilt satisfying these two bounds. The particular choice (15) is what supplies the original \(W_0\) tail in (6).

## Complete scalar circle

For a mode \(m\), put \(a=x^m\), \(b=v^m\), \(z=(u/p)^m\), and \(s=t^m\). The Schur source and its exact residual are

\[
g_m^{\rm S}=\frac{b(1-a)^2}{1-ab},
\qquad
g_m-g_m^{\rm S}
=\frac{(1-a)(1-b)(z-1)(p^m-ab)}
{(1-p^m)(1-abz)(1-ab)}.
\tag{19a}
\]

Therefore, with \(U_m=|1-x^m|\) and \(D_m=|1-(u/p)^m|\),

\[
|g_m|\le\frac{s}{1-s}U_m^2+L_sU_mD_m,
\qquad L_s=\frac{2s(1+s)}{(1-s)^3},
\qquad D_m\le m\epsilon.
\tag{19b}
\]

The exact relation \(\operatorname{Re}x^m=(1+r^{2m}-U_m^2)/2\) and \((1-\varepsilon_m)^{-1}\le8/7\) give

\[
\beta_m\le\frac{1+r^{2m}}2-c_sU_m^2+d_sU_mD_m,
\quad
c_s=\frac12-\frac87\frac{s}{1-s}\ge\frac5{42},
\quad d_s=\frac87L_s.
\tag{19c}
\]

Complete the square before replacing the scalar phase:

\[
\boxed{
\beta_m\le\frac{1+r^{2m}}2+E_m
\le\frac{1+r^m}2+E_m,
\qquad E_m=\frac{d_s^2D_m^2}{4c_s}.}
\tag{19d}
\]

The complete excess has a uniform summable quadratic bound

\[
\boxed{\sum_{m\ge1}\frac{E_m}{m}\le7\epsilon^2.}
\tag{19e}
\]

Here is an elementary first-mode and tail estimate. At \(s\le1/4\), \(d_s\le320/189\) and \(c_s\ge5/42\), so

\[
E_1\le\frac{10240}{1701}\epsilon^2.
\]

For every \(m\ge2\), one has \(s\le1/16\), \(d_s\le3s\), and \(c_s\ge89/210>2/5\). Hence

\[
\sum_{m\ge2}\frac{E_m}{m}
\le\frac{45}{8}\epsilon^2\sum_{m\ge2}mt^{2m}
\le\frac{31}{640}\epsilon^2.
\]

Their sum is less than \((61/10)\epsilon^2\), and in particular less than the convenient bound in (19e). No physical source order or mode is omitted in this estimate.

To retain a summable positive Haar reference, define

\[
a_m=\min\left\{\max(\beta_m,0),\frac{1+r^m}2\right\}.
\tag{19f}
\]

Equations (14), (19d), and (19f) give

\[
\beta_m\le a_m+E_m,
\qquad
1-a_m\ge\frac{1-r^m}2,
\qquad
0\le a_m\le r^m+\frac{128}{7}t^m.
\tag{19g}
\]

Since \(|P_m|\le N\), the complete Haar integral with activities \(\beta_m\) is bounded by the positive reference integral with activities \(a_m\), multiplied by

\[
\exp\left[N^2\sum_mE_m/m\right]\le e^{7\epsilon^2N^2}.
\tag{19h}
\]

The reference has a subquadratic product bound, evaluated below. This proves the full-circle estimate with a quadratic debit in the actual phase distance from the Schur locus.

## Quarter-root improvement

Throughout the quarter-root subregion (9a),

\[
\boxed{
\beta_m\le1-\frac{1-r^m}{16}
\qquad(m\ge1).}
\tag{20}
\]

Only the first mode needs the additional source condition in (9a). It gives directly

\[
\beta_1\le\frac1{40}+\frac87\frac45
=\frac{263}{280}<\frac{19}{20}
<1-\frac{1-r}{16},
\tag{20a}
\]

where \(r>9/10\) was used in the last comparison.

For the claimed Schur-tube inclusion, put \(z=u/p\). At \(z=1\), the exact Schur regular source is

\[
g_1^{\rm S}=\frac{v(1-x)^2}{1-xv}.
\tag{21}
\]

Subtraction before taking moduli gives the exact complete-source difference

\[
g_1-g_1^{\rm S}
=\frac{(1-x)(1-v)(z-1)(p-xv)}
{(1-p)(1-xzv)(1-xv)}.
\tag{22}
\]

The radial and angular bounds in (9a) imply

\[
r>\frac9{10},\qquad
|\eta|\le\frac1{40},\qquad
|1-x|^2\le\frac{41}{20},\qquad
|1-x|<\frac32.
\tag{23}
\]

Using \(t\le1/4\) and \(|z-1|\le1/20\), equations (21)–(23) give

\[
|g_1^{\rm S}|\le\frac{41}{60},
\qquad
|g_1-g_1^{\rm S}|
\le\frac32\frac{2t(1+t)}{(1-t)^3}\frac1{20}
\le\frac19.
\tag{24}
\]

Hence the Schur tube of width \(1/20\) satisfies

\[
\kappa(g_1)\le|g_1|\le\frac{143}{180}<\frac45.
\tag{25}
\]

For the second mode, (23) gives

\[
\operatorname{Re}x^2=-r^2\cos(2\eta)\le-\frac45.
\]

Equation (14) gives \(|g_2|\le16t^2\le1\), so

\[
\beta_2\le-\frac45+\frac87=\frac{12}{35}<\frac{15}{16}.
\tag{26}
\]

For every mode, writing \(q_m=r^m\) only within this paragraph,

\[
q_m|e^{im\eta}-1|
\le\frac14m\delta e^{-m\delta}
\le\frac14(1-q_m).
\tag{27}
\]

If \(m\ge3\) is nonresonant, then \(\operatorname{Re}\omega^m\le0\). Thus (14) and (27) imply

\[
\beta_m
\le\frac14(1-r^m)+\frac{128}{7}t^m
\le\frac14+\frac27
=\frac{15}{28}<\frac{15}{16}.
\tag{28}
\]

If \(4\mid m\), (27) gives

\[
|1-x^m|\le\frac54(1-r^m),
\qquad
|g_m|\le10t^m(1-r^m).
\]

Consequently

\[
\begin{aligned}
\beta_m
&\le r^m+\frac{80}{7}t^m(1-r^m)\\
&\le1-\frac{107}{112}(1-r^m),
\end{aligned}
\tag{29}
\]

where \(t^m\le1/256\) has been used. Equations (20a) and (26)–(29) prove (20), with no source-mode deletion and no Gaussian field-size cutoff. Equation (25) supplies the explicit tube contained in that source domain.

## Evaluated Haar and Gaussian integral

On the entire scalar circle, use \(a_m\) from (19f) and the excess \(E_m\). On the quarter-root source domain (9a), use \(a_m=\max\{\beta_m,0\}\) and no excess. Equations (19g) and (20) give in both cases

\[
0\le a_m<1,\qquad
1-a_m\ge\frac{1-r^m}{16},\qquad
a_m\le r^m+\frac{128}{7}t^m.
\tag{30}
\]

For nonnegative activities, the standard finite-rank power-sum norm inequality
\(\int_{U(N)}|p_\nu(U)|^2dU\le z_\nu\) gives

\[
\int_{U(N)}\exp\left[\sum_m\frac{a_m}{m}|P_m|^2\right]dU
\le\prod_m(1-a_m)^{-1}.
\tag{31}
\]

This follows directly by expanding the positive exponential and using Schur orthogonality: restricting Schur polynomials to at most \(N\) rows cannot increase the stable squared norm. Positivity then permits monotone completion of every mode and source order.

By \(-\log(1-a)\le a/(1-a)\), equation (30) bounds the logarithm of (31) by \(A_t(\delta)\) in (7). To obtain (8), use

\[
\sum_{m\ge1}\frac{r^m}{1-r^m}
\le\frac1\delta\left(3+\log\frac2\delta\right),
\qquad
\sum_{m\ge1}\frac{t^m}{1-r^m}
\le\frac{t}{1-t}+\frac1\delta\log\frac1{1-t}.
\tag{32}
\]

For the first estimate, split at \(\lceil1/\delta\rceil\), bound the initial sum by \(\delta^{-1}\) times a harmonic sum, and bound the remainder geometrically. The second follows from \((1-e^{-s})^{-1}\le1+s^{-1}\).

Finally, (5) implies

\[
|\Psi|\le e^{-R^2/32}e^{W_0^2/32}.
\]

Apply the radial transport in (12) to (11), take the modulus after that exact equality, and use (17)–(18) and (30)–(31). The entire-circle estimate also uses (19h). The complete \(SU(N)\) prefactor obeys

\[
|(1-x)e^{-G}|\le2e^{|G|},
\qquad
|G|\le16\sum_m\frac{t^m}{m}
=16\log\frac1{1-t}.
\tag{33}
\]

This proves (6) and its sharper quarter-root form. In particular, the proof has integrated the full original Gaussian source and the complete gauge measure; it does not stop at a new determinant or radial operator representation.

## Four Schur phase bands

The same full-circle estimate reaches four physical phase bands, without assuming invariance under a change of the angular fugacity radii. In (19a), the residual contains both \(u^m-p^m\) and \(1-(xv/p)^m\). Bounding either one by its phase distance and the other by its unconditional modulus gives

\[
|g_m-g_m^{\rm S}|
\le L_{t^m}|1-x^m|
\min\left\{|1-(u/p)^m|,
|1-(xv/p)^m|\right\}.
\tag{34}
\]

Since \(xv/p=q/u\) has modulus \(r\),

\[
\left|\arg(q/u)\right|_{\mathbb T}\le\epsilon
\quad\Longrightarrow\quad
|1-(q/u)^m|\le m(\delta+\epsilon).
\tag{35}
\]

Thus (6) holds on this second band with \(7\epsilon^2\) replaced by \(7(\epsilon+\delta)^2\). Interchanging \(u\) and \(v\) adds the other two bands. The resulting union is

\[
\boxed{
\min\left\{
|\arg(u/p)|_{\mathbb T},
|\arg(v/p)|_{\mathbb T},
|\arg(q/u)|_{\mathbb T},
|\arg(q/v)|_{\mathbb T}
\right\}\le\epsilon.}
\tag{36}
\]

Its asymptotic full-index upper pressure is at most \(7\epsilon^2\) whenever \(\delta_N\to0\) and \(A_t(\delta_N)=o(N^2)\). Its original annulus upper rate is at most \(7\epsilon^2-1/1280000\). The finite-radius mismatch \(|q|=rt\) is explicitly paid by (35), rather than discarded.

## Scope and remaining phase

At \(\delta_N=1/\log(N+e)\), equation (8) is \(O(\log N\log\log N)=o(N^2)\). The four full-circle bands (36), at width \(1/20\), have full-index upper pressure at most \(7/400\), below the existing discarded cap \(12/625\). The quarter-root source domain (9a) has exponentially negligible original macroscopic-field contribution. These are new deletions from the retained Gaussian/phase remainder. All four physical fugacity variables remain on their original legal torus, and their original coefficient extraction is unchanged.

The Schur phase bands have fixed transverse width across the whole scalar circle. The sharper quarter-root source domain has scalar width of order \(\delta_N\). It includes, for example, points near \(u=p=t\), \(v=it\), \(x=i r_N\), for which \(\arg u+\arg v\) stays away from the previously removed conjugate-flavor tube. These are open phase-region results, not only exact Schur slices or root-center evaluations.

The proof does not control the complementary transverse phases across the scalar circle or the quarter-root portion where \(\kappa(g_1)>4/5\). A nonzero stable amplitude on the controlled quarter-root source domain is a separate continuation; the present note supplies its complete Gaussian tail estimate. The original entropy proposition remains unresolved.
