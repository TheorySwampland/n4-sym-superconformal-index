# Exact-wall two-site packet and period defect

Batch 59. This note examines a complete coalescing residue block associated with [the saturated two-site family](exact-wall-saturated-residue-fusion-59.md). It keeps the original annulus faces and their coefficients. The folded block is holomorphic at the positive site, and its real-root homogeneous rational residue vanishes. However, the block is not elliptic: its kernel period defect prevents interpreting that local zero as cancellation of the original nonzero annular residue family.

The grouped function still has a contour integral and an explicit inner-face correction when one tries to unfold it. Those quantities, and the full residual period \(\mathcal J_N\), are not evaluated here. No net inherited-packet cancellation or full-index pressure bound is established.

## Boundary split

Use the notation and exact physical constants of the [fusion note](exact-wall-saturated-residue-fusion-59.md):

\[
 a=-p^{17},\qquad R=p^{100},\qquad W(Rz)=W(z),
 \qquad \Phi_R(Rw)=\Phi_R(w)-1.
 \tag{1}
\]

The original index is

\[
 \mathcal I_{SU(N)}
 =\frac{C^{N-1}}{N!}
 \oint_{\prod_i\partial\mathcal B_i}
 F_N(z)\prod_i\Phi_R(z_i/b)\frac{dz_i}{2\pi iz_i},
 \tag{2}
\]

where the fixed root is \(z_N=1\), \(\mathcal B_i\) has radial exponents \((\epsilon_i,100+\epsilon_i)\), and \(0<\epsilon_i<1\) are distinct. Use the explicit common anchor \(b=-p^2\), whose needed kernel values are certified nonzero in the [scalar companion](exact-wall-fusion-pressure-59.md).

Partition the independent variables into \(n-1\) positive variables and \(m\) negative variables, so \(N=n+m\). For each positive variable write its outer or inner face as

\[
 z_i=R^{e_i}w_i,\qquad e_i\in\{0,1\},
 \qquad w_i\in C_i:=\{|w_i|=|p|^{\epsilon_i}\}.
 \tag{3}
\]

Every factor of \(F_N\) is unchanged. The positive kernel becomes \(\Phi_R(w_i/b)-e_i\), while the boundary sign is \((-1)^{e_i}\). Therefore the exact sum of the two faces is

\[
 \sum_{e_i=0}^1(-1)^{e_i}
 [\Phi_R(w_i/b)-e_i]=1.
 \tag{4}
\]

Thus (2) is exactly equal to

\[
 \frac{C^{N-1}}{N!}
 \oint_{\prod_{i\in+}C_i}
 \oint_{\prod_{j\in-}\partial\mathcal B_j}
 F_N(w,z_-)
 \prod_{j\in-}\Phi_R(z_j/b)\frac{dz_j}{2\pi iz_j}
 \prod_{i\in+}\frac{dw_i}{2\pi iw_i}.
 \tag{5}
\]

No contour has been replaced. Equation (5) is the algebraic sum of the actual outer and inner faces. In particular, it does not assign equal coefficients to a moving pole that lies outside one of the original annuli.

## Complete negative-site packet

For fixed positive variables \(w_i\in C_i\), retain, for every negative integration variable, all pole locations

\[
 \mathcal P_a(w)=\{a,aw_1,\ldots,aw_{n-1}\}.
 \tag{6}
\]

These are precisely the negative-site poles that coalesce at \(a\) as all \(w_i\to1\). The pole at \(a\) comes from the fixed root, and the pole at \(aw_i\) comes from the positive spectator \(w_i\).

All of (6) lie strictly inside every negative annulus: their radial exponents are \(17\) or \(17+\epsilon_i\), whereas the annulus bounds have exponents \(\epsilon_j\) and \(100+\epsilon_j\). Their inherited residue coefficient is therefore \(+1\).

