# Complete trace residual at the scalar fugacity boundary

Date: 2026-10-28. Fourteenth analytic batch, baseline 937bbcf. Status: a complete scalar-fugacity specialization of the actual signed residual is evaluated at macroscopic transverse charge, with a nonzero amplitude and exact zero quadratic pressure. A separate exact first-grade identity excludes a quadratic minimum regular grade for that residual. **No original four-charge entropy rate is evaluated.** New derivations await independent review.

The unit entry, specified problem, and fourteenth coordination were read in full. The Markdown style skill is applied. No numerical scan, unchanged-proof review, report edit, or commit was performed. This note does not repeat the earlier maximal ordinary-degree cancellation or replace the signed trace by a positive character sum.

## Actual residual and finite coefficient meaning

Use the original variables
\[
q=xuv/p,\qquad f_m=x^m+g_m,\qquad g_m=(1-x^m)h_m,
\]
\[
h_m=1-\frac{(1-u^m)(1-v^m)}
{(1-p^m)(1-q^m)},\qquad
G=\sum_{m\ge1}\frac{g_m}{m},\qquad
D_N(x)=\prod_{j=2}^N(1-x^j).
\tag{1}
\]
The complete reference and remainder of the [maximizing-root theorem](../work/maximizing-root-pressure.md) are
\[
A=e^{-G}\prod_{m\ge1}(1-h_m)^{-1}
=e^{-G}\frac{(p;p)_\infty(q;q)_\infty}
{(u;u)_\infty(v;v)_\infty},
\]
\[
U_N=I_N-A/D_N,\qquad
P_N=D_NI_N,\qquad
R_N=D_NU_N=P_N-A.
\tag{2}
\]
The cited theorem proves the full original coefficient-pressure equivalence of \(U_N\) and \(I_N\). No pressure equivalence of \(R_N(1)\) with the original array is asserted here.

The [complete Hall–Littlewood trace](../work/extensive-trace.md), equations (19)–(21), gives
\[
P_N=e^{-G}\operatorname{Tr}(C_N(x)T_h),\qquad
T_hp_\nu=h_\nu p_\nu,
\]
\[
R_N=e^{-G}\operatorname{Tr}((C_N(x)-1)T_h),
\qquad h_\nu=\prod_mh_m^{\nu_m}.
\tag{3}
\]
The second trace includes the entire identity subtraction. It is not a projector onto only those Hall–Littlewood diagrams whose length exceeds \(N\).

The conserved transverse grading is \(H=a_2+a_3+a_4\). Under \((u,v,p)\mapsto(\eta u,\eta v,\eta p)\), the dependent variable \(q\) also scales by \(\eta\). Every term of \(h_m\) has transverse degree at least \(m\). Thus a coefficient of transverse degree \(H=D\) in (3) uses only partitions \(\nu\) with \(|\nu|\le D\), finitely many symmetric-function blocks, and finitely many terms from \(e^{-G}\). This remains true when \(D\) is later chosen proportional to \(N^2\). No convergence of an unmarked infinite trace at a nonreal scalar fugacity is required.

The following specialization sums the scalar charge after multiplication by the full scalar Casimir denominator. It is a fugacity boundary value, not a derived geometric fibre or an extraction at a prescribed scalar charge.

## Complete boundary value

For every fixed \(N\ge2\),
\[
\boxed{P_N(1;u,v,p)=1.}
\tag{4}
\]
Here \(q=uv/p\), and the equality holds coefficientwise in the original transverse grading, as well as analytically on every compact strict transverse chamber.

To prove it directly, let \(0<x<1\) and define the positive scalar probability measure
\[
d\mu_{N,x}(U)
=(x;x)_N
\exp\left[\sum_{m\ge1}\frac{x^m}{m}
|\operatorname{Tr}U^m|^2\right]dU.
\tag{5}
\]
Its total mass is one by the exact scalar Cauchy identity. The original SU subtraction is retained by
\[
P_N=e^{-G}\int
\exp\left[\sum_{m\ge1}\frac{g_m}{m}
|\operatorname{Tr}U^m|^2\right]d\mu_{N,x}(U).
\tag{6}
\]
On a fixed compact strict transverse chamber there are \(C>0\) and \(0<t<1\) with \(|h_m|\le Ct^m\), uniformly for real \(x\) near one. Since \(0\le1-x^m\le m(1-x)\) and \(|\operatorname{Tr}U^m|\le N\),
\[
|G|+
\sup_U\left|\sum_m\frac{g_m}{m}
|\operatorname{Tr}U^m|^2\right|
\le C_t(N^2+1)(1-x).
\tag{7}
\]
The complete integrand in (6) tends uniformly to one at fixed rank. Positivity and normalization of (5) give (4); no limiting distribution of the scalar measure is needed.

Uniformity on transverse Cauchy tori permits coefficient extraction before \(x\uparrow1\). Equivalently, the finite graded interpretation of (3) permits the boundary value coefficient by coefficient. The scalar-normalized coefficients have the regular continuation at \(x=1\) used in the existing scalar-module and root-normal constructions. There is no interchange of this fixed-rank boundary limit with a rank-dependent inward regulator.

