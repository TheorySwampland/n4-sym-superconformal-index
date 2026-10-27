# Complex first-mode diagnostic on the physical phase torus

Date: 2026-10-27. Batch 57, baseline `35a9ac0`. The exploration entry and the current report summary were read. The target is the original four-phase exceptional set at chemical scale one, not the closed scale-1.3 cycle. This note supplies controlled finite-rank diagnostics for the pure complex first-mode model at an actual physical phase point. It finds large signed values consistent with a positive competing saddle. It does not establish an all-rank pressure, transfer a pure-model result through the full higher-mode bath, or settle the original coefficient-window statement. The new deductions and numerical error model await separate review.

## Exact model and physical point

Keep probability Haar measure and define

\[
 Z_N^{(1)}(f)=\mathbb E_{U(N)}e^{f|\operatorname{Tr}U|^2}.
\tag{1}
\]

The same expectation on \(SU(N)\) agrees, since the insertion is invariant under common eigenvalue rotation. This is a pure-mode diagnostic; its definition includes neither the higher-mode bath nor the physical singlet-removal factor.

The following point lies on the actual balanced four-phase torus at \(c=1\):

\[
 \begin{gathered}
 p=\exp\left(-\frac1{17}-\frac{i}{10}\right),\qquad
 x_1=x_2=x_3=\exp\left(-1+\frac{17i}{10}\right),\\
 q=\frac{x_1x_2x_3}{p}
   =\exp\left(-\frac{50}{17}+\frac{26i}{5}\right),\qquad
 f=1-\frac{(1-x_1)^3}{(1-p)(1-q)}.
 \end{gathered}
\tag{2}
\]

All phases in (2) are specified exactly in radians. The equal chiral phases choose one allowed point; they do not replace the original four-dimensional torus by an equal-flavor norm. Outward complex arithmetic gives

\[
 f=6.641777178200017953\ldots
   +11.050407155083825914\ldots i.
\tag{3}
\]

In particular this point belongs strictly to the actual exceptional set \(\mathcal E_1=\{\operatorname{Re}f_1>1\}\). The full image is studied independently in [the image-hull theorem](physical-first-mode-image-hull-57.md); its sampled optimization is not used to certify (2) or any value below.

## Exact integral with a complete tail

The [complex first-mode contour note](complex-first-mode-contour-57.md) proves the exact finite-rank identity

\[
 \begin{aligned}
 D_N(g)&=\det[I_{j-k}(Ng)]_{j,k=0}^{N-1}
 =\mathbb E_{U(N)}
   e^{(Ng/2)(\operatorname{Tr}U+\overline{\operatorname{Tr}U})},\\
 Z_N^{(1)}(f)&=\frac{N^2f}{2}\int_0^\infty
 x e^{-N^2fx^2/4}D_N(fx)\,dx,
 \qquad a:=\operatorname{Re}f>0.
 \end{aligned}
\tag{4}
\]

This entire determinant integral follows from the original Haar integral by the exact Hubbard–Stratonovich transform. It is not an integral assigned to a proposed saddle. Its compact part retains the complex phase of both the Gaussian and the determinant.

For every \(L>4\), the omitted infinite tail obeys

\[
 \left|Z_N^{(1)}(f)
 -\frac{N^2f}{2}\int_0^L
 x e^{-N^2fx^2/4}D_N(fx)\,dx\right|
 \le T_{N,L}:=
 \frac{|f|}{a}\frac{L}{L-2}
 \exp\left[-\frac{N^2aL(L-4)}4\right].
\tag{5}
\]

The proof uses \(|D_N(fx)|\le e^{N^2ax}\) and integrates the resulting Gaussian tail exactly after bounding \(x\le[L/(L-2)](x-2)\). Thus (5) is valid at every rank and includes the original tail of (4), independently of any asymptotic matrix-phase selection.

## Outward finite-rank result

