# A smaller canonical-return domain

Date: 2026-10-28. Tenth analytic batch. Status: a complete signed upper bound on new boundary portions, a smaller connecting domain with a strict transformed-activity budget, and an explicit harmonic pressure debit. The physical value at \(\lambda=1\) remains unevaluated.

The full unit entry and [ninth continuation](../output/ninth-continuation.md) were reread. The definitions and original singlet convention are those of [unstable-clock-return.md](unstable-clock-return.md). No AGENTS2, child, report edit, commit, scan, or unchanged review was used. Periodic Schur-process structure is being investigated separately; no such representation or estimate is assumed here.

The old rectangle can be replaced by

\[
 \boxed{\Omega_*=[0,11/10]+i[-1/20,1/2].}
 \tag{1}
\]

It contains the physical marker \(\lambda=1\) in its interior and the initial marker zero on its controlled left boundary. The entire top edge has zero full signed upper pressure. Additional portions of the bottom and right edges are controlled as well. Only two explicit boundary segments remain in the pressure estimate below.

This change removes the lower-right corner of the old rectangle. It does not prove subquadratic growth on the remaining boundary segments. The known first-mode modulus cap, even after harmonic interpolation, cannot by itself prove zero physical pressure.

## Original marked function

Retain the exact physical family

\[
 x=ir_N,\quad u=v=it,\quad p=t e^{-i\pi/4},\quad
 q=r_Nt e^{-i\pi/4},\qquad t\in\{1/4,2/9\},
\]
\[
 \delta_N=1/\log(N+e),\qquad r_N=e^{-\delta_N}.
 \tag{2}
\]

Write \(f_m=x^m+(1-x^m)h_m\), \(g_m=(1-x^m)h_m\), and mark only the odd pair-source occurrences:

\[
 h_m^{(\lambda)}=
 \begin{cases}h_m,&m\text{ even},\\\lambda h_m,&m\text{ odd}.
 \end{cases}
 \tag{3}
\]

The full original singlet factor stays unmarked. With \(G=\sum_mg_m/m\), \(D_N(x)=\prod_{j=2}^N(1-x^j)\), and
\(Z_\lambda=\prod_m(1-h_m^{(\lambda)})^{-1}\), the analytic normalized return is

\[
 H_N(\lambda)=\frac{e^GD_N(x)I_N^{(\lambda)}}{Z_\lambda}.
 \tag{4}
\]

Its exact clock expression is the same single canonical coefficient as before. In particular, its diagonal symbol contains \(e^{V_{\mathrm e}}\cosh V_{\mathrm o,\lambda}\), and its Schur-return determinant contains
\(T(wO)=ST(O)+|0\rangle\langle b_O|\). Both remain inside (4). No return determinant, Hardy term, marked mode, or Gaussian field is dropped in any bound here.

The old source-tilt regularity theorem already applies on \(\Omega_*\), which is a subset of that rectangle. Consequently (4) is analytic on a neighborhood of its closure, and its scalar and stable-product normalization has logarithmic cost \(O(1/\delta_N)\). That theorem is used without repeating its proof.

## New controlled top edge

Put \(g_1^0=A_t+iB_t=\lim_{r\uparrow1}g_1\). The exact values are

\[
 A_{1/4}=\frac{186-16\sqrt2}{321-136\sqrt2},\qquad
 B_{1/4}=\frac{40+72\sqrt2}{321-136\sqrt2},
\]
\[
 A_{2/9}=\frac{4100-288\sqrt2}{7873-3060\sqrt2},\qquad
 B_{2/9}=\frac{1116+1764\sqrt2}{7873-3060\sqrt2}.
 \tag{5}
\]

At both transverse radii,

\[
 1<A_t<\frac{127}{100},\qquad 1<B_t<\frac{23}{20}.
 \tag{6}
\]

These are direct radical inequalities. For example, the quarter-root bound \(A_{1/4}<127/100\) reduces to
\(\sqrt2<7389/5224\), which follows from \(\sqrt2<99/70<7389/5224\). The remaining signs follow from the same rational bounds on \(\sqrt2\).

The previously proved \(|\partial_rh_1|\le25/27\) and \(|h_1(1)|<13/10\) give

