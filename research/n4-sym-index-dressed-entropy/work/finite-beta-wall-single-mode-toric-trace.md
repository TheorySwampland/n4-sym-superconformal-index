# Complete trace interface for one cyclic soft-mode pair

Date: 2026-10-22. A retained pair of opposite cyclic Fourier characters admits an explicit quotient model for its complete local physical source class. If the character has order \(d\), the quotient is the \(A_{d-1}\) surface \(XY=t^d\). Its minimal resolution has \(d\) explicit charts. In each chart the gradient-target transformation and the canonical source combine to a constant factor \(1/d\), with the original source composed with the invariant monomials.

This gives a concrete interface for grouping a packet branch with nearby branches of one soft pair. It does not yet prove a uniform grouped-trace bound: an actual isolating collar or control of the higher cyclic locking terms is still needed. The construction retains the actual Bethe potential, the source after regular-factor elimination, the logarithmic target unit, and the period overlap class. The new deductions await independent review.

## Actual retained model

Use the actual balanced rank-\(3k\) Bethe equations of the cyclic packet family. In a finite-target chart away from its physical source divisor, choose logarithmic position variables and logarithms of the multipliers that vanish on the packet fiber. Locally these equations are the gradient of the holomorphic pair potential

$$
\mathcal V(U)=\sum_{i<j}\mathcal L(U_i-U_j),
\qquad
\mathcal L'(z)=\log R(e^z),
\tag{1}
$$

with the constant linear terms adjusted to the chosen vanishing logarithms. The identity \(R(z^{-1})=R(z)^{-1}\) makes its Hessian symmetric. A common translation and its redundant equation are removed with the fixed gauge normalization.

Let the retained nonzero characters be \(n,-n\), and set

$$
d=\frac{k}{\gcd(k,n)}.
\tag{2}
$$

Assume that, in the chosen neighborhood, all complementary Hessian directions have an invertible block. This includes the regular directions within the two Fourier blocks and one regular zero-mode normal direction. The tangent \(q\) to the continuous packet curve remains. Symmetric holomorphic coordinates can then be chosen as

$$
(q,x,y,z),\qquad
R:(q,x,y)\longmapsto(q,\zeta x,\zeta^{-1}y),
\qquad \zeta=e^{2\pi i/d},
\tag{3}
$$

where \(z\) consists of the regular coordinates and the cyclic action on them is retained in their Fourier basis.

The equations \(\partial_z\mathcal V=0\) have their actual implicit solution \(z=Z(q,x,y)\). Define

$$
V(q,x,y)=\mathcal V(q,x,y,Z(q,x,y)).
\tag{4}
$$

Then the remaining equations are exactly

$$
\partial_qV=\partial_xV=\partial_yV=0.
\tag{5}
$$

The graph \(Z\) is equivariant, so \(V\) is invariant under (3). Unlike the elimination of all nonzero modes, this graph need not be the packet surface away from \(x=y=0\). Freezing it at zero would remove the Schur corrections.

