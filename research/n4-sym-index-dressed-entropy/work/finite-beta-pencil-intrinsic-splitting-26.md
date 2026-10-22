# Quantitative intrinsic splitting on the theta pencil

Date: 2026-10-23. Batch 26. The explicit third-torsion mark gives a uniform lower bound \(\exp[-CN\log(N+1)]\) for the marked multiplication map on the entire projective coefficient space. On the actual two-character pencil, its aggregate volume has the stronger logarithmic bound \(CN(H+\log(N+1))\). A positive quotient metric then gives a quantitative \(\bar\partial\) splitting on every normal graded layer through order \(2N-5\), with this same subquadratic cost when \(H=o(N)\).

A second quotient construction packages the entire ordinary thickening into one vector bundle on the pencil. Its intrinsic \(\bar\partial\) inverse has an absolute norm bound, and the subsequent actual Koszul contraction into standard scalar jets has norm at most \(\exp[CN\log(N+1)]\). This avoids both a Birkhoff–Grothendieck splitting frame and iteration over the normal order. The remaining input is quantitative: the actual physical lower-component datum must have bounded norm in this explicit quotient metric, or a bounded lift into its presenting bundle. The local anchor source estimate does not supply that global input. The deductions await independent review.

## Setting

Use the fixed original torus and the unitary convention of [the canonical-frame note](finite-beta-pencil-canonical-frame-24.md):

$$
V_j=H^0(E,M^j),\qquad \deg M=N,\qquad \|q\|_2=1.
\tag{1}
$$

The constant-curvature metrics are tensor powers, and the torus has area one. Let \(g_E\) be the mean-zero Green logarithm. Its maximum is finite, and

$$
g_E(u)\ge\log\operatorname{dist}_E(u,0)-C_E.
\tag{2}
$$

For any nonzero section \(s\) of degree \(n\), including a section with multiple zeros,

$$
\|s(u)\|=c(s)\exp\!\left(\sum_{z\in(s)}g_E(u-z)\right),
\qquad c(s)=\exp\int_E\log\|s\|\,d\mu.
\tag{3}
$$

All divisors in this note count multiplicity. Fix the mark

$$
e_*(x)=\mathrm{const}\cdot\theta(x/b;p)^{3N},
\qquad b^N=\zeta_3Z,\qquad \|e_*\|_2=1,
\tag{4}
$$

where \(\zeta_3\ne1\) is a third root of unity. Identify the Hilbert quotient \(W=V_3/\mathbb Ce_*\) with \(e_*^\perp\). Write

$$
M_q:V_2\longrightarrow V_3,\quad t\longmapsto qt,
\qquad A_q=P_{e_*^\perp}M_q:V_2\longrightarrow W.
\tag{5}
$$

On the literal pencil \(\mathscr L\simeq\mathbb P^1\), let

$$
0\longrightarrow V_2\otimes\mathcal O(-1)
\xrightarrow{A}\ W\otimes\mathcal O
\longrightarrow\mathcal Q\longrightarrow0.
\tag{6}
$$

Thus \(\mathcal C_*|_{\mathscr L}=\mathcal Q(3)\), \(\operatorname{rank}\mathcal Q=N-1\), and \(\det\mathcal Q\simeq\mathcal O(2N)\). The quotient metric on \(\mathcal Q\) always means the one induced by the fixed Hilbert metric on \(W\).

## Uniform multiplication and mark angle

Put \(G_E=\max_Eg_E\). Since \(\|s\|\le c(s)e^{nG_E}\), equation (3) implies

$$
c(s)\ge e^{-nG_E}\|s\|_2.
\tag{7}
$$

Mean logarithms add under multiplication. Jensen's inequality therefore gives, for \(\|q\|_2=1\),

$$
\|qt\|_2\ge c(qt)=c(q)c(t)
\ge e^{-3NG_E}\|t\|_2.
\tag{8}
$$

