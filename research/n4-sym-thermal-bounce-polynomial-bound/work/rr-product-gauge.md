# Product-invariant TT background

**Correction:** the coordinate change and frame image below are unchanged. The subsequent complete-metric scalar value $488k/567$ omitted the [same-chirality connection mode](same-chirality-connection.md) and is replaced by $1496k/567$ in the revised displayed matter subtotal. The new term also adds $k\sqrt{70}W/45$ to the physical RR source.

The preferred sphere direction in the null-split TT metric can be removed by an explicit residual TT diffeomorphism. In the resulting product-invariant TT representative, the computed RR frame image has no sphere $14$ component and its scalar compression is constant throughout $p_S=0$. The remaining off-packet scalar image is nonzero and is calculated separately in [rr-offpacket.md](rr-offpacket.md).

This changes the coordinate representative of the same Freund–Rubin curvature. It does not add a fitted interaction or identify a physical mass.

## Explicit metric change

For any trace-free constant tensor $J_{MN}$, write

\[
h^{\rm TT}_{MN}(J)=\frac{k}{70}\left[
Q_J\eta_{MN}+29X^2J_{MN}
-5\bigl(X_M(JX)_N+X_N(JX)_M\bigr)\right],
\quad Q_J=X^MJ_{MN}X^N.
\tag{1}
\]

The previous null-split representative is

\[
h^{\rm split}=h^{\rm TT}(J_\times)
-\frac{k}{2}r_\perp^2\bigl((dX^0)^2+(dX^9)^2\bigr),
\quad J_\times=\operatorname{diag}(0,1_4,-1_4,0),
\quad r_\perp^2=\sum_{i=1}^8(X^i)^2.
\tag{2}
\]

Define

\[
J_{\rm prod}=\eta_A-\eta_S
=\operatorname{diag}(-1,1_4,-1_5),
\qquad h^{\rm prod}=h^{\rm TT}(J_{\rm prod}).
\tag{3}
\]

Both metrics are TT, have zero linearized Weyl tensor and have the same Ricci tensor $R_{MN}=-4k(J_{\rm prod})_{MN}$. Equation (3) is manifestly invariant under the tangent product group $SO(1,4)\times SO(5)$.

Put $t=X^0$, $z=X^9$, $r_\perp^2=\sum_{i=1}^8(X^i)^2$. Their difference is exactly

\[
h^{\rm prod}_{MN}-h^{\rm split}_{MN}
=\partial_M\xi_N+\partial_N\xi_M,
\tag{4}
\]

with covariant components

\[
\boxed{
\begin{aligned}
\xi_0&=kt\left(\frac{t^2}{21}-\frac{z^2}{5}+\frac{3r_\perp^2}{70}\right),\\
\xi_9&=kz\left(\frac{t^2}{5}-\frac{z^2}{21}+\frac{3r_\perp^2}{70}\right),\\
\xi_i&=-\frac{k}{140}(t^2+z^2)X^i,\qquad1\leq i\leq8.
\end{aligned}}
\tag{5}
\]

Direct differentiation gives $\partial^M\xi_M=0$ and $\Box\xi_M=0$, so (5) preserves the TT conditions. The explicit calculation checks all metric components, rather than only their Ricci tensors. A massive string field must undergo the corresponding diffeomorphism/frame transformation when comparing physical equations in the two representatives; the local diagonal numbers alone are not invariant under this change.

## Rest frame image

Let $K_i=\widehat J^{0i}_{\rm tot}$ act on the canonical RR coefficient space and let $|R\rangle$ denote its unit reflected scalar. In the equation frame of [rr-equation-frame.md](rr-equation-frame.md), the old local CM/spin image was

\[
\frac{Y_{\rm frame}^{\rm split}}k
=\sum_{i=1}^8\left(\frac12+\frac{3j_i}{35}\right)K_i^2|R\rangle,
\qquad j_i=(1_4,-1_4).
\tag{6}
\]

The new metric has, at $p=(m,\mathbf0)$,

\[
\frac{A^{ii}}{m^2}=-\frac{k}{70}(j_i^{\rm prod}+29),
\qquad B^i=-\frac{km}{10}(9+j_i^{\rm prod})K_i,
\]

\[
A^{00}=\frac{2k m^2}{7},\qquad B^0=0,
\qquad j_i^{\rm prod}=(1_4,-1_5).
\tag{7}
\]

The canonical $B\otimes B$ component is linear in rest energy, so its second normal derivative vanishes. Its fixed-energy spatial Hessian is $(K_i^2-1)/m^2$ on that component. The equation similarity contributes the scalar shift $-26k/7$ in this representative. Combining these terms gives

\[
\boxed{\frac{Y_{\rm frame}^{\rm prod}}k
=\left[\frac47\sum_{a=1}^4K_a^2
+\frac25\sum_{s=5}^9K_s^2\right]|R\rangle.}
\tag{8}
\]

All products act in the ambient coefficient space before the final physical projection. The expression is product-group invariant.

The sphere part of (6) contains the nonsinglet

\[
-\frac{29k}{70}\left[K_9^2-\frac15\sum_{s=5}^9K_s^2\right]|R\rangle.
\tag{9}
\]

The change (8) minus (6) contains exactly its negative. Thus the sphere $14$ component found in the null-split calculation is removed by the explicit coordinate representative change, rather than by an assumed cancellation with an unknown four-point interaction.

The current-current intrinsic operator depends on the antisymmetrized Hessian, equivalently the linearized Riemann tensor. Its image is unchanged by (4). The RR tidal scalar/physical $B\otimes B$ image remains zero under the same reduction, since it contains only bosonic oscillators.

## Constant scalar slice

The canonical boost Hessians give

\[
\frac{\langle\widetilde R,Y_{\rm frame}^{\rm prod}\rangle}{k}
=\frac47\frac{80}{81}+\frac25\frac{485}{81}
=\frac{1678}{567}.
\tag{10}
\]

Adding the corrected intrinsic entry $-170k/81$ yields

\[
\boxed{\langle\widetilde R,Y_{\rm background}^{\rm prod}\rangle
=\frac{488}{567}k.}
\tag{11}
\]

The product-invariant Hessian, covariant RR section and canonical dual transport (11) to every timelike momentum with $p_S=0$. Homogeneity removes the invariant energy $\sqrt q$, so this scalar compression is constant on that slice. This explains the nonconstant velocity polynomial in the earlier split-coordinate compression: the coordinate/frame dictionary was still visible there.

Equation (11) is still only the scalar projection of a raw background image. Its off-packet component is large and nonzero. The remaining RR fluctuation interactions and state correction must be evaluated in the same product-invariant field/coordinate scheme before any scalar eigenmode or physical mass is identified.

## Reproduction

Run `uv run research/n4-sym-thermal-bounce-polynomial-bound/work/rr-product-gauge.py` to verify (4)–(5) and the residual TT conditions. Run `uv run research/n4-sym-thermal-bounce-polynomial-bound/work/rr-offpacket.py` for the projected image (8), its scalar coefficient, invariant-channel decomposition and nonzero residual. Neither calculation uses a known string mass or scaling dimension.
