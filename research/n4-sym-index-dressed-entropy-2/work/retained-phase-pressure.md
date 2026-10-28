# Pressure restriction inside the retained phase

Date: 2026-10-28. Status: analytic continuation of the exact phase cover; the universal entropy equality remains unresolved. The unit entry was reread in full. No numerical scan or independent review is used.

## Result

The [global phase cover](phase-cover.md) reduces the benchmark to the exact Cauchy sector

\[
\mathcal R=
\{\mathcal E_1>3/2,
\ \operatorname{dist}(\theta_x,\pi+2\pi\mathbb Z)>1/100\}
\]

on the radius \(|u|=|v|=|p|=1/2\), with \(|x|=e^{-\tau/N^2}\) and \(q=xuv/p\). It also implies \(\operatorname{dist}(\theta_x,2\pi\mathbb Z)>1/6\). This note imposes a further restriction on the actual gauge configurations in that retained integral.

For a gauge configuration, form two copies of its \(N\) eigenangles. Connect angle \(\varphi_i\) in the first copy to \(\varphi_j\) in the second if

\[
\operatorname{dist}(\varphi_i-\varphi_j-\theta_x,2\pi\mathbb Z)
\le\frac1{1000}.
\tag{1}
\]

If this bipartite graph has a matching covering at least \(19N/20\) vertices in each copy, the entire corresponding signed coefficient sector has benchmark upper rate at most

\[
\boxed{
\frac{42}{5}\log2+\frac3{125}
<\frac{738}{125}<6<S_*:=\frac{\pi\sqrt{15}}2.}
\tag{2}
\]

Thus the original target is unchanged if this complete sector is also discarded. A second exact sector reduction requires

\[
\boxed{\mathcal E_1|z_1|^2>3/2,
\qquad |z_1|^2>27/80.}
\tag{2a}
\]

Every remaining configuration therefore has both this macroscopic first moment and an extensive scalar-translation matching defect greater than \(1/20\). These are restrictions on one joint eigenvalue measure and on genuine subsets of the original signed Cauchy integral; no independent mode choice or modulus optimization is used.

A simultaneous deformation of the complete Cauchy and gauge cycles also proves the nonnegative action debit

\[
\frac\eta2|\mathcal R_N-\beta_N|_2^2
+\frac\kappa2\chi_{N,\delta}\frac{F_{g,N}^2}{1+F_{g,N}},
\tag{2b}
\]

with explicit rank-independent steps, all Haar and source costs included, and only a subquadratic Jacobian cost. The cutoff is one on configurations with a fixed scalar-contact gap and zero near a contact. On such a contact-free sector, complete gauge stationarity forces energy below \(15/8\); high-energy configurations have a uniform positive regular-force gap, even under the exact transverse charge constraint. Equations (22)–(33) give the complete statements and their limits.

An extensive matching defect does not imply a usable gauge motion. Connected scalar-contact chains may have highly nonuniform occupancy, and the pole-aware graph studied in [contour-flow.md](contour-flow.md) can lose mobility on such chains. The further force and contour results below keep that distinction explicit.

## Matching identity

For general \(0\le d\le1\) and \(\delta\ge0\), suppose a partial bijection matches at least \((1-d)N\) angles within angular error \(\delta\) after scalar translation. Write

\[
X=e^{i\theta_x},\qquad
z_m=\frac1N\sum_{i=1}^{N}e^{im\varphi_i}.
\]

Extend the partial bijection arbitrarily to a permutation \(\pi\). The two sums in

\[
(1-X^m)z_m
=\frac1N\sum_i
\left(e^{im\varphi_i}-e^{im(\varphi_{\pi(i)}+\theta_x)}\right)
\]

use the same eigenvalue measure. A matched pair contributes at most \(m\delta\), and an unmatched pair at most two. Hence

\[
\boxed{|1-X^m|\,|z_m|\le m\delta+2d
\qquad(m\ge1).}
\tag{3}
\]

The result does not require that the matching be unique or that the contact graph have any specified component structure. Since the graph is finite, the sector defined by its maximum matching size is measurable.

At the original scalar regulator \(r=e^{-\tau/n}\), \(n=N^2\), (3) gives

\[
|1-r^mX^m|\,|z_m|
\le m\delta+2d+\frac{\tau m}{n}.
\tag{4}
\]

