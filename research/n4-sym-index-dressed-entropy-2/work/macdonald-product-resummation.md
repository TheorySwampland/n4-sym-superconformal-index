# Signed pressure near the maximal Macdonald activity

Date: 2026-10-28. Sixth analytic batch. Status: actual complete-index bound on a fixed four-phase tube, awaiting independent review. The full-transverse uniform pressure problem remains unresolved.

At $t=2/9$, the fixed tube $|\arg u+\arg v|_{\mathbb T}\le1/50$ has complete signed-index upper pressure below $21/10000$, with every other phase unrestricted. The bound is uniform over every sufficiently large integer rank and includes the phase family maximizing $|H_1|$. This is below the improved $191/62500$ pressure allowance of the explicit dressed-charge test.

The estimate controls an actual open part of the original four-phase integral. It does not bound the complementary transverse phases, and hence does not prove uniform confinement or a counterexample to the entropy proposition. No norm of the noncommuting Macdonald product is substituted for its completed trace.

## Input and physical tube

The [entry](../ENTRY.md), [current report](../output/report.md), [actual-nome reference](scalar-uniform-projection.md), and [scalar-phase target](scalar-phase-uniformity.md) were reread in full. All quantities below belong to the original SU index with

\[
q=xuv/p,\qquad
f_m=1-(1-x^m)K_m,
\qquad
K_m=\frac{(1-u^m)(1-v^m)}{(1-p^m)(1-q^m)}.
\tag{1}
\]

Put $n=N^2$ and allow

\[
r_N=e^{-\tau_N/n},\qquad
\tau_N\ge\tau_0>0,\qquad \tau_N=o(N).
\tag{2}
\]

This includes fixed positive $\tau$ and the slower approach $\tau_N=N/\log N$. Define the phase tube

\[
\begin{aligned}
x&=r_Ne^{i\theta},\\
u&=t e^{i\phi},\\
v&=t e^{-i\phi+i\eta},\\
p&=t e^{i\psi},
\end{aligned}
\qquad
|\eta|\le\delta,
\qquad\theta,\phi,\psi\in\mathbb T.
\tag{3}
\]

The dependent fugacity is

\[
q=r_Nt e^{i(\theta-\psi+\eta)}.
\]

The four displayed phase coordinates are independent. Their linear change from the original four angles has determinant of modulus one, so (3) is a genuine fixed-width four-phase tube covering the whole scalar circle. Its normalized phase volume is $\delta/\pi$ when $0<\delta<\pi$. Only the sum of the two electric flavor phases is restricted.

In the actual-$p$ Macdonald reference,

\[
H_1=\frac{u+v-uv-q}{1-q}.
\]

At fixed $r_N,t$, the triangle bound

\[
|H_1|\le\frac{2t+t^2+r_Nt}{1-r_Nt}
\tag{4}
\]

is attained in the central family of (3), at $\phi=\pi$, $\eta=0$, $\psi=\theta$, where $u=v=-t$, $q=r_Nt$, and $p=(t/r_N)x$. Its limit is $(3t+t^2)/(1-t)$, equal to $58/63$ when $t=2/9$. Thus the tube includes the maximal first residual-activity family.

## Complete central sign

At $\eta=0$, the balance relation becomes $q=x\overline p$. Let $z=x^m$, $P=p^m$, and

\[
B_m=|1-t^me^{im\phi}|^2.
\]

The complete mode energy is exactly

\[
f_m^0-1=-B_m\frac{1-z}{(1-P)(1-\overline Pz)}.
\tag{5}
\]

For $|P|<1$ and $|z|\le1$, direct expansion gives the positive-real identity

\[
\operatorname{Re}\frac{1-z}{(1-P)(1-\overline Pz)}
=\frac{(1-|P|^2)|1-z|^2+|1-P|^2(1-|z|^2)}
{2|1-P|^2|1-\overline Pz|^2}.
\tag{6}
\]

