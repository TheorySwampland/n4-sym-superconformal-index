# Rank-two bath transfer

Date: 2026-10-23. Batch 31. This note gives an exact positive lattice expansion of the determinant layer, an independent rank-two interpretation of the first-thermal-degree theorem, and an explicit infinite family of cancellations between bath partitions. It does not prove the generic normalized packet conjecture. In particular, positivity of a fixed bath, a fixed row difference, or each individual source path is not asserted.

## Rank-two moment

Write a bath partition as \(\nu=(j+d,j)\), with \(j,d\ge0\), and put

\[
w_{j,d}=W_2D_{2,(j+d,j)}
=\frac1{(h;h)_j}
\prod_{a=j}^{j+d}\frac1{1-h^au}
\prod_{a=j+d}^{\infty}\frac1{1-h^au^2}.
\tag{1}
\]

The rank-two Macdonald recurrence is the continuous-ultraspherical Jacobi recurrence

\[
T P_d=P_{d+1}+F_dP_{d-1},\qquad
F_d=\frac{(1-h^d)(1-u^2h^{d-1})}
{(1-uh^d)(1-uh^{d-1})},\quad F_0=0.
\tag{2}
\]

Here the determinant factor is removed in passing to the \(SU(2)\) variable. The paired source is the even moment, so the full packet is

\[
\mathcal S_{2,r}=\sum_{j,d\ge0}q^{2j+d}w_{j,d}(T^{2r})_{dd}.
\tag{3}
\]

Thus every source term is a closed up/down path of length \(2r\) on the nonnegative integers, with each downward step from height \(a\) carrying \(F_a\). The determinant layer \(j\) does not enter the path weight. For \(r=1\), the diagonal moment is \(F_d+F_{d+1}\).

## Positive lattice expansion

Define

\[
H_d(q,h,u)=\sum_{j\ge0}q^{2j+d}w_{j,d}.
\]

Then the following identity is exact as a formal series:

\[
\boxed{
H_d=
\sum_{b,k,l\ge0}
\frac{q^{d+2l}u^{b+2k}h^{dk+bl+kl}}
{(h;h)_k(h;h)_l}
{d+b\brack b}_h.
}
\tag{4}
\]

Every term on the right has nonnegative coefficients. The index \(l\) is the original determinant layer; this parametrization does not eliminate the bath sum. It replaces the infinite \(u\)-denominator interval by an explicit positive lattice sum. Summing (4) over \(d\) makes the exact \(q\leftrightarrow u\) symmetry visible through \((d,b,k,l)\leftrightarrow(b,d,l,k)\).

The shortest derivation expands the finite product in (1) by the Gaussian-binomial generating function and its infinite product by Euler's identity. A hypergeometric derivation, useful for other parameter transformations, is as follows. Use

\[
W_2=\frac1{(1-u)(u^2;h)_\infty}
\]

and first express the determinant-layer sum as

\[
H_d=q^dW_2\frac{(u^2;h)_d}{(hu;h)_d}
{}_2\phi_1\left(\begin{matrix}u^2h^d,u\\uh^{d+1}\end{matrix};h,q^2\right).
\tag{5}
\]

Heine's transformation, followed by cancellation of the finite factors against the infinite prefactor, gives

\[
H_d=q^d
\frac{(u^2q^2h^d;h)_\infty}
{(q^2;h)_\infty(u^2h^d;h)_\infty}
\sum_{b\ge0}
\frac{(h^{d+1};h)_b(q^2;h)_b}
{(u^2q^2h^d;h)_b(h;h)_b}u^b.
\tag{6}
\]

Now \((h^{d+1};h)_b/(h;h)_b={d+b\brack b}_h\). The remaining product in the summand is

\[
\frac{(u^2q^2h^{d+b};h)_\infty}
{(q^2h^b;h)_\infty(u^2h^d;h)_\infty}
=\sum_{k\ge0}
\frac{u^{2k}h^{dk}}
{(h;h)_k(q^2h^{b+k};h)_\infty}.
\]

