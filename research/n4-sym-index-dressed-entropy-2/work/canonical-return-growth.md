# Canonical growth and the remaining high return

Date: 2026-10-28. Tenth exploration batch. Status: a new complete boundary bound, an explicit all-mode quadratic growth envelope, and a stronger growing-return deletion on one common marker domain. **Subquadratic growth of the remaining return is not proved. No positive signed corner amplitude refutes it either.** The derivations await separately commissioned review.

The full entry and ninth continuation were reread. Every estimate below retains the single canonical coefficient, diagonal odd-source \(\cosh\) terms, Hardy return, original singlet subtraction, and complete physical source. No report edit, commit, parameter scan, or independent review was performed.

The useful new reduction is concrete. On a smaller connecting domain, the entire top boundary has polynomial growth, and all return orders through \(\lfloor N/[40\log(N+e)]\rfloor\) are exponentially small. The original physical slice pressure is carried by one explicitly defined higher-return current on two remaining boundary segments. A genuinely signed improvement on those segments, or a bound for their complete higher-return sum, is still needed.

## Exact marked observable

Keep the original unstable family

\[
x=ir_N,\quad u=v=it,\quad p=te^{-i\pi/4},\quad q=r_Np,
\qquad t\in\{1/4,2/9\},
\]
\[
\delta_N=\frac1{\log(N+e)},\qquad r_N=e^{-\delta_N}.
\tag{1}
\]

Write \(f_m=x^m+(1-x^m)h_m\), \(g_m=(1-x^m)h_m\), and mark only odd pair-source occurrences:

\[
h_m^{(\lambda)}=
\begin{cases}h_m,&m\text{ even},\\\lambda h_m,&m\text{ odd},\end{cases}
\qquad f_m^{(\lambda)}=x^m+(1-x^m)h_m^{(\lambda)}.
\]

The full original singlet subtraction remains unmarked. Define

\[
G=\sum_mg_m/m,\qquad D_N(x)=\prod_{j=2}^N(1-x^j),
\qquad Z_\lambda=\prod_m(1-h_m^{(\lambda)})^{-1},
\]
\[
\boxed{
H_N(\lambda)=\frac{e^GD_N(x)I_N^{(\lambda)}}{Z_\lambda}
=\frac{(x;x)_N}{Z_\lambda}
\int_{U(N)}\exp\left[
\sum_m\frac{f_m^{(\lambda)}}m|P_m|^2\right]dU.}
\tag{2}
\]

The last equality is an exact normalization, not a different index. The old rectangle is
\(\mathcal R=[0,3/2]+i[-1/2,1/2]\), and its unknown growth is

\[
b_N(\mathcal R)=\log\max\{1,\sup_{\lambda\in\mathcal R}|H_N(\lambda)-1|\}.
\tag{3}
\]

No bound \(b_N(\mathcal R)=o(N^2)\) is obtained. For the physical point it is enough to use the smaller domain

\[
\boxed{\Omega_*=[0,11/10]+i[-1/20,1/2],}
\tag{4}
\]

which contains \(\lambda=1\) in its interior. All source-tilt normalizations are holomorphic and nonzero on a neighborhood of its closure.

## Complete boundary control

The [domain companion](../tmp/canonical-return-domain.md) proves a new full-source bound on the entire top edge of (4):

\[
\boxed{
\sup_{0\le a\le11/10}
\log(1+|H_N(a+i/2)|)=O(\log N).}
\tag{5}
\]

Its first marked letter has the strict real cap \(189/200\). Every higher mode is retained: the unmarked resonant product contributes only
\((r_N^4;r_N^4)_\infty^{-1}\), and the complete remaining comparison product is bounded independently of rank. The imaginary left edge was already controlled in the ninth batch.

The same domain has the strict complete transformed-source budget

\[
v_m^{(\lambda)}=\frac{h_m^{(\lambda)}}{1-h_m^{(\lambda)}},
\qquad
\boxed{
\sup_m|v_m^{(\lambda)}|\le11/12,\qquad
\sum_m|v_m^{(\lambda)}|<21/10.}
\tag{6}
\]

Equation (6) is a source budget. It does not, by itself, bound a trace, determinant, or canonical return. Its use in the integrated finite-order estimate below is explicit.

