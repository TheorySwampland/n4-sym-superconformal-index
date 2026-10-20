# A source-weighted quotient at a packet collision

Continuation: [the full-mode collision theorem](finite-beta-packet-collision-full-mode.md) resolves the squared quotient for both actual families at every sufficiently large packet size. [Full-class transport](finite-beta-packet-full-class-transport.md) and [the actual quotient jet](finite-beta-packet-quotient-normal-jet.md) supply the physical compact gluing used in [the complete packet bound](finite-beta-packet-compact-trace-bound.md).

Date: 2026-10-20. At the multiplier value \(\lambda=-1\), two packets of an actual three-packet Bethe family coincide. Every nonzero packet Fourier block is singular there. The physical source nevertheless has exactly the even collision factors needed for a finite Weyl quotient: after dividing each odd Bethe equation by the corresponding particle difference, the complete source-weighted proper trace is the trace of the squared-difference quotient.

This statement concerns the complete local Weyl orbit of the collision, including its intersecting branches and any nonreduced structure. It does not identify one labeled packet branch with a smooth compact component. The exact Koszul comparison below works for a proper localized class, without replacing a positive-dimensional zero fiber by individual inverse Jacobians. Determining the actual quotient equations and their remaining transverse rank is a separate requirement.

## Actual collision

Use horizontal packets at rank \(N=3k\), with notation as in [the packet normal source](finite-beta-packet-normal-trace.md):

$$
z_{a,r}=q_a\omega^r,\qquad
\omega=e^{2\pi i/k},\qquad X_a=q_a^k.
\tag{1}
$$

The effective rank-three multiplier is \(R_*\). Its ordered fiber at \(\lambda=-1\) contains the identity, because \(R_*(1)=-1\). In a regular such fiber, the other two points are inverse to one another. One may therefore choose two effective centers equal, and choose packet roots so that particles in those two packets coincide pair by pair.

Put \(d_1=D_*(1)\) and let \(d_2=d_3\) be the effective derivatives at the inverse pair. Differentiating the fiber product gives

$$
\frac1{d_1}+\frac2{d_2}=0,\qquad d_2=-2d_1.
\tag{2}
$$

The relation extends meromorphically; a degenerate identity fiber has still more zero directions. For any nonzero Fourier mode, the vector antisymmetric between the two coincident packets has eigenvalue

$$
\begin{aligned}
U_s+F_0(1)+F_0(q)+F_s(1)
&=2F_0(1)+F_0(q)\\
&=k\,[2D_*(1)+D_*(X)]\\
&=0.
\end{aligned}
\tag{3}
$$

Here \(q\) is the center ratio to the third packet and \(X=q^k\). Consequently the regular-factor elimination using \(\Delta_k=\prod_{s\ne0}\det M_s\) cannot hold on the entire unmodified compact curve when \(k>1\).

There is also an exact order constraint. Inversion of the effective configuration sends \(\lambda\) to \(\lambda^{-1}\) and \(M_s\) to \(M_{k-s}=M_s^T\). Each descended determinant is therefore reciprocal invariant. At the fixed point \(-1\), its first derivative vanishes. If it is not identically zero, (3) implies a zero of order at least two. Thus

$$
\Delta_k(\lambda)
\text{ has a zero of order at least }2(k-1)
\text{ at }\lambda=-1.
\tag{4}
$$

The full source restriction has a zero of order \(2k\), because
\(\mathcal W_*|_C=C_*[(\lambda+1)^2/\lambda]\).
The comparison of those two orders motivates a quotient calculation, but an order comparison alone does not identify the proper trace.

## Independent pair symmetry

In a local logarithmic chart, write the two particles of pair \(r\) as

$$
u_{+,r}=b_r+d_r,\qquad
u_{-,r}=b_r-d_r,\qquad 1\le r\le k.
\tag{5}
$$

The remaining coordinates, including the third packet and the independent pair centers after fixing common translation, are denoted \(b\). Swapping the two labels of pair \(r\) changes only \(d_r\) to \(-d_r\). These swaps form a local group \((\mathbb Z/2)^k\).

Choose local logarithms of the actual Bethe multipliers, and use their pair sums and differences as target coordinates. The pair difference

$$
g_r=\frac12\bigl(\log A_{+,r}-\log A_{-,r}\bigr)
\tag{6}
$$

is odd in \(d_r\). It is even in every other \(d_s\): swapping another pair only relabels two factors in its interaction product. Every pair sum and every multiplier belonging to the third packet is even under all swaps. Hence there are holomorphic functions of

$$
x_r=d_r^2
$$

such that the full local equations have the form

$$
\boxed{
G=(h(b,x),\,d_1L_1(b,x),\ldots,d_kL_k(b,x)).
}
\tag{7}
$$

This parity is an identity for the complete physical Bethe functions, not a statement about their lowest Taylor terms. Common translation and the one relation among Bethe logarithms can be removed using invariant linear combinations, so they do not spoil it.

The scalar pair source \(W(e^{2d_r})\) has a zero of order two. At a collision away from another chiral divisor, the complete source is therefore

$$
\boxed{
\Omega_G=\left(\prod_{r=1}^k d_r^2\right)
U(b,x)\,db\wedge dd_1\wedge\cdots\wedge dd_k,
}
\tag{8}
$$

with \(U\) holomorphic and invariant under all swaps. Constants such as \(4^k\), arising from the separation \(2d_r\), and the fixed determinants of the source and target linear coordinate changes are part of \(U\). Equation (8) does not discard those constants.

