# Standard physical source norm on the exact wall pencil

Date: 2026-10-22. At a selected deep dangerous-mode auxiliary crossing, the complete reduced physical source class on the exact theta pencil has standard determinant-line norm at most

$$
\exp\!\left[C N\bigl(H+\log(N+1)\bigr)\right].
\tag{1}
$$

The estimate uses the original rank \(N=3k\), the original torus, the actual balanced auxiliary flavor, and a unitary theta-section frame. It is uniform over the complete projective pencil. Hence its logarithm is \(o(N^2)\) in the remaining wall regime \(H=o(N)\).

The central point is a quantitative comparison with the full coefficient determinant line. The physical source estimate is used on a small ordinary pencil disk, where all roots and chiral divisors have polynomial separation. An exact Frobenius determinant calculation controls the canonical coefficient frame there. The resulting polynomial section then propagates the estimate over the compact pencil. No inverse of a soft determinant enters this argument.

This is a bound for the reduced source class. It does not bound the complete proper trace, its normal residue, its supported extension, or the operator that removes lower components on a nonreduced neighborhood. The deductions await independent review.

## Setting and frame

Use the selected auxiliary mass crossing of [the exact theta-pencil theorem](finite-beta-wall-exact-theta-pencil.md). Keep

$$
N=3k,\qquad w=m\tau+r,\qquad
R=|w|^2,\qquad H=\frac{k\operatorname{Im}\tau}{R},
\qquad 5\mid m,
\tag{2}
$$

and the transition assumptions of [the actual quartic theorem](finite-beta-wall-soft-quartic.md). In particular,

$$
\nu_*\ne0,\qquad
|\nu_*|\asymp\frac1{k|w|},\qquad
\alpha_*=-\frac25+\frac{w\nu_*}{2\pi i k},
$$
$$
\boxed{cN^{-2}\le|\alpha_*+2/5|\le CN^{-2}.}
\tag{3}
$$

The balanced flavor is \(a_*=e^{2\pi i\alpha_*}\), with the original nome fixed. The source below is evaluated at this same auxiliary flavor. No physical-to-auxiliary source substitution is made.

By the linear isogeny pullback in [the source interface](finite-beta-pencil-physical-source-interface-23.md), the exact pencil is a literal line in the full space

$$
\mathcal B=\mathbb P(V_1),\qquad
V_j=H^0(E,M^j),\qquad \deg M=N.
\tag{4}
$$

Give \(E\) its area-one flat metric, give \(M\) a constant-curvature Hermitian metric, and use the resulting \(L^2\) metric on each \(V_j\). The fixed rescaling from the original additive coordinate only changes absolute constants in distance estimates. The two pencil sections have distinct characters under a common unitary cyclic action. Normalize them to be orthonormal:

$$
\|Q_0\|_2=\|Q_1\|_2=1,\qquad
\langle Q_0,Q_1\rangle=0,
\qquad Q_\varepsilon=Q_0+\varepsilon Q_1.
\tag{5}
$$

The cyclic endpoint \(Q_0\) is the inversion-fixed \(\lambda=1\) configuration. The standard metric on

$$
\mathcal S=K_{\mathcal B}\otimes\det\mathcal C_*
\simeq\mathcal O_{\mathcal B}(4N-3)
\tag{6}
$$

is the determinant-line metric from these fixed unitary vector spaces and the exact auxiliary sequence, with the mark normalized to \(L^2\)-norm one. It is not a jet-evaluation metric with an unestimated change of basis.

Put

$$
\mathfrak m=H+\log(N+1).
\tag{7}
$$

All constants below depend only on the fixed original torus and the fixed transition constants. They are independent of \(k,m,r\), the selected character, and the projective pencil parameter.

## Canonical frame comparison

Let \(g_E\) be the mean-zero Green logarithm, normalized by

$$
\Delta g_E=2\pi\delta_0-\frac{2\pi}{\operatorname{Area}(E)},
\qquad
g_E(z)=\log|z|+\log\kappa_E+o(1).
\tag{8}
$$

Write \(E_{\rm can}(z)=e^{g_E(z)}\), and, for a simple divisor \(D=(q)=\sum_i z_i\), set