This statement keeps the distinction between the two original positive faces. On the outer face the moving pole is \(az_i=aw_i\). On the inner face the same interior representative is \(az_i/R=aw_i\). The representative \(az_i/R\) on the outer face is not added: it is outside the negative annulus. Conversely the representative \(az_i\) on the inner face is not added. The actual face sum (3)--(4) produces (6) with equal coefficients only after these representatives have been treated correctly.

At the selected points, ratios of two negative variables are \(1\), \(w_i\), \(w_i^{-1}\), or \(w_i/w_k\). Their radial exponents lie between \(-1\) and \(1\), while the nearest pole of the full \(W\) has radial exponent \(\pm17\). Hence there is no negative-to-negative pole at any configuration selected by (6). The simultaneous product residues are consequently well-defined; repeated selected points produce zeros, not an unresolved pole intersection.

Let \(P_{n,m}(w)\) denote the sum over **all** choices from (6) for all \(m\) negative variables, with the full \(W\), negative kernel factors, and positive pair factors retained. It is a genuine finite block of the ordinary Cauchy expansion of (5). Other pole levels and kernel-pole residues remain outside this block.

## Removal of the positive-site pole

The exact block \(P_{n,m}(w)\) is holomorphic when all \(w_i\) are sufficiently close to \(1\).

To prove this, choose logarithmic coordinates

\[
 w_i=e^{x_i},\qquad z_j=ae^{y_j}.
 \tag{7}
\]

For small \(x_i\), every selected negative pole is \(y_j=0\) or \(y_j=x_i\). Choose one fixed small circle in each \(y_j\) enclosing all these points. The complete pair has no other pole in this neighborhood, and negative-to-negative factors are holomorphic near their ratio \(1\). The kernel is also holomorphic here. The complete sum over (6) equals the integral over these fixed circles, which is holomorphic in all \(x_i\). The remaining positive-to-positive and positive-to-root factors are holomorphic and vanish at coincidences; they introduce no positive-site pole.

It follows that, for \(n>1\),

\[
 \boxed{
 \operatorname{Res}_{x_1=\cdots=x_{n-1}=0}
 P_{n,m}(e^x)\prod_i dx_i=0.
 }
 \tag{8}
\]

This is a local residue statement at the folded positive site \(1\). It is not a statement about the residue of the analytically continued block at \(R\), or about the remaining integrals over the circles \(C_i\) in (5). The distinction is essential because the grouped block is not separately \(R\)-periodic.

The fixed small circles in this proof are used only to establish holomorphy of the already selected complete residue sum (6). They do not define its incidence. That incidence was fixed first by (3)--(6), using the original boundary faces. This order avoids the incorrect argument in which all coalescing poles are simply declared to lie on the same side of an arbitrary local contour.

## Exact cancellation of the real-root leading form

For the saturated family,

\[
 n^2+m^2-3nm=1.
 \tag{9}
\]

The local leading rational form, with \(n-1\) positive offsets and \(m\) negative offsets, is

\[
 H_{n,m}(x,y)=
 \frac{\displaystyle
 \prod_{i=1}^{n-1}x_i^2\,
 \Delta(x)^2\Delta(y)^2}
 {\displaystyle
 \prod_{j=1}^{m}y_j^3
 \prod_{i=1}^{n-1}\prod_{j=1}^{m}(y_j-x_i)^3}.
 \tag{10}
\]

The complete scalar multiplying it is

\[
 \kappa^{\binom n2+\binom m2}\lambda^{nm}\chi_-^m,
 \tag{11}
\]

with the positive kernels already summed exactly by (4). Its total homogeneous degree is \(-(N-1)\). The negative-site packet therefore gives

\[
 G_{n,m}(x)=
 \sum_{y_j\in\{0,x_1,\ldots,x_{n-1}\}}
 \operatorname{Res}_{y_1}\cdots\operatorname{Res}_{y_m}
 H_{n,m}(x,y)\prod_jdy_j.
 \tag{12}
\]

