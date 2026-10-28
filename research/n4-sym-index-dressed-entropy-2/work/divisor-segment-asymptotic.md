# Evaluated cancellation in the finite divisor segment

Date: 2026-10-28. Tenth analytic batch. Status: evaluated benchmark source currents and a nonempty exact internal cancellation, awaiting independent review. The entry and ninth continuation were reread. No endpoint cutoff was optimized, no old certificate was rerun, and no numerical scan, report edit, or commit was made.

Two completed contributions to the retained benchmark divisor segment now have evaluated signed rates. Both have local rate
\[
S_{\mathrm{id}}^{\mathrm B}
=11\log11-5\log5-6\log3>\frac{35}{3},
\]
and the same explicit four-charge Gaussian rate. Their sum is smaller by an exponential relative factor: the local benchmark coefficient loses more than \(7N^2/2\) in its logarithm, while the full Gaussian norm loses more than \(5N^2/2\) for \(\kappa\ge256\). The complementary contribution includes every other source degree, all physical modes, and the actual quotient and fine-zero corrections.

This is a completed Euler-current decomposition of the actual divisor segment. The two contributions are not claimed to be separate \(Q\)-stable cohomology subspaces. Their large rates therefore do not lower-bound the index. The residual after cancellation is still the same retained signed segment, whose rate at gravity remains unknown.

A separate module construction acts inside the complete derived \(E\)-homology itself. It produces a nonempty finite-graded subquotient with identically zero signed coefficients, including both divisor homology endpoints. Two explicit actual residual modules carry its entire remaining character. Nonemptiness is proved for sufficiently large rank, but no quadratic-charge witness for this internal subquotient is supplied.

## Original finite current

Keep the benchmark
\[
n=N^2,\qquad \alpha_{\mathrm B}=(5,3,3,0),
\qquad S_{\mathrm B}=\frac{\pi\sqrt{15}}2.
\tag{1}
\]
Let \(J_N\) be the actual collision/normal ideal with the saved cutoffs \(N/14\), \(n/24\), and \(n/10\). On its global fine-positive sector, put
\[
K_N=\ker(\delta:J_N^{\nu>0}\to J_N^{\nu>0}),\qquad
F_N=\operatorname{sch}J_N^{\nu>0}.
\]
The complete derived channel
\[
A_N=\operatorname{sch}\mathbf D_E(K_N),
\qquad E=\operatorname{Tr}(X^2Y)
\]
retains both \(K_N/EK_N\) and the shifted odd annihilator of \(E\). With
\[
z=x_1^2x_2,\qquad L_N=\lfloor49n/20\rfloor,
\]
the actual retained segment is
\[
\boxed{
B_N=(1-x_2)\sum_{r=0}^{L_N-1}z^rA_N
=(1-z^{L_N})F_N.}
\tag{2}
\]

The [ninth transfer](divisor-localized-entropy.md) is used at its saved status:
\[
s_+^{I-B}(\alpha_{\mathrm B})<6.071,
\qquad
\limsup_N\frac1n\log\left(1+\|I_N-B_N\|_{\kappa,\alpha_{\mathrm B}}\right)
<6.072,\quad \kappa\ge256.
\tag{3}
\]
Here
\[
\|v_N\|_{\kappa,\alpha}^2
=\sum_{a\in\mathbb Z^4}|v_N(a)|^2
e^{-2\kappa|a-n\alpha|_2^2/n}.
\tag{4}
\]
This includes every original charge. The rank limit is taken first at fixed \(\kappa\). No pointwise divisor-channel equality is used.

## One complete benchmark packet

The [finite-cancellation companion](divisor-finite-cancellation.md) makes the source decomposition explicit. Write
\[
\mathcal E(X)=\operatorname{PE}[-f(X)],\qquad
I_N=I_\infty-\mathcal T_N,
\]
where
\[
I_\infty=\mathcal E(X)\prod_{m\ge1}(1-f(X^m))^{-1},
\]
\[
\mathcal T_N
=\mathcal E(X)\sum_{d>N}
\sum_{\substack{\lambda\vdash d\\\ell(\lambda)>N}}
\sum_{\rho\vdash d}
\frac{\chi^\lambda(\rho)^2}{z_\rho}f_\rho(X).
\tag{5}
\]
All physical signs and the \(SU(N)\) factor remain. At any fixed physical grade, only finitely many ordinary degrees contribute.