$$
V_{\rm can}(D)=\prod_{i<j}E_{\rm can}(z_i-z_j)^2.
\tag{9}
$$

For \(\|q\|_2=1\), the product formula has the form

$$
\|q(z)\|=c(q)\prod_iE_{\rm can}(z-z_i),
\qquad
c(q)=\exp\!\left(\int_E\log\|q\|\,d\nu\right)\le1.
\tag{10}
$$

The last inequality is Jensen's inequality applied to \(\int\|q\|^2=1\).

The [canonical-frame calculation](finite-beta-pencil-canonical-frame-24.md) proves, in the stated standard metric, the exact norm identity

$$
\boxed{
\|\Omega_{\rm coeff}(q)\|_{\rm std}
=J_{\rm center}|\mathcal W_{\rm flat}(D)|\,
\kappa_E^{1-N}
\sqrt{\frac{C_NC_{2N}}{C_{3N}}}\,
\frac{c(q)^N\|\overline U_*\|_{\rm Nm}}{V_{\rm can}(D)}.
}
\tag{11}
$$

Here \(\mathcal W\) is the full original gamma pair source at \(a_*\), and \(\mathcal W_{\rm flat}=(2\pi i\sqrt{\operatorname{Im}\tau})^{N-1}\mathcal W\) converts the physical \(d\log z\) differential to the area-one flat coordinate. This fixed conversion has logarithmic cost \(O_E(N)\). Also, \(\overline U_*\) is the actual off-shell norm cofactor from the coefficient-source construction, and \(C_j\) are the unitary Frobenius determinant constants. That calculation also proves

$$
|\log C_j|\le Cj\log(j+1).
\tag{12}
$$

The cancellation in (11) includes the root Jacobian, both evaluation determinants, the auxiliary determinant, and the fixed center convention. In particular, no inverse multiplication-block singular value or mark angle is present in (11).

On the Bethe fiber, the cofactor is the polynomial expression

$$
\overline U_*
=\sum_i e_*(z_i)\prod_{j\ne i}B_q(z_j),
\qquad B_q(x)=q(x/a_*^2)q(a_*x)^2.
\tag{13}
$$

Fixed-torus Bergman bounds give \(\sup\|q\|,\sup\|e_*\|\le C\sqrt N\). The balanced shifts in \(B_q\) cost \(\exp[CN(\operatorname{Im}\alpha_*)^2]\) per value in the constant-curvature metric. Since \(\operatorname{Im}\alpha_*=O(N^{-2})\), equation (13) gives

$$
\boxed{\|\overline U_*\|_{\rm Nm}\le e^{CN\log(N+1)}.}
\tag{14}
$$

This bound divides by no \(B_q(z_i)\). From (10)–(14),

$$
\boxed{
\log\|\Omega_{\rm coeff}(q)\|_{\rm std}
\le\log|\mathcal W(D)|
-\log V_{\rm can}(D)+CN\log(N+1).
}
\tag{15}
$$

The remaining task is to control the two actual divisor-dependent quantities on an ordinary disk in the unitary pencil coordinate (5).

## Cyclic anchor and root derivative

At \(\varepsilon=0\), the roots form three cosets of \(H_{k,s}\). Their three quotient centers differ by the three nonidentity two-torsion points. After a common translation every root lies in \(E[2k]\), and the roots are distinct. Therefore

$$
\min_{i\ne j}\operatorname{dist}_E(z_i,z_j)\ge c/k.
\tag{16}
$$

The Green isogeny identity, proved in the canonical-frame note, gives the exact anchor

$$
\log V_{\rm can}(D_0)
=3k\left[\frac12\log k+\log\kappa_F-\log\kappa_E\right]
+2k\log2,
\tag{17}
$$

where \(F=E/H_{k,s}\) has its area-one reduced metric and modulus \(\rho\), with \(\operatorname{Im}\rho=H\). Since

$$
\kappa_F=2\pi\sqrt H\,|\eta(\rho)|^2,
$$

the normally convergent eta product implies

$$
\boxed{\log V_{\rm can}(D_0)\ge-CN\mathfrak m.}
\tag{18}
$$

