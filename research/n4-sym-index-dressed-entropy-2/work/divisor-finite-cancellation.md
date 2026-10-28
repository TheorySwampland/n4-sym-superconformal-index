# Finite cancellation in the physical divisor current

Date: 2026-10-28. Tenth analytic batch. Status: evaluated whole packet and whole complementary current at the unresolved benchmark, with quantified local and complete Gaussian cancellation. The signed residual after that cancellation remains unevaluated at gravity. No new cutoff, numerical scan, independent review, shared-report edit, or commit was introduced.

The actual retained finite \(E\)-segment admits an exact source decomposition into two completed currents whose local rates both equal

\[
\boxed{S_{\mathrm{id}}^{\mathrm B}=11\log11-5\log5-6\log3>\frac{35}{3}.}
\tag{1}
\]

Their original four-charge Gaussian norms have the same explicitly evaluated rate \(\Psi_\kappa^{\mathrm B}\) below. The currents cancel with exponential relative accuracy greater than \(7/2\) at the original benchmark charge, and greater than \(5/2\) in the complete Gaussian norm for every fixed \(\kappa\ge256\). Every source degree outside the displayed packet, the stable contribution, the actual collision/normal quotient, the omitted fine-zero part, and both translated endpoints remain in the complementary current.

These are currents in an exact Euler-character expansion of the actual complete divisor segment. The packet is selected by ordinary Frobenius degree and its minimal physical grade; it is not asserted to be a \(Q\)-stable cohomology subspace, an individual divisor homology group, or a new lower bound for the original index.

## Actual completed current

Put

\[
n=N^2,\qquad
\alpha_{\mathrm B}=(5,3,3,0),\qquad
a_N=n\alpha_{\mathrm B},\qquad
S_{\mathrm B}=\frac{\pi\sqrt{15}}2.
\tag{2}
\]

Use the actual collision/normal ideal \(J_N\subset H_N\) in [divisor-localized-entropy.md](divisor-localized-entropy.md), with collision cutoff \(\max\{1,\lfloor N/14\rfloor\}\), Levi dimension cutoff \(n/24\), and normal cutoff \(\lfloor n/10\rfloor\). Write

\[
J_N^+=(J_N)_{\nu>0},\qquad
\nu=n_1+n_3,\qquad
K_N=\ker(\delta:J_N^+\longrightarrow J_N^+),
\]
\[
F_N=\operatorname{sch}J_N^+,
\qquad
A_N=\operatorname{sch}\mathbf D_E(K_N),
\qquad E=\operatorname{Tr}(X_1^2X_2).
\tag{3}
\]

The complete derived quotient retains both \(K_N/EK_N\) and the shifted odd \(\operatorname{Ann}_{K_N}(E)\). Set

\[
z=x_1^2x_2,\qquad
\mu=(2,1,0,0),\qquad
L_N=\left\lfloor\frac{49n}{20}\right\rfloor.
\]

The retained current is exactly

\[
\boxed{
B_N=(1-x_2)\sum_{r=0}^{L_N-1}z^rA_N
=(1-z^{L_N})F_N.}
\tag{4}
\]

This is the full positive-fine sector, so the intermediate crossing of \(a_1=a_3\) does not delete any channel. Define the complete error

\[
d_N=I_N-F_N
=\operatorname{sch}(H_N/J_N)+\operatorname{sch}(J_N)_{\nu=0}.
\tag{5}
\]

The saved benchmark transfer gives

\[
\boxed{
s_+^{\,I-B}(\alpha_{\mathrm B})<6.071,
\qquad
\limsup_N\frac1n\log\bigl(1+\|I_N-B_N\|_{\kappa,\alpha_{\mathrm B}}\bigr)
<6.072,\quad\kappa\ge256.}
\tag{6}
\]

Here \(s_+\) uses the original shrinking-window prescription, and throughout this note

\[
\|v_N\|_{\kappa,\alpha_{\mathrm B}}^2
=\sum_{a\in\mathbb Z^4}|v_N(a)|^2
e^{-2\kappa|a-n\alpha_{\mathrm B}|_2^2/n}.
\tag{7}
\]

