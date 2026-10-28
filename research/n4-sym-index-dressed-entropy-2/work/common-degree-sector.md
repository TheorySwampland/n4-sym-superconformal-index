# Common degree sector on the phase and gauge torus

Date: 2026-10-28. Fourth analytic batch. Complete same-contour upper bound, awaiting independent review. The benchmark coefficient entropy and the universal proposition remain unresolved. The full entry and current report were reread. No numerical scan, report edit, or independent review was performed.

## Result

Use the original physical torus

\[
|x|=r_N=e^{-\tau/N^2},\qquad
|u|=|v|=|p|=\frac12,\qquad q=xuv/p,
\quad\tau>0.
\tag{1}
\]

For any measurable selection in the joint four-phase and unitary gauge variables, the complete Hall–Littlewood degree sector

\[
D\le\frac25N^2
\]

has benchmark coefficient upper rate at most

\[
\boxed{E_D=8\log2+\frac{83}{189}<6.04
<S_*:=\frac{\pi\sqrt{15}}2.}
\tag{2}
\]

The estimate remains valid after any selection of complete regular-source insertion orders. Conversely, the complete insertion sector

\[
r\le\frac1{10}N^2
\]

has upper rate below \(73/15\), even after any selection of degree blocks and any joint phase/gauge cut. Thus their overlap is controlled on this same torus. Here \(r\) counts insertions of the full regular adjoint source, including its SU subtraction; it is not an original charge.

The corresponding whole four-charge Gaussian error has upper rate below \(6.063<S_*\) for every fixed \(\kappa\ge16\). These are bounds on actual restricted Cauchy integrals, rather than a restriction inferred from the coefficient norm of a globally integrated shape sum.

## Exact marker and shape identity

Put \(n=N^2\) and \(p_m(U)=\operatorname{Tr}U^m\). Retain the exact physical decomposition

\[
f_m=x^m+g_m,\qquad
g_m=(1-x^m)h_m,
\qquad
h_m=1-\frac{(1-u^m)(1-v^m)}{(1-p^m)(1-q^m)},
\]
\[
G=\sum_{m\ge1}\frac{g_m}{m},\qquad
S_N(x,U)=\exp\left(\sum_{m\ge1}\frac{x^m}{m}|p_m(U)|^2\right).
\tag{3}
\]

The scalar U density \(S_N\) is a complex density, not a probability measure. Introduce the auxiliary degree marker \(z\) by

\[
\boxed{
I_N^{\mathrm{deg}}(z)
=(1-x)e^{-G}\int_{SU(N)}S_N(x,U)
\exp\left(\sum_{m\ge1}\frac{z^m g_m}{m}|p_m(U)|^2\right)dU.}
\tag{4}
\]

The whole factor \(e^{-G}\) remains unmarked in \(z\). Marking the SU singlet by \(z^m\) as well would define a different degree projection. At \(z=1\), (4) is exactly the original index, because

\[
(1-x)=\exp\left(-\sum_{m\ge1}\frac{x^m}{m}\right).
\]

The finite Hall–Littlewood trace identity, with the conventions in [fifth-root-nonresonant.md](fifth-root-nonresonant.md), gives

\[
\boxed{[z^D]I_N^{\mathrm{deg}}(z)
=\sum_{\substack{|\lambda|=D\\\ell(\lambda)\le N}}
\mathcal J_{N,\lambda}.}
\tag{5}
\]

One can see the degree assignment before gauge integration. The Hall–Littlewood Cauchy identity gives, degree by degree,

\[
\exp\left(\sum_{m\ge1}\frac{z^m g_m}{m}
p_m(U)p_m(U^{-1})\right)
=\sum_\lambda z^{|\lambda|}
(\mathcal T_hP_\lambda)(U;x)Q_\lambda(U^{-1};x),
\tag{6}
\]

where \(\mathcal T_hp_m=h_mp_m\). Integrating against the complete scalar density selects the diagonal Hall–Littlewood coefficient and its finite-rank norm, producing

