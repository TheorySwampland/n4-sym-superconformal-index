# Normalized merged jet

Date: 2026-10-20. A full confluent pole packet has a sharply normalized residue bound on a fixed physical polydisk. More generally, every ordered tree-flag residue for a central pair arrangement on $s$ original physical slots has coefficient norm $e^{O(s^2)}\rho^{-J}$, where $J=O(s^2)$ is its exact Taylor degree. The source polydisk has radius $\rho$, independent of $s$; no $s^J$ factor occurs. The same normalization controls the polynomial Fourier jet, with the original damping-side phase retained. These are local algebraic coefficient theorems. General affine return walls in a stopped merged component are not identified with the central arrangement proved here.

The physical stopped current and its inherited clipping are those of [damping-side exceptional prism](double-scalar-damping-prism.md). The fixed-width full-source jet is supplied in [mixed core source](double-scalar-mixed-core-source.md); its original-slot source and pole-budget interface is [merged source jet normalization](double-scalar-merged-source-jet-normalization.md). The normalization below complements the jet representation of [source-retaining residue capacity](double-scalar-source-retaining-residue-capacity.md), without repeating its capacity argument. The new deduction awaits independent review.

## Original-slot coordinate

Keep every original physical slot in a merged component. At a fixed inherited anchor $y$, write

$$
x_0=y,\qquad x_i=y+\gamma_i+z_i\quad(1\le i\le s-1),\qquad z_0=0.
\tag{1}
$$

These are star coordinates in the original alphabet, not successive edge differences along a tree. If the original holomorphic source is available for an independent displacement of size $\rho$ in each physical slot, then its pullback is holomorphic on the entire polydisk $|z_i|\le\rho$. A path of $s$ merger edges does not reduce this radius. If $y$ is also varied, a reserve of $2\rho$ in each slot suffices for $|y-y_*|\le\rho$ and $|z_i|\le\rho$; the reserve is still independent of $s$.

All statements below apply to a coupled holomorphic function $H$, including the actual $F_N=e^{R_N}B_N$, analytic kernel factors, and any already established Banach-valued signed-core source. There is no factorization assumption on $H$ and no replacement by a smaller-rank source. Estimates are pointwise in the inherited clipped anchor and all passive variables. They do not enlarge the anchor domain or move its indicator into a complex domain.

## Full pole packet

For $m\ge k$, define the normalized confluent residue

$$
\mathcal R_{k,m}(H)
=\frac1{k!}\operatorname*{Res}_{z_1=\cdots=z_k=0}
\Delta_k(z)^2H(z)\prod_{i=1}^k\frac{dz_i}{z_i^m},
\qquad
\Delta_k(z)=\prod_{i<j}(z_j-z_i).
\tag{2}
$$

Residues use the standard $(2\pi i)^{-k}$ contour normalization. Put $J=k(m-k)$. If $H$ is holomorphic on a neighborhood of $|z_i|\le\rho$, then

$$
\boxed{\quad
\|\mathcal R_{k,m}(H)\|
\le\rho^{-J}\|H\|_{\infty,\rho}.
\quad}
\tag{3}
$$

The constant one is sharp. To prove it, set $z_i=\rho\zeta_i$, $|\zeta_i|=1$, and $K=k(k-1)/2$. On the unit torus,

$$
\Delta_k(\zeta)^2
=(-1)^K\left(\prod_i\zeta_i^{k-1}\right)|\Delta_k(\zeta)|^2.
$$

Consequently

$$
\mathcal R_{k,m}(H)
=(-1)^K\rho^{-J}\frac1{k!}
\int_{\mathbb T^k}|\Delta_k(\zeta)|^2
\left(\prod_i\zeta_i^{-(m-k)}\right)
H(\rho\zeta)\,d\mu(\zeta).
\tag{4}
$$

