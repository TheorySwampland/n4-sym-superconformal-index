# Signed norm of a completed annular block

Date: 2026-10-20. The complete annular polynomial current admits a signed norm estimate after its marked roots and auxiliary variables have been assembled into one full scalar kernel. The proof groups equal-radius variables, moves distinct groups to broad radii, and applies the Hall–Littlewood functional estimate separately to each group. Giving each group an annulus proportional to its rank removes a quadratic logarithm of the total rank. The source may take values in a Banach space, so a supplied signed-core operation can be retained as the source. This theorem does not construct that source, restore zeros already used by a core determinant, or replace relative root arcs by closed circles.

The annular polynomial and its exact coefficient bound are in [double-scalar-annular-current.md](double-scalar-annular-current.md). The scalar signed-functional estimate used below is proved in [double-scalar-functional.md](double-scalar-functional.md).

## Complete current

Use

$$
Q_{t,u}(z)=\frac{(1-z)(1-z^{-1})(1-tu z)(1-tu/z)}{(1-tz)(1-t/z)(1-uz)(1-u/z)},\qquad
c(t,u)=\frac{1-tu}{(1-t)(1-u)},
$$

and $K_M(Z)=\prod_{i<j}Q_{t,u}(z_i/z_j)$. Let $s\ge1$ be the number of integrated marked roots, let $D\ge1$ be the auxiliary rank, and put $M=s+D$. Let $\mathbb B$ be a complex Banach space. Suppose $H(W;X)$ is $\mathbb B$-valued and holomorphic on a neighborhood of

$$
\mathcal A_\beta^M=\{e^{-\beta}\le |z_j|\le e^\beta:\ 1\le j\le M\},
\qquad 0<\beta\le1,
\qquad \|H\|_\beta=\sup_{\mathcal A_\beta^M}\|H\|_{\mathbb B}.
\tag{1}
$$

Assume symmetry in the $D$ auxiliary variables. Symmetry in the marked roots is natural but not needed for the norm argument. The exterior scalars satisfy

$$
|t|,|u|>1,\qquad
\eta_{\max}=\max(\log|t|,\log|u|)\le\frac{\beta}{32M}.
\tag{2}
$$

Choose the circles $C_-,C_1,\ldots,C_D$ of the annular-current construction, with the marked roots on the unit circle, and all initial circles in $\mathcal A_{\beta/2}$. Such a choice exists under (2): the inner circle lies between the inverse scalar radii and one, and the $D$ outer levels need only logarithmic spacing slightly greater than $\eta_{\max}$. Put $A_j=C_j-C_-$, and define the completed current

$$
\mathcal T_{s,D}[H]
=\frac{c(t,u)^M}{s!D!}
\int_{\mathbb T^s\times P_D(A_1,\ldots,A_D)}
K_M(W\cup X)H(W;X)\,d\mu(W)\,d\mu(X).
\tag{3}
$$

Here $d\mu(z)=dz/(2\pi iz)$. Equation (3) includes every scalar pair factor among the $M$ exceptional physical slots. Equivalently, it is the marked-root integral of the full attached current with $s$ frozen roots before those roots are integrated. The equality with the attached current is the period identity of the annular-current note. No absolute value is inserted into (3).

Put

$$
a=t^{-1},\qquad b=u^{-1},\qquad
\Lambda(t,u)=\frac{1-|ab|}{(1-|a|)(1-|b|)}
=\frac1{1-|a|}+\frac1{1-|b|}-1.
\tag{4}
$$

There is an absolute constant $C$ such that

$$
\boxed{
\|\mathcal T_{s,D}[H]\|_{\mathbb B}
\le 4^D M^D\Lambda(t,u)^M
\exp\!\left[CM^2\left(1+\log\frac1\beta\right)\right]
\|H\|_\beta.
}
\tag{5}
$$

The scalar phases are unrestricted. If $s\le D$ and the smaller exterior gap is bounded below by a fixed power of $N^{-1}$, this is precisely

$$
\exp\!\left[CD^2\left(1+\log\frac1\beta\right)+CD\log N\right]\|H\|_\beta
\tag{6}
$$

for $D\le N$. The smallness hypothesis (2) concerns the larger scalar radial log; it is available for the common exterior regulator $N^{-2}$ with $D\le N$ at fixed temperature and sufficiently large $N$.