All four charges and their complete tails are included. The rank limit is taken first at fixed \(\kappa\). Equation (6) is used at its saved status, without repeating its endpoint or quotient calculation.

## Exact source decomposition

Use the original physical single-letter function

\[
f(X)=1-\frac{(1-x_1)(1-x_2)(1-x_3)}{(1-p)(1-q)},
\qquad q=\frac{x_1x_2x_3}{p},
\qquad \mathcal E(X)=\operatorname{PE}[-f(X)].
\tag{8}
\]

For a partition \(\rho=(1^{m_1}2^{m_2}\cdots)\), put
\(f_\rho=\prod_m f(X^m)^{m_m}\) and \(z_\rho=\prod_m m^{m_m}m_m!\). The exact gauge-singlet/Frobenius identity is

\[
I_N=I_\infty-\mathcal T_N,
\qquad
I_\infty=\mathcal E(X)\prod_{m\ge1}\frac1{1-f(X^m)},
\]
\[
\mathcal T_N
=\mathcal E(X)\sum_{d>N}\,
\sum_{\substack{\lambda\vdash d\\\ell(\lambda)>N}}
\sum_{\rho\vdash d}
\frac{\chi^\lambda(\rho)^2}{z_\rho}f_\rho(X).
\tag{9}
\]

The ordinary partition degree \(d\) is an auxiliary Frobenius label, not an original conserved charge. Equation (9) is first an identity in the positive physical grading
\(j(a)=2(a_1+a_2+a_3)+3a_4\). Every coefficient involves finitely many \(d\), because the minimum physical grade of a degree-\(d\) source is \(2d\). No interchange of an infinite unsigned source sum and a Gaussian norm is required below.

Take the complete degree

\[
D_N=11n.
\tag{10}
\]

At its minimal physical grade \(2D_N=22n\), the only letters are \(x_1,x_2,x_3\), and the common SU factor \(\mathcal E\) contributes only its vacuum. The whole forbidden-degree packet is therefore the finite polynomial

\[
\boxed{
P_N(X)=
\sum_{\substack{\lambda\vdash D_N\\\ell(\lambda)>N}}
\sum_{\rho\vdash D_N}
\frac{\chi^\lambda(\rho)^2}{z_\rho}
\prod_{m\ge1}(x_1^m+x_2^m+x_3^m)^{m_m}.}
\tag{11}
\]

Every forbidden diagram and every cycle type at this degree is included. There is no diagram-dimension cutoff, cycle-count cutoff, or small-charge carrier imported into (11).

Separate this actual summand of \(\mathcal T_N\), and define

\[
\boxed{
\begin{aligned}
\mathcal P_N&=-(1-z^{L_N})P_N,\\
\mathcal C_N&=(1-z^{L_N})
\left[I_\infty-(\mathcal T_N-P_N)-d_N\right].
\end{aligned}}
\tag{12}
\]

Then the full original four-charge arrays satisfy the exact identity

\[
\boxed{B_N=\mathcal P_N+\mathcal C_N.}
\tag{13}
\]

The complete shifted copy of \(P_N\) is retained in \(\mathcal P_N\). The second line of (12) explicitly includes all other physical terms of degree \(D_N\), all lower and higher degrees, the entire stable series, both terms of (5), and their translated copies. Thus \(\mathcal C_N\) is the entire complementary current in this specified source expansion. It is not one selected sign or one arbitrary character term.

The construction can equivalently be made inside (4): insert the source summand \(-(1-z)(1-x_2)^{-1}P_N\) into the complete \(A_N\) expansion, then perform the finite signed segment sum. Its result is exactly the first line of (12). This is an Euler-current identity only; it does not identify an invariant subspace of the cohomology.

## Complete packet evaluation

Since \(D_N>N^2\), a diagram of degree \(D_N\) and its transpose cannot both fit in the \(N\times N\) square. Transposition preserves the symmetric-group dimension \(f^\lambda\). Therefore the identity-cycle weight of the whole forbidden family satisfies

