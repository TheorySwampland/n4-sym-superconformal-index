# Complete linear-source phase debit

Date: 2026-10-28. Tenth analytic batch. Status: a uniform signed upper bound for the entire linear-source unitary integral, including every gauge configuration. Its real comparison pressure is evaluated exactly. The intended application is the macroscopic auxiliary-field annulus in [the complex gauge neighborhood](complex-gauge-neighborhood.md). This is an auxiliary Toeplitz theorem, not a bound on the original index by itself. The new derivation awaits independent review.

The unit entry and ninth continuation were reread. The argument uses the original Weyl integral and a direct holomorphic graph. It does not import an unproved global complex saddle or discard a gauge neighborhood. No numerical calculation or independent review was performed.

## Statement

Let \(V\) and \(W\) be real-valued periodic functions with analytic continuations to a fixed complex strip around the real circle. Write

\[
V(\theta)=v_0+\sum_{m\ge1}
\left(v_me^{im\theta}+\overline{v_m}e^{-im\theta}\right),
\]
\[
\rho_V(\theta)=1+\sum_{m\ge1}m
\left(v_me^{im\theta}+\overline{v_m}e^{-im\theta}\right).
\tag{1}
\]

Assume

\[
\rho_V\ge a>0,
\qquad
\int_{-\pi}^{\pi}|W'(\theta)|^2\frac{d\theta}{2\pi}
\ge\delta^2>0.
\tag{2}
\]

The normalization of \(\rho_V\) is one. Define the complete linear-source integral

\[
Z_N(V+iW)=\int_{U(N)}
\exp\left[N\sum_{j=1}^N
\{V(\theta_j)+iW(\theta_j)\}\right]dU,
\tag{3}
\]

with normalized Haar measure. Its real comparison pressure is

\[
P(V)=v_0+\sum_{m\ge1}m|v_m|^2.
\tag{4}
\]

There are \(d>0\) and \(C<\infty\) such that

\[
\boxed{
|Z_N(V+iW)|
\le\exp\left[N^2\{P(V)-d\}
+C N\log(N+1)\right].}
\tag{5}
\]

The constants are uniform on a compact family with common analytic-strip bounds and the strict margins (2). In particular, an auxiliary field whose imaginary linear potential stays in a compact set separated from constants has a uniform quadratic-rate loss relative to the **exact same real linear-source pressure**.

The unitary group in (3) belongs to the auxiliary Toeplitz representation. It does not add an abelian factor to the physical index. The application must retain the separately established relation of that representation to the original SU integral.

## Exact real energy and force gap

For a circle probability measure \(\rho\), let \(z_m=\int e^{im\theta}\,d\rho\). Its real Coulomb energy in the potential \(V\) is

\[
\begin{aligned}
\mathcal E_V(\rho)
&=v_0+2\operatorname{Re}\sum_{m\ge1}v_mz_m
-\sum_{m\ge1}\frac{|z_m|^2}{m}\\
&=P(V)-\sum_{m\ge1}
\frac{|z_m-m\overline{v_m}|^2}{m}.
\end{aligned}
\tag{6}
\]

The last sum may be infinite, in which case the energy is minus infinity. Assumption (2) makes \(\rho_V\) an admissible positive density with moments \(m\overline{v_m}\). It is consequently the unique real-energy maximizer, and its value is exactly (4).

Put

\[
q(\theta)=|W'(\theta)|^2,\qquad
Q(\rho)=\int q\,d\rho.
\]

At the real-energy maximizer,

\[
Q(\rho_V)\ge a\delta^2=:q_*>0.
\tag{7}
\]

The Fourier coefficients \(q_m\) decay exponentially. Cauchy–Schwarz in the norm from (6) gives

\[
|Q(\rho)-Q(\rho_V)|
\le
2\left(\sum_{m\ge1}m|q_m|^2\right)^{1/2}
\left(\sum_{m\ge1}
\frac{|z_m-m\overline{v_m}|^2}{m}\right)^{1/2}.
\tag{8}
\]

Thus a fixed neighborhood of the exact real-energy maximum has a uniformly positive imaginary phase force. This supplies the missing complete-complement statement: outside that neighborhood the real energy is already lower by a fixed amount.

## Uniform finite-rank smoothing

The preceding energy identity must not be inserted directly at an atomic empirical measure. Instead put \(b_N=e^{-1/N}\). For the Weyl Vandermonde, the elementary identity

\[
|1-b_Ne^{id}|^2
=b_N|1-e^{id}|^2+(1-b_N)^2
\]

gives

\[
|\Delta(U)|^2\le
b_N^{-N(N-1)/2}(1-b_N)^{-N}
\exp\left[-\sum_{m\ge1}
\frac{b_N^m}{m}|\operatorname{Tr}U^m|^2\right].
\tag{9}
\]

The prefactor has logarithm \(O(N\log(N+1))\). Completing the square in the smoothed Fourier energy yields

\[
\log\left(
|\Delta(U)|^2e^{N\sum_iV(\theta_i)}\right)
\le N^2\{P(V)-D_N(U)\}
+O(N\log(N+1)),
\tag{10}
\]
\[
D_N(U)=\sum_{m\ge1}\frac{b_N^m}{m}
\left|\frac{\operatorname{Tr}U^m}{N}
-m b_N^{-m}\overline{v_m}\right|^2.
\tag{11}
\]

Indeed, the constant from the square is
\(v_0+\sum m b_N^{-m}|v_m|^2=P(V)+O(N^{-1})\), uniformly under the stated analytic bounds.