Since $B_m\ge(1-t^m)^2$, $|1-P|,|1-\overline Pz|\le1+t^m$, and $(1-s)/(1+s)$ decreases in $s$, equations (5)–(6) imply

\[
\boxed{
\operatorname{Re}(f_m^0-1)
\le-c(t)|1-x^m|^2,\qquad
c(t)=\frac{(1-t)^3}{2(1+t)^3}.}
\tag{7}
\]

Every mode is retained in (7), including moving scalar resonances. No rank congruence or Diophantine condition is needed. The first residual activity can approach $-58/63$ while the full original real mode energy remains nonpositive.

## Independent phase perturbation

Let $K_m^0$ denote the value at $\eta=0$ with the same $\theta,\phi,\psi$. On (3), $u^m,p^m$ are unchanged, while each of $v^m,q^m$ changes by at most $mt^m\delta$. Consequently

\[
|K_m-K_m^0|\le L(t)mt^m\delta,
\]
\[
L(t)=\frac{1+t}{(1-t)^2}
+\frac{(1+t)^3}{(1-t)^4}.
\tag{8}
\]

For the first term, perturb the one changing numerator factor. For the second, perturb the one changing denominator factor, using the bound $mt^m\delta(1+t^m)$ and the lower bound $(1-t^m)^2$ for either denominator. This proves (8) uniformly over the whole tube.

Combining (7) and (8), with $s=|1-x^m|$, gives

\[
\operatorname{Re}(f_m-1)
\le-c(t)s^2+L(t)mt^m\delta\,s.
\]

Completing the square and summing the complete mode series proves

\[
\boxed{
\sum_{m\ge1}\frac{[\operatorname{Re}(f_m-1)]_+}{m}
\le A(t)\delta^2,
\qquad
A(t)=\frac{L(t)^2t^2}{4c(t)(1-t^2)^2}.}
\tag{9}
\]

The scalar phase remains arbitrary. This is a quadratic bound in the independent transverse deviations, including the phase of the actual angular nome.

## Original Haar integral and SU factor

For clarity, the passage to the complete index is recorded explicitly. Weyl integration and

\[
|1-z|^2\le r^{-1}|1-rz|^2\qquad(|z|=1)
\]

give, for $r=r_N$,

\[
\begin{aligned}
\log|I_N|
\le{}&n\sum_{m\ge1}\frac{[\operatorname{Re}f_m-r_N^m]_+}{m}
-\frac{N(N-1)}2\log r_N\\
&-N\log(1-r_N)-\operatorname{Re}\sum_{m\ge1}\frac{f_m}{m}
-\log N!.
\end{aligned}
\tag{10}
\]

The last sum is the original SU subtraction. The equivalence with the normalized U Haar integral uses central-phase invariance; no U singlet has been added to the observable.

Write $f_m=x^m+g_m$ and use the complete bound

\[
|g_m|\le D(t)t^m,\qquad D(t)=\frac{12}{(1-t)^2}.
\]

Since $\operatorname{Re}x^m\le r_N^m$,

\[
[\operatorname{Re}f_m-r_N^m]_+
\le[\operatorname{Re}(f_m-1)]_+
+\min\{1-r_N^m,D(t)t^m\}.
\tag{11}
\]

Take $M_N=\lceil\log n/|\log t|\rceil$. Retaining all modes while splitting this error estimate gives

\[
n\sum_m\frac{\min\{1-r_N^m,D(t)t^m\}}m
\le\tau_NM_N+\frac{D(t)}{1-t}.
\tag{12}
\]

Also $|\sum_m f_m/m|\le-\log(1-r_N)-D(t)\log(1-t)$. The remaining terms of (10) are therefore $o(n)$ under (2), uniformly over all four phases in (3). Equations (9)–(12) establish the actual signed-integral bound

\[
\boxed{
\limsup_N\frac1n\log\left(1+
\sup_{\text{tube }(3)}|I_N|\right)
\le A(t)\delta^2.}
\tag{13}
\]

