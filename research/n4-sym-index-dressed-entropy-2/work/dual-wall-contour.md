# Complete wall current on a normal-source disk

Date: 2026-10-28. Eleventh analytic batch. Status: exact signed wall-current growth and complete disk-maximum asymptotic at the two small transverse radii. The original unstable quarter-root pressure remains unresolved.

At $t=1/4$ and $2/9$, a natural homogeneous source disk for the whole width-minus-row current has exactly evaluated growth of order $N^2/\delta_N$. This concerns the completed signed current, including the square, both tails, and the determinant return. It is not a positive-norm estimate or a bound on one selected contact.

The physical marker endpoint has zero quadratic pressure on the reference family used here. At the opposite, auxiliary marker point, the entire ordinary-dual trace is positive and dominates the width trace. The wall current is asymptotic to its negative with exponential relative accuracy. Consequently a full-disk subquadratic continuation cannot control the wall current uniformly on the $q=rp$ phase family, even at the requested small radii. The result does not exclude a thinner source domain or a continuation tailored to the unstable quarter-root point.

The [unit entry](../ENTRY.md) and [tenth continuation](../output/tenth-continuation.md) were reread in full. The complete insertions, physical involution, source compression, and normalization are those of [baxter-return-contour.md](baxter-return-contour.md). No report or earlier companion is edited.

## Physical base and complete source marker

Fix

\[
t\in\{1/4,2/9\},\qquad
r=r_N=e^{-\delta_N},\qquad
\delta_N=\frac1{\log(N+e)},
\]
\[
x=r,\qquad p=t,\qquad u=v=-t,\qquad q=rt.
\tag{1}
\]

This is an actual strict physical point on the three-phase family $q=rp$. It is the positive-scalar, conjugate-flavor reference point, not the unstable quarter-root point.

Write $R=r^m$, $T=t^m$, and retain

\[
H_m=\frac{2(-t)^m-t^{2m}-r^mt^m}{1-r^mt^m},
\qquad J_m=(r/t)^mH_m.
\tag{2}
\]

For one auxiliary complex marker $\sigma$, scale the complete source by

\[
H_m(\sigma)=\sigma^mH_m,\qquad
J_m(\sigma)=\sigma^mJ_m.
\tag{3}
\]

This is an Adams-compatible homogeneous symmetric-degree marker. It is not a marker selecting individual physical modes, a source-insertion count, or a root-normal projection. The physical source is recovered at $\sigma=1$; $\sigma=-1$ is an auxiliary source and is not identified with the index at another physical fugacity tuple.

On the single dual Macdonald space with parameters $(r,t)$, define the two complete traces

\[
\mathcal T_N^{\rm width}(\sigma)
=\sum_{\mu_1\le N}
d_{r^{-N},\mu}(r,t)\,a_\mu(r,t;J(\sigma)),
\]
\[
\mathcal T_N^{\rm row}(\sigma)
=\sum_{\ell(\mu)\le N}
d_{t^N,\mu}(r,t)\,a_\mu(r,t;J(\sigma)),
\]
\[
\boxed{\mathcal D_N(\sigma)
=\mathcal T_N^{\rm width}(\sigma)
-\mathcal T_N^{\rm row}(\sigma).}
\tag{4}
\]

These are the two already completed finite-wall traces. By the exact physical involution, the first is also

\[
\mathcal T_N^{\rm width}(\sigma)
=\sum_{\ell(\lambda)\le N}
d_{r^N,\lambda}(t,r)\,a_\lambda(t,r;H(\sigma)).
\tag{5}
\]

Every symmetric degree, physical descendant level, and source mode remains in (4)–(5). At each fixed rank, the traces are analytic for $|\sigma|r<1$: the original source in (5) has the larger geometric radius, while the dual source has largest letter modulus $|\sigma|r$. In particular the closed unit disk is contained in their strict analytic domain.

At $\sigma=0$, both traces are the vacuum value one and $\mathcal D_N(0)=0$.

## The two marked SU integrals

The marked original and ordinary-dual single-letter modes are

