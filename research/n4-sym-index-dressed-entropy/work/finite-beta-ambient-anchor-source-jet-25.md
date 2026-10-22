# Ambient source jet at the cyclic anchor

Date: 2026-10-23. Batch 25. The source estimate at the cyclic two-torsion anchor extends to a genuine ball in the full theta coefficient space. In the standard determinant-line metric, the actual local holomorphic source has norm at most \(\exp[CN(H+\log(N+1))]\) on a ball of radius \(\exp[-C(H+\log(N+1))]\). Its normalized Taylor tensors through any order \(r=O(N)\), including every ordinary normal direction to the pencil, have the same subquadratic logarithmic scale when \(H=o(N)\).

The entire physical class can be represented by this holomorphic source on a smaller ball, by the explicit local period-flattening homotopy. This controls local representatives and their jets. It does not bound a scalar representative over the complete ordinary thickening of the projective pencil. The global representative agrees with the local source only modulo the actual marked-target Koszul boundaries, and that comparison has not been controlled quantitatively. The deductions await independent review.

## Setting

Use the original rank \(N=3k\), the original fixed torus \(E\), and the actual auxiliary crossing flavor \(\alpha_*\) of [the pencil source-norm theorem](finite-beta-pencil-source-norm-24.md). In particular,

$$
cN^{-2}\le|\alpha_*+2/5|\le CN^{-2},
\qquad \operatorname{Im}\alpha_*=O(N^{-2}).
\tag{1}
$$

Keep its unitary theta-section convention:

$$
V_j=H^0(E,M^j),\quad \deg M=N,
\qquad \mathcal B=\mathbb P(V_1),
$$
$$
\mathscr L=\mathbb P\operatorname{span}(Q_0,Q_1),
\quad \|Q_0\|_2=\|Q_1\|_2=1,
\quad \langle Q_0,Q_1\rangle=0.
\tag{2}
$$

The point \([Q_0]\) is the cyclic two-torsion anchor. The standard source line is

$$
\mathcal S=K_{\mathcal B}\otimes\det\mathcal C_*
\simeq\mathcal O_{\mathcal B}(D),
\qquad D=4N-3.
\tag{3}
$$

Its metric is the one induced by the fixed unitary section spaces and the auxiliary determinant-line sequence, as in [the canonical-frame calculation](finite-beta-pencil-canonical-frame-24.md). No multiplication-map quotient metric is substituted.

Put

$$
\mathfrak m=H+\log(N+1),\qquad d=N-1.
\tag{4}
$$

Constants below depend only on the original torus and the fixed crossing bounds. They do not depend on the selected cyclic label or the ambient perturbation direction.

## Full coefficient ball

Write the ordinary affine chart at the anchor as

$$
q_v=Q_0+v,\qquad v\in Q_0^\perp\subset V_1.
\tag{5}
$$

This is a \(d\)-dimensional chart; \(v\) is unrestricted by cyclic character or by the Bethe equation. Its angular Fubini--Study distance from the anchor is \(\arctan\|v\|_2\).

The source-norm theorem already supplies the following estimates for the roots \(u_i^0\) of \(Q_0\), in the area-one flat metric:

$$
\min_{i\ne j}\operatorname{dist}_E(u_i^0,u_j^0)\ge c/N,
\qquad
\min_i\|\nabla Q_0(u_i^0)\|\ge e^{-C\mathfrak m},
\tag{6}
$$
$$
\min_{i\ne j}\operatorname{dist}_E
\left(u_i^0-u_j^0,\{0,\pm\alpha_*,\pm2\alpha_*\}\right)
\ge cN^{-2},
\tag{7}
$$
$$
\log V_{\rm can}(D_0)\ge-CN\mathfrak m,
\qquad
\log|\mathcal W(D_0)|\le C\mathfrak m^2+CN\log(N+1).
\tag{8}
$$

Here \(V_{\rm can}(D)=\prod_{i<j}\exp(2g_E(u_i-u_j))\), and \(\mathcal W\) is the complete gamma pair source at the same \(\alpha_*\). The second estimate in (8) uses the actual Bethe equation at the anchor.

The Rouché argument that supplied an ordinary pencil disk uses the perturbation only through its supremum norm. The fixed-torus Bergman estimate is uniform over every direction:

$$
\|v\|_\infty\le C\sqrt N\,\|v\|_2.
\tag{9}
$$

For clarity, choose normal holomorphic frames on disks of radius \(cN^{-1/2}\) around the roots. Their metric ratio is bounded. Bergman and Cauchy estimates give a polynomial bound \(P_N=CN^b\) for the ordinary second derivative of \(Q_0\) there. Let \(\kappa_{\min}\) denote the derivative lower bound in (6), and choose a common root radius \(s_N\) satisfying

