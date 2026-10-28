# Averaged Bethe cell near every nonbasic grid

Date: 2026-10-28. Twelfth analytic batch. Status: a complete-current estimate with the original period-and-face normalization, awaiting independent review. The entry and eleventh continuation were reread in full. The result is an exact averaged-current decomposition of the original index, not a bound on the isolated standard residue sum.

At the rational supporting point and prime regulator, a polynomial-scale product-cell neighborhood of **every nonbasic standard configuration** can be removed from an exact averaged representative of the original Bethe current with zero upper quadratic pressure. The selected current contains every root or continuous piece present in its fixed cells at each integrated twist, and every proper-face portion assigned by the same refinement. Its estimate never divides by an individual Jacobian. It does not bound the extra caps needed to follow a physical root cluster after it leaves a selected cell.

The construction averages the full weighted period-and-face identity over a small complex disk of each auxiliary twist. It is defined directly by absolutely convergent integrals in the combined gauge and twist variables. It does not identify the average of an individual raw face integral with that face's analytic continuation from small twist. The complete weighted sum is exactly the original physical index before and after averaging. The exterior current is kept explicitly, including all scalar contacts, all remaining common-zero pieces, and the basic neighborhood.

## Physical current

Put $L=\log4$ and use

\[
Q_N\in[\log^2N,2\log^2N]\text{ prime},\quad Q_N\nmid N,
\qquad \delta_N=\frac{2L}{2Q_N-1},
\]
\[
x=e^{-\delta_N}e^{2\pi i/18},\quad
u=v=\frac14e^{2\pi i19/72},\quad
p=q=\frac14e^{-\delta_N/2}e^{-2\pi i5/24},
\qquad xuv=pq.
\tag{1}
\]

Let $d=N-1$, fix $z_N=1$, and retain the complete pair product $\mathcal W$, multiplier $A_i$, Cartan factor $\mathcal I_1$, and logarithmic volume $d\mu$ of [the physical closure](../../n4-sym-index-dressed-entropy/work/finite-beta-bethe-current-closure.md). Thus

\[
I_N=\frac{\mathcal I_1^d}{N!}\int_{\mathcal A}\mathcal W\,d\mu,
\qquad
\Psi_{\boldsymbol\kappa}
=\frac{\mathcal W\,d\mu}{\prod_{i=1}^d(1-\kappa_iA_i)},
\tag{2}
\]

where $\mathcal A=\mathbb T^d$. For $S\subset[d]$, let

\[
\mathcal C_S=
\prod_{i\in S}(\mathbb T_i-p\mathbb T_i)
\prod_{j\notin S}\mathbb T_j,
\qquad
w_S(\boldsymbol\kappa)=
\prod_{i\in S}\kappa_i\prod_{j\notin S}(1-\kappa_j).
\tag{3}
\]

The finite original-cycle identity is

\[
I_N=\frac{\mathcal I_1^d}{N!}
\sum_{S\subset[d]}w_S(\boldsymbol\kappa)
\int_{\mathcal C_S}\Psi_{\boldsymbol\kappa}.
\tag{4}
\]

At a nonsingular twist, (4) follows by pulling every corner back to $\mathcal A$ and using

\[
\sum_S w_S\,
\frac{\prod_{i\in S}(1-A_i)}{\prod_i(1-\kappa_iA_i)}=1.
\tag{5}
\]

This pointwise identity will define the complete averaged representative even when individual raw contours meet an auxiliary divisor.

## An integrable target regularization

For $0<\varepsilon\le1/2$, let $\nu_\varepsilon$ be normalized area measure on the complex disk

\[
D_\varepsilon=\{\kappa:|\kappa-1|<\varepsilon\}.
\]

For every $A\in\mathbb C$,

\[
\boxed{
\int_{D_\varepsilon}\frac{d\nu_\varepsilon(\kappa)}{|1-\kappa A|}
\le\frac4\varepsilon.}
\tag{6}
\]

If $|A|\le1/2$, the denominator is at least $1/4$. Otherwise write it as $|A|\,|\kappa-A^{-1}|$ and use the elementary disk bound
$\int_D|\kappa-b|^{-1}d^2\kappa\le2\pi\varepsilon$. This proof is uniform even when the pole lies inside the averaging disk. In particular,

