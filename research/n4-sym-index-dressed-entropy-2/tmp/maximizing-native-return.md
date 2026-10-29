# Complete cancellation of the scalar Szegő return

Date: 2026-10-28. Thirteenth analytic batch. Status: an evaluated cancellation between two entire signed returns at the maximizing fifth-root phase, and one exact full original coefficient carrier whose reference has zero added-one local and full Gaussian coefficient pressure at every fixed target. The carrier therefore has exactly the original lower and upper pressures, with no positive clipping threshold. Its remaining signed rate is not evaluated. New derivations await independent review.

The complete unit entry and twelfth continuation were reread. The earlier native inverse-kernel map is an input; no old record is edited. The completed rotated Gaussian amplitude is the companion [maximizing-signed-amplitude.md](maximizing-signed-amplitude.md), and the complete normal-contour transfer is [maximizing-normal-transfer.md](maximizing-normal-transfer.md). The inherited old-unit source pin remains `fa83ee2114784bf15feb4deebdc192b9a7d71d37`; no additional old-unit source was read. No numerical scan or independent review was performed. The Markdown style skill is applied.

Put \(\zeta=e^{2\pi i/5}\), \(\beta=\pi/\sqrt{15}\), and \(t_*=e^{-\beta}\). At the maximizing family,
\[
x=\zeta e^{-\delta},\qquad p=t_*e^{-i\pi/5},\qquad
u=v=\zeta^2p,\qquad q=e^{-\delta}p.
\]
The complete physical source is \(f_m=x^m+g_m\), \(g_m=(1-x^m)h_m\), with
\[
1-h_m=\frac{(1-u^m)(1-v^m)}{(1-p^m)(1-q^m)},\qquad
G=\sum_mg_m/m.
\]

Define the nonzero analytic factor
\[
\boxed{
A(x,u,v,p)=e^{-G}
\frac{(p;p)_\infty(q;q)_\infty}
{(u;u)_\infty(v;v)_\infty},\qquad
B_N=\frac{A}{D_N(x)},\qquad
D_N(x)=\prod_{j=2}^N(1-x^j).
}
\tag{1}
\]
The new complete signed carrier is
\[
\boxed{U_N=I_N-B_N.}
\tag{2}
\]
Every original source mode and SU term remains in (2). This is a subtraction of a complete explicit reference, not a selected Gaussian or gauge region.

## Two entire returns on one convergent Gaussian cycle

The companion uses \(\gamma_1=e^{i\pi/3}\), \(\gamma_m=1\) for \(m\ge2\), and the normalized complex Gaussian density \(\prod_m\gamma_m e^{-\gamma_m|Z_m|^2}/\pi\). For the complete linear Toeplitz integral \(T_N\) and its quadratic Szegő expression \(S\), it establishes
\[
I_N=e^{-\Gamma}\mathbb E_\gamma T_N,\qquad
G_0=e^{-\Gamma}\mathbb E_\gamma S,\qquad
R_N=e^{-\Gamma}\mathbb E_\gamma(T_N-S)=I_N-G_0,
\tag{3}
\]
where \(\Gamma=\sum_mf_m/m\). The same square root is used in the two source coefficients
\(\sqrt{\gamma_m f_m/m}(Z_m,\overline Z_m)\).

Only the full finite-rank Toeplitz integral is transported from the ordinary Gaussian plane, with its end caps controlled. The quadratic branch is introduced directly on the final convergent cycle; it is not moved through a divergent Gaussian wall. Every mode is completed at fixed rank.

The pure scalar source \(f_m^{\rm sc}=x^m\) is also admissible on this same final cycle. For the first mode,
\(\operatorname{Re}\{e^{i\pi/3}(1-\zeta)\}>0\), and all higher precisions \(1-x^m\) have positive real part at \(\delta>0\). Its complete quantities are evaluated exactly:
\[
I_N^{\rm sc}=D_N(x)^{-1},\qquad
G_0^{\rm sc}=\frac{1-x}{(x;x)_\infty},\qquad
R_N^{\rm sc}=I_N^{\rm sc}-G_0^{\rm sc}.
\tag{4}
\]
Both scalar Toeplitz and scalar quadratic terms are separately integrable on that cycle. No fieldwise equality between the two physical sources is asserted.