\[
\mathcal J_{N,\lambda}
=\frac{1-x}{(x;x)_{N-\ell(\lambda)}}e^{-G}
[P_\lambda]\mathcal T_hP_\lambda.
\]

Equation (5) only uses finite-dimensional identities at each fixed \(D\). It does not assume absolute convergence of the ungrouped individual shape trace at these activities, nor positivity of a Hall–Littlewood form with nonreal parameter. The absolute convergence of the completed degree blocks follows below from the original exponential integrand.

A joint gauge cut can destroy Hall–Littlewood orthogonality. The canonical restricted degree block in this note is therefore defined by (4) or (6) before the cut, not by assigning a new diagonal shape trace to the restricted gauge measure. The bound concerns complete degree blocks, not arbitrary individual shape subfamilies within a degree.

## Complete insertion marker

To make the insertion overlap explicit, introduce a second marker \(w\) and define

\[
\mathcal B_N(w,z;\theta,U)
=e^{-wG}\exp\left(w\sum_{m\ge1}
\frac{z^m g_m}{m}|p_m(U)|^2\right)
=\sum_{r,D\ge0}B_{N,r,D}(\theta,U)w^rz^D.
\tag{7}
\]

The fugacity phase is \(\theta\in\mathbb T^4\), with the balance relation in (1) always imposed. At \(w=1\), (7) is exactly the degree-marked regular factor in (4). At \(z=1\),

\[
\mathcal B_N(w,1)
=\exp\left(w\sum_{m\ge1}\frac{g_m}{m}
\bigl(|p_m(U)|^2-1\bigr)\right).
\tag{8}
\]

Thus \(w\) counts complete regular-source insertions once each, without an Adams substitution of \(w\), including the singlet term. In contrast, the degree marker is explicitly \(z^m\).

For fixed \((r,D)\), a useful exact coefficient formula is

\[
B_{N,r,D}
=\sum_{j=0}^{r}\frac{(-G)^j}{j!}
\sum_{\substack{\nu\vdash D\\\ell(\nu)=r-j}}
\prod_{m\ge1}
\frac{\bigl(g_m|p_m(U)|^2/m\bigr)^{\nu_m}}{\nu_m!}.
\tag{9}
\]

The inner sum is finite. The full \(G\), rather than a truncated collection of singlet modes, remains in every term. Summing (9) over \(r\) recovers \(e^{-G}\) times the degree coefficient of the trace exponential.

## Uniform convergence and physical source majorant

The complete physical coefficient norm derived in [fifth-root-nonresonant.md](fifth-root-nonresonant.md), equation (6), supplies

\[
|g_m|\le\mathcal G(2^{-m}),\qquad
\mathcal G(s)=\frac{8s-2s^2}{(1-s)^2}.
\tag{10}
\]

This bound is uniform in every phase on (1), including the dependent \(q\) phase and its smaller radius \(r_N/2\). In particular,

\[
\mathcal G(1/2)=14,
\qquad
\mathcal G(2^{-m})\le\frac{40}{3}\,2^{-m}\quad(m\ge2).
\tag{11}
\]

Define

\[
C_0=14+\frac{40}{3}\sum_{m\ge2}\frac{2^{-m}}m
=14+\frac{40}{3}\left(\log2-\frac12\right)
<\frac{50}{3}.
\tag{12}
\]

Then \(|G|\le C_0\), uniformly in rank and phase. For each finite rank, the scalar series in (3) converges absolutely because \(|x|=r_N<1\). The regular series in (7) converges absolutely and uniformly in phase and unitary \(U\) on every compact set \(|z|<2\), with \(w\) in an arbitrary fixed compact set. Therefore the marker coefficients, gauge integral, phase integral, and the relevant absolutely convergent marker sums can be interchanged.

More quantitatively, for \(v\ge0\), \(0\le\rho<2\), put

\[
A_\rho=\sum_{m\ge1}\frac{\rho^m\mathcal G(2^{-m})}{m}.
\]

The coefficientwise absolute majorant of (7) gives the complete bivariate estimate

