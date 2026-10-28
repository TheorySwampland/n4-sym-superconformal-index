# Finite-density barrier for the diffuse remainder

Date: 2026-10-28. Status: analytic consequence of the full physical index and one pinned certified witness; no new finite-density coefficient lower bound. The universal dressed entropy proposition remains unresolved. The derivation awaits independent review.

The inherited ordinary-core and scalar-onset proofs control the complete diffuse remainder by its absolute integral. That step cannot be continued unchanged to the finite benchmark. On an explicit interval of the physical onset family beginning at $s=2$, the actual diffuse region has total-variation rate more than $1/5$ above the formal Cardy action. The statement holds directly at the original scalar regulator $e^{-\tau/N^2}$ through all integer ranks, with every source mode and the SU subtraction retained.

The witness energy at $s=2$ is inherited from the pinned old unit. The new point is its placement inside the exact diffuse complement, a full-source proof at the rank-dependent scalar regulator, and an explicit interval along the onset family. This is an obstruction to an absolute remainder estimate, not a lower bound for the signed diffuse integral or an entropy counterexample.

## Physical onset family

For $s>1$, put

\[
D_s=(s+1)(3s-1),\qquad
\beta_s=\frac{\pi}{\sqrt{D_s}},\qquad
B_s=\frac{s^3-s}{2}.
\tag{1}
\]

The exact formal onset fugacities from the pinned plateau calculation are

\[
\begin{aligned}
x_s&=\exp\left[-\frac{2\pi i(s-1)}{3s-1}\right],\\
u_s=v_s&=e^{-\beta_s}
\exp\left[-\frac{\pi i(2s-1)}{3s-1}\right],\\
p_s=q_s&=e^{-\beta_s}
\exp\left[\frac{\pi i}{3s-1}\right].
\end{aligned}
\tag{2}
\]

They obey $x_su_sv_s=p_sq_s$. At $s=2$, the onset is $(4,3,3,0)$ and the scalar-dressed benchmark is $(5,3,3,0)$.

The formal canonical action and the fixed gravitational plateau entropy are

\[
P_s=\frac{\pi(s-1)^2(s+1)}{2\sqrt{D_s}},\qquad
S_s=\frac{\pi(s-1)\sqrt{D_s}}2
=P_s+2\beta_sB_s.
\tag{3}
\]

These are formal and geometric quantities, respectively; (3) does not evaluate the exact index.

Fix any $\tau>0$, write $n=N^2$, and use the legal physical regulator

\[
x_{s,N}=x_s e^{-\tau/n},\qquad
u_{s,N}=u_s,\quad v_{s,N}=v_s,\quad
p_{s,N}=p_s,\qquad
q_{s,N}=p_s e^{-\tau/n}.
\tag{4}
\]

The balance relation remains exact. Define the complete modes by

\[
f_{m,N}
=1-\frac{(1-x_{s,N}^m)(1-u_s^m)(1-v_s^m)}
{(1-p_s^m)(1-q_{s,N}^m)}.
\tag{5}
\]

No mode in this source is truncated.

## Exact diffuse region

Use normalized angular coordinates $u\in\mathbb R/\mathbb Z$ for gauge eigenvalues. Define the rotation-invariant event

\[
\mathcal D_N=
\left\{
\text{every circular arc of length }1/12
\text{ contains fewer than }N/2\text{ eigenvalues}
\right\}.
\tag{6}
\]

The old exact clump decomposition uses arcs of length $2\delta_2<1/12$ and admits a good arc only if it contains at least $N-s_*$ particles, with $s_*/N\le1/64$. Therefore

\[
\mathcal D_N\subset
\mathbb T^N\setminus U_{s_*},
\tag{7}
\]

where the right side is its actual diffuse complement. The conditional-mean condition in the old cover is immaterial for this inclusion: the necessary occupancy already fails.

Let

\[
T_{N,s}^{\mathrm{diff}}=
\int_{SU(N)}\mathbf1_{\mathbb T^N\setminus U_{s_*}}(U)
\left|
\exp\left[
\sum_{m\ge1}\frac{f_{m,N}}m
\bigl(|\operatorname{Tr}U^m|^2-1\bigr)
\right]\right|\,dU,
\tag{8}
\]

