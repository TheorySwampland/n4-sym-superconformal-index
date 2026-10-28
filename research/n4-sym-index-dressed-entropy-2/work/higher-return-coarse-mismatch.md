# Higher-return coarse mismatch

Date: 2026-10-28. Eleventh exploration batch, baseline 036ef08. **An infinite family of actual higher-return terms is controlled; the full higher-return functional remains unevaluated.** The unit entry was reread in full, together with the tenth continuation. The derivation is analytic and retains the complete source, the original scalar normalization, and the canonical charge coefficient before Gaussian averaging. New statements await separately commissioned review.

## Result

The fourth physical mode has an exact positive damping coefficient
\[
\gamma_4(\delta,t)
=\frac{t^4}{(1-t^4)^2}
\left[\frac1{1-e^{-4\delta}}-\frac{1+t^4}{4}\right].
\tag{1}
\]
Its sharp uniform singular constant on \(t\in\{1/4,2/9\}\) is
\[
c_*=\frac{26244}{42837025}>\frac3{5000},
\qquad
\gamma_4(\delta,t)\ge\frac{c_*}{\delta}.
\tag{2}
\]
This coefficient is unchanged throughout the odd-marker domain
\[
\Omega_*=[0,11/10]+i[-1/20,1/2].
\]

For a return order \(n\), write
\[
z_j=e^{\delta/4+i\theta_j},\qquad
w_j=e^{-\delta/4+i\phi_j},\qquad
\Delta_4(\theta,\phi)
=\left|\sum_{j=1}^n e^{4i\theta_j}
-\sum_{j=1}^n e^{4i\phi_j}\right|.
\tag{3}
\]
Define the complete angular mask
\[
\boxed{
\chi_{n,\delta}
=\mathbf1\left\{
\Delta_4\ge\sqrt{\frac{6\delta}{c_*}}\,n
\right\}.}
\tag{4}
\]
It depends only on the two contour angle collections, is separately permutation invariant, and is independent of the Gaussian field, charge fugacity, and source marker. The mask is nonempty on an open set whenever \(\delta<2c_*/3\). For example, \(\theta_j=0\) and \(\phi_j=\pi/4\) give \(\Delta_4=2n\); a sufficiently small neighborhood remains inside the strict mismatch region. Its complement also contains open sets.

Let \(J=\lfloor N\delta/40\rfloor\), as in the completed tenth-batch theorem. Let \(\mathcal M_N\) be the limit of the finite canonically extracted, Gaussian-completed sums of all masked orders \(n>J\), precisely defined below. If
\[
0<\delta\le\frac1{100},
\qquad
N\delta\ge8\log(384/\delta^3),
\tag{5}
\]
then
\[
\boxed{
\sup_{\lambda\in\Omega_*}|\mathcal M_N(\lambda)|
\le\frac{16}{\sqrt\delta}
\exp\left[-\frac{N^2\delta^2}{100}\right].}
\tag{6}
\]
In particular, for \(\delta_N=1/\log(N+e)\), this complete high-return mismatch current tends to zero uniformly in \(\lambda\), and its added-one quadratic pressure is exactly zero through all sufficiently large integer ranks.

There is a genuinely quadratic deletion inside the same infinite family. For every fixed \(a>0\), let \(\mathcal M_{N,\ge aN}\) include every masked order \(n\ge\max\{J+1,\lceil aN\rceil\}\). Then
\[
\boxed{
\limsup_{N\to\infty}
\frac1{N^2}
\log\sup_{\lambda\in\Omega_*}
|\mathcal M_{N,\ge aN}(\lambda)|
\le-a^2.}
\tag{7}
\]
The convention is \(\log0=-\infty\). The entire intermediate family \(J<n<aN\) obeys (6), hence has zero added-one pressure. No return order below \(J\) is reestimated or added to the old cutoff.

## Exact input and fixed-mode constant