## Proved quadratic growth envelope

Let \(g_1^0=A_t+iB_t\) denote the boundary limit of the actual first regular source. Its exact values are

\[
A_{1/4}=\frac{186-16\sqrt2}{321-136\sqrt2},\qquad
B_{1/4}=\frac{40+72\sqrt2}{321-136\sqrt2},
\]
\[
A_{2/9}=\frac{4100-288\sqrt2}{7873-3060\sqrt2},\qquad
B_{2/9}=\frac{1116+1764\sqrt2}{7873-3060\sqrt2}.
\tag{7}
\]

Both \(A_t\) and \(B_t\) exceed one. Define the explicit comparison function

\[
q_t(\lambda)=
[A_t\operatorname{Re}\lambda-B_t\operatorname{Im}\lambda-1]_+.
\tag{8}
\]

There is a complete uniform bound

\[
\boxed{
\limsup_N\sup_{\lambda\in\mathcal R}
\left\{N^{-2}\log(1+|H_N(\lambda)-1|)-q_t(\lambda)\right\}\le0.}
\tag{9}
\]

Here is an all-mode proof. For \(m\ge2\), put
\(a_m=[\operatorname{Re}f_m^{(\lambda)}]_+\).
For odd \(m\ge3\), \(|\lambda|<8/5\), \(\operatorname{Re}x^m=0\), and the full source envelope give \(a_m\le(128/5)t^m\le2/5\). The nonresonant even modes are unmarked and uniformly separated from one. For \(4\mid m\), the actual \(h_m\) is real, nonnegative, and at most \(1/32\); consequently
\(1-f_m=(1-r^m)(1-h_m)\).
Thus, for all sufficiently large ranks,

\[
1-a_m\ge\tfrac12(1-r^m),\qquad
a_m\le r^m+(128/5)t^m\qquad(m\ge2).
\tag{10}
\]

Their complete positive Haar comparison product has logarithm at most

\[
\mathcal B_t(\delta)=
2\sum_{m\ge2}\frac{r^m+(128/5)t^m}{1-r^m}
=O_t\!\left(\delta^{-1}\log(1/\delta)\right).
\]

Clip only the first comparison activity at \(1-1/N\), and use \(|P_1|\le N\). The positive power-sum norm inequality then gives

\[
\int\left|e^{\sum_m f_m^{(\lambda)}|P_m|^2/m}\right|dU
\le N\exp\left[
N^2[\operatorname{Re}(\lambda g_1(r))-1+1/N]_+
+\mathcal B_t(\delta)\right].
\tag{11}
\]

The scalar factor in (2) costs \(O(1/\delta)\), and \(Z_\lambda^{-1}\) is uniformly bounded on \(\mathcal R\). Finally \(g_1(r)\to g_1^0\) uniformly at rate \(O(\delta)\). This proves (9), with no source or field deletion.

In particular, the old rectangle and the smaller domain have the explicit upper caps

\[
\limsup_N\frac{b_N(\mathcal R)}{N^2}
\le\frac32A_t+\frac12B_t-1,
\]
\[
\limsup_N\frac{b_N(\Omega_*)}{N^2}
\le\frac{11}{10}A_t+\frac1{20}B_t-1.
\tag{12}
\]

These are upper growth bounds, not evidence that either corner has positive signed pressure. The direct physical cap obtained from the same proof is \(A_t-1\); it remains above the required gravitational allowances at both target radii.

## A stronger completed-return deletion

The independent [cylindric theorem](cylindric-signed-pressure.md) supplies an exact periodic-Schur gap representation with its canonical charge coefficient retained. For each finite return order \(n\), Gaussian contraction is exact and has the factor

\[
\mathcal E_n^{(\lambda)}
=\exp\left[-\sum_{m\ge1}
\frac{v_m^{(\lambda)}A_mB_m}{m(1-x^m)}\right],
\]
\[
A_m=\sum_{j=1}^n(z_j^m-w_j^m),\qquad
B_m=\sum_{j=1}^n(z_j^{-m}-w_j^{-m}),
\qquad |z_j|=e^{\delta/4},\quad |w_j|=e^{-\delta/4}.
\tag{13}
\]

