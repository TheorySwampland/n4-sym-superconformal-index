# Complete wrapping pressure with a stronger scalar regulator

Date: 2026-10-28. Sixth analytic batch. Status: exact regulator transfer, complete wrapping-kernel estimate, and an exponentially accurate finite wrapping reduction, awaiting independent review. The complete physical source trace remains unevaluated. No uniform confinement theorem or interior entropy counterexample is claimed.

The full signed pressure is unchanged if the scalar regulator is moved from \(e^{-\tau/N^2}\), with fixed \(\tau>0\), to

\[
\rho_N=e^{-\tau_N/N^2},
\qquad \tau_N\longrightarrow\infty,
\qquad \tau_N=o(N).
\tag{1}
\]

At this equivalent regulator, the entire infinite projected wrapping transform has subquadratic total variation, and the complete stable index and its wrapping boundary correction are negligible at quadratic pressure. Every source mode and every scalar phase is retained.

There is also an actual finite reduction of the original pressure. For an explicit constant \(L_t\), all wrapping numbers

\[
k\ge K_N=\left\lceil L_t\frac{N^2}{\sqrt{\tau_N}}\right\rceil
\tag{2}
\]

together have full-torus norm at most \(\exp[-2N^2+o(N^2)]\). Thus \(o(N^2)\) projected wrapping terms suffice for the complete raw pressure. For example, \(\tau_N=N/\log N\) gives \(K_N=O_t(N^{3/2}\sqrt{\log N})\). This is a different completion from the \(O(N)\) wrapping cutoff for a fixed quadratic scalar coefficient prefix.

The retained finite wrapping trace is still unknown. Its transport identity contains the same-rank signed defect with coefficient \((x;x)_\infty^{-1}\). Small logarithmic transport cost does not make that coefficient a contraction.

## Original observable and input

The unit [entry](../ENTRY.md) was reread in full. The original four-charge index, its \(SU(N)\) subtraction, and its coefficient chamber are those of the [fixed problem](../input/81-n4-sym-index-dressed-entropy.md). The current report and the previous wrapping and scalar-phase notes were read. No old proof or numerical certificate was rerun.

Put \(n=N^2\), fix \(0<t<1\), and retain

\[
|u|=|v|=|p|=t,\qquad |x|=r<1,\qquad q=xuv/p.
\]

In particular, \(|q|=rt<t\), uniformly in all four phases. Write

\[
M_N(r;t)=
\sup_{\substack{|x|=r\\|u|=|v|=|p|=t}}
|I_N(x,u,v,p)|.
\tag{3}
\]

Every supremum in this note is taken after the complete gauge integral. It is not the modulus of the original integrand.

The [projected wrapping theorem](giant-graviton-assembly.md) and [rank convolution](projected-wrapping-pressure.md) give

\[
\widetilde{\mathcal G}_{N,k}
=\sum_{d=0}^{N}Q_{d,k}(x)I_{N-d},
\tag{4}
\]
\[
Q_{d,k}(x)=
\frac{(-1)^{d+k}x^{k(k+1)/2}}
{(x;x)_\infty(x;x)_k}
e_d\!\left(\{1,x,x^2,\ldots\}\setminus\{x^k\}\right).
\tag{5}
\]

The algebraic endpoints are \(I_0=(1-x)e^{-G_{\rm phys}}\) and \(I_1=1\), where

\[
g_m=(1-x^m)h_m,\qquad
G_{\rm phys}=\sum_{m\ge1}\frac{g_m}{m}.
\]

The identically zero partition-length blocks have already been summed before (4). No continued smaller-rank brane contour is substituted for a projected term.

The companion [dual-source note](wrapping-dual-source.md) supplies the complete product bounds below and the upper-pressure equivalence of the wrapping norm. The [rank-bootstrap note](wrapping-rank-bootstrap.md) evaluates the fixed-regulator artifact on an exact physical full-source ray.

## Regulator transfer for the complete signed pressure

Normalize only the finite scalar vacuum:

\[
P_N=D_N(x)I_N,\qquad
D_N(x)=\prod_{j=2}^{N}(1-x^j).
\tag{6}
\]

The proved [scalar analytic-disk theorem](scalar-uniformity-cover.md), equations (5)–(13), gives

\[
R_N=e^{c/N},\qquad c=\frac14\log(1/t),
\tag{7}
\]
\[
\sup_{\substack{|x|\le R_N\\|u|=|v|=|p|=t}}
\log(1+|P_N|)
\le nA_N,
\qquad
A_N=2G(\sqrt t)+O_t(\log N/N),
\tag{8}
\]
\[
G(t)=\sum_{m\ge1}
\frac{4t^m+2t^{2m}}{m(1-t^m)^2}.
\tag{9}
\]

