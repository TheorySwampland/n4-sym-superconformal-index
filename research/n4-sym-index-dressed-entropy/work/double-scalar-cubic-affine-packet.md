# Cubic affine packet

Date: 2026-10-20. A complete three-color normal packet has a uniform norm for the exact scalar kernel at finite affine offsets. If \(M\) physical slots have cubic color populations \(n_0,n_1,n_2\), its charge is

\[
q(n)=\frac12\bigl[(n_0-n_1)^2+(n_1-n_2)^2+(n_2-n_0)^2\bigr].
\tag{1}
\]

On a broad normal torus of physical radius \(\rho\), the exact kernel and the \(M-1\) normal measures cost at most \(e^{CM^2}\rho^{q(n)-1}\), uniformly when the scalar logarithmic offsets obey \(M E\le c\rho\). This is a finite-affine estimate, not just a homogeneous confluence calculation. In particular, a balanced packet costs \(e^{CM^2}/\rho\), with no regulator factor.

The relevant actual-current hypothesis is a complete normal sweep with its inherited inner face and every polar incidence retained. Absence of an endpoint face or closedness of a residue cycle alone is insufficient. The theorem supplies the norm once that precise completion is present; it does not identify every clipped component of the damping prism with such a packet.

The preceding separated four-level result is [four-cluster normal packet](double-scalar-four-cluster-normal-packet.md). The actual transport and its history count are in [damping-side exceptional prism](double-scalar-damping-prism.md). The precise complete-sweep and relative-boundary criterion is [relative packet criterion](double-scalar-relative-packet-criterion.md). The fixed physical source width and normalized-jet interface are recorded in [merged source jet normalization](double-scalar-merged-source-jet-normalization.md) and [normalized merged jet](double-scalar-normalized-merged-jet.md).

## Finite affine chart

Fix a primitive cube root \(\omega\). Write

\[
t=\omega e^\alpha,\qquad
u=\omega e^\gamma,\qquad
E=\max(|\alpha|,|\gamma|),
\tag{2}
\]

using the small local logarithms. The physical coordinates are

\[
z_i=v\,\omega^{c_i}e^{x_i},
\qquad c_i\in\{0,1,2\},\qquad
\#\{i:c_i=r\}=n_r,
\qquad \sum_r n_r=M.
\tag{3}
\]

Assume \(M\ge2\). Fix one physical anchor \(x_0=0\); the other \(s=M-1\) coordinates are independent normal variables. The anchor \(v\), every untouched physical slot, and the remaining source variables are tangent parameters. The source \(H(x)\) may take values in a complex Banach space and is assumed holomorphic on the physical polydisc \(|x_j|\le\rho\). Its norm there is \(\|H\|_\rho\).

Use the exact kernel

\[
Q_{t,u}(z)=
\frac{(1-z)(1-z^{-1})(1-tu z)(1-tu/z)}
{(1-tz)(1-t/z)(1-uz)(1-u/z)},
\qquad
K_M(Z)=\prod_{i<j}Q_{t,u}(z_i/z_j).
\tag{4}
\]

There are fixed numerical constants \(\rho_0,c>0\) such that the following estimates hold whenever

\[
0<\rho\le\rho_0,\qquad
M E\le c\rho.
\tag{5}
\]

The scalar normalization \(c(t,u)^M\), if it belongs to the original current, is bounded by \(C^M\) in this neighborhood and can be included without changing the result.

## Exact pair estimate

For a same-color pair, put \(d=x_i-x_j\). All scalar denominators stay a fixed distance from zero, and the two Haar factors give

\[
|Q_{t,u}(e^d)|\le C|d|^2.
\tag{6}
\]

For a heterocolor pair choose its orientation so that \(z_i/z_j=\omega e^d\). The exact factorization is

\[
Q_{t,u}(\omega e^d)
=U(d,\alpha,\gamma)
\frac{1-e^{d+\alpha+\gamma}}
{(1-e^{\alpha-d})(1-e^{\gamma-d})},
\tag{7}
\]