\[
 |g_1(r)-g_1^0|
 \le\left(\frac{25\sqrt2}{27}+\frac{13}{10}\right)(1-r)
 <\frac{121}{45}(1-r).
 \tag{7}
\]

Hence, for \(r\ge99/100\),

\[
 \operatorname{Re}g_1<\frac{13}{10},\qquad
 \frac{97}{100}<\operatorname{Im}g_1<\frac65.
 \tag{8}
\]

On the complete top edge \(\lambda=a+i/2\), \(0\le a\le11/10\), its first letter therefore satisfies

\[
 \boxed{
 \operatorname{Re}f_1^{(\lambda)}
 =a\operatorname{Re}g_1-\frac12\operatorname{Im}g_1
 <\frac{189}{200}<1.}
 \tag{9}
\]

All higher modes remain uniformly stable on the whole domain (1), not only on this edge. For odd \(m\ge3\), \(|\lambda|<5/4\) and the complete source envelope give

\[
 [\operatorname{Re}f_m^{(\lambda)}]_+
 \le\frac52|h_m|\le\frac5{16}.
 \tag{10}
\]

For \(m\equiv2\pmod4\), the sharper physical envelope gives \(|h_m|\le32/75\), so

\[
 \operatorname{Re}f_m
 \le-r^m+(1+r^m)\frac{32}{75}\le\frac{32}{75}.
 \tag{11}
\]

For \(4\mid m\), the actual \(h_m\) is real, satisfies \(0\le h_m\le8t^m\le1/32\), and is unmarked. Thus

\[
 0<f_m=r^m+(1-r^m)h_m<1,\qquad
 1-f_m=(1-r^m)(1-h_m).
 \tag{12}
\]

For (12), set \(a=t^m\), \(\rho=r^m\), and \(\varepsilon=(-1)^{m/4}\) in
\(1-h_m=(1-a)^2/[(1-\varepsilon a)(1-\varepsilon\rho a)]\). Both choices of \(\varepsilon\) give the displayed positivity. In particular, no resonant source is set to zero.

The positive Haar power-sum inequality applied after taking the modulus now bounds the full original integral on the top edge. Equations (10)–(12) even give the convenient complete product estimate

\[
 \prod_{m\ge2}(1-[\operatorname{Re}f_m^{(\lambda)}]_+)^{-1}
 \le e^3(r^4;r^4)_\infty^{-1}.
 \tag{13}
\]

For the nonresonant even modes, the logarithmic cost is at most \(19200/10965\); for the odd tail it is at most \(16/33\); for the residual factors \((1-h_{4k})^{-1}\) it is at most \(256/7905\). Their sum is less than three. The scalar product in (13) has logarithm at most \(\pi^2/(24\delta_N)\).

Including the first-mode gap (9), the full singlet factor, and the normalization in (4), proves

\[
 \boxed{
 \sup_{\text{top edge}}\log(1+|H_N(\lambda)|)=O(1/\delta_N)=O(\log N).}
 \tag{14}
\]

This is an actual full-source signed upper bound. It includes the entire original Gaussian average through its exactly equivalent Haar integral. The already controlled imaginary edge is not re-evaluated here.

## Strict transformed-activity budget

The smaller downward extent in (1) also preserves a substantially larger margin for

\[
 v_m^{(\lambda)}=\frac{h_m^{(\lambda)}}{1-h_m^{(\lambda)}}.
 \tag{15}
\]

This is a source budget for the separate process analysis, not an estimate of the canonical return. From (8), \(\operatorname{Im}h_1>0\). Using the saved bounds \(\operatorname{Re}h_1<7/50\), \(|h_1|<4/3\), one obtains throughout (1)

\[
 \operatorname{Re}(\lambda h_1)
 \le\frac{11}{10}\frac7{50}+\frac1{20}\frac43
 =\frac{331}{1500},\qquad
 |\lambda h_1|<\frac53.
 \tag{16}
\]

Positive imaginary parts of \(\lambda\) only decrease the first expression. Therefore

\[
 |v_1^{(\lambda)}|^2
 \le\frac{25/9}{25/9+419/750}
 =\frac{6250}{7507}<\left(\frac{11}{12}\right)^2.
 \tag{17}
\]