Here \(P_N\) is holomorphic on a neighborhood of the indicated scalar disk, uniformly on the entire transverse torus. This uses the complete signed scalar-string sum. The original index itself is not continued through scalar poles.

Define

\[
F_N(r)=
\log\sup_{\substack{|x|=r\\|u|=|v|=|p|=t}}|P_N|.
\]

The constant transverse Fourier coefficient of \(P_N\) is exactly one, so \(F_N(r)\ge0\). The maximum principle makes \(F_N\) nondecreasing in \(r\), and the three-circle theorem makes it convex in \(\log r\). Taking the supremum over transverse phases preserves both properties.

For \(\tau_N\ge\tau>0\), interpolate between \(\rho_N=e^{-\tau_N/n}\) and \(R_N\), evaluating at \(r_{\tau,N}=e^{-\tau/n}\). The exact outer-boundary weight is

\[
\omega_N=\frac{\tau_N-\tau}{cN+\tau_N}.
\]

Equations (8) and \(F_N(\rho_N)\ge0\) therefore give

\[
\boxed{
0\le F_N(r_{\tau,N})-F_N(\rho_N)
\le nA_N\frac{\tau_N-\tau}{cN+\tau_N}.}
\tag{10}
\]

For \(\tau\le\tau_N=o(N)\), both \(D_N\) and \(D_N^{-1}\) have logarithmic cost \(O_{\tau}(N\log N)\) on the two circles. Indeed,

\[
(1-\rho_N)^{N-1}\le |D_N(x)|\le2^{N-1},
\]

and \(1-\rho_N\ge1-e^{-\tau/n}\). Consequently

\[
\boxed{
\frac1n\log(1+M_N(r_{\tau,N};t))
-
\frac1n\log(1+M_N(\rho_N;t))
\longrightarrow0.}
\tag{11}
\]

The conclusion holds for every fixed \(t<1\), including the two small-radius targets, and for both lower and upper limiting pressure. It permits \(\tau_N=N^a\), \(0<a<1\), or \(\tau_N=N/\log N\). It is a statement about the full scalar supremum; it does not assert pointwise invariance at a selected scalar phase.

The original coefficient extraction also stays legal. Its scalar Cauchy weight at \(a_1=O(n)\) is

\[
\rho_N^{-a_1}=\exp(\tau_Na_1/n),
\]

whose logarithm divided by \(n\) tends to zero. Hence the conditional entropy inequality

\[
s_+(\alpha)\le
(-\log t)(\alpha_2+\alpha_3+\alpha_4)
+\limsup_N n^{-1}\log(1+M_N(\rho_N;t))
\tag{12}
\]

has exactly the original order of rank and window limits. Neither (11) nor (12) evaluates the last pressure.

## Entire wrapping-kernel norm

Let \(r=|x|=e^{-\delta}\). The coefficient signs in (5) imply

\[
|Q_{d,k}(x)|
\le
\frac{r^{k(k+1)/2}}
{(r;r)_\infty(r;r)_k}
e_d\!\left(\{1,r,r^2,\ldots\}\setminus\{r^k\}\right).
\tag{13}
\]

Summing over all \(d\ge0\) uses the exact elementary-symmetric generating product

\[
\sum_{d\ge0}e_d\!\left(\{1,r,r^2,\ldots\}\setminus\{r^k\}\right)
=\frac{2(-r;r)_\infty}{1+r^k}.
\]

Euler's identity then gives

\[
\begin{aligned}
\sum_{d,k\ge0}|Q_{d,k}(x)|
&\le
\frac{2(-r;r)_\infty}{(r;r)_\infty}
\sum_{k\ge0}\frac{r^{k(k+1)/2}}{(r;r)_k}\\
&=
\frac{2(-r;r)_\infty^2}{(r;r)_\infty}.
\end{aligned}
\tag{14}
\]

The omitted factor \((1+r^k)^{-1}\) only decreases the sum. For decreasing positive functions, comparison with their integrals yields

\[
\log(-r;r)_\infty\le\frac{\pi^2}{12\delta},
\qquad
\log(r;r)_\infty^{-1}\le\frac{\pi^2}{6\delta}.
\]

Thus

\[
\boxed{
\sum_{d,k\ge0}|Q_{d,k}(x)|
\le2\exp\!\left(\frac{\pi^2}{3\delta}\right).}
\tag{15}
\]