\[
f_m^{\rm o}(\sigma)
=\frac{R-T}{1-T}
+\frac{1-R}{1-T}\sigma^mH_m,
\]
\[
f_m^{\rm d}(\sigma)
=\frac{T-R}{1-R}
+\frac{1-T}{1-R}\sigma^mJ_m.
\tag{6}
\]

Let $I_N^{\rm o}(\sigma)$ and $I_N^{\rm d}(\sigma)$ be the corresponding complete SU integrals, with exponent

\[
\sum_{m\ge1}\frac{f_m^{\rm o,d}(\sigma)}m
\left(|\operatorname{Tr}U^m|^2-1\right).
\tag{7}
\]

At $\sigma=1$ these are physical indices. At other markers they are the analytic, complete marked currents in (6), with the SU subtraction retained.

Their exact prefactors satisfy

\[
I_N^{\rm o}(\sigma)=F_N^{\rm o}(\sigma)
\mathcal T_N^{\rm width}(\sigma),\qquad
I_N^{\rm d}(\sigma)=F_N^{\rm d}(\sigma)
\mathcal T_N^{\rm row}(\sigma).
\tag{8}
\]

Uniformly for $|\sigma|\le1$,

\[
\boxed{
\max\left\{\left|\log|F_N^{\rm o}(\sigma)|\right|,
\left|\log|F_N^{\rm d}(\sigma)|\right|\right\}
=O_t(1+\delta_N^{-1}).}
\tag{9}
\]

The original source decays geometrically in $t^m$. The dual marked source is $O_t(r^m)$, and its reference coefficient is bounded by $(1-t^m)/(1-r^m)$. Thus its complete singlet logarithm is bounded by a constant times
$\sum_m r^m/[m(1-r^m)]=O(\delta_N^{-1})$.
The scalar and reference products have the same two-sided bound, as in the preceding dual-pressure proof. No quadratic normalization is removed from the calculation below.

## Exact auxiliary mode positivity

At $\sigma=-1$, both source sequences are positive. More explicitly,

\[
(-1)^mH_m=h_m>0,
\qquad
h_m=
\begin{cases}
\displaystyle\frac{T(2-T-R)}{1-RT},&m\text{ even},\\[5pt]
\displaystyle\frac{T(2+T+R)}{1-RT},&m\text{ odd}.
\end{cases}
\tag{10}
\]

The complete ordinary-dual modes become

\[
\boxed{
f_m^{\rm d}(-1)=
\begin{cases}
\displaystyle\frac{T+R-2RT}{1-RT},&m\text{ even},\\[7pt]
\displaystyle\frac{T+R(1-T-2T^2)+R^2}{(1-R)(1-RT)},&m\text{ odd}.
\end{cases}}
\tag{11}
\]

They are positive for every mode at the stated radii. In the odd case, $1-T-2T^2\ge5/8>0$; in the even case all terms combine as $T(1-R)+R(1-T)>0$. Thus the full marked dual integral is a positive integral. This positivity is a property of the already completed auxiliary current (7), not a norm substituted for the physical wall current.

For each fixed mode,

\[
\delta_N\frac{f_m^{\rm d}(-1)}m
\longrightarrow
\begin{cases}
0,&m\text{ even},\\[3pt]
\displaystyle\frac{2(1+t^m)}{m^2},&m\text{ odd}.
\end{cases}
\tag{12}
\]

The whole series has a summable dominating bound. For sufficiently large $N$, $r>t$ and hence $T\le R$. Equation (11) gives

\[
f_m^{\rm d}(-1)\le
\begin{cases}
2R/(1-t),&m\text{ even},\\
3R/[(1-t)(1-R)],&m\text{ odd}.
\end{cases}
\]

Using $\delta R/(1-R)\le1/m$ and $\delta R\le1/m$, dominated convergence proves