The fixed-torus Bergman bound also gives \(\|M_q\|\le C_E\sqrt N\). This is a uniform statement over every unit \(q\), without a condition on its roots.

Let \(D_q=\sum_{i=1}^Nz_i\). The Abel sum of \(D_q-N[b]\) is the fixed nonzero third-torsion point \(\xi_3\). Set \(\delta_3=\operatorname{dist}_E(\xi_3,0)>0\). The triangle inequality in the flat torus yields

$$
\delta_3\le\sum_i\operatorname{dist}_E(z_i,b).
\tag{9}
$$

Consequently at least one root \(z_i\) satisfies \(\operatorname{dist}_E(z_i,b)\ge\delta_3/N\). Equations (2), (3), and (7), applied to the degree-\(3N\) mark, give

$$
\|e_*(z_i)\|=c(e_*)e^{3Ng_E(z_i-b)}
\ge e^{-CN\log(N+1)}.
\tag{10}
$$

Every section of \(qV_2\) vanishes at \(z_i\), also when \(z_i\) is a multiple root. Applying Bergman's evaluation bound in \(V_3\) to \(e_*-qt\) proves

$$
\boxed{
\eta(q):=\operatorname{dist}_{V_3}(e_*,qV_2)
\ge e^{-CN\log(N+1)}.
}
\tag{11}
$$

For \(v\in qV_2\), orthogonal projection away from the unit vector \(e_*\) satisfies \(\|P_{e_*^\perp}v\|\ge\eta(q)\|v\|\). Combining (8) and (11) gives

$$
\boxed{
e^{-CN\log(N+1)}\le\sigma_{\min}(A_q)
\le\|A_q\|\le C\sqrt N.
}
\tag{12}
$$

The constants depend only on the original torus and the chosen nonzero third-torsion characteristic. There is no genericity condition on \(q\) or on its pencil.

## Aggregate volume on the actual pencil

Now use the actual cyclic two-character pencil of [the source-norm theorem](finite-beta-pencil-source-norm-24.md). Write

$$
\mathfrak m=H+\log(N+1).
\tag{13}
$$

The [whole-pencil potential lemma](finite-beta-theta-pencil-low-moment.md), equations (10)–(11), implies

$$
\boxed{
\int_E|\log\|q(u)\||\,d\mu(u)\le C\mathfrak m
\qquad(\|q\|_2=1,\ [q]\in\mathscr L).
}
\tag{14}
$$

Here is the normalization check. In that lemma the endpoints have supremum norm one, and the larger coefficient has modulus one. Its representative \(\widetilde q\) satisfies \(\|\widetilde q\|_2\le2\), while Jensen and the lemma give \(\|\widetilde q\|_2\ge e^{-C\mathfrak m}\). Thus rescaling to unit \(L^2\)-norm changes the logarithmic integral by at most \(C\mathfrak m\). Equation (14) holds at every pencil parameter, including collision and contact parameters.

Take an orthonormal basis \(u_1,\ldots,u_{2N}\) of \(V_2\), and set

$$
G_q=M_q^*M_q,\qquad B_2(u)=\sum_{j=1}^{2N}\|u_j(u)\|^2.
\tag{15}
$$

Expansion of the two determinants and Fubini give the exact Gram determinant identity

$$
\det G_q=\frac1{(2N)!}\int_{E^{2N}}
\left\|\det[u_j(x_i)]\right\|^2
\prod_{i=1}^{2N}\|q(x_i)\|^2\,d\mu^{2N}.
\tag{16}
$$

The same integral with the product omitted is one. Its one-point density is \(B_2\): integrating a sum of functions of the individual points against that probability density gives \(\int_E B_2f\,d\mu\). Jensen's inequality applied to (16) therefore gives

$$
\log\det G_q\ge2\int_EB_2(u)\log\|q(u)\|\,d\mu(u).
\tag{17}
$$