The physical balancing identity gives
\[
\boxed{G_0=A G_0^{\rm sc}.}
\tag{5}
\]
Indeed \(1-f_m=(1-x^m)(1-h_m)\), and \(e^{-\sum_mx^m/m}=1-x\). Thus (2) has the complete return realization
\[
\boxed{
U_N=R_N-A R_N^{\rm sc}.
}
\tag{6}
\]
Each term on the right is a full finite-rank Toeplitz-minus-Szegő integral on a convergent cycle, with its source intact. Equation (6) subtracts the entire scalar wall response, including every scalar root order. It does not remove one Fredholm return order or one normal jet.

## Evaluated large amplitudes and their cancellation

On \(\delta=\tau/N^2\), fixed \(\tau>0\), the exact scalar product gives
\[
\frac1{N^2}\log|G_0|\longrightarrow
A_\tau:=\frac{\pi^2}{150\tau}.
\tag{7}
\]
The companion evaluates the full nonzero prefactor as well:
\[
G_0(\zeta e^{-\tau/N^2})
=\frac{(1-\zeta)A(\zeta)e^{i\pi/5}}{N}
\sqrt{\frac{5\tau}{2\pi}}
e^{A_\tau N^2}\{1+O_\tau(N^{-2})\}.
\]
The factor \(A\) is bounded above and away from zero, and the finite scalar reference \(B_N\) has logarithmic size \(O(N\log N)\).

The complete maximizing-phase bound from the preceding batch is \(|I_N|\le e^{(7/4)N^2+o(N^2)}\). Therefore, whenever \(A_\tau>7/4\), the two returns in (6) have the evaluated amplitudes
\[
\boxed{
R_N=-G_0\left[1+O\!\left(e^{-(A_\tau-7/4)N^2+o(N^2)}\right)\right],
}
\tag{8}
\]
\[
\boxed{
A R_N^{\rm sc}=-G_0
\left[1+O\!\left(e^{-A_\tau N^2+o(N^2)}\right)\right].
}
\tag{9}
\]
They are eventually nonzero through every integer rank. Their phases and leading amplitudes agree. Their difference loses at least \((A_\tau-7/4)N^2+o(N^2)\) relative to either return. The complete prefactor rate in (7) is explicitly cancelled by another entire return; it is not declared negligible.

This does not evaluate \(U_N\) at the gravitational rate. Equations (8)–(9) identify a larger completed cancellation that any such evaluation must retain.

## Global original coefficient bound for the reference

The reference scope is stronger than the single phase in (3). Fix any \(b>0\), put \(t_b=e^{-b}<1\), and use the **entire original physical four-torus**
\[
|x|=e^{-N^{-3}},\qquad |u|=|v|=|p|=t_b,\qquad q=xuv/p.
\tag{10}
\]
The factor \(A\) is bounded by a constant \(C_b\), independently of rank and every phase. The constant may grow as \(b\downarrow0\); throughout each rank limit \(b\) is fixed. For an explicit complete-source justification,
\[
h_m=\frac{u^m+v^m-p^m-q^m+(x^m-1)(uv)^m}
{(1-p^m)(1-q^m)}
\]
gives
\[
|g_m|\le\frac{8t_b^m+4t_b^{2m}}{(1-t_b^m)^2}.
\]
Thus \(G\) converges absolutely with a rank-independent bound on the whole torus for every fixed \(b>0\). Every argument in the four infinite products has modulus at most \(t_b<1\), so those products and their inverses are uniformly bounded as well. Also
\[
\sup_{|x|=e^{-N^{-3}}}|D_N(x)^{-1}|
\le\prod_{j=2}^N(1-e^{-jN^{-3}})^{-1}
=e^{O(N\log N)}.
\]

Write \(B_N=\sum_a b_N(a)x^{a_1}u^{a_2}v^{a_3}p^{a_4}\). Original four-charge Cauchy extraction gives, for every charge,
\[
|b_N(a)|\le C_b
\exp\{O(N\log N)+N^{-3}a_1+
b(a_2+a_3+a_4)\}.
\tag{11}
\]
This includes all scalar poles and the analytic scalar contribution of \(A\), rather than only the selected fifth root. Changing \(b\) changes only the Cauchy torus. The holomorphic function \(A\), the finite denominator \(D_N\), and the original coefficient array \(b_N(a)\) are unchanged.