Take \(D_N=11n\). Its entire minimal-physical-grade packet in (5) is
\[
P_N=
\sum_{\substack{\lambda\vdash D_N\\\ell(\lambda)>N}}
\sum_{\rho\vdash D_N}
\frac{\chi^\lambda(\rho)^2}{z_\rho}
\prod_{m\ge1}(x_1^m+x_2^m+x_3^m)^{m_m}.
\tag{6}
\]
Every forbidden diagram and every cycle type at this degree is included. At grade \(2D_N\), only the three scalar letters occur and the common factor \(\mathcal E\) contributes its vacuum. The other physical terms remain in \(\mathcal T_N-P_N\).

Since \(D_N>N^2\), a diagram and its transpose cannot both fit inside the \(N\times N\) square. Their symmetric-group dimensions agree. Character orthogonality and the identity cycle therefore give
\[
\boxed{
\frac12\frac{D_N!}{a_1!a_2!a_3!}
\le P_N(a_1,a_2,a_3,0)
\le p(D_N)\frac{D_N!}{a_1!a_2!a_3!},
\quad a_1+a_2+a_3=D_N.}
\tag{7}
\]
The factor \(p(D_N)=e^{o(n)}\) counts partitions. This is the full packet bound, not an estimate of one chosen diagram.

Let \(d_N=I_N-F_N\), including the actual collision/normal quotient and the omitted fine-zero part. Define the two completed currents
\[
\boxed{
\begin{aligned}
\mathcal P_N&=-(1-z^{L_N})P_N,\\
\mathcal C_N&=(1-z^{L_N})
\left[I_\infty-(\mathcal T_N-P_N)-d_N\right].
\end{aligned}}
\tag{8}
\]
Then
\[
\boxed{B_N=\mathcal P_N+\mathcal C_N.}
\tag{9}
\]
The complementary current includes all other physical terms at degree \(D_N\), all lower and higher degrees, every derivative and current mode, the stable term, the actual quotient and fine-zero terms, and all their translates. Nothing from this complement is estimated separately by modulus.

The ordinary Frobenius degree is an auxiliary source label. Equation (8) is not a splitting of \(J_N\), of \(K_N\), or of either individual divisor homology group.

## Evaluated local and Gaussian rates

Uniform Stirling estimates in (7) give the exact benchmark coefficient and local-window rate
\[
\boxed{
S_{\mathrm{id}}^{\mathrm B}
=11\log11-5\log5-6\log3
>\frac{2995}{256}
=\frac{35}{3}+\frac{25}{768}.}
\tag{10}
\]
The strict lower comparison follows from two positive terms of the arctanh series for \(\log(11/5)\) and \(\log(5/3)\); no numerical diagram calculation is used.

For every fixed \(\kappa>0\), the unshifted packet has the evaluated Gaussian rate
\[
\Psi_\kappa^{\mathrm B}
=\max_{\substack{\gamma_i\ge0\\\gamma_1+\gamma_2+\gamma_3=11}}
\left[
11\log11-\sum_i\gamma_i\log\gamma_i
-\kappa|\gamma-(5,3,3)|_2^2
\right].
\tag{11}
\]
Its unique maximizer is \((11-2u_\kappa,u_\kappa,u_\kappa)\), where
\[
\log\frac{11-2u_\kappa}{u_\kappa}
=6\kappa(u_\kappa-3),
\qquad 3<u_\kappa<11/3.
\tag{12}
\]
Moreover,
\[
S_{\mathrm{id}}^{\mathrm B}
\le\Psi_\kappa^{\mathrm B}
\le S_{\mathrm{id}}^{\mathrm B}
+\frac{\log^2(5/3)}{6\kappa},
\qquad
\Psi_\kappa^{\mathrm B}\longrightarrow S_{\mathrm{id}}^{\mathrm B}.
\tag{13}
\]

The translated packet in (8) is retained. It lies on total electric degree \(11n+3L_N\), so its squared intensive distance from the benchmark is at least \(3(L_N/n)^2\). Its Gaussian upper rate is consequently
\[
11\log3-3\kappa(49/20)^2<0
\qquad(\kappa\ge256).
\tag{14}
\]
The two packet grades are disjoint, hence orthogonal in (4). Therefore
\[
\boxed{
\lim_N\frac1n\log\|\mathcal P_N\|_{\kappa,\alpha_{\mathrm B}}
=\Psi_\kappa^{\mathrm B},
\qquad \kappa\ge256.}
\tag{15}
\]
Its two local rates both equal (10). In sufficiently small benchmark windows the translated packet is absent, so \(\mathcal P_N(5n,3n,3n,0)=-P_N(5n,3n,3n,0)\).