Expanding each Vandermonde determinant and using monomial orthogonality gives $\int_{\mathbb T^k}|\Delta_k|^2\,d\mu=k!$. This proves (3). The test function $H(z)=\prod_i(z_i/\rho)^{m-k}$ attains equality. Thus this residue is a rectangular Schur coefficient with its natural Haar normalization, rather than an unnormalized derivative of order $J$.

The same estimate remains uniform under arbitrary confluence of a full pole packet. Let

$$
p(z)=\prod_{\alpha=1}^m(z-a_\alpha),\qquad |a_\alpha|\le\theta\rho,\quad 0\le\theta<1,
$$

and enclose all these nodes with $|z|=\rho$ in every captured variable. Then

$$
\boxed{
\left\|\frac1{k!}
\int_{|z_i|=\rho}
\Delta_k(z)^2H(z)\prod_i\frac{dz_i}{2\pi i\,p(z_i)}\right\|
\le(1-\theta)^{-km}\rho^{-k(m-k)}\|H\|_{\infty,\rho}.
}
\tag{5}
$$

Indeed $|p(\rho\zeta)|\ge\rho^m(1-\theta)^m$, and the same normalized Vandermonde integral applies. No separation between the $a_\alpha$ is required. For $k,m=O(D)$ and fixed $\theta<1$, the extra constant is $e^{O(D^2)}$. Without the displayed $1/k!$, the bound has the corresponding factor $k!$, still within $e^{O(D^2)}$.

The full-packet condition in (5) is essential. It does not bound the separate sum over only some nodes when selected and excluded nodes approach each other. Nor does it remove other poles of $H$; those must remain in the polar kernel or in a larger packet.

## Central pair coefficient

Put $d=s-1$. Consider the central pair-arrangement germ

$$
\Omega_H(z)
=\frac{P(z)H(z)}{
\displaystyle\prod_{i=1}^d z_i^{m_i}
\prod_{1\le i<j\le d}(z_i-z_j)^{m_{ij}}}
\frac{dz_1\cdots dz_d}{(2\pi i)^d}.
\tag{6}
$$

Assume $0\le m_i,m_{ij}\le q$, with $q$ independent of $s$. Let $P$ be a homogeneous product of numerator pair differences, of degree $V=O(s^2)$; more generally it may have coefficient mass $e^{O(s^2)}$. Set

$$
E=\sum_i m_i+\sum_{i<j}m_{ij},\qquad J=E-V-d.
\tag{7}
$$

The bounded multiplicity applies before original slots are collapsed. The rational scalar kernel has a bounded number of numerator and denominator factors per original pair; retaining those slots is what preserves this hypothesis. Analytic conversion factors, such as $(e^w-1)/w$ in a sufficiently small logarithmic chart, may be included in $H$ with their actual fixed-domain bound.

Let $\Gamma$ be an ordinary ordered spanning-tree Leray flag of the central arrangement $z_i=0$, $z_i=z_j$. Then

$$
\boxed{
\left\|\int_\Gamma\Omega_H\right\|
\le e^{C_qs^2}\rho^{-J}\|H\|_{\infty,\rho}.
}
\tag{8}
$$

If $J<0$, the period is zero. If $J\ge0$, it depends exactly on the homogeneous Taylor part of degree $J$ of $H$, hence uses the normalized coefficients $\partial^\alpha H(0)/\alpha!$, $|\alpha|=J$. No factor $s^J$ occurs.

Here is a cycle and norm proof that does not use denominator partial fractions.

For each permutation $\sigma\in S_d$, let $T_\sigma$ be a product of concentric circles with

$$
0<r_{\sigma(1)}<\cdots<r_{\sigma(d)}<\rho,
\tag{9}
$$

oriented in increasing-radius coordinate order. These star-order tori form an integral basis of the top homology of

$$
X_d=\{z_i\ne0,\ z_i\ne z_j\}.
$$

