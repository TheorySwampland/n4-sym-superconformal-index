# Completed modular kernel at the scalar unit root

Date: 2026-10-28. Seventh analytic batch. Status: exact modular normalization, an evaluated signed and total-variation remainder on the full transverse unit-root family, and two explicit limitations of nome-only estimates. The derivation awaits independent review. No full scalar-circle pressure or new coefficient-entropy bound is established.

The unit entry, input problem, and current report were read in full. This note uses the already proved [complex unit-root amplitude](small-source-signed-saddle.md) at its recorded evidence status. Its proof is not rerun. The new estimate keeps the complete source, the original gauge torus, and the SU normalization.

## Evaluated remainder

The elementary elliptic-gamma modular transformation can put every displayed nome strictly inside the unit disk while leaving a completed remainder with a nonzero quadratic rate. On the physical family

\[
x_N=e^{-\kappa/N^2},\qquad
u=v=it,\qquad p=t,\qquad q=-x_Nt,
\qquad t\in\{2/9,1/4\},
\tag{1}
\]

the original index has zero quadratic rate and an evaluated nonzero signed amplitude. In the precise modular chart below, let \(\mathfrak J_{N,k}\) denote the complete transformed integral, including its scalar prefactor, when the electric additive lifts are shifted by the fixed integer pair \((k,-k)\). Then

\[
\boxed{
\lim_{N\to\infty}\frac1{N^2}\log|\mathfrak J_{N,k}|
=
\lim_{N\to\infty}\frac1{N^2}
\log\|\mathfrak J_{N,k}\|_{\rm TV}
=(16k^2-1)C(\beta),}
\tag{2}
\]
\[
\beta=-\log t,\qquad
C(\beta)=\frac{\pi^4}{4\beta(\beta^2+\pi^2)}>1.
\tag{3}
\]

Here the total variation is taken on the original flat gauge torus after the exact modular substitution, not on two independently chosen dual tori. The nome magnitudes are independent of \(k\). For \(k=0\), the remainder decays at rate \(-C\); for \(k=1\), it grows at rate \(15C\). These are ordinary logarithmic rates. A negative value is not an added-one pressure.

Equation (2) is an evaluated contribution in an exact representation of the physical index. It is not deconfinement of the original index: the modular anomaly cancels precisely the displayed rate. In particular, a small-nome estimate that declares this completed remainder subquadratic is false even on this explicit physical family.

## Fixed modular convention

Use the additive elliptic gamma

\[
\Gamma(z;\tau,\sigma)
=\Gamma_e(e^{2\pi iz};e^{2\pi i\tau},e^{2\pi i\sigma}).
\]