and define $T_{N,s}^{\mathcal D}$ by replacing the event with $\mathcal D_N$. Only the latter event needs to be rotation invariant. The proof below gives a lower bound on $T_{N,s}^{\mathcal D}$; (7) then transfers it to (8).

## Full-source Jensen lower bound

Let $d\theta/(2\pi)$ be normalized angular measure and define

\[
h_*(\theta)=\frac25(1+\cos\theta)^3,\qquad
h_\eta(\theta)=(1-\eta)h_*(\theta)+\eta,
\quad 0<\eta<1.
\tag{9}
\]

Both are probability densities. Their relevant Fourier coefficients are

\[
\mu_{*,1}=\frac34,\qquad
\mu_{*,2}=\frac3{10},\qquad
\mu_{*,3}=\frac1{20},\qquad
\mu_{*,m}=0\quad(m\ge4),
\tag{10}
\]

and $\mu_{\eta,m}=(1-\eta)\mu_{*,m}$ for $m\ne0$. Also

\[
\eta\le h_\eta\le16/5.
\]

Let $\mathbb P_\eta$ be the product measure of $N$ independent angles with density $h_\eta$. Every arc of length $1/12$ is contained in one of 24 fixed grid arcs of length $1/8$. Each larger arc has $\mathbb P_\eta$ one-particle mass at most $(16/5)(1/8)=2/5$. For its occupation count $K$,

\[
\Pr(K\ge N/2)
\le
\frac{\mathbb E(3/2)^K}{(3/2)^{N/2}}
\le
\left(\frac{6/5}{\sqrt{3/2}}\right)^N
=\left(\frac{24}{25}\right)^{N/2}.
\]

A union bound yields the explicit estimate

\[
\boxed{
\mathbb P_\eta(\mathcal D_N^c)
\le24\left(\frac{24}{25}\right)^{N/2}.
}
\tag{11}
\]

The definition (6) and the full integrand are invariant under common rotation of all eigenvalues. The normalized U(N) and SU(N) integrals of their product are therefore equal. In the U(N) Weyl integral write

\[
V_N=
\sum_{i<j}\log|e^{i\theta_i}-e^{i\theta_j}|^2
+
\sum_{m\ge1}\frac{\operatorname{Re}f_{m,N}}m
\bigl(|\operatorname{Tr}U^m|^2-1\bigr).
\tag{12}
\]

With $p_N=\mathbb P_\eta(\mathcal D_N)$, Jensen's inequality on the conditioned product measure gives

\[
\log T_{N,s}^{\mathcal D}
\ge
-\log N!+\log p_N+
\mathbb E_\eta\left[
V_N-\sum_{i=1}^N\log h_\eta(\theta_i)
\ \middle|\ \mathcal D_N
\right].
\tag{13}
\]

This is a positive lower estimate for the total variation in (8). It never identifies that quantity with a signed index contribution.

The conditioning changes the right side by $o(n)$. To justify that assertion while retaining the entire rank-dependent source, split

\[
f_{m,N}=x_{s,N}^m+g_{m,N}.
\]

On every compact $s$-interval considered below, the transverse radii are at most $1/2$. Directly from the full physical formula,

\[
|g_{m,N}|\le48\,2^{-m},\qquad
\sum_{m\ge1}\frac{|f_{m,N}|}{m}
\le-\log(1-e^{-\tau/n})+48\log2=O_\tau(\log n).
\tag{14}
\]

Thus the second term of $V_N$ is $O_\tau(n\log n)$ in supremum norm. The logarithm of a circular distance has a finite second moment against any product density bounded by $16/5$. Minkowski's inequality over the $N(N-1)/2$ pairs gives an $O(n)$ $L^2(\mathbb P_\eta)$ bound for the first term of $V_N$. Finally $\sum_i\log h_\eta(\theta_i)=O_\eta(N)$ in supremum norm.

By Cauchy–Schwarz and (11), conditioning changes the expectation of this full expression by at most

\[
O_{\eta,\tau}(n\log n)
\sqrt{\mathbb P_\eta(\mathcal D_N^c)}
=o(1).
\tag{15}
\]

The remaining $-\log N!$ and density-entropy terms in (13) are $O_\eta(N\log N)=o(n)$.

The unconditioned expectation is explicit. Put

\[
A_{N,s}=\sum_{m\ge1}\frac{\operatorname{Re}f_{m,N}}m.
\]

