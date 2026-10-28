# Exclusion of real phase boxes from the benchmark entropy

Date: 2026-10-28. Analytic signed-integral and coefficient-sector bound, awaiting independent review. The universal coefficient-window equality is unresolved.

The complete original index has a quadratic upper bound in the phase distance from every real fugacity point, uniformly at the scalar regulator. At the benchmark \(\alpha_*=(5,3,3,0)\), a fixed union of sixteen four-dimensional phase boxes contributes coefficient upper rate at most

\[
E_* = 6\log2+\frac{2209}{10^6}
<\frac{\pi\sqrt{15}}2.
\tag{1}
\]

Consequently the proposed equality at this benchmark is equivalent to the same equality for the complementary signed Cauchy integral. This excludes actual fixed phase regions in the original four-charge observable. It neither bounds the complementary region sharply nor proves a counterexample.

## Physical phase box

Use the original variables \((x,u,v,p)\), \(q=xuv/p\), and put \(n=N^2\). Fix \(0<t<1\) and \(\tau>0\). The torus is

\[
|x|=r_N=e^{-\tau/n},\qquad |u|=|v|=|p|=t,\qquad |q|=r_Nt.
\tag{2}
\]

Each of the four independent phases has a reference value zero or \(\pi\). There are sixteen such reference points. Let \(\vartheta_x,\vartheta_u,\vartheta_v,\vartheta_p\) be their signed deviations, with each absolute value at most \(\delta\). The deviation of the dependent \(q\) phase is

\[
\vartheta_q=\vartheta_x+\vartheta_u+\vartheta_v-\vartheta_p,
\qquad |\vartheta_q|\le4\delta.
\]

Write

\[
K_m=\frac{(1-u^m)(1-v^m)}{(1-p^m)(1-q^m)},\qquad
f_m=1-(1-x^m)K_m=x^m+g_m.
\tag{3}
\]

At the reference point every fugacity is real and has modulus less than one. Thus \(K_m^0\) is positive and

\[
K_m^0\ge k_0(t):=\left(\frac{1-t}{1+t}\right)^2
\quad\text{for every }m,N.
\tag{4}
\]

Define

\[
L(t)=\frac{2(1+t)}{(1-t)^2}
      +\frac{5(1+t)^3}{(1-t)^4},\qquad
B_1(t)=\frac{t}{(1-t)^2}.
\tag{5}
\]

Direct perturbation of the numerator and denominator of (3) gives

\[
|K_m-K_m^0|\le L(t)\,m t^m\delta.
\tag{6}
\]

Indeed, \(|u^m-(u^0)^m|,|v^m-(v^0)^m|,|p^m-(p^0)^m|\le mt^m\delta\), while the \(q\) difference is at most \(4mt^m\delta\). The numerator difference is at most \(2mt^m\delta(1+t^m)\), and the denominator difference is at most \(5mt^m\delta(1+t^m)\). Each denominator has modulus at least \((1-t^m)^2\), and the reference numerator has modulus at most \((1+t^m)^2\). These estimates give (5)–(6).

Choose

\[
0<\delta\le\delta_0(t):=
\min\left\{\frac{\pi}{4},\frac{k_0(t)}{2L(t)B_1(t)}\right\}.
\tag{7}
\]

Since \(mt^m\le B_1(t)\), all modes then satisfy

\[
\operatorname{Re}K_m\ge k_0(t)/2,\qquad
|\operatorname{Im}K_m|\le L(t)mt^m\delta.
\tag{8}
\]

## Quadratic phase penalty

For any complex \(K\) with positive real part and any \(z\) with \(|z|\le1\),

\[
\operatorname{Re}(zK-K)
\le |K|-\operatorname{Re}K
=\frac{(\operatorname{Im}K)^2}{|K|+\operatorname{Re}K}.
\tag{9}
\]

Apply (9) with \(z=x^m\). Equations (3) and (8) imply the complete mode bound

\[
[\operatorname{Re}(f_m-1)]_+
\le \frac{L(t)^2}{k_0(t)}m^2t^{2m}\delta^2.
\]

In particular,