where

\[
U(d,\alpha,\gamma)=
\frac{
(1-\omega e^d)(1-\omega^{-1}e^{-d})
(1-\omega e^{\alpha+\gamma-d})}
{(1-\omega^2e^{\alpha+d})(1-\omega^2e^{\gamma+d})}
\tag{8}
\]

is uniformly bounded on the chosen small chart. Formula (7) retains the mixed numerator and both distinct scalar poles. In particular, for

\[
|d|\ge 10E,\qquad |d|\le 2\rho_0,
\]

the numerator in (7) has modulus at most \(C|d|\), while both denominators have modulus at least \(c|d|\). Hence

\[
\boxed{|Q_{t,u}(\omega e^d)|\le \frac{C}{|d|}.}
\tag{9}
\]

This is the finite-offset cubic cancellation on the cleared boundary. It does not replace either affine pole by a central pole inside the contour.

For comparison, the local rational part before clearing is

\[
\frac{d+\alpha+\gamma}{(d-\alpha)(d-\gamma)}.
\tag{10}
\]

Its numerator zero is opposite the two pole shifts. A uniform convex-combination estimate between the two simple poles is therefore not automatic. The present proof uses the quantitative boundary separation \(|d|\gg E\), rather than estimating the individual color partial fractions.

## Broad normal cycle

For every ordering \(\sigma\) of the \(s\) nonanchor labels, let \(T_\sigma(\rho)\) be the product torus assigning the radii

\[
r_j=\rho\left(\frac12+\frac{j}{2s}\right),
\qquad 1\le j\le s,
\tag{11}
\]

in that order. For two nonanchor coordinates whose order positions differ by \(d\ge1\),

\[
|x_i-x_j|\ge \frac{\rho d}{2s}.
\tag{12}
\]

The distance from a nonanchor coordinate to the anchor is at least \(\rho/2\). By decreasing the \(c\) in (5), every heterocolor pair satisfies the hypothesis of (9). The broad tori consequently avoid every finite affine divisor throughout the parameter homotopy

\[
(\alpha,\gamma)\longmapsto \lambda(\alpha,\gamma),
\qquad 0\le\lambda\le1.
\tag{13}
\]

The same-color factors in (6) contribute a power

\[
2\sum_{r=0}^2\binom{n_r}{2}
=\sum_r n_r^2-M
\]

of \(\rho\), while the heterocolor factors in (9) contribute the inverse power \(\sum_{r<r'}n_rn_{r'}\). Their difference is

\[
\sum_r n_r^2-\sum_{r<r'}n_rn_{r'}-M
=q(n)-M.
\tag{14}
\]

The gap factors in (12) do not cost \(M^{O(M^2)}\):

\[
\sum_{1\le i<j\le s}\log\frac{M}{j-i}
=\sum_{d=1}^{s-1}(s-d)\log\frac{M}{d}
\le CM^2.
\tag{15}
\]

Restricting to heterocolor pairs only decreases this positive sum. Thus

\[
\boxed{
\sup_{T_\sigma(\rho)}|K_M(Z)|
\le e^{CM^2}\rho^{q(n)-M}.
}
\tag{16}
\]

The absolute mass of the \(s\) logarithmic normal measures is
\(\prod_j r_j\le\rho^{M-1}\), because \(dz_j/z_j=dx_j\) with the anchor fixed. Therefore

\[
\boxed{
\left\|
\int_{T_\sigma(\rho)}K_M(Z)H(x)
\prod_{j=1}^{s}\frac{dx_j}{2\pi i}
\right\|
\le e^{CM^2}\rho^{q(n)-1}\|H\|_\rho.
}
\tag{17}
\]

The proof is unchanged for Banach-valued \(H\), since only its supremum norm has been used. It retains every physical pair factor. No Haar zero is assigned to both the exceptional packet and a different determinant.