## Equal-radius signed block

For a group of $n$ variables on the common circle of radius $R$, define

$$
\mathcal J_{n,R}^{\rm ext}[F]
=\frac{c(t,u)^n}{n!}\int_{(R\mathbb T)^n}K_n(Z)F(Z)\,d\mu(Z).
\tag{7}
$$

The exact identities

$$
Q_{t,u}=Q_{a,b},\qquad c(a,b)=-c(t,u)
\tag{8}
$$

give

$$
\mathcal J_{n,R}^{\rm ext}[F]
=(-1)^n J_n\bigl(F(R\,\cdot);a,b\bigr),
\tag{9}
$$

where the right side is the interior signed functional. If $F$ is holomorphic on the annulus of logarithmic half-width $h$ about $R$, its norm obeys

$$
\|\mathcal J_{n,R}^{\rm ext}[F]\|_{\mathbb B}
\le\Lambda(t,u)^n
\exp\!\left[Cn^2+n^2\log\frac1h\right]
\sup\|F\|_{\mathbb B},\qquad 0<h\le1.
\tag{10}
$$

This is the scalar functional theorem applied after radial rescaling. Its Banach-valued version follows either from the same absolutely convergent coefficient proof or by applying every norm-one element of $\mathbb B^*$ and taking the supremum. If the source is not symmetric within this block, average it over the block permutations; the kernel and contour are symmetric, the period is unchanged, and the source supremum does not increase.

## Contour grouping

Expand $P_D(A_1,\ldots,A_D)$ first into circle monomials. Its coefficient mass satisfies

$$
\sum_{\nu}|b_\nu|\le 2^D S_D\le 4^D D!,
\tag{11}
$$

using $S_D\le D!2^{D-1}$. In one such monomial, move every inner-circle variable from $C_-$ to the marked-root unit circle. This crosses no pole. Its ratio with a marked root or another moving inner variable remains between $q_{\min}^{-1}$ and $q_{\min}$, where $q_{\min}=\min(|t|,|u|)$. Every outer level lies above $q_{\max}$, where $q_{\max}=\max(|t|,|u|)$, so its inverse scalar translates remain outside the moving inner circle. Source holomorphy follows from (1).

The marked roots and the moved inner auxiliaries now form one complete equal-radius block. Collect the other variables according to their occupied outer levels. Let the resulting block sizes, in increasing radial order, be

$$
n_0,n_1,\ldots,n_\ell\ge1,
\qquad n_0\ge s,\qquad \sum_{j=0}^\ell n_j=M.
\tag{12}
$$

Their complete kernel factors as the product of $K_{n_j}$ within each block and the original pair kernels between distinct blocks. In particular, no zero is assigned to more than one factor.

Set logarithmic half-widths and target circle centers to

$$
h_j=\frac{\beta n_j}{16M},\qquad x_0=0,
$$

$$
x_j=\frac{\beta}{4M}
\left(n_0+2\sum_{1\le i<j}n_i+n_j\right),\qquad j\ge1.
\tag{13}
$$

The circle of block $j$ has radius $e^{x_j}$. All its closed source annuli $|\log|z|-x_j|\le h_j$ lie strictly inside $\mathcal A_\beta$. Distinct target circle centers are separated by more than $\eta_{\max}$. A simultaneous linear interpolation of the occupied logarithmic radii from their initial values to (13) preserves their strict order, their separation by more than $\eta_{\max}$, and their separation from the root radius. Thus no interblock scalar pole is crossed. Equal-level variables remain on one common circle throughout. The full source stays inside (1).

These target radii may be chosen separately for each monomial. The construction is a deformation of each entire mixed-radius product torus, not a replacement of the original annular polynomial by a new formal polynomial.

## Interblock clearance

For $i<j$, define the weighted distance

$$
d_{ij}=n_i+2\sum_{i<k<j}n_k+n_j.
\tag{14}
$$

The difference of target circle centers is $\beta d_{ij}/(4M)$. On their full source annuli, the logarithmic radial separation is at least

$$
x_j-x_i-h_i-h_j
\ge\frac{3\beta d_{ij}}{16M}.
\tag{15}
$$

Subtracting a scalar radial log still leaves a fixed fraction of this distance by (2). Since all logarithmic radii are bounded, for $z$ in block $i$ and $w$ in block $j$,