Choosing \(b=\beta\) recovers useful explicit bounds at the benchmark \(\alpha_B=(5,3,3,0)\). The complete reference array then has local upper rate at most
\[
\boxed{6\beta<S_B,\qquad S_B=15\beta/2.}
\tag{12}
\]
The all-rank limit precedes the shrinking window. More explicitly, on the original window \(\|a/N^2-\alpha_B\|_\infty<\epsilon\), the three transverse terms in (11) have rate at most \(6\beta+3\beta\epsilon\); the scalar cost and the logarithm of the window cardinality vanish after division by \(N^2\). Hence the gap in (12) is greater than \(6/5\), because \(\beta>4/5\).

For the full Gaussian coefficient norm, use exactly
\[
\mathcal G_{N,\kappa}(b)
=\sum_{a\in\mathbb Z^4}|b_N(a)|
\exp\!\left[-\frac{\kappa}{N^2}
\|a-N^2\alpha_B\|_2^2\right],\qquad \kappa>0.
\]
Completing the square in all four original charges in (11) gives
\[
\boxed{
\limsup_{N\to\infty}\frac1{N^2}
\log(1+\mathcal G_{N,\kappa}(b))
\le6\beta+\frac{3\beta^2}{4\kappa}.
}
\tag{13}
\]
The scalar linear term contributes \(5N^{-3}\), and its square contributes \(N^{-6}/(4\kappa)\), to the rate before the limit; both vanish. The four shifted discrete Gaussian sums cost only \(O_\kappa(\log N)\) in the logarithm. For \(\kappa\ge1\), (13) lies below \(S_B\) by more than \(7/10\), using \(4/5<\beta<13/16\). Every charge tail is retained.

The arbitrary fixed radius in (10) gives a stronger theorem. For \(\alpha\in\mathbb R^4\), write
\[
H(\alpha)=\alpha_2+\alpha_3+\alpha_4,\qquad
[r]_+=\max(0,r),
\]
and let
\[
\|B_N\|_{\alpha,\epsilon}
=\sum_{\|a/N^2-\alpha\|_\infty<\epsilon}|b_N(a)|.
\]
For every fixed \(\alpha\), \(\epsilon>0\), and \(b>0\), (11) yields
\[
\limsup_{N\to\infty}\frac1{N^2}
\log(1+\|B_N\|_{\alpha,\epsilon})
\le [b\{H(\alpha)+3\epsilon\}]_+.
\tag{13a}
\]
The scalar term is bounded by \((|\alpha_1|+\epsilon)N^{-3}\) in the rate and vanishes. The positive part in (13a) retains the added one when \(H(\alpha)\) is negative. Since the coefficient array is the same for every \(b>0\), let \(b\downarrow0\) after taking the rank limit. Nonnegativity then proves
\[
\boxed{
\lim_{N\to\infty}\frac1{N^2}
\log(1+\|B_N\|_{\alpha,\epsilon})=0
\quad\text{for every fixed }\alpha\in\mathbb R^4,\ \epsilon>0.
}
\tag{13b}
\]
In particular, both local reference rates in the original window prescription remain zero after the subsequent shrinking-window limit. No rank-dependent choice of \(b\), uniform bound as \(b\downarrow0\), or exchange of these limits is needed.

The same argument controls the entire Gaussian tail at any fixed target. Define
\[
\|B_N\|_{\alpha,\kappa}^{\rm G}
=\sum_{a\in\mathbb Z^4}|b_N(a)|
\exp\!\left[-\frac{\kappa}{N^2}
\|a-N^2\alpha\|_2^2\right],\qquad \kappa>0.
\]
Completing the same four squares with the vector \((N^{-3},b,b,b)\) gives
\[
\limsup_{N\to\infty}\frac1{N^2}
\log(1+\|B_N\|_{\alpha,\kappa}^{\rm G})
\le\left[bH(\alpha)+\frac{3b^2}{4\kappa}\right]_+.
\tag{13c}
\]
The scalar correction \(N^{-3}\alpha_1+N^{-6}/(4\kappa)\) and the discrete Gaussian lattice factor vanish in the rate. Taking \(b\downarrow0\) only after this bound proves
\[
\boxed{
\lim_{N\to\infty}\frac1{N^2}
\log(1+\|B_N\|_{\alpha,\kappa}^{\rm G})=0
\quad\text{for every fixed }\alpha\in\mathbb R^4,\ \kappa>0.
}
\tag{13d}
\]
Every charge tail is included.