A final Euler expansion of the last reciprocal product proves (4). All the transformations may first be performed at strict radii and then read coefficientwise. The identities used here are standard Heine and \(q\)-binomial transformations; equation (4) is their specific application to the full determinant layer.

Equation (4) does not make \(H_d(T^{2r})_{dd}\) coefficientwise positive. Fixing the thermal degree inside \(H_d\) selects one original bath, and the known fixed-bath counterexample survives.

## Exact partner of the negative bath

The obstruction in the [normalized packet note](ward-native-normalized-packet-conjecture-30.md) is part of an infinite family. For every \(j\ge2\), the two bath partitions

\[
\nu_-=(j+2,j),\qquad \nu_+=(j+1,j+1)
\]

have the same thermal degree \(2j+2\). Their normalized \(r=1\) contributions satisfy

\[
[hu^2]\frac{w_{j,2}(F_2+F_3)}{(1-h)^2}=-1,
\qquad
[hu^2]\frac{w_{j+1,0}F_1}{(1-h)^2}=+1.
\tag{7}
\]

This is an exact transfer from the longer row to the shorter row, not a cancellation between endpoints of a fixed bath.

Indeed, for \(j\ge2\), both weights in (7) are \(1+h+O(h^2)\), while

\[
F_1=1+u+h(u^2-1)+O(h^2),\quad
F_2=1+h(u-u^2)+O(h^2),\quad
F_d=1+O(h^2)\ (d\ge3).
\]

Multiplication by \((1-h)^{-2}=1+2h+O(h^2)\) proves (7). This exhibits the precise cancellation that a fixed-bath absolute estimate discards.

Keeping the outer baths as well gives the complete all-thermal-degree identity

\[
\boxed{
[hu^2]\mathcal F_{2,1}(q,h,u)
=6+11q+9q^2+7q^3+\frac{6q^4}{1-q}.
}
\tag{8}
\]

For thermal degree at least four, the \(j=0\) outer bath contributes six, the \(j=1\) bath contributes zero, and all interior contributions either vanish or cancel in the pair (7). The four remaining degrees follow directly from (1)--(2). This is an exact infinite coefficient slice, not an extrapolation from a box. A small exact Haar computation through thermal degree ten reproduces \(6,11,9,7,6,6,\ldots\), solely as a check of the derived formula.

## Single-variable reduction

For possible further resummation, set \(z=z_1/z_2\). Up to the diagonal factor independent of \(z\), the Haar-weighted density is

\[
\mathcal W(z)=
\frac{(z,z^{-1},quz,qu/z;h)_\infty}
{(qz,q/z,uz,u/z;h)_\infty},
\]

and the source is \((2+z+z^{-1})^r\). Its exact Pearson quotient is

\[
\frac{\mathcal W(hz)}{\mathcal W(z)}
=\frac{(hz-1)(hz-qu)(1-qz)(1-uz)}
{(1-z)(1-quz)(hz-q)(hz-u)}.
\tag{9}
\]