The fourth-multiple modes are unmarked and real positive in \(v_m/(1-x^m)\). Their exact sign bounds their complete contribution to \(\log|\mathcal E_n|\) by \(\delta n^2/124\). This is the proved resonant damping in the cylindric theorem, not an all-mode positivity assumption. The physical first nonresonant coefficient has the opposite real sign.

The smaller domain (4) improves the remaining complete sum. Put
\(q=t e^{\delta/2}\le50/199\) for \(\delta\le1/100\). The first mode satisfies

\[
\frac{|v_1^{(\lambda)}|e^{\delta/2}}{|1-ir|}
\le\frac{11}{12}\frac{200}{199}\frac57
=\frac{2750}{4179}<\frac{33}{50}.
\tag{14}
\]

Here \(|1-ir|>7/5\). The unmarked even nonresonant modes have \(|v_m|\le8t^m\), so their weighted sum is at most

\[
8\sum_{k\ge1}\frac{q^{2k}}{2k}
\le\frac{4q^2}{1-q^2}<\frac{27}{100}.
\tag{15}
\]

For odd \(m\ge3\), \(|\lambda|<5/4\) on (4), and therefore
\(|\lambda h_m|\le10t^m\le5/32\) and
\(|v_m^{(\lambda)}|\le(320/27)t^m\). Their complete weighted sum is at most

\[
\frac{320}{27}\sum_{\substack{m\ge3\\m\ {\rm odd}}}\frac{q^m}{m}
\le\frac{320}{81}\frac{q^3}{1-q^2}<\frac7{100}.
\tag{16}
\]

The three rational bounds sum to one. All nonresonant denominators other than the first are at least one. Since \(|A_mB_m|\le4n^2e^{m\delta/2}\), the exact contracted integrand thus obeys

\[
\boxed{
\sup_{\lambda\in\Omega_*}|\mathcal E_n^{(\lambda)}|
\le\exp[(4+\delta/124)n^2]\le e^{5n^2}.}
\tag{17}
\]

This uses every marked and unmarked mode. It is a bound after Gaussian contraction, not a replacement of the conditional process by a positive determinant.

The unchanged thermal and charge estimates of the cylindric theorem then apply with \(C=5\). Let

\[
J_N=\left\lfloor\frac{N\delta_N}{40}\right\rfloor.
\tag{18}
\]

For all sufficiently large integer ranks, the exact higher-return functional \(\mathscr R_{N,J_N}^{(\lambda)}\) satisfies

\[
\boxed{
\sup_{\lambda\in\Omega_*}
|H_N(\lambda)-1-\mathscr R_{N,J_N}^{(\lambda)}|
\le\frac{24}{\delta_N}e^{-N\delta_N/4}.}
\tag{19}
\]

The sufficient finite-rank conditions are
\(\delta\le1/100\) and \(N\delta\ge8\log(384/\delta^3)\), both automatic eventually on (1). Equation (19) improves the cutoff \(N\delta/1440\) proved uniformly on the old larger rectangle. It also improves the previously conservative physical-point cutoff \(N\delta/96\).

For clarity, the remaining functional is the original one from that theorem:

\[
\mathscr R_{N,J}^{(\lambda)}
=\frac{(x;x)_N}{(x;x)_\infty}
\int[c^0]\Theta(c;x)
\left\{\det(1-\mathsf K_{c,Z})
-\sum_{n=0}^{J}d_{N,n}(c,Z)\right\}d\nu_\lambda(Z).
\tag{20}
\]

The Fredholm tail is formed at fixed field, then canonically projected, then Gaussian averaged. Its integrability follows from the original canonical coefficient and the finite collection subtracted. Equation (20) is not an unproved interchange with the infinite sum of averaged orders. It remains holomorphic in the marker on the present domain.

## One remaining boundary current

Put \(L=11/10\), \(d=1/20\), and define

\[
\alpha_t=\frac{1-dB_t}{A_t},\qquad
\beta_t=\frac{LA_t-1}{B_t}.
\]

The only boundary portions not already controlled at zero quadratic rate are

\[
\Gamma_{\mathrm B}=\{a-id:\alpha_t<a\le L\},\qquad
\Gamma_{\mathrm R}=\{L+ib:-d\le b<\beta_t\}.
\tag{21}
\]