Use the actual family
\[
x=ie^{-\delta},\qquad u=v=it,\qquad
p=te^{-i\pi/4},\qquad q=e^{-\delta}p,
\qquad t\in\{1/4,2/9\}.
\]
The [cylindric theorem](cylindric-signed-pressure.md) and its [canonical-growth refinement](canonical-return-growth.md) supply the exact finite-order Gaussian contraction
\[
\mathcal E_n^{(\lambda)}
=\exp\left[
-\sum_{m\ge1}
\frac{v_m^{(\lambda)}A_mB_m}{m(1-x^m)}
\right],
\]
\[
A_m=\sum_j(z_j^m-w_j^m),\qquad
B_m=\sum_j(z_j^{-m}-w_j^{-m}),\qquad
v_m^{(\lambda)}
=\frac{h_m^{(\lambda)}}{1-h_m^{(\lambda)}}.
\tag{8}
\]
All scalar and regular modes occur in this expression. For \(m=4\), put \(a=t^4\), \(b=e^{-4\delta}\). The exact unmarked source is
\[
v_4=\frac{a[(3-a)+b(1+a)]}{(1-a)^2},
\qquad
\frac{v_4}{4(1-b)}
=\frac{a}{(1-a)^2}
\left[\frac1{1-b}-\frac{1+a}{4}\right],
\]
which proves (1).

For \(y>0\),
\[
\frac1{1-e^{-y}}
=\frac12+\frac12\coth(y/2)
\ge\frac1y+\frac12.
\]
Consequently the stronger inequality
\[
\gamma_4(\delta,t)
\ge\frac{c_t}{\delta}
+\frac{t^4}{4(1-t^4)},
\qquad
c_t=\frac{t^4}{4(1-t^4)^2},
\tag{9}
\]
holds for every \(\delta>0\). The two exact constants are
\[
c_{1/4}=\frac{64}{65025},
\qquad
c_{2/9}=\frac{26244}{42837025}.
\]
Since \(\delta\gamma_4(\delta,t)\to c_t\) as \(\delta\downarrow0\), the coefficient \(c_*\) in a uniform bound of the form \(c/\delta\) is sharp for the prescribed pair of transverse radii. This is a fixed-mode constant; it does not optimize the full nonlinear return problem.

## Retained damping

For a resonant mode \(m=4j\), let
\[
U_m=\sum_i e^{im\theta_i},\qquad
V_m=\sum_i e^{im\phi_i},\qquad
\rho_m=e^{m\delta/4}.
\]
The exact identity
\[
\Re(A_mB_m)
=|U_m-V_m|^2
-(\rho_m-\rho_m^{-1})^2\Re(U_m\overline{V_m})
\tag{10}
\]
retains a negative contribution
\(-\gamma_4|U_4-V_4|^2\) in the fourth mode. The existing complete source certificate bounds all nonresonant growth by \(4n^2\), and bounds the sum of all resonant compensation terms, including the fourth one, by \(\delta n^2/124\). Keeping the first term of (10), instead of dropping it, therefore gives
\[
\boxed{
\sup_{\lambda\in\Omega_*}|\mathcal E_n^{(\lambda)}|
\le
\exp\left[
\left(4+\frac{\delta}{124}\right)n^2
-\gamma_4\Delta_4^2
\right]
\le
\exp\left[5n^2-\frac{c_*}{\delta}\Delta_4^2\right].}
\tag{11}
\]
The step uses the exact signed resonant coefficient together with the already established complete nonresonant budget. It does not assume positivity of the process, the tilted Gaussian measure, or the canonical return.

On the mask (4), equation (11) yields
\[
\chi_{n,\delta}|\mathcal E_n^{(\lambda)}|
\le e^{-n^2}.
\tag{12}
\]
The threshold in normalized fourth-moment mismatch is of order \(\sqrt\delta\), so it tends to zero on the prescribed family. The theorem controls all orders above the existing cutoff within this shrinking mismatch region, rather than only a new finite segment of orders.

## Finite completion and infinite current