For completeness, forgetting the last coordinate has fiber the plane punctured at $0,z_1,\ldots,z_{d-1}$. The global integral classes $(2\pi i)^{-1}d\log(z_d-z_j)$, including $z_0=0$, restrict to a basis of the fiber's first cohomology. The integral Leray–Hirsch argument gives free cohomology with Poincare polynomial $\prod_{j=1}^d(1+jt)$, and free top homology of rank $d!$. An explicit integral dual basis is

$$
\omega_\tau
=\frac1{(2\pi i)^d}
\bigwedge_{j=1}^d
d\log(z_{\tau(j)}-z_{\tau(j-1)}),\qquad \tau(0)=0.
\tag{10}
$$

On a star-order torus, each difference has the angular class of its larger-radius endpoint. The selected endpoints are distinct only when the path follows the increasing-radius order. Therefore

$$
\int_{T_\sigma}\omega_\tau=\delta_{\sigma\tau}.
\tag{11}
$$

For a tree flag, use its edge-difference coordinates with strongly hierarchical radii. Every vertex difference is a signed sum of edge coordinates along one tree path. Its largest-radius edge dominates the remaining edges, so its logarithmic angular class is precisely that edge's class. Thus

$$
c_\sigma:=\int_\Gamma\omega_\sigma
\quad\hbox{is a selector determinant, hence lies in }\{0,1,-1\}.
$$

It follows that

$$
[\Gamma]=\sum_{\sigma\in S_d}c_\sigma[T_\sigma],\qquad
\sum_\sigma|c_\sigma|\le d!.
\tag{12}
$$

This conversion is independent of pole multiplicity. It differentiates neither the source nor a kernel coefficient. Since the arrangement is conical, the same cycle identity holds inside the fixed star-coordinate polydisk. The small hierarchical radii define the flag only; the estimate is taken on the much larger tori (9).

In each ordering choose

$$
r_{\sigma(j)}=\rho\left(\frac12+\frac{j}{4d}\right),\qquad 1\le j\le d.
\tag{13}
$$

Then $|z_i|\ge\rho/2$ and

$$
|z_{\sigma(j)}-z_{\sigma(i)}|
\ge\frac{\rho(j-i)}{4d}.
\tag{14}
$$

One must bound the complete product, not replace every factor by the smallest gap. Since all scaled differences in (14) are at most one, bounded multiplicity gives

$$
\prod_{i<j}\left(\frac{4d}{j-i}\right)^{m_{\sigma(i)\sigma(j)}}
\le\left[\frac{(4d)^{d(d-1)/2}}{\prod_{j=1}^{d-1}j!}\right]^q
\le e^{C_qd^2}.
\tag{15}
$$

For example, the logarithm of the bracket is bounded by $d\log((4d)^{d-1}/(d-1)!)=O(d^2)$. The coordinate poles cost at most $2^{\sum m_i}\rho^{-\sum m_i}$. The numerator costs at most $2^V\rho^V$, and normalized contour measure at most $\rho^d$. This proves (8) on each $T_\sigma$. The $d!$ coefficient mass of (12) is absorbed into $e^{C_qs^2}$.

Simultaneous rotation of all $z_i$ shows that only Taylor degree $J$ contributes. If an explicit coefficient vector is desired, its entries are the values of the functional on the degree-$J$ monomials. Each such value has the same $e^{C_qs^2}$ bound after scaling, while their number is

$$
\binom{J+d-1}{d-1}=e^{O(s\log s)}\quad\text{for }J=O(s^2).
\tag{16}
$$

Thus the coefficient mass in normalized Taylor jets is also $e^{O(s^2)}$. Expanding an unnormalized product of tree-direction derivatives is unnecessary and can create a spurious $s^J$ loss.

## Normalized Fourier jet

The coefficient estimate also avoids that loss when the residue differentiates the original Fourier phase. At a fixed clipped polar stratum, write its normal dependence as

$$
e^{i\lambda\Theta_*}\exp\left(i\lambda\sum_{i=1}^d\epsilon_i z_i\right),
\qquad \epsilon_i\in\{0,1\}.
\tag{17}
$$

