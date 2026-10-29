# Complete upper bound for the neutral exterior

Date: 2026-10-28. Fourteenth exploration, baseline \(\texttt{937bbcf}\). Status: the entire remaining neutral-band four-charge current has a new complete upper bound, below \(733/1000\) in the full Gaussian norm at the larger small target and below \(337/1000\) at the smaller target. Every phase outside the evaluated patch and the complete whole-torus overlap remain. These ceilings are still above gravity. A global two-mode reduction and density-boundary estimates identify the unresolved geometry. A separate coefficient-first resummation includes every determinant-column cancellation, but its norm relaxation still has an explicit above-gravity obstruction. No signed exterior rate or entropy equality is established. New derivations await independent review.

The full unit entry and [fourteenth coordination](../tmp/fourteenth-coordination.md) were read. The [completed unstable band amplitude](unstable-neutral-pressure.md) is an input, not the new result. The complete weighted coefficient bound comes from the coordinated [strong-phase theorem](strong-phase-pressure.md) and its [two-radius proof](strong-phase-signed-current.md). New companions are [the global neutral geometry](../tmp/neutral-global-saddle.md) and [the coefficient-first character resummation](../tmp/neutral-global-resummation.md). The Markdown style skill is used. No numerical scan, unchanged-proof review, report edit, or commit was performed.

## Actual exterior and complete bound

The exact source, including physical balance and the original SU factor, is

\[
S_N(X,U)=\sum_{m\ge1}\frac{f_m(X)}m
\bigl(p_m(U)p_{-m}(U)-1\bigr),
\qquad
f=1-\frac{(1-x)(1-u)(1-v)}
{(1-p)(1-xuv/p)}.
\tag{1}
\]

Keep the actual all-mode neutral band

\[
Q_N(U)=\sum_{m\ge1}\frac{a_m}{m}|p_m(U)|^2,
\qquad a_m=\Lambda\mathfrak q^m,
\]
\[
\chi_N(U)=e^{-Q_N(U)}
\sum_{K_N^\star<k\le\lceil\Theta N^2\rceil}
\frac{Q_N(U)^k}{k!},
\qquad 0\le\chi_N\le1,
\]
\[
\mathcal B_N^\star(X)
=\int_{SU(N)}\chi_N(U)e^{S_N(X,U)}\,dU.
\tag{2}
\]

The fixed lower cutoff remains
\[
K_N^\star=\lfloor\kappa_B^\star N^2\rfloor,\qquad
\kappa_B^\star=\frac{3\Lambda S_B^3}{2560(1+2B)^2}.
\]
No additional degree cutoff is introduced in this record.

The previously evaluated unstable patch \(\Omega\) lies on

\[
R_0=\left((199/200)^2,\frac14,\frac14,\frac{199}{800}\right).
\tag{3}
\]

The task's entire retained exterior is the signed coefficient current

\[
\boxed{
e_N(a)=R_0^{-a}
\int_{\mathbb T^4\setminus\Omega}
e^{-ia\cdot\theta}
\mathcal B_N^\star(R_0e^{i\theta})
\frac{d^4\theta}{(2\pi)^4}.}
\tag{4}
\]

Let \(b_N(a)=[X^a]\mathcal B_N^\star(X)\) be the unmasked band array and \(b_N^\Omega(a)\) the complete patch contribution. At every rank and every original charge,

\[
\boxed{e_N=b_N-b_N^\Omega.}
\tag{5}
\]

The new bounds apply to all of (4), not a selected part of its exterior. At
\(\alpha_\star=(1,544/3375,544/3375,0)\),

\[
\boxed{
s_+(e;\alpha_\star)
<\frac{4940273}{6750000}
<\frac{183}{250},}
\tag{6}
\]
\[
\boxed{
\limsup_{N\to\infty}N^{-2}
\log(1+\|e_N\|_{\gamma,\alpha_\star})
<\frac{81014381513}{110592000000}
<\frac{733}{1000},
\qquad \gamma\ge4096.}
\tag{7}
\]

At \(\alpha_{\rm small}=(1,1035/21296,1035/21296,0)\), the complete Gaussian ceiling is

\[
\boxed{
\limsup_{N\to\infty}N^{-2}
\log(1+\|e_N\|_{\gamma,\alpha_{\rm small}})
<\frac{337}{1000},
\qquad\gamma\ge4096.}
\tag{8}
\]

Its original local upper rate has the corresponding single-radius bound in (11) below. All Gaussian charge tails, including the spin-difference direction, are included. Every local limit takes all integer ranks first and then shrinks the original four-charge window.

These ceilings remain strictly above
\[
S_\star=\frac{8\pi\sqrt2}{75},\qquad
S_{\rm small}=\frac{\pi\sqrt{2115}}{968}.
\]
They are complete upper bounds, not an evaluated signed rate.