Finally, let \(c_N^U(a)=c_N(a)-b_N(a)\), the exact coefficient array of \(U_N\). For either the local or Gaussian coefficient norm, the two triangle inequalities give the finite-rank bound
\[
\boxed{
\left|\log(1+\|I_N\|)-\log(1+\|U_N\|)\right|
\le\log(1+\|B_N\|).
}
\tag{13e}
\]
Equations (13b) and (13d) therefore show that \(I_N\) and \(U_N\) have identical lower and upper added-one pressures for every fixed local window and every fixed Gaussian norm. The original order of the all-rank limit and then the shrinking-window limit is preserved. The pressures agree without a positive clipping threshold, at every target \(\alpha\), not only at the benchmark. No individual root or polynomial family has been removed from the exact carrier. This theorem does not evaluate their common signed pressure.

## Fixed-normal pressure without the positive clipping cost

At the maximizing radial sequence \(x=\zeta e^{-\tau/N^2}\), \(B_N\) has zero added-one quadratic pressure for every fixed \(\tau>0\). The two triangle inequalities in (2) therefore imply directly
\[
\boxed{
\frac1{N^2}\log(1+|I_N|)
-\frac1{N^2}\log(1+|U_N|)\longrightarrow0.
}
\tag{14}
\]
Unlike the ordinary-dual comparison, (14) has no positive \(A_\tau\) clipping threshold. The reason is the exact cancellation (6), not omission of the infinite product in (7).

Scalar normalization gives the especially simple complete current
\[
\boxed{D_NU_N=P_N-A.}
\tag{15}
\]
Both terms are holomorphic on the established full root-normal disk. The factor \(A\) is uniformly bounded there. Thus every normal order, the entire selected-root principal part, and the parent's radial-slit-to-normal-max comparison may be applied to (15) directly. Separate Szegő terms need no continuation through the scalar root. The common normal contour retains all required Laurent coefficients.

The native inverse-kernel identity also remains exact with this subtraction:
\[
U_N=(1-x)e^{-G}x^{-b_N}
\mathbb E\bigl([s^N]\det\widehat S_N(s)^{-1}\bigr)
-\frac{A}{D_N(x)}.
\tag{16}
\]
The expectation and canonical order are the completed ones in [unstable-root-regular-completion.md](unstable-root-regular-completion.md). The dressed Hardy return in \(\widehat S_N\) is not replaced by a return-free determinant. Equation (6) supplies its full scalar-wall subtraction on the maximizing convergent cycle.

## Complete native regular factor

Use the complete canonical array
\[
J_n(x)=\mathbb E_\xi\bigl([s^n]\det\widehat S_N(s;\xi,x)^{-1}\bigr),
\qquad 0\le n\le N,
\]
where every coefficient is extracted before the complete Gaussian average. The finite-degree definition is independent of increasing the truncation rank beyond \(n\). Then
\[
P_n=(x;x)_n e^{-G}x^{-b_n}J_n,\qquad b_n=n(n-1)/2.
\tag{17}
\]
For the algebraic rank-zero convention, use \(D_n=(x;x)_n/(1-x)\) in all ranks. In particular, \(D_0=(1-x)^{-1}\); for physical ranks \(n\ge2\) this is the denominator already used in (1).

Define the complete regular-source scalar factor
\[
\boxed{
B_h(x):=\prod_{m\ge1}(1-h_m(x))^{-1}
=\frac{(p;p)_\infty(q;q)_\infty}
{(u;u)_\infty(v;v)_\infty}
=e^G A.
}
\tag{18}
\]
This product is convergent, holomorphic, and nonzero on the common strict transverse neighborhood. It does not require \(|h_m|<1\) for each low mode.

