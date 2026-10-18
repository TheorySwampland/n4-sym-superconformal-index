# Stopping the two-scalar peel

Date: 2026-10-18. Stopping the inward residue construction after a fixed number of attachments gives an exact finite frontier identity. Its coefficient keeps a normalized signed functional on the variables that have not yet been assigned. The number of those variables need not be close to the original rank: arbitrarily many singleton anchors can have been completed before the stopping event. A further current or determinant identity is therefore required to obtain a large common core. This calculation awaits independent review.

The contour construction and the meaning of its Young activities are those of [double-scalar-grouping.md](double-scalar-grouping.md). The normalized first-peel recurrence is recorded in [double-scalar-primitive-inversion.md](double-scalar-primitive-inversion.md). The statement below keeps those actual history-dependent cycles. It does not replace them by a common circle.

## Frontier coefficient

Write

$$
W(x)=\frac{(1-x)(1-tu x)}{(1-tx)(1-ux)},
\qquad P(x)=W(x)W(x^{-1}),
\qquad c=\frac{1-tu}{(1-t)(1-u)}.
\tag{1}
$$

For a rank $m$ common-circle functional, use

$$
J_{m,R}[F]
=\frac{c^m}{m!}
\oint_{|z_i|=R}\prod_{i<j}P(z_i/z_j)F(Z)
\prod_i\frac{dz_i}{2\pi iz_i},
\qquad J_{0,R}[F]=F.
\tag{2}
$$

Let $A_\lambda$ be the activity of a Young cluster, including the factor $c^{|\lambda|}$, and let $\chi_\lambda$ be its content alphabet. Work initially in the generic inward chamber in which the cited peeling construction is valid. The insertion is symmetric and holomorphic on the member annulus needed by that construction.

Suppose a history has completed $p$ clusters of sizes $\ell_1,\ldots,\ell_p$, with centers $v_1,\ldots,v_p$, and is presently growing a cluster of size $\ell_*$ at center $v_*$. Define

$$
n_j=N-\sum_{i<j}\ell_i,
\qquad n_*=N-\sum_{j=1}^p\ell_j,
\qquad m=n_*-\ell_*.
\tag{3}
$$

The corresponding alphabets are $X_j=v_j\chi_{\lambda_j}$ and $X_*=v_*\chi_{\lambda_*}$. All interactions internal to and between these alphabets, and all interactions with the remaining $m$ variables, are retained. Denote the product of interactions between different alphabets by $\mathcal W_{\rm cross}$.

The original labeled Weyl factor gives the elementary identity

$$
\frac1{N!}
\left[\prod_{j=1}^p\frac{(n_j-1)!}{(n_j-\ell_j)!}\right]
\frac{(n_*-1)!}{(n_*-\ell_*)!}
=\frac1{m!\,n_*\prod_{j=1}^pn_j}.
\tag{4}
$$

The $m!$ on the right is exactly the one included in (2). Thus the frontier term, with its inherited center cycles understood, is

$$
\boxed{
\frac{A_{\lambda_*}\prod_{j=1}^p A_{\lambda_j}}
{n_*\prod_{j=1}^p n_j}
\oint_{\text{inherited center cycles}}
J_{m,\rho_{\rm frontier}}
\left[\mathcal W_{\rm cross}
F(X_1,\ldots,X_p,X_*,Z)\right]
\,d\mu(v_1,\ldots,v_p,v_*).
}
\tag{5}
$$

Here $\rho_{\rm frontier}$ is the actual remaining circle immediately after the latest crossing. It depends on the history. There is no additional factorial in the number of clusters, the number of attachments, or their sizes. Summing source evaluations or Young shapes does not change this normalization.

## Exact stopping identity

Count attachments by

$$
d=\sum_{j=1}^p(\ell_j-1)+(\ell_*-1).
\tag{6}
$$

Fix a positive integer $H$. Traverse the finite residue tree from the inward contour proof and stop a branch immediately when $d=H$. Keep each complete leaf with final deficit below $H$. Repeated use of the residue theorem gives the original functional as the sum of these complete leaves and all first-hit frontier terms (5). This is an exact cut of the residue tree; it introduces no absolute value and discards no connecting cycle.

The identity also keeps a partial active cluster at its current residue. It does not replace that cluster by its fully grown continuation. In particular, the frontier integral includes all subsequent poles inside its remaining variables rather than silently excluding histories with higher eventual deficit.

The root and content degeneracies are handled in the same grouped meromorphic sense as in the underlying inward formula. This finite stopping operation alone supplies neither a new exterior-cycle continuation nor a uniform norm through the two scalar boundaries.

At the stopping event, (3) and (6) imply

$$
\boxed{m=N-H-p-1.}
\tag{7}
$$

Although the number of nonsingleton member labels is at most $2H$, the number $p$ of already completed singleton anchors is unrestricted by $H$. Consequently (7) does not imply $m=N-O(H)$.

## Late singleton example

Already at $H=1$, consider $N-2$ completed singleton stages followed by a two-box active cluster. Then

$$
p=N-2,\qquad \ell_*=2,\qquad m=0,
\qquad
\frac{A_{\lambda_*}\prod_{j=1}^{N-2}A_{(1)}}
{n_*\prod_{j=1}^{N-2}n_j}
=\frac{c^{N-2}A_{\lambda_*}}{N!}.
\tag{8}
$$

The term still has its $N-1$ center integrals, on the cycles specified by its history, but no unassigned common-circle functional remains. Counting two nonsingleton labels therefore cannot justify applying a rank-$N-2$ compact-core estimate to this individual frontier term.

The complete deficit-one current in [double-scalar-one-current.md](double-scalar-one-current.md) supplies an additional identity that recombines singleton placements and retains a rank-$N-1$ core. It is not obtained by identifying the frontier cycles in (5) pointwise. An analogous joint current or determinant resummation, together with a valid stopped contour deformation, is the missing ingredient for the proposed fixed-$H$ remainder estimate. Equations (4)–(8) establish the exact bookkeeping and the limitation of stopping alone; they do not assert that such a resummation is impossible.