## Why the global bound applies to the actual band

The coordinated proof permits every physical-fugacity-independent, common-rotation-invariant gauge multiplier with modulus at most one. It does not infer this extension from an unweighted signed amplitude.

At each fixed original gauge matrix and scalar fugacity, the proof first takes the entire inner physical coefficient in \((u,v,p)\). That complete Cauchy period is independent of a common radius \(t\), since
\[
|u|=|v|=|p|=t,\qquad |q|=|x|t<1
\]
throughout the radius homotopy. The scalar pair factor stays fixed. The neutral multiplier in (2) is independent of these fugacities, so it commutes with this exact operation.

Partition the original gauge cycle by
\[
|p_1/N|^2\le7/12,\qquad |p_1/N|^2>7/12.
\]
On the first set use the complete inner torus \(t=1/5\), and on the second use \(t=3/20\). Only after this identity does the proof take absolute values and use \(|\chi_N|\le1\). No hard external phase mask is moved.

The complete first/second-mode source bounds, the same-gauge moment constraint, and the full positive tail then give two exact coefficient arrays \(b_N^{(1)},b_N^{(2)}\), with
\[
b_N=b_N^{(1)}+b_N^{(2)},
\]
\[
|b_N^{(j)}(a)|
\le
\exp\left[
N^2(C_j+o(1))+\delta_Na_1
+\beta_j(a_2+a_3+a_4)
\right],
\qquad\delta_N\longrightarrow0,
\tag{9}
\]
\[
C_1=\frac{91}{432}+\frac1{5000},\qquad
\beta_1=\log5,
\]
\[
C_2=\frac3{25}+\frac1{30000},\qquad
\beta_2=\log(20/3).
\]

All original modes, the scalar smoothing, Weyl normalization, and the SU subtraction are included in the uniform \(o(1)\). The whole complementary gauge set is the other term of (9), not an unestimated remainder.

For either \(B\), equation (9) yields

\[
s_+(b;\alpha_B)
\le\max_{j=1,2}\{C_j+2B\beta_j\},
\]
\[
\limsup_NN^{-2}\log(1+\|b_N\|_{\gamma,\alpha_B})
\le\max_{j=1,2}
\left\{C_j+2B\beta_j+\frac{3\beta_j^2}{4\gamma}\right\}.
\tag{10}
\]

A complete fixed-radius alternative at \(t=1/6\) has the same bounded-gauge-weight scope. Put
\[
C_6=\frac4{25}+\frac{4479072}{76184115875},
\qquad\beta_6=\log6.
\]
It gives

\[
\boxed{
s_+(b;\alpha_B)\le C_6+2B\log6,}
\]
\[
\boxed{
\limsup_NN^{-2}\log(1+\|b_N\|_{\gamma,\alpha_B})
\le C_6+2B\log6+\frac{3\log^26}{4\gamma}.}
\tag{11}
\]

The two-radius estimate is sharper at \(B=544/3375\), and (11) is sharper at \(B=1035/21296\). These are alternative complete coefficient estimates, so taking their minimum does not intersect phase masks.

The saved patch has
\[
s_+(b^\Omega;\alpha_B)<S_B-3/1600,
\qquad
\limsup_NN^{-2}\log(1+\|b_N^\Omega\|_{\gamma,\alpha_B})
<S_B-1/800
\]
for \(\gamma\ge4096\). These exponents lie below the right sides of (10) and (11). The exact array identity (5) and the two norm triangle inequalities therefore transfer the same constants to the entire exterior.

This order is essential: apply the weighted theorem to the **unmasked** band, then subtract the already evaluated complete patch. Applying a gauge-only radius theorem directly to the hard external mask in (4) would not be justified.

## Whole-torus overlap and scalar packet

The previous optimized torus is
\[
R_B^\star=(r_B^\star,r_B^\star,r_B^\star,(r_B^\star)^{3/2}),
\qquad r_B^\star=e^{-S_B/[3(1+2B)]}.
\]
Let \(b_N^{\mathcal C,*}\) and \(b_N^{\mathcal U,*}\) be its complete stable and unstable phase currents. The whole holomorphic band period gives exactly

\[
\boxed{
b_N^{\mathcal U,*}
=b_N^\Omega+e_N-b_N^{\mathcal C,*}.}
\tag{12}
\]

The stable term retains its completed local ceiling \(S_B/3\). Equation (12) includes its full overlap contribution. The new global bounds consequently control the entire optimized-torus unstable carrier as well, without identifying external phase subsets on different tori.

Likewise, the physical-independent gauge weight (2) commutes with the complete scalar determinant-pole transport. After the full original physical coefficient extraction, the weighted outer current retains support \(a_2+a_3+a_4\ge N^2\), and hence is zero in both small-target windows. Thus, locally,