\[
\boxed{
\sum_{m\ge1}\frac{[\operatorname{Re}(f_m-1)]_+}{m}
\le A(t)\delta^2,\qquad
A(t)=\frac{L(t)^2t^2}{k_0(t)(1-t^2)^2}.}
\tag{10}
\]

This is uniform in every physical phase in the boxes, all integer ranks, and the approaching scalar radius. The scalar tail is not truncated.

## Complete finite-rank Haar bound

For completeness, the passage from (10) to the actual index can be proved without an asymptotic variational assertion. The integrand is invariant under the central phase, so its normalized SU(N) and U(N) integrals agree. Write \(p_m(U)=\operatorname{Tr}U^m\).

For \(0<r<1\) and \(|z|=1\),

\[
|1-z|^2\le r^{-1}|1-rz|^2.
\]

Applying this to every Vandermonde pair and using Weyl integration gives

\[
\begin{aligned}
\log|\mathcal I_N|
\le{}& n\sum_{m\ge1}
       \frac{[\operatorname{Re}f_m-r^m]_+}{m}
       -\frac{N(N-1)}2\log r\\
&+N\sum_{m\ge1}\frac{r^m}{m}
       -\operatorname{Re}\sum_{m\ge1}\frac{f_m}{m}
       -\log N!.
\end{aligned}
\tag{11}
\]

The last two terms retain the original SU subtraction and the Weyl normalization. This is a bound on the complete signed index, obtained by a legitimate upper estimate.

Set \(r=r_N\) and \(D(t)=6/(1-t)^2\). The exact source satisfies

\[
|1-K_m|\le D(t)t^m,\qquad |g_m|\le2D(t)t^m.
\]

Because \(\operatorname{Re}x^m\le r_N^m\),

\[
[\operatorname{Re}f_m-r_N^m]_+
\le[\operatorname{Re}(f_m-1)]_+
       +\min\{1-r_N^m,\,2D(t)t^m\}.
\tag{12}
\]

Choose \(M_N=\lceil\log n/|\log t|\rceil\). Splitting only the error estimate at \(M_N\), while retaining the whole integrand, gives

\[
n\sum_{m\ge1}
\frac{\min\{1-r_N^m,2D(t)t^m\}}m
\le \tau M_N+\frac{2D(t)}{1-t}.
\tag{13}
\]

Also,

\[
\left|\sum_{m\ge1}\frac{f_m}{m}\right|
\le-\log(1-r_N)-2D(t)\log(1-t).
\]

Dropping only the favorable term \(-\log N!\), equations (10)–(13) prove the explicit estimate

\[
\boxed{\log|\mathcal I_N|
\le nA(t)\delta^2+B_{N,t,\tau},}
\tag{14}
\]
\[
B_{N,t,\tau}
=\tau M_N+\frac{2D(t)}{1-t}+\frac{\tau}{2}
 -(N+1)\log(1-r_N)-2D(t)\log(1-t)
=O_{t,\tau}(N\log(N+1)).
\]

Thus every fixed real-phase box has raw signed upper pressure at most \(A(t)\delta^2\). Unlike the real-parameter trace estimate, this statement covers a scalar phase arc of fixed width independent of rank.

## Original coefficient contribution

Let \(\mathcal C_\delta\) be the union of the sixteen boxes on the four-phase torus. Define \(d_N^{\mathrm{real}}(a)\) by the original four-dimensional Cauchy formula, integrating the exact index only over \(\mathcal C_\delta\), with its original inverse monomial weight. Let

\[
d_N^{\mathrm{comp}}(a)=c_N(a)-d_N^{\mathrm{real}}(a).
\]

The two restricted arrays can be complex; their sum is exactly the original signed coefficient. They are not asserted to be separate physical indices.

Put \(\beta=-\log t\) and \(H(\alpha)=\alpha_2+\alpha_3+\alpha_4\). The inverse monomial weight is

\[
r_N^{-a_1}t^{-(a_2+a_3+a_4)}
=\exp\{\tau a_1/n+\beta(a_2+a_3+a_4)\}.
\]

On every fixed intensive window the first term has only bounded logarithmic cost. Using (14), the normalized phase volume bound one, and the polynomial window cardinality, one obtains