The complete higher-mode estimates give

\[
 \sup_{m\text{ even}}|v_m^{(\lambda)}|\le\frac{32}{43},\qquad
 \sup_{m\ge3\text{ odd}}|v_m^{(\lambda)}|\le\frac5{27},
\]
\[
 \boxed{
 \sup_m|v_m^{(\lambda)}|\le\frac{11}{12},\qquad
 \sum_m|v_m^{(\lambda)}|
 \le\frac{11}{12}+\frac{40}{43}+\frac{16}{81}<\frac{21}{10}.}
 \tag{18}
\]

Here the even sum uses \(\sum_{m\text{ even}}|h_m|\le8/15\) and denominator \(1-32/75\). The odd tail uses \(|\lambda h_m|\le10t^m\), maximum \(5/32\), and sum at most \(1/6\). These are complete mode sums. No claim that (18) alone controls (4) is made.

## Exact remaining boundary

Define the limiting first-mode comparison

\[
 \ell_t(\lambda)=A_t\operatorname{Re}\lambda-B_t\operatorname{Im}\lambda-1,
 \qquad q_t(\lambda)=[\ell_t(\lambda)]_+.
 \tag{19}
\]

There is a complete uniform finite-rank bound behind this comparison. Clip only the first positive Haar comparison activity at \(1-1/N\), keep every higher mode as in (13), and use \(|P_1|\le N\). Then

\[
 \log(1+|H_N(\lambda)|)
 \le N^2[\operatorname{Re}(\lambda g_1(r_N))-1+1/N]_+
 +\left(1+\frac{\pi^2}{24}\right)\delta_N^{-1}
 +\log N+O(1),
 \tag{20}
\]

uniformly on (1). The normalization identity used here is
\(H_N=(x;x)_N Z_\lambda^{-1}\int e^{\sum_m f_m^{(\lambda)}|P_m|^2/m}dU\).
The complete stable-product factors are uniformly bounded on this subdomain. Equation (7) therefore implies

\[
 \limsup_N\sup_{\lambda\in\Omega_*}
 \left\{N^{-2}\log(1+|H_N(\lambda)|)-q_t(\lambda)\right\}\le0.
 \tag{21}
\]

Thus every boundary point with \(\ell_t\le0\) has zero added-one signed upper pressure, uniformly over that closed boundary portion. This includes the entire top and left edges. On the bottom and right edges, define

\[
 L=\frac{11}{10},\quad d=\frac1{20},\quad H=\frac12,
\]
\[
 \alpha_t=\frac{1-dB_t}{A_t},\qquad
 \beta_t=\frac{LA_t-1}{B_t}.
 \tag{22}
\]

The exact radical values satisfy \(0<\alpha_t<1<L\) and \(0<\beta_t<H\). Only the two segments

\[
 \boxed{
 \Gamma_{\mathrm B}=\{a-id:\alpha_t<a\le L\},\qquad
 \Gamma_{\mathrm R}=\{L+ib:-d\le b<\beta_t\}}
 \tag{23}
\]

remain without a subquadratic bound. Their comparison caps are respectively

\[
 q_t(a-id)=A_t(a-\alpha_t),\qquad
 q_t(L+ib)=B_t(\beta_t-b).
 \tag{24}
\]

Their common maximum is

\[
 C_*=LA_t+dB_t-1,
 \tag{25}
\]

at the new lower-right corner. This is an upper growth cap, not a proof of positive pressure there. No growth property of the old lower-right corner is needed by (23).

## Harmonic pressure debit

Let \(\omega_1\) denote harmonic measure on \(\partial\Omega_*\) seen from \(\lambda=1\), and put

\[
 \mu_{\mathrm B}=\omega_1(\Gamma_{\mathrm B}),\qquad
 \mu_{\mathrm R}=\omega_1(\Gamma_{\mathrm R}).
 \tag{26}
\]

These constants are explicit. For example, with \(T=H+d=11/20\), the convergent rectangle series are