The inequality is an upper bound on the completed signed integral. It uses neither the separate Macdonald spectra nor an unproved trace-norm estimate. At $\delta=0$, (13) gives zero added-one pressure on the entire central family through all ranks.

## Explicit radius and charge consequence

Set

\[
t=\frac29,\qquad\delta=\frac1{50}.
\]

The constants are

\[
c(2/9)=\frac{343}{2662},\qquad
L(2/9)=\frac{16830}{2401},\qquad
A(2/9)=\frac{504749539800}{96889010407}<\frac{21}{4}.
\]

Thus

\[
\boxed{
\limsup_N\frac1n\log\left(1+
\sup_{\text{tube}}|I_N|\right)
<\frac{21}{10000}
<\frac{191}{62500}.}
\tag{14}
\]

Both strict comparisons are rational inequalities. They were checked by exact fraction arithmetic, with no rank sampling or numerical optimization.

For an actual coefficient contribution, restrict the original four-phase Cauchy integral to this tube and call its array $d_N^{\rm tube}$. Put $\beta=\log(9/2)$ and $H(\alpha)=\alpha_2+\alpha_3+\alpha_4$. The Cauchy weight is

\[
r_N^{-a_1}t^{-H(a)}
=\exp\{\tau_Na_1/n+\beta H(a)\}.
\]

On a fixed intensive window the first term is $o(n)$ under (2). Consequently

\[
\lim_{\epsilon\downarrow0}\limsup_N\frac1n
\log\left(1+\sum_{a\in W_{N,\epsilon}(\alpha)}
|d_N^{\rm tube}(a)|\right)
\le\beta H(\alpha)+\frac{21}{10000}.
\tag{15}
\]

The [improved explicit target](scalar-pressure-tolerance.md) is

\[
\alpha_\dagger=\left(1,\frac{1035}{21296},\frac{1035}{21296},0\right),
\qquad S_\dagger=\frac{\pi\sqrt{2115}}{968},
\]
\[
S_\dagger-\frac{1035}{10648}\log\frac92
>\frac{191}{62500}.
\]

Therefore (15) has a strict gap of at least

\[
\frac{191}{62500}-\frac{21}{10000}
=\frac{239}{250000}
\]

below $S_\dagger$. The equality test at this point is unchanged if this actual tube contribution is subtracted and its complete transverse complement is retained, in the usual clipped-rate sense. No lower bound on the original coefficients is assumed.

For the complete four-charge Gaussian norm, the same Cauchy estimate and completion of the square add $3\beta^2/(4\kappa)$ to the right side of (15). Since $\beta<151/100$, every $\kappa\ge2048$ keeps that additional cost below $239/250000$. Thus the complete localized tube error is also strictly below $S_\dagger$ at these strengths, including its entire charge tail.

A narrower preliminary family fixed $p=(t/r_N)x$ and allowed two independent phase deviations from $v=\overline u$. Its quadratic constant at $t=2/9$ was below $27$. The identity (6) removes the angular-phase restriction completely, and the tube (3) supersedes that smaller region.

## What remains

The complement of (3) has fixed positive transverse measure. On those transverse phases no full scalar good-set estimate is supplied here. In particular, (14) does not satisfy the full-transverse hypothesis of the scalar phase-completion theorem, and it cannot be promoted to a bound on the complete Macdonald product trace.

The exact center identifies a useful distinction: the residual activity can be maximal because it is large and negative, while the complete original mode energy is still stable. The quadratic estimate extends that observation to an open set and to the actual coefficient integral. It does not show that the other activities are harmless, even though their moduli are strictly less than $58/63$ away from this family.

No parity or divisibility restriction on rank was used, and the conclusion survives the broader regulator (2). These facts do not yet produce an infinite-rank subsequence with a uniform bound on the complementary phases. The uniform small-pressure theorem, its sufficient subsequence variant, and the original entropy proposition remain open.