\[
\boxed{
\delta_N\sum_{m\ge1}\frac{f_m^{\rm d}(-1)}m
\longrightarrow\mathscr S(t)
:=2\sum_{\substack{m\ge1\\m\text{ odd}}}
\frac{1+t^m}{m^2}
=\frac{\pi^2}{4}+2\operatorname{Li}_2(t)
-\frac12\operatorname{Li}_2(t^2)>0.}
\tag{13}
\]

The series in (13), including every high mode, defines the constant without numerical evaluation.

## Matching full-index upper and lower rate

Positivity of every mode in (11) and $|\operatorname{Tr}U^m|\le N$ give the complete upper bound

\[
\log I_N^{\rm d}(-1)
\le(N^2-1)\sum_m\frac{f_m^{\rm d}(-1)}m.
\tag{14}
\]

For the matching lower bound, let independent eigenangles be uniform on the arc $[-h_N,h_N]$, where $h_N=\sqrt{\delta_N}$. Its Fourier moments are

\[
\mu_{m,N}=\frac{\sin(mh_N)}{mh_N}.
\]

Under this trial density, Weyl integration and Jensen's inequality give

\[
\begin{aligned}
\log I_N^{\rm d}(-1)\ge{}&
N(N-1)\sum_m\frac{f_m^{\rm d}(-1)}m|\mu_{m,N}|^2\\
&+N(N-1)\log h_N
-O(N^2+N\log(1/h_N)+N\log N).
\end{aligned}
\tag{15}
\]

The retained diagonal SU/source term is nonnegative and may be omitted in this lower bound. The Vandermonde estimate in (15) follows by scaling the two arc variables: the expectation of $\log|e^{i\theta}-e^{i\psi}|^2$ is $2\log h_N+O(1)$. Its logarithmic singularity is integrable. The trial-density entropy and Weyl normalization are included in the error term.

For every fixed $m$, $\mu_{m,N}\to1$, while $|\mu_{m,N}|\le1$. The same summable bound used in (13) therefore controls the entire source in (15). Also $\delta_N|\log h_N|\to0$. Equations (13)–(15) prove the exact complete asymptotic

\[
\boxed{
\lim_{N\to\infty}\frac{\delta_N}{N^2}
\log I_N^{\rm d}(-1)=\mathscr S(t).}
\tag{16}
\]

No first-mode surrogate, finite-rank sampling, or omitted high-mode tail is used.

## The complete width trace is smaller

The original marked modes at $\sigma=-1$ are

\[
f_m^{\rm o}(-1)
=1+\frac{1-R}{1-T}(h_m-1).
\]

For even $m$ the last term is nonpositive. For all modes, (10) gives

\[
[\operatorname{Re}(f_m^{\rm o}(-1)-1)]_+
\le m\delta_N\,\frac{(3+t)t^m}{(1-t)^2}.
\]

Consequently the complete positive-real budget is

\[
\sum_m\frac{[\operatorname{Re}(f_m^{\rm o}(-1)-1)]_+}{m}
\le B_t\delta_N,
\qquad B_t=\frac{t(3+t)}{(1-t)^3}.
\tag{17}
\]

The full source tail is bounded by $O_t(r^m+t^m)$. The same regularized-Haar argument as the previous complete dual theorem therefore gives

\[
\log I_N^{\rm o}(-1)
\le B_t\delta_NN^2
+O_t(N\log(N/\delta_N)+\delta_N^{-1}).
\tag{18}
\]

Its marked integral is positive because the reference coefficients and $h_m$ are positive for $r>t$. With (9), equation (18) proves

\[
\frac{\delta_N}{N^2}
\log\mathcal T_N^{\rm width}(-1)\longrightarrow0,
\qquad
\frac{\delta_N}{N^2}
\log\mathcal T_N^{\rm row}(-1)\longrightarrow\mathscr S(t).
\tag{19}
\]

For the first limit the trace contains its positive vacuum term one, giving the needed lower bound. Thus the two complete traces have a strict separation on the scale $N^2/\delta_N$.

## Evaluated signed wall current and disk maximum

Combining the two completed traces in (4) before any modulus gives