\[
 \mu_{\mathrm B}=\frac2\pi\sum_{n\ge1}
 \frac{\sin(n\pi/L)}n
 \left[\cos(n\pi\alpha_t/L)-(-1)^n\right]
 \frac{\sinh(n\pi H/L)}{\sinh(n\pi T/L)},
\]
\[
 \mu_{\mathrm R}=\frac2\pi\sum_{n\ge1}
 \frac{\sin(n\pi d/T)}n
 \left[1-\cos(n\pi(\beta_t+d)/T)\right]
 \frac{\sinh(n\pi/T)}{\sinh(n\pi L/T)}.
 \tag{27}
\]

The point \(\lambda=1\) has positive distance from every edge, so these series converge absolutely. The signed summands in (27) represent the ordinary nonnegative harmonic measures; they are not a new matrix-model source sum.

Suppose the still-unknown boundary growth has finite caps

\[
 B_{\mathrm B}=\limsup_N N^{-2}
 \log\max\{1,\sup_{\Gamma_{\mathrm B}}|H_N-1|\},
\]
\[
 B_{\mathrm R}=\limsup_N N^{-2}
 \log\max\{1,\sup_{\Gamma_{\mathrm R}}|H_N-1|\}.
 \tag{28}
\]

The maximum principle applied to \(\log|H_N-1|\), using (21) on the controlled boundary, gives the exact pressure transfer

\[
 \boxed{
 \limsup_N\frac1{N^2}\log(1+|I_N^{(1)}|)
 \le\mu_{\mathrm B}B_{\mathrm B}+\mu_{\mathrm R}B_{\mathrm R}.}
 \tag{29}
\]

In particular, subquadratic growth on these two boundary segments is sufficient. It need not be proved on the larger old rectangle or throughout the interior of (1). Zeros of \(H_N-1\) do not obstruct the subharmonic argument, and the scalar normalization has zero quadratic cost.

A simple explicit bound on the total unknown weight uses barriers for the left and top edges:

\[
 \mu_{\mathrm B}+\mu_{\mathrm R}\le1-\sigma,
\]
\[
 \sigma=\sin(\pi/11)
 \left[
 \frac{\sinh(2\pi/11)}{\sinh(2\pi)}
 +\frac{\sinh(\pi/22)}{\sinh(\pi/2)}
 \right]>0.
 \tag{30}
\]

The first barrier is \(\sinh(\pi(L-a)/T)\sin(\pi(b+d)/T)/\sinh(\pi L/T)\); the second is \(\sinh(\pi(b+d)/L)\sin(\pi a/L)/\sinh(\pi T/L)\). Each vanishes on the other three edges and is at most one on its selected edge. Additional controlled portions of the bottom and right edges can only lower the unknown weight further.

## What the known cap does and does not imply

Using (24) pointwise, rather than its maximum, gives the explicit harmonic comparison

\[
 \mathcal M_t=
 A_t\int_{\Gamma_{\mathrm B}}(a-\alpha_t)\,d\omega_1
 +B_t\int_{\Gamma_{\mathrm R}}(\beta_t-b)\,d\omega_1,
\]
\[
 \limsup_NN^{-2}\log(1+|I_N^{(1)}|)
 \le\mathcal M_t\le C_*(\mu_{\mathrm B}+\mu_{\mathrm R}).
 \tag{31}
\]

This comparison cannot improve the direct first-mode cap at the physical point. Indeed, \(\ell_t\) is harmonic and \(q_t=\ell_t+[-\ell_t]_+\), so

\[
 \boxed{
 \mathcal M_t
 =A_t-1+
 \int_{\partial\Omega_*\,\cap\,\{\ell_t\le0\}}
       [-\ell_t(\lambda)]\,d\omega_1
 \ge A_t-1>0.}
 \tag{32}
\]

Thus changing the domain and applying the modulus cap is not a zero-pressure proof. It merely replaces the global unknown growth by the two narrower signed boundary obligations (23), with their exact weights. If a new signed estimate improves the comparison cap by a nonnegative amount \(d_t(\lambda)\) on those segments, its pressure improvement is the actual harmonic integral \(\int d_t\,d\omega_1\). The positive term in (32) specifies how much improvement is required before a desired physical cap follows.

The strict budget (18) is available throughout the smaller domain for a separate process or operator argument. No implication from that budget to either unknown cap in (28) is assumed. The full physical slice, and therefore the original four-charge coefficient problem, remains open.