\[
\boxed{
\sum_{r,D\ge0}v^r\rho^D|B_{N,r,D}(\theta,U)|
\le\exp\left(vC_0+
v\sum_{m\ge1}\frac{\rho^m|g_m|}{m}|p_m(U)|^2\right)
\le e^{vC_0+vnA_\rho}.}
\tag{13}
\]

This follows directly by replacing each coefficient of the exponential product by its absolute value. It retains the factorials in (9) and every Adams mode. At \((v,\rho)=(1,1)\), it also proves absolute convergence of the complete double sum in (7), which reconstructs the original integrand.

## Scalar total variation on the same torus

The scalar reference has zero quadratic total-variation pressure uniformly in all scalar phases:

\[
\sup_{|x|=r_N}
\int_{SU(N)}|S_N(x,U)|\,dU
\le\exp B_N,\qquad
B_N=\frac\tau2-N\log(1-r_N)=O_\tau(N\log(N+1)).
\tag{14}
\]

Here is an elementary Haar-smoothing proof. The uncut scalar density is invariant under a central phase, so its normalized SU and U integrals agree. On the eigenvalue circle, for \(0<r<1\),

\[
|1-z|^2\le r^{-1}|1-rz|^2\qquad(|z|=1).
\]

Apply this inequality to the \(N(N-1)/2\) Vandermonde pairs and expand the logarithm of the smoothed pair product. Weyl integration then gives

\[
\int|S_N(x,U)|\,dU
\le\frac{r_N^{-N(N-1)/2}(1-r_N)^{-N}}{N!}
\int_{\mathbb T^N}
\exp\left(\sum_{m\ge1}
\frac{\operatorname{Re}x^m-r_N^m}{m}|p_m|^2\right)d\varphi.
\]

The final exponential is at most one, since \(\operatorname{Re}x^m\le r_N^m\) mode by mode. Dropping the favorable factor \(1/N!\) and using \(-N(N-1)\log r_N/2\le\tau/2\) proves (14). No scalar mode is truncated. An arbitrary gauge cut need not be centrally invariant: its absolute integral is simply bounded by the uncut total variation in (14).

## Arbitrary joint cut and degree selection

Let \(\Gamma_{N,r,D}(\theta,U)\) be any measurable complex masks with

\[
|\Gamma_{N,r,D}|\le1.
\]

They may select arbitrary joint regions in all four physical phases and in \(SU(N)\), depend on rank and on the pair \((r,D)\), and encode arbitrary subfamilies of insertion orders or degree blocks. They are independent of the auxiliary marker values.

For a set of pairs \(\mathcal A_N\), define the actual restricted coefficient array

\[
d_{N,\mathcal A}(a)
=R_N(a)\int_{\mathbb T^4}e^{-ia\cdot\theta}
\int_{SU(N)}(1-x)S_N(x,U)
\sum_{(r,D)\in\mathcal A_N}
\Gamma_{N,r,D}B_{N,r,D}\,dU\,d\theta,
\tag{15}
\]
\[
R_N(a)=r_N^{-a_1}2^{a_2+a_3+a_4},
\]

with normalized phase and Haar measures. The two kinds of restricted array below need not have integer or real coefficients. They are actual parts of the original signed Cauchy integral when the masks describe a partition of its domain and degree/insertion labels.

Suppose first that every selected pair has \(D\le K_N:=\lfloor2n/5\rfloor\), without any restriction on \(r\). Take \(v=1\) and \(\rho=1/32\) in (13). Then

\[
\left|\sum_{(r,D)\in\mathcal A_N}\Gamma_{N,r,D}B_{N,r,D}\right|
\le32^{K_N}e^{C_0+nA_{1/32}}.
\tag{16}
\]

The all-mode constant has the rational enclosure

\[
\begin{aligned}
A_{1/32}
&\le\frac{14}{32}+\frac{40}{3}
\sum_{m\ge2}\frac{(1/64)^m}{m}\\
&\le\frac7{16}+\frac{40}{3}\frac{(1/64)^2}{2(1-1/64)}
=\frac{83}{189}.
\end{aligned}
\tag{17}
\]

