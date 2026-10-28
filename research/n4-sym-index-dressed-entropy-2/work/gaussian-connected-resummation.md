# Complete Gaussian annulus for the signed source

Date: 2026-10-28. Seventh analytic batch. Status: evaluated all-source Gaussian exclusion and exact pressure transfer to a macroscopic field annulus, awaiting independent review. The retained annulus is not estimated. No full small-radius pressure bound or entropy counterexample is claimed.

The complete physical Gaussian representation can be restricted to auxiliary fields of order \(N\), with explicit errors uniform over all four fugacity phases. For \(t\le1/4\), fields of norm at least \(10N\) have raw upper rate at most \(-15/2\). Fields of norm at most \(\varepsilon N\) have raw upper rate at most \(3\varepsilon\). Consequently the intermediate annulus recovers both full-phase pressure limits as \(\varepsilon\downarrow0\).

This evaluates actual pieces of the signed integral after the full source has been included. It does not turn the fixed-order connected limit into a convergent Taylor expansion. It also distinguishes the remaining macroscopic field range from the smaller field range controlled by a boundary-resolvent expansion.

## Full source and field norm

The unit entry and current report were reread in full. Retain the original four variables and balance relation

\[
|x|=r_N=e^{-\delta_N},\qquad
|u|=|v|=|p|=t,\qquad
q=xuv/p,
\qquad 0<t\le\frac14.
\tag{1}
\]

Write

\[
f_m=x^m+g_m,\qquad
g_m=(1-x^m)h_m,\qquad
h_m=
1-\frac{(1-u^m)(1-v^m)}
{(1-p^m)(1-q^m)},
\qquad
G_{\rm phys}=\sum_{m\ge1}\frac{g_m}{m}.
\tag{2}
\]

Let \(Z_m\) be independent standard complex Gaussian variables, with density \(\pi^{-1}e^{-|z|^2}\). Use the complete fields from [the fermionic source identity](fermion-cluster-pressure.md):

\[
a_m=\sqrt{mh_m}\,Z_m,\qquad
b_m=\sqrt{mh_m}\,\overline{Z_m}.
\tag{3}
\]

Either square-root choice gives the same Gaussian integral. Define

\[
W=\sum_{m\ge1}\sqrt{\frac{|h_m|}{m}}\,|Z_m|,
\qquad
A=\sum_{m\ge1}\frac{|h_m|}{m},
\qquad
\mu=\frac{\sqrt\pi}{2}
\sum_{m\ge1}\sqrt{\frac{|h_m|}{m}}.
\tag{4}
\]

Thus \(W=a_*=b_*\) in the unweighted operator-norm notation of the fermionic note. It is not a weighted boundary-localization norm such as \(\sum_m(e^{sm}+1)\sqrt{|h_m|}|Z_m|\).

The exact physical source obeys

\[
|h_m|\le
\frac{4t^m+2t^{2m}}{(1-t^m)^2}.
\tag{5}
\]

Consequently

\[
A\le
G(t):=
\sum_{m\ge1}
\frac{4t^m+2t^{2m}}{m(1-t^m)^2}
\le\frac83,
\qquad
\mu<3,
\tag{6}
\]

uniformly in rank and all fugacity phases. For an elementary rational bound at \(t\le1/4\),

\[
G(t)\le
\frac1{(1-t)^2}
\left(\frac{4t}{1-t}+\frac{2t^2}{1-t^2}\right)
\le\frac{352}{135}<\frac83.
\]

Also \(|h_m|\le8t^m\), so

\[
\mu\le
\frac{\sqrt{8\pi}}2
\sum_{m\ge1}\frac{t^{m/2}}{\sqrt m}
\le\sqrt{2\pi}<3.
\]

These bounds ensure \(W<\infty\) almost surely and \(|G_{\rm phys}|\le2G(t)\).

## A dimension-free Gaussian estimate

For every \(s\ge0\),

\[
\boxed{\log\mathbb E e^{sW}\le s\mu+\frac{s^2A}{4}.}
\tag{7}
\]

Here is a direct proof with the variance normalization explicit. If \(R=|Z|\), then its density is \(2r e^{-r^2}\) on \(r>0\). Tilt this density by \(e^{sr}\), and write \(m_s=\mathbb E_sR\). Integration by parts gives

\[
2\operatorname{Var}_s(R)
=2-m_s\mathbb E_s(R^{-1})\le1,
\tag{8}
\]

where the inequality follows from
\(\mathbb E_sR\,\mathbb E_s(R^{-1})\ge1\). The boundary terms vanish because the density is proportional to \(r\) at zero and has Gaussian decay at infinity.

