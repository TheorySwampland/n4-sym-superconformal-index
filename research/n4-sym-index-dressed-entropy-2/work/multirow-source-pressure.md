# Joint multirow and physical-source remainder

Date: 2026-10-28. Seventh analytic batch. Status: evaluated complete-source exclusion with controlled overlap, awaiting independent review. The remaining full signed pressure is unresolved.

At transverse radius $t=1/4$, one exact signed current can be restricted simultaneously to

\[
\ell(\lambda)>\lfloor N/14\rfloor,
\qquad
|\arg u+\arg v|_{\mathbb T}>1/25.
\]

The removed current has full-phase pressure below $5/196$. Its original four-charge coefficient contribution lies strictly below the gravitational entropy at $(1,544/3375,544/3375,0)$, with a gap greater than $73/49000$. The complete Gaussian error also stays below gravity for $\kappa\ge1024$.

This is a complete source and row-density estimate. Every symmetric degree, physical Adams mode, derivative order, and SU factor is retained. The phase restriction is imposed only after a pointwise bound for the selected row contribution has been established, so the overlap is controlled on the same original torus.

## Input and common torus

The [unit entry](../ENTRY.md) and [sixth continuation](../output/sixth-continuation.md) were reread in full. This note combines the exact row-source estimate in [multirow-determinant-pressure.md](multirow-determinant-pressure.md) with the all-mode physical sign estimate in [macdonald-product-resummation.md](macdonald-product-resummation.md). The underlying four-charge SU observable is unchanged.

Write

\[
n=N^2,\qquad q=xuv/p,\qquad
x=r_Ne^{i\theta_x},\qquad
|u|=|v|=|p|=t=\frac14,
\]
\[
r_N=e^{-\tau_N/n},\qquad
\tau_N\ge\tau_0>0,\qquad \tau_N=o(N).
\tag{1}
\]

All four original phases are independent. This includes fixed scalar regulator strength and the stronger regulators already transferred by [giant-small-source-pressure.md](giant-small-source-pressure.md).

For the actual-$p$ Macdonald reference, retain

\[
A_m=\frac{1-x^m}{1-p^m},\qquad
H_m=\frac{u^m+v^m-(uv)^m-q^m}{1-q^m},
\qquad G=\sum_{m\ge1}\frac{A_mH_m}{m}.
\]

Its exact completed trace is

\[
I_N=\frac{R_N(p,x)e^{-G}}{D_N(x)}
\sum_{\ell(\lambda)\le N}d_{N,\lambda}(p,x)a_\lambda,
\qquad
a_\lambda=[P_\lambda]T_HP_\lambda,
\tag{2}
\]

with $D_N=\prod_{j=2}^N(1-x^j)$ and the reference factor $R_N$ from [scalar-uniform-projection.md](scalar-uniform-projection.md).

The companion row proof establishes absolute convergence after the complete physical pairing for every finite rank. Thus its low-row part

\[
I_N^{\le L}
=\frac{R_Ne^{-G}}{D_N}
\sum_{\ell(\lambda)\le L}d_{N,\lambda}a_\lambda
\tag{3}
\]

is an actual function on the torus, and $I_N-I_N^{\le L}$ is its exact completed multirow complement. Equation (3) is not a truncation in source degree or insertion order.

## Complete row-density estimate

The companion proof performs the scalar hook cancellation before taking moduli and bounds the fully paired physical virtual alphabet by a positive Schur source. Its complete $L$-row Cauchy kernel is

\[
\prod_{i,j=1}^{L}\mathcal F_t(z_iw_j),
\]
\[
\mathcal F_t(z)=
\exp\!\left[
2\sum_{\substack{m\ge1\\m\ {\rm odd}}}
\frac{z^m(3t^m+4t^{2m}+t^{3m})}
{m(1-t^m)^3}
\right].
\tag{4}
\]

This kernel has nonnegative coefficients and converges at $z_i=w_j=1$. Pad every selected partition with zeros to length $L$. Its diagonal coefficient $[z^\lambda w^\lambda]$ is one distinct coefficient of this same kernel. Summing those coefficients over all shapes and all degrees is therefore bounded directly by the kernel at one:

\[
\sum_{\ell(\lambda)\le L}
\bigl|\text{complete paired source for }\lambda\bigr|
\le \mathcal F_t(1)^{L^2}.
\tag{5}
\]