For an individual root, the same identity evaluates the sum of its Green interactions with the other roots. The self-coset contribution is

$$
\frac12\log k+\log\kappa_F-\log\kappa_E,
$$

and the other two contributions are Green values at two nonzero two-torsion points of \(F\). Each such value has absolute value at most \(C(H+\log(H+1))\), directly from the fixed-degree theta product. Thus

$$
\sum_{j\ne i}g_E(z_i-z_j)\ge-C\mathfrak m.
\tag{19}
$$

The logarithmic-potential estimate in [the pencil-moment theorem](finite-beta-theta-pencil-low-moment.md), after the harmless \(L^2\) normalization in (5), gives

$$
c(Q_0)\ge e^{-C\mathfrak m}.
\tag{20}
$$

Indeed a unit \(L^2\) section has supremum between one and \(C\sqrt N\); changing between that normalization and the theorem's endpoint supremum normalization changes the mean logarithm by at most \(C\log(N+1)\).

At a simple zero, differentiation of (10), with the local metric normalized to one at the zero, now yields

$$
\boxed{
\|\nabla Q_0(z_i)\|
=c(Q_0)\kappa_E
\exp\!\left(\sum_{j\ne i}g_E(z_i-z_j)\right)
\ge e^{-C\mathfrak m}.
}
\tag{21}
$$

Only a lower bound for these individual derivatives is used. The much smaller product of all of them is not inverted as a single unstructured determinant.

## Ordinary pencil disk

On fixed-torus disks of radius \(cN^{-1/2}\), normal holomorphic frames have uniformly bounded metric ratio. Bergman and Cauchy estimates in these frames give polynomial bounds in \(N\) for \(Q_1\), \(\nabla Q_1\), and \(\nabla^2Q_0\). Together with (16) and (21), the quantitative one-variable Rouché theorem supplies disjoint root disks and a parameter radius

$$
\boxed{\rho_N\ge e^{-C\mathfrak m}}
\tag{22}
$$

such that every root of \(Q_\varepsilon\), \(|\varepsilon|\le2\rho_N\), continues holomorphically from its root of \(Q_0\). Increasing the fixed constant in (22), and taking \(\rho_N\le N^{-1}\), one can arrange

$$
\boxed{
\max_i\operatorname{dist}_E(z_i(\varepsilon),z_i(0))\le N^{-5}.
}
\tag{23}
$$

For clarity, one chooses a root-disk radius below a fixed power of \(N^{-1}\) times \(e^{-C\mathfrak m}\). On its boundary, the linear term of \(Q_0\) dominates its quadratic remainder by (21). The polynomial upper bound for \(Q_1\) then gives a parameter disk with radius of the form (22). The implicit root derivative is at most \(e^{C\mathfrak m}\) times a fixed power of \(N\); a further polynomial shrink gives (23). Every such polynomial loss is already absorbed by \(\mathfrak m\).

The chiral clearance at the cyclic anchor is also polynomial. A root difference belongs to \(E[2k]\). If it differs from \(\pm\alpha_0\) or \(\pm2\alpha_0\), \(\alpha_0=-2/5\), that difference is a nonzero torsion point of order at most \(10k\), and so has distance at least \(c/k\). If it equals that torsion point exactly, (3) gives its distance from the actual auxiliary divisor. Hence

$$
\operatorname{dist}_E\!\left(z_i(0)-z_j(0),
\{0,\pm\alpha_*,\pm2\alpha_*\}\right)\ge cN^{-2}
\tag{24}
$$

for nonzero pair differences. After (23), this remains true with a smaller fixed constant throughout the disk (22).

Finally, \(|\nabla g_E(u)|\le C(1+\operatorname{dist}_E(u,0)^{-1})\). Equations (16) and (23) imply

$$
\left|\log V_{\rm can}(D_\varepsilon)
-\log V_{\rm can}(D_0)\right|\le CN^3N^{-5}\le C.
$$

Thus

$$
\boxed{
\log V_{\rm can}(D_\varepsilon)\ge-CN\mathfrak m,
\qquad |\varepsilon|\le2\rho_N.
}
\tag{25}
$$

This ordinary disk is used only to bound the source section. It is not asserted to isolate the full nearby Bethe fiber.