For an outer class

\[
\Gamma_{\rm out}=\sum_\sigma a_\sigma T_\sigma(\rho),
\qquad A=\sum_\sigma|a_\sigma|,
\tag{18}
\]

the resulting norm is

\[
\boxed{
\|\mathcal L_{\rm out}\|
\le A e^{CM^2}\rho^{q(n)-1}.
}
\tag{19}
\]

Since \(q(n)\ge0\) and \(0<\rho\le1\), this is at most \(A e^{CM^2}/\rho\). The nonnegative charge is useful for unbalanced packets but is not needed for the upper bound.

## Coherent parameter continuation

The right side of (18) is a fixed finite sum of actual contours. Its integrand has no polar contact on those contours for every \((\alpha,\gamma)\) in the neighborhood (5). If the source is jointly holomorphic there, the outer functional is consequently jointly holomorphic through \(\alpha=\gamma=0\).

This property distinguishes it from a selected affine residue. A single axis activity can have a scalar-axis pole such as \(1/(1-t^3)\); it therefore cannot, by itself, equal this holomorphic outer functional. The additional affine sheets and the inherited inner face are substantive parts of the completion.

At the exact cubic point, the homogeneous normal kernel has degree \(q(n)-M\). With \(M-1\) normal measures, its degree is \(q(n)-1\). A closed central normal cycle can thus act only on the homogeneous Taylor degree

\[
J=1-q(n)
\tag{20}
\]

of the analytic remainder times the source. Balanced populations have \(J=1\); charge one has \(J=0\); a charge greater than one gives zero for a holomorphic source on a sufficiently small central packet. This is a confluence consequence of the finite estimate, not an assertion that the finite-affine operation is the same differential operator.

## Whole-sweep realization

For an actual interior packet, the sufficient geometric input can be stated without identifying arbitrary closed affine cycles with central cycles.

Let \(P\) be its actual oriented normal \((s+1)\)-chain before polar excision, with

\[
\partial P=\Gamma_{\rm out}-\Gamma_{\rm in}.
\tag{21}
\]

There must be no omitted clipping, endpoint, or outer face in (21). Here \(\Gamma_{\rm out}\) is the concrete broad class (18), and \(\Gamma_{\rm in}\) is the inherited inner face with its original coefficient. Excise every polar sheet crossed by \(P\), including every higher-incidence corner and its induced orientation. Define the complete Leray boundary \(L_{\rm total}\) by

\[
\partial P_{\rm exc}
=\Gamma_{\rm out}-\Gamma_{\rm in}-L_{\rm total}.
\tag{22}
\]

The meromorphic holomorphic top form is closed on the excised region. Stokes therefore gives the exact period identity

\[
\boxed{
\langle\Gamma_{\rm in}+L_{\rm total},K_MH\,dx\rangle
=\langle\Gamma_{\rm out},K_MH\,dx\rangle.
}
\tag{23}
\]

Equation (19) is accordingly a norm for the entire left side of (23). It is a norm for \(L_{\rm total}\) alone only if the inherited inner face is null in the relevant complement or is already present elsewhere with the required coefficient. This check belongs to the actual current.

A quantitative way to isolate the affine packet is useful. A full-rank intersection consists of a connected tree of equations
\(x_i-x_j=\pm\alpha\) or \(\pm\gamma\). With the anchor fixed, every vertex obeys

\[
|x_i|\le (M-1)E.
\tag{24}
\]

Consequently (5) puts every such affine vertex well inside the broad normal region. If the entire swept neighborhood also has a fixed multiple of \(\rho\) clearance from inherited physical endpoints, clipping faces, and other polar families, all its incidences can be included in (22) without meeting those boundaries.

This clearance is a sufficient locality condition for the whole-sweep construction once (21) is the actual boundary identity. It does not prove (21), cancel \(\Gamma_{\rm in}\), or imply that an arbitrary selected polar cycle is an outer class. Even in one complex variable, a small loop around just one of two nearby poles is closed and lies away from every endpoint, but it is not their common outer loop.