\[
b_N=s_N^{\mathrm{sc},\chi},\qquad
\boxed{e_N=s_N^{\mathrm{sc},\chi}-b_N^\Omega.}
\tag{13}
\]

Here \(s_N^{\mathrm{sc},\chi}\) is the entire weighted scalar packet, including all repeated poles and derivative background. Equation (13) is an equality of complete coefficient arrays. The scalar packet's assigned phase band and \(\Omega\) are not silently intersected; their simultaneous deletion would require the complete overlap current. No new scalar-packet rate is inferred from (13).

## Global reduction to two unstable modes

The [geometry companion](../tmp/neutral-global-saddle.md) proves a whole-torus fact on (3):

\[
\boxed{\operatorname{Re}(1-f_m)>1/500\qquad(m\ge3).}
\tag{14}
\]

Every higher mode remains in the source. This is a uniform stability margin, not a truncation.

Indeed, with \(r=(199/200)^2\) and \(t=1/4\),
\[
\left|\arg(1-f_m)\right|
\le\arcsin(r^m)+4\arcsin(t^m).
\]
For \(m\ge3\), \(r^m<49/50\) and \(t^m\le1/64\). The cosine of this angle is greater than \(1/8\), while
\[
|1-f_m|
\ge(1-r^3)(63/65)^2>9/500.
\]
Their product exceeds \(9/4000>1/500\). Thus the actual exterior has only a two-mode unstable head, with an entire uniformly stable tail.

There is also a global restriction on the joint insertion saddle. In a full-support analytic moment chart, put
\[
q_a=\sum_m\frac{a_m}{m}z_mz_{-m}.
\]
The formal neutral-degree action at \(k/N^2\to\kappa>0\) is
\[
\mathscr S_\kappa
=\sum_m\frac{f_m-1}{m}z_mz_{-m}
-q_a+\kappa\log(q_a/\kappa)+\kappa.
\]
An occupied moment requires
\[
f_m-1=a_m(1-\kappa/q_a).
\]
An interior degree saddle requires \(q_a=\kappa\), including the equivalent discrete-phase condition. It would therefore require \(f_m=1\) on every occupied mode. But
\[
1-f_m=
\frac{(1-x^m)(1-u^m)(1-v^m)}
{(1-p^m)(1-q^m)}
\ne0
\]
throughout the strict physical chamber.

Hence no nonzero charged joint interior saddle exists in this full-support bulk, even at multiple mode collisions. This is an algebraic exclusion, not a bound on an integral. Degree endpoints, gapped-density saddles, and complete gauge-contour boundaries remain. Omitting them would discard the actual unresolved exterior.

## Complete density-boundary penalty

The same companion gives quantitative control of that boundary. For any probability measure on the circle, rotate its moments so that \(s_1=\sqrt y\ge0\), and put
\[
t_2=|s_2|,\qquad
\delta=(1+t_2)/2-y\ge0.
\]
The exact quadratic-polynomial identity and Cauchy–Schwarz imply

\[
\boxed{
|s_3|
\ge\left[\sqrt y\,|1-2t_2|-2\sqrt\delta\right]_+.}
\tag{15}
\]

Thus, writing \(e_m=\operatorname{Re}f_m-1\), the complete real Haar/source energy has
\[
\mathcal E_X(\mu)
\le e_1y+\frac{e_2}{2}t_2^2
-\frac{c_3}{3}
\left[\sqrt y\,|1-2t_2|-2\sqrt\delta\right]_+^2
\]
whenever \(e_3\le-c_3<0\) and the remaining activities are nonpositive. For \(e_1=E>0\), \(e_2=-b<0\), this yields the explicit full-gauge certificate

\[
\boxed{
\mathcal E_X(\mu)\le
\max_{0\le t_2\le1}
\left\{
\frac E2(1+t_2)-\frac b2t_2^2
-\frac{E c_3(1+t_2)(1-2t_2)^2}
{6(E+3c_3)}
\right\}.}
\tag{16}
\]

The complete stable tail supplies an additional logarithmic penalty, including the shape where (15) vanishes. Its moment determinant obeys
\[
D_3\le2(1-t_2)\delta,\qquad
D_3\ge\frac16e^{-6I(\mu)},\qquad
I(\mu)=\sum_{m\ge1}\frac{|s_m|^2}{m}.
\]
Consequently

\[
\boxed{
I(\mu)\ge
\frac16\log\frac1{12(1-t_2)\delta}.}
\tag{17}
\]

With the uniform margin \(\gamma_0=1/500\) from (14), the entire source energy satisfies