This is a degree-four basic-hypergeometric weight. The elementary square-root/base-splitting identification with an Askey--Wilson weight requires the special locus \(h=(qu)^2\); it does not provide a reduction at three independent parameters. Existing real-parameter positivity of continuous-ultraspherical Poisson kernels does not by itself establish joint Taylor coefficient positivity. The [original Gasper--Rahman paper](https://epubs.siam.org/doi/10.1137/0514034) treats positivity of that real kernel, a different assertion.

## First-degree path interpretation

The all-rank first-thermal-degree result is recorded in [the first-coefficient theorem](ward-native-first-thermal-coefficient-31.md). At rank two there is a particularly short independent path interpretation. On the \(q=0\) Whittaker face,

\[
\mathcal S_{2,s}(0,h,u)
=\frac1{(u^2;h)_\infty}\sum_{d\ge0}u^d M_s(d).
\]

Every closed bridge of length \(2s\) has \(s\) downward weights \(1-h^a\). Thus \(P_s(d)=M_s(d)/(1-h)^s\) has nonnegative coefficients. Shifting a bridge up one level increases every downward factor from \([a]_h\) to \([a+1]_h\), and adds further valid bridges. Therefore \(P_s(d+1)-P_s(d)\) is coefficientwise nonnegative. Telescoping in \(d\) proves positivity of \((1-u)\mathcal S_{2,s}(0,h,u)/(1-h)^s\).

The exact identity

\[
[q]\mathcal S_{2,r}(q,h,u)
=\frac{1-u}{1-h}\mathcal S_{2,r+1}(0,h,u)
\]

then proves the rank-two case after the prescribed normalization, leaving the positive factor \((1-h)^{-r}\). This argument explains why a difference of neighboring bath heights, rather than a fixed bath, can carry positivity.

## Mehler factor and its obstruction

Let \(x=w+w^{-1}\), \(z=w^2\), and let \(\mu_h\) be the normalized continuous \(h\)-Hermite measure. In constant-term convention,

\[
\int g(x)d\mu_h(x)
=\frac{(h;h)_\infty}{2}\operatorname{CT}_w
(w^2,w^{-2};h)_\infty g(w+w^{-1}).
\]

The diagonal Poisson--Mehler kernel is

\[
K_t(x,x)=
\frac{(t^2;h)_\infty}
{(t;h)_\infty^2(tw^2,tw^{-2};h)_\infty}.
\]

Direct cancellation of the products in the original integral gives

\[
\boxed{
\mathcal S_{2,r}
=C(q,u;h)\int x^{2r}
\frac{K_q(x,x)K_u(x,x)}{K_{qu}(x,x)}\,d\mu_h(x),
\quad
C(q,u;h)=\frac{(q^2u^2;h)_\infty}
{(q^2;h)_\infty(u^2;h)_\infty}.
}
\tag{10}
\]

The scalar factor \(C\) has nonnegative coefficients by the rank-one \(q\)-binomial identity. Nevertheless neither of two natural normalizations admits a coefficientwise positive path model on its own.

First, the probability-normalized first moment satisfies the exact relation

\[
[q]\frac{\mathcal S_{2,1}(q,0,u)}{\mathcal S_{2,0}(q,0,u)}
=1-u^2.
\tag{11}
\]

For example this follows immediately from

\[
[q^0]\mathcal S_{2,0}=\frac1{(1-u)(1-u^2)},\quad
[q]\mathcal S_{2,0}=\frac1{1-u},
\]
\[
[q^0]\mathcal S_{2,1}=\frac1{(1-u)^2},\quad
[q]\mathcal S_{2,1}=\frac{2+u}{1-u}
\qquad(h=0).
\]

Second, even the unnormalized loop integral in (10), with its scalar factor removed, has negative coefficients:

\[
[q^2u^2]\frac{\mathcal S_{2,0}(q,0,u)}{C(q,u;0)}=-1,
\qquad
[q^2u^2]\frac{\mathcal S_{2,1}(q,0,u)}{C(q,u;0)}=-2.
\tag{12}
\]

These are exact finite-degree identities. Here
\(C(q,u;0)^{-1}=1-q^2-u^2+2q^2u^2+\cdots\), while the relevant \(q^2u^2\) coefficients of \(\mathcal S_{2,0}\) and \(\mathcal S_{2,1}\) are respectively one and two. The boundary coefficients displayed above complete the calculation.

Thus the real nonnegativity of the Mehler loop weight, or a positive-real bridge interpretation, cannot by itself prove joint Taylor positivity. Any successful coefficientwise path construction must combine the scalar factor \(C\) with the loop paths before counting. Equations (11)--(12) do not contradict positivity of the full packet; the rational face of that packet is already proved.

## Remaining obstruction

The desired generic statement would require a weight-preserving cancellation or positive reorganization of all the Jacobi paths in (3), after the thermal degree has been fixed and the determinant layers are summed. Formula (7) shows the simplest row-transfer pairing that such an argument must contain. Formula (4) gives a symmetric positive parametrization, and (10) identifies the exact Mehler loop including its indispensable scalar factor. The factorized models in (11)--(12) are obstructed. Neither the full generic positivity nor the all-rank polynomial-gap bound follows yet.
