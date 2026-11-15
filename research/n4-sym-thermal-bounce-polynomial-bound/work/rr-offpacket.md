# RR off-packet background image

**Correction:** the image called complete below is the previously retained current/frame/tidal subset. The [new connection mode](same-chirality-connection.md) adds $k[(16/9)R+(\sqrt{70}/45)W]$. The revised displayed product-gauge image is $k[(1496/567)R+(2951\sqrt{70}/2835)W]$. The current-only decomposition and first-order flux closure remain valid; the old full-image norm and source coefficients are no longer complete.

The source calculated here is now resolved within the enlarged first-order block in [rr-coupled-resolvent.md](rr-coupled-resolvent.md). Its nonzero value requires a state correction, not cancellation at quadratic eigenvalue order. The full metric source is recorded in [product-scalar-metric.md](product-scalar-metric.md).

The first concrete evaluation of the finite frame kernel gives a nonzero RR source outside the original scalar line. In the product-invariant TT representative, the complete raw metric image at rest is

\[
\boxed{Y_{\rm background}^{\rm prod}
=k\left[\frac{488}{567}|R\rangle
+\frac{2888\sqrt{70}}{2835}|W\rangle\right],
\qquad \langle\widetilde R,W\rangle=0,\quad \|W\|=1.}
\tag{1}
\]

The scalar coefficient is constant on the $p_S=0$ slice, but the source does not close on $|R\rangle$. Its off-packet squared norm is $16681088k^2/229635$. The calculation uses factorized chiral matrices, not a dense operator on the full $25600$-dimensional closed coefficient space.

## Finite physical projection

Each chiral coefficient space is a Lorentz vector times a Weyl spinor, of dimension $160$. A closed ket is a $160\times160$ coefficient matrix $T$. The normalized rest scalar is the reflected gamma-traceless projector, represented in the existing BMP Clifford convention. In the integer scaling of the script,

\[
\langle T,T\rangle=10368,
\qquad P_L=TT^\dagger/81,\qquad P_R=T^\dagger T/81,
\tag{2}
\]

and both chiral projectors have rank $128$. In (2), $T$ denotes the unnormalized integer coefficient matrix; the physical state is $T/\sqrt{10368}$. The final projection of a coefficient image is $P_LYP_R$. Current products are evaluated before that projection, retaining intermediate temporal and gamma-trace coefficients.

The positive Frobenius pairing after projection is the physical rest coefficient pairing obtained from the inverse-picture dual. It is used only after that reduction. It does not replace the raw image-ket norm or the indefinite ambient pairing away from the physical subspace.

A doubled chiral current has Gaussian-integer entries. Its action on a closed matrix is a left or right matrix multiplication, implemented separately. Thus successive currents never require a $25600\times25600$ matrix. The final scalar, norm and channel coefficients are exact rational numbers; their integer products are accumulated with Python integers.

## Intrinsic current image

For the full Freund–Rubin Hessian, the antisymmetrized current operator at rest is

\[
\frac{U_{\rm cur}}k
=-2\sum_{a=1}^4J_L^{0a}J_R^{0a}
+2\sum_{1\leq a<b\leq4}J_L^{ab}J_R^{ab}
-2\sum_{5\leq s<t\leq9}J_L^{st}J_R^{st}.
\tag{3}
\]

This is product-group invariant and unchanged by the residual TT coordinate change. Its scalar expectation is the corrected $-170k/81$. Its full physical norm and off-packet norm are

\[
\|U_{\rm cur}R\|^2=\frac{476900}{6561}k^2,
\qquad
\|(1-P_R^{\rm scalar})U_{\rm cur}R\|^2
=\frac{448000}{6561}k^2.
\tag{4}
\]

Define the normalized non-scalar direction by

\[
\boxed{|W\rangle
=\frac{81}{80\sqrt{70}}
\left(\frac{U_{\rm cur}}k+\frac{170}{81}\right)|R\rangle.}
\tag{5}
\]

The normal-ordered bosonic tidal operator has zero image in the final RR $B\otimes B$ coefficient space: it preserves the oscillator distinction from the other image sectors and cannot create the required fermionic-oscillator pair from them. Equation (3) therefore supplies the intrinsic physical RR image of the stated raw metric operator in this reduction.

## Invariant-channel decomposition