Since $x_s$ stays separated from one,

\[
A_{N,s}
=-\log|1-x_{s,N}|+
\operatorname{Re}\sum_{m\ge1}\frac{g_{m,N}}m
=O(1).
\tag{16}
\]

The expected source uses
$\mathbb E_\eta|\operatorname{Tr}U^m|^2=N+N(N-1)|\mu_{\eta,m}|^2$.
The expected logarithmic Vandermonde energy is
$-N(N-1)\sum_{m\ge1}|\mu_{\eta,m}|^2/m$.
Consequently,

\[
\mathbb E_\eta V_N
=N(N-1)(1-\eta)^2E_{N,s}+(N-1)A_{N,s},
\tag{17}
\]

where

\[
E_{N,s}
=
\frac9{16}\operatorname{Re}(f_{1,N}-1)
+\frac9{200}\operatorname{Re}(f_{2,N}-1)
+\frac1{1200}\operatorname{Re}(f_{3,N}-1).
\tag{18}
\]

Equation (17) is an expectation of the complete source: the higher modes contribute their diagonal term to $A_{N,s}$ and vanish only in the off-diagonal expectation because the chosen density has exactly zero corresponding Fourier coefficients. They have not been omitted from the integral or from the conditioning estimate.

Let $E_s=\lim_NE_{N,s}$, obtained by setting the scalar regulator to one in the three displayed modes. Equations (13)–(18), followed by $\eta\downarrow0$, prove

\[
\boxed{
\liminf_{N\to\infty}\frac1{N^2}
\log T_{N,s}^{\mathrm{diff}}
\ge
\liminf_{N\to\infty}\frac1{N^2}
\log T_{N,s}^{\mathcal D}
\ge E_s.
}
\tag{19}
\]

The estimate holds through all integer ranks at each fixed $\tau>0$. It does not first fix a scalar regulator and then send that regulator to zero after the rank limit.

## Explicit finite-density gap

At $s=2$, the complete physical expression (18) is the pinned old fifth-root witness. Its certified enclosure gives

\[
E_2-P_2>0.20983707091306>\frac{209}{1000}.
\tag{20}
\]

Only this enclosure is imported; its certificate is not rerun here.

The gap persists on an explicit interval. On $2\le s\le21/10$, one has

\[
e^{-\beta_s}<1/2,\qquad
|\beta_s'|<2/3,
\]
\[
|\theta_x'|<16/25,\qquad
|\theta_u'|=|\theta_v'|<4/25,\qquad
|\theta_p'|<12/25,
\tag{21}
\]

where the angles are those in (2). For the first inequality, $D_s<17$, $\pi>3$, and $\log2<7/10$ imply $\beta_s>\log2$. The latter logarithm bound follows already from the first four terms of the exponential series.

Write $e_m(s)=\operatorname{Re}(f_m(s)-1)$ at the scalar boundary and $R=2^{-m}$. Differentiating its exact rational expression, using (21), gives

\[
|e_m'(s)|
\le m\left[
\frac{16}{25}\frac{(1+R)^2}{(1-R)^2}
+4R\frac{1+R}{(1-R)^2}
+\frac{24}{5}R\frac{(1+R)^2}{(1-R)^3}
\right].
\tag{22}
\]

In particular,

\[
|e_1'|<61,\qquad |e_2'|<17,\qquad |e_3'|<9,
\qquad |E_s'|<36.
\tag{23}
\]

For example, the bracket in (22) at $m=2$ is $76/9$, so the derivative bound is $152/9<17$. At $m=3$ its bracket is less than three.

Writing $U_s=(s-1)^2(s+1)$ in (3), the elementary bounds $U_s<4$, $U_s'<9$, $D_s'<15$, $\sqrt{D_s}>3$, and $\pi<4$ give

\[
|P_s'|<8.
\tag{24}
\]

Thus $|(E_s-P_s)'|<44$ on this interval. Combining with (20) yields the completely specified result

\[
\boxed{
E_s-P_s>
\frac{209}{1000}-\frac{44}{5000}
=\frac{1001}{5000}>\frac15,
\qquad
2\le s\le2+\frac1{5000}.
}
\tag{25}
\]

Together, (19) and (25) are the claimed barrier on an actual finite interval of the onset family.

