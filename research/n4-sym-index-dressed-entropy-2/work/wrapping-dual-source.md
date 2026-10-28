# A regulator that controls the complete wrapping transport

Date: 2026-10-28. Sixth analytic batch. Status: complete scalar-regulator transfer, a uniform absolute transport bound, and a raw stable-source estimate; the physical small-radius pressure remains unevaluated. The new deductions await independent review.

The exact projected wrapping expansion can be estimated without an exponential scalar normalization loss after a legal change of regulator. Set

\[
\rho_N=\exp(-\tau_N/N^2),\qquad
\tau_N\longrightarrow\infty,\qquad \tau_N=o(N).
\tag{1}
\]

Both lower and upper complete signed torus pressures at this radius equal their values at every fixed positive regulator parameter. At (1), the full rank-to-wrapping transport, including every wrapping number, has subquadratic total variation. The complete stable index and every stable wrapping boundary correction also have zero added-one quadratic upper pressure. The remaining finite-rank defect is not bounded by this argument.

A fixed-regulator warning is quantitative. At \(x=e^{-\tau/N^2}>0\), every projected band \(aN\le k\le bN\), with \(0<a<b<\infty\), has a pure-scalar signed Fourier coefficient of quadratic rate \(\pi^2/(6\tau)\). Thus a local or Gaussian zero-rate statement for the stable correction cannot be directly reused as a raw boundary-pressure statement at fixed \(\tau\). This is an actual signed-band estimate, not a lower bound for the complete index. Its cost disappears at (1).

## Input and convention

The unit [entry](../ENTRY.md) was reread in full. The physical convention, all four fugacity variables, and the \(SU(N)\) subtraction remain those of [the original problem](../input/81-n4-sym-index-dressed-entropy.md). Only this unit was modified.