\[
\sum_{\substack{\lambda\vdash D_N\\\ell(\lambda)>N}}
\frac{(f^\lambda)^2}{D_N!}\ge\frac12.
\tag{14}
\]

For each cycle type, character orthogonality gives

\[
0\le
\sum_{\substack{\lambda\vdash D_N\\\ell(\lambda)>N}}
\frac{\chi^\lambda(\rho)^2}{z_\rho}
\le1.
\]

A coloring of its cycles injects into a coloring of \(D_N\) labeled positions. Thus, for every nonnegative electric triple with \(a_1+a_2+a_3=D_N\), the already completed packet obeys

\[
\boxed{
\frac12\frac{D_N!}{a_1!a_2!a_3!}
\le P_N(a_1,a_2,a_3,0)
\le p(D_N)\frac{D_N!}{a_1!a_2!a_3!}.}
\tag{15}
\]

Here \(p(D_N)=e^{O(\sqrt{D_N})}=e^{o(n)}\) is the number of partitions. This estimate has summed the complete diagram and cycle family before taking the coefficient norm.

Uniform Stirling estimates prove

\[
\lim_N\frac1n\log P_N(a_N)
=S_{\mathrm{id}}^{\mathrm B},
\tag{16}
\]

and the same value for both local-window rates of \(P_N\). A short rational certificate for (1) uses

\[
S_{\mathrm{id}}^{\mathrm B}
=11\log\frac{11}{5}+6\log\frac53,
\]
\[
\log\frac{11}{5}
>2\left(\frac38+\frac13\left(\frac38\right)^3\right)
=\frac{201}{256},
\qquad
\log\frac53
>2\left(\frac14+\frac13\left(\frac14\right)^3\right)
=\frac{49}{96}.
\]

Consequently

\[
\boxed{
S_{\mathrm{id}}^{\mathrm B}>\frac{2995}{256}
=\frac{35}{3}+\frac{25}{768}.}
\tag{17}
\]

No numerical estimate of a large-rank diagram distribution is used.

## Gaussian evaluation

The number of electric triples in (15) is polynomial in \(n\). Uniform Stirling estimates and the elementary Laplace principle give, for every fixed \(\kappa>0\),

\[
\boxed{
\lim_N\frac1n\log\|P_N\|_{\kappa,\alpha_{\mathrm B}}
=\Psi_\kappa^{\mathrm B},}
\tag{18}
\]
\[
\Psi_\kappa^{\mathrm B}
=\max_{\substack{\gamma_i\ge0\\\gamma_1+\gamma_2+\gamma_3=11}}
\left[11\log11-\sum_{i=1}^3\gamma_i\log\gamma_i
-\kappa\bigl((\gamma_1-5)^2+(\gamma_2-3)^2+(\gamma_3-3)^2\bigr)\right].
\]

The objective is strictly concave. Its unique maximizer is \((11-2u_\kappa,u_\kappa,u_\kappa)\), where

\[
\log\frac{11-2u_\kappa}{u_\kappa}
=6\kappa(u_\kappa-3),
\qquad 3<u_\kappa<\frac{11}{3}.
\tag{19}
\]

In particular,

\[
\boxed{
S_{\mathrm{id}}^{\mathrm B}
\le\Psi_\kappa^{\mathrm B}
\le S_{\mathrm{id}}^{\mathrm B}
+\frac{\log^2(5/3)}{6\kappa},
\qquad
\lim_{\kappa\to\infty}\Psi_\kappa^{\mathrm B}
=S_{\mathrm{id}}^{\mathrm B}.}
\tag{20}
\]

For the upper inequality, bound the entropy by its tangent at \((5,3,3)\) and optimize the resulting linear form minus the quadratic penalty on the sum-zero tangent plane. The squared norm of the tangent gradient is \(2\log^2(5/3)/3\).

The shift retained in (12) is harmless here for a proved reason. If \(\ell_N=L_N/n\), every point in the support of \(z^{L_N}P_N\) has total electric charge \((11+3\ell_N)n\) and fourth charge zero. Its squared distance from \(n\alpha_{\mathrm B}\), divided by \(n^2\), is at least \(3\ell_N^2\). The entropy in (15) is at most \(11\log3\). Therefore