## Complete finite-rank energy

Keep the exact source

\[
f_m=x^m+g_m,
\qquad g_m=(1-x^m)h_m,
\qquad h_m=1-
\frac{(1-u^m)(1-v^m)}{(1-p^m)(1-q^m)}.
\tag{5}
\]

On the balanced transverse radius \(t<1\), all four transverse moduli are at most \(t\), and direct subtraction gives

\[
|h_m|\le D(t)t^m,
\qquad D(t)=\frac6{(1-t)^2}.
\tag{6}
\]

The complete smoothed Haar energy of this empirical measure is

\[
\mathcal E_{t,r}(\boldsymbol\theta,\rho_N)
=\sum_{m\ge1}\frac{\operatorname{Re}g_m}{m}|z_m|^2
-\sum_{m\ge1}\frac{r^m(1-\cos m\theta_x)}m|z_m|^2.
\tag{7}
\]

The second term is nonpositive. Using (4), (6), and \(|z_m|\le1\) in the first term, without removing any source mode, yields

\[
\boxed{
\mathcal E_{t,r}
\le D(t)\left[
\frac{t}{1-t}\left(\delta+\frac\tau n\right)
+2d\log\frac1{1-t}
\right].}
\tag{8}
\]

At \(t=1/2\), this is

\[
\mathcal E_{1/2,r}
\le24\delta+48d\log2+\frac{24\tau}{n}.
\tag{9}
\]

This estimate includes the entire common moment sequence, including its scalar tail. The sign of the scalar term is used before any summation is bounded.

The exact finite-rank Weyl inequality in [contour-flow.md](contour-flow.md), equations (16)–(17), bounds the original Haar integrand by the exponential of \(n\mathcal E_{t,r}\), times its explicit singlet and Weyl prefactor. The logarithm of this prefactor is \(O_{t,\tau}(N\log(N+1))\). This pointwise inequality remains valid when the gauge integration is restricted to the matching sector. The gauge restriction may depend on the scalar phase; no contour deformation is needed for this bound.

## Original coefficient transfer

Let \(d_N^{\mathrm{match}}(a)\) be the full four-charge Cauchy integral restricted to both the retained phase region \(\mathcal R\) and the matching sector in (1). Take

\[
d=\frac1{20},\qquad \delta=\frac1{1000}.
\]

The matching size condition means at least \(\lceil19N/20\rceil\) pairs, so the bound is valid for every integer rank. On this phase region the transverse radius is \(1/2\). The inverse monomial weight is

\[
\exp\left[\tau a_1/n+(\log2)(a_2+a_3+a_4)\right].
\]

A fixed intensive window has only polynomially many lattice points. Equation (9) therefore proves, with \(H(\alpha)=\alpha_2+\alpha_3+\alpha_4\),

\[
\boxed{
\lim_{\epsilon\downarrow0}\limsup_N\frac1n
\log\left(1+\sum_{a\in W_{N,\epsilon}(\alpha)}
|d_N^{\mathrm{match}}(a)|\right)
\le\max\left\{0,
\left(H(\alpha)+\frac{12}{5}\right)\log2+\frac3{125}
\right\}.}
\tag{10}
\]

At \(\alpha_*=(5,3,3,0)\), use \(H=6\) and \(\log2<7/10\) to obtain (2). The source and the SU subtraction are complete, and the restricted array is not identified with an index of another theory.

The sum of this discarded array and the discarded phase array in [phase-cover.md](phase-cover.md) still has upper rate strictly below \(S_*\). The two triangle inequalities therefore show that the target equality at the benchmark is equivalent to the same equality for the remaining phase-and-gauge array. This is a target-decision equivalence, not a claim that an arbitrary unknown rate below the error ceiling is preserved.

The full four-charge Gaussian norm obeys the corresponding bound

\[
\limsup_N\frac1n\log
\|d_N^{\mathrm{match}}\|_{\kappa,\alpha}
\le
\left(H(\alpha)+\frac{12}{5}\right)\log2+\frac3{125}
+\frac{3(\log2)^2}{4\kappa}.
\tag{11}
\]

This follows by completing the square on the whole lattice; the restricted gauge sector need not preserve the original coefficient support. The strict benchmark gap persists for sufficiently large fixed \(\kappa\).