$$
e^{-C_1\mathfrak m}\le s_N\le
\min\{N^{-5},c/N,\kappa_{\min}/(4P_N)\}.
\tag{10}
$$

Such a choice is possible after increasing \(C_1\). On every boundary circle the linear term of \(Q_0\) dominates its quadratic remainder, so

$$
|Q_0|\ge\tfrac12\kappa_{\min}s_N.
$$

Choose \(\rho_N\) sufficiently small that \(2C\sqrt N\rho_N\le\kappa_{\min}s_N/4\). Polynomial factors and the two exponential factors in (10) can be absorbed into one fixed constant. Thus one may arrange

$$
\boxed{e^{-C_2\mathfrak m}\le\rho_N\le N^{-1}.}
\tag{11}
$$

For every \(\|v\|_2\le2\rho_N\), Rouché gives exactly one root in each of the disjoint root disks. These roots are simple and are holomorphic functions of the full vector \(v\). They satisfy

$$
\boxed{\max_i|u_i(v)-u_i^0|\le N^{-5}.}
\tag{12}
$$

Lift each disk to the universal cover with its center in a fixed fundamental parallelogram. All root lifts then lie in a fixed bounded enlargement of that parallelogram. The sum of the root lifts is constant on the ball because the divisor characteristic is fixed; no change of determinant convention occurs.

Equations (6), (7), and (12) preserve the pair and chiral clearance, with smaller fixed constants. Also \(|\nabla g_E(u)|\le C(1+\operatorname{dist}_E(u,0)^{-1})\). Summing its variation over the \(O(N^2)\) pairs therefore gives

$$
\left|\log V_{\rm can}(D_v)-\log V_{\rm can}(D_0)\right|
\le CN^3N^{-5},
$$
$$
\boxed{\log V_{\rm can}(D_v)\ge-CN\mathfrak m
\quad(\|v\|_2\le2\rho_N).}
\tag{13}
$$

## Actual gamma source away from the Bethe fiber

The perturbations in (5) need not be Bethe solutions. The required source estimate can nevertheless be obtained directly without dropping a completion defect.

On the fixed bounded set of additive lifts used above, the pair kernel and its multiplier obey

$$
\left|\partial_u\log W_{\alpha_*}(e^{2\pi iu})\right|
+\left|\partial_u\log R_{\alpha_*}(e^{2\pi iu})\right|
\le C(1+r^{-1}),
\tag{14}
$$

whenever \(u\) has torus distance at least \(r\) from
\(0,\pm\alpha_*,\pm2\alpha_*\). The bound is uniform in the flavor disk (1).

