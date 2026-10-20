# Transverse elimination at a resolved packet base

Date: 2026-10-20. The transverse packet reduction extends over the actual finite-target base points \(\lambda=0,\infty\), provided its Fourier constants \(c_s\) are nonzero. The extension follows from the physical simultaneous three-point blowup, not from a formal matrix rescaling. In each nonzero mode that blowup multiplies the determinant by \(w^2\), exactly canceling the pole \(c_sF(\lambda)\) with \(\lambda\asymp w^2\).

The resolved Bethe map and full physical source are holomorphic in these charts. The transverse equations remain a regular system; their elimination leaves the resolved rank-three branch and introduces no additional finite-target component near the packet base. This is a local geometric and source-extension result. It does not estimate the required chart constants as rank grows, handle the coincident-packet point \(\lambda=-1\), or bound the complete compact trace. These deductions await independent review.

## Actual simultaneous cluster

Use the cyclic subgroup, full multiplier, and Fourier conventions of [the determinant factorization](finite-beta-packet-determinant-factorization.md). There are \(k\) particles in each of three packets, so \(N=3k\). At a point over \(\lambda=0\), choose representatives of the three quotient ratios tending to

$$
(a,a,a^{-2}),\qquad a^2=t.
\tag{1}
$$

After a center relabeling, the actual \(3k\) particles form \(k\) triples

$$
z_{0,r}=b_r,\qquad
z_{1,r}=ab_r e^{w_r},\qquad
z_{2,r}=a^2b_r e^{u_r},
\qquad 0\le r<k.
\tag{2}
$$

At the packet base,

$$
b_r=b\,h^r,\qquad u_r=w_r=0.
\tag{3}
$$

For fixed rank, these triples are disjoint on the original elliptic curve. Every pair between different triples is an analytic unit for both the physical pair source \(W\) and the multiplier \(R\). To check this, such a ratio is of the form \(a^j h^\ell\), with \(j\in\{-2,-1,0,1,2\}\) and nonzero \(\ell\) modulo \(k\). A vector, scalar, or doubled-flavor divisor would identify two of the classes \(1,a^{\pm1},a^{\pm2}\) modulo \(H\), or identify a nontrivial element of \(H\) with the identity. The actual regulator excludes these identifications. The same statement includes the elliptic translates of the physical gamma divisors.

Thus the disjoint-cluster hypothesis of [the physical base resolution](finite-beta-physical-base-resolution.md) applies. The factors coupling different triples remain in the analytic unit coefficients; they are not omitted from the calculation.

## Physical finite-target chart

The actual local factorizations in each triple are

$$
R(ae^\xi)=c_a\xi^2r_a(\xi),\qquad
R(a^2e^\xi)=\frac{c_t}{\xi}r_t(\xi),
\qquad c_a c_t\ne0,
\tag{4}
$$

with analytic units \(r_a,r_t\). The source has a single simple scalar pole in \(u_r\). Consequently, after removing the common center coordinate and fixing the orientation,

$$
\Omega_N=
\frac{H(\boldsymbol b,\boldsymbol u,\boldsymbol w)}
{\prod_{r=0}^{k-1}u_r}\,
d\boldsymbol b\wedge
\bigwedge_{r=0}^{k-1}(dw_r\wedge du_r),
\qquad H\ne0
\tag{5}
$$

near the packet base. Here \(d\boldsymbol b\) denotes the \(k-1\) independent logarithmic center differentials. The full cross-triple source appears in \(H\).

Finite nonzero Bethe values force the weighted charts

$$
\boxed{u_r=w_r^2\xi_r,\qquad \xi_r\in\mathbb C^*.}
\tag{6}
$$

This condition is imposed separately by the two extreme multipliers of each triple. It follows because all external multipliers are units. In these actual birational charts, every Bethe multiplier extends holomorphically as a nonzero function, and

$$
\boxed{
\widetilde\Omega_N=
\frac{\widetilde H}{\prod_r\xi_r}\,
d\boldsymbol b\wedge
\bigwedge_r(dw_r\wedge d\xi_r).
}
\tag{7}
$$

The form is holomorphic and nonzero. The cancellation is the physical scalar pole against the Jacobian \(du_r\wedge dw_r=w_r^2d\xi_r\wedge dw_r\), for each triple.

The part of the finite target near (3) has every \(\xi_r\) close to a finite nonzero value. The limits \(\xi_r=0,\infty\) are excluded by the finite nonzero extreme multipliers and their external unit factors. Thus (6) covers the finite-target directions over the packet base under consideration.

## Resolved packet surface

The simultaneous cyclic packet symmetry lifts to (6). Its fixed surface is

$$
b_r=b\,h^r,\qquad
w_r=w,\qquad
\xi_r=\xi.
\tag{8}
$$

The common \(b\) is removed by the gauge quotient, leaving the two coordinates \(w,\xi\). It is the weighted base chart of the effective rank-three packet surface.

On the continuous branch, let

$$
c_H=[w^2]\,R_H(ae^w),\qquad c_H\ne0.
$$

The double zero of the quotient multiplier gives

$$
\lambda=c_Hw^2[1+O(w)].
\tag{9}
$$

The third inverse branch is a simple zero at \(a^{-2}\), so the outer coordinate has \(u=w^2\xi(w)\), with \(\xi(0)\ne0\). This is exactly the branch selected by (8).

## Fourier Jacobian in the physical chart

Before resolution, use the logarithmic position coordinates of each triple. Their differential relative to \((\log b_r,w_r,\xi_r)\) is