The exact identity is [Felder–Varchenko, arXiv:math/9907061v2, Theorem 4.1, equation (20)](https://arxiv.org/pdf/math/9907061v2):

\[
\Gamma(z;\tau,\sigma)
=e^{-\pi iQ(z;\tau,\sigma)}\mathcal R(z;\tau,\sigma),
\tag{4}
\]
\[
\mathcal R(z;\tau,\sigma)=
\frac{\Gamma(z/\sigma;\tau/\sigma,-1/\sigma)}
{\Gamma((z-\sigma)/\tau;-1/\tau,-\sigma/\tau)},
\tag{5}
\]
\[
\begin{aligned}
Q(z;\tau,\sigma)
={}&\frac{z^3}{3\tau\sigma}
-\frac{\tau+\sigma-1}{2\tau\sigma}z^2\\
&+\frac{\tau^2+\sigma^2+3\tau\sigma-3\tau-3\sigma+1}
{6\tau\sigma}z\\
&+\frac{(\tau+\sigma-1)(\tau^{-1}+\sigma^{-1}-1)}{12}.
\end{aligned}
\tag{6}
\]

The original theorem assumes the relevant period ratios are nonreal; the extension to negative imaginary periods is part of the same paper's Section 3.4. This note uses regular charts or their completed meromorphic continuation. It never evaluates an isolated divergent product at a real period ratio.

The Bernoulli convention is

\[
Q(z;\tau,\sigma)=-\frac13B_{3,3}(z\mid\tau,\sigma,-1),
\]

as recorded in [Narukawa, arXiv:math/0306164v3, equations (1) and the following Bernoulli identification](https://arxiv.org/pdf/math/0306164v3). A formula using \(B_{3,3}(z\mid1,\tau,\sigma)\) and a different balancing lift has a different intermediate anomaly. Such conventions must not be mixed.

Choose additive lifts of the physical electric variables satisfying

\[
e^{2\pi i\Delta_1}=x,\quad
e^{2\pi i\Delta_2}=u,\quad
e^{2\pi i\Delta_3}=v,\quad
\Delta_1+\Delta_2+\Delta_3=\tau+\sigma-1.
\tag{7}
\]

Define

\[
\mathcal K=\frac{\Delta_1\Delta_2\Delta_3}{\tau\sigma},
\qquad
A=\operatorname{Re}(-\pi i\mathcal K).
\tag{8}
\]

For any additive gauge difference \(w\), direct cubic algebra gives

\[
\boxed{
\sum_{a=1}^3[Q(\Delta_a+w)+Q(\Delta_a-w)]
-Q(w)-Q(-w)=2\mathcal K.}
\tag{9}
\]

For completeness, if \(S=\tau+\sigma-1\), the coefficient of \(w^2\) is
\(2(\sum_a\Delta_a-S)/(\tau\sigma)=0\). Newton's identities, together with (6), give

\[
\sum_aQ(\Delta_a)-Q(0)=\mathcal K.
\tag{10}
\]

Thus the full numerator and vector term cancel every gauge-dependent polynomial anomaly before any bound is taken.

## Exact SU normalization

Let \(\mathbb T^{N-1}\) have flat probability measure, with \(z_N=(z_1\cdots z_{N-1})^{-1}\), and put

\[
\mathcal H_N(z)=
\frac{\prod_{a=1}^3\Gamma_e(x_a z;p,q)\Gamma_e(x_a/z;p,q)}
{\Gamma_e(z;p,q)\Gamma_e(1/z;p,q)}.
\tag{11}
\]

The original index is

\[
I_N=\mathcal C_N
\int_{\mathbb T^{N-1}}
\prod_{i<j}\mathcal H_N(z_i/z_j)\,d\mu,
\tag{12}
\]
\[
\mathcal C_N=
\frac{\bigl[(p;p)_\infty(q;q)_\infty
\prod_a\Gamma_e(x_a;p,q)\bigr]^{N-1}}{N!}.
\tag{13}
\]

Apply (4) to every gamma, without moving this gauge cycle. If

\[
\mathcal H_N^{\rm mod}(w)=
\frac{\prod_a\mathcal R(\Delta_a+w)\mathcal R(\Delta_a-w)}
{\mathcal R(w)\mathcal R(-w)},
\]

then (9) says

\[
\mathcal H_N(e^{2\pi iw})
=e^{-2\pi i\mathcal K}\mathcal H_N^{\rm mod}(w).
\tag{14}
\]

The complete transformed Cartan factor is

\[
\mathcal C_N^{\rm mod}
=\frac{[(p;p)_\infty(q;q)_\infty]^{N-1}}{N!}
e^{-\pi i(N-1)Q(0)}
\prod_a\mathcal R(\Delta_a)^{N-1}.
\tag{15}
\]

Equations (10), (13), and (15) give
\(\mathcal C_N^{\rm mod}=e^{\pi i(N-1)\mathcal K}\mathcal C_N\). Consequently the exact full identity is

\[
\boxed{
I_N=e^{-\pi i(N^2-1)\mathcal K}\mathfrak J_N,}
\qquad
\mathfrak J_N=
\mathcal C_N^{\rm mod}
\int_{\mathbb T^{N-1}}\prod_{i<j}
\mathcal H_N^{\rm mod}(u_i-u_j)\,d\mu.
\tag{16}
\]

The factor \(N^2-1\) is exact. No extra U(1), gauge anomaly, or Cartan term has been dropped.

## Uniform original pair estimate

Take \(x=r=e^{-\delta}\) real, \(0<r<1\), with
\(|u|=|v|=|p|=t<1\), \(q=xuv/p\). Write the exact physical source as

\[
f_m=x^m+g_m,\qquad
g_m=(1-x^m)h_m,\qquad
h_m=1-\frac{(1-u^m)(1-v^m)}
{(1-p^m)(1-q^m)}.
\]

Then

\[
|h_m|
\le\frac{6t^m}{(1-t^m)^2},
\qquad
\sum_{m\ge1}|h_m|\le C_t:=\frac{6t}{(1-t)^3},
\qquad
\frac{|g_m|}{m}\le\delta|h_m|.
\tag{17}
\]

The complete flat pair kernel has the exact form

\[
\mathcal H_N(z)=
\frac{(1-z)(1-z^{-1})}{(1-rz)(1-rz^{-1})}
\exp\!\left[
\sum_{m\ge1}\frac{g_m}{m}(z^m+z^{-m})
\right],\qquad |z|=1.
\tag{18}
\]

This retains the full scalar source and every regular mode. Since

\[
|1-rz|^2=r|1-z|^2+(1-r)^2,
\]

the rational factor in (18) has modulus at most \(r^{-1}\), including at \(z=1\) by continuity. Hence

\[
\boxed{
|\mathcal H_N(z)|
\le\exp[\delta(1+2C_t)]\quad\text{uniformly on }|z|=1.}
\tag{19}
\]

At \(\delta=\kappa/N^2\),

\[
\left\|\prod_{i<j}\mathcal H_N(z_i/z_j)\right\|_{L^1(d\mu)}
\le \exp[\kappa(1+2C_t)/2].
\tag{20}
\]

The Cartan factor also has a direct physical expression:

\[
\mathcal C_N=
\frac{(1-r)^{-(N-1)}}{N!}
e^{(N-1)G_N},\qquad
G_N=\sum_{m\ge1}\frac{g_m}{m},
\qquad |G_N|\le\delta C_t.
\tag{21}
\]

Thus its absolute logarithm is \(O_\kappa(N\log(N+1))\), uniformly over all transverse phases.

The saved complex unit-root theorem, specialized to positive fixed \(\kappa\), gives

\[
I_N=
\frac{e^{\kappa/4}}{N!}
\left(\frac{N^2}{\kappa}\right)^{N-1}
[1+O(N^{-1})].
\tag{22}
\]

Combining (21) and (22), the native flat signed integral in (12) is

\[
\int\prod_{i<j}\mathcal H_N\,d\mu
=e^{\kappa/4}[1+O(N^{-1})],
\tag{23}
\]

uniformly over the whole transverse phase torus. Its total variation is bounded below by the modulus of (23), and above by (20). Both its ordinary signed-modulus and total-variation quadratic rates are therefore zero.

## General unit-root chart transfer

Let the additive lifts in (7) vary over a compact regular modular chart, and suppose \(\mathcal K_N\to\mathcal K_0\). Equations (14) and (19) give the finite-rank bound

\[
\boxed{
|\mathcal H_N^{\rm mod}(w)|
\le
\exp[-2A_N+\delta(1+2C_t)],
\qquad A_N=\operatorname{Re}(-\pi i\mathcal K_N).}
\tag{24}
\]

All factors of the physical pair have been combined before taking modulus. Equations (16), (20)–(23) now prove

\[
\boxed{
\frac1{N^2}\log|\mathfrak J_N|
\longrightarrow-A_0,\qquad
\frac1{N^2}\log\|\mathfrak J_N\|_{\rm TV}
\longrightarrow-A_0.}
\tag{25}
\]

The convergence is uniform on compact chart sets with a uniform limit of \(A_N\). The same statement holds for the transformed flat integral before its Cartan factor, because that factor has subquadratic logarithm. When the lifts depend smoothly on \(\delta=\kappa/N^2\), the normalized error is \(O(\log N/N)\).

This is an evaluated completed modular remainder on an actual original contour. It applies to every transverse phase allowed by the stated compact chart, not just to the example (1). It still concerns a scalar layer shrinking to one, so it is not a full scalar-phase theorem.

## Explicit physical cancellation and lift dependence

For (1), let

\[
a=\frac{\beta}{2\pi},\qquad
\varepsilon_N=\frac{\kappa}{2\pi N^2},\qquad
\tau=ia,\qquad
\sigma=\frac12+i(a+\varepsilon_N),
\]
\[
\Delta_1=-1+i\varepsilon_N,\qquad
\Delta_2=\Delta_3=\frac14+ia.
\tag{26}
\]

These satisfy (7) exactly. At \(\varepsilon=0\),

\[
\mathcal K_0
=-\frac{(1/4+ia)^2}{ia(1/2+ia)}
=-1-\frac{1}{16\,ia(1/2+ia)}.
\tag{27}
\]

Its imaginary part is \(1/[32a(a^2+1/4)]\), which proves (3). The simple inequalities
\(\beta<8/5\), \(3<\pi\), and \(\pi^2<10\) give

\[
C(\beta)>
\frac{81}{4(8/5)((8/5)^2+10)}
=\frac{10125}{10048}>1.
\tag{28}
\]

Both target radii obey the stated \(\beta\) bound. The four limiting nome magnitudes in (5) are

\[
r_1=e^{-\pi a/(a^2+1/4)},\qquad
r_1^2,\qquad
r_2=e^{-\pi/a},\qquad r_2^2.
\tag{29}
\]

Every one is strictly below one, with a fixed margin as \(N\to\infty\). Their smallness does not make the completed remainder negligible.

For a fixed integer \(k\), replace \((\Delta_2,\Delta_3)\) by
\((\Delta_2+k,\Delta_3-k)\). This changes neither the physical fugacities, the balancing lift (7), nor any nome in (29). It changes only the transformed argument lifts and their compensating anomaly. At the scalar limit,

\[
\mathcal K_{0,k}=\mathcal K_0+\frac{k^2}{ia(1/2+ia)},
\qquad
A_{0,k}=(1-16k^2)C(\beta).
\tag{30}
\]

Equation (25) gives (2). For \(k=1\), even the complete transformed signed integral has positive ordinary-log rate greater than \(15\), whereas the original index has zero rate. This is not a claim that a selected physical saddle contributes that rate.

At \(\delta=0\), the cancellation is already visible in one completed pair: the scalar numerator cancels the vector term, and
\(\Gamma_e(wu;p,q)\Gamma_e(u/w;p,q)=1\) because \(u^2=pq\). Thus \(\mathcal H_N(z)=1\) away from its removable collision limit, while
\(\mathcal H_N^{\rm mod}(w)=e^{2\pi i\mathcal K_{0,k}}\). The quadratic residual in (25) is therefore required even before gauge integration.

## Best nome size for integer-lift S charts at equal nomes

There is a separate elementary restriction on the simplest chart-selection strategy. At physical \(p=q=e^{-\beta}\), take arbitrary integer lifts

\[
\tau=m+ia,\qquad \sigma=n+ia,\qquad m,n\in\mathbb Z.
\]

Reflect a nome outside the unit disk by the exact gamma extension before comparing magnitudes. If \(m=n\), a ratio period is real and its nome has modulus one. If \(m\ne n\), at least one of \(|m|,|n|\) is at least one. The corresponding inverse-period nome obeys

\[
\max\!\left\{
e^{-2\pi a/(m^2+a^2)},\
e^{-2\pi a/(n^2+a^2)}
\right\}
\ge r_*(a):=e^{-2\pi a/(1+a^2)}.
\tag{31}
\]

The lifts \((m,n)=(0,1)\) attain this lower bound for the maximum of all four transformed nome magnitudes: two equal \(r_*(a)\), and two equal \(e^{-2\pi/a}\). Hence

\[
\boxed{
\inf_{\text{integer lifts in the three-term S chart}}
\max |\text{reflected dual nome}|
=r_*(a)>e^{-2\pi a}=t.}
\tag{32}
\]

Thus even optimized integer lifts of this elementary chart do not uniformly reduce every nome below the original one. Equation (32) is not a theorem about arbitrary longer \(SL(3,\mathbb Z)\) factorizations. The exact commensurate-period formulas in Felder–Varchenko Section 5 remain available; their completed dilogarithmic factors cannot be discarded on nome size alone.

The obstruction also applies on the actual regulated physical ray \(p=t,\ q=x_Nt\), with \(u=v=t\). Write \(\tau=m+ia\), \(\sigma=n+ib_N\), where \(b_N=a+\kappa/(2\pi N^2)\). If both integers vanish, a ratio nome is on the unit circle. Otherwise at least one inverse-period nome has magnitude at least \(\min\{r_*(a),r_*(b_N)\}\). The choice \((m,n)=(0,1)\) gives the matching limit \(r_*(a)\). Thus the infimum in (32), evaluated on this interior physical sequence, converges to the same value \(r_*(a)>t\), uniformly over the possible integer lifts.

## A valid small-nome tail bound and its limit

For \(|P|,|Q|<1\) and \(|PQ|<|Z|<1\), the convergent logarithmic series gives

\[
\log[(1-Z)\Gamma_e(Z;P,Q)]
=\sum_{m\ge1}\frac{
Z^m(P^m+Q^m-P^mQ^m)-(PQ/Z)^m}
{m(1-P^m)(1-Q^m)}.
\tag{33}
\]

With \(s=|Z|\) and \(b=|PQ/Z|\), an explicit bound is

\[
\begin{aligned}
\left|\log[(1-Z)\Gamma_e(Z;P,Q)]\right|
\le\frac{1}{(1-|P|)(1-|Q|)}
\bigl[&
-\log(1-s|P|)-\log(1-s|Q|)\\
&-\log(1-s|PQ|)-\log(1-b)\bigr].
\end{aligned}
\tag{34}
\]

It bounds a genuine residual after the zero-mode factor has been retained. In particular, as \(P,Q\to0\) at a fixed nonzero \(Z\) inside the unit disk,
\(\Gamma_e(Z;P,Q)\to(1-Z)^{-1}\), not one. A uniform estimate also needs control of transformed arguments and their distance from the divisors. On a full gauge cycle those arguments follow correlated images of the original circle; their bounds do not follow from the nome magnitudes.

The evaluated family (2) shows that completed numerator/vector cancellations may leave a nonzero quadratic residual even when every nome lies strictly inside the unit disk. The small-radius pressure target still requires estimating the complete transformed integral with its correct argument data and original cycle. Neither (25) nor (32) supplies the missing global estimate.