This estimate includes every wrapping number, every rank deficit, and every scalar phase. In particular, (4) is normally summable in \(k\) on each fixed interior physical torus. Its sum agrees with the original coefficientwise completion, because the cardinal identities give

\[
\sum_{k\ge0}Q_{d,k}(x)=\delta_{d0}.
\]

At (1), the logarithm of the right side of (15), divided by \(n\), is at most \(\pi^2/(3\tau_N)+o(1)\), which tends to zero.

## Complete stable contribution

The exact stable index retains the full physical source:

\[
I_\infty
=\operatorname{PE}[-f]\prod_{m\ge1}(1-f_m)^{-1}.
\]

Using \(1-f_m=(1-x^m)(1-u^m)(1-v^m)/[(1-p^m)(1-q^m)]\), it factorizes as

\[
I_\infty=
\frac{1-x}{(x;x)_\infty}\,
e^{-G_{\rm phys}}\,
\prod_{m\ge1}
\frac{(1-p^m)(1-q^m)}{(1-u^m)(1-v^m)}.
\tag{16}
\]

The source satisfies

\[
\sum_{m\ge1}\frac{|g_m|}{m}\le2G(t).
\tag{17}
\]

Every non-scalar product in (16) is uniformly bounded on the whole transverse torus, because \(|q|\le t<1\). Therefore there is a finite \(C_t\), independent of rank, scalar phase, and \(\delta\), such that

\[
\boxed{\sup |I_\infty|
\le C_t\exp\!\left(\frac{\pi^2}{6\delta}\right).}
\tag{18}
\]

For any complete nonzero wrapping selection \(\mathcal K_N\), the exact [middle-band subtraction](middle-wrapping-assembly.md) is

\[
\sum_{k\in\mathcal K_N}\widetilde{\mathcal G}_{N,k}
=
\sum_{k\in\mathcal K_N}\sum_{d=0}^{N}
Q_{d,k}(I_{N-d}-I_\infty)
-I_\infty\sum_{k\in\mathcal K_N}\sum_{d>N}Q_{d,k}.
\tag{19}
\]

The last term, with all its signs retained, is bounded by

\[
2C_t\exp\!\left(\frac{\pi^2}{2\delta}\right).
\tag{20}
\]

Thus the complete stable contribution and every such boundary correction have zero added-one raw pressure at the regulator (1). Their previously established local and Gaussian bounds are unchanged. The new statement concerns the full raw torus norm and uses the new regulator essentially.

## Exponentially accurate finite wrapping head

The complete kernel also has an explicit infinite-tail bound. Dropping the denominator factor \(1+r^k\) and using \((r;r)_k\ge(r;r)_\infty\) in the previous calculation gives

\[
\begin{aligned}
\sum_{d\ge0,\ k\ge K}|Q_{d,k}(x)|
&\le
\frac{2(-r;r)_\infty}{(r;r)_\infty^2}
\sum_{k\ge K}r^{k(k+1)/2}\\
&\le
\frac{2\exp[5\pi^2/(12\delta)-\delta K(K+1)/2]}
{1-e^{-\delta(K+1)}}.
\end{aligned}
\tag{21}
\]

No physical source has been estimated in this step.

For the source, a crude uniform rank bound is sufficient. Separate the scalar reference \(x^m\) from \(g_m\), take the modulus only for this upper bound, and integrate the positive scalar reference at radius \(r\). The exact pure-scalar integral and (17) give, for every \(2\le j\le N\),

\[
M_j(r;t)
\le
\frac{2}{(r;r)_j}
\exp[2G(t)(j^2+1)].
\tag{22}
\]

The endpoint ranks zero and one satisfy the same coarse estimate. At \(r=\rho_N\), \((r;r)_j\ge(1-r)^j\), and hence

\[
\max_{0\le j\le N}\log(1+M_j(\rho_N;t))
\le2G(t)n+O_{t,\tau}(N\log N).
\tag{23}
\]

Set

\[
L_t=2\sqrt{G(t)+1},\qquad
K_N=\left\lceil L_t\,\frac{n}{\sqrt{\tau_N}}\right\rceil.
\tag{24}
\]

Here \(\delta_NK_N\to\infty\), while \(1/\delta_N=n/\tau_N=o(n)\). Combining (4), (21), and (23) proves

\[
\boxed{
\sup_{\substack{|x|=\rho_N\\|u|=|v|=|p|=t}}
\left|\sum_{k\ge K_N}\widetilde{\mathcal G}_{N,k}\right|
\le
\exp[-2n+o(n)].}
\tag{25}
\]

The stronger bound with the sum of the individual sup norms also follows from the same argument. Therefore the finite head

