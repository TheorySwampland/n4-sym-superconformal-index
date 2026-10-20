# Limit of a common scalar contour

Date: 2026-10-20. Every bounded common pole-free contour has a filled interior within \(O(\delta)\), in Hausdorff distance, of its radial and fifth-rotation closure. Consequently every bounded Hausdorff limit of those interiors is star-shaped and fifth-invariant, even when the finite-regulator contours are not radial graphs. If the boundaries also converge to the boundary of a regular limiting domain, a wide radial critical arc with unequal heights at fifth-separated angles is excluded. A degenerating boundary can evade the latter conclusion. This extends the domain geometry of [finite-beta-scalar-contour-rigidity.md](finite-beta-scalar-contour-rigidity.md), not its signed integral estimate. The new deduction awaits independent review.

## Finite-regulator enclosure

Let \(\zeta=e^{2\pi i/5}\), \(q=\zeta e^{-\delta}\), \(\delta>0\). Let \(\Gamma\) be any simple closed curve surrounding zero, with bounded interior \(\Omega\), and set \(K=\overline\Omega\). The common scalar product contour is pole-free precisely when

$$
\Gamma\cap q\Gamma=\varnothing.
\tag{1}
$$

The two disjoint Jordan curves surround zero, hence are nested. The inclusion of \(\Omega\) in \(q\Omega\) is impossible because the latter has smaller area. Therefore (1) implies

$$
qK\subset\Omega\subset K,
\qquad q^nK\subset K\quad(n\ge0).
\tag{2}
$$

This step imposes no star-shapedness or differentiability assumption.

Define the radial and fifth-rotation closure

$$
\mathscr S_5(K)=
\bigcup_{j=0}^4\bigcup_{0\le t\le1}t\zeta^jK.
\tag{3}
$$

It is compact, star-shaped about zero, fifth-invariant, and contains \(K\). If \(R=\max_{z\in K}|z|\), then

$$
\boxed{
d_{\rm H}\bigl(K,\mathscr S_5(K)\bigr)
\le R(1-e^{-5\delta})\le5R\delta.
}
\tag{4}
$$

To prove (4), consider \(z=t\zeta^jx\), \(x\in K\), \(0<t\le1\), \(0\le j<5\). If \(t\ge e^{-j\delta}\), the point \(q^jx=e^{-j\delta}\zeta^jx\) belongs to \(K\) and has distance at most

$$
(1-e^{-j\delta})|x|\le(1-e^{-4\delta})R
$$

from \(z\). Otherwise choose the least nonnegative integer \(k\) for which \(e^{-(j+5k)\delta}\le t\). The point \(q^{j+5k}x\) belongs to \(K\), and

$$
0\le t-e^{-(j+5k)\delta}<t(1-e^{-5\delta}).
$$

This proves the required distance bound. The point \(t=0\) already belongs to \(K\). Since \(K\subset\mathscr S_5(K)\), there is no other Hausdorff distance to estimate.

The statement does not say that every finite-\(\delta\) contour is star-shaped. It allows indentations whose distance from the radially filled domain is small. Their depth along a ray can still be macroscopic if their transverse width degenerates.

## Compact limit

Let \(\delta_N\downarrow0\), and suppose \(K_N\) are filled interiors satisfying (2), all contained in one fixed disk. Any subsequential Hausdorff limit \(K\) obeys

$$
\boxed{K=\mathscr S_5(K).}
\tag{5}
$$

Indeed the closure operator (3) is nonexpansive in Hausdorff distance:

$$
d_{\rm H}(\mathscr S_5(K_1),\mathscr S_5(K_2))
\le d_{\rm H}(K_1,K_2).
$$

Apply this with (4) and take the limit. Thus \(tK\subset K\) for \(0\le t\le1\) and \(\zeta K=K\). Compactness supplies subsequential limits without assuming any regularity of the boundaries; a nondegenerate interior, if needed, is an additional assumption.

At the physical regulator \(\delta_N=\beta/N^2\), (4) gives a uniform \(O(N^{-2})\) distance for every bounded family. The radial-graph theorem gives a pointwise logarithmic-radius estimate. Equation (4) is weaker as a statement about the boundary but applies to arbitrary common Jordan contours.

## Boundary qualification

Hausdorff convergence of filled interiors does not force every limiting boundary point to stay on the limiting boundary. A narrow indentation can disappear, leaving its limiting interior edge inside \(K\). Therefore (5) alone does not exclude a critical arc contained in such a degenerating boundary.

A useful sufficient regularity assumption is

$$
K_N\longrightarrow K,\qquad
\Gamma_N\longrightarrow\partial K
\quad\hbox{in Hausdorff distance},
\tag{6}
$$

where \(K\) is the closure of a Jordan domain containing zero in its interior, and its boundary is \(C^1\) near the critical arc and its fifth rotations. For example, a convergent family of regular simple parametrized boundaries with a regular Jordan limit has this property. If \(\gamma_N\subset\Gamma_N\) converge to a critical arc \(\gamma\), then (6) puts \(\gamma\) on \(\partial K\).

For a star-shaped \(K\), a transverse radial boundary point has the unique outer radius of \(K\) on its ray. To verify this, write the boundary locally as a radial graph. Star-shapedness puts the adjacent inner radial segment in \(K\); the adjacent outer segment is outside. Any farther point of \(K\) on that ray would force the intervening outer segment into \(K\), a contradiction.

Now let the critical arc have the transverse radial form

$$
\gamma=\{e^{s_*(\theta)+i\theta}:\theta\in I\}
\subset\partial K.
$$

If both \(\theta\) and \(\theta+\alpha\), \(\alpha=2\pi/5\), lie in \(I\), fifth invariance sends the second point to another transverse boundary point on the first ray. The uniqueness just proved forces

$$
\boxed{s_*(\theta+\alpha)=s_*(\theta).}
\tag{7}
$$

Consequently a wide critical arc with a nonzero fixed radial jump cannot be contained in a bounded pole-free common contour family satisfying (6). Finite-regulator contours in that family need not themselves be star-shaped.

## Consequence and scope

The numerical wide-arc evidence and its qualification are recorded in [finite-beta-scalar-critical-curve.md](finite-beta-scalar-critical-curve.md). If that limiting critical geometry is established, (7) excludes its inclusion in any bounded common pole-free contour family with a regular boundary limit. Escaping the radial-graph obstruction by choosing non-star-shaped common contours would then require a degenerating boundary, a lack of a bounded domain limit, or a change to a coupled or residue-completed cycle.

The present result does not rule out those possibilities. It does not turn the numerical branch into a certified critical solution over the pressure-relevant interval, estimate a contour integral, or establish a signed large-rank rate. The complete physical localization to \(0.6<y<6.6\) remains the independent theorem in [finite-beta-conditional-concentration.md](finite-beta-conditional-concentration.md).
