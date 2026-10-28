# Uniform central Gaussian amplitude of the fermion determinant

Date: 2026-10-28. Seventh analytic batch. Status: evaluated complete central Gaussian contribution, uniformly over all four physical phases, with a legal stronger scalar regulator. The complementary large-field contribution remains unevaluated. The full entry and current report were reread. No numerical calculation or independent review was performed.

The boundary determinant from [fermion-cluster-pressure.md](fermion-cluster-pressure.md) admits a uniform central-field evaluation. With

\[
\delta_N=\frac1{\log(N+e)},\qquad r_N=e^{-\delta_N},
\tag{1}
\]

its exact canonical Gaussian contribution from a weighted field ball of radius \(N/[64\log^2(N+e)]\) has the stable signed amplitude

\[
\boxed{
D_N(x)I_N^{\mathrm{cen}}
=e^{-G}\prod_{m\ge1}(1-h_m)^{-1}
+O\!\left(e^{-cN/\log(N+e)}\right).
}
\tag{2}
\]

The estimate is uniform over the complete four-phase torus at every fixed \(0<t\le1/4\), including all scalar phases. It retains every physical source mode. The leading factor in (2) is bounded above and away from zero by constants depending only on \(t\). In particular, this exact central contribution has zero quadratic pressure.

The original index is the sum of this contribution and its original Gaussian-cycle complement. Equation (2) does not bound that complement. No complete pressure bound below the gravitational allowance is established.

## Original torus and legal comparison

Retain

\[
x=r_Ne^{i\theta_x},\qquad
|u|=|v|=|p|=t,\qquad q=xuv/p,
\]
\[
f_m=x^m+(1-x^m)h_m,\qquad
G=\sum_{m\ge1}\frac{(1-x^m)h_m}{m},
\qquad D_N(x)=\prod_{j=2}^N(1-x^j).
\tag{3}
\]

The regulator (1) is stronger than the pressure-equivalent mesoscopic regulator previously established in [giant-small-source-pressure.md](giant-small-source-pressure.md). No equality of the two torus pressures is assumed here. A new upper bound on the torus (3) would still be a valid coefficient certificate: the exact Cauchy formula gives

\[
|c_N(a)|\le M_N^{(\delta)}(t)
\exp\left[\delta_Na_1+\beta(a_2+a_3+a_4)\right],
\qquad\beta=-\log t.
\tag{4}
\]

At a fixed intensive charge, the normalized scalar cost tends to \(\delta_N\alpha_1=0\). Hence

\[
s_+(\alpha)
\le\limsup_NN^{-2}\log(1+M_N^{(\delta)}(t))
+\beta(\alpha_2+\alpha_3+\alpha_4).
\tag{5}
\]

Thus the complete-pressure allowances in [scalar-pressure-tolerance.md](scalar-pressure-tolerance.md) apply also to a directly proved bound at (1). Only this one-sided implication is used.

Both scalar normalization directions are controlled on (3):

\[
\log^+|D_N(x)|
\le\sum_{j\ge1}r_N^j
\le\frac1{\delta_N},
\]
\[
\log^+|D_N(x)^{-1}|
\le\log(r_N;r_N)_\infty^{-1}
\le\frac{\pi^2}{6\delta_N}.
\tag{6}
\]

For the last inequality, expand the logarithm and use \((e^{k\delta}-1)^{-1}\le(k\delta)^{-1}\).

## Complete Gaussian field

Use the exact scalar-reference Gaussian variables from the sixth-batch determinant:

\[
a_m=\sqrt{mh_m}\,Z_m,\qquad
b_m=\sqrt{mh_m}\,\overline{Z_m},
\tag{7}
\]

where the \(Z_m\) are independent standard complex Gaussians. No Gaussian contour is changed. Fix

\[
s=\frac12\log2,\qquad
W=\sum_{m\ge1}
\frac{e^{sm}|a_m|+|b_m|}{\sqrt m},
\qquad L_N=\frac{\delta_N^2N}{64}.
\tag{8}
\]

For \(t\le1/4\), the complete physical majorant gives

\[
|h_m|
\le\frac{4t^m+2t^{2m}}{(1-t^m)^2}
\le8t^m.
\tag{9}
\]

Consequently \(W\) is finite almost surely, with a uniform exponentially decaying coefficient envelope in its Gaussian series.

Let

\[
\mathcal Z_x(\kappa;a,b)
=\det\left(1+\kappa L_xe^Be^{A-A_x}\right),
\quad
A=\sum_{m\ge1}\frac{a_m}{m}S^m,\quad
B=\sum_{m\ge1}\frac{b_m}{m}(S^*)^m.
\tag{10}
\]

Here \(L_xe_k=x^ke_k\) on the Hardy basis. The central contribution in (2) is the actual canonical integral

\[
I_N^{\mathrm{cen}}
=(1-x)e^{-G}x^{-E_N}
\mathbb E\!\left[
\mathbf1_{\{W\le L_N\}}
[\kappa^N]\mathcal Z_x(\kappa;a,b)
\right],
\qquad E_N=\frac{N(N-1)}2.
\tag{11}
\]