$$
\begin{pmatrix}
d\log z_{0,r}\\
d\log z_{1,r}\\
d\log z_{2,r}
\end{pmatrix}
=B_r
\begin{pmatrix}
d\log b_r\\
dw_r\\
d\xi_r
\end{pmatrix},
\qquad
B_r=
\begin{pmatrix}
1&0&0\\
1&1&0\\
1&2w_r\xi_r&w_r^2
\end{pmatrix}.
\tag{10}
$$

In particular,

$$
\det B_r=w_r^2.
\tag{11}
$$

On the fixed surface all \(B_r\) coincide. The discrete Fourier transform in the triple label therefore decomposes this actual coordinate change into the same \(3\times3\) matrix \(B(w,\xi)\) in every character. For \(s\ne0\), the resolved logarithmic target block is

$$
\widetilde M_s=M_s B(w,\xi),
\qquad
\det\widetilde M_s=w^2\det M_s.
\tag{12}
$$

The matrices \(\widetilde M_s\) are holomorphic at \(w=0\), because they are derivatives of the holomorphic resolved map in (6). They need not be interpreted by multiplying separately singular entries at zero.

Apply the exact complete-curve factorization
\(\det M_s=c_sF(\lambda)\). Equations (9) and (12) imply

$$
\boxed{
\det\widetilde M_s\big|_{w=0,\ \xi=\xi(0)}
=\frac{c_s}{c_H}.
}
\tag{13}
$$

Thus all nonzero Fourier directions are regular at the physical base precisely when all \(c_s\ne0\). The \(w^2\) factor in (12) is the determinant of the genuine simultaneous blowup chart (6); it is not an independently chosen rescaling of a polar eigenvector.

## Exact local elimination

Use local logarithms of the resolved multipliers near the target \(A_i=1\). Their nonzero Fourier components vanish identically on the fixed surface (8), by equivariance. If all constants \(c_s\) are nonzero, (13) makes their normal Jacobian invertible. The holomorphic implicit function theorem then gives

$$
\boxed{
\{\text{nonzero target Fourier components vanish}\}
=\{\text{resolved packet surface}\}
}
\tag{14}
$$

in a neighborhood of the base point.

This is the same uniqueness mechanism as the ordinary packet elimination, now applied in the actual holomorphic base chart. It excludes an additional finite-target branch leaving the packet surface inside that neighborhood.

The remaining two equations are the effective three-particle equations in their weighted base chart. One extreme multiplier has nonzero derivative with respect to \(\xi\). Its equation therefore defines a smooth graph \(\xi=\xi(w)\). The exact continuous branch lies on that graph and satisfies the second equation identically, so the common ideal is precisely the reduced principal ideal of the branch. Combining this fact with (14), the complete local finite-target ideal consists of the regular transverse equations and that single reduced curve equation.

Consequently there is no additional exceptional finite-target component or multiplicity at these resolved packet bases. The assertion is local at each such base; it is not a classification of every Bethe component at rank \(3k\).

## Source extension after elimination

Partial residue in the regular directions of (14) is legitimate for the holomorphic form (7). Its normal denominator has the restriction

$$
\prod_{s=1}^{k-1}\det\widetilde M_s
=C_\perp\,[w^2F(\lambda)]^{k-1},
\qquad C_\perp=\prod_{s=1}^{k-1}c_s.
\tag{15}
$$

Every factor in (15) has a nonzero finite limit when \(C_\perp\ne0\).

The source cancellation is also visible in the original packet formula. The full coordinate Jacobian from (6) contributes \(w^{2k}\) on the packet surface, while the uncontracted source is \(K F(\lambda)^k\). Division by (15) leaves a nonzero constant multiple of

$$
w^2F(\lambda)\,dw\wedge d\xi.
\tag{16}
$$

By (9), \(w^2F(\lambda)\to c_H^{-1}\). Fixed Fourier and effective-center coordinate normalizations multiply (16) by nonzero constants; they do not affect its holomorphic extension. The normalization away from the base remains the one fixed by the cofactor formulas for the horizontal and vertical packet families.

This argument proves extension of the induced source itself, rather than only regularity of its restriction as a scalar function of \(\lambda\). The physical period line and its source descent are carried through the same regular-factor elimination. Changing a physical period representative multiplies the local source by an analytic unit made from the resolved multipliers, as in the original finite-target construction. No new arbitrary scalar trivialization is introduced.

## Inverse base and scope

Inversion carries the zero fiber of \(R_H\) to its pole fiber. The corresponding \(k\) triples at \(\lambda=\infty\) admit the inverse physical base charts. The full physical source changes by the prescribed period unit and orientation, and the same calculation gives the nonzero resolved transverse determinants there. Thus (13)–(16) apply to every ordered packet base above zero and infinity.

For the vertical actual sequence, the nonzero constants are established for all sufficiently large ranks by [the vertical uniform spectral calculation](finite-beta-vertical-packet-uniform-jet.md). The local extension therefore applies unconditionally in that range. For a horizontal rank, its use requires the corresponding nonvanishing statement for all \(c_s\); the extension does not prove that spectral hypothesis.

The conclusion closes the geometric base-extension issue for these packet components when the constants are nonzero. It does not provide a uniform bound on the source's first normal jet in the resolved base charts as \(k\to\infty\). Nor does it resolve the different locus \(\lambda=-1\), where the particles themselves coincide and every nonzero Fourier block vanishes. A full compact trace estimate still needs that collision's proper grouping, the relevant quotient-rank conditions, and quantitative control of the normal and period pairing.
