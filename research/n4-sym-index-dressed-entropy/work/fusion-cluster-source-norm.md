# Source norm for a complete fusion cluster

Date: 2026-10-20. The complete pole-cluster residue admits an exact unitary-group representation. Its sharp holomorphic \(L^2\) norm is a truncated Schur Cauchy kernel. A separate \(L^1\) transfer estimate preserves an already integrated signed source and does not exchange the order of its norms. Both bounds are uniform when enclosed poles merge.

For \(O(D)\) poles and variables in a fixed common holomorphic collar, the normalized operator costs at most \(\exp(O_\rho(D^2))\), with no inverse pole-separation factor. This is useful only after the physical contour encloses the complete specified pole divisor. It does not create such a collar or permit crossing a nearby excluded provider. The new deduction awaits independent review.

## Complete contour

Use the local logarithmic coordinates and complete regular source of [fusion capacity](finite-beta-fusion-capacity.md). Let

$$
P(w)=\prod_{\alpha=1}^H(w-a_\alpha),\qquad
|a_\alpha|\le t\rho,\qquad 0\le t<1,
$$
$$
\mathcal R_{P,r}[A]
=\int_{|w_1|=\cdots=|w_r|=\rho}
\Delta(w)^2 A(w)
\prod_{j=1}^r\frac{dw_j}{2\pi iP(w_j)}.
\tag{1}
$$

Every circle is counterclockwise. The source \(A\) is jointly holomorphic on a neighborhood of the closed polydisk. It includes all regularized parent factors, regularized pair factors, spectator interactions, and any original source dependence. No factorization in the child variables is assumed.

The capacity identity gives \(\mathcal R_{P,r}=0\) when \(r>H\). Assume below that \(1\le r\le H\), and put

$$
d=H-r,\qquad a_r=\frac{r(r-1)}2,\qquad b_\alpha=a_\alpha/\rho.
\tag{2}
$$

Only the symmetric part of \(A\) contributes, so it is enough to discuss symmetric \(A\). Symmetrization is a contraction in each norm used below.

For eigenvalues \(z_j=e^{i\theta_j}\) of a Haar-distributed \(U\in U(r)\), the normalized Weyl measure is

$$
d\nu_r(z)=\frac{|\Delta(z)|^2}{r!(2\pi)^r}\,d^r\theta.
\tag{3}
$$

The elementary identities

$$
\Delta(z)^2=(-1)^{a_r}\left(\prod_jz_j^{r-1}\right)|\Delta(z)|^2,
\qquad
P(\rho z)=\rho^Hz^H\prod_\alpha(1-b_\alpha/z)
$$

give the exact formula

$$
\boxed{
\frac{\mathcal R_{P,r}[A]}{(-1)^{a_r}r!}
=
\rho^{-rd}
\int_{U(r)}
A(\rho z)\det(U)^{-d}
\prod_{j=1}^r\prod_{\alpha=1}^H
(1-b_\alpha/z_j)^{-1}\,d\nu_r(z).
}
\tag{4}
$$

This is an identity for the original contour functional. The positive Haar measure is a representation of its Vandermonde coefficient extraction, rather than a replacement of the physical source by a positive density.

## Sharp holomorphic norm

Write

$$
\|A\|_{\rho,2}^2
=\int_{U(r)}|A(\rho z)|^2\,d\nu_r(z).
\tag{5}
$$

Schur polynomials of length at most \(r\) form an orthonormal basis in the symmetric holomorphic subspace. The Cauchy identity therefore identifies the representing vector of the normalized functional in (4) as

$$
K_b(z)
=\det(U)^d
\prod_{j,\alpha}(1-\overline b_\alpha z_j)^{-1}
=\sum_{\ell(\mu)\le r}
\overline{s_\mu(b)}\,s_{\mu+d^r}(z).
\tag{6}
$$

The series converges uniformly on the unit torus because \(|b_\alpha|\le t<1\). Hence the exact squared norm of this representing vector is

$$
\mathcal H_{r,H}(b)
=\sum_{\ell(\mu)\le r}|s_\mu(b_1,\ldots,b_H)|^2,
\tag{7}
$$

and

$$
\boxed{
\frac{|\mathcal R_{P,r}[A]|}{r!}
\le
\rho^{-r(H-r)}
\mathcal H_{r,H}(a/\rho)^{1/2}\,
\|A\|_{\rho,2}.
}
\tag{8}
$$

The constant is sharp on this holomorphic Hilbert space: take \(A(\rho z)\) proportional to \(K_b(z)\). This source extends beyond the unit torus, so sharpness does not require a nonholomorphic boundary datum.

Enlarging the sum in (7) and using the ordinary Cauchy identity gives