Canonical extraction is performed before the Gaussian average. The complementary integral uses the indicator \(\mathbf1_{\{W>L_N\}}\), on the same original cycle, and their sum is exactly \(I_N\). Fixed-rank convergence and infinite-mode completion follow as in the sixth-batch note; the weighted field in (8) supplies the additional summability used below.

## Weighted boundary estimate

Retain the already proved exact identities

\[
C=e^{-B}e^{-A}e^Be^A,\qquad
\mathcal Z_x=\det(1+\kappa L_xe^B C),
\]
\[
\mathcal Z_x^0(\kappa)=\det(1+\kappa L_x)
=\prod_{k\ge0}(1+\kappa x^k),\qquad
\det C=\exp\left(\sum_m\frac{a_mb_m}{m}\right).
\tag{12}
\]

Put \(T=1-C^{-1}\), and let \(D e_k=k e_k\). The new weighted estimate is

\[
\boxed{\|e^{sD}T\|_1\le e^{3W}W^2.}
\tag{13}
\]

To prove it, write

\[
T=e^{-A}e^{-B}(e^Be^A-e^Ae^B).
\]

The double Duhamel formula inserts one commutator \([B,A]\). The operator \([(S^*)^n,S^m]\) has rank \(\min(m,n)\), with all of its nonzero rows below \(m\). Therefore

\[
\|e^{sD}[B,A]\|_1
\le\sum_{m,n}
\frac{e^{sm}|a_mb_n|\min(m,n)}{mn}
\le W^2.
\]

Moving the row weight through the other factors multiplies a positive shift coefficient by \(e^{sm}\) and a negative one by \(e^{-sm}\). Their total operator-norm cost is at most \(e^{3W}\). This proves (13), first at a finite mode cutoff and then in weighted trace norm. The same bound controls \(\|T\|_1\).

The negative triangular source can now be conjugated exactly. Define

\[
J=\sum_{m\ge1}
\frac{b_m}{m(1-x^m)}(S^*)^m,\qquad Q=e^{-J}.
\tag{14}
\]

Since \((S^*)^mL_x=x^mL_x(S^*)^m\),

\[
L_xe^B=Q L_xQ^{-1}.
\tag{15}
\]

Unlike the first boundary similarity, (14) has thermal denominators. Their size is explicit:

\[
\|J\|\le\frac{W}{1-r_N}
\le\frac{2W}{\delta_N}.
\tag{16}
\]

The last inequality holds for sufficiently large \(N\). The same bound holds for \(e^{sD}Je^{-sD}\), because all its shifts are negative.

## Canonical activity and resolvent

Choose the canonical Cauchy circle

\[
|\kappa|=\rho_N
=\exp[\delta_N(N-\tfrac12)].
\tag{17}
\]

Every scalar and activity phase is allowed. Its half-level location gives

\[
\sup_{k\ge0}|1+\kappa x^k|^{-1}
\le\frac4{\delta_N}.
\tag{18}
\]

Indeed, \(|\kappa x^k|=\exp[\delta_N(N-\tfrac12-k)]\), which is separated from one by at least \(1-e^{-\delta_N/2}\). In particular, no free determinant zero lies on this Cauchy circle.

Let \(P_K\) project onto \(0\le k<K\), with \(K=\lfloor N/2\rfloor\). On that range,

\[
\|(1+\kappa L_x)^{-1}P_K\|
\le2e^{-\delta_NN/2}
\tag{19}
\]

for large \(N\). On the complementary rows use (18) and the weight \(e^{sD}\).

The exact determinant ratio can be written

\[
\frac{\mathcal Z_x}{\mathcal Z_x^0}
=\det C\,
\det\left(1-(1+\kappa L_xe^B)^{-1}T\right).
\tag{20}
\]

Equations (13)–(19) prove

\[
\begin{aligned}
\epsilon_N(W)
&:=\|(1+\kappa L_xe^B)^{-1}T\|_1\\
&\le e^{4W/\delta_N+3W}W^2
\left(
2e^{-\delta_NN/2}
+\frac4{\delta_N}e^{-s\lfloor N/2\rfloor}
\right).
\end{aligned}
\tag{21}
\]

For clarity, the proof splits \((1+\kappa L_x)^{-1}Q^{-1}T\) into its first \(K\) rows and its remaining rows, then uses (15). Both \(Q\) and \(Q^{-1}\) cost at most \(e^{2W/\delta_N}\); the weighted negative-shift conjugate has the same bound.

On \(W\le L_N\), the first positive exponent in (21) is at most \(\delta_NN/16\). The term \(3W\) and all polynomial prefactors are smaller than \(\delta_NN\). The second negative exponent is stronger. Thus, for some fixed \(c>0\),

\[
\sup_{\substack{W\le L_N\\|\kappa|=\rho_N\\
\text{physical phase}}}
\epsilon_N(W)\le e^{-c\delta_NN}.
\tag{22}
\]

The standard determinant estimate \(|\det(1+K)-1|\le e^{\|K\|_1}-1\) then gives the uniformly controlled error in (20). The full same-rank boundary response has not been set to one outside this stated field ball.

