# A signed cloud fiber at the triangular core

Date: 2026-10-20. For the actual physical primitive, a quantile discretization of the triangular core admits a cloud-center circle only \(O(N^{-1})\) away from its nearest divisor, while its complete signed five-string cloud fiber is still a positive explicit factor times \(1+O(N^{-1})\). This improves the generic shrinking-collar estimate, which required \(N\eta_N\to\infty\). The improvement comes from summing the radial layers of the physical divisors before estimating the source.

The statement is about a specified cloud fiber with the core held fixed, excluding the core's own pair factor. Some quantile discretizations can meet internal vector-zero divisors; no nonzero core weight is assumed. The theorem does not assign this fiber to the original integration cycle, discard residues when changing the center radius, or pass a relative estimate through a cancelling core integral. The new deductions await independent review.

## Physical core and center circle

Use

$$
\beta=\frac{\pi}{\sqrt{15}},\qquad
p=e^{-\beta-i\pi/5},\qquad
t=e^{-\delta+2\pi i/5},\qquad
v=p e^{4\pi i/5+\delta/2},\qquad
R=t^5=e^{-5\delta},\qquad
\delta=\frac{\beta}{N^2}.
\tag{1}
$$

Let \(1\le K\le N\), and choose the triangular quantiles \(s_j\) by

$$
\int_{-1}^{s_j}(1-|s|)\,ds=\frac{j-\tfrac12}{K},
\qquad
z_j=p^{s_j},
\qquad 1\le j\le K.
\tag{2}
$$

The density is at most one. Consequently

$$
s_{j+1}-s_j\ge\frac1K,\qquad
s_1=-1+\frac1{\sqrt K},\qquad
s_K=1-\frac1{\sqrt K}.
\tag{3}
$$

Set

$$
\rho_K=\exp\left(\frac{\beta}{4K}\right),
\qquad
u_\alpha=\rho_K w_\alpha,\quad |w_\alpha|=1.
\tag{4}
$$

This choice works for both parities. If \(K\) is odd, one quantile is zero and its neighbors are at least \(1/K\) away. If \(K\) is even, the nearest two quantiles are
\(\pm(1-\sqrt{1-1/K})\), whose absolute values are at least \(1/(2K)\). Therefore

$$
\left|\log\rho_K-\log|z_j|\right|
\ge\frac{\beta}{4K}
\quad\text{for every }j.
\tag{5}
$$

All constants below can be chosen uniformly in \(K\le N\), for sufficiently large \(N\).

## Actual divisor layer

The full primitive from [finite-beta-mixed-five-string-cloud.md](finite-beta-mixed-five-string-cloud.md) is

$$
A_\delta(x)=
\frac{1-x}{1-t^{-1}x}
\frac{H_\delta(x)}{H_\delta(t/x)},
$$
$$
H_\delta(x)=
\prod_{k\ge0}
\left[
\frac{(1-p^{k+1}x)^2(1-v^2p^kx)}
{(1-vp^kx)^2(1-p^{k+2}x)}
\right]^{k+1}.
\tag{6}
$$

Extracting only its nearest physical divisors gives the exact factorization

$$
\boxed{
A_\delta(x)=
\frac{1-x}{1-x/t}
\left(\frac{1-px}{1-vx}\right)^2
\left(\frac{1-tv/x}{1-tp/x}\right)^2
G_\delta(x).}
\tag{7}
$$

Here \(G_\delta\) has a single-valued analytic logarithm, uniformly bounded on each fixed closed subannulus of
\(e^{-3\beta/2}<|x|<e^{3\beta/2}\), for all sufficiently small \(\delta\). Indeed, after removing \((1-px)^2/(1-vx)^2\), the remaining factors of \(H_\delta\) have their first zeros and poles at modulus at least \(e^{2\beta-O(\delta)}\). The remaining infinite product and its logarithm converge normally there. Thus (7) retains every higher mode.

The six primitive anchor families in the cloud variable are

$$
\begin{array}{c|c|c}
\text{anchor}&\text{order}&\log|\text{anchor}/z_j|\\ \hline
z_j&+1&0\\
tz_j&-1&-\delta\\
p^{-1}z_j&+2&\beta\\
v^{-1}z_j&-2&\beta-\delta/2\\
tvz_j&+2&-\beta-\delta/2\\
tpz_j&-2&-\beta-\delta .
\end{array}
\tag{8}
$$

Positive order denotes a zero. Each family has radial spacing at least \(\beta/K\), by (3). The scalar anchors have distance at least \(\beta/(4K)-\delta\) from the circle (4). The positive regular anchors have distance at least

$$
\frac{\beta}{\sqrt K}-\frac{\beta}{4K}-\frac{\delta}{2},
\tag{9}
$$