## Charge response

The same matching identity constrains the complete transverse charge response. Every derivative below imposes \(q=xuv/p\) first. Let \(D_j\) be any of \(u\partial_u,v\partial_v,p\partial_p\). If \(s=t^m\), logarithmic differentiation of the quotient in (5) gives

\[
\frac{|D_jh_m|}{m}
\le C(s):=\frac{2s(1+s)^2}{(1-s)^3}.
\tag{12}
\]

The two terms in each logarithmic derivative arise from its direct letter and the dependent \(q\) letter. This retains physical balance, including \(D_pq=-q\).

The limiting response is

\[
\mathcal R_j=
\operatorname{Re}\sum_{m\ge1}\frac{D_jg_m}{m}|z_m|^2.
\]

At finite rank the exact response includes \(|z_m|^2-1/n\), as in the contour note; its difference is \(O(1/n)\), uniformly in phases. Applying (3) and (12) gives

\[
|\mathcal R_j|
\le\delta\sum_{m\ge1}mC(t^m)
+2d\sum_{m\ge1}C(t^m).
\tag{13}
\]

At \(t=1/2\), isolate \(m=1\), for which \(C(1/2)=18\). For \(m\ge2\),

\[
C(2^{-m})\le\frac{200}{27}\,2^{-m}.
\]

Since \(\sum_{m\ge2}2^{-m}=1/2\) and \(\sum_{m\ge2}m2^{-m}=3/2\),

\[
\boxed{
|\mathcal R_j|
\le\frac{262}{9}\delta+\frac{1172}{27}d.}
\tag{14}
\]

The regulated finite-rank response has the same bound plus \(O_\tau(1/n)\). Hence a charge-matched limiting configuration with \(\mathcal R_2=\mathcal R_3=3\) must have

\[
d\ge\frac{27}{1172}
\left(3-\frac{262}{9}\delta\right)
\tag{15}
\]

whenever the parenthesis is positive. This is stronger than merely requiring a nonzero matching defect. It is not by itself a contour debit: a connected contact graph can satisfy (15), and an unconstrained force can remain nonzero while its pole-feasible projection vanishes.

## First moment

The quotient-domain theorem in [phase-cover.md](phase-cover.md) gives, at \(t=1/2\),

\[
\mathcal E_1\le\Psi(1/2)=\frac{40}{9},
\qquad
\sum_{m\ge2}\frac{[\operatorname{Re}(f_m-1)]_+}{m}
\le T_0<\frac38.
\]

Keeping the actual first moment in the complete Haar energy therefore yields

\[
\mathcal E_{1/2,r_N}(\boldsymbol\theta,\rho_N)
\le[\mathcal E_1]_+|z_1|^2+T_0+o(1),
\tag{16}
\]

uniformly in all physical phases and all empirical measures. The difference between the \(r_N\)-smoothed Haar coefficient and \(f_m-1\) contributes only \(o(1)\), by the additive smoothing error proved in the phase-cover note; the first-mode radial error is at most \(27\tau/n\).

On the retained phase region, \(\mathcal E_1>3/2\). The whole joint phase-and-gauge sector with \(\mathcal E_1|z_1|^2\le3/2\) consequently has coefficient upper rate at most

\[
6\log2+\frac32+T_0<S_*.
\tag{17}
\]

It can be discarded by exactly the same original-window and Gaussian argument as the preceding matching sector. Since \(\mathcal E_1\le40/9\), the remaining inequality forces \(|z_1|^2>27/80\), proving (2a). No positivity or independence of the remaining moments is assumed; every \(z_m\) still comes from the same gauge configuration.

## Stationary support restriction

The complementary force analysis is now complete in [balanced-force-phase.md](balanced-force-phase.md) and [stationary-gauge-moment.md](stationary-gauge-moment.md). The first note uses physical balance to prove the two implications

\[
\mathcal E_1\ge3/2
\ \Longrightarrow\ |\operatorname{Im}f_1|>1/1000,
\tag{18}
\]
\[
\operatorname{Im}g_1=0,\quad\mathcal E_1\ge3/2
\,\Longrightarrow\,
\operatorname{Im}g_2\ne0,\quad\mathcal E_1<18/5.
\tag{19}
\]