\[
\int\frac{|\kappa|\,d\nu_\varepsilon}{|1-\kappa A|}
\le\frac6\varepsilon,
\qquad
\int\frac{|1-\kappa|\,d\nu_\varepsilon}{|1-\kappa A|}
\le4.
\tag{7}
\]

The complex average also has an explicit value. For $A\ne0$, set $v=A^{-1}-1$. Then

\[
F_\varepsilon(A):=
\int\frac{d\nu_\varepsilon(\kappa)}{1-\kappa A}
=\frac1A
\begin{cases}
v^{-1},&|v|\ge\varepsilon,\\
\bar v/\varepsilon^2,&|v|\le\varepsilon,
\end{cases}
\qquad F_\varepsilon(0)=1.
\tag{8}
\]

It equals the physical meromorphic kernel $(1-A)^{-1}$ outside the specified tube about $A=1$ and replaces its singularity inside by a bounded, nonholomorphic kernel. No root is individually selected or assigned unit weight.

Take independent copies of $\nu_\varepsilon$ for all $d$ twists. Define the full averaged current by integrating the right side of (4) against this product measure. On the original corner tori, $\mathcal W$ and every $A_i$ are finite at positive regulator. Equations (6)–(7) make all combined integrals absolutely convergent at each fixed rank. Fubini's theorem and (5) therefore give

\[
\boxed{
I_N=\frac{\mathcal I_1^d}{N!}
\sum_{S\subset[d]}
\int_{D_\varepsilon^d}w_S(\boldsymbol\kappa)
\left[\int_{\mathcal C_S}\Psi_{\boldsymbol\kappa}\right]
d\nu_\varepsilon^{\otimes d}.}
\tag{9}
\]

Individual raw face integrals need not be holomorphic functions of the twist across a divisor crossing. Equation (9) does not silently continue them through that crossing: it is the direct absolutely integrable averaged representative. The complete identity is exact at every finite rank and every positive $\varepsilon\le1/2$.

## Uniform source neighborhood of a standard point

Write $u_i$ for additive logarithmic gauge coordinates, so $z_i=e^{2\pi iu_i}$. Every standard point in the one-period closure has coordinates in $E_\tau[N]$:

\[
u_i=\frac{a_i+b_i\tau}{N}\pmod{\mathbb Z+\tau\mathbb Z},
\qquad a_i,b_i\in\mathbb Z.
\tag{10}
\]

This includes every labeling and every boundary lift of the standard subgroup. A nonzero grid difference is separated from a vector zero by at least $c/N$ in a fixed elliptic metric. The scalar and doubled-flavor theta arguments have vertical coordinates

\[
\frac{k}{n}+\frac{s}{2Q_N},\qquad s\in\{\pm1,\pm2\},
\]

whose distance from an integer is at least $1/(2Q_Nn)$. Hence every relevant physical gamma or theta pole and zero has clearance at least $c/(Q_NN)$ at a standard point. This is the same arithmetic separation used in [the spectrum theorem](tall-standard-spectrum.md); it is independent of the size of its Jacobian.

Choose

\[
\boxed{r_N=(Q_NN^8)^{-1}.}
\tag{11}
\]

For all sufficiently large ranks, the product box $|u_i-u_i^H|\le C_\tau r_N$ around any standard lift contains no physical zero or pole. A finite number of nome shifts puts every pair factor into its defining product annulus. The logarithmic derivatives of the full products satisfy a uniform bound $CQ_NN$ per pair. The complete pair count consequently gives

\[
\boxed{
\sup_{|u_i-u_i^H|\le C_\tau r_N}
\left|\log\left|\frac{\mathcal I_1^d\mathcal W(u)}
{\mathcal Z_H}\right|\right|
\le C Q_NN^3r_N=o(1).}
\tag{12}
\]

The constant $C_\tau$ accommodates the bounded shape of the parallelogram coordinate; $\tau$ stays in a fixed compact set. The physical abelian factor is independent of the gauge coordinates and is retained in $\mathcal Z_H$.