\[
\boxed{
\limsup_N\frac1n\log\|z^{L_N}P_N\|_{\kappa,\alpha_{\mathrm B}}
\le11\log3-3\kappa\left(\frac{49}{20}\right)^2<0,
\qquad\kappa\ge256.}
\tag{21}
\]

The unshifted and shifted packets are supported on different exact physical grades. They are orthogonal in (7), so their squared norms add in \(\mathcal P_N\), irrespective of its sign. Combining (18) and (21) proves

\[
\boxed{
\lim_N\frac1n\log\|\mathcal P_N\|_{\kappa,\alpha_{\mathrm B}}
=\Psi_\kappa^{\mathrm B},\qquad\kappa\ge256.}
\tag{22}
\]

In sufficiently small fixed windows about \(\alpha_{\mathrm B}\), the shifted packet is absent. Thus both local-window rates of \(\mathcal P_N\) equal (1), and \(\mathcal P_N(a_N)=-P_N(a_N)\).

## Complete upper comparison

For the Gaussian comparison, use the full-mode original Haar bound from [phase-cover.md](phase-cover.md), equations (5) and (12), on

\[
|x_1|=e^{-\tau/n},\qquad
|x_2|=|x_3|=|p|=t=\frac14,
\qquad\tau>0.
\]

It gives the complete signed estimate

\[
\log\sup_{\mathbb T^4}|I_N|
\le n\sum_{m\ge1}\frac{\Phi(4^{-m})}{m}
+O_\tau(N\log(N+1)),
\qquad
\Phi(s)=\frac{8s^2(1+s^2)}{(1-s^2)^2}.
\tag{23}
\]

All physical modes, the original gauge integral, and the SU factor are retained. The first term is \(136/225\). For \(m\ge2\),

\[
\frac{8(1+16^{-m})}{(1-16^{-m})^2}
\le\frac{526336}{65025},
\qquad
\sum_{m\ge2}\frac{16^{-m}}m\le\frac1{480}.
\]

Hence the full pressure bound satisfies

\[
\sum_{m\ge1}\frac{\Phi(4^{-m})}{m}
\le\frac{136}{225}+\frac{65792}{3901500}
=\frac58-\frac{28811}{7803000}<\frac58.
\tag{24}
\]

Original four-charge Cauchy extraction, followed by completion of the square over the entire charge lattice, proves

\[
\boxed{
\limsup_N\frac1n\log\bigl(1+\|I_N\|_{\kappa,\alpha_{\mathrm B}}\bigr)
\le U_\kappa^{\mathrm B}
:=\frac58+6\log4+\frac{3\log^24}{4\kappa}
<\frac{91}{10},\quad\kappa\ge256.}
\tag{25}
\]

The scalar Cauchy cost is \(o(1)\) after division by \(n\). The Gaussian lattice prefactor is also subexponential. For a rational certificate of the last inequality, the arctanh series gives \(\log2\le25/36<7/10\), hence \(\log4<7/5\). At \(\kappa=256\), substitution leaves the positive gap \(1773/25600\) below \(91/10\). Equation (6) and the triangle inequality then give the same upper cap for the complete actual \(B_N\).

For the local comparison, retain the stronger inherited original-window theorem

\[
s_+^{I}(\alpha_{\mathrm B})<8.133312.
\tag{26}
\]

Its source is [scalar-haar-paired-mode-envelope-63.md](../../n4-sym-index-dressed-entropy/work/scalar-haar-paired-mode-envelope-63.md), with its [physical coefficient transfer](../../n4-sym-index-dressed-entropy/work/scalar-haar-physical-coefficient-transfer-63.md); its inherited scope is recorded in [the current report](../output/report.md). No certificate from that calculation is rerun here. Combining (26) with (6) gives

\[
\boxed{s_+^{B}(\alpha_{\mathrm B})<8.133312.}
\tag{27}
\]