## Cancellation of the free canonical cost

The Cauchy estimate on (17) has no quadratic free cost. Directly,

\[
\begin{aligned}
&r_N^{-E_N}\rho_N^{-N}
\prod_{k\ge0}(1+\rho_Nr_N^k)\\
&\quad=
\prod_{j=0}^{N-1}(1+e^{-\delta_N(j+1/2)})
\prod_{j=0}^{\infty}(1+e^{-\delta_N(j+1/2)})\\
&\quad\le
\exp\left[\frac{2}{1-e^{-\delta_N}}\right].
\end{aligned}
\tag{23}
\]

The exponential factors from the first \(N\) occupied levels cancel exactly with \(\rho_N^{-N}r_N^{-E_N}\). This estimate is uniform over activity and scalar phases.

Combining (20)–(23) before taking the Gaussian average gives, on the central ball,

\[
\begin{aligned}
&(x;x)_Nx^{-E_N}[\kappa^N]\mathcal Z_x\\
&\qquad=\det C+
O\left(
|\det C|\exp[C/\delta_N-c\delta_NN]
\right).
\end{aligned}
\tag{24}
\]

The factor \(|(x;x)_N|\) also costs only \(e^{O(1/\delta_N)}\), by the upper-product argument in (6). Since \(1/\delta_N=o(\delta_NN)\), this cost does not weaken the exponential decay needed in (2).

## Uniform Gaussian integration

The physical source has a uniform stable Gaussian margin. Put

\[
K_m=1-h_m
=\frac{(1-u^m)(1-v^m)}
{(1-p^m)(1-q^m)}.
\]

Each factor \(1-z\), \(|z|\le t^m\), has argument of magnitude at most \(\arcsin(t^m)\). Hence, for \(t\le1/4\),

\[
\operatorname{Re}K_m
\ge\left(\frac{1-t}{1+t}\right)^2
\cos(4\arcsin t)
\ge\frac{153}{800}>0.
\tag{25}
\]

Here \(\cos(4\arcsin(1/4))=17/32\). This argument includes the physical \(|q|=r_Nt\).

By (7) and (12),

\[
|\det C|
=\exp\left(\sum_m\operatorname{Re}h_m\,|Z_m|^2\right).
\tag{26}
\]

Equations (9) and (25) give both a uniform finite Gaussian integral and a uniform weighted tail:

\[
\mathbb E|\det C|\le C_t,\qquad
\mathbb E\!\left[
\mathbf1_{\{W>L\}}|\det C|
\right]\le C_t e^{-\eta_tL^2}.
\tag{27}
\]

For an elementary proof of the second estimate, use the geometric coefficient envelope for \(W=\sum_m w_m|Z_m|\), Cauchy–Schwarz in the form \(W^2\le(\sum_mw_m)(\sum_mw_m|Z_m|^2)\), and a sufficiently small positive exponential moment. The lower bound (25) controls each tilted Gaussian variance, and \(\sum_mw_m<\infty\) controls the infinite product.

Integrating (24) on the actual central ball is now justified. The full stable integral is

\[
\mathbb E\det C=\prod_{m\ge1}(1-h_m)^{-1}.
\tag{28}
\]

Its omitted central-ball tail is at most \(C_te^{-\eta_tL_N^2}\). Since \(L_N^2/(\delta_NN)\to\infty\), (24)–(28), with the original factor \(e^{-G}\), prove (2).

All estimates use full-mode envelopes independent of \(N\), so the finite-mode proofs pass to the physical source. The total \(\sum_m|h_m|\) and \(|G|\) are uniformly bounded. Together with (25), this also bounds the leading factor in (2) above and away from zero.

## Remaining large-field pressure

Define the exact complement

\[
I_N^{\mathrm{tail}}=I_N-I_N^{\mathrm{cen}}.
\tag{29}
\]

Equation (2) and (6) imply

\[
\sup_{\mathbb T^4}|I_N^{\mathrm{cen}}|
\le\exp[O_t(1/\delta_N)],
\qquad
\lim_NN^{-2}
\log\left(1+\sup_{\mathbb T^4}|I_N^{\mathrm{cen}}|\right)=0.
\tag{30}
\]

Thus the full torus pressure and the tail pressure have the same lower and upper limits, by the two triangle inequalities with the added-one convention. This is an evaluated deletion of an actual part of the original Gaussian integral on the stronger legal torus, not a replacement by a formal stable gas.

The unresolved region is \(W>L_N\), including \(W=\Theta(N)\). The estimate (21) cannot simply be extended there: its conjugation cost is \(e^{O(W/\delta_N)}\). Moving the free activity far enough to overcome this cost by the same norm estimate introduces an unaffordable canonical cost. A directional quadratic determinant estimate or another signed large-field argument is still required.

Consequently, (2) proves no new bound for the complete signed supremum below the allowances \(0.003056\), \(0.00782\), \(0.00971\), or \(0.027\) at \(t=2/9,3/13,7/30,1/4\). It does isolate the remaining pressure in the original large-field integral, while treating the entire central source and all four phases uniformly.