The order of operations is part of the definition. For a fixed finite order \(n\), multiply the exact conditional \(n\)-return contour integrand by \(\chi_{n,\delta}\). First take its canonical charge coefficient \([c^0]\Theta(c;x)\); then integrate the Gaussian field with the original normalized tilt \(d\nu_\lambda\). Call the resulting coefficient \(T_{N,n}^{\chi,(\lambda)}\). A bounded mask on the compact contour preserves the finite-order Gaussian integrability. Thus the finite-order calculation is legitimate and gives
\[
\begin{split}
T_{N,n}^{\chi,(\lambda)}
={}&\frac{(-1)^n}{n!}[c^0]\Theta(c;x)
\oint
\prod_{i=1}^n
\left[
\frac{dz_i}{2\pi iz_i}
\frac{dw_i}{2\pi iw_i}
S_N(w_i/z_i)
\right]\\
&\quad\times
\chi_{n,\delta}(\theta,\phi)
\det[\kappa_c(z_i,w_j)]_{i,j=1}^n
\mathcal E_n^{(\lambda)}(z,w),
\end{split}
\tag{13}
\]
with the unchanged complete thermal factors
\[
S_N(q)=\frac{q^{N+1/2}}{1-q},
\qquad
\kappa_c(z,w)=
\sum_{j\in\mathbb Z+1/2}
\frac{(z/w)^j}{1+(cx^j)^{-1}},
\qquad |c|=1.
\]
Formula (13) is the result of finite-order completion, not permission to replace the canonical coefficient by a fixed charge fugacity.

Let
\[
C_N(x)=\frac{(x;x)_N}{(x;x)_\infty},
\qquad
\mathcal M_{N,K}^{(\lambda)}
=C_N(x)\sum_{n=J+1}^{K}
T_{N,n}^{\chi,(\lambda)}.
\tag{14}
\]
The completed current in (6) is
\[
\boxed{
\mathcal M_N(\lambda)
=\lim_{K\to\infty}\mathcal M_{N,K}^{(\lambda)}.}
\tag{15}
\]
The limit is taken at each fixed \(N,\delta\), after canonical extraction and Gaussian integration of each finite partial sum. The uniform absolute estimate below proves its existence and holomorphy in the marker interior.

At every finite \(K\), (14) is a finite subtraction from the original ordered higher-return functional. Its exact complement is well defined by that subtraction. Since (15) converges, those complements also have a limit. This supplies an exact bounded subtraction for the parent route's remaining-current construction. It does not assert that one may Gaussian-average the unrestricted infinite masked Fredholm series, or that its complement equals such an interchanged infinite series. No full averaged infinite-series interchange is used.

## Sum over every higher order

The unchanged canonical and thermal estimates are
\[
|\kappa_c(z,w)|\le\frac{32}{\delta^2},
\qquad
|S_N(w/z)|\le\frac4\delta e^{-N\delta/2},
\qquad
|\Theta(c;x)|\le\frac4{\sqrt\delta}.
\tag{16}
\]
Hadamard's determinant inequality and \(n!\ge(n/e)^n\), followed by (12), therefore prove
\[
\boxed{
|T_{N,n}^{\chi,(\lambda)}|
\le\frac4{\sqrt\delta}
\exp\left[
-n^2-\frac{nN\delta}{2}
+n\log(384/\delta^3)
\right].}
\tag{17}
\]
This estimates a completed signed coefficient. The Gaussian signs were kept until (12); the calculation does not apply a positive norm to the original physical transfer.

Put \(Q=N\delta\) and \(n_0=J+1>Q/40\). Under (5),
\[
|T_{N,n}^{\chi,(\lambda)}|
\le\frac4{\sqrt\delta}
e^{-n^2-3nQ/8}.
\]
The successive summands decrease by a factor at most
\(e^{-(2n_0+1)-3Q/8}<1/2\). Hence
\[
\sum_{n>J}|T_{N,n}^{\chi,(\lambda)}|
\le\frac8{\sqrt\delta}
e^{-n_0^2-3n_0Q/8}
\le\frac8{\sqrt\delta}e^{-Q^2/100}.
\tag{18}
\]
The existing tail Euler-product bound gives \(|C_N|\le2\), proving (6). These estimates are uniform on the full marker domain.