The logarithmic zero singularities are integrable, so this use of Jensen is valid. Bergman's bound gives \(B_2\le CN\). Thus (14) and (17), together with the operator upper bound in (8), imply

$$
-CN\mathfrak m\le\log\det G_q\le CN\log(N+1).
\tag{18}
$$

The projection that defines \(A_q\) is a rank-one change of its Gram matrix. The matrix determinant lemma gives

$$
\det(A_q^*A_q)
=\det G_q\left(1-\|P_{qV_2}e_*\|^2\right)
=\det G_q\,\eta(q)^2.
\tag{19}
$$

Define the actual multiplication volume, evaluated at unit \(q\), by

$$
\mathcal D(q)=\sqrt{\det(A_q^*A_q)}.
\tag{20}
$$

Equations (11), (18), and (19) prove

$$
\boxed{
|\log\mathcal D(q)|\le CN\mathfrak m,
\qquad
\operatorname{osc}_{\mathscr L}\log\mathcal D\le CN\mathfrak m.
}
\tag{21}
$$

Using (12) separately for each of the \(2N\) singular values would give an unnecessary quadratic loss. Equation (16) controls their product directly. The improved volume estimate in (21) uses the actual two-character pencil; it is not claimed on all of \(\mathbb P(V_1)\).

## Intrinsic positive metric

Write \(\mathcal S=K_{\mathcal B}\otimes\det\mathcal C_*\simeq\mathcal O(4N-3)\), where \(\mathcal B=\mathbb P(V_1)\), and \(\mathcal F_1=\mathcal S\otimes\mathcal C_*^\vee\). On the line,

$$
\mathcal F_1(-h)
\simeq\mathcal O(4N-6-h)\otimes\mathcal Q^\vee
\simeq\mathcal O(2N-6-h)\otimes\bigwedge^{N-2}\mathcal Q.
\tag{22}
$$

The last isomorphism uses \(\det\mathcal Q\simeq\mathcal O(2N)\) through the actual exact sequence (6).

There are two metrics to distinguish. The canonical metric on the middle term in (22) is the standard source-line metric tensored with the dual quotient metric on \(\mathcal C_*\), and with the Fubini–Study metric on \(\mathcal O(-h)\). The exterior metric on the last term uses the quotient metric on \(\mathcal Q\) and the standard Fubini–Study line metric. The determinant isomorphism in (6) gives the exact pointwise relation

$$
\boxed{
\|v\|_{\rm ext}=\mathcal D(q)^{-1}\|v\|_{\rm can}.
}
\tag{23}
$$

Indeed the volume of an orthonormal domain basis after applying \(A_q\) is \(\mathcal D(q)\); the quotient determinant norm is its reciprocal in the fixed ambient determinant frame. This is one scalar determinant comparison. No arbitrary basis of \(\mathcal Q\) or splitting frame enters.

The quotient of a flat Hermitian bundle has semipositive curvature on a curve. More explicitly, the quotient curvature is the positive square of the second fundamental form of the kernel in (6). The induced exterior power has semipositive curvature as well. Normalize \(\omega_{\rm FS}\) so that the curvature of \(\mathcal O(1)\) is \(\omega_{\rm FS}\), and put \(d_h=2N-6-h\). Then

$$
i\Theta\!\left(\mathcal F_1(-h)\otimes K_{\mathbb P^1}^{-1},\ h_{\rm ext}\right)
\ge(d_h+2)\omega_{\rm FS}\,\mathrm{Id}.
\tag{24}
$$

For every \(0\le h\le2N-5\), one has \(d_h+2\ge1\). Identify \((0,1)\)-forms with values in \(\mathcal F_1(-h)\) with \((1,1)\)-forms with values in \(\mathcal F_1(-h)\otimes K^{-1}\). The Bochner–Kodaira identity and (24) give

$$
\|\bar\partial^*a\|_{\rm ext}^2
\ge c(d_h+2)\|a\|_{\rm ext}^2.
\tag{25}
$$