Period lifts do not change the central value $\mathcal Z_H$: shifting a root by $\tau$ multiplies the full gamma product by $A_i=1$ at a standard configuration. All roots are distinct, and (11) is much smaller than their separation. Thus no zero or pole was crossed in the neighborhood estimate.

The all-label numerator theorem gives

\[
\limsup_NN^{-2}\max_{H\ne H_{1,N,0}}\log|\mathcal Z_H|\le0.
\tag{13}
\]

Equations (12)–(13) bound the complete physical source on every nonbasic neighborhood, with no standard denominator assumption.

## A literal refinement of every original face

Use coordinates $u=x+y\tau$ on the one-period annulus, with $x\in\mathbb R/\mathbb Z$ and $0\le y\le1$. Subdivide each coordinate annulus by the lines at distance $r_N$ on both sides of $j/N$ in the $x$ and $y$ coordinates, for $j=0,\ldots,N-1$, together with its original boundary. Subdivide each original $A$-circle by the corresponding angular intervals.

The number of coordinate rectangles and intervals is polynomial in $N$. For each $S$, this produces a product-cell refinement of the filling

\[
\prod_{i\in S}\mathfrak A_i\prod_{j\notin S}\mathbb T_j,
\qquad \mathfrak A_i=\{|p|<|z_i|<1\}.
\]

Apply the boundary operator in exactly the coordinates of $S$. The sum of all refined boundary currents is exactly $\mathcal C_S$; internal faces cancel with their original orientations.

Select precisely those product cells whose entire boundary support lies in one of the boxes (11) around a nonbasic standard lift. At a boundary lift, use its one-sided rectangle; proper-face coordinates use the original angular interval. Take each geometric cell once. Let $\mathcal L_{S,N}$ be the resulting sum of oriented local boundary currents, and define the exact remaining chain by

\[
\mathcal R_{S,N}=\mathcal C_S-\mathcal L_{S,N}.
\tag{14}
\]

The latter can be kept as the original boundary minus the selected regular boundaries. No integration through a physical pole on an arbitrary unused mesh edge is required. It is also the coherently summed remainder of the stated product refinement. Every new interface occurs with the opposite sign in (14).

The selected cell count is at most $\exp(O(N\log N))$. This follows either from the whole polynomial coordinate mesh, or from the $O(N\log N)$ labels, at most $(N-1)!$ labelings, at most $2^N$ boundary lifts, and the $2^d$ original face choices. Their total logarithmic boundary measure has the same upper bound. Every selected support is physical-pole-free by (12).

Define the complete selected averaged current

\[
\boxed{
\mathfrak L_N^{(\varepsilon)}=
\frac{\mathcal I_1^d}{N!}
\sum_{S\subset[d]}
\int_{D_\varepsilon^d}w_S(\boldsymbol\kappa)
\left[\int_{\mathcal L_{S,N}}\Psi_{\boldsymbol\kappa}\right]
d\nu_\varepsilon^{\otimes d}.}
\tag{15}
\]

It contains the whole raw current assigned to every selected cell and proper-face portion. No root sum has replaced those boundaries. A collision of twisted roots or a continuous piece inside a selected cell is included in the same integrable kernel. If a root crosses a cell boundary as the twist varies, this is part of the raw averaged prescription; the construction does not assert that the analytic transport cap following that root has the same bound.

## Complete packet bound

Let

\[
\boxed{\varepsilon_N=N^{-3}.}
\tag{16}
\]

For a fixed point on any selected boundary, independence of the twists and (7) give

\[
\int_{D_{\varepsilon_N}^d}
\frac{|w_S(\boldsymbol\kappa)|\,d\nu^{\otimes d}}
{\prod_i|1-\kappa_iA_i|}
\le(6/\varepsilon_N)^{|S|}4^{d-|S|}.
\tag{17}
\]

The product-cell count and measure are subquadratic in their logarithm. Combining (12)–(13), (15), and (17) therefore proves the stronger total-variation estimate

\[
\boxed{
\limsup_N\frac1{N^2}\log\left(
1+\frac{|\mathcal I_1|^d}{N!}
\sum_S\int_{D_{\varepsilon_N}^d}|w_S|
\int_{\mathcal L_{S,N}}
\frac{|\mathcal W|\,|d\mu|}
{\prod_i|1-\kappa_iA_i|}
d\nu^{\otimes d}\right)=0.}
\tag{18}
\]