\[
\mathcal H_N=\sum_{0\le k<K_N}\widetilde{\mathcal G}_{N,k}
\tag{26}
\]

has both the same lower and the same upper complete pressure as the original index. This follows directly from the two triangle inequalities, (25), and then (11). The head keeps the full independent transverse fugacities, every physical source mode, and the complete \(SU(N)\) factor.

At both proposed radii \(t=2/9\) and \(t=1/4\), the companion proof uses \(G(t)\le8/3\). A concrete common choice is \(\tau_N=\sqrt N\) and \(K_N=\lceil4N^{7/4}\rceil\); its omitted full-source tail has upper rate at most \(2G(t)-8\le-8/3\).

## What fails at the original fixed regulator

The distinction between a local coefficient bound and a raw torus bound is real. The companion [rank-bootstrap calculation](wrapping-rank-bootstrap.md) uses the legal full-source point

\[
x=r_N=e^{-\tau/n},\qquad u=v=p=t,\qquad q=r_Nt.
\tag{27}
\]

At this point,

\[
h_m=\frac{t^m(1-r_N^m)}{1-r_N^mt^m},
\qquad
g_m=\frac{t^m(1-r_N^m)^2}{1-r_N^mt^m}.
\]

The finite normalized index satisfies \(D_NI_N=1+O_{t,\tau}(N^{-2})\), so the actual index has zero quadratic pressure. Nevertheless,

\[
\lim_N n^{-1}\log|I_\infty|
=
\lim_N n^{-1}\log|I_N-I_\infty|
=\frac{\pi^2}{6\tau}.
\tag{28}
\]

Multiplying by the finite scalar normalization \(D_N\) does not remove this fixed-\(\tau\) rate.

The same calculation proves that every projected wrapping partial sum through \(K_N=o(n)\), and its complementary signed tail, has rate \(\pi^2/(6\tau)\) at (27), whereas the complete sum has rate zero. The total variation of all projected wrapping terms has rate

\[
\frac{\pi^2}{4\tau},
\tag{29}
\]

with dominant wrapping numbers \(k/n\to(\log2)/\tau\). A finite scalar-vacuum subtraction removes the vacuum after complete Euler assembly, but its separate zero-wrapping source correction still has the rate in (28).

These are exact signed contributions of the original projected expansion, not index deconfinement. All displayed artifact rates scale as \(1/\tau\). They therefore do not obstruct a proof using arbitrarily large fixed \(\tau\), and (1)–(25) show how to remove their entire quadratic cost constructively.

## Upper-pressure equivalence and remaining diagonal term

There is a useful additional consequence of the complete kernel norm. At the regulator (1),

\[
\sum_{k\ge0}
\sup_{\substack{|x|=\rho_N\\|u|=|v|=|p|=t}}
|\widetilde{\mathcal G}_{N,k}|
\le
2e^{\pi^2/(3\delta_N)}
\max_{0\le j\le N}M_j(\rho_N;t).
\tag{30}
\]

The [dual-source note](wrapping-dual-source.md) proves that the cumulative-rank norm on the right has the same upper limiting \(N^2\) pressure as the original single-rank index. For \(j\ge\varepsilon N\), scalar maximum-modulus comparison bounds it by the fixed-regulator rank-\(j\) pressure; for \(j<\varepsilon N\), (22) gives upper rate at most \(2G(t)\varepsilon^2\). Taking the rank limit and then \(\varepsilon\downarrow0\) proves the claim. Consequently (30), together with the exact wrapping sum, gives equality of the original upper pressure and the upper pressure of the complete sum of projected-sector sup norms.

This statement does not identify their lower limiting pressures: the cumulative-rank envelope may remove rank subsequence behavior.

Most importantly, (30) is not a contraction. If \(\Delta_N=I_N-I_\infty\), its zero-wrapping term contains

\[
\boxed{
Q_{0,0}\Delta_N
=\frac{\Delta_N}{(x;x)_\infty}.}
\tag{31}
\]

The other terms carry the same defect through positive scalar shifts. Summing every wrapping number returns

\[
\sum_{k\ge0}\sum_{d=0}^{N}Q_{d,k}\Delta_{N-d}
=\Delta_N,
\tag{32}
\]

for any rank sequence. Thus a small logarithm of the transport norm, a subquadratic stable source, and a finite wrapping head still leave the actual signed finite-rank source amplitude to estimate.

The new reduction allows that estimate to be pursued with stronger radial damping and without artificial scalar wrapping pressure. No bound below the small-radius gravitational tolerance has yet been obtained.