Using \(|1-x|\le2\), (14), and (16) in (15) proves the uniform, entire-charge bound

\[
\boxed{
|d_{N,\mathcal A}(a)|
\le2e^{B_N+C_0}
\exp\left[n\frac{83}{189}+K_N\log32
+\frac{\tau a_1}{n}+(a_2+a_3+a_4)\log2\right].}
\tag{18}
\]

No phase or gauge subset needs to have fixed volume, smooth boundary, or a limiting shape for this estimate.

## Low insertion sector on the same domain

Suppose instead that every selected pair has \(r\le R_N^{\mathrm{ins}}:=\lfloor n/10\rfloor\), with arbitrary \(D\). Use \(v=1/100\), \(\rho=1\) in (13), noting \(A_1\le C_0\). Then

\[
\boxed{
|d_{N,\mathcal A}(a)|
\le2e^{B_N+C_0/100}
\exp\left[\frac{nC_0}{100}+R_N^{\mathrm{ins}}\log100
+\frac{\tau a_1}{n}+(a_2+a_3+a_4)\log2\right].}
\tag{19}
\]

The raw quadratic rate is bounded by

\[
\frac{C_0}{100}+\frac1{10}\log100
<\frac16+\frac12=\frac23,
\tag{20}
\]

where \(\log100<5\) follows, for example, from the elementary inequality \(e^{5/2}>10\). The latter already follows from the first five nonnegative terms of its exponential series. This is a complete-source insertion estimate, because the singlet was marked in \(w\) and summed with its exact factorials.

## Original window and Gaussian transfer

For \(H(\alpha)=\alpha_2+\alpha_3+\alpha_4\), (18) gives the original local added-one upper rate

\[
E_D(\alpha)=
\max\left\{0,\frac{83}{189}+2\log2+H(\alpha)\log2\right\}.
\tag{21}
\]

At a fixed nonzero window width, the bound gains at most \(3\epsilon\log2+o(1)\). The number of lattice points in the window is polynomial in \(n\), and the scalar inverse radius only contributes \(\tau a_1/n=O(1)\) there. Thus the original order of rank limit and window limit is respected, through all integer ranks.

At \(\alpha_*=(5,3,3,0)\), equation (21) is (2). The elementary enclosure \(\log2<7/10\) gives

\[
E_D<\frac{28}{5}+\frac{83}{189}<\frac{151}{25}=6.04.
\]

Likewise, (19) gives insertion upper rate

\[
E_r(\alpha_*)<6\log2+\frac23<\frac{73}{15}.
\tag{22}
\]

The same pointwise bounds control the entire Gaussian charge tail. Define

\[
\|d\|_{N,\kappa,\alpha}^2
=\sum_{a\in\mathbb Z^4}|d(a)|^2
\exp\left(-\frac{2\kappa}{n}|a-n\alpha|_2^2\right).
\]

With logarithmic-radius vector \(b_N=(\tau/n,\log2,\log2,\log2)\), completing the square gives the extra normalized cost \(|b_N|^2/(4\kappa)\). The translated Gaussian lattice sum has only polynomial growth in \(n\), uniformly for \(\kappa\ge16\). Therefore

\[
\limsup_N\frac1n\log(1+\|d_{N,\mathcal A}\|_{N,\kappa,\alpha_*})
\le8\log2+\frac{83}{189}
 +\frac{3\log^22}{4\kappa}
<6.063
\tag{23}
\]

for every low-degree selection, and the low-insertion version is below \(4.89\). Indeed,

\[
\frac{3\log^22}{4\kappa}
\le\frac{147}{6400}<0.023\qquad(\kappa\ge16).
\]

Both gaps are certified without approximate entropy evaluation:
\(\pi>157/50\) and \(\sqrt{15}>387/100\) imply
\(S_*>60759/10000=6.0759\).

## Common remainder and overlap