For \(n\ge\lceil aN\rceil\), the same summation gives
\[
|\mathcal M_{N,\ge aN}|
\le\frac{16}{\sqrt\delta}
\exp\left[-\lceil aN\rceil^2
-\frac38\lceil aN\rceil N\delta\right]
\]
once \(\lceil aN\rceil>J\). Dividing by \(N^2\) and taking \(\delta=\delta_N\to0\) proves (7). The intermediate sum \(J<n<aN\) is bounded by the complete absolute sum (18). The raw bounds may be strict because further signed cancellation can occur; an equality for the negative raw rate is not claimed.

## Fixed mismatch

For a fixed \(0<\eta<2\), the mask \(\mathbf1\{\Delta_4\ge\eta n\}\) gives the more direct damping
\[
|\mathcal E_n|
\le\exp\left[-\left(\frac{c_*\eta^2}{\delta}-5\right)n^2\right].
\tag{19}
\]
For \(\delta\le c_*\eta^2/10\), its complete sum over \(n>J\) is at most
\[
\frac{16}{\sqrt\delta}
\exp\left[-\frac{c_*\eta^2}{3200}N^2\delta\right].
\tag{20}
\]
Thus this fixed coarse-mismatch current also has zero added-one quadratic pressure, with faster vanishing than (6). For every fixed \(a>0\), its subfamily
\(n\ge aN\sqrt\delta\) has the raw bound
\[
\limsup_N\frac1{N^2}
\log\sup_{\lambda\in\Omega_*}
|\mathcal M_{N,\eta,\ge aN\sqrt\delta}(\lambda)|
\le-c_*\eta^2a^2.
\tag{21}
\]
The proof uses the exact coefficient in (19) before taking the limit. These orders are parametrically higher than \(N\delta\).

## Restricted-mask robustness

Every bound above remains valid after replacing the mismatch mask by
\[
\chi_{n,\delta}(\theta,\phi)\,
\psi_{N,n,\delta,t}(\theta,\phi),
\qquad 0\le\psi_{N,n,\delta,t}\le1,
\tag{21a}
\]
where \(\psi\) is any measurable angle mask independent of \(\lambda\). The mask may depend on the indicated rank, return order, radius, and transverse parameter. The same assertion holds for the fixed-\(\eta\) mismatch mask. It follows directly from the pointwise damping and absolute bound already used in (12)–(18); no new integrability or interchange claim is required.

Thus intersecting the mismatch region with the complement of any other \(\lambda\)-independent measurable angular family preserves the complete infinite-sum estimate (6), the macroscopic raw cap (7), and the fixed-mismatch bounds (20)–(21). The finite-partial-sum definition (14)–(15) remains unchanged. The resulting sums converge uniformly on \(\Omega_*\), are holomorphic in its interior, and are continuous on its closure. The independence from \(\lambda\) is essential to this holomorphic-marker statement. A separate argument is still needed if an additional family is to be integrated as a complete fieldwise tail.

## Precise remaining agreement

The mask tests the first moment of the fourth-power pushforward, not equality of the whole pushforward measure. This distinction is forced by the physical source. For \(m=8k\), the exact mode is
\[
v_m=\frac{(1-r^m)t^m}{1-t^m},
\qquad
\frac{v_m}{m(1-r^m)}
=\frac{t^m}{m(1-t^m)}.
\tag{22}
\]
It has no \(1/\delta\) enhancement. By contrast, for \(m\equiv4\pmod8\),
\[
\frac{v_m}{m(1-r^m)}
\ge
\frac{4t^m}{m^2(1-t^m)^2\delta}
+\frac{t^m}{m(1-t^m)}.
\tag{23}
\]
Thus the singular resonant damping sees odd harmonics of the fourth-power variable. Even agreement in every singularly damped harmonic would still allow differences in its even harmonics. Agreement only in the fourth mode leaves still more freedom, including redistribution among the four root sheets.

The unestimated exact complement therefore contains the complete high-return contribution where \(\Delta_4/n=O(\sqrt\delta)\), together with the original ordering of its canonical and Gaussian operations. The calculation does not evaluate its signed rate. The preserved scalar normalization has zero quadratic cost on the physical slice, so the controlled contribution remains negligible after restoring it; no full transverse phase estimate or original four-charge coefficient-window theorem is inferred.