There is an independent exact interpretation of the symmetry. If \(g=\gcd(k,n)\), the fixed locus of \(H'=\langle h^d\rangle\), of order \(g\), consists of \(3d\) packets of size \(g\). The original three-packet configuration is a \(d\)-periodic crystal in that actual \(3d\)-center Bethe system. The original regulator is still \(\delta_{3k}\). It is not replaced by the physical regulator for rank \(3d\). The exact fused equations and Fourier vertices are given in [the soft-mode vertex calculation](finite-beta-cyclic-soft-mode-vertex.md).

## Source after regular-factor elimination

Let \(\Omega_{\rm phys}\) be the complete original elliptic-gamma source. In logarithmic target coordinates its source unit is

$$
u_\ell=\prod_{i=1}^{3k-1}\frac{\ell_i}{1-e^{\ell_i}}.
\tag{6}
$$

Every coordinate and target-basis determinant is included before taking the partial residue. For example, for a constant coordinate matrix \(U=L(q,x,y,z)\), transforming a gradient target contributes \(\det L\), and the canonical coordinate form contributes a second \(\det L\). If a subsequent holomorphic coordinate change is used, its actual determinant replaces that constant. These factors are part of the source coefficient, not a new Weyl multiplicity.

Regular-factor elimination gives a holomorphic source

$$
\Omega_{\rm red}
=\Sigma(q,x,y)\,dq\wedge dx\wedge dy,
\tag{7}
$$
$$
\Sigma=
\left.
\frac{J_{\rm coord}\,J_{\rm target}\,
u_\ell\,\mathcal W_{3k}}
{\det(\partial_z^2\mathcal V)}
\right|_{z=Z(q,x,y)}.
\tag{8}
$$

The determinants in (8) refer to the selected regular variables and the actual target frame. In particular, the unknown small eigenvalue of the retained pair is not in its denominator. Formula (8) retains the full graph and all its derivatives; the source restriction at \(x=y=0\) does not determine it.

The corresponding descended physical cocycle is transported by the same regular-factor trace. In a local period gauge it is the class with holomorphic source (7). The complete comparison, including lower Dolbeault components, is the complementary Koszul construction of [full class transport](finite-beta-packet-full-class-transport.md).

A reference-particle choice in (6) need not make its scalar coefficient invariant under (3). This causes no loss of its first or higher jets. Flatten the local period gauge by the exact compactly supported homotopy

$$
\alpha(\rho+\sigma)-\alpha(\rho)
=D\!\left[-\int_0^1(\sigma\cdot e)\alpha(\rho+t\sigma)\,dt\right],
\tag{9}
$$

and use the exact holomorphic identity

$$
u_\ell-u_\ell(0)=
\sum_i\ell_i\int_0^1\partial_i u_\ell(t\ell)\,dt.
\tag{10}
$$

The right side gives a Koszul primitive. Multiplying it by an inner cutoff replaces (6) by its invariant constant in the inner holomorphic chart and retains the exact correction on its annulus. Consequently the inner representative of (7) can be chosen with \(\Sigma\) invariant under (3). The annular correction, the original period character, and every target-unit derivative remain part of the transported class. Neither (9) nor (10) divides by a small equation.

## Explicit cyclic quotient

The invariant coordinates are

$$
t=xy,\qquad X=x^d,\qquad Y=y^d,\qquad XY=t^d.
\tag{11}
$$

Every invariant holomorphic function has a holomorphic representative on this quotient surface. Thus, in the invariant holomorphic core,

$$
V=\mathscr V(q,t,X,Y),\qquad
\Sigma=\mathscr S(q,t,X,Y).
\tag{12}
$$

The expressions in (12) are understood modulo \(XY-t^d\); their compositions below are independent of that choice.

For \(j=0,\ldots,d-1\), use the resolution chart

$$
\boxed{
t=uv,\qquad
X=u^jv^{j+1},\qquad
Y=u^{d-j}v^{d-j-1}.
}
\tag{13}
$$

At the two ends an exponent is zero. Consecutive charts overlap through

$$
u_{j+1}=u_j^2v_j,\qquad
v_{j+1}=u_j^{-1},
\tag{14}
$$

whose Jacobian determinant is one. The exceptional set is the usual chain of \(d-1\) projective lines. The chart count grows linearly with \(d\), and every monomial in (13) has degree at most \(2d-1\).

On the open set away from \(x=y=0\), (13) is related to the original variables by

$$
u=\frac{t^{j+1}}X=x^{j+1-d}y^{j+1},
\qquad
v=\frac X{t^j}=x^{d-j}y^{-j}.
\tag{15}
$$

Its determinant is the constant

$$
\boxed{
\det\frac{\partial(u,v)}{\partial(x,y)}=-d.
}
\tag{16}
$$

Indeed the determinant of the logarithmic exponent matrix is \(-d\), and \(uv=xy\). Formula (16), rather than a bound on two separately singular monomials, is the relevant canonical factor.

Define the actual potential on the chart by

$$
V_j(q,u,v)
=\mathscr V(q,uv,u^jv^{j+1},u^{d-j}v^{d-j-1}).
\tag{17}
$$

All its critical equations, including \(\partial_qV_j\), are retained. In particular, the tangent equation has not been deleted when forming the quotient.

## Exact local trace transformation

Let \(J=\partial(q,u,v)/\partial(q,x,y)\), so \(\det J=-d\). On the unramified locus the gradient targets obey

$$
\nabla_{q,x,y}V=J^T\nabla_{q,u,v}V_j.
\tag{18}
$$

The canonical coordinate form transforms by \((\det J)^{-1}\), while the transformation law for the gradient target contributes another \((\det J)^{-1}\). Therefore the source for one local inverse branch is

$$
\frac1{d^2}\,
\mathscr S(q,uv,u^jv^{j+1},u^{d-j}v^{d-j-1})
\,dq\wedge du\wedge dv.
\tag{19}
$$

The quotient has degree \(d\) away from its fixed locus. Taking its finite canonical trace gives the complete-orbit source

$$
\boxed{
\Omega_j=
\frac1d\,
\mathscr S(q,uv,u^jv^{j+1},u^{d-j}v^{d-j-1})
\,dq\wedge du\wedge dv.
}
\tag{20}
$$

It extends holomorphically over the exceptional chain. The transition (14) has determinant one, and the gradient transformation has the same unit determinant, so (20) has the correct overlap normalization.

Equations (18)–(20) identify the complete proper trace on any compatible isolating group or relative support. The group on the resolution includes every zero of \(\nabla V_j\) above the original retained group, including zeros on its exceptional chain. To see the comparison without making an unsupported restriction of the source to that chain, take the defining residue collar away from the original fixed locus. There the quotient is étale and (18) is an invertible target transformation, so the full local Koszul residue transformation is exact. The resolution is an isomorphism over that quotient collar. The source and equations in (17), (20) are holomorphic inside it, so localization gives the trace of their complete interior zero group. This argument is also valid with the relative boundary retained in the \(q\)-direction.

The period and target-unit corrections from (9)–(10) can be placed on that étale overlap annulus. In the inner region the source is exactly the holomorphic form (20). On the annulus, their actual complementary target transformation is invertible, and finite trace transports every lower Dolbeault component. Thus the identity compares complete descended classes. It is not merely an identity of scalar restrictions at \(t=X=Y=0\).

As a normalization check, suppress \(q\), set \(V=\mu xy\), and take \(\Sigma=1\). The original residue is \(-\mu^{-2}\). On every chart \(V_j=\mu uv\), and its contribution with (20) is \(-1/(d\mu^2)\). There are \(d\) isolated toric fixed points. Their sum is precisely \(-\mu^{-2}\). Discarding the exceptional chain, or inserting one further quotient-orbit factor, would fail this check.

## Actual nonlinear term

For \(d>4\), cyclic invariance gives the local expansion

$$
V(q,x,y)
=V_0+\mu(q)xy+\beta(q)x^2y^2+\cdots
+\gamma_+(q)x^d+\gamma_-(q)y^d+\cdots .
\tag{21}
$$

The first two coefficients in (21) are the actual Schur-reduced coefficients. They are not obtained by retaining only the original pair potential on a frozen soft plane. In particular, [the exact vertex formula](finite-beta-cyclic-soft-mode-vertex.md) includes the quadratic feedback through the zero and second-harmonic blocks.

At the inversion-fixed fiber \(\lambda=1\), one can choose frames with \(I(q,x,y)=(-q,y,x)\). Then the zero-mode cubic feedback vanishes exactly, and

$$
\beta(0)
=\frac14T_4(e_+,e_+,e_-,e_-)
-\frac14a_-^T M_{2n}^{-1}a_+,
\tag{22}
$$

with the hard restriction of \(M_{2n}\) and the normalized actual vertices specified in that note. The reflection-fixed line \(q=0,\ x=y=z\) gives

$$
V_I(z)=V_0+\mu(0)z^2+\beta(0)z^4+\cdots.
\tag{23}
$$

If a simple mass crossing has \(\beta(0)\ne0\) and the selected pair is its only additional kernel, its two small nonzero critical points are genuine nearby Bethe solutions; the anti-invariant equations vanish by the exact inversion symmetry. Their cyclic images give the reflection-symmetric companion set. The companion [actual wall-quartic calculation](finite-beta-wall-soft-quartic.md) now proves a polynomial nonzero quartic bound at sufficiently deep dangerous transition crossings. It retains the isolated-pair kernel hypothesis for this branch conclusion. The remaining trace requirement is the cyclic locking and complete collar, rather than the radial quartic in that proved region.

In the toric chart, (21) becomes

$$
V_j=V_0+\mu(q)uv+\beta(q)u^2v^2+\cdots
+\gamma_+(q)u^jv^{j+1}
+\gamma_-(q)u^{d-j}v^{d-j-1}+\cdots .
\tag{24}
$$

Thus the first cyclic locking terms have explicitly visible degree at most \(2d-1\) on the resolution. Their coefficients may not be replaced by generic nonzero constants. If they vanish, the nearby critical set can remain positive dimensional, and it must be retained as such in the proper trace.

## Growing jet budget

There is a useful quantitative statement about the actual source before estimating the trace. Suppose the selected hard block and physical regular units on an ordinary packet chart have analytic bounds that permit a retained-variable polydisk of radius

$$
\rho_k\ge \exp[-C(H+\log^2(k+1))],
\tag{25}
$$

and suppose the exact hard determinant product and source normalization give

$$
\sup_{2\rho_k}|\Sigma|
\le \exp[O(k\log k)].
\tag{26}
$$

These are hard-block and full-source hypotheses. They contain no inverse of the retained small coefficient. They can be checked using the exact partial-residue source (8), the implicit graph, and the physical divisor clearance; a nonzero but unquantified hard block would not suffice.

Cauchy's estimate then controls normalized Taylor coefficients through arbitrary order \(L\):

$$
\left|
\frac{\partial^\alpha\Sigma}{\alpha!}
\right|
\le
\exp[O(k\log k)]\,\rho_k^{-|\alpha|},
\qquad |\alpha|\le L.
\tag{27}
$$

The holomorphic target units satisfy the same estimate. Choose period representatives linear in the original additive coordinates; their compositions with the hard graph have a real-analytic extension in independent holomorphic and antiholomorphic normal variables on the same smaller radius. For the supported homotopies, use rescalings of a fixed Gevrey-two cutoff, whose order-\(L\) derivatives cost at most \(C^L(L!)^2\rho_k^{-L}\). Thus the period and cutoff corrections add at most \(O(L\log(L+1))\) to the logarithm as well. The same allowance covers ordinary, rather than factorial-normalized, source jets. Consequently the source-jet cost is at most

$$
\boxed{
O\!\left(k\log k+
L[H+\log^2(k+1)+\log(L+1)]\right).
}
\tag{28}
$$

This estimate remains valid when \(L\) grows. It does not extrapolate a fixed-order bound whose constant could grow arbitrarily with \(L\). It uses the common analytic radius in (25) directly.

For one pair, keeping the first locking degree permits a derivative budget \(L=O(d)\le O(k)\). For \(r=O(m)\) retained pairs, a prospective construction with total source order \(L=O(kr)\) would still have subquadratic cost in the remaining growing-wall region. Indeed, with

$$
R=|m\tau+r_0|^2,\qquad
H=\frac{k\,\operatorname{Im}\tau}{R},\qquad
m\le C\sqrt R,\qquad R\le Ck,
\tag{29}
$$

one obtains

$$
krH\le C\frac{k^2}{\sqrt R},\qquad
kr\log^2(k+1)\le Ck\sqrt R\log^2(k+1).
\tag{30}
$$

Both are \(o(k^2)\) if \(R\to\infty\). The \(\log^2 k\) allowance in (25) also admits a hard inverse bound \(e^{C\log^2 k}\). In an intermediate-height region with \(H=O(\log k)\), \(r=O(\sqrt k\log k)\), and a prospective \(L=O(kr)\), (28) becomes \(O(k^{3/2}\log^3 k)=o(k^2)\). These are permissible derivative budgets, not proofs that the common collar or a multi-pair residue representation of that order has been constructed.

The toric source transformation itself does not create an exponential-in-\(d\) chart count: there are \(d\) charts, and the invariant monomials have degree at most \(2d-1\). Coefficient extraction using those monomials therefore has explicit linear-in-\(d\) orders. The remaining estimate is the nonlinear target or isolating-collar estimate, rather than an uncontrolled source-jet extrapolation.

## Remaining obstruction

Equations (17), (20) supply the actual resolved equations and full source class for a single retained pair. They do not prove that a chosen neighborhood contains a complete compact nearby group with an adequately bounded collar. The companion quartic theorem controls (22) in its stated deep transition region, but a radial quartic and a finite chart count do not bound the angular locking equation. Its actual higher coefficients, or a complete global residue construction that avoids dividing them, remain necessary.

For several pairs, the actual symmetry is one common cyclic group with their specified charges. It is generally not the product of independent cyclic groups acting on each pair. Momentum-conserving mixed terms can couple the pairs. Applying (13) independently to each pair would therefore change the equations unless an additional symmetry or exact factorization were proved. No multi-pair trace theorem follows by multiplying the one-pair construction.

The progress is thus specific: the single-pair quotient has an explicit complete-class transformation, the high-order source budget can be controlled from an actual analytic collar without a fixed-dimension assumption, and the remaining requirement is a quantitative nonlinear target or complete-group construction for the physical Bethe equations.