When an actual normal completion has already been organized into central tree-flag outer classes, an ordinary tree flag expands in radius-ordered star tori with coefficient mass at most \(2^{M-2}\). The coefficients of that outer class remain fixed under (13). Thus an inherited tree-history mass \(A_0\) gives \(A\le2^{M-2}A_0\). This uses the central expansion only for the specified outer class; it does not deform every finite affine tree residue individually to a broad torus.

For the finite damping prism, an actual packet satisfying (21)–(23) and inheriting the history allowance has
\(A_0\le\exp[O(D\log(N+D))]\). With \(M\le4D\) and \(\rho=c\beta\), equation (19) then gives

\[
\|\mathcal L_{\rm complete}\|
\le
\exp\!\left[
CD^2+CD\log(N+D)+C\log\frac1\beta
\right].
\tag{25}
\]

The fixed physical-source norm still multiplies (25). A supplied source allowance \(e^{CD^2/\beta^2}\) is compatible with it.

## Missing four-level wedge

In the configuration of [four-cluster normal packet](double-scalar-four-cluster-normal-packet.md), the populations are \((m,2m,2m,m)\) at levels \(0,1,2,3\). Regrouping the level labels modulo three gives

\[
(n_0,n_1,n_2)=(2m,2m,2m),\qquad q(n)=0.
\tag{26}
\]

This is a change to the larger cubic chart, not a declaration that the inherited cycle already surrounds all its affine vertices.

For

\[
t=e^{\eta+i(2\pi/3+\sigma)},\qquad
u=e^{2\eta+i(2\pi/3+\sigma)},
\tag{27}
\]

one has \(E\le C(\eta+|\sigma|)\). The separated four-level estimate is available when
\(|1-t^3|\ge CM\eta\). In its remaining near-cubic wedge,

\[
|\sigma|\le C_0M\eta,
\qquad E\le C_1M\eta.
\tag{28}
\]

The finite three-color estimate therefore applies to the larger coherently completed packet whenever

\[
M^2\eta\le c\beta.
\tag{29}
\]

For \(\eta\asymp N^{-2}\), \(M\le4D\), and \(D\le\kappa N\), it suffices to choose
\(\kappa^2\le c'\beta\). At fixed \(\beta\) this is a fixed positive sparse fraction. The new packet then has

\[
\boxed{
\|\mathcal L_{\rm complete}\|
\le A e^{CM^2}\beta^{-1}
}
\tag{30}
\]

uniformly throughout the finite-split wedge. In particular, no quadratic regulator logarithm appears.

The dependence \(\kappa^2\lesssim\beta\) is explicit. This argument alone does not give a sparse fraction independent of \(\beta\) as \(\beta\) tends to zero. Nor does it show that a larger cubic completion can be taken through an actual clipping face. Those limitations cannot be removed by the local estimate (16).

## Source and Fourier interface

All contour variables in (17) are the original physical normal coordinates, with a common radius \(\rho\). Thus the estimate does not shrink the source width to \(\rho/M\) and does not introduce a factor \(M^J\) for a quadratic Taylor jet.

The actual damped prism still retains its original Fourier phase and its verified damping-side support. The broad symmetric tori in (11) need not have that pointwise sign. They are therefore a representation for the analytic packet coefficient or for its action on a supplied analytic source space. Taking the absolute value of the full Fourier exponential on them would introduce a different exponential-type bound and is not part of (25).

The normalized physical-source and Fourier-jet theorem can be applied only after the complete left side of (23), including its inherited inner face, has been identified. For a boundary packet, the corresponding Stokes identity has an additional face chain, whose period must be retained and estimated separately. The present result is a finite-affine full-kernel estimate for the explicitly completed interior class, and a quantitative overlap with the previous four-level estimate; it is not the general dense clipped-current norm.