No degree cutoff or auxiliary thermal radius is needed in (5). The remaining hook and rank factors have the uniform bound $\mathfrak A_t^N N!$ proved in the companion, independently of $|\lambda|$. Restoring the exact factors in (2) then yields

\[
\boxed{
\log\!\left(1+\sup_{\mathbb T^4}|I_N^{\le L}|\right)
\le C_tL^2+o(n),
\qquad C_t=\log\mathcal F_t(1).}
\tag{6}
\]

The $o(n)$ term is uniform for $L\le N$ under (1). The bound also applies to any selection of the complete shapes in this row range. This uses the actual complex Macdonald length, not the Hall–Littlewood Newton-rank cutoff.

At $t=1/4$, the $m=1$ term in $C_t$ is $130/27$. For the remaining odd modes, $s=t^m\le1/64$ and

\[
\frac{3+4s+s^2}{(1-s)^3}<\frac{13}{4}.
\]

Consequently

\[
C_{1/4}
<\frac{130}{27}
+\frac{13}{6}\frac{(1/4)^3}{1-(1/4)^2}
=\frac{5239}{1080}<5.
\tag{7}
\]

With $L_N=\lfloor N/14\rfloor$, this evaluates the full selected row pressure:

\[
\boxed{
\limsup_N\frac1n
\log\!\left(1+\sup_{\mathbb T^4}|I_N^{\le L_N}|\right)
<\frac5{196}.}
\tag{8}
\]

The estimate holds on the entire four-phase torus and includes unbounded symmetric degree. Restricting it to a phase subset therefore needs no new cancellation assumption.

## Complete physical-source tube at the same radius

Parametrize a four-phase tube by

\[
x=r_Ne^{i\theta},\qquad
u=t e^{i\phi},\qquad
v=t e^{-i\phi+i\eta},\qquad
p=t e^{i\psi},
\]
\[
|\eta|\le\delta,\qquad
\theta,\phi,\psi\in\mathbb T.
\tag{9}
\]

Then $q=r_Nt e^{i(\theta-\psi+\eta)}$. At $\eta=0$, $q=x\overline p$ and the original mode satisfies

\[
f_m^0-1
=-|1-t^me^{im\phi}|^2
\frac{1-x^m}{(1-p^m)(1-\overline{p}^{\,m}x^m)}.
\]

The positive-real identity

\[
\operatorname{Re}
\frac{1-z}{(1-P)(1-\overline Pz)}
=
\frac{(1-|P|^2)|1-z|^2+|1-P|^2(1-|z|^2)}
{2|1-P|^2|1-\overline Pz|^2}
\tag{10}
\]

gives a negative quadratic bound for every original mode. Perturbing the one relative flavor phase $\eta$ and its balanced $q$ phase, then completing the square, proves the full-mode estimate from [the source-tube proof](macdonald-product-resummation.md):

\[
\sum_{m\ge1}\frac{[\operatorname{Re}(f_m-1)]_+}{m}
\le A(t)\delta^2,
\]
\[
c(t)=\frac{(1-t)^3}{2(1+t)^3},\qquad
L(t)=\frac{1+t}{(1-t)^2}
+\frac{(1+t)^3}{(1-t)^4},\qquad
A(t)=\frac{L(t)^2t^2}{4c(t)(1-t^2)^2}.
\tag{11}
\]

Weyl integration with the regulated scalar Vandermonde keeps the full SU subtraction and adds only $o(n)$ under (1). Hence (11) bounds the actual completed signed index, not just one saddle or a formal source trace.

At the present radius,

\[
c(1/4)=\frac{27}{250},\qquad
L(1/4)=\frac{680}{81},\qquad
A(1/4)=\frac{18496000}{1594323}<12.
\tag{12}
\]

Choose $\delta=1/25$ and let

\[
\mathcal U=\{|\arg u+\arg v|_{\mathbb T}\le1/25\}.
\]

The resulting complete-index pressure is

\[
\boxed{
\limsup_N\frac1n
\log\!\left(1+\sup_{\mathcal U}|I_N|\right)
<\frac{12}{625}<\frac5{196}.}
\tag{13}
\]

Every other phase is unrestricted. The tube's normalized phase volume is $1/(25\pi)$, independent of rank.

## Exact overlap and retained current

On the same original torus define the discarded and retained currents