$$
|1-tz/w|,\ |1-tw/z|,\ |1-uz/w|,\ |1-uw/z|
\ge c\beta\frac{d_{ij}}M.
\tag{16}
$$

Every numerator factor is bounded above by an absolute constant, uniformly in scalar phase. Consequently,

$$
|Q_{t,u}(z/w)|\le C\left(\frac{M}{\beta d_{ij}}\right)^4.
\tag{17}
$$

The cross-block kernel is jointly holomorphic on the whole product of the annuli in (13), as required for applying (10).

The weighted-distance estimate removes a spurious quadratic logarithm of $M$. To see this directly, partition the indices $1,\ldots,M$ into consecutive intervals $I_j$ of lengths $n_j$. For $p\in I_i$, $q\in I_j$, $i<j$, one has $q-p\le d_{ij}$. Thus

$$
\begin{aligned}
\sum_{i<j}n_i n_j\log\frac{M}{d_{ij}}
&\le\sum_{p<q}\log\frac{M}{q-p}\\
&=\sum_{k=1}^{M-1}(M-k)\log\frac Mk
\le CM^2.
\end{aligned}
\tag{18}
$$

Negative terms on the left are harmless. Applying (17) to all cross pairs therefore gives

$$
\sup\left|\prod_{i<j}\prod_{z\in i,\,w\in j}Q(z/w)\right|
\le\exp\!\left[CM^2\left(1+\log\frac1\beta\right)\right].
\tag{19}
$$

## Internal block cost and normalization

For $p_j=n_j/M$, the sum of the logarithmic width losses in (10) satisfies

$$
\begin{aligned}
\sum_j n_j^2\log\frac1{h_j}
&=M^2\sum_jp_j^2\log\frac{16}{\beta p_j}\\
&\le M^2\left(\log\frac{16}{\beta}+\frac1e\right).
\end{aligned}
\tag{20}
$$

Here $p\log(1/p)\le1/e$ implies $\sum_jp_j^2\log(1/p_j)\le1/e$. Repeated use of the Banach-valued bound (10), with the complete cross-block kernel included in the source, is therefore valid on these product annuli and costs at most

$$
\Lambda(t,u)^M
\exp\!\left[CM^2\left(1+\log\frac1\beta\right)\right]\|H\|_\beta.
\tag{21}
$$

This estimates the product of the normalized signed block functionals. Converting the original circle monomial in (3) to those functionals supplies the exact factor

$$
\frac{\prod_j n_j!}{s!D!}.
\tag{22}
$$

The scalar factors $c^{n_j}$ multiply to the original $c^M$; none is added or omitted. Sum (22) against the coefficient bound (11), and use

$$
\prod_jn_j!\le M!,\qquad \frac{M!}{s!}\le M^D.
\tag{23}
$$

This proves (5). It also shows that the only factorial allowance is $D\log M$, rather than an artificial factorial depending on the unmarked core rank.

## Retained-core input

The theorem applies directly to a Banach-valued family $H$ once the exact external current has the form (3). For example, a large signed-core integration may be performed as a bounded linear operation producing $H(W;X)$, provided that its output is jointly holomorphic on (1) and has the supplied norm there. The proof does not take the absolute value of that core integral or change its rank.

Those hypotheses are substantive. The current with all $r=N-D$ roots in (3) has $M=N$ and yields a quadratic-rank analytic norm, which is too expensive for the desired sparse estimate. To obtain (6), an exact preceding construction must identify at most $s\le D$ marked roots, preserve the complete kernel among those roots and the auxiliaries, and supply a holomorphic source for the remaining core. Extracting a signed-core symbol alone does not supply these properties.

Likewise, the marked-root contours in (3) are closed common circles. A relative root arc, a hard mean condition, or a sector projector cannot be silently replaced by that cycle. Their side currents or a justified holomorphic lift must be included before this theorem applies. The norm estimate retains the original signed annular polynomial; it makes no independent claim of angular support or action suppression.

The new usable conclusion is the bounded action of the entire completed annular polynomial at rank $O(D)$, with fixed-width holomorphic sources and only linear regulator cost. Its internal contour grouping and its norm no longer require a narrow chemical-phase tube or a total-variation bound for a complete equal-radius scalar kernel.