The same fixed-circle argument shows that \(G_{n,m}\) is holomorphic at \(x=0\). Homogeneity gives degree \(-(n-1)\). If \(n>1\), a holomorphic function cannot have this strictly negative homogeneous degree, so

\[
 \boxed{G_{n,m}(x)\equiv0\qquad(n>1).}
 \tag{13}
\]

Equation (13) is an exact signed identity for the local rational residue block after the face folding. It requires no numerical rank computation, quiver invariant, or assumed Jeffrey--Kirwan chamber. The full holomorphy statement proves (8) without truncation. It does not by itself identify the net coefficient of the selected saturated branch in its original annular expansion.

The exception in this family is \((n,m)=(1,3)\), rank four. There are no positive offsets to integrate, and the packet is the single saturated-star residue \(-3!\kappa^3\lambda^3\chi_-^3\). Every later population pair in the sequence \((8,3),(8,21),(55,21),\ldots\) has \(n>1\) and satisfies (13).

## Kernel period defect

The residue at a moving point \(z_-=aw_i\) contains the actual factor \(\Phi_R(aw_i/b)\). Under analytic continuation \(w_i\mapsto Rw_i\), this factor changes by \(-1\). The pole representative is also changed from \(aw_i\) to \(aRw_i\). Consequently the meromorphic continuation of \(P_{n,m}(w)\) is generally not periodic even though the original \(F_N\) is.

For one positive variable, denote this continued block simply by \(P(z)\), and keep any other variables fixed. The actual two faces contribute

\[
 \oint_C\Phi_R(z/b)P(z)\frac{dz}{2\pi iz}
 -\oint_{RC}\Phi_R(z/b)P(z/R)\frac{dz}{2\pi iz}
 =\oint_C P(z)\frac{dz}{2\pi iz}.
 \tag{14}
\]

Using the same meromorphic function \(P(z)\) on both faces instead gives the exact identity

\[
 \boxed{
 \oint_C P(z)\frac{dz}{2\pi iz}
 =\oint_{\partial\mathcal B}\Phi_R(z/b)P(z)\frac{dz}{2\pi iz}
 +\oint_{RC}\Phi_R(z/b)[P(z)-P(z/R)]\frac{dz}{2\pi iz}.
 }
 \tag{15}
\]

The last integral cannot be omitted. Although \(P\) is holomorphic near \(1\), it can have a pole near \(R\); precisely that pole can occur in \(P(z)-P(z/R)\). Hence holomorphy in (8) does not say which annular residues cancel until this correction is evaluated.

For several positive variables, the same correction is present on every nonempty inner-face subset. If \(e\in\{0,1\}^{n-1}\), the actual block on that face is \(P(R^{-e}z)\), while a uniform meromorphic boundary formula would use \(P(z)\). Their difference is

\[
 \sum_{e\ne0}(-1)^{|e|}
 \oint_{R^e\mathcal C}
 \prod_i\Phi_R(z_i/b)
 [P(R^{-e}z)-P(z)]\prod_i\frac{dz_i}{2\pi iz_i}.
 \tag{16}
\]

Equations (15)--(16) keep both the moving pole representative and the kernel shift. A local all-pole sum with these terms discarded is a different organization of the contour and cannot establish the requested inherited cancellation.

## Scope

The selected interleaved saturation chain remains a nonzero term of its specified ordered expansion. Equations (5)--(6) give an exact alternative negative-first block; (8) and (13) prove its folded local regularity. Equations (15)--(16) identify the additional periods needed to compare that local block with the original annular residues.

The block \(P_{n,m}\) can have other singularities and a nonzero remaining contour integral. Its period defects, other torsion sites, and kernel-anchor packets are unestimated. Thus no conclusion about the net two-site packet or the large-rank pressure of the complete \(\mathcal J_N\) follows from the local zero. The remaining precise problem is to evaluate (16), or to derive a reflection identity that includes it with the inherited coefficients.