Only original-root slots have $\epsilon_i=1$. The base phase $e^{i\lambda\Theta_*}$ is retained with its actual damping-side modulus; it is not replaced by a phase at a complexified trace. Let $\Lambda$ denote any degree-$J$ coefficient functional satisfying (8). Then

$$
\boxed{
\left\|\Lambda\left[H(z)e^{i\lambda\sum_i\epsilon_i z_i}\right]\right\|
\le e^{C_qs^2+s}\rho^{-J}(1+\rho|\lambda|)^J
\|H\|_{\infty,\rho}.
}
\tag{18}
$$

To prove this without introducing a wrong-side exponential estimate on the fixed circles, decompose $H=\sum_{a\ge0}H_a$ into homogeneous parts. Common-circle projection gives $\|H_a\|_{\infty,\rho}\le\|H\|_{\infty,\rho}$. Only

$$
\sum_{j=0}^J\frac{(i\lambda)^j}{j!}
H_{J-j}(z)\left(\sum_i\epsilon_i z_i\right)^j
\tag{19}
$$

contributes. Applying (8) and using $|\sum_i\epsilon_i z_i|\le s\rho$ gives the factor

$$
\sum_{j=0}^J\frac{s^j}{j!}(\rho|\lambda|)^j
\le e^s(1+\rho|\lambda|)^J.
\tag{20}
$$

For matching the physical signed-core tail, let $M>0$ be its rank scale and retain the normalization of the frequency. The same proof gives the sharper matching form

$$
\boxed{
\left\|\Lambda\left[H(z)e^{i\lambda\sum_i\epsilon_i z_i}\right]\right\|
\le e^{C_qs^2+s\rho M}\rho^{-J}
\left(1+\frac{|\lambda|}{M}\right)^J
\|H\|_{\infty,\rho}.
}
\tag{20a}
$$

Indeed rewrite the sum before (20) as $\sum_{j=0}^J(s\rho M)^j(|\lambda|/M)^j/j!$ and bound it by $e^{s\rho M}(1+|\lambda|/M)^J$. For $M\asymp N$ and $s=O(D)$, the extra exponential is within $e^{O(ND)}$ at fixed source width. There is no $M^J$ or $D^J$ coefficient hidden in the normalized polynomial.

Thus the factorial already present in the exponential removes the apparent $s^J$ coefficient. Equations (18) and (20a) concern the exact finite jet; they do not replace the Fourier tail theorem or alter the accepted damping-side contour. The phase at the actual clipped stratum in (17) keeps its accepted damping modulus. The same reasoning applies to the filter-removal difference with its existing source norm, so no polynomial filter-degree factor appears.

## Scope of the coefficient theorem

For $s=O(D)$ and $J=O(D^2)$, (8) and (18) give precisely a $C^{O(D^2)}$ coefficient allowance on one fixed physical source polydisk. A signed sum of tree flags inherits this estimate multiplied by its actual inherited coefficient mass. Its original Weyl factors and contour orientations remain part of that coefficient; none are invented by the estimate.

The central hypothesis must be checked against the actual full kernel. Removing the active tree constants with (1) does not force every other original pair divisor to be central. A return wall can instead have the form

$$
z_i-z_j-c_{ij}=0
\tag{21}
$$

with a small or vanishing affine offset $c_{ij}$. Common scalar phase drift is not controlled solely by the small scalar radial regulator, so no estimate $|c_{ij}|\ll\rho/s$ is assumed here. Such a divisor cannot be hidden inside a uniformly bounded holomorphic $H$ if it enters the source polydisk. It must be retained in a larger full packet or controlled by an additional affine-arrangement kernel estimate. Likewise, (5) is applicable only to its complete enclosed packet.

The result resolves the normalization issue for the stated central/full-packet local models: neither quadratic jet order nor conversion from tree flags itself forces a $D^{O(D^2)}$ loss. It does not supply a uniform bound for every dense affine return kernel of the stopped physical current.