$$
\mathcal H_{r,H}(b)
\le
\prod_{\alpha,\beta=1}^H
(1-b_\alpha\overline b_\beta)^{-1}
\le (1-t^2)^{-H^2}.
\tag{9}
$$

The middle product is real and positive, as follows either from its nonnegative Schur expansion or by pairing the off-diagonal factors. The last inequality follows from \(|1-b_\alpha\overline b_\beta|\ge1-t^2\). Thus

$$
\boxed{
\frac{|\mathcal R_{P,r}[A]|}{r!}
\le
\rho^{-r(H-r)}(1-t^2)^{-H^2/2}\,
\|A\|_{\rho,2}.
}
\tag{10}
$$

At \(a_1=\cdots=a_H=0\), the factor \(\mathcal H\) is exactly one. Formula (8) then reduces to the rectangular Schur-coefficient norm of the single-pole fusion operator. At saturation \(r=H\), it is the reproducing-kernel bound for the exact source evaluation already established in the capacity note.

## Integrated signed source

For applications, an \(L^1\) estimate in original variables may be available without the mixed norm needed by (8). The following transfer uses that estimate directly.

Let \(x\) range over an original measure space \((X,\mu)\), and allow both \(P_x\) and \(A_x\) to depend on \(x\). Assume all poles satisfy the same bound \(|a_\alpha(x)|\le t\rho\). Suppose the regular source obeys

$$
\sup_{z\in\mathbb T^r}
\int_X |A_x(\rho z)|\,d\mu(x)\le M.
\tag{11}
$$

The original signed core may already have been integrated in the definition of \(A_x\). Equation (11) estimates that actual complex source, without undoing its internal cancellation.

On the unit torus,

$$
\left|
\det(U)^{-d}
\prod_{j,\alpha}(1-b_\alpha(x)/z_j)^{-1}
\right|
\le(1-t)^{-Hr}.
\tag{12}
$$

Apply (4), the triangle inequality, and Tonelli's theorem with the probability measure (3). This gives

$$
\boxed{
\frac1{r!}
\int_X|\mathcal R_{P_x,r}[A_x]|\,d\mu(x)
\le
\rho^{-r(H-r)}(1-t)^{-Hr}M.
}
\tag{13}
$$

In particular, the same right side bounds the modulus of the signed \(x\)-integral. The pole positions may depend on \(x\); their dependence has not been frozen.

The hypothesis (11) does not generally control \(\int_X\|A_x\|_{\rho,2}\,d\mu(x)\). Therefore one cannot infer (13) by inserting (11) into (8) and interchanging \(L^1\) and \(L^2\). Formula (12) supplies the required direct argument.

If (11) has a Fourier-dependent right side \(M(\lambda)\), the same function passes through (13). In a physical application, the original real Fourier marks remain in \(A_x\); the auxiliary contour identity introduces no new mark and no new exponential Fourier factor.

## Degree and regulator cost

With the physical normalization \(1/r!\), no additional factorial occurs in (10) or (13). If \(H,r\le C D\), \(\rho\) is a fixed source scale, and \(t\le t_0<1\), then

$$
\log^+\!\left[
\rho^{-r(H-r)}(1-t)^{-Hr}
\right]
\le C_{\rho,t_0}D^2.
\tag{14}
$$

There is no dependence on the minimum separation among the \(a_\alpha\). Arbitrarily many of them may coalesce. For example, when \(\rho\) is proportional to a fixed temperature \(\beta\), this elementary allowance is \(O(D^2[1+|\log\beta|])\). It is compatible with absorbing a quadratic deficit error into a negative \(ND/\beta^2\) term for sufficiently small \(D/N\), provided the actual source bound \(M\) has the needed form.

The fixed collar is essential. If the only legal circle has \(\rho\asymp\delta\), then the factor \(\rho^{-r(H-r)}\) may itself carry a quadratic regulator power. If poles lie within \(O(\delta)\) of that circle, the factor \(1-t\) may do the same. The operator identity does not remove these geometric losses.

For [the two-scalar outgoing current](double-scalar-provider-outgoing-capacity.md), an outgoing pool has excluded inverse-provider nodes only \(O(\delta)\) away. Those nodes cannot be absorbed into a holomorphic source on a fixed larger circle. For [the residual shell flow](double-scalar-residual-shape-flow.md), later shell slots create new scalar images above an earlier endpoint. A complete-current construction must account for these additional poles and its inherited faces before a fixed-collar application of (13) is available.

The advance is therefore a precise source-transfer estimate for every unsaturated complete cluster, supplementing the exact saturated evaluation. Establishing the required physical common collar for the unresolved coupled shells remains a separate problem.