The exact projected expansion and kernel are those of [giant-graviton-assembly.md](giant-graviton-assembly.md), [projected-wrapping-pressure.md](projected-wrapping-pressure.md), and [middle-wrapping-assembly.md](middle-wrapping-assembly.md). Their Hall–Littlewood input is the coefficientwise single-sum theorem of [Huang, arXiv:2610.18452v1, Section 2](https://arxiv.org/html/2610.18452v1#S2). No continued brane integral is evaluated on an unproved contour.

Fix a transverse radius \(0<t<1\), retain

\[
|u|=|v|=|p|=t,\qquad q=xuv/p,
\]

and let every scalar and transverse phase vary independently. Write

\[
f_m=x^m+(1-x^m)h_m,\qquad
h_m=1-\frac{(1-u^m)(1-v^m)}
{(1-p^m)(1-q^m)},\qquad
G=\sum_{m\ge1}\frac{(1-x^m)h_m}{m}.
\tag{2}
\]

The exact rank convolution is

\[
\widetilde{\mathcal G}_{s,k}
=\sum_{d=0}^{s}Q_{d,k}(x)I_{s-d},
\tag{3}
\]
\[
Q_{d,k}(x)=
\frac{(-1)^{d+k}x^{k(k+1)/2}}
{(x;x)_\infty(x;x)_k}
e_d\bigl(\{1,x,x^2,\ldots\}\setminus\{x^k\}\bigr).
\tag{4}
\]

The endpoint conventions are \(I_0=(1-x)e^{-G}\) and \(I_1=1\). These conventions retain the same singlet factor in (3).

## Exact regulator freedom

Put

\[
D_N(x)=\prod_{j=2}^N(1-x^j),\qquad
P_N=D_NI_N,
\]
\[
\widetilde M_N(r)=
\sup_{\theta_x,\theta_u,\theta_v,\theta_p}
|P_N(re^{i\theta_x},te^{i\theta_u},
te^{i\theta_v},te^{i\theta_p})|.
\tag{5}
\]

The complete scalar continuation in [scalar-uniformity-cover.md](scalar-uniformity-cover.md) proves that \(P_N\) is holomorphic in the disk of radius

\[
R_N=e^{c_t/N},\qquad c_t=\tfrac14\log(1/t),
\]

and

\[
\log\widetilde M_N(R_N)
\le A_tN^2+O_t(N\log N)
\tag{6}
\]

for a finite explicit \(A_t\). This is a bound for the full source, not a transverse Taylor section.

The function \(\log\widetilde M_N(e^s)\) is nondecreasing and convex in \(s\). Apply the maximum principle and three-circle theorem at each transverse phase and take the supremum. Also \(\widetilde M_N(r)\ge1\): its full constant Fourier coefficient is one.

Fix \(\tau>0\). For \(\tau_N\ge\tau\), three-circle interpolation between \(\rho_N=e^{-\tau_N/N^2}\), \(r_N=e^{-\tau/N^2}\), and \(R_N\) gives

\[
0\le
\log\widetilde M_N(r_N)-\log\widetilde M_N(\rho_N)
\le
\frac{\tau_N-\tau}{c_tN+\tau_N}
\bigl(A_tN^2+O_t(N\log N)\bigr).
\tag{7}
\]

The right side is \(o(N^2)\) whenever \(\tau_N=o(N)\). For every \(\tau_N\ge\tau>0\), uniformly over the scalar phase,

\[
|D_N(x)|\le2^{N-1},\qquad
|D_N(x)|^{-1}
\le\prod_{j=2}^N(1-e^{-\tau j/N^2})^{-1}
=\exp[O_\tau(N\log N)].
\tag{8}
\]

Thus the passage between \(P_N\) and \(I_N\) changes either logarithmic supremum by \(o(N^2)\). Combining (7)–(8) proves

\[
\boxed{
\begin{aligned}
\liminf_N N^{-2}\log(1+M_N(\rho_N,t))
&=\liminf_N N^{-2}\log(1+M_N(r_N,t)),\\
\limsup_N N^{-2}\log(1+M_N(\rho_N,t))
&=\limsup_N N^{-2}\log(1+M_N(r_N,t)),
\end{aligned}}
\tag{9}
\]

where \(M_N(r,t)\) denotes the original full signed-index supremum. The same argument for two fixed positive parameters proves independence of the choice of fixed \(\tau\).

The four-charge Cauchy estimate is also unchanged at the entropy scale. At a coefficient \(a\),

\[
|c_N(a)|
\le M_N(\rho_N,t)
\exp\!\left[
\frac{\tau_Na_1}{N^2}
+\beta(a_2+a_3+a_4)\right],
\qquad \beta=-\log t.
\tag{10}
\]

In an original quadratic-charge window, the first exponent is \(O_\alpha(\tau_N)=o(N^2)\). Hence any upper pressure bound obtained at (1) has exactly the same conditional counterexample implication as in [global-scalar-convergence.md](global-scalar-convergence.md). For example, \(\tau_N=\sqrt N\) is admissible.

## Complete absolute transport bound

Let \(|x|=r=e^{-\delta}<1\). Every scalar coefficient of \((-1)^{d+k}Q_{d,k}\) is nonnegative. Consequently

\[
|Q_{d,k}(x)|
\le
\frac{r^{k(k+1)/2}}
{(r;r)_\infty(r;r)_k}
e_d\bigl(\{1,r,r^2,\ldots\}\setminus\{r^k\}\bigr).
\tag{11}
\]

Summing first over all \(d\ge0\) gives

\[
\sum_{d\ge0}
e_d\bigl(\{1,r,r^2,\ldots\}\setminus\{r^k\}\bigr)
=\frac{(-1;r)_\infty}{1+r^k}
=\frac{2(-r;r)_\infty}{1+r^k}.
\tag{12}
\]

Euler's identity with positive terms gives

\[
\sum_{k\ge0}
\frac{r^{k(k+1)/2}}{(r;r)_k}
=(-r;r)_\infty.
\tag{13}
\]

Therefore the complete kernel satisfies

\[
\boxed{
\sum_{d,k\ge0}|Q_{d,k}(x)|
\le
\frac{2(-r;r)_\infty^2}{(r;r)_\infty}
\le2\exp\!\left(\frac{\pi^2}{3\delta}\right).}
\tag{14}
\]

The last inequality follows by comparing decreasing positive functions with their integrals:

\[
\log(-r;r)_\infty
\le\delta^{-1}\int_0^\infty\log(1+e^{-s})\,ds
=\frac{\pi^2}{12\delta},
\]
\[
-\log(r;r)_\infty
\le\delta^{-1}\int_0^\infty-\log(1-e^{-s})\,ds
=\frac{\pi^2}{6\delta}.
\tag{15}
\]

There is no wrapping cutoff or scalar prefix in (14). In particular, (3) converges absolutely in \(k\) at every strict physical radius after the original rank projection. This convergence holds for the full physical source. The coefficientwise cardinal identity \(\sum_kQ_{d,k}=\delta_{d0}\) therefore gives the actual analytic equality

\[
\sum_{k\ge0}\widetilde{\mathcal G}_{s,k}=I_s
\tag{16}
\]

on this domain.

At (1), the logarithm of the transport cost divided by \(N^2\) is at most

\[
\frac{\pi^2}{3\tau_N}+O(N^{-2})\longrightarrow0.
\tag{17}
\]

This removes an exponential scalar loss before estimating the physical source. It does not estimate that source.

## Raw stable-source subtraction

Define

\[
G_t=\sum_{m\ge1}
\frac{4t^m+2t^{2m}}{m(1-t^m)^2},\qquad
L_t=\prod_{m\ge1}\frac{1+t^m}{1-t^m}.
\]

On every strict original torus with \(|x|\le1\), one has \(|G|\le2G_t\). The complete stable \(SU\) index is exactly

\[
I_\infty
=\frac{1-x}{(x;x)_\infty}\,
e^{-G}
\prod_{m\ge1}
\frac{(1-p^m)(1-q^m)}
{(1-u^m)(1-v^m)}.
\tag{18}
\]

Every nonscalar factor in (18), except the displayed harmless \(1-x\), is bounded above and below by a positive constant depending only on \(t\). Thus

\[
\boxed{
\sup_{\mathbb T^4}|I_\infty|
\le C_t\exp\!\left(\frac{\pi^2}{6\delta}\right),
\qquad C_t=2e^{2G_t}L_t^2.}
\tag{19}
\]

Let \(\mathcal K_N\subseteq\mathbb Z_{\ge1}\) be any selection of complete projected wrapping numbers, finite or infinite. The stable correction from [middle-wrapping-assembly.md](middle-wrapping-assembly.md) is

\[
\mathcal S_{N,\mathcal K}
=-I_\infty
\sum_{k\in\mathcal K_N}\sum_{d>N}Q_{d,k}.
\tag{20}
\]

Equations (14) and (19) now give

\[
\boxed{
\sup_{\mathbb T^4}|\mathcal S_{N,\mathcal K}|
\le2C_t
\exp\!\left(\frac{\pi^2}{2\delta}\right).}
\tag{21}
\]

At (1), both (19) and (21) have zero added-one quadratic upper pressure, uniformly in the wrapping selection. This is the raw torus estimate needed to extend the previous local and Gaussian stable-source deletion to the present pressure problem. The legal regulator transfer (9) is essential.

The remaining exact middle contribution is still

\[
\sum_{k\in\mathcal K_N}\sum_{d=0}^N
Q_{d,k}(x)\bigl(I_{N-d}-I_\infty\bigr).
\tag{22}
\]

No upper pressure below the gravitational tolerance has been proved for (22).

## Cumulative rank comparison

The transport bound has an exact upper-pressure interpretation. At the same external radius \(\rho_N\), put

\[
B_N=\max_{0\le s\le N}\sup_{\mathbb T^4}|I_s|,
\qquad
\mathcal W_N=
\sum_{s=0}^N\sum_{k\ge0}
\sup_{\mathbb T^4}|\widetilde{\mathcal G}_{s,k}|.
\tag{23}
\]

Then (3), (14), and (16) imply

\[
\boxed{
B_N\le\mathcal W_N
\le2(N+1)
\exp\!\left(\frac{\pi^2}{3\delta_N}\right)B_N,
\qquad \delta_N=\tau_N/N^2.}
\tag{24}
\]

This inequality keeps all modes, phases, wrapping numbers, and original ranks. It is not a comparison with an unprojected brane index.

Let \(\mathcal P(t)\) be the upper pressure of the original rank-\(N\) index at any fixed positive regulator. At (1),

\[
\boxed{
\limsup_NN^{-2}\log(1+B_N)
=\limsup_NN^{-2}\log(1+\mathcal W_N)
=\mathcal P(t).}
\tag{25}
\]

Here is the rank-uniform step in (25). Fix \(\epsilon>0\). For \(s\ge\epsilon N\), eventually \(\tau_Ns^2/N^2\ge\tau\), so \(\rho_N\le e^{-\tau/s^2}\). Scalar monotonicity of the normalized index and (8), now for \(D_s\), bound those ranks by their usual fixed-\(\tau\) supremum at a cost \(\exp[O_\tau(N\log N)]\). The definition of the limsup therefore gives rate at most \(\mathcal P(t)\).

For \(s<\epsilon N\), the original integral itself gives the uniform estimate

\[
\sup_{\mathbb T^4}|I_s|
\le
\frac{2e^{2G_t(s^2+1)}}{(\rho_N;\rho_N)_s}
\le
\exp[2G_t\epsilon^2N^2+O_{t,\tau}(N\log N)].
\tag{26}
\]

Indeed, dominate the scalar exponential by its positive real-scalar value, bound the complete regular source by \(2G_t s^2\), and evaluate the pure-scalar integral exactly. Sending \(\epsilon\downarrow0\) proves the upper bound. The lower bound follows from \(B_N\ge M_N(\rho_N,t)\) and (9). Equation (24) then proves the second equality in (25).

No corresponding equality between the cumulative-rank liminf and the original single-rank liminf is asserted. A cumulative maximum can smooth rank subsequences.

The same upper-pressure conclusion holds with the original rank fixed at \(N\) in the wrapping family. Indeed,

\[
M_N(\rho_N,t)
\le\sum_{k\ge0}\sup_{\mathbb T^4}
|\widetilde{\mathcal G}_{N,k}|
\le2\exp\!\left(\frac{\pi^2}{3\delta_N}\right)B_N.
\tag{25a}
\]

Thus the limsup rate of the middle expression is exactly \(\mathcal P(t)\). After this legal regulator change, taking the absolute value after each complete projected wrapping integral, and then summing all wrapping numbers, loses no quadratic upper pressure. This statement does not bound an unprojected brane contribution.

## Finite raw wrapping cutoff

The entire wrapping tail has a quantitative estimate. From (11)–(12), use \((r;r)_k\ge(r;r)_\infty\) and a geometric bound on the remaining Gaussian series:

\[
\begin{aligned}
\sum_{\substack{d\ge0\\k\ge K}}|Q_{d,k}(x)|
&\le
\frac{2(-r;r)_\infty}{(r;r)_\infty^2}
\sum_{k\ge K}r^{k(k+1)/2}\\
&\le
\frac{2}{1-r^{K+1}}
\exp\!\left[
\frac{5\pi^2}{12\delta}
-\frac{\delta K(K+1)}2\right].
\end{aligned}
\tag{26a}
\]

At (1), fix \(L>0\) and choose

\[
K_N=\left\lceil\frac{LN^2}{\sqrt{\tau_N}}\right\rceil=o(N^2).
\tag{26b}
\]

Then \(\delta_NK_N\to\infty\), so (26a) has logarithmic upper rate at most \(-L^2/2\). The full original source bound (26), now for every \(s\le N\), has upper rate at most \(2G_t\). Consequently

\[
\boxed{
\limsup_NN^{-2}\log
\sum_{k\ge K_N}
\sup_{\mathbb T^4}|\widetilde{\mathcal G}_{N,k}|
\le2G_t-\frac{L^2}{2}.}
\tag{26c}
\]

Choose \(L^2/2>2G_t\). The complete signed original index is then approximated uniformly on the entire physical torus by fewer than \(K_N=o(N^2)\) projected wrapping terms, with an exponentially small absolute error. Choosing \(L\) larger gives any prescribed negative error exponent.

For a concrete choice covering both small-radius targets, \(t\le1/4\) gives

\[
G_t\le\frac{(4+2t)t}{(1-t)^3}\le\frac83.
\]

Take \(\tau_N=\sqrt N\) and \(K_N=\lceil4N^{7/4}\rceil\). Equation (26c) then bounds the full raw tail by rate at most \(-8/3\), uniformly over all four phases.

This is a full-source raw-torus estimate. The earlier \(O(N)\) wrapping cutoff remains stronger on every fixed quadratic scalar coefficient prefix, but it does not control the unbounded scalar tail present in the torus supremum. Equations (26a)–(26c) address that distinct tail without changing the physical observable.

## A fixed-regulator signed-band obstruction

The distinction between (1) and fixed \(\tau\) can already be seen in an actual physical Fourier coefficient. Extract \(u^0v^0p^0\) from a complete projected wrapping term. This excludes every regular-source letter, so

\[
\bigl[\widetilde{\mathcal G}_{N,k}\bigr]_{u^0v^0p^0}
=
\frac{1-x}{(x;x)_\infty}
\frac{(-1)^kx^{kN+k(k+1)/2}}{(x;x)_k}.
\tag{27}
\]

This coefficient is also the transverse torus average at any fixed \(0<t<1\). Its modulus is therefore bounded above by the full transverse supremum.

Take \(x=r_N=e^{-\tau/N^2}\), with fixed \(\tau>0\), and let the band be \(\lceil aN\rceil\le k\le\lfloor bN\rfloor\), where \(0<a<b<\infty\). For the positive magnitudes

\[
T_{N,k}=
\frac{r_N^{kN+k(k+1)/2}}{(r_N;r_N)_k},
\]

one has, uniformly across the band,

\[
\frac{T_{N,k-1}}{T_{N,k}}
=(1-r_N^k)r_N^{-(N+k)}
=O_{\tau,b}(N^{-1}).
\tag{28}
\]

Consequently the entire signed band is its last summand times \(1+O_{\tau,b}(N^{-1})\). Since \(\log T_{N,\lfloor bN\rfloor}=O_{\tau,b}(N\log N)\), while

\[
-\log(r_N;r_N)_\infty
=\frac{\pi^2N^2}{6\tau}+O_\tau(\log N),
\tag{29}
\]

equation (27) proves

\[
\boxed{
\lim_NN^{-2}\log
\left|
\left[
\sum_{\lceil aN\rceil\le k\le\lfloor bN\rfloor}
\widetilde{\mathcal G}_{N,k}
\right]_{u^0v^0p^0}
\right|
=\frac{\pi^2}{6\tau}.}
\tag{30}
\]

The same constant is therefore a lower bound on that band's full phase-supremum upper pressure at every transverse radius. It is not a lower bound for the complete index, whose pure-scalar sector has zero quadratic pressure.

For completeness, the entire pure-scalar wrapping total variation is exactly

\[
\frac{1-r_N}{(r_N;r_N)_\infty}
(-r_N^{N+1};r_N)_\infty.
\tag{31}
\]

Its fixed-\(\tau\) rate is \(\pi^2/(4\tau)\); its rate at (1) is zero. The positive summands turn near \(k=N^2\log2/\tau\), whereas only \(O(N)\) projected terms can reach a prescribed quadratic scalar coefficient. Thus the finite-prefix cutoff cannot be imposed on a raw boundary supremum without further work.

The parameter \(\tau\) is freely selectable. Neither (30) nor (31) obstructs a strategy that first changes the regulator as in (1), or proves an upper bound \(B(t)+O(1/\tau)\) for every fixed \(\tau\) and then lets \(\tau\) increase. Equations (9), (14), and (21) make that freedom constructive for the entire original wrapping transport and its stable subtraction. The source-dependent pressure in (22) remains the unresolved part.
