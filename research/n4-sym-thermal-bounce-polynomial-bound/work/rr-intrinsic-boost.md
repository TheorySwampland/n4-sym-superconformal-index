# Intrinsic RR boost-current correction

The full-Lorentz raw operator stated in [konishi-covariant-background.md](konishi-covariant-background.md) has an intrinsic RR contribution omitted from the earlier spatial-current compression. In the same canonical inverse-picture frame, the mixed background receives

\[
\boxed{\delta U^{\times}_{R,\rm intrinsic\ boost}=\frac{154}{81}k,
\qquad U^{\times}_{R,\rm intrinsic}=-\frac{170}{81}k,\qquad k=f^2/16.}
\tag{1}
\]

This is a correction to the compression of the **specified raw operator**. It is not a new physical mass determination. No compensating projection or string-field contact has been derived that would remove (1); the global physical field dictionary remains open.

## Nonzero inverse-picture matrix element

The intrinsic current operator is

\[
U_{\rm cur}=H_{PQMN}\mathsf J_L^{PM}\mathsf J_R^{QN},
\tag{2}
\]

with the full Lorentz-current zero modes, not only the spatial rotations. The canonical $B\otimes B$ dual selects the $B\otimes B$ part of the RR image ket. Each chiral boost has a spin part that remains nonzero in this pairing, even when its vector-oscillator part points in the temporal direction. The [directional calculation](rr-directional-frame.md), equations (3a)–(8), already established the exact cross-spin trace

\[
\boxed{
\langle\widetilde R,\mathsf J_L^{0i}\mathsf J_R^{0j}R\rangle
=\frac{77}{324}r_i\delta_{ij},
\quad r_i=\begin{cases}-1,&1\leq i\leq4,\\+1,&5\leq i\leq9.\end{cases}}
\tag{3}
\]

Both fixed-dual spin boosts acquire the same sign under the rest $\Gamma^0$ intertwiner, so those signs cancel in (3). The two-vector term has a temporal oscillator on each side and vanishes against the rest dual. Terms with one vector boost also vanish. Thus (3) is precisely the full cross-chiral boost expectation needed in (2), with no intermediate physical projection silently inserted between a current and the pairing.

The earlier argument that spatial currents commute with the rest picture map controls the rotation terms but does not permit dropping (3). The new issue is visible only after retaining the canonical dual and boost action; it does not affect the NSNS tensor result, whose boost images have temporal tensor indices and zero cross-chiral overlap with the rest dual.

## Hessian contraction

For each spatial $i$, antisymmetry of the currents makes the coefficient multiplying (3)

\[
H_{00ii}-H_{0ii0}-H_{i00i}+H_{ii00}.
\tag{4}
\]

The mixed TT Hessian has

\[
H_{00ii}=-\frac{29k}{35}j_i,\quad
H_{0ii0}=H_{i00i}=\frac{k}{14}j_i,\quad
H_{ii00}=-\frac{k}{35}j_i,
\]

where $j_i=(1,1,1,1,-1,-1,-1,-1,0)$. Hence (4) equals $-kj_i$ exactly. Since $\sum_i j_ir_i=-8$,

\[
\delta U^{\times}_{R,\rm intrinsic\ boost}
=-\frac{77k}{324}\sum_i j_ir_i
=\frac{154k}{81}.
\tag{5}
\]

The spatial-current contribution remains $-4k$. The mixed tidal diagonal remains zero; the selected RR $B\otimes B$ component has no bosonic oscillator for the normal-ordered quadratic $Y$ operator to preserve and return to that dual. Thus (5) proves (1) within (2).

For either self-null background, the same rest boost contraction is proportional to $\sum_{i=1}^8r_i=0$, so its new intrinsic boost diagonal is zero. This does not make its directional/normal frame term vanish: that separate term was calculated in [rr-self-null-frame.md](rr-self-null-frame.md).

## Corrected packet subtotal

In the $(44,84,R)$ rest packet, the mixed intrinsic compression of (2) plus the stated tidal term is now

\[
\boxed{U_{\rm intrinsic}^{\times}
=k\operatorname{diag}\left(-4,-4,-\frac{170}{81}\right).}
\tag{6}
\]

On either first-order bright scalar, with RR weight one half, its background expectation is $-247k/81$. Adding only the previously calculated mixed projected-state term $5k$ and the round four-point finite part zero gives

\[
\boxed{\delta M^2_{\rm intrinsic,mixed\ subtotal}=\frac{158}{81}k.}
\tag{7}
\]

Equation (7) replaces the earlier $k$ subtotal in the same restricted accounting. Including the now known local mixed RR frame term $-44k/135$, with the same one-half weight, gives the larger accounting subtotal

\[
\frac{158}{81}k-\frac{22}{135}k=\frac{724}{405}k.
\tag{8}
\]

Neither (7) nor (8) is a covariant mass. They exclude the self-null completion and the full wavefunction/action matching.

## Superseded statement

The following earlier statements require this linked correction:

* [konishi-background-insertion.md](konishi-background-insertion.md), “RR entry in the canonical rest frame”: its common $-4k\mathbf1$ intrinsic matrix includes only the spatial-current contribution to the RR entry.
* [konishi-quadratic-combination.md](konishi-quadratic-combination.md), the common intrinsic matrix and the boxed $k=f^2/16$ mixed subtotal: replace them by (6) and (7) for the stated raw full-Lorentz operator.
* [konishi-covariant-background.md](konishi-covariant-background.md), references to the inherited mixed intrinsic subtotal: the raw differential operator remains the operator used here, but that inherited number is superseded.

The NSNS diagonal $-4k$, the cubic derivative, the four-point finite component and the separate directional-frame calculations are unchanged by this correction. A physical SFT projection/contact could alter the relation between the raw operator and a local scalar action; such a term would need an explicit derivation and cannot be presumed to restore the old number.

The non-rest continuation and the cancellation between mixed and self-null intrinsic velocity terms are evaluated in [rr-ads-momentum-slice.md](rr-ads-momentum-slice.md). The exact symbolic contraction is reproduced by `uv run research/n4-sym-thermal-bounce-polynomial-bound/work/rr-scalar-slice.py`.