The absent \((1,2)\)-term is zero on a curve. The Hilbert-space duality argument for (25), or the corresponding Green operator, supplies a linear right inverse \(R_h\) with

$$
\bar\partial R_hf=f,\qquad
\|R_hf\|_{2,\rm ext}\le\frac{C}{\sqrt{d_h+2}}\|f\|_{2,\rm ext}.
\tag{26}
$$

This is the elementary positive-curvature case of the vector-bundle \(L^2\) estimate; a primary source is [Demailly, *Estimations L² pour l’opérateur \(\bar\partial\) d’un fibré vectoriel holomorphe semi-positif*, Ann. Sci. ENS 15 (1982)](https://www.numdam.org/item/ASENS_1982_4_15_3_457_0/). The displayed curvature inequality specifies the hypothesis used here.

Finally, (21), (23), and (26) prove

$$
\boxed{
\|R_hf\|_{2,\rm can}
\le C\exp\!\left(\operatorname{osc}_{\mathscr L}\log\mathcal D\right)
\|f\|_{2,\rm can}
\le e^{CN(H+\log(N+1))}\|f\|_{2,\rm can},
\quad 0\le h\le2N-5.
}
\tag{27}
$$

Tensoring with the fixed Hilbert space \(\operatorname{Sym}^h(\mathbb C^{N-2})^\vee\), which records the multiplicity of the ordinary normal graded layer, does not change this operator bound. No factor equal to that dimension is required in the Hilbert direct-sum norm.

## Whole ordinary thickening

Choose the orthogonal decomposition \(V_1=V_{\rm pen}\oplus V_{\rm nor}\), with \(\dim V_{\rm pen}=2\). The projective open set away from \(\mathbb P(V_{\rm nor})\) is canonically

$$
U=\operatorname{Tot}\!\left(\mathcal O_{\mathscr L}(1)\otimes V_{\rm nor}\right),
\qquad \pi:U\longrightarrow\mathscr L,
\qquad \mathcal O_{\mathcal B}(1)|_U\simeq\pi^*\mathcal O_{\mathscr L}(1).
\tag{28}
$$

Let \(\mathscr L_r\) be its order-\(r\) zero-section thickening. The finite flat map \(\pi_r:\mathscr L_r\to\mathscr L\) has

$$
(\pi_r)_*\mathcal O_{\mathscr L_r}
=\bigoplus_{h=0}^{r}\mathcal O(-h)\otimes\operatorname{Sym}^hV_{\rm nor}^*.
\tag{29}
$$

Use \(\mathcal Q=\mathcal C_*(-3)\) also for the ambient bundle. Since it is a quotient of \(W\otimes\mathcal O\), its exterior power is a quotient of \(\bigwedge^{N-2}W\otimes\mathcal O\). The ambient identity

$$
\mathcal F_1\simeq\mathcal O(2N-6)\otimes\bigwedge^{N-2}\mathcal Q
\tag{30}
$$

and exact finite pushforward therefore give a surjective morphism of vector bundles on \(\mathscr L\):

$$
\boxed{
\mathcal G_r:=\bigoplus_{h=0}^{r}
\mathcal O(2N-6-h)\otimes\operatorname{Sym}^hV_{\rm nor}^*
\otimes\bigwedge^{N-2}W
\twoheadrightarrow
\mathcal J_r:=(\pi_r)_*(\mathcal F_1|_{\mathscr L_r}).
}
\tag{31}
$$

Equip the source with its direct-sum Fubini–Study and induced Hilbert metrics, and equip \(\mathcal J_r\) with its quotient metric. This defines a smooth metric even at a contact parameter. Local freeness follows because \(\pi_r\) is finite flat and \(\mathcal F_1\) is locally free on \(\mathscr L_r\).

If \(0\le r\le2N-5\), every summand of \(\mathcal G_r\otimes K_{\mathscr L}^{-1}\) has line degree \(2N-4-h\ge1\). The quotient curvature formula gives

$$
i\Theta(\mathcal J_r\otimes K_{\mathscr L}^{-1})
\ge\omega_{\rm FS}\,\mathrm{Id}.
\tag{32}
$$

Applying the same Bochner–Kodaira argument once gives a right inverse on the complete thickening:

$$
\boxed{
\bar\partial R^{(r)}f=f,
\qquad \|R^{(r)}f\|_{2,\mathcal J_r}
\le C\|f\|_{2,\mathcal J_r},
\qquad 0\le r\le2N-5.
}
\tag{33}
$$

The constant does not grow with \(N\), \(r\), or the rank of \(\mathcal J_r\). All extension data between normal orders are already included in the holomorphic quotient map (31). There is no successive application of the layer estimate (27).

At \(r=0\), (31) is the exterior quotient metric used in (23). At positive \(r\), no uniform comparison with an arbitrary Taylor trivialization is claimed. For an actual form \(f\), however, any measurable lift \(\widetilde f\) through (31) gives the immediate bound \(\|f\|_{\mathcal J_r}\le\|\widetilde f\|_{\mathcal G_r}\). The missing comparison can therefore be approached by constructing a lift of the specific physical input rather than estimating the inverse of a general jet matrix.

## Polynomial bound for the scalar correction

The output metric comparison has a direct solution. Let \(\widetilde\sigma(q)=\operatorname{pr}_{W}F_q\) be the actual cubic lift of the marked target, and let \(a_1,\ldots,a_{2N}\) be a fixed unitary basis of \(V_2\). With the fixed unit volume of \(W\), define a linear functional on \(\bigwedge^{N-2}W\) by

$$
\mathcal P(q)[w]
=\det_W\!\left[A_q a_1,\ldots,A_q a_{2N},
\widetilde\sigma(q),w\right].
\tag{34}
$$

For decomposable \(w\), the last slot denotes its \(N-2\) columns; multilinearity defines the functional on the whole exterior power. It vanishes whenever \(w\) has a factor in \(\operatorname{im}A_q\). Hence (34) descends to the actual contraction

$$
\delta_{\sigma_*}:\mathcal F_1\longrightarrow\mathcal S.
\tag{35}
$$

The determinant in (34) is the forward exact-sequence determinant isomorphism. It involves no inverse of \(A_q\), \(\mathcal D(q)\), or a mark angle. Its degree in \(q\) is \(2N+3\), agreeing with the line-degree difference \((4N-3)-(2N-6)\).

The balanced flavor lift in the source-norm setting obeys \(\operatorname{Im}\alpha_*=O(N^{-2})\). Bergman's bound and the balanced-shift metric calculation give, uniformly for arbitrary coefficient sections \(q\),

$$
\|A_q\|\le C\sqrt N\|q\|_2,
\qquad
\|\widetilde\sigma(q)\|_2\le CN^{3/2}\|q\|_2^3.
\tag{36}
$$

Hadamard's exterior norm inequality consequently yields

$$
\boxed{
\|\mathcal P(q)\|\le e^{CN\log(N+1)}\|q\|_2^{2N+3}.
}
\tag{37}
$$

For a unit representative \(q\in V_{\rm pen}\), expand \(\mathcal P(q+v)\) into homogeneous normal polynomials \(\mathcal P_j(v)\), \(v\in V_{\rm nor}\). On \(\|v\|_2\le1\), equation (37) is still bounded by \(e^{CN\log(N+1)}\). One-variable Cauchy along each normal direction bounds each diagonal homogeneous polynomial by this same number. Integration over the unit sphere, or the symmetric-tensor identity used in [the ambient source-jet note](finite-beta-ambient-anchor-source-jet-25.md), then gives

$$
\|\mathcal P_j\|_{\operatorname{Sym}^jV_{\rm nor}^*\otimes(\bigwedge^{N-2}W)^*}
\le\binom{N+j-3}{j}^{1/2}e^{CN\log(N+1)}
\le e^{CN\log(N+1)}
\tag{38}
$$

for \(j\le2N+3\), after enlarging the absolute constant. This argument is valid for Hilbert-valued coefficients; it introduces no factor equal to the dimension of the exterior power.

The scalar jet bundle, equipped with the direct-sum standard metric, is

$$
\mathcal T_r:=(\pi_r)_*(\mathcal S|_{\mathscr L_r})
=\bigoplus_{h=0}^{r}
\mathcal O(4N-3-h)\otimes\operatorname{Sym}^hV_{\rm nor}^*.
\tag{39}
$$

Multiplication of symmetric tensors is orthogonal symmetrization of their tensor product and has norm at most the product of their norms. The truncated coefficient convolution from (38) has at most \(r+1=O(N)\) terms in each output. It therefore induces a bundle map \(\mathcal G_r\to\mathcal T_r\) with norm at most \(e^{CN\log(N+1)}\). Because this map factors through (31), taking a minimal-norm lift proves

$$
\boxed{
\|\delta_{\sigma_*}:\mathcal J_r\longrightarrow\mathcal T_r\|
\le e^{CN\log(N+1)},
\qquad 0\le r\le2N-5.
}
\tag{40}
$$

Combining (33) and (40) gives the complete scalar-correction estimate

$$
\boxed{
\|\delta_{\sigma_*}R^{(r)}f\|_{2,\mathcal T_r}
\le e^{CN\log(N+1)}\|f\|_{2,\mathcal J_r}.
}
\tag{41}
$$

Thus output comparison needs no normal analytic tube and no inverse estimate for the high-order marked multiplication jets.

## Input theorem and remaining boundary

Represent a total-degree-zero class on \(\mathscr L_r\) by a smooth scalar jet \(a_0\in\mathcal T_r\) and a \((0,1)\)-form \(a_1\) with values in \(\mathcal J_r\), with signs chosen so that \(\bar\partial a_0=\delta_{\sigma_*}a_1\). A curve has no higher Dolbeault degree. Then

$$
s_r=a_0-\delta_{\sigma_*}R^{(r)}a_1
\tag{42}
$$

is a global holomorphic scalar representative of the same class, and

$$
\boxed{
\|s_r\|_{2,\mathcal T_r}
\le\|a_0\|_{2,\mathcal T_r}
+e^{CN\log(N+1)}\|a_1\|_{2,\mathcal J_r}.
}
\tag{43}
$$

Each scalar summand in (39) has degree at most \(4N-3\), so the usual sphere/Fubini–Study evaluation estimate gives \(\sup\|s_r\|_{\mathcal T_r}\le C\sqrt N\|s_r\|_{2,\mathcal T_r}\), independently of the multiplicity of its symmetric normal coefficient spaces.

In particular, a representative with both input norms at most \(e^{CN(H+\log(N+1))}\) would give a global scalar representative with the same scale through every ordinary order \(r\le2N-5\). It is sufficient to bound a lift of \(a_1\) into the explicit bundle \(\mathcal G_r\). Equation (43) is a proved operator statement, conditional only in its application to the still-unbounded physical input.

The [ambient anchor estimate](finite-beta-ambient-anchor-source-jet-25.md) controls a holomorphic representative in one coefficient ball. It does not bound \(a_0\) and \(a_1\) over the complete projective pencil, nor a lift of \(a_1\) through (31). In particular, this note does not use anchor data to assert a bound for a global scalar representative. The actual complete physical period/overlap datum at contact parameters remains the principal source-norm task.

Even after that source task is supplied, the complete nearby physical group, its normal multiplicity, compatible isolating support, and residue functional require their own estimates. The present result removes the quantitative splitting operator and its scalar output conversion from that list of unknowns, while keeping the required physical input explicit.