Here is a direct justification of the uniform constant. The standard product for the elliptic gamma function has zeros at \(p^{j+1}p^{l+1}\) and poles at \(p^{-j}p^{-l}\), \(j,l\ge0\); see [Rains and Spiridonov, *Determinants of elliptic hypergeometric integrals*, Section 1](https://archive.mpim-bonn.mpg.de/2223/1/preprint_2008_115.pdf). In a fixed compact annulus for the multiplicative arguments, only finitely many of those factors can vanish, with bounded total multiplicity independent of \(N\). Removing them leaves a normally convergent nonzero product whose logarithmic derivative is uniformly bounded. Each removed factor contributes at most \(C/r\). The six gamma factors in the pair source and the vector theta factors have precisely the divisor classes listed above. The same argument, using the finite theta quotient, applies to \(R\). Possible cancellation of factors only improves the estimate. No estimate at a zero or pole is used.

Join each root lift \(u_i^0\) to \(u_i(v)\) by a straight segment. Every pair difference on these segments retains clearance \(cN^{-2}\), by (7) and (12). Integrating (14), and summing over pairs, proves

$$
\left|\log|\mathcal W(D_v)|-\log|\mathcal W(D_0)|\right|
\le CN^2\,N^2\,N^{-5}\le C/N.
\tag{15}
$$

In particular the full, unsmoothed source at the actual auxiliary flavor satisfies

$$
\boxed{\log|\mathcal W(D_v)|
\le C\mathfrak m^2+CN\log(N+1)
\quad(\|v\|_2\le2\rho_N).}
\tag{16}
$$

The same calculation explicitly bounds the completion defect. All anchor multipliers are one. On the simply connected root ball choose the logarithm of each multiplier that vanishes at the anchor. Summing (14) over the \(N-1\) factors in one multiplier gives

$$
\boxed{|\log A_i(D_v)|\le CN\,N^2\,N^{-5}\le CN^{-2}.}
\tag{17}
$$

For sufficiently large \(N\), the entire ball therefore maps into one fixed finite nonzero target polydisk about \(\mathbf1\). In the completion identity

$$
\log|\mathcal W(D_v)|
=\sum_{i<j}\Phi_{\alpha_*}(u_i(v)-u_j(v))
+\sum_iY_i(v)\log|A_i(D_v)|,
\tag{18}
$$

the coordinates \(Y_i\), defined by \(u_i=X_i+Y_i\tau\), are uniformly bounded for these lifts. Hence

$$
\boxed{\left|\sum_iY_i(v)\log|A_i(D_v)|\right|\le C/N.}
\tag{19}
$$

Equation (16) was proved directly from the physical kernel. Equation (19) also shows why an application of the ambient completed-energy inequality would be legitimate on this particular ball. It does not justify deleting the defect on a general ordinary tube.

## Off-shell coefficient norm

For \(\widehat q_v=q_v/\|q_v\|_2\), the exact canonical-frame formula is

$$
\|\Omega_{\rm coeff}([q_v])\|_{\rm std}
=J_{\rm center}|\mathcal W_{\rm flat}(D_v)|\,
\kappa_E^{1-N}\sqrt{\frac{C_NC_{2N}}{C_{3N}}}\,
\frac{c(\widehat q_v)^N\|\overline U_*(\widehat q_v)\|_{\rm Nm}}
{V_{\rm can}(D_v)}.
\tag{20}
$$

This formula holds off shell. In particular, its symmetric cofactor is the full polynomial

$$
\overline U_*(q)
=\int_0^1d\operatorname{Nm}_{D_q}(B_q-tF_q)[e_*]\,dt,
\qquad F_q=B_q+C_q.
\tag{21}
$$

It must not be replaced away from the fiber by \(\sum_i e_*(u_i)\prod_{j\ne i}B_q(u_j)\).

Normalize \(\|e_*\|_2=1\). Since \(B_q-tF_q=(1-t)B_q-tC_q\), the pointwise norm inequality gives

$$
\|\overline U_*(q)\|_{\rm Nm}
\le N\|e_*\|_\infty
\max\{\|B_q\|_\infty,\|C_q\|_\infty\}^{N-1}.
\tag{22}
$$

The Bergman estimate and the exact balanced-shift metric comparison imply

$$
\log\|\overline U_*(\widehat q_v)\|_{\rm Nm}
\le CN\log(N+1)+CN^2(\operatorname{Im}\alpha_*)^2
\le CN\log(N+1).
\tag{23}
$$

No inverse of a \(B_q\) value, multiplication singular value, or mark angle occurs. The other factors in (20) satisfy \(c(\widehat q_v)\le1\), \(|\log C_j|\le Cj\log(j+1)\), and the fixed differential conversion and center factor have logarithmic cost \(O(N+\log N)\). Combining (13), (16), and (20)--(23), and using \(H\le CN\), proves

$$
\boxed{
\sup_{\|v\|_2\le2\rho_N}
\|\Omega_{\rm coeff}([Q_0+v])\|_{\rm std}
\le\exp(CN\mathfrak m).
}
\tag{24}
$$

This is the full ambient version of the anchor source estimate. The loss is \(o(N^2)\) throughout the remaining regime \(H=o(N)\).

## Local complete class

The ball has simple roots, chiral clearance, fixed ordered root branches, and finite nonzero targets. Each root branch is contained in a single period chart. On those charts, change the smooth period coordinates of [physical Koszul descent](finite-beta-koszul-source-descent.md) to zero on the inner ball \(\|v\|_2<\rho_N\), using a cutoff supported in the larger ball. Make this change equivariantly on the finite collection of ordered lifts, then take the inherited canonical trace.

More explicitly, if \(\rho'_i=\rho_i+\sigma_i\), the source-descent homotopy is

$$
\alpha_{\rho'}-\alpha_\rho
=D_f\int_0^1\left(-\sum_i\sigma_i
\frac{\log A_i}{1-A_i}e_i\right)
\alpha_{\rho+t\sigma}\,dt.
\tag{25}
$$

On the inner ball, \(\rho'_i=0\) and \(\bar\partial\rho'_i=0\). Thus the new physical cocycle is exactly its local holomorphic source with no lower Dolbeault component there. Transporting (25) by the actual complementary map and taking the finite canonical trace preserves this equality of classes. All maps are regular on this ball; the [coherent supported transport](finite-beta-coherent-supported-transport-25.md) supplies the global supported class to which it is being compared.

Consequently the restriction of the actual complete physical coefficient class to the inner ball has the holomorphic scalar representative \(\Omega_{\rm coeff}\) bounded in (24). The construction does not merely compare the degree-zero component at the anchor. The original center and Weyl normalization is retained. No estimate for the cutoff homotopy outside the inner ball is claimed or needed for this local assertion.

## Normalized Taylor tensor

Use an orthonormal affine coordinate \(v\in\mathbb C^d\) in (5), and trivialize (3) by its standard affine frame, normalized at the anchor. Write the local source as the holomorphic coefficient \(s(v)\). The standard norm is

$$
\|\Omega_{\rm coeff}([Q_0+v])\|_{\rm std}
=\frac{|s(v)|}{(1+\|v\|_2^2)^{D/2}}.
\tag{26}
$$

Since \(\rho_N\le N^{-1}\), the frame conversion on the ball costs only a fixed factor. Equations (11) and (24) therefore give

$$
\sup_{\|v\|_2<\rho_N}|s(v)|\le M_N,
\qquad M_N=e^{CN\mathfrak m}.
\tag{27}
$$

Expand into homogeneous polynomials

$$
s(v)=\sum_{j\ge0}P_j(v),\qquad
P_j(v)=\frac1{j!}D^js(0)[v,\ldots,v].
\tag{28}
$$

For every unit vector \(\xi\), apply one-variable Cauchy to \(s(z\xi)\). It gives the dimension-independent diagonal tensor bound

$$
\boxed{\sup_{\|\xi\|_2\le1}|P_j(\xi)|
\le M_N\rho_N^{-j}
\le e^{C(N+j)\mathfrak m}.}
\tag{29}
$$

If a Hilbert norm of the whole symmetric tensor is desired, write \(P_j(v)=\sum_{|\gamma|=j}p_\gamma v^\gamma\) and use the induced symmetric-tensor norm

$$
\|P_j\|_{\rm sym}^2
=\sum_{|\gamma|=j}|p_\gamma|^2\frac{\gamma!}{j!}.
\tag{30}
$$

Integration over the unit sphere gives the exact identity

$$
\int_{S^{2d-1}}|P_j(\xi)|^2\,d\nu(\xi)
=\binom{d+j-1}{j}^{-1}\|P_j\|_{\rm sym}^2.
\tag{31}
$$

It follows that

$$
\boxed{\|P_j\|_{\rm sym}
\le\binom{N+j-2}{j}^{1/2}M_N\rho_N^{-j}
\le e^{C(N+j)\mathfrak m}.}
\tag{32}
$$

The last inequality uses \(\binom{N+j-2}{j}\le2^{N+j-2}\). These are bounds for the normalized Taylor tensor \(D^js/j!\); the unnormalized derivative additionally carries \(j!\). Restriction of the tensor to the \((N-2)\)-dimensional orthogonal normal complement of the pencil cannot increase (30). Mixed tangent-normal coefficients are included as well.

In particular, for any fixed \(C_0\), all orders \(0\le j\le C_0N\) satisfy

$$
\log\|P_j\|_{\rm sym}\le C_{C_0}N(H+\log(N+1))=o(N^2)
\quad\text{if }H=o(N).
\tag{33}
$$

These are jets of a representative of the entire class on the ordinary anchor ball. They are not jets taken on a resolution or only along a selected character family.

## Global boundary of the result

The [ordinary thickening theorem](finite-beta-pencil-physical-source-interface-23.md), now supplied with the coherent supported class, gives a scalar representative on

$$
\mathscr L_r=(\mathscr L,\mathcal O_{\mathcal B}/\mathcal I^{r+1})
\qquad\text{for }0\le r\le2N-5.
\tag{34}
$$

Let \(s_r\) be any such global representative, and let \(s_{\rm loc}\) be the local source constructed here. On the anchor chart their equality of classes has the form

$$
s_r-s_{\rm loc}=\delta_{\sigma_*}h_{\rm loc}
\quad\text{on the ordinary thickening},
\tag{35}
$$

for a local holomorphic \(\mathcal S\otimes\mathcal C_*^\vee\)-valued section \(h_{\rm loc}\). The local chart of the thickening is Stein, so this statement follows directly from the holomorphic Koszul complex. There is no bound here for \(h_{\rm loc}\) or for a global representative chosen compatibly with it.

At order zero the target vanishes on the pencil, so (35) is literal equality of scalar values. That is why the reduced source estimate could be propagated by its degree-\(4N-3\) polynomial description. At positive normal order the marked target is retained. Its boundary in (35) can change the scalar Taylor coefficients. Cauchy bounds for \(s_{\rm loc}\) therefore do not, by themselves, bound the coefficients of the global \(s_r\).

The unresolved quantitative step is specific: control the global removal of the lower components over the whole ordinary thickening, together with its marked-target boundary comparison (35), including the pencil's contact points and any intersecting physical component. The present result supplies a bounded actual local representative in every normal direction as input to that step. It supplies neither the complete nearby physical group nor its normal multiplicity or proper residue norm.