The [diagnostic driver](complex-first-mode-toeplitz-diagnostic-57.py) evaluates the exact physical source (2) with Arb complex balls, encloses the compact integral in (4), and adds (5). The successful recorded enclosures are

| Rank \(N\) | Enclosure of \(N^{-2}\log|Z_N^{(1)}(f)|\) | Tail upper bound | Recorded data |
| --- | --- | --- | --- |
| 4 | \(4.4972179659886\pm4.62\times10^{-14}\) | \(1.021\times10^{-138}\) | [rank four](complex-first-mode-toeplitz-strong-n4-panel-57.json) |
| 8 | \(4.33622422040294763605\pm6.57\times10^{-21}\) | \(4.392\times10^{-554}\) | [rank eight](complex-first-mode-toeplitz-strong-n8-haar-57.json) |

Both enclosures exclude zero for the complete complex integral. They are rigorous finite-rank statements in the stated interval-arithmetic error model. They are not a fit, a Monte Carlo estimate, or an evaluation of only a local saddle contribution.

The compact cutoff is \(L=6\). The rank-four run used 384-bit arithmetic and 48 initial panels, with 18,129 integrand evaluations in approximately 4.4 seconds. The rank-eight run used 768-bit arithmetic and 96 initial panels, with 24,306 evaluations in approximately 21.7 seconds. Each numerical run used one computation thread.

The quadrature callback is entire in its integration variable. At actual quadrature nodes it evaluates the full complex Toeplitz determinant. For analytic bounding balls, directly substituting a wide argument into every determinant entry can lose the correlation between entries. The final driver instead uses an exact Haar bound. If a complex ball for \(x\) gives \(|\operatorname{Re}(fx)|\le R\), then

\[
 |D_N(fx)|\le D_N(R).
\tag{6}
\]

The right side is evaluated at one real point with outward arithmetic. Monotonicity follows either from its rotation-averaged Bessel series with nonnegative coefficients or directly from the positive Haar source representation. The callback multiplies this by the complete interval bounds for the prefactor and Gaussian. This bounds the analytic function on the entire ball while leaving the signed node evaluations intact. If a numerical bound for \(D_N(R)\) is unavailable, the driver falls back to \(e^{N^2R}\).

The initial unpartitioned rank-four attempt and the initial rank-eight attempt with direct interval determinants failed to exclude zero; their saved data are [the first rank-four attempt](complex-first-mode-toeplitz-strong-n4-57.json) and [the first rank-eight attempt](complex-first-mode-toeplitz-strong-n8-57.json). Those are enclosure failures. Neither is evidence of vanishing or growth of the actual integral. The successful values above use the same exact model and tail formula.

Two subsequent rank-twelve attempts also failed to exclude zero: [144 initial panels](complex-first-mode-toeplitz-strong-n12-57.json) and [288 initial panels](complex-first-mode-toeplitz-strong-n12-fine-57.json), both at 1024-bit precision. Their analytic tail bound is already below \(2.322\times10^{-1246}\); the unresolved numerical width lies in the compact determinant quadrature. No rank-twelve value or extrapolated rate is claimed. These attempts took approximately 104 and 205 seconds respectively on one thread, and all numerical processes have finished.

## Competing saddle and its limitation

The gapped Gross–Witten branch of the auxiliary determinant gives the formal saddle

\[
 g_+=f+\sqrt{f(f-1)},\qquad
 S_+(f)=\frac{g_+-1-\log g_+}{2},
\tag{7}
\]

with branches continued from real \(f>1\). At (2),

\[
 \begin{aligned}
 g_+&=12.778754937215784090\ldots
       +22.109456273390671323\ldots i,\\
 \operatorname{Re}S_+(f)&=4.269318543410152622\ldots>4.
 \end{aligned}
\tag{8}
\]

The two exact signed values approach this positive candidate from above. This is evidence against an attempted uniform suppression of the pure first mode on the whole physical exceptional image. It does not prove convergence to (8), or any all-integer-rank positive lower rate at this point.