The distinction between \(f_1\) and \(g_1=f_1-x\) is essential: the latter can be real on the retained phase region. The bounds in (19), rather than an assumed nonvanishing of \(\operatorname{Im}g_1\), resolve that case.

For a finite-energy probability measure, the scalar cost is

\[
\frac12\sum_{m\ge1}\frac{|\widehat\mu_m|^2}{m},
\qquad \mu=\rho-T_{\theta_x}\rho.
\]

Its finiteness forces \(\mu\) to have no atom. Thus the atomic part of \(\rho\) is scalar-translation invariant. Irrational scalar phases permit no atoms, and rational phases permit only equal-weight complete translation orbits. These invariant components contribute zero energy and zero transverse response; their removal rescales both remaining quadratic moment functionals by the square of the remaining mass. The proof in the stationary note uses an elementary Fourier atom identity and retains the full scalar series.

Suppose the support has a fixed contact gap \(\delta>0\):

\[
\operatorname{dist}(\varphi-\psi\pm\theta_x,2\pi\mathbb Z)
\ge\delta\qquad
(\varphi,\psi\in\operatorname{supp}\rho).
\tag{20}
\]

The scalar imaginary force then tends uniformly to zero near the support. The complete force on that support equals the analytic regular force

\[
v_g(\varphi)=-2\sum_{m\ge1}\operatorname{Im}g_m\,
\operatorname{Im}(e^{im\varphi}\overline{z_m}).
\tag{21}
\]

A finite-energy measure satisfying (20) is non-atomic. If its complete force vanishes almost everywhere with respect to \(\rho\), analyticity therefore gives \(v_g\equiv0\), and hence

\[
(\operatorname{Im}g_m)z_m=0\qquad(m\ge1).
\]

If \(z_1=0\), its energy is at most \(T_0<3/8\). Otherwise (19) forces \(z_2=0\). Positivity of the \(3\times3\) Toeplitz matrix of the same probability measure gives \(|z_1|^2\le1/2\), and the full remaining positive tail starts at mode three. Consequently

\[
\boxed{\text{contact-free complete gauge stationarity}
\quad\Longrightarrow\quad
\mathcal E<\frac95+\frac3{50}=\frac{93}{50}<\frac{15}{8}.}
\tag{22}
\]

There is no exceptional phase locus left in this statement. If \(\mathcal E_1<3/2\), the original first-mode and tail budget already puts the energy below \(15/8\); thus (22) applies globally on the \(t=1/2\) boundary torus.

For each fixed support gap \(\delta\), compactness now gives a uniform constant \(\eta_\delta>0\) on the sector

\[
\mathcal E\ge15/8,\quad\text{(20)},
\qquad
\int v_g^2\,d\rho\ge\eta_\delta.
\tag{23}
\]

The exact charge-response constraint \(\mathcal R=(3,3,0)\), or any fixed closed tolerance about it, may be included. The force functional is continuous, the contact-gap condition is closed, and the energy is upper semicontinuous; a zero minimum would contradict (22). This is a joint moment statement, not a modewise force assertion. The stationary note also proves its regulated empirical transfer and a full-cycle contact-free deformation with a positive action debit.

## Joint signed contour

The charge-residual deformation and the contact-free gauge deformation can be made simultaneously. This yields a single coefficient estimate with both losses, rather than assuming that two unrelated upper bounds can be added.

Fix a compact charge window, and take \(A\) with
\(\|(a_2,a_3,a_4)/n\|_\infty\le A\). Work first on a complete fixed-radius Cauchy torus with \(|u|=|v|=|p|=t\), \(|x|=r_N\), and put

\[
\ell=-\log t,\qquad T=\sqrt t,
\qquad \beta_N=(a_2,a_3,a_4)/n.
\]

Let the exact source be \(S_N=\sum_m f_m\chi_m/m\), retaining the SU subtraction. Define on the original real cycle

\[
b_N=\operatorname{Re}\frac{DS_N}{n}-\beta_N,
\qquad
v_i=-2\sum_{m\ge1}\operatorname{Im}g_m\,
\operatorname{Im}(e^{im\varphi_i}\overline{z_m}),
\qquad F_N=\frac1N\sum_i v_i^2.
\tag{24}
\]