## Excess Koszul transformation

The trace identity can be proved at the level of the complete Koszul source class. Let

$$
F=(h,L_1,\ldots,L_k),\qquad
G=A F,\qquad
A=\operatorname{diag}(1,\ldots,1,d_1,\ldots,d_k).
\tag{9}
$$

For the diagonal entries \(a_i\) of \(A\), define a map of Koszul complexes by

$$
\boxed{
\mathcal K(F)\longrightarrow\mathcal K(G),\qquad
e_I\longmapsto\left(\prod_{i\notin I}a_i\right)e_I.
}
\tag{10}
$$

It commutes with the differential: deleting \(i\in I\) on the \(G\)-side contributes \(a_iF_i\), which supplies precisely the missing factor in the complementary product. It also commutes with \(\bar\partial\), because its coefficients are holomorphic.

In degree zero, (10) multiplies the source by \(\det A=\prod d_r\). In the highest negative degree it is the identity. It therefore preserves the compact top-component integral defining the proper trace. Applied to

$$
\Omega_F=\left(\prod_r d_r\right)U(b,x)\,db\wedge dd,
\tag{11}
$$

its degree-zero image is exactly (8). No regular-sequence assumption on the source equations is used in (10).

The proper support qualification matters. For a compact localized source class, use (10) on that entire class and localize within the complete group. The highest-degree identity then proves equality of its trace. On a nonproper local chart with no specified relative boundary, (10) is a comparison of localized classes; it does not by itself assign a numerical residue to an open piece of a continuous curve. Likewise, agreement of only the restricted degree-zero source on a reduced curve would not replace the chain map.

## Finite square quotient

The map

$$
\pi:(b,d_1,\ldots,d_k)\longmapsto(b,x_1=d_1^2,\ldots,x_k=d_k^2)
\tag{12}
$$

is finite of degree \(2^k\), and \(F=\pi^*\overline F\), where
\(\overline F=(h(b,x),L_1(b,x),\ldots,L_k(b,x))\).
The canonical differential transforms as

$$
\Omega_F=\frac1{2^k}\pi^*
\left[U(b,x)\,db\wedge dx_1\wedge\cdots\wedge dx_k\right].
\tag{13}
$$

Finite pushforward multiplies this pulled-back form by the degree \(2^k\), canceling the displayed denominator. Combining (10) and (13) gives the source-weighted trace identity

$$
\boxed{
\operatorname{Tr}^{\mathrm{proper}}_{\,h,\ dL}
\left[
\left(\prod_r d_r^2\right)U(b,d^2)\,db\wedge dd
\right]
=
\operatorname{Tr}^{\mathrm{proper}}_{\,h,\ L}
\left[U(b,x)\,db\wedge dx\right].
}
\tag{14}
$$

The two sides refer to the full compatible group and its quotient. There is no leftover factor \(2^k\), and no positivity assertion.

At an ordinary quotient point with all \(x_r\ne0\), the \(2^k\) preimages each contribute \(1/2^k\) of the quotient residue; this checks the normalization directly. At ramification the chain map and finite pushforward remain defined. The one-variable calibration is \(g(d)=d^3\) with source \(d^2\,dd\): its residue is one, as is the quotient residue of \(dx/x\).

## Branch group and first normal data

Suppose the quotient curve locally has \(x_r=c_r t+O(t^2)\), with all \(c_r\ne0\). Its preimage has \(2^{k-1}\) sign-pattern branches through the collision, distinguished by the relative signs of the \(d_r\). They can be related by Weyl permutations, but as labeled branches they meet. The original ideal \(d_rL_r\) can also carry an embedded structure at their intersection. Both are retained by (10)--(14). Applying (14) to only one selected sign branch would give an incorrect multiplicity.

The squared quotient may restore a regular transverse problem even though every original nonzero Fourier block vanishes at the collision. To establish that conclusion for a particular packet family, one must check the equations \(L_r\) after eliminating the invariant equations \(h\). Their Jacobian, and the first normal source jet obtained from it, are the relevant objects.

This also explains a limitation of the old meromorphic normal source. Off the Bethe curve,

$$
\partial_d(dL)=L+2d^2\partial_xL.
\tag{15}
$$

The first term vanishes on the curve but contributes to its normal derivative. Consequently replacing a zero of \(\Delta_k|_C\) by a removable ratio in the restricted source does not determine the correct first normal jet at the collision. The quotient equations in (14) remove that ambiguity. A scalar reference containing \(1/\Delta_k(P,Q)\) can have an off-curve pole through the collision even when its restriction to the curve is finite.

For the actual horizontal rank-six family, [the collision calculation](finite-beta-rank-six-packet-collision.md) verifies the remaining local equations. After eliminating the three invariant directions, the divided odd equations are \((x_0-x_1)u_0\) and \((x_0-x_1)u_1\), with certified nonzero units. The original ideal is therefore \((d_0(d_0^2-d_1^2),d_1(d_0^2-d_1^2))\): it has two labeled branches and an embedded point, while its square quotient is the smooth curve \(x_0=x_1\). Equation (14) applies to that full collision group. This local result does not yet identify the quotient-induced first normal source jet with a continuation of the meromorphic reference used away from the collision.

The established result is the exact complete-orbit trace transformation (14), its physical parity and source factors, and the explicit reason a single-branch meromorphic continuation is insufficient. It supplies a way to calculate the collision group, rather than deleting it from the compact period formula. These new deductions await independent review.