All other portions satisfy \(q_t=0\) in (9); the top edge has the stronger polynomial bound (5). Equation (19) transfers these controls to the same higher-return functional (20).

An exact remaining signed current can be defined by the oriented marker-boundary integral

\[
\boxed{
\mathcal J_N^{\rm rem}
=\frac1{2\pi i}
\int_{\Gamma_{\mathrm B}\cup\Gamma_{\mathrm R}}
\frac{\mathscr R_{N,J_N}^{(\lambda)}}{\lambda-1}\,d\lambda.}
\tag{22}
\]

Cauchy's formula for the holomorphic function (20) recovers its value at one by adding the integral over the controlled boundary. The latter has zero quadratic upper rate, as does the error in (19). The scalar and stable normalization of the physical index has zero rate in both directions. It follows that

\[
\boxed{
\frac1{N^2}\log(1+|I_N^{(1)}|)
-\frac1{N^2}\log(1+|\mathcal J_N^{\rm rem}|)
\longrightarrow0.}
\tag{23}
\]

This is a precise high-return carrier for the physical slice pressure. The two segments in (22) are summed with their original complex signs. They are not two positive contributions, and their return order is not identified with a gauge rank, source degree, or scalar-string count.

The harmonic form is useful for upper estimates. Let \(\mu_{\mathrm B}\), \(\mu_{\mathrm R}\) be the harmonic measures of the two segments seen from one in \(\Omega_*\). The domain companion gives their convergent explicit rectangle series. If the actual higher-return boundary growth has finite caps \(B_{\mathrm B}^{\rm ret}\), \(B_{\mathrm R}^{\rm ret}\), defined by the corresponding \(N^{-2}\log\max(1,\sup|\mathscr R|)\) limsups, then

\[
\boxed{
\limsup_N\frac1{N^2}\log(1+|I_N^{(1)}|)
\le\mu_{\mathrm B}B_{\mathrm B}^{\rm ret}
+\mu_{\mathrm R}B_{\mathrm R}^{\rm ret}.}
\tag{24}
\]

Thus only a sufficiently small weighted boundary cap is needed for pressure. Subquadratic growth on both segments is sufficient for zero pressure; the stronger amplitude scale of the ninth batch is optional. No improved caps for these actual higher-return functions are established here.

## Limitation of the available envelope

The proved pointwise boundary caps in (9) give a fully explicit harmonic upper estimate, but cannot improve the direct physical cap \(A_t-1\). Indeed set
\(\ell_t(\lambda)=A_t\operatorname{Re}\lambda-B_t\operatorname{Im}\lambda-1\), so \(q_t=\ell_t+[-\ell_t]_+\). With \(\omega_1\) the full boundary harmonic measure,

\[
\boxed{
\int_{\partial\Omega_*}q_t(\lambda)\,d\omega_1
=A_t-1+
\int_{\partial\Omega_*\cap\{\ell_t\le0\}}
[-\ell_t(\lambda)]\,d\omega_1
\ge A_t-1.}
\tag{25}
\]

The controlled edges have exactly zero pressure in this comparison. Their more accurate subquadratic amplitude information cannot remove the positive quadratic debit in (25). Consequently further rectangle optimization under this same modulus envelope is not a pressure solution. A true signed edge improvement or a controlled sum of (20) is the missing input.

The [corner companion](../tmp/canonical-return-corner.md) also leaves the status of the old rectangle explicit. At \(\lambda=3/2-i/2\), both real and imaginary parts of the first full marked letter exceed two, while the stable Gaussian precision remains positive. Its complete marked higher bath costs less than \(21/100+3\delta/2\) on the unitary contour, or \(7/25+81\delta/40\) on the specified complex annulus. These are evaluated transfer allowances. No signed positive lower amplitude is obtained, so the corner is not a counterexample to \(b_N(\mathcal R)=o(N^2)\).

The completed tenth-batch progress is the new boundary control (5), the actual growth envelope (9), the stronger full-mode return deletion (19), and the exact remaining current (22). The growth of that current and the complete unstable physical slice pressure remain open. This slice result is not a full transverse phase theorem or an original four-charge coefficient-window bound.