\[
\boxed{
\mathcal D_N(-1)
=-\mathcal T_N^{\rm row}(-1)
\left[1+O\!\left(
e^{-(\mathscr S(t)-o(1))N^2/\delta_N}\right)\right].}
\tag{20}
\]

In particular the actual signed wall current is negative for every sufficiently large rank, and

\[
\lim_N\frac{\delta_N}{N^2}
\log|\mathcal D_N(-1)|=\mathscr S(t).
\tag{21}
\]

Its original-normalized version $F_N^{\rm o}(-1)\mathcal D_N(-1)$ has the same rate. In the exact marked identity

\[
I_N^{\rm o}(\sigma)
=\frac{F_N^{\rm o}(\sigma)}{F_N^{\rm d}(\sigma)}
I_N^{\rm d}(\sigma)
+F_N^{\rm o}(\sigma)\mathcal D_N(\sigma),
\tag{22}
\]

the last two terms at $\sigma=-1$ cancel with the relative accuracy in (20). This is cancellation between complete signed currents, with every square, tail, and determinant-return contribution already assembled.

The entire unit-disk maximum can also be evaluated. At positive real Macdonald parameters, the stable power-sum pairing is positive. Both $T_h$ and the source with modes $(r/t)^mh_m$ are positive in that pairing, so their Macdonald diagonal coefficients are nonnegative. The rank multipliers are positive as well. Since $H_m=(-1)^mh_m$, each trace in (4)–(5) has a homogeneous expansion

\[
\mathcal T_N^{\rm width}(\sigma)=\sum_{D\ge0}A_{N,D}(-\sigma)^D,
\qquad
\mathcal T_N^{\rm row}(\sigma)=\sum_{D\ge0}B_{N,D}(-\sigma)^D,
\qquad A_{N,D},B_{N,D}\ge0.
\tag{23}
\]

These series converge at $|\sigma|\le1$. Therefore

\[
|\mathcal D_N(-1)|
\le\sup_{|\sigma|\le1}|\mathcal D_N(\sigma)|
\le\mathcal T_N^{\rm width}(-1)+\mathcal T_N^{\rm row}(-1).
\]

The matching rates in (19)–(21) give the complete disk theorem

\[
\boxed{
\lim_{N\to\infty}\frac{\delta_N}{N^2}
\log\left(1+\sup_{|\sigma|\le1}|\mathcal D_N(\sigma)|\right)
=\mathscr S(t).}
\tag{24}
\]

Equation (23) is used to finish the matching upper bound on an actual analytic maximum. It is not proposed as a norm certificate for the physical source. The lower bound comes from the already evaluated signed current (20).

## Physical endpoint and domain limitation

At $\sigma=1$, the original family (1) lies on the controlled conjugate-flavor locus, and its ordinary dual index is covered by the complete three-phase coercivity theorem. Their two exact prefactors have the bounds (9). Hence

\[
\boxed{
\lim_N\frac1{N^2}\log(1+|\mathcal D_N(1)|)=0.}
\tag{25}
\]

The physical endpoint (25) and the auxiliary value (20) belong to the same analytic finite-rank family. Nevertheless (24) has logarithmic growth $(\mathscr S(t)+o(1))N^2/\delta_N$, which is superquadratic at $\delta_N=1/\log(N+e)$. A uniform subquadratic, or even fixed-quadratic-cap, bound on this entire normal-source disk is therefore false at both small values of $t$.

This is a concrete limitation on a disk-based continuation from a simple source or an evaluated dual reference. It does not exclude a thinner domain avoiding the auxiliary growth, a contour that retains cancellation between its boundary segments, or a direct argument at the unstable quarter-root phase. No new signed estimate for $\mathcal D_N(1)$ at that unstable point is obtained.

The marker in (3) acts on the full homogeneous source. No compatibility with the separate root-normal determinant marker, a principal-part projection, or a selected contact current is proved. The global original-index identity and its complete wall difference are the objects used here.

No original coefficient entropy, new physical equality region, or counterexample to the universal proposition follows from the auxiliary marked-source theorem. The small-radius physical wall problem remains open. No numerical scan, independent review, report edit, or commit was performed.