## Actual cancellation with the whole complement

For the local comparison use the stronger inherited full-index theorem
\[
s_+^I(\alpha_{\mathrm B})<8.133312,
\tag{16}
\]
from [the input-pinned paired-mode envelope](../../n4-sym-index-dressed-entropy/work/scalar-haar-paired-mode-envelope-63.md) and its [original coefficient transfer](../../n4-sym-index-dressed-entropy/work/scalar-haar-physical-coefficient-transfer-63.md). That certificate is not rerun. Equation (3) transfers this same local upper cap to \(B_N\).

The fixed-strength Gaussian comparison is proved separately. The complete physical all-mode Haar bound at transverse radius \(1/4\), with the original scalar regulator, has pressure
\[
\sum_{m\ge1}\frac{8\,16^{-m}(1+16^{-m})}
{m(1-16^{-m})^2}
\le\frac{136}{225}+\frac{65792}{3901500}<\frac58.
\]
The companion retains the full charge tail and obtains
\[
\boxed{
\limsup_N\frac1n\log(1+\|I_N\|_{\kappa,\alpha_{\mathrm B}})
\le U_\kappa^{\mathrm B}
:=\frac58+6\log4+\frac{3\log^24}{4\kappa}
<\frac{91}{10},
\quad\kappa\ge256.}
\tag{17}
\]
The same cap applies to \(B_N\), by (3). The local cap (16) is not substituted for this fixed-strength Gaussian estimate.

Equations (9), (10), (15), and the two-sided triangle inequality now evaluate the entire complement:
\[
\boxed{
s_-^{\mathcal C}(\alpha_{\mathrm B})
=s_+^{\mathcal C}(\alpha_{\mathrm B})
=S_{\mathrm{id}}^{\mathrm B},
\qquad
\lim_N\frac1n\log\|\mathcal C_N\|_{\kappa,\alpha_{\mathrm B}}
=\Psi_\kappa^{\mathrm B}
\quad(\kappa\ge256).}
\tag{18}
\]
Its cancellation with the packet is quantified by
\[
\boxed{
\limsup_N\frac1n
\log\frac{\|\mathcal P_N+\mathcal C_N\|_{\kappa,\alpha_{\mathrm B}}}
{\|\mathcal P_N\|_{\kappa,\alpha_{\mathrm B}}}
\le U_\kappa^{\mathrm B}-\Psi_\kappa^{\mathrm B}<-\frac52.}
\tag{19}
\]
At the actual benchmark charge sequence,
\[
\boxed{
\limsup_N\frac1n
\log\left|1+\frac{\mathcal C_N(5n,3n,3n,0)}
{\mathcal P_N(5n,3n,3n,0)}\right|
\le8.133312-S_{\mathrm{id}}^{\mathrm B}<-\frac72.}
\tag{20}
\]
Thus the complete complementary coefficient is eventually positive, the packet coefficient is negative, and their ratio tends to \(-1\) with the displayed exponential accuracy.

This evaluates two full signed contributions, including their complete Gaussian tails. It also shows why summing their absolute norms cannot estimate the smaller current \(B_N\) sharply. The residual in (19) is exactly \(B_N\); it is not an omitted error.

## Exact cancellation inside the divisor homology

The independent [derived-component companion](divisor-derived-component.md) gives an actual module decomposition, distinct from the Euler-current packet above.

Let
\[
V_N=H_\bullet\mathbf D_E(K_N)
=(K_N/EK_N)\oplus
\Pi\operatorname{Ann}_{K_N}(E)\langle(2,1,0,0)\rangle.
\tag{21}
\]
Thus \(\operatorname{sch}V_N=A_N\) and \(EV_N=0\). Put
\[
g=P_2,\quad W=P_4-g^2/N,\quad H=\operatorname{Tr}(XY),
\]
\[
T=g\,\operatorname{Tr}(\Psi_{12}X^2)
-P_3\operatorname{Tr}(\Psi_{12}X),\qquad
D=gW-P_3^2,\qquad B=g^2H.
\tag{22}
\]
The \(B\) in this section is a scalar multiplier, distinguished from the finite current \(B_N\).