and the negative regular anchors are farther away. In particular, every anchor stays at logarithmic distance at least \(c/K\), with a constant \(c>0\) independent of \(K,N\). This also excludes an anchor from the annulus between radii \(R\rho_K\) and \(\rho_K\), since \(5\delta=o(K^{-1})\).

The scalar zero and pole in each pair lie on the same side of the circle. Both positive regular families lie outside, and both negative regular families lie inside. Their orders cancel pairwise. The analytic remainder has zero winding. Hence

$$
\boxed{
\operatorname{wind}_{|w|=1}
\prod_{j=1}^K A_\delta(\rho_Kw/z_j)=0.}
\tag{10}
$$

These conclusions persist under independent perturbations satisfying
\(\left|\log|\widetilde z_j|-\log|z_j|\right|\le\beta/(32K)\).
Their arguments may also vary: the estimates below use the radial positions, and the analytic remainder remains in a fixed compact annulus. Constants can be reduced to accommodate these perturbations.

## Summing the layers before taking the norm

Write the zero-winding primitive product on a collar of the circle as

$$
\prod_{j=1}^K A_\delta(\rho_K w/z_j)
=C\exp b(w),
\qquad
b(w)=\sum_{m\ne0}b_m w^m.
\tag{11}
$$

For a primitive factor at radius \(a\), its nonconstant logarithmic coefficient of degree \(m\) has modulus at most
\(e^{-|m||\log|a/\rho_K||}/|m|\), multiplied by its order. This applies on either side of the circle, using positive or negative powers respectively.

For each family in (8), radial spacing and the \(c/K\) gap imply