The actual scalar coefficient of the complete inverse determinant is
\[
J_n^{\rm free}(x)
=[s^n]\prod_{k\ge1}(1+sx^{-k})^{-1}
=\frac{x^{b_n}}{(x;x)_n}.
\tag{19}
\]
The product is first used in its exterior chamber \(|x|>1\). The coefficient identity then gives its meromorphic continuation. Thus the exact canonical subtraction is
\[
\boxed{
J_n^{\rm ren}=J_n-B_h\frac{x^{b_n}}{(x;x)_n},
\qquad
D_nU_n=(x;x)_n e^{-G}x^{-b_n}J_n^{\rm ren}=P_n-A.
}
\tag{20}
\]
Both source-induced Hardy crossings in \(\widehat S_N\) remain in the first term. The second term removes the completed scalar inverse determinant, rather than an uncompleted reflected singleton.

Let \(h=x^5-1\), choose the local branch \(x=\zeta(1+h)^{1/5}\), and put
\[
A_1(s)=\frac15\operatorname{Li}_2(-s^5).
\]
The established complete polar factorization is
\[
\sum_{n=0}^Ns^nJ_n
=e^{A_1(s)/h}\mathscr R_{N,1}(s,h)
\pmod{s^{N+1}}.
\tag{21}
\]
Use the same scalar factor for the explicit free comparison:
\[
\boxed{
\mathscr R_N^{\rm free}(s,h)
=e^{-A_1(s)/h}\prod_{k\ge1}(1+sx^{-k})^{-1}
\pmod{s^{N+1}}.
}
\tag{22}
\]
Equations (20)–(22) give the exact completed native regular factor
\[
\boxed{
\mathscr R_{N,1}^{\rm ren}
=\mathscr R_{N,1}-B_h\mathscr R_N^{\rm free},
\qquad
\sum_{n=0}^Ns^nJ_n^{\rm ren}
=e^{A_1(s)/h}\mathscr R_{N,1}^{\rm ren}
\pmod{s^{N+1}}.
}
\tag{23}
\]
This is a finite canonical identity after the full source average. It makes no assertion of convergence for an untruncated Gaussian-averaged grand determinant.

The subtracted regular coefficient array has zero added-one quadratic pressure on the full normal disk. To see this directly, the formal logarithm of (22) through degree \(N\) has coefficients
\[
c_\ell(h)=
\begin{cases}
\displaystyle\frac{(-1)^\ell}{\ell(x^\ell-1)},&5\nmid\ell,\\[6pt]
\displaystyle\frac{(-1)^k}{5k}
\left\{\frac1{(1+h)^k-1}-\frac1{kh}\right\},&\ell=5k.
\end{cases}
\tag{24}
\]
The braces are holomorphic at zero. On \(|h|\le T/N^2\), the nonresonant denominator has a fixed fifth-root gap for all \(\ell\le N\), while the braces are bounded uniformly for \(k\le N/5\). Hence \(|c_\ell(h)|\le C_T/\ell\). Applying Cauchy's estimate at \(|s|=1/2\) to the exponential of the finite polynomial \(\sum_{\ell\le N}c_\ell s^\ell\) gives
\[
\sup_{|h|\le T/N^2}|[s^n]\mathscr R_N^{\rm free}|
\le C_T2^n,\qquad 0\le n\le N.
\tag{25}
\]
The finite polynomial and (22) have exactly the same coefficients through degree \(N\). Since \(B_h\) is uniformly bounded on that disk, (25) proves
\[
\boxed{
\max_{n\le N}\sup_{|h|\le T/N^2}
\log\left(1+|[s^n](B_h\mathscr R_N^{\rm free})|\right)
=O_T(N)=o(N^2).
}
\tag{26}
\]
The complete regular coefficient-array maximum and its renormalized counterpart therefore have identical lower and upper added-one quadratic pressures. This statement keeps all canonical ranks through \(N\), all scalar normal orders, and the full physical source. It does not assert equality of individual coefficient pressures under the oscillatory polar convolution.

## Remaining rate

The exact ordinary-dual prefactor still obeys
\(N^{-2}\log|F_N^{\rm d}|\to-\pi^2/(150\tau)\). Nothing here alters that Baxter statement. The new carrier uses a different, fully completed cancellation, and its explicit reference is bounded on the whole original four-torus.

The remaining task is a signed pressure or amplitude estimate for \(U_N\), equivalently for \(P_N-A\) on the relevant normal domain, with its complete Hardy return and source correlations retained. No such maximizing-phase estimate at \(3\pi/(2\sqrt{15})\), original coefficient lower bound, new equality density, or counterexample is obtained here.