Fix \(0<\delta<\pi\). Use the exact cutoff \(\chi=\chi_{N,\delta}\) from the stationary note: it is zero if any scalar contact lies within \(\delta/2\), and one if every scalar contact is separated by at least \(\delta\). It is a smooth product over all ordered pairs, evaluated on the original configuration.

For explicit sufficient constants, put

\[
B(s)=\frac{2(4s+2s^2)}{(1-s)^2},
\qquad \mathscr D=s\frac d{ds},
\]
\[
C_0(T)=\sum_{m\ge1}mB(T^m),
\qquad C_2(T)=\sum_{m\ge1}m(\mathscr D^2B)(T^m),
\]
\[
R=3\sum_{m\ge1}(\mathscr DB)(T^m)+A,
\quad D_t=\frac6{(1-t)^2},
\quad V=\frac{4D_t t}{1-t},
\quad L=\frac{4D_t t}{(1-t)^2},
\]
\[
C_{\rm ch}=18C_2(T),
\qquad
C_{\rm ga}=\frac{\pi^2L^2}{8}
 +8V^2C_0(T)+\frac{V^2}{2\sin^2(\delta/4)}.
\tag{25}
\]

All sums converge at the fixed strict radius. The complete-source derivative bound in [contour-flow.md](contour-flow.md) gives \(\|b_N\|_\infty\le R\). Choose fixed positive steps

\[
\eta\le\min\left\{\frac\ell{12R},\frac1{2C_{\rm ch}}\right\},
\qquad
\kappa\le\min\left\{\frac\ell{8V},\frac1{2C_{\rm ga}}\right\}.
\tag{26}
\]

The simultaneous homotopy, with the source vectors evaluated on the original cycle, is

\[
\boldsymbol\theta_{\perp}(s)
=\boldsymbol\theta_{\perp}+is\eta b_N,
\qquad
\zeta_i(s)=\varphi_i+is H_i,
\]
\[
H_i=a_N\chi v_i,
\qquad a_N=\frac{\kappa F_N}{1+F_N},
\qquad 0\le s\le1.
\tag{27}
\]

The scalar fugacity is unchanged. The gauge displacement has sum zero and preserves SU. A transverse monomial has logarithmic charge norm at most three times its total degree in \(u,v,p,q\). The combined radius change obeys

\[
3\eta R+2\kappa V\le\ell/2.
\tag{28}
\]

Consequently the complete regular pair series remains absolutely convergent with majorant \(B(T^m)\). A scalar pole would require a scalar-contact argument to vanish. At such an argument \(\chi=0\), so every gauge displacement vanishes and \(|x|=r_N<1\) prevents the pole. The scalar factor is continued through its exact finite product, as in the stationary note. The whole Cauchy-times-Weyl cycle is therefore homologous to (27).

For clarity, the mixed regular-source remainder can be bounded directly from its monomial expansion. A term of total transverse degree \(r\) in Adams mode \(m\) acquires directional logarithmic derivative of modulus at most

\[
m\bigl(3r\eta\|b_N\|_\infty+2a_N\chi V\bigr).
\]

Use \((A+B)^2\le2A^2+2B^2\), the positive majorant \(B\), and at most \(n+1\le2n\) terms for the pair trace and SU subtraction. After the Taylor factor \(1/2\), the entire regular-source second-order cost is at most

\[
n\left[18C_2(T)\eta^2|b_N|_2^2
 +8V^2C_0(T)a_N^2\chi^2\right].
\tag{29}
\]

The complete first variation, including the Cauchy monomial, is

\[
-n\eta|b_N|_2^2-na_N\chi F_N+O_{t,\tau,\delta}(1).
\]

The scalar error is \(O(1)\), since its Poisson force is \(O(1-r_N)\) wherever \(\chi>0\). The Haar first real variation is zero. Its collision singularity in the second variation is canceled by
\(|v_i-v_j|\le L\operatorname{dist}(\varphi_i-\varphi_j,2\pi\mathbb Z)\). The exact Haar and scalar second-order costs are the other two terms in \(C_{\rm ga}\), proved in the stationary note. Equations (25)–(29) therefore give the full pointwise decrease

\[
\boxed{
\operatorname{Re}\mathcal A_N(1)-\operatorname{Re}\mathcal A_N(0)
\le-n\left[
\frac\eta2|b_N|_2^2
 +\frac\kappa2\chi\frac{F_N^2}{1+F_N}
\right]+O_{t,\tau,\delta}(1).}
\tag{30}
\]