$$
\sum_j e^{-m|\log|a_j/\rho_K||}
\le
\frac{2e^{-cm/K}}{1-e^{-\beta' m/K}}
\le C e^{-cm/K}\left(1+\frac K m\right),
\qquad m\ge1,
\tag{12}
$$

where \(\beta'>0\) also accommodates the stated perturbations. The logarithm of the remainder in (7), summed over the core, has coefficients bounded by \(CKe^{-\kappa |m|}\), with fixed \(\kappa>0\). It follows that

$$
|b_m|
\le
\frac{C}{|m|}e^{-c|m|/K}
\left(1+\frac K{|m|}\right)
+CKe^{-\kappa|m|}.
\tag{13}
$$

The fused interaction uses the finite difference

$$
f(w)=b(w)-b(Rw),\qquad
f_m=(1-R^m)b_m,\qquad f_0=0.
\tag{14}
$$

Since \(|1-R^m|\le5\delta |m|e^{5\delta|m|}\), the exponential in (13) absorbs the extra factor for all sufficiently large \(N\). Thus

$$
|f_m|
\le
C\delta e^{-c|m|/(2K)}
\left(1+\frac K{|m|}\right)
+C\delta K|m|e^{-\kappa|m|/2}.
\tag{15}
$$

Summing once, and summing the squares separately, gives

$$
\boxed{
\|f\|_\infty\le C\delta K\log(2K),
\qquad
\|f\|_2^2=\sum_{m\ne0}|f_m|^2\le C\delta^2K^2.}
\tag{16}
$$

For the square sum, the only needed sums are
\(\sum_{m\ge1}e^{-cm/K}=O(K)\) and
\(\sum_{m\ge1}m^{-2}<\infty\).
The bound does not replace the \(K\) distinct divisor distances by their minimum. That replacement is the loss responsible for the weaker generic collar threshold.

## Complete signed cloud fiber

Let \(K+5M\le N\). Keep the core fixed at (2), or in the stated perturbation neighborhood. The complete core–cloud interaction is exactly

$$
\prod_{\alpha=1}^M\prod_{j=1}^K
B_\delta(u_\alpha/z_j)
=R^{-MK}\exp\left(\sum_{\alpha=1}^M f(w_\alpha)\right).
\tag{17}
$$

Let \(\mathbb E_{M,R}\) denote the normalized positive rank-\(M\) scalar gas. The signed linear-statistic estimate proved in [finite-beta-shrinking-cloud-collar.md](finite-beta-shrinking-cloud-collar.md) states that, for a mean-zero complex function \(f\) with sufficiently small \(\|f\|_\infty\),

$$
\left|
\mathbb E_{M,R}e^{\sum_\alpha f(w_\alpha)}-1
\right|
\le e^{3M\|f\|_2^2}-1.
\tag{18}
$$

It follows by the positive Fourier–Slater mixture, bounding each compressed Gram determinant before averaging; it is uniform in \(R\) and the occupied modes. Applying (16) at \(\delta=\beta/N^2\) gives

$$
\mathbb E_{M,R}e^{\sum_\alpha f(w_\alpha)}
=1+O(N^{-1}).
\tag{19}
$$

The internal full physical source of the five-string cloud is the same two-body insertion \(T\) retained in the mixed-cloud theorem. Its uniform bound is
\(\|T\|_\infty\le C M^2\delta^2=O(N^{-2})\).
Applying (18) also to \(\operatorname{Re}f\) bounds
\(\mathbb E e^{\sum\operatorname{Re}f}\) uniformly. Therefore including \(e^T\) changes (19) by only \(O(N^{-2})\), without dropping any mode or dividing by a possibly vanishing expectation.

Consequently the full unconditioned cloud fiber is

$$
\boxed{
\mathcal F_{M,N}(\mathbf z)=
\frac{t^{-10M^2}R^{-MK}}{(R;R)_M}
\left[1+O(N^{-1})\right].}
\tag{20}
$$

The displayed prefactor is positive real. Its logarithm is \(O(N\log N)\); the cloud adds no order-\(N^2\) action on this specified fiber.

The same conclusion holds for the conditional representation with the first regular mode removed and a bounded complex field \(Nc(P_1+P_{-1})\) retained. Removing that mode changes the primitive by
\(\exp[-h_1(x-t/x)]\), which has no divisor and adds \(O(\delta K)\) to the two Fourier coefficients of \(f\). The fused external field has coefficients \(O(N\delta)\). They remain mean zero and give
\(\|f_{\mathrm{total}}\|_\infty=O(\log N/N)\) and
\(\|f_{\mathrm{total}}\|_2^2=O(N^{-2})\).
Equation (18) applies unchanged.

## The coherent binary-lift core

There is a second concrete application that connects directly to the coherent core patch. Fix the folded half-grid and its arbitrary binary lifts,

$$
z_j=p^{(j+1/2)/K-\epsilon_j},
\qquad 0\le j<K,\qquad
\epsilon_j\in\{0,1\}.
\tag{21}
$$

Use the center circle \(\rho=1\). All core log radii belong to the half-grid of spacing \(\beta/K\) in \((-\beta,\beta)\). Its scalar anchors have distance at least \(\beta/(2K)-O(\delta)\) from this circle. The positive regular anchors in (8) are outside at distance at least \(\beta/(2K)-\delta/2\); the negative ones are inside at distance at least \(\beta/(2K)\). Every shifted family retains the same radial spacing, and each zero–pole pair stays on the same side. Thus the layer estimate and zero winding hold uniformly over all \(2^K\) choices of \(\boldsymbol\epsilon\), with no count-dependent loss.

The same statement holds on parameter boxes of width \(K^{-4}\) around (21), when \(K\to\infty\). Hence

$$
\boxed{
\mathcal F_{M,N}(\mathbf z)=
\frac{t^{-10M^2}R^{-MK}}{(R;R)_M}
\left[1+O(N^{-1})\right]}
\tag{22}
$$

uniformly on every such binary-lift box, whenever \(K+5M\le N\) and \(K\) is proportional to \(N\). The same error bound follows directly from (16) if the smaller-rank regime is needed.

The exact alignment and phase-coherent box integration of the full core are established in [finite-beta-coherent-lift-patch.md](finite-beta-coherent-lift-patch.md), using the physical patch construction of [finite-beta-triangular-lift-cycle.md](finite-beta-triangular-lift-cycle.md). On those boxes the ratio of total variation to the modulus of the signed core integral is bounded. Consequently the integrated relative error in (22) stays \(O(N^{-1})\): the usual obstruction from arbitrary core cancellation is absent for this specified local piece. The cloud contributes only \(\exp[O(N\log N)]\), so it preserves that piece's order-\(N^2\) rate. This is a statement about the prescribed residue fiber over the coherent core patch. Only the core patch currently has physical-cycle incidence; attaching this cloud contour still requires a capture-incidence argument.

## Contour scope

Equation (20) is an actual signed canonical integral for the full physical primitive near a specified triangular core. Its proof uses the concrete divisor families (8), the actual triangular radial density, and a prescribed circle. It establishes more than a fixed-collar estimate, while avoiding the \(O(N^{-3})\) paired-divisor pinch at which separate occupancy sectors can cancel.

The center circle (4) has not been shown to be the cloud cycle induced by a deformation of the original gauge torus. Moving a previously assigned cloud cycle to it can cross primitive or cloud poles and produce capture currents. Those currents cannot be removed by (20). Likewise, the relative estimate is pointwise in the core; integrating it against a signed core measure incurs its total variation unless phase control is supplied. These are the remaining incidence and cancellation issues, rather than an omitted higher-mode source or a loss from macroscopic core size.
