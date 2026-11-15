# Momentum damping of the diffuse all-NS Gaussian

The complete diffuse all-NS frozen Gaussian retains the real target-momentum damping supplied by its positive input stubs. The deterministic gravitino source does not need to be bounded by a valence-dependent multiple of \(\sum_i|p_i|^2\). Instead, a fixed oscillator margin leaves a strictly negative fraction of the actual charge energy after the Bargmann integral. That fraction absorbs the diffuse source correction with one fixed odd-coordinate scaling.

The resulting arbitrary-valence estimate is

\[
\boxed{
\sum_I\left\|
e^{t\sum_iN_{{\rm osc},i}}
[\eta_I]\,\mathcal V_{\rm diffuse}(p_1,\ldots,p_n)
\right\|
\le
A_L^n
e^{-a_L\alpha'\sum_i|x_i|^2
+b_{L,t}n\alpha'|\zeta|^2},}
\tag{1}
\]

when \(p_i=x_i+iy_i\) are neutral and the only imaginary parts are \(y_1=\zeta\), \(y_2=-\zeta\). All real background momenta are arbitrary. The estimate includes the actual overlapping smooth profiles, complete internal matter and ghost Gaussian, arbitrary external oscillator levels at the fixed weight, and every odd coefficient, in the previously specified finite-prescription class. It is a local vertex estimate and retains the existing finite-frequency limitation.

## Fixed geometric margin

Choose one fixed coordinate-circle enlargement inside the reserved puncture collars, still separated from the support of the diffuse gravitino. Write its intrinsic contraction as

\[
q=e^{-s},\qquad s>0.
\tag{2}
\]

It is the existing geometric collar margin, not a newly inserted modification of the vertex. The zero-mode factors continue to use \(q\).

Choose the requested oscillator weight \(t>0\) and a remaining smoothing parameter \(\sigma>0\) compatible with both the Grunsky estimate and the annular source map. If their available margins differ, reduce the reference enlargement or reserve a smaller positive \(\sigma\) once. Put

\[
D e_{im}=u^m e_{im},\qquad u=e^{-\sigma}<1,\qquad
\operatorname{Tr}D^2\le C_{\sigma}n.
\tag{3}
\]

The already weighted physical bosonic matrix and linear charged coefficient factor as

\[
N_0=DND,\qquad b_{Q,0}=Db_Q,\qquad \|N\|\le1.
\tag{4}
\]

Any remaining oscillator contraction has been absorbed in \(N,b_Q\). The real-charge energy inequality below survives that additional contraction with the same charge energy. The actual annular core derivative map has the compatible factorization

\[
\|dh_{\rm osc}(z)\|_{L^2(\mathrm{core})}
\le H_L\|Dz\|.
\tag{5}
\]

These are the source maps of [the annular calculation](string-external-source-map.md), with one common smoothing budget. The fixed negative oscillator intercepts and primary ghost weights cost only a constant per leg; they do not alter target-momentum damping.

Normalize target charges by

\[
Q_i^\mu=\sqrt{\frac{\alpha'}2}\,p_i^\mu
=X_i^\mu+iY_i^\mu.
\tag{6}
\]

The neutrality conditions \(\sum_iX_i^\mu=\sum_iY_i^\mu=0\) are essential. The common target momentum delta function and scalar constant-mode factor are retained as in the local vertex convention, and removed only when stating a bound on a fixed neutral momentum fiber.

## The actual deterministic core source

Let \(\mu_i\) be the prescribed uniform coordinate-circle measure on the enlarged \(i\)-th disk. For a real neutral charge vector \(X\), define

\[
\mu_X=\sum_iX_i\mu_i,\qquad
U_X(z)=-\int\log|z-w|\,d\mu_X(w),\qquad
E_X=-\iint\log|z-w|\,d\mu_X(z)d\mu_X(w).
\tag{7}
\]

Then

\[
E_X=\frac1{2\pi}\|dU_X\|_{L^2}^2\ge0.
\tag{8}
\]

The coordinate-circle source gives exactly the same derivative as the puncture source outside those disks. For a point outside a coordinate disk, the logarithmic potential is harmonic in its local puncture variable, so the angular mean-value identity replaces the center charge by its circle measure. For a capped scalar Green function, the extra metric-dependent terms have the form \(a(z)+a(w)\). Neutrality kills the \(z\)-dependent term; the other term changes only an irrelevant constant. Thus this replacement applies to the actual scalar classical derivative on the gravitino support.

In the component convention \(\kappa=1/(4\pi)\), the classical field induced by the vertex charge \(e^{iQX}\) is

\[
h_Q=\frac{i}{2\pi\kappa}(U_X+iU_Y).
\tag{9}
\]

The potentials \(U_X,U_Y\) are real. Hence their Hermitian derivative norm has no \(XY\) cross term:

\[
\boxed{
\|dh_Q\|_{L^2(\mathrm{core})}^2
\le
\frac1{2\pi\kappa^2}(E_X+E_Y)
=8\pi(E_X+E_Y).}
\tag{10}
\]

For ten target components, sum the energies. Together with (5), this bounds the full deterministic-plus-oscillator source by

\[
\|dh_Q(z)\|^2
\le C_L\left[
\sum_\mu(E_{X^\mu}+E_{Y^\mu})+\|Dz\|^2
\right].
\tag{11}
\]

The physical \(h_Q(z)\) is generally complex. It is not identified with a real joint electrostatic potential; (10)–(11) are the actual source inequalities needed below.

## Strict energy retained by the oscillator margin

For one chiral scalar, the charged body wavefunction is

\[
F_Q(z)=
\exp\left(c_Q+b_Q^Tz+\frac12z^TNz\right).
\tag{12}
\]

For real \(X\), let \(E_X=-2\operatorname{Re}c_X\). Its electrostatic inequality is

\[
E_X+\|z\|^2
-2\operatorname{Re}(b_X^Tz)
-\operatorname{Re}(z^TNz)\ge0.
\tag{13}
\]

Use real oscillator coordinates \(\xi=(\operatorname{Re}z,\operatorname{Im}z)\). Let \(\mathcal N\) be the real symmetric matrix representing \(\operatorname{Re}(z^TNz)\), and \(\ell_X\) the real vector representing \(\operatorname{Re}(b_X^Tz)\). Thus

\[
A_1=I-\mathcal N,\qquad
0\le A_1\le2I,\qquad
2\ell_X^Ty-y^TA_1y\le E_X
\tag{14}
\]

for all real \(y\). No inverse of the possibly singular \(A_1\) is needed.

Allow an additional positive oscillator penalty \(c\|Dz\|^2\) from the diffuse Gaussian, and set

\[
A_{u,c}=I-D\mathcal ND-cD^2,\qquad
\ell_{X,u}=D\ell_X.
\tag{15}
\]

For \(y=D\xi\), the fixed contraction gives

\[
\begin{split}
\xi^TA_{u,c}\xi
&=\|\xi\|^2-(1+c)\|y\|^2+y^TA_1y\\
&\ge
\frac{1+(1-c)u^2}{2u^2}\,y^TA_1y.
\end{split}
\tag{16}
\]

The last step uses \(A_1\le2I\). Maximizing the resulting quadratic form and applying (14) proves

\[
\boxed{
\ell_{X,u}^TA_{u,c}^{-1}\ell_{X,u}
\le\beta_c E_X,\qquad
\beta_c=\frac{2u^2}{1+(1-c)u^2},}
\tag{17}
\]

provided \((1+c)u^2<1\). In particular,

\[
\beta_0=\frac{2u^2}{1+u^2}<1,\qquad
1-\beta_0=\rho_u:=\frac{1-u^2}{1+u^2}.
\tag{18}
\]

This strict residual is the new ingredient. The earlier weaker inequality with coefficient one was sufficient for the free body vertex, but it left no explicit energy budget for the diffuse deterministic source.

## Retaining the scalar factor in the diffuse bound

In [the external diffuse Gaussian proof](string-external-gaussian-bound.md), keep the scalar body factor (12) exact before bounding the spin exterior integral. Its source estimate becomes, using (11),

\[
\|j\|_c+\|j\|_r
\le C_L\sqrt n+
C_L\epsilon\left[
\sqrt{\mathscr E_X+\mathscr E_Y}+v
\right],
\tag{19}
\]

where

\[
\mathscr E_X=2\sum_\mu E_{X^\mu},\qquad
\mathscr E_Y=2\sum_\mu E_{Y^\mu},\qquad
v^2=\|Dz_L\|^2+\|Dz_R\|^2.
\tag{20}
\]

The factor two counts the two conjugate scalar Bargmann sectors. Constants absorb the fixed target and component normalizations.

The existing high inverse and unnormalized low-spin estimate therefore give, at finite oscillator and internal cutoffs,

\[
\begin{split}
\|\mathcal V_{\epsilon\eta}(p,z_L,z_R)\|^2
\le{}&
e^{C_0n}|F_{Q,0}(z_L)|^2
|\overline F_{Q,0}(z_R)|^2\\
&\times
\exp\left[
C_1\epsilon^2(\mathscr E_X+\mathscr E_Y+v^2)
+C_2\epsilon\sqrt n
\left(\sqrt{\mathscr E_X+\mathscr E_Y}+v\right)
\right].
\end{split}
\tag{21}
\]

The exact positive input-stub factor is included in \(F_{Q,0},\overline F_{Q,0}\). The ghost factor and finite-prescription scalar correction are momentum independent and are included in \(e^{C_0n}\). The source dependence of the matter resolvent is exactly the one produced by the nonchiral action; no new momentum-dependent normalization has been introduced.

All constants in (21) are uniform in valence. In particular, the estimate does not replace \(E_X\) by \(C_Ln\sum_iX_i^2\), which would create an unnecessary valence-dependent loss.

## A fixed absorption choice

Choose

\[
c_*=\frac{1-u^2}{4u^2},\qquad
\rho_u=\frac{1-u^2}{1+u^2}.
\tag{22}
\]

Apply Young's inequality to the two linear terms in (21), with coefficients \(\rho_u/8\) for \(\mathscr E_X+\mathscr E_Y\) and \(c_*/2\) for \(v^2\). Their remaining terms are constants times \(n\).

Choose one fixed odd scaling, also satisfying all preceding spin and ghost inverse conditions, such that

\[
C_1\epsilon^2\le
\min\left\{\frac{\rho_u}{8},\frac{c_*}{2}\right\}.
\tag{23}
\]

Then the extra energy and oscillator penalties in (21) have coefficients

\[
d_E\le\frac{\rho_u}{4},\qquad
c\le c_*.
\tag{24}
\]

The modified Bargmann matrix obeys

\[
A_{u,c}\ge
\left[1-(1+c)u^2\right]I
\ge\frac34(1-u^2)I.
\tag{25}
\]

Moreover,

\[
\beta_c\le\frac{8u^2}{3+5u^2},\qquad
1-\beta_c-d_E\ge\frac{\rho_u}{2}.
\tag{26}
\]

Thus the diffuse correction is absorbed by a fixed fraction of the original charge energy. The required \(\epsilon\) depends on the geometric and oscillator margins, not on momentum, valence, or the magnitude of \(E_X\).

The uncharged determinant cost stays exponential. Indeed the quadratic integrand is dominated by \(\exp[(1+c)\|Dz\|^2]\), so its normalized Bargmann integral is at most

\[
\det(1-(1+c)D^2)^{-1}
\le
\exp\left[
\frac{(1+c)\operatorname{Tr}D^2}
{1-(1+c)u^2}\right]
\le e^{C_Ln}.
\tag{27}
\]

All these statements are cutoff independent.

The smoothing in (27) is essential. Replacing the correction by a coarse multiple of the entire joint electrostatic/Bargmann energy would also rescale the unsmoothed \(\|z\|^2\) term and produce an infinite oscillator-count determinant. The separated \(E_X+E_Y\) and \(\|Dz\|^2\) penalties above avoid that loss.

## Complex charges and the resulting estimate

The penalty \(cD^2\) is identical in the conjugate left and right worldsheet sectors. Consequently the exact Gaussian completion still cancels the \(XY\) mixed terms, as in [the complex-source calculation](string-complex-source.md). For the imaginary charge, (13) implies \(\|b_Y\|^2\le2E_Y\), while (25) gives

\[
\ell_{iY,u}^TA_{u,c}^{-1}\ell_{iY,u}
\le
\frac{2u^2}{1-(1+c)u^2}E_Y.
\tag{28}
\]

Combining (21)–(28), taking the square root of the Bargmann norm, restoring the odd scaling, and summing its \(2^{O(n)}\) coefficient family gives the energy-resolved bound

\[
\boxed{
\begin{split}
\sum_I\|[\eta_I]\mathcal V_{\rm diffuse}(p)\|_t
\le{}&A_L^n
q^{\sum_{i,\mu}[(X_i^\mu)^2-(Y_i^\mu)^2]}\\
&\times\exp\left[
-\frac{\rho_u}{2}\sum_\mu E_{X^\mu}
+K_u\sum_\mu E_{Y^\mu}\right],
\end{split}}
\tag{29}
\]

where one explicit nonsharp choice is

\[
K_u=1+\frac{\rho_u}{4}
+\frac{8u^2}{3(1-u^2)}.
\tag{30}
\]

The omitted fixed geometric/source constants enter the permitted size of \(\epsilon\) and \(A_L\); the residual parameters in (29)–(30) follow from the absorption choice above. The favorable real charge-energy factor in (29) may be dropped. The input-stub term then gives

\[
a_L=\frac{s}{2}>0
\tag{31}
\]

in the normalization of (1).

For two opposite imaginary momenta, the actual prescribed-circle energy satisfies

\[
\sum_\mu E_{Y^\mu}
=\frac{\alpha'}2|\zeta|^2\mathcal R_{12},
\qquad
\mathcal R_{12}\le C_Ln,
\qquad
\sum_{i,\mu}(Y_i^\mu)^2=\alpha'|\zeta|^2.
\tag{32}
\]

These facts yield (1), for example with \(b_{L,t}=s+K_uC_L/2\) after harmless enlargement of constants. The real damping in (1) is the full fixed zero-mode input-stub damping; it has not been spent on a bound for the diffuse classical mean.

For a general neutral imaginary charge vector, (29) is the precise statement. A valence-growing collection of imaginary background momenta is not assigned the two-probe bound (32). A coarse transport estimate gives \(E_Y\le C_Ln(\sum_i|Y_i|)^2\), which can cost \(n^2\sum_i|Y_i|^2\). This distinction does not affect arbitrary real background momenta in (1).

## Position-space use and frequency limit

Equation (1) supplies genuine real Euclidean Gaussian momentum damping for the diffuse all-NS frozen local vertex. It is therefore suitable for the existing analytic convolution estimates and for Fourier transformation before a massive/background-module estimate, with the same physical momentum normalization. It does not itself identify a curved RR background source or provide a massless inverse.

The factor \(\exp(bn\alpha'|\zeta|^2)\) remains. On a logarithmic two-current slice, \(\alpha'=hR_{\rm AdS}^2\) and \(R_{\rm AdS}|\zeta|\le C\log(1/h)\), its per-background-leg cost is \(e^{O(h\log^2(1/h))}\). Thus a strict zero-imaginary-momentum background-radius margin survives that slice.

At fixed \(h>0\), an absolute background series with norm \(\|B\|\) is still controlled only while \(A_L\|B\|e^{b\alpha'|\zeta|^2}<1\). The long-pants-chain charge-energy example already shows why a uniform positive tensor norm can incur a linear-in-valence imaginary-energy cost. The present absorption argument does not remove that limitation or prove all-frequency continuation.

The local finite-prescription comparison preserves (29), since its correction depends on the odd profiles and geometry but not on an external target-momentum rescaling. Physical sewing, the chosen global rigging section, Ramond matter spin insertions, and the thermal-current map remain separate from this damping theorem.