\[
\mathcal E_N
=\mathbf1_{\mathcal U}I_N
+\mathbf1_{\mathcal U^c}I_N^{\le L_N},
\qquad
\mathcal R_N
=\mathbf1_{\mathcal U^c}
\bigl(I_N-I_N^{\le L_N}\bigr).
\tag{14}
\]

Their sum is exactly $I_N$ pointwise. The complete low-row contribution inside $\mathcal U$ is already included in the first term of $\mathcal E_N$ and is not subtracted a second time. Equations (8) and (13) give the evaluated joint error

\[
\boxed{
\limsup_N\frac1n
\log\!\left(1+\sup_{\mathbb T^4}|\mathcal E_N|\right)
<\frac5{196}.}
\tag{15}
\]

The retained current is explicitly

\[
\boxed{
\mathcal R_N
=\mathbf1_{\{|\arg u+\arg v|_{\mathbb T}>1/25\}}
\frac{R_Ne^{-G}}{D_N}
\sum_{\substack{\ell(\lambda)\le N\\\ell(\lambda)>L_N}}
d_{N,\lambda}a_\lambda.}
\tag{16}
\]

Every symmetric degree and every source order of these remaining rows is still present. The phase indicator does not define a separate physical index; it defines an exact piece of the original Cauchy current.

## Original four-charge comparison

The fixed target from [scalar-pressure-tolerance.md](scalar-pressure-tolerance.md) is

\[
\alpha_\star=
\left(1,\frac{544}{3375},\frac{544}{3375},0\right),
\qquad
S_\star=\widehat s_{\rm dress}(\alpha_\star)
=\frac{8\pi\sqrt2}{75}.
\]

It lies strictly inside the scalar-dressed domain and has the certified gap

\[
S_\star-\frac{1088}{3375}\log4>\frac{27}{1000}.
\tag{17}
\]

Let $e_N(a)$ and $c_N^{\rm rem}(a)$ denote the original four-variable Cauchy integrals of $\mathcal E_N$ and $\mathcal R_N$. Then $c_N(a)=e_N(a)+c_N^{\rm rem}(a)$ exactly. The inverse monomial weight is

\[
r_N^{-a_1}t^{-(a_2+a_3+a_4)}
=\exp\{\tau_Na_1/n+\log4\,(a_2+a_3+a_4)\}.
\]

The scalar weight is subquadratic on every fixed intensive window. The polynomial window cardinality and (15) consequently give

\[
\boxed{
s_+^{\rm err}(\alpha_\star)
\le \frac{1088}{3375}\log4+\frac5{196}
<S_\star-\frac{73}{49000}.}
\tag{18}
\]

The last margin is the exact rational difference
$27/1000-5/196=73/49000$.

For the full four-charge Gaussian norm, completion of the square adds only $3\log^2(4)/(4\kappa)$ to the right side of (18). The elementary bound $\log4<7/5$ gives

\[
\frac{3\log^2 4}{4\kappa}
<\frac{147}{102400}
<\frac{73}{49000},
\qquad\kappa\ge1024.
\tag{19}
\]

Thus the entire localized error, including every charge tail, remains below $S_\star$ at these strengths.

If $s_\pm^{\rm rem}$ are the two original local rates for $c_N^{\rm rem}(a)$ and
$E_\star=(1088/3375)\log4+5/196$, the added-one triangle inequality gives

\[
\max\{E_\star,s_\pm(\alpha_\star)\}
=\max\{E_\star,s_\pm^{\rm rem}(\alpha_\star)\}.
\tag{20}
\]

Therefore the proposed equality at this fixed charge is equivalent to the same equality for the one common remainder (16). The argument retains all integer ranks and the specified rank-before-window limit. It does not assume a positive lower rate for the original coefficients.

## Remaining source problem

The new statement is an evaluated joint exclusion, not a complete pressure evaluation. The remaining rows have positive density in rank, and their physical source is still fully signed. Neither the spectral bound on $T_H$ nor the row kernel upper bound at $L=N$ places (16) below the gravitational allowance.

At $t=1/4$ an individual residual activity can exceed one; the row estimate nevertheless completes all source degrees through its convergent physical Cauchy kernel. This is why the result is stronger than an activity bound or a fixed-row formal expansion. It does not justify replacing the surviving trace by the positive comparison kernel.

No full-transverse small-pressure bound, no such bound on an infinite rank subsequence, and no signed obstruction were obtained for (16). The universal entropy proposition remains unresolved. Only exact rational constant checks were performed; no finite-rank sampling, numerical optimization, report edit, or commit was made.