The [subgroup calculation](rr-subgroup-decomposition.md) gives six multiplicity-free chiral components, paired by the reflection sign. Combining each equal-sign pair into one channel gives dimensions $48$, $64$ and $16$, with weights $3/8$, $1/2$ and $1/8$ in the unit scalar. Let $E_A,E_S,E_0$ denote the corresponding chiral projectors. The evaluated image multipliers are

| Channel | Chiral component | Combined dimension | Intrinsic multiplier divided by $k$ | Product-gauge background multiplier divided by $k$ |
| --- | --- | --- | --- | --- |
| $A$ | $(3,2;4)\oplus(2,3;4)$ | $48$ | $70/9$ | $232/21$ |
| $S$ | $(2,1;16)\oplus(1,2;16)$ | $64$ | $-10$ | $-328/45$ |
| $0$ | $(2,1;4)\oplus(1,2;4)$ | $16$ | $-10/81$ | $8216/2835$ |

The table means, for example,

\[
Y_{\rm background}^{\rm prod}/k
=\left(\frac{232}{21}E_A-\frac{328}{45}E_S
+\frac{8216}{2835}E_0\right)|R\rangle.
\tag{6}
\]

These are source multipliers on the three components of $|R\rangle$, not a complete spectrum on all closed RR states. The unequal multipliers prove nonclosure of the original scalar line without relying on a norm estimate alone.

An exact stronger relation emerges from the table and the full coefficient image:

\[
\boxed{Y_{\rm background}^{\rm prod}
=\frac{361}{350}U_{\rm cur}|R\rangle
+\frac{953}{315}k|R\rangle.}
\tag{7}
\]

The script verifies this as an equality of all projected coefficients. Therefore the frame part's off-packet image is $11/350$ times the intrinsic off-packet image, with the same sign. They do not cancel. Equations (4)–(7) give (1).

## Nonsinglet in the split coordinate representative

Before the product-invariant gauge change, the equation-frame local CM/spin image is

\[
Y_{\rm frame}^{\rm split}/k
=\sum_{i=1}^8\left(\frac12+\frac{3j_i}{35}\right)
K_i^2|R\rangle,
\qquad K_i=J^{0i}_{\rm tot}.
\tag{8}
\]

Its sphere quadrupole is exactly

\[
Y_{14}=-\frac{29k}{70}
P_{\rm phys}\left(K_9^2-\frac15\sum_{s=5}^9K_s^2\right)|R\rangle,
\]

\[
\boxed{\|Y_{14}\|^2=\frac{26912}{637875}k^2,
\quad C_{SO(5)}Y_{14}=10Y_{14},
\quad \langle\widetilde R,Y_{14}\rangle=0.}
\tag{9}
\]

The intrinsic image is orthogonal to (9), and the remainder of the split-coordinate image is a product-group singlet. The complete split-coordinate background has scalar coefficient $188k/405$ and off-packet norm squared $16971506k^2/229635$. This nonsinglet is not an irreducible physical obstruction: the explicit residual TT diffeomorphism in [rr-product-gauge.md](rr-product-gauge.md) removes it. It also removes the previously observed velocity dependence of the scalar compression on $p_S=0$.

## Remaining physical calculation

The metric coordinate anisotropy is now resolved in a concrete representative. What remains in (1) is an actual product-singlet source outside the original RR scalar. A complete scalar fluctuation analysis must retain this channel and the NSNS channels reached by the first-order five-form coupling. In particular, the scalar diagonal four-point component and a projected $(B,D,R)$ state correction do not establish cancellation of the off-diagonal $\langle W|\cdot|R\rangle$ source.

The next bounded dynamical calculation is the first-order constant-flux map of the explicit state (5), followed by the corresponding off-diagonal modified four-point/state-correction entries in the product-invariant field scheme. The source vector is now specified by a finite exact projector expression; it no longer requires guessing a polarization or fitting a scalar mass. Neither a complete first-order invariant block nor its reduced quadratic eigenoperator is asserted here.

## Reproduction

Run `uv run research/n4-sym-thermal-bounce-polynomial-bound/work/rr-offpacket.py`. It computes the physical images with doubled Gaussian-integer currents; verifies the sphere $14$ Casimir and its orthogonality to the intrinsic source; constructs the six Casimir/reflection projectors; reconstructs the entire product-invariant image; and verifies (7). The command exits with code zero. The companion gauge script checks the coordinate change independently of these Clifford contractions.