For the empirical force

\[
Q_N(U)=\frac1N\sum_i|W'(\theta_i)|^2,
\]

the weighted version of (8) gives

\[
|Q_N-Q(\rho_V)|\le B\sqrt{D_N}+O(N^{-1}),
\tag{12}
\]

with one finite constant \(B\) uniform on the compact potential family. For example, fix a small \(\sigma>0\) inside the common analytic strip and use

\[
B=2\sup\left(\sum_{m\ge1}
m e^{\sigma m}|q_m|^2\right)^{1/2}.
\]

For sufficiently large \(N\), \(b_N^{-m}\le e^{\sigma m}\), and the difference between the smoothed center and the exact moments in (12) is \(O(N^{-1})\). If needed, enlarge \(B\) to a positive constant. Choose

\[
\varepsilon=\min\left\{1,\frac{q_*^2}{16B^2}\right\},
\qquad \gamma=q_*/2.
\tag{13}
\]

Then, uniformly for all sufficiently large ranks,

\[
D_N\le\varepsilon\quad\Longrightarrow\quad Q_N\ge\gamma.
\tag{14}
\]

This is a statement about every actual gauge configuration, not a support condition on its weak limit.

## Complete holomorphic graph

Let \(H=V+iW\), and set

\[
u_i=W'(\theta_i),\qquad
\theta_i\longmapsto\theta_i+i s u_i.
\tag{15}
\]

The field is held fixed during the straight homotopy. Choose uniform constants

\[
U_1=\sup|W'|,\qquad U_2=\sup|W''|,
\]

and a bound \(H_2\) for \(|H''|\) on a fixed smaller complex strip of half-width \(\sigma_0>0\). Take \(sU_1\le\min\{\sigma_0,1/4\}\).

This deforms the entire U-eigenvalue torus inside a region where the linear source is holomorphic. There are no scalar pair denominators in this auxiliary integral. The Vandermonde is a holomorphic Laurent polynomial, and a coincident pair remains coincident because its two values of \(W'\) agree. Thus no pole or unretained contact current occurs along (15).

The linear-source first variation is exactly

\[
\left.\frac{d}{ds}\operatorname{Re}
N\sum_iH(\theta_i+i s u_i)\right|_{s=0}
=-N\sum_i|W'(\theta_i)|^2=-N^2Q_N.
\tag{16}
\]

Its Taylor remainder is at most \(N^2s^2U_1^2H_2/2\). For a Haar pair, the exact modulus ratio is

\[
1+\frac{\sinh^2(s(u_i-u_j)/2)}
{\sin^2((\theta_i-\theta_j)/2)}.
\]

Since \(|u_i-u_j|\le U_2\operatorname{dist}_{\mathbb T}(\theta_i,\theta_j)\), its complete logarithmic cost is at most \(N^2s^2\pi^2U_2^2/4\). This bound extends through Haar zeros by continuity. Put

\[
C_2=1+\frac{U_1^2H_2}{2}+\frac{\pi^2U_2^2}{4}.
\tag{17}
\]

The graph Jacobian is diagonal, with

\[
\left|\prod_i(1+i sW''(\theta_i))\right|
\le e^{Ns^2U_2^2/2}.
\tag{18}
\]

Its logarithmic cost is subquadratic. Combining (10), (16), and (17), the pulled-back action is bounded by

\[
N^2\{P(V)-D_N-sQ_N+C_2s^2\}
+O(N\log(N+1)).
\tag{19}
\]

Choose the fixed positive step

\[
s=\min\left\{
1,\frac{\sigma_0}{U_1},\frac1{4U_1},
\frac{\gamma}{4C_2},
\sqrt{\frac{\varepsilon}{4C_2}}
\right\}.
\tag{20}
\]

On \(D_N\le\varepsilon\), (14) makes the action in braces at most \(P(V)-3s\gamma/4\). On its complete complement, \(Q_N\ge0\) and it is at most \(P(V)-3\varepsilon/4\). Hence (5) follows, for example with

\[
\boxed{d=\min\{s\gamma/2,\varepsilon/2\}>0.}
\tag{21}
\]

The normalized Weyl integral and (18) add no quadratic cost. Both regions were used only to estimate the pullback of one complete homologous cycle. No hard gauge boundary was deformed.

## Auxiliary annulus application

After the exact complex Gaussian shift in the analytic-neighborhood calculation, its Toeplitz symbol has a fixed real linear potential with \(\rho_V\ge a>0\), plus an imaginary real-valued potential generated by the remaining Gaussian variables. A bounded annulus of nonzero low auxiliary Fourier coefficients gives the margin \(\delta>0\) in (2). High Fourier coefficients cannot cancel that lower bound in flat \(L^2\).

For an infinite analytic Gaussian field, apply the theorem on a compact set in a weaker analytic norm. A finite head separated from zero supplies (2), while the norm bound supplies uniform strip constants. The large analytic-norm exterior and the sector with small head but large tail must still be estimated by their actual Gaussian covariance; they are not deleted by (5).

The result is stronger than an absolute Toeplitz comparison: it gives a fixed positive quadratic loss on the whole macroscopic annulus. In the intended strong-filter regime, the residual Gaussian shift costs only \(O(N^2/\Lambda)\). For sufficiently large fixed \(\Lambda\), (21) absorbs that cost. The central Toeplitz approximation and Gaussian exterior remain separate steps, supplied by the complete neighborhood argument.

No signed estimate for an auxiliary annulus is promoted here to a bound on the original filter complement. That complement remains an exact part of the original gauge integral.