The local cap (27) is used only for local statements. The separately proved fixed-strength Gaussian cap is (25); no implication from (26) to a fixed-strength Gaussian tail is assumed.

## Quantified cancellation

The exact identity (13), the strict gap between (22) and (25), and both triangle inequalities imply

\[
\boxed{
\lim_N\frac1n\log\|\mathcal C_N\|_{\kappa,\alpha_{\mathrm B}}
=\Psi_\kappa^{\mathrm B},\qquad\kappa\ge256,}
\tag{28}
\]
\[
\boxed{
\limsup_N\frac1n
\log\frac{\|\mathcal P_N+\mathcal C_N\|_{\kappa,\alpha_{\mathrm B}}}
{\|\mathcal P_N\|_{\kappa,\alpha_{\mathrm B}}}
\le U_\kappa^{\mathrm B}-\Psi_\kappa^{\mathrm B}
<-\frac52.}
\tag{29}
\]

In particular, the two normalized weighted coefficient vectors become oppositely aligned to this exponential relative precision. The entire complement has been evaluated as a signed current; it has not been bounded by the sum of absolute values of its source pieces.

The local triangle inequalities similarly give the exact rates

\[
\boxed{
s_-^{\mathcal P}(\alpha_{\mathrm B})
=s_+^{\mathcal P}(\alpha_{\mathrm B})
=s_-^{\mathcal C}(\alpha_{\mathrm B})
=s_+^{\mathcal C}(\alpha_{\mathrm B})
=S_{\mathrm{id}}^{\mathrm B}.}
\tag{30}
\]

At the original charge sequence \(a_N=(5n,3n,3n,0)\), equations (16), (27), and \(\mathcal P_N(a_N)=-P_N(a_N)\) prove

\[
\boxed{
\limsup_N\frac1n
\log\left|1+\frac{\mathcal C_N(a_N)}{\mathcal P_N(a_N)}\right|
\le8.133312-S_{\mathrm{id}}^{\mathrm B}
<-\frac72.}
\tag{31}
\]

Equivalently, \(\mathcal C_N(a_N)/\mathcal P_N(a_N)=-1+O(e^{-(7/2-o(1))n})\). The packet coefficient is negative and the complementary coefficient is eventually positive. Their absolute coefficient rates both equal (1).

As a transparent finite-grade corollary, project (13) to \(j=22n\). The shifted packet has grade \(22n+6L_N\), so

\[
\mathsf P_{j=22n}B_N
=-P_N+\mathsf P_{j=22n}\mathcal C_N.
\tag{32}
\]

The grade projection is contractive for (7). Its complete complement has the same rate \(\Psi_\kappa^{\mathrm B}\) and the same cancellation bound (29). In (32), only finitely many ordinary source degrees contribute; every lower degree and SU shift is still present. The full-current statement (12)–(31) is stronger and does not require this projection.

## Scope and remaining amplitude

The ninth-batch small-charge result in [finite-singlet-asymptotic.md](finite-singlet-asymptotic.md) evaluated a minimal-grade packet and its complete lower-degree complement inside a previously retained finite singlet carrier. The present result concerns the unresolved benchmark, uses the whole forbidden family at degree \(11N^2\), and follows that packet through the actual completed \(E\)-segment while retaining its shifted copy and the entire four-charge complement.

The newly evaluated quantities are the packet and complementary-current rates (22), (28), and (30), and their quantitative cancellation (29), (31). The complete benchmark index upper bound is not improved. Neither \(\mathcal P_N\) nor \(\mathcal C_N\) is asserted to be a separate cohomology summand. Their positive rates therefore supply no index lower bound and no estimate for an individual \(E\)-torsion module.

After their cancellation the residual is precisely the actual retained current \(B_N\). Its original-index difference remains below the saved gravitational threshold by (6), but its own signed entropy is not determined by this calculation. In particular, neither \(S_{\mathrm B}\) nor a separated alternative to it has been obtained. The result rules out using the absolute norm of these complete ordinary-degree source currents as a sharp estimate of that remaining amplitude.