At this boundary \(G=0\), so the entire signed residual is
\[
\boxed{
R_N(1;u,v,p)
=1-\frac{(p;p)_\infty(uv/p;uv/p)_\infty}
{(u;u)_\infty(v;v)_\infty}.}
\tag{8}
\]
It is independent of \(N\). Equation (8) evaluates the complete trace in (3), including every regular occupation and every Hall–Littlewood shape, after the scalar fugacity specialization. It is not a value assigned to one rank layer.

## Balanced macroscopic coefficient

Let \(\mathfrak p(j)\) denote the ordinary partition number, with \(\mathfrak p(0)=1\) and \(\mathfrak p(j)=0\) for \(j<0\). Write
\[
(z;z)_\infty=\sum_{k\ge0}\epsilon(k)z^k.
\]
Euler's pentagonal identity is
\[
\epsilon(k)=
\begin{cases}
(-1)^r,&k=r(3r-1)/2,\quad r\in\mathbb Z,\\
0,&\text{otherwise}.
\end{cases}
\tag{9}
\]
The exponents are distinct as \(r\) runs over \(\mathbb Z\). This is the product identity stated in [Euler, E542, §7, in the translated original](https://arxiv.org/pdf/math/0505373#page=4).

For every \(L>0\), the complete balanced coefficient of (8) is
\[
\boxed{
[u^Lv^Lp^0]R_N(1)=-\mathcal A_L,\qquad
\mathcal A_L
=\sum_{k=0}^L\epsilon(k)^2\mathfrak p(L-k)^2
=\sum_{r\in\mathbb Z}
\mathfrak p\left(L-\frac{r(3r-1)}2\right)^2>0.}
\tag{10}
\]
Indeed, a term \(p^a(uv/p)^b\) has zero \(p\) exponent exactly when \(a=b\). The remaining two partition products supply \(\mathfrak p(L-a)^2\). This first multiplies the two complete signed Euler products; no unsigned replacement is made. The positive summands in (10) result from the exact constant-term extraction.

The \(k=0\) summand and the number of generalized pentagonal integers imply
\[
\mathfrak p(L)^2
\le\mathcal A_L
\le(1+C\sqrt L)\mathfrak p(L)^2.
\tag{11}
\]
The primary Hardy–Ramanujan asymptotic is
\[
\mathfrak p(L)\sim
\frac{1}{4\sqrt3\,L}
\exp\left(\pi\sqrt{\frac{2L}{3}}\right);
\tag{12}
\]
see [Hardy–Ramanujan, equation (1.41)](https://ramanujan.sirinudi.org/Volumes/published/ram36.html). Equations (11)–(12) already determine the exact logarithmic rate below.

The complete amplitude follows from the same input. Put \(c=\pi\sqrt{2/3}\). For \(r=L^{1/4}y+O(1)\), formula (12) gives
\[
\frac{\mathfrak p(L-r(3r-1)/2)^2}{\mathfrak p(L)^2}
\longrightarrow e^{-3cy^2/2},
\tag{13}
\]
uniformly for \(y\) in a fixed compact interval. For \(k=r(3r-1)/2\le L/2\), the uniform upper and lower consequences of (12) give
\[
\frac{\mathfrak p(L-k)^2}{\mathfrak p(L)^2}
\le C_0e^{-ck/\sqrt L}
\le C_0e^{-cr^2/\sqrt L}\qquad(r\ne0).
\tag{14}
\]
The remaining \(O(\sqrt L)\) terms with \(k>L/2\) have total ratio at most
\[
C_1L^{5/2}
\exp\left[-2c(1-1/\sqrt2)\sqrt L\right],
\tag{15}
\]
which is negligible. Dominated convergence for the rescaled lattice sum gives
\[
\frac{\mathcal A_L}{L^{1/4}\mathfrak p(L)^2}
\longrightarrow
\int_{\mathbb R}e^{-3cy^2/2}\,dy
=\left(\frac23\right)^{1/4}.
\]
Consequently
\[
\boxed{
\mathcal A_L\sim
\frac{(2/3)^{1/4}}{48}\,
L^{-7/4}
\exp\left(2\pi\sqrt{\frac{2L}{3}}\right).}
\tag{16}
\]

Fix any \(b>0\), including \(544/3375\), and take \(L_N=\lfloor bN^2\rfloor\). The exact full coefficient in (10), with transverse grade \(2L_N\), is nonzero through every sufficiently large integer rank and obeys
\[
\boxed{
[u^{L_N}v^{L_N}p^0]R_N(1)
\sim-\frac{(2/3)^{1/4}}{48b^{7/4}}\,
N^{-7/2}
\exp\left(2\pi\sqrt{\frac{2b}{3}}\,N\right).}
\tag{17}
\]
In particular,
\[
\lim_N\frac1N
\log\left|[u^{L_N}v^{L_N}p^0]R_N(1)\right|
=2\pi\sqrt{\frac{2b}{3}},
\qquad
\lim_N\frac1{N^2}
\log\left|[u^{L_N}v^{L_N}p^0]R_N(1)\right|=0.
\tag{18}
\]
This is a complete signed macroscopic-transverse coefficient evaluation. It is not a lower bound at \((1,b,b,0)\), because the scalar charge has been summed.

## Entire transverse array

The full three-charge array of (8) has zero added-one local and full Gaussian quadratic pressure at every fixed intensive transverse target. For each fixed \(\beta>0\), take
\[
|u|=|v|=|p|=e^{-\beta},\qquad
|uv/p|=e^{-\beta}.
\]
The complete product in (8) has an \(N\)-independent bound \(K_\beta\) on this torus. Its coefficient \(r(B,C,J)\) therefore satisfies
\[
|r(B,C,J)|\le K_\beta e^{\beta(B+C+J)}.
\tag{19}
\]
At a fixed three-charge center \(\gamma\) and a fixed Gaussian strength \(\kappa>0\), completing the entire lattice square gives upper added-one rate
\[
\left[\beta(\gamma_1+\gamma_2+\gamma_3)
+\frac{3\beta^2}{4\kappa}\right]_+.
\tag{20}
\]
The fixed-window cap is
\(\left[\beta(\gamma_1+\gamma_2+\gamma_3+3\varepsilon)\right]_+\).
Take the all-rank limit first, then let the fixed \(\beta\downarrow0\). Both upper caps tend to zero; the added-one lower bound is zero. All transverse charge tails and source modes remain.

These are bounds for the exact scalar-fugacity boundary value. They are not the four-charge norm of \(U_N\), and they do not control a shrinking inward scalar interval.

## Exact first regular grade

A quadratic minimum regular grade is also excluded directly. Put
\[
h^{[1]}=u+v-p-q.
\tag{21}
\]
The complete \(H=1\) part of the original source is \(g_1=(1-x)h^{[1]}\); all other Adams modes have \(H\ge2\). The scalar probability measure (5) has the exact moment
\[
\int|\operatorname{Tr}U|^2\,d\mu_{N,x}(U)
=1+x+\cdots+x^{N-1}
=\frac{1-x^N}{1-x}.
\tag{22}
\]
To prove (22), use the scalar Cauchy expansion over partitions \(\lambda\) of length at most \(N\), weighted by \(x^{|\lambda|}\). Multiplication by \(p_1=s_{(1)}\) and Schur orthogonality count all addable boxes. Write \(\lambda_i-\lambda_{i+1}=d_i\ge0\); the partition weight factors as \(\prod_i x^{id_i}\). The first row is always addable, and row \(i+1\) is addable exactly when \(d_i>0\), whose weighted probability is \(x^i\). These \(N\) possibilities give (22).

Expansion of (6) to transverse degree one now gives
\[
[H=1]I_N=\frac{x-x^N}{D_N}h^{[1]},
\qquad
[H=1]\frac A{D_N}=\frac{x}{D_N}h^{[1]}.
\]
Hence
\[
\boxed{
[H=1]U_N
=-\frac{x^N}{D_N(x)}
\left(u+v-p-\frac{xuv}{p}\right),
\qquad
[H=1]R_N
=-x^N\left(u+v-p-\frac{xuv}{p}\right).}
\tag{23}
\]
This is an exact original coefficient identity. At \(x=\zeta e^{-\tau/N^2}\), for any fixed root \(\zeta\) and \(\tau>0\),
\[
|x^N|=e^{-\tau/N}\longrightarrow1.
\tag{24}
\]
Thus root multiplicity does not create a quadratic minimum regular degree for the full residual. On the maximizing fifth-root family, the leading transverse factor tends to \(2p(\zeta^2-1)\ne0\).

This first layer has zero added-one coefficient pressure: its scalar coefficients are bounded by ordinary partition numbers. It is exactly absent from sufficiently small windows about a target with positive transverse grade. It is a support obstruction, not the retained entropy carrier.

## Pairing and remaining obstruction

Equations (10) and (17) concern the full signed trace residual at \(H\asymp N^2\). They exclude an exact weight-preserving acyclic model that annihilates this entire residual, including its scalar-fugacity boundary value. The nonzero Euler value is explicit; no spectral-sequence degeneration or cancellation of selected diagrams is assumed.

They do not exclude a pairing with an unpaired subquadratic boundary contribution. They also do not identify \(R_N\) with the Euler characteristic of an actual trace-relation complex: the Hall–Littlewood formula is an exact graded trace identity, not by itself a functorial complex construction. Such an identification must retain the full scalar normalization, original differential, and identity subtraction in (3).

The boundary evaluation does not solve the scalar coefficient problem. At transverse degree proportional to \(N^2\), the harmonic scalar degree can reach order \(N^3\), as already recorded in the [scalar-module discussion](../work/cohomological-assembly.md). An evaluated sum over that range does not determine the window at scalar charge \(N^2\). Likewise, (4) was proved at fixed rank before reaching the boundary; it is not a uniform estimate at \(\delta=\tau/N^2\).

The original four-charge rate of \(U_N\), or of its completed Schur/Hall–Littlewood tail on the required inward contour, remains unresolved. The new result is the nonzero macroscopic scalar-fugacity specialization and its complete zero-pressure estimate, together with the exact support obstruction (23).
