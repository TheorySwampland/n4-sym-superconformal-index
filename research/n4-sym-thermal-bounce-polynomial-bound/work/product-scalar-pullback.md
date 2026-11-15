# Product scalar pullback

The sphere-singlet coordinate transfer from the product TT representative to product Riemann normal coordinates can be performed explicitly. It cancels the apparent sphere-coordinate dependence of the scalar kinetic operator and introduces no independent mass constant.

This statement concerns a point scalar kinetic operator. It does not prove that the projected massive string packet is already that point scalar; the remaining full BRST/action reconstruction is specified in [bright-radial-frame.md](bright-radial-frame.md).

## Coordinate change

Let $A=X_A^2$ denote the Lorentzian AdS tangent square, $S=X_S^2$ the Euclidean sphere square, and $Q=A-S$. The product TT metric is $h^{\rm TT}(J_{\rm prod})$, with $J_{\rm prod}=\eta_A-\eta_S$. Its Riemann normal-coordinate representative is

\[
h^{\rm RNC}_{MN}=\frac{k}{6}\left[
Q\eta_{MN}+X^2(J_{\rm prod})_{MN}
-X_M(J_{\rm prod}X)_N-X_N(J_{\rm prod}X)_M\right].
\tag{1}
\]

It has no mixed AdS/sphere component and reduces to

\[
h^{\rm RNC}_{ab}=\frac{k}{3}(A\eta_{ab}-X_aX_b),
\qquad
h^{\rm RNC}_{\alpha\beta}=-\frac{k}{3}(S\delta_{\alpha\beta}-X_\alpha X_\beta).
\tag{2}
\]

The difference from TT is $\partial_M\xi_N+\partial_N\xi_M$, where

\[
\xi_M=k\left[\frac8{105}QX_M-\frac{13}{105}X^2(J_{\rm prod}X)_M\right].
\tag{3}
\]

In contravariant product components,

\[
\boxed{\xi^a=-k\left(\frac A{21}+\frac S5\right)X^a,
\qquad
\xi^\alpha=k\left(\frac A5+\frac S{21}\right)X^\alpha.}
\tag{4}
\]

For a RNC sphere-singlet scalar $\phi_A(X_A)$, the corresponding TT-coordinate field is therefore

\[
\boxed{\phi_{\rm TT}
=\left[1+k\left(\frac A{21}+\frac S5\right)D_A\right]\phi_A+O(k^2),
\qquad D_A=X_A\cdot\partial_A.}
\tag{5}
\]

The sign follows from $\phi_{\rm RNC}=\phi_{\rm TT}+\xi\cdot\partial\phi_{\rm TT}$ when the metric transforms as in (3). A sphere-independent field in RNC is consequently not sphere-independent in TT coordinates. In momentum space, (5) includes derivatives of the sphere-momentum delta function; setting those derivatives to zero would omit a definite kinetic term.

## Operator calculation

The TT point-scalar operator in the convention used throughout the background calculation is

\[
K_{\rm TT}=-\Box_{10}+M^2+h_{\rm TT}^{MN}\partial_M\partial_N.
\tag{6}
\]

On a sphere-independent test function, its explicit correction is

\[
U_{\rm TT}\phi_A
=k\left[\left(\frac{3A}{7}+\frac{2S}{5}\right)\Box_A
-\frac17X^aX^b\partial_a\partial_b\right]\phi_A.
\tag{7}
\]

Put $F=A/21+S/5$. In five AdS and five sphere directions,

\[
\Box_{10}F=\frac{52}{21},
\qquad
[-\Box_{10},FD_A]
=-\frac{52}{21}D_A-\frac4{21}D_A^2-2F\Box_A
\tag{8}
\]

on sphere-independent functions. Using $D_A^2=X^aX^b\partial_a\partial_b+D_A$, equations (5)–(8) give

\[
\boxed{
K_{\rm TT}(1+kFD_A)\phi_A
=(1+kFD_A)\left[-\Box_A+M^2
+\frac{k}{3}\left(A\Box_A-X^aX^b\partial_a\partial_b-8D_A\right)\right]\phi_A
+O(k^2).}
\tag{9}
\]

Every $S\Box_A$ term cancels. The bracket is exactly the scalar operator in the AdS part of (2), including its divergence/volume term. The constant mass commutes with the pullback and is unchanged.

Thus neither the sphere-singlet embedding nor this coordinate transformation can be assigned a freely chosen curvature mass to fill another calculation. Once an actual scalar kinetic operator has been identified, (9) completes its coordinate transfer with a specified wavefunction map. A half-density representation would additionally transform the wavefunction and measure together; its zero-derivative density term would not be a change of $M^2$.

## Remaining string condition

The finite-level computation controls the rest scalar block, radial eigenframe and invariant off-packet state response. The later [charge-congruence result](flux-polar-frame.md) also closes the on-shell sphere-eigenframe difference. What remains is reconstruction of the complete second-order BRST fluctuation in the same off-shell and picture representative and its identification with the point scalar used in (6). The coordinate pullback itself is no longer an uncomputed correction.

Run `uv run research/n4-sym-thermal-bounce-polynomial-bound/work/bright-scalar-matching.py` to verify all 100 metric components in (3) and every second- and first-derivative coefficient in (9). The completed run exits with code zero.