\[
\boxed{
\lim_{\epsilon\downarrow0}\limsup_N
\frac1n\log\left(1+\sum_{a\in W_{N,\epsilon}(\alpha)}
|d_N^{\mathrm{real}}(a)|\right)
\le E_{t,\delta}(\alpha):=
\beta H(\alpha)+A(t)\delta^2}
\tag{15}
\]

for \(\alpha\in\mathscr D\). Here \(H(\alpha)>0\), so the right side is positive. Before shrinking the window its upper bound increases by at most \(3\beta\epsilon+o(1)\).

The triangle inequality gives a useful precise scope for this removal. If \(s_\pm^{\mathrm{comp}}\) are the original local-rate definitions applied to the complementary array, then

\[
\boxed{
\max\{E_{t,\delta}(\alpha),s_\pm(\alpha)\}
=\max\{E_{t,\delta}(\alpha),s_\pm^{\mathrm{comp}}(\alpha)\}.}
\tag{16}
\]

For a proof, at each fixed window the two added-one coefficient sums differ by no more than the error sum in (15). Once either has rate strictly above that error rate, both have the same rate, for both the upper and lower rank limits. Below that threshold the clipped identity is automatic. Taking the window limit and then the error allowance to zero proves (16).

In particular, if \(E_{t,\delta}(\alpha)<S\), then both original rates equal \(S\) if and only if both complementary rates equal \(S\). No original lower bound is assumed in this equivalence.

## Exact benchmark choice

Take

\[
t=\frac12,\qquad\delta=\frac1{12000}.
\]

The constants above become

\[
k_0=\frac19,\qquad B_1=2,\qquad L=282,\qquad
\frac{k_0}{2LB_1}=\frac1{10152},\qquad A=318096.
\]

The phase-width condition is satisfied, and

\[
A\delta^2=\frac{2209}{10^6}.
\]

At \(\alpha_*=(5,3,3,0)\), equation (15) is exactly (1). The strict separation needs no numerical entropy computation: \(\log2<7/10\), \(\pi>3\), and \(\sqrt{15}>3\) give

\[
6\log2+\frac{2209}{10^6}
<\frac{21}{5}+\frac{2209}{10^6}
<\frac92
<\frac{\pi\sqrt{15}}2.
\]

The previously established continuity of the gravitational comparison means that the same strict gap holds in an open four-dimensional charge neighborhood of this benchmark.

More generally, at any fixed \(\alpha\in\mathscr D\), positivity of \(S=\widehat s_{\mathrm{dress}}(\alpha)\) permits a choice \(\beta H(\alpha)<S/2\). After fixing \(t=e^{-\beta}\), choose a nonzero \(\delta\le\delta_0(t)\) with \(A(t)\delta^2<S/2-\beta H(\alpha)\), for example. Then (16) gives the same decision equivalence with the proposed entropy. The radii and box width may depend on the chosen charge.

## Gaussian version

The bound (14) also controls the full four-charge Gaussian norm of the restricted array. Completing the square in its Cauchy weight gives

\[
\limsup_N\frac1n\log
\|d_N^{\mathrm{real}}\|_{\kappa,\alpha}
\le A(t)\delta^2+\beta H(\alpha)
                       +\frac{3\beta^2}{4\kappa}.
\tag{17}
\]

The scalar component of the logarithmic-radius vector is \(\tau/n\) and disappears from this limiting bound. The Gaussian lattice sum has only polynomial growth. Thus for sufficiently large fixed \(\kappa\), the benchmark's real-box contribution remains strictly below the proposed entropy in the exact norm of [four-charge-localization.md](four-charge-localization.md).

## Remaining target

The complementary phase region still contains the complex phases expected to carry black-hole and dressed entropy, as well as other competing contributions. Equations (14)–(17) provide no sharp estimate there. The result is an actual signed coefficient-sector reduction with a strict benchmark gap, not a bound on the full coefficient array.

The only gravitational input used for the benchmark comparison is the old unit's exact plateau and continuity statement, as linked in the current [report](../output/report.md). The index estimate itself follows directly from the specified integral, the physical balance relation, and elementary inequalities above. No independent review or numerical search was performed.