If \(\lambda(s)=\log\mathbb E e^{sR}\), then
\(\lambda''(s)=\operatorname{Var}_s(R)\le1/2\),
\(\lambda(0)=0\), and \(\lambda'(0)=\sqrt\pi/2\). Integrating twice yields

\[
\lambda(s)\le\frac{\sqrt\pi}{2}s+\frac{s^2}{4}.
\]

Apply this to each weighted variable in a finite partial sum of (4), multiply the independent expectations, and pass to the full sum by monotone convergence. The finite bounds in (6) make this passage legitimate. No mode truncation remains in (7).

## Fixed-rank completion and absolute field bound

Define the actual conditional signed integral

\[
\begin{aligned}
\mathcal J_N(Z;x,u,v,p)
={}&(1-x)e^{-G_{\rm phys}}
\int_{U(N)}
\exp\left[\sum_{m\ge1}
\frac{x^m}{m}|P_m(U)|^2\right]\\
&\quad\times
\exp\left[\sum_{m\ge1}
\frac{(1-x^m)a_mP_m(U)+b_mP_{-m}(U)}m\right]dU,
\end{aligned}
\tag{9}
\]

where \(P_m(U)=\operatorname{Tr}U^m\). Its Gaussian expectation is exactly the original \(SU(N)\) index:

\[
\boxed{I_N(x,u,v,p)=\mathbb E\,\mathcal J_N(Z;x,u,v,p).}
\tag{10}
\]

The complete physical singlet factor appears in (9). For each finite mode cutoff, the elementary Gaussian identity gives (10). Almost surely, the source in the second exponential converges absolutely and uniformly over the gauge group, because

\[
\sum_m
\frac{|1-x^m||a_m|+|b_m|}{m}
\le3W.
\tag{11}
\]

Since \(|P_m|\le N\), taking the modulus of the scalar reference only gives

\[
|\mathcal J_N|
\le B_N(t,r_N)e^{3NW},
\qquad
B_N(t,r)=
\frac{2e^{2G(t)}}{(r;r)_N}.
\tag{12}
\]

The scalar integral here is exact:
\(\int e^{\sum r^m|P_m|^2/m}dU=(r;r)_N^{-1}\).
Equation (7) makes the right side of (12) integrable at every fixed rank. It therefore proves the dominated convergence needed to remove the mode cutoff in (9)–(10), including after any measurable restriction defined by \(W\). No grand-rank Gaussian interchange is used.

In what follows, assume

\[
\log B_N(t,r_N)=o(N^2).
\tag{13}
\]

Every regulator

\[
\delta_N\ge\frac{\tau}{N^2},
\qquad \tau>0\ \text{fixed},
\tag{14}
\]

satisfies (13), because
\((r_N;r_N)_N^{-1}\le(1-r_N)^{-N}\)
and hence \(\log B_N=O_{t,\tau}(N\log N)\).
The direct choice \(\delta_N=1/\log N\) also satisfies (13). Equality with the older full-phase supremum is not required for the one-sided coefficient estimate below.

## Evaluated outer field tail

Let

\[
I_N^{>R}
=\mathbb E\left[\mathcal J_N\,\mathbf1_{\{W>RN\}}\right].
\tag{15}
\]

For \(\lambda>0\), equations (7) and (12) imply

\[
|I_N^{>R}|
\le B_N
\exp\left[
-\lambda RN+(3N+\lambda)\mu
+\frac{A(3N+\lambda)^2}{4}
\right].
\tag{16}
\]

If \(A>0\) and \(R>3A/2\), choose

\[
\lambda=\frac{2(RN-\mu)}A-3N>0
\]

for sufficiently large \(N\). Then

\[
|I_N^{>R}|
\le B_N
\exp\left[
3RN^2-\frac{(RN-\mu)^2}{A}
\right].
\tag{17}
\]

When \(A=0\), the tail is identically zero. To make uniformity at small \(A\) transparent, one may instead apply (16) with \(A\) replaced by the fixed bound \(A_*=8/3\) and \(\mu\) replaced by \(3\). Thus, uniformly over the entire phase torus,

\[
\boxed{
\limsup_N\frac1{N^2}
\log\sup_{\mathbb T^4}|I_N^{>R}|
\le 3R-\frac{R^2}{A_*},
\qquad R>\frac{3A_*}{2}.}
\tag{18}
\]

In particular,

\[
\boxed{
R=10:\qquad
\limsup_NN^{-2}
\log\sup_{\mathbb T^4}|I_N^{>10}|
\le-\frac{15}{2}.}
\tag{19}
\]

This estimate includes the absolute Gaussian integral of the conditional signed amplitude on the indicated tail. Increasing \(R\) makes its upper rate arbitrarily negative.

## Evaluated inner field contribution

For fixed \(\varepsilon>0\), define

\[
I_N^{<\varepsilon}
=\mathbb E\left[
\mathcal J_N\,\mathbf1_{\{W<\varepsilon N\}}\right].
\tag{20}
\]

Equation (12) immediately gives

\[
|I_N^{<\varepsilon}|
\le B_Ne^{3\varepsilon N^2},
\]

and therefore

\[
\boxed{
\limsup_NN^{-2}
\log\sup_{\mathbb T^4}|I_N^{<\varepsilon}|
\le3\varepsilon.}
\tag{21}
\]

More generally, any restriction \(W\le o(N)\) has zero added-one raw upper pressure. This is a statement about the completed Gaussian and gauge integral; it does not assert that the normalized signed amplitude approaches one there.

## Exact annulus and pressure transfer

Take \(R=10\) and \(0<\varepsilon<10\), and retain

\[
I_N^{\mathrm{ann},\varepsilon}
=\mathbb E\left[
\mathcal J_N\,
\mathbf1_{\{\varepsilon N\le W\le10N\}}\right].
\tag{22}
\]

Endpoint choices are immaterial because the nontrivial Gaussian level sets have measure zero; they may also be assigned consistently in the exact decomposition. Equations (15), (20), and (22) give

\[
I_N=
I_N^{<\varepsilon}
+I_N^{\mathrm{ann},\varepsilon}
+I_N^{>10}.
\tag{23}
\]

Put

\[
P_N=\frac1{N^2}
\log\left(1+\sup_{\mathbb T^4}|I_N|\right),
\qquad
P_N^{\mathrm{ann},\varepsilon}
=\frac1{N^2}
\log\left(1+\sup_{\mathbb T^4}
|I_N^{\mathrm{ann},\varepsilon}|\right).
\tag{24}
\]

For any two bounded functions \(F,G\),

\[
\left|
\log(1+\|F\|_\infty)-\log(1+\|G\|_\infty)
\right|
\le\log(1+\|F-G\|_\infty).
\]

Combining this inequality with (19), (21), and (23) proves

\[
\boxed{
|P_N-P_N^{\mathrm{ann},\varepsilon}|
\le3\varepsilon+o(1).}
\tag{25}
\]

Both lower and upper pressure limits therefore obey

\[
\boxed{
\lim_{\varepsilon\downarrow0}
\liminf_NP_N^{\mathrm{ann},\varepsilon}
=\liminf_NP_N,\qquad
\lim_{\varepsilon\downarrow0}
\limsup_NP_N^{\mathrm{ann},\varepsilon}
=\limsup_NP_N.}
\tag{26}
\]

Every scalar phase and all three independent transverse phases are retained. The square-root branches in (3) do not affect these sectors: changing one branch is the measure-preserving substitution \(Z_m\mapsto-Z_m\), while \(W\) is unchanged.

The norm \(W\) in this result is unweighted. It must not be identified with the exponentially weighted field norm used to localize the Hardy boundary in a resolvent estimate. A theorem confined to a weighted field range \(o(N)\) evaluates only an inner part of (22), unless it supplies a further bound on the macroscopic annulus.

## Original coefficient consequence

Suppose additionally that \(r_N\to1\), or equivalently \(\delta_N\to0\). The original Cauchy formula remains legal and gives

\[
|c_N(a)|
\le
\exp\left[
\delta_Na_1+\beta(a_2+a_3+a_4)
\right]
\sup_{\mathbb T^4}|I_N|,
\qquad \beta=-\log t.
\tag{27}
\]

For a fixed local charge window, the scalar exponent divided by \(N^2\) tends to zero. Hence

\[
\boxed{
s_+(\alpha)
\le
\beta(\alpha_2+\alpha_3+\alpha_4)
+3\varepsilon
+\limsup_NP_N^{\mathrm{ann},\varepsilon}.}
\tag{28}
\]

This is a one-sided Cauchy consequence of the actual chosen radii. It does not need equality between their raw supremum and the fixed-\(\tau\) scalar-boundary supremum. In particular, a constructive estimate at \(r_N=e^{-1/\log N}\) could be used directly in (28). Condition (13) is needed for the evaluated Gaussian errors; legality of the Cauchy inequality itself only needs the original chamber and \(\delta_N\to0\) for the vanishing scalar cost.

The sharp gravitational tolerances in [scalar-pressure-tolerance.md](scalar-pressure-tolerance.md) can therefore be applied to (28). For example, at \(t=1/4\), a retained-annulus pressure below \(0.027-3\varepsilon\) would suffice at the recorded interior target. At \(t=2/9\), the corresponding sufficient allowance is \(0.003056-3\varepsilon\). No such annulus estimate is established here.

## Remaining resummation problem

The [connected-source degeneration](connected-scalar-pressure.md) rules out a rank-independent summable absolute cumulant majorant, while leaving rank-dependent resummation possible. The present theorem removes the very small and very large Gaussian fields with explicit errors. The missing contribution is now the complete signed macroscopic field integral (22).

Extracting the stable commutator determinant changes the Gaussian covariance and leaves a nonnormal hole resolvent. Its available norm estimate is uniform only on a field range \(o(N)\); enlarging a Cauchy wall to absorb its exponential condition number creates an unaffordable quadratic extraction cost. No contraction of that hole resolvent, no directional quadratic-field bound, and no full annulus Gaussian convergence theorem is assumed in (18)–(28).

Thus this batch provides an evaluated all-source exclusion and an exact annulus target. It does not provide the nonperturbative estimate still needed to decide the original entropy proposition.