The [contour note](complex-first-mode-contour-57.md) records the precise remaining obligations: a uniform complex asymptotic for the actual determinant on an admissible deformed contour, matrix-phase selection, the original contour's saddle incidence, and control of the endpoint and every competing contribution. These obligations are substantive even when (8) is strongly positive. The related [delayed-deconfinement analysis](https://arxiv.org/abs/2008.04950) motivates this saddle diagnostic but does not supply a complete complex thimble enumeration that can be inserted as an all-rank theorem here.

There is also an exact obstruction to a broad class of proposed upper bounds. If the only determinant input is \(|D_N(x+iy)|\le D_N(x)\), the corresponding large-rank envelope for \(f=a+ib\), \(a>0\), is

\[
 G(|x|)-\operatorname{Re}\frac{(x+iy)^2}{4f}
 =G(|x|)-\frac{x^2}{4a}
  +\frac{a}{4|f|^2}\left(y-\frac ba x\right)^2,
\tag{9}
\]

where \(G\) is the exact real Gross–Witten pressure. Every admissible contour from zero to a Gaussian decay sector crosses all positive or all negative real coordinates. Consequently even arbitrary curved contours have minimum possible maximal envelope

\[
 P_1(a)=\frac{g_a-1-\log g_a}{2}>0,
 \qquad g_a=a+\sqrt{a(a-1)},\quad a>1.
\tag{10}
\]

The ray \(g=fx\) attains this envelope. Thus auxiliary-contour deformation together with a positive Haar determinant bound cannot improve the leading estimate \(|Z_N^{(1)}(f)|\le Z_N^{(1)}(a)\). Any useful reduction below it must retain cancellation within the complex determinant. The companion note supplies one local Borodin–Okounkov bound that does so, but it does not reach the entire macroscopic contour.

## Full-bath interface and original target

For the original index at the same phases,

\[
 \mathcal I_N=\mathcal C^{-1}\,
 \mathbb E_{U(N)}\exp\left(
 f_1|\operatorname{Tr}U|^2+
 \sum_{m\ge2}\frac{f_m}{m}|\operatorname{Tr}U^m|^2\right).
\tag{11}
\]

The [stable-bath theorem](one-nome-phase-torus-stable-bath-56.md) gives a uniform higher-mode gap and bounded variation before the unstable first-mode weight is inserted. It does not identify the conditional bath with a rank-independent constant at \(|\operatorname{Tr}U|\asymp N\). On such configurations individual higher traces can also be of order \(N\), so the retained bath can change the leading quadratic action and its cancellation. The small-trace Gaussian density theorem has an absolute error that cannot simply be integrated against the unstable weight.

Accordingly, the finite-rank values in the table do not contradict a possible full-index upper bound on \(\mathcal E_1\), and no pure-model pressure is transferred to (11). The original fixed-charge test still requires an actual upper bound for the full exceptional-set \(L^2\) norm below its gravitational lower target. The present diagnostic shows why eliminating the bath and declaring first-mode confinement is not a justified route to that bound.

The [new gravitational pressure theorem](gravitational-canonical-pressure-57.md) strengthens that target: the universal claim requires rate greater than \(0.30682646\), and a separate explicit fixed interior charge already requires \(0.300503782619386\ldots>3/10\). The positive candidate (8) and the finite-rank table are far above these numbers, but concern only (1). They locate an obstruction to a proposed pure-mode strategy, not a contradiction of the original full-index claim.

The subsequent [fixed-modulus canonical synthesis](strict-modulus-canonical-equivalence-57.md) supplies the matching conditional upper bound using the existing charge-tail and facet estimates. Thus the universal claim would force the full-index canonical rate below \(0.306827\) as well. A proved full-index lower rate above that value would also refute the universal statement; the present pure-model finite-rank data do not provide it.