Let \(\Gamma_N(\theta,U)\) be the indicator of any retained joint phase/gauge region on (1). The degree and insertion projectors commute with multiplication by this marker-independent indicator at the integrand level. Define the common remainder by retaining

\[
D>\lfloor2n/5\rfloor,
\qquad r>\lfloor n/10\rfloor,
\]

inside \(\Gamma_N\), using the absolutely convergent double sum (7). Its exact difference from the original array is the sum of:

* The original complete integrand on the complementary joint phase/gauge region.
* The low-degree sector inside \(\Gamma_N\), with every insertion order retained.
* The low-insertion, high-degree sector inside \(\Gamma_N\).

The latter two contributions are controlled by (18) and (19), respectively. Their overlap is removed by the displayed high-degree restriction in the third contribution; alternatively, any inclusion-exclusion overlap is itself covered by both arbitrary-subfamily estimates.

Consequently, any independently proved same-torus exclusion for the first contribution combines with the new degree and insertion exclusions into one exact signed remainder, with error rate equal to at most the maximum of the respective error caps. If that maximum is strictly below \(S_*\), the usual added-one triangle inequality gives the same clipped lower and upper local-rate identities, and hence the same decision equivalence with the benchmark gravitational equality. The Gaussian error obeys the corresponding bound whenever the first contribution does.

This assembly does not transfer an arbitrary individual Hall–Littlewood shape restriction through a gauge cut, does not transfer a bound proved on a different fugacity torus, and does not evaluate the high-degree, high-insertion signed remainder. It supplies precisely the overlap estimate missing when a complete degree projection is intersected with an actual phase/gauge partition on (1).

## Larger complete degree cutoff on the four-fifths torus

The same marker argument also gives a stronger global degree exclusion on a different, explicitly specified torus:

\[
|x|=r_N=e^{-\tau/n},\qquad
|u|=|v|=|p|=\frac45,\qquad q=xuv/p.
\tag{24}
\]

On this torus, arbitrary joint phase/gauge masks and arbitrary insertion-order selections of the complete degree blocks

\[
D\le K_N^{(4/5)}:=\left\lfloor\frac{31}{40}n\right\rfloor
\]

have benchmark coefficient upper rate

\[
\boxed{
E_{4/5}
=6\log\frac54+\frac{31}{40}\log160
 +\frac45+\frac7{10746}
<6.073442<S_*.}
\tag{25}
\]

Their entire Gaussian error has upper rate below \(6.074610<S_*\) for every fixed \(\kappa\ge32\). This is a bound on complete degree blocks; the increased cutoff does not assert the same bound for arbitrary individual Hall–Littlewood shape subfamilies within one degree.

For the proof, use the physical source norm (10) with \(2^{-m}\) replaced by \((4/5)^m\). Its first value is

\[
\mathcal G(4/5)=128.
\]

For \(m\ge2\), the quotient \(\mathcal G(s)/s=(8-2s)/(1-s)^2\) is increasing on \(0\le s<1\). Evaluating it at \(s=(4/5)^2=16/25\) gives

\[
\mathcal G((4/5)^m)\le\frac{1400}{27}(4/5)^m.
\tag{26}
\]

In particular, the complete singlet has a rank-independent absolute bound; one convenient choice is

\[
\sum_{m\ge1}\frac{|g_m|}{m}
\le128+\frac{1400}{27}\frac{(4/5)^2}{2(1-4/5)}
=\frac{5696}{27}=:C_{4/5}.
\tag{27}
\]

Choose the degree marker radius \(\rho=1/160\), with insertion radius \(v=1\). The complete marked activity then satisfies

\[
\begin{aligned}
A_{1/160,4/5}
&\le\frac{128}{160}
 +\frac{1400}{27}\sum_{m\ge2}\frac{(1/200)^m}{m}\\
&\le\frac45+\frac{1400}{27}
\frac{(1/200)^2}{2(1-1/200)}
=\frac45+\frac7{10746}.
\end{aligned}
\tag{28}
\]

Equations (7), (13), and (14) apply on (24) with these new source constants. Thus the entire-charge estimate replacing (18) is