## Actual auxiliary source on the disk

Every regular member of the exact pencil solves the Bethe equations at the same \(a_*\). Consequently the completion defect in [the auxiliary-flavor source theorem](finite-beta-auxiliary-flavor-source-bound.md) vanishes exactly. Its unsmoothing estimate, the whole-pencil low moment, and the clearance (24) give

$$
\boxed{
\log|\mathcal W(D_\varepsilon)|
\le C\mathfrak m^2+CN\log(N+1),
\qquad |\varepsilon|\le2\rho_N.
}
\tag{26}
$$

No limiting argument at a chiral pole is used in (26). The physical gamma coefficient is evaluated directly in a region where the actual auxiliary vector and chiral divisors have the stated clearance.

Combine (15), (25), and (26). The reduced quotient geometry gives \(H\le CN\); in particular \(\mathfrak m^2\le CN\mathfrak m\) for large \(N\). Therefore

$$
\boxed{
\sup_{|\varepsilon|\le2\rho_N}
\|\Omega_{\rm coeff}(Q_\varepsilon)\|_{\rm std}
\le e^{CN\mathfrak m}.
}
\tag{27}
$$

This is the required full coefficient-frame bound. It is obtained directly from the original source and exact determinant identities; the partial-hard source is not silently identified with an ambient coefficient value.

## Whole-pencil propagation

The complete contact extension and the reduced-class identification in [the source interface](finite-beta-pencil-physical-source-interface-23.md) identify the restricted physical class with a holomorphic section

$$
s\in H^0(\mathbb P^1,\mathcal O(D)),\qquad D=4N-3.
\tag{28}
$$

The exact pencil remains at the finite untwisted target at its contact points; (3) excludes short flavor-period relations there. These are the same extension hypotheses used in that interface. This use of the reduced source class makes no assertion about a supported ordinary thickening.

In the affine frame from the orthonormal pencil basis, write

$$
s(\varepsilon)=\sum_{j=0}^{D}s_j\varepsilon^j.
$$

Since \(\rho_N\le N^{-1}\), converting (27) from its standard norm to this affine coefficient costs at most a fixed factor. Cauchy's estimate gives

$$
|s_j|\le e^{CN\mathfrak m}\rho_N^{-j}.
$$

For every \(\varepsilon\in\mathbb C\),

$$
\frac{|\varepsilon|^j}{(1+|\varepsilon|^2)^{D/2}}\le1,
\qquad 0\le j\le D.
$$

Using (22),

$$
\boxed{
\sup_{\mathbb P^1}\|s\|_{\rm std}
\le(D+1)e^{CN\mathfrak m}\rho_N^{-D}
\le e^{CN\mathfrak m}.
}
\tag{29}
$$

The constant in the last expression has been enlarged. This proves (1), including the point at infinity and all collision/contact parameters. A polynomial source section cannot acquire an independent large value there once its coefficients have been controlled in the stated unitary frame.

## Scope of the bound

Equation (29) closes the standard determinant-line norm comparison for the reduced full-rank pencil. It retains the original gamma source, the actual auxiliary flavor, the Weyl and center convention, and the entire reduced period class. Its cost is subquadratic whenever \(H=o(N)\), including the remaining labels with \(R\to\infty\).

The pointwise ratio \(\|\Omega_{\rm coeff}\|/|\mathcal W|\) can diverge at a root collision because the physical vector zero has been canceled in the coefficient frame. This is why (15) was used on the ordinary disk and (29) was obtained by holomorphic propagation, rather than by imposing a uniform pointwise comparison over all pencil parameters.

For the actual grouped trace, the following information remains separate:

* The supported transport of the complete class through a mixed root-collision and chiral-contact resolution, including its nullhomotopies away from the physical zero set.
* The relevant ordinary normal thickening and the norm of its full source representative.
* The complete proper nearby fiber, its normal residue, and the gluing of coupled pencil directions.

The bound on a reduced source section does not estimate any of these operators by itself. The actual local normal model in [the wall unfolding note](finite-beta-wall-local-unfolding-24.md) gives additional specific structure, but its full supported trace is not replaced by evaluation of (29).