## Consequence for analytic continuation

The inherited whole-index estimate adds the central compact contribution, the sparse contribution, and the exact diffuse contribution. Its diffuse estimate is obtained by taking the absolute value of the original gauge integrand on the actual diffuse set. If that estimate were continued unchanged to (25), it would have to upper-bound a quantity whose rate is greater than $P_s+1/5$. It therefore cannot supply an exponentially small remainder relative to $e^{N^2P_s}$, or even a remainder of that same exponential rate.

This does not imply that the signed diffuse contribution is large. If a continuation proves that both the complete index and the combined central-plus-sparse contribution have upper rate at most $P_s$, then their difference, the signed diffuse contribution $I_{N,s}^{\mathrm{diff}}$, has the same upper bound. In that case (19)–(25) force

\[
\limsup_{N\to\infty}
\frac1{N^2}
\log\frac{|I_{N,s}^{\mathrm{diff}}|}
{T_{N,s}^{\mathrm{diff}}}
\le-\frac15.
\tag{26}
\]

A zero numerator is allowed. Equation (26) is a conditional requirement on the needed cancellation, not an established asymptotic of the signed diffuse integral.

The obstruction also respects the original four-charge extraction. The finite-mode expression defining $E_s$ is continuous in all four independent physical phases. On the compact $s$-interval in (25), a sufficiently small fixed four-dimensional phase cube therefore has the uniform lower gap $E-P_s>19/100$. The estimates (11)–(19) are uniform on that cube: the transverse radii remain strict and the scalar phase remains separated from one.

For a plateau charge

\[
\alpha=(s^3/2+a,B_s,B_s,0),\qquad a\ge0,
\]

the logarithmic Cauchy radii in (4) are $(\tau/n,\beta_s,\beta_s,\beta_s)$. Their cost per $n$ tends to $2\beta_sB_s$. Integrating the positive diffuse total variation over that fixed phase cube consequently makes the corresponding absolute coefficient estimator exceed

\[
P_s+2\beta_sB_s+\frac{19}{100}
=S_s+\frac{19}{100}.
\tag{27}
\]

The scalar regulator contributes only $O(1)$ to the unnormalized logarithmic Cauchy cost at these quadratic charges. A fixed charge window adds an $O(\epsilon)$ cost, which vanishes in the prescribed shrinking-window limit. This statement concerns an upper-bounding absolute estimator; it is not a lower bound for any signed coefficient or coefficient-window norm.

## Companion obstruction and remaining target

The companion [source-amplitude note](finite-density-amplitude.md) gives two exact-source zero obstructions. Its auxiliary-strength theorem rules out a uniform zero-free marker neighborhood over a real physical family. Its more direct onset theorem uses full root descent and the inherited positive inward amplitude to force genuine zeros of the meromorphically continued index within $O(N^{-2})$ of a fixed high-density onset root, at every sufficiently large rank in two specified congruence classes. Distinct scalar divisor roots are farther away, so these zeros are not artifacts of scalar clearing. They may lie outside the original convergence chamber. At $s=2$, the zero theorem remains conditional on the same missing amplitude lower bound.

No complete finite-density expansion, target-size localized norm, or zero-free normalized full-index amplitude near the nonreal benchmark has been obtained. The concrete remaining obligation is sharper than a central amplitude estimate: one must retain the signed diffuse contribution and prove cancellation on the scale in (26), or replace the original contour by a controlled contour whose complete remainder avoids this barrier.

## Source

The unit [entry](../ENTRY.md) was reread in full for this batch, together with the current [report](../output/report.md). The physical family and action are inherited from the old plateau-potential and plateau-approach notes at the pinned commit fa83ee2. The actual clump region is the one in [clump-decomposition.md](../../n4-sym-index-dressed-entropy/work/clump-decomposition.md), read at that same commit. The imported numerical enclosure (20) is the certified three-mode expression in [root-entropy.md](../../n4-sym-index-dressed-entropy/work/root-entropy.md), again pinned to fa83ee2. The compact source and complete remainder hypotheses were read in the old source-amplitude and scalar-onset notes; none is assumed to extend beyond its stated temperature range.

Equations (6)–(19) and (21)–(27) are analytic deductions here. No new numerical entropy calculation, source truncation, old-certificate rerun, independent review, report modification, or commit is part of this note.