\[
\begin{aligned}
|d_{N,\mathcal A}^{(4/5)}(a)|\le{}&2e^{B_N+C_{4/5}}
\exp\left[n\left(\frac45+\frac7{10746}\right)
+K_N^{(4/5)}\log160\right.\\
&\left.\hspace{24mm}+\frac{\tau a_1}{n}
+(a_2+a_3+a_4)\log\frac54\right].
\end{aligned}
\tag{29}
\]

This proves (25) by the same original-window argument, while Gaussian square completion adds

\[
\frac{3\log^2(5/4)}{4\kappa}.
\tag{30}
\]

The scalar U total variation and its smoothing estimate are unchanged, because only the transverse source radii changed. Every regular and scalar mode, the entire SU factor, and all charge tails are still retained.

## Fixed logarithm certificate

The numerical-looking constants in (25) and (30) have finite rational certificates. For \(0<z<1\), integration of the geometric series gives

\[
\log\frac{1+z}{1-z}
=2\sum_{j\ge0}\frac{z^{2j+1}}{2j+1}
<2\sum_{j=0}^{K-1}\frac{z^{2j+1}}{2j+1}
+\frac{2z^{2K+1}}{(2K+1)(1-z^2)}.
\tag{31}
\]

Taking \(z=1/3\), \(K=3\), and then \(z=1/9\), \(K=1\), yields

\[
\log2<\frac{842}{1215}+\frac1{6804}
=\frac{23581}{34020}<\frac{1733}{2500},
\qquad
\log\frac54<\frac29+\frac1{1080}
=\frac{241}{1080}<\frac{279}{1250}.
\tag{32}
\]

Using the exact identity \(\log160=7\log2+\log(5/4)\), equation (25) is bounded by

\[
E_{4/5}
<\frac{3263260067}{537300000}
<\frac{3036721}{500000}=6.073442.
\tag{33}
\]

For \(\kappa\ge32\), the Gaussian increment is bounded by

\[
\frac{3(279/1250)^2}{128}
=\frac{233523}{200000000}<\frac{73}{62500}=0.001168.
\]

Hence the total is below \(6.074610\), which is strictly below the elementary gravitational lower bound \(60759/10000=6.0759\) used after (23). These are finite exact rational computations, checked with \(\texttt{uv run python}\); no radius optimization, phase scan, or finite-rank computation was used.

## Global shape replacement

With no phase/gauge restriction, equation (5) identifies the removed class in (25) with the complete finite shape sum

\[
\sum_{\substack{\ell(\lambda)\le N\\|\lambda|\le31n/40}}
\mathcal J_{N,\lambda}.
\]

This increases the globally removable complete degree cutoff from \(73n/100\) to \(31n/40\). The independent entire-charge permutation-dimension estimate in [fifth-root-nonresonant.md](fifth-root-nonresonant.md), equation (8), applies to every selected shape subfamily. It therefore still removes

\[
\left\{\lambda:\ell(\lambda)\le N,
\quad |\lambda|>31n/40,
\quad M_\lambda\le e^{3n}\right\}
\]

at coefficient and Gaussian rate at most six. Taking the complete low-degree class first and this high-degree subfamily second gives an exact disjoint global removal. The resulting global shape remainder obeys

\[
\boxed{\ell(\lambda)\le N,\qquad
|\lambda|>\frac{31}{40}n,\qquad M_\lambda>e^{3n}.}
\tag{34}
\]

Its coefficient error is below \(6.073442\), and its Gaussian error is below \(6.074610\) for \(\kappa\ge32\), both strictly below \(S_*\). Thus it has the same benchmark decision equivalence as the original array. The earlier fixed fifth-root box bound can also be applied to its selected subfamily of degrees at most \(7n/5\), using that theorem's own subfamily estimate and the same torus (24).

The arbitrary-cut conclusion of (29) applies to the complete degree projection. The separate permutation-dimension removal in this paragraph is a global coefficient-array estimate; it is not silently extended to an arbitrary gauge cut. The surviving signed shape sum remains unevaluated.