A full quadratic odd derivation has
\[
\delta_2\Psi_{12}=(X^2)^0,\qquad
\delta_2\Psi_{23}=-(XZ+ZX)^0,\qquad
\delta_2F=2(X\Psi_{13}+\Psi_{13}X)^0.
\tag{23}
\]
It supercommutes with the original \(Q\) and with \(\delta\), squares to zero, and preserves every normal ideal power. Its generating-field products include all derivative convolutions. It therefore acts on both endpoints of (21), with
\[
\{\delta_2,m_T\}=m_D,\qquad \delta_2B=0.
\tag{24}
\]
The even \(B\) and odd \(T\) have the same original charge \((5,1,0,0)\).

An even locally nilpotent derivation tangent to \(E=0\) has
\[
\nabla_\top Y=W X-P_3(X^2)^0,\qquad
\nabla_\top\Psi_{23}
=W\Psi_{13}-P_3(X\Psi_{13}+\Psi_{13}X)^0,
\]
and annihilates the other generating fields. It preserves the same actual ideals and obeys
\[
\nabla_\top E=0,\qquad
\nabla_\top B=g^2D,\qquad
\nabla_\top(gD)=0.
\tag{25}
\]
Consequently \(B\) is injective after inverting \(gD\), including on the divisor-annihilator endpoint.

Return to finite original charge pieces and define
\[
\mathcal T_N^{\rm int}=\operatorname{Tor}_{gD}V_N,\qquad
\overline V_N=V_N/\mathcal T_N^{\rm int},\qquad
L_N^{\rm int}=\ker(\delta_2:\overline V_N\to\overline V_N).
\]
The two injective copies
\[
\boxed{
\mathcal Z_N=B L_N^{\rm int}\oplus T L_N^{\rm int}
\subset\overline V_N,
\qquad \operatorname{sch}\mathcal Z_N=0}
\tag{26}
\]
have equal charge shifts and opposite parity. The vanishing is coefficientwise, not the Euler character of a localized completion.

For \(\mathcal R_N^{\rm int}=\overline V_N/\mathcal Z_N\),
\[
\boxed{
\operatorname{sch}V_N
=\operatorname{sch}\mathcal T_N^{\rm int}
+\operatorname{sch}\mathcal R_N^{\rm int},
\qquad
E\mathcal T_N^{\rm int}=E\mathcal R_N^{\rm int}=0,
\qquad BD\,\mathcal R_N^{\rm int}=0.}
\tag{27}
\]
The first term retains all elementwise \(gD\)-torsion; no uniform exponent is asserted. The second is annihilated by \(BD\) at first order. On \(gD\ne0\), its remaining scalar support is \(E=H=0\).

The companion proves that \(\mathcal Z_N\) has the same two local ordinary-dimension rates as \(\overline V_N\), while all of its signed local and complete Gaussian rates are exactly zero. It also proves that this component is not identically empty for sufficiently large rank. A rank-\(N-2\) non-Cartan seed from the inherited large-density region is lifted on the \((N-2,1,1)\) spectral chart. The same fixed spectral quasi-inverse preserves each allowed normal ideal power, so it preserves their common intersection before passing to cohomology. Two scalar spectators make \(gDW\) act injectively on the seed.

This nonemptiness statement has a strict limit. No useful uniform denominator-degree bound is obtained for the spectral lift. Clearing its resultants may cost \(N^3\) or more in scalar charge. Thus it does not prove a nonzero population of \(\mathcal Z_N\) in either unresolved quadratic-charge window.

## Remaining signed amplitude

Inserting (27) into the original finite assembly gives the exact further current
\[
\boxed{
B_N=(1-x_2)\sum_{r=0}^{L_N-1}z^r
\left(
\operatorname{sch}\mathcal T_N^{\rm int}
+\operatorname{sch}\mathcal R_N^{\rm int}
\right).}
\tag{28}
\]
The corresponding finite assembly of \(\mathcal Z_N\) is an actual nonempty subquotient with identically zero signed coefficients. Its grading shifts are external shifts; they are not multiplication by \(E^r\) on \(V_N\), since \(EV_N=0\).

Equation (28) retains the original scalar torsion, both divisor homology endpoints, every derivative/current mode, and the same ninth-batch endpoint and quotient error. Neither residual module in (27) has an evaluated entropy at the small target or the benchmark.

The two results address different parts of the task. Equations (18)–(20) evaluate whole benchmark Euler currents and their exponential cancellation. Equations (26)–(28) remove a nonempty exactly cancelling component inside the actual derived module. Neither evaluates the smaller remaining amplitude at \(S_{\mathrm B}\), improves the complete benchmark upper cap, extends an original-index equality region, or gives an interior counterexample.