\[
\boxed{
\mathcal E_X(\mu)
\le e_1y+\frac{e_2}{2}t_2^2
-\gamma_0\left[
\frac16\log\frac1{12(1-t_2)\delta}
-y-\frac{t_2^2}{2}
\right]_+.}
\tag{18}
\]

These inequalities hold on the complete probability-moment body and quantify the stable tail forced by a two-mode boundary profile. To apply them to the finite-rank integral, the companion uses finite-head Haar exponential bounds and then passes to the complete source. It does not substitute a finite atomic empirical measure into the infinite logarithmic energy.

Equations (16) and (18) give alternative complete upper certificates for the fixed-torus exterior. Their remaining phase optimization is not assigned a new numerical value here. The evaluated bounds (6)–(8) use the coordinated global physical-source estimate, not an unproved optimization of these boundary inequalities.

## A global coefficient-first resummation

The second new route works before taking any physical coefficient norm. Let
\[
E(X)=e^{-\sum_m f_m(X)/m}.
\]
The exact cycle expansion is
\[
\exp\left[\sum_{m\ge1}\frac{f_m(X)}m
p_m(U)p_{-m}(U)\right]
=\sum_{D\ge0}\sum_{\nu\vdash D}
\frac{f_\nu(X)}{z_\nu}\,
p_\nu(U)p_\nu(U^{-1}).
\tag{19}
\]
The original physical grading bounds \(D\le\lfloor j(a)/2\rfloor\) after extraction of a fixed original charge \(a\).

The [resummation companion](../tmp/neutral-global-resummation.md) changes from power sums to Schur characters, performs the signed physical coefficient extraction inside the coefficient matrix, and then coherently folds **every** determinant-column lift to canonical \(SU(N)\) partitions. All diagonal and off-diagonal terms and all column shifts remain. Its exact result is

\[
\boxed{
b_N(a)=\operatorname{Tr}
\left(G_N^\chi\,\mathcal A_N(a)\right),
\qquad 0\le G_N^\chi\le I.}
\tag{20}
\]

Here \(G_N^\chi\) is the actual neutral Gram operator, not an arbitrary contraction chosen after the coefficient:
\[
G_N^\chi(\lambda,\mu)
=\int_{SU(N)}\chi_N(U)
s_\lambda(U)\overline{s_\mu(U)}\,dU.
\]
The finite matrix \(\mathcal A_N(a)\) already contains the entire physical source, original SU factor, and all admissible determinant-column sums. This is a global exact resummation of the actual unmasked band. In the exterior it gives
\[
e_N(a)=\operatorname{Tr}(G_N^\chi\mathcal A_N(a))
-b_N^\Omega(a).
\tag{21}
\]

The norm relaxation of (20), however, still cannot reach gravity. For the all-rank target sequence, the companion proves

\[
\liminf_NN^{-2}\log\|\mathcal A_N(a_N)\|_1
\ge\mathcal R(B),
\]
\[
\boxed{
\mathcal R(B)
=(1+2B)+2(1+2B)\log(5/6)
-\frac14-\frac12\log3-2B\log B>S_B.}
\tag{22}
\]

This obstruction survives the complete coherent column fold. A maximal-physical-grade canonical diagonal block has no higher-column term left to cancel it; its complete diagonal sum is a rank-\((N-1)\) three-bosonic-matrix coefficient. A fixed positive GWW density with first moment \(5/6\) and logarithmic Haar energy
\(-1/4-(\log3)/2\), together with Stirling's formula, proves (22) through every rank.

The companion gives explicit rational separations:
\[
\mathcal R(1035/21296)-S_{\rm small}
>\frac{107}{186340},\qquad
\mathcal R(544/3375)-S_\star
>\frac{128483}{2480625}.
\tag{23}
\]

These are lower bounds on the proposed norm certificate. They are **not** lower bounds on the band, its exterior, or the original index. Even after every column cancellation is summed, replacing the actual pairing in (20) by a bound that uses only \(0\le G_N^\chi\le I\) loses essential signed alignment. The surviving positive operator block is not an independently positive state sector of the index.

## Remaining rate

The entire assigned exterior (4) now has the complete upper bounds (6)–(8). The whole-torus overlap (12), exact scalar packet identity (13), and global character pairing (21) preserve every original complementary current. No external phase mask is intersected with a mask on another torus without its completed coefficient identity.

The new global geometry reduces the unstable head to two modes and excludes nonzero full-support joint degree saddles. It does not evaluate the resulting density-boundary or signed operator contribution. The complete upper bounds remain above gravity, and the coherent character norm obstruction shows why another unsigned norm relaxation cannot close the gap.

The unresolved task is the signed rate of the full pairing or exterior in (21), including its gauge-density boundary and all external phases. No new equality region or interior counterexample is established.