Here \(\mathcal A_N\) denotes the complete logarithmic Cauchy-times-Weyl action. The first term uses the original physical charge response, and the second uses the actual pole-feasible cutoff. Neither is inserted by hand into a modulus estimate.

All derivatives of the graph in (27) grow at most polynomially in \(N\). The regular-source bounds control the transverse and gauge mixed derivatives; the product cutoff contributes at most polynomial powers of \(N\). The full matrix has dimension at most \(N+3\), so its Jacobian is at most \(\exp[O(N\log(N+1))]\). Dependence on the unchanged scalar phase creates no additional determinant, since its row is the identity.

Taking absolute values only after this homologous deformation gives the exact finite-rank estimate

\[
\boxed{
\begin{aligned}
|c_N(a)|\le{}&e^{O(N\log(N+1))}
r_N^{-a_1}t^{-(a_2+a_3+a_4)}\\
&\times\int_{SU(N)}dU\int_{\mathbb T^4}
\exp\left\{\operatorname{Re}S_N
-n\left[
\frac\eta2|b_N|_2^2
 +\frac\kappa2\chi\frac{F_N^2}{1+F_N}
\right]\right\}\frac{d^4\theta}{(2\pi)^4}.
\end{aligned}}
\tag{31}
\]

The constants are uniform on the original fixed charge window, and every source mode and SU factor is retained. Weyl smoothing gives the equivalent exponent

\[
\mathcal E_{t,r_N}(\theta,\rho_N)
-\frac\eta2|\mathcal R_{N,t,r_N}(\theta,\rho_N)-\beta_N|_2^2
-\frac\kappa2\chi_{N,\delta}
  \frac{F_N^2}{1+F_N}.
\tag{32}
\]

The cutoff in (32) is an actual finite-configuration quantity. It must not be replaced by a statement about the support of a weak limiting density.

To combine (31) with the mixed phase cover, leave the already discarded \(t=2/5\) antipodal scalar fibers unchanged and apply (27) to each complete \(t=1/2\) inner cycle elsewhere. Only after this whole-cycle equality is established, partition its original parameter domain into the low-phase, matching, low-first-moment, and remaining sets. The debit (30) is nonnegative everywhere, so every earlier error ceiling remains valid for these pulled-back pieces. No restricted transverse or gauge boundary is deformed in isolation.

On a fixed contact-free sector with regulated energy at least \(15/8\), (23) and its empirical transfer give \(F_N\ge\eta_\delta/2\) for all sufficiently large ranks. Its gauge debit in (32) is at least

\[
\frac\kappa2\frac{(\eta_\delta/2)^2}{1+\eta_\delta/2}>0,
\tag{33}
\]

in addition to the charge-residual debit. Its size has not been shown large enough to lower the entire sector to the gravitational rate. The force gap proves strict descent there; it does not replace a quantitative integrated-action comparison.

## Remaining action problem

The explicit zero-charge-residual witness in [charge-residual-witness.md](charge-residual-witness.md) remains inside the retained phase region. It proves that charge matching alone cannot lower the complete coefficient upper functional to the gravitational rate. Its nonzero gauge imaginary force identifies additional oscillation, but does not establish a legal deformation with a sufficiently large action decrease.

The current exact reduction leaves the full signed integral over nonreal phases \(\mathcal R\) and gauge configurations satisfying (2a), with scalar-translation matching defect greater than \(1/20\). Equation (32) is a globally justified action debit on this remaining task, and (22)–(23) show that high-energy contact-free measures cannot have zero regular force, even when their transverse response is exactly the target.

The contact-containing sector is still substantial. A long scalar orbit with unequal microscopic cluster populations can approximate a non-invariant smooth density while its contact graph remains connected. Its matching defect need not be small, and a contact cutoff can vanish on every such configuration. The separate contact-action analysis establishes this mechanism for the repaired graph. Thus the matching theorem does not rule it out, and a nonzero continuum force does not guarantee contour mobility.

The two unresolved obligations are quantitative: accumulate enough legal action decrease on the moving sector, and handle the microscopic contact sector without replacing the signed integral by its obstructed modulus functional. No benchmark lower bound, matching upper bound, or entropy counterexample has been established here.