In the inner integral, the variation of the cell sum is used before cancellation of any duplicated internal edge. In particular,

\[
\boxed{\lim_NN^{-2}\log(1+|\mathfrak L_N^{(\varepsilon_N)}|)=0.}
\tag{19}
\]

The cost from the regularization is only
$d\log(C/\varepsilon_N)=O(N\log N)$. Arbitrarily small individual eigenvalues do not enter the estimate.

Let $\mathfrak R_N^{(\varepsilon_N)}$ be (15) with $\mathcal L_{S,N}$ replaced by $\mathcal R_{S,N}$. Equations (9) and (14) give the exact original-index decomposition

\[
\boxed{I_N=\mathfrak L_N^{(\varepsilon_N)}+
\mathfrak R_N^{(\varepsilon_N)}.}
\tag{20}
\]

Thus any positive quadratic pressure of the original index remains in the single explicit exterior current $\mathfrak R_N^{(\varepsilon_N)}$. Every scalar contact and common-zero piece outside the selected physical-pole-free boxes remains there, as do the basic neighborhood, all original proper-face complements, and every refinement interface.

## The transport-cap limitation

There is an exact local model showing why (19) cannot be promoted to a bound for an analytically tracked physical cluster. Consider

\[
\frac{du}{2\pi i(\lambda u-\eta)},\qquad \lambda\ne0,
\qquad |u|=r,
\]

and average the target $\eta$ over $|\eta|<\varepsilon$. The raw circle integral is $1/\lambda$ when $|\eta|<|\lambda|r$ and zero otherwise. Therefore, when $\varepsilon>|\lambda|r$,

\[
\boxed{\frac1{\pi\varepsilon^2}\int_{|\eta|<\varepsilon}
\oint_{|u|=r}\frac{du}{2\pi i(\lambda u-\eta)}\,d^2\eta
=\frac{\bar\lambda r^2}{\varepsilon^2}.}
\tag{21}
\]

In contrast, the contour transported with the root $u=\eta/\lambda$ always has value $1/\lambda$. Its difference from the raw averaged circle is an actual transport cap, and can carry the entire large isolated residue. A small raw-cell average does not bound that cap.

Already at linear order, retaining a particular simple root inside a radius-$r$ chart for every target direction requires a twist scale at most a constant times $r\,\sigma_{\min}(D)$, where $D$ is its local equation Jacobian. If that scale is too small, the factor $\varepsilon^{-d}$ in (17) loses the desired pressure. A complete cluster with several coalescing roots may have better behavior, but then its actual boundary gap or complete local cancellation must be proved. The rank-three example below supplies such a cancellation locally; (18) alone does not.

Thus the exterior in (20) must also retain every transport-cap discrepancy if the averaged representative is converted to a common analytically continued physical-twist prescription. This is a quantitative bottleneck of the attempted all-cluster route, not a proved inverse-Jacobian estimate.

## Relation to a twist-removed residue sum

The packet (15) is more than a pointwise numerator bound: it is an actual averaged raw current from a refinement of the original period-and-face chain. It is less than a theorem for the common analytic continuation of every corresponding root cluster. Equation (21) makes that distinction quantitative.

The scale (16) is not sent to zero at fixed rank before the rank limit. The original identity does not require that operation. A current in (15) need not equal the sum of isolated physical-twist residues located at the standard centers. Passing to such a description can create branch tubes and refinement-face terms; those must be kept. The rank-three calculation in [the local incidence note](bethe-original-incidence.md) gives an explicit physical example in which a divergent isolated residue cancels its retained branch tube exactly.

The averaged formulation also does not improve the complete undeformed-corner modulus norm: [the corner obstruction](bethe-cluster-bound.md) gives its lower pressure $>29/400$. The gain in (18) is restricted to the specified source-bounded local cell family. No estimate is asserted for its exterior complement.

The argument stays on the rational $p=q$, $u=v$ supporting slice and on the prime regulator. It does not supply a four-charge coefficient bound, an original-cycle lower bound, or the entropy equality. It supplies a new complete-current removal, valid through every integer rank, while keeping the remaining signed value explicit.
