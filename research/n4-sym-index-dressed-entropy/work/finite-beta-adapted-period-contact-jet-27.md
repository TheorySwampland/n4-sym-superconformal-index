# Adapted physical period primitive and ordinary contact jet

Date: 2026-10-23. Batch 27. A common period shift of a contact component has an exact product primitive whose complementary transport cancels the dangerous internal rank-one cofactors. The usual logarithmic gauge primitive differs from this one by an explicit analytic two-index Koszul homotopy. Its target-space jets through linear order in the rank have cost at most \(\exp[CN\log(N+1)]\) on a target polydisk of radius \(c/N\).

The improved primitive still has a genuine ordinary coefficient pole in the actual theta/gamma model. For a proper three-level contact with ordinary exterior particles, its residue is \(x^4\) times an explicitly given vector. That vector is nonzero under a stated exterior cofactor condition, automatically in the four-particle model with one exterior reference. Along a finite-target branch \(y=v_0x^2+O(x^3)\), its second ordinary normal jet has a nonzero \(x^{-2}\) term. Thus this particular physical period representative does not automatically give a bounded lift into the bundle \(\mathcal G_r\) of [the intrinsic splitting theorem](finite-beta-pencil-intrinsic-splitting-26.md).

This is a representative calculation, not an obstruction to every representative of the physical class. A quantitatively controlled change of cochain, or an atlas whose transition support avoids the contact with controlled separation, can still remove it. The precise condition connecting the local calculation to a contact of the selected actual pencil is recorded below. These deductions await independent review.

A positive local replacement is available under an explicit mark condition: if the mark does not vanish at the middle particle, an actual marked equation has a regular normal pivot. Its zero is \(y=x^2u\) with \(u\) a unit throughout the exterior normal chart. A Koszul retraction then replaces the scalar source and the improved period primitive by holomorphic ordinary coefficient representatives. The necessary divided-difference homotopy is regular on the finite-target resolution. This closes the isolated-triple local lifting problem under the displayed condition; quantitative chart sizes and simultaneous contacts remain separate.

## Exact common period primitive

Use the independent physical equations \(f_i=1-A_i\), with one reference particle omitted. Let a contact component \(C\) be ordered consecutively among the independent indices, and put

$$
T_C=\prod_{i\in C}A_i,
\qquad
p_i=\prod_{\substack{j\in C\\j>i}}A_j\quad(i\in C),
\qquad p_i=0\quad(i\notin C).
\tag{1}
$$

The exact telescoping identity is

$$
\boxed{\sum_i f_ip_i=1-T_C.}
\tag{2}
$$

A common positive period shift of the component multiplies the actual source by \(T_C\). Consequently \(-\Omega\sum_i p_ie_i\) is a genuine primitive of the difference of the two holomorphic source representatives. This uses the full physical gamma source and its actual period character.

For an integer common shift \(m\), multiply (1) by

$$
S_m(T_C)=\frac{1-T_C^m}{1-T_C},
\tag{3}
$$

which is holomorphic near \(T_C=1\), including negative \(m\). More generally, a smooth common gauge interpolation uses the analytic divided difference of the corresponding power of \(T_C\). Its limit at \(T_C=1\) is the gauge displacement, with the sign fixed by that interpolation. Thus setting \(T_C=1\) does not by itself make the primitive vanish.

The off-shell redundancy coefficients in [the coefficient-source construction](finite-beta-theta-coefficient-source-class.md) are

$$
h_i=-\prod_{j\le i}A_j^{-1}.
\tag{4}
$$

Let \(P_{<C}\) be the product before the consecutive block \(C\). Then

$$
\boxed{p_i=-P_{<C}T_Ch_i\quad(i\in C).}
\tag{5}
$$

This proportionality is the exact cancellation mechanism. For the rank-one target matrix \(A_*=D-u h^T\), a degree-one complementary coefficient contains the internal skew combination \(h_ip_j-h_jp_i\). Equation (5) makes it zero for every pair in \(C\), throughout the finite-target neighborhood. The cancellation is off shell and does not require replacing \(h_i\) by its value \(-1\) on the physical fiber.

## Comparison with logarithmic gauge descent

Set

$$
g_i=\frac{\log A_i}{1-A_i},
\qquad
g_C=\frac{\log T_C}{1-T_C},
\qquad
w_i=g_i\mathbf1_C(i)-g_Cp_i.
\tag{6}
$$

The logarithms are the branches vanishing at the untwisted target. Since \(\log T_C=\sum_{i\in C}\log A_i\), equation (2) gives

$$
\sum_i f_iw_i=0,
\qquad w(0)=0.
\tag{7}
$$

An explicit universal antisymmetric filler is

$$
H_{ij}(f)=\int_0^1t\bigl[\partial_jw_i(tf)-\partial_iw_j(tf)\bigr]\,dt.
\tag{8}
$$

Differentiating (7) proves \(w_i=\sum_jf_jH_{ij}\). Therefore, with the standard Koszul sign,

$$
\boxed{
\sum_iw_ie_i
=\delta_f\!\left(-\sum_{i<j}H_{ij}e_i\wedge e_j\right).
}
\tag{9}
$$

Equations (6)–(9) compare the actual logarithmic common-gauge primitive with the product primitive, rather than comparing unrelated source numerators. A smooth gauge interpolation can include this replacement and its Dolbeault differential. The [all-degree canonical transport theorem](finite-beta-contact-complementary-minor-25.md) carries the filler regularly through the finite-target resolution.

On \(\max_i|f_i|\le c/N\), with fixed sufficiently small \(c\), every component product stays in one fixed logarithm disk and every partial product is bounded. Equations (1), (6), and (8) are then bounded by a fixed power of \(N\) in their natural coordinate norms. Cauchy estimates on a slightly larger polydisk give normalized target derivatives through order \(r\le C_0N\) bounded by

$$
\boxed{\exp[CN\log(N+1)].}
\tag{10}
$$

The number of target multiindices through this order is exponential in \(N\), which is absorbed in (10), including the Hilbert direct-sum norm. This is a quantitative statement in the independent target variables. Substituting their meromorphic functions of ordinary coefficient coordinates is a separate operation.

For example, at the reciprocal weighted boundary \((A_0,A_1,A_2)=(t,1,t^{-1})\), the logarithmic direction has

$$
(g_0,g_1,g_2)=(g(t),-1,tg(t)),
\qquad
g(t)+1=\frac{t-1}{2}+O((t-1)^2).
\tag{11}
$$

With the telescoping target matrix, its raw leading cofactor can contain \(g(t)+1\). Equation (9) removes this term by an actual source homotopy. A first ordinary pole deduced from (11) alone is consequently presentation dependent.

## Actual three-level contact

Consider three particles

$$
z_0=b,\qquad z_1=ba e^x,\qquad z_2=ba^2e^y,
\tag{12}
$$

and assume that the remaining particles are distinct and have no chiral contact with this triple or each other in the chart. The reference particle lies outside the triple. The actual flavor has no short period relation, so the three roots in (12) remain distinct at \(x=y=0\). Ordinary coefficient coordinates and ordered-root coordinates are therefore locally biholomorphic.

The true theta products and full gamma source have the exact local factorizations

$$
\begin{array}{lll}
B_0=x^2b_0,&B_1=(x-y)^2b_1,&B_2=yb_2,\\
C_0=yc_0,&C_1=x^2c_1,&C_2=(x-y)^2c_2,
\end{array}
\qquad
\mathcal H_\chi=\frac{\chi}{y},
\tag{13}
$$

where all lowercase factors are holomorphic units. The factorizations follow directly from \(B_Q=Q(\cdot/a^2)Q(a\,\cdot)^2\), \(C_Q=Q(a^2\,\cdot)Q(\cdot/a)^2\), and the actual simple gamma pole at distance two. No replacement by a rational toy kernel is made.

First take one exterior particle, so \(N=4\), and label it \(3\). Use a valid mark chart \(e_3\ne0\), and write the evaluation row functional

$$
D_{i3}=e_3r(z_i)-e_ir(z_3),\qquad i=0,1,2.
\tag{14}
$$

The three \(D_{i3}\) form an invertible evaluation frame on the rank-three marked quotient. Put \(D=\operatorname{diag}(B_0,B_1,B_2)\). The elementary rank-one identity

$$
\operatorname{adj}(A_*)^Th=\det(D)D^{-1}h
\tag{15}
$$

is polynomial after clearing its displayed diagonal inverses. Since \(p=-T_Ch\), it gives the exact transported product primitive, up to the common nonzero source/frame factor and the overall sign of the finite shift:

$$
\boxed{
\mathsf C_1(\Omega p)=
U\mathcal H_\chi
\bigl[C_1C_2D_{03}-B_0C_2D_{13}+B_0B_1D_{23}\bigr].
}
\tag{16}
$$

Here \(U\) includes the extended \(\Gamma_*\), the projective normalization, the fixed center convention, and the nonsingular coefficient canonical frame. It is a holomorphic unit locally. Equation (16) follows from \(A_i=-C_i/B_i\), not from restricting the target to one.

Substituting (13) gives

$$
\mathsf C_1(\Omega p)
=U\chi\,\frac{x^2(x-y)^2}{y}
\bigl[c_1c_2D_{03}-b_0c_2D_{13}+b_0b_1D_{23}\bigr].
\tag{17}
$$

The bracket has a nonzero value at \(x=y=0\): its coefficient vector has three nonzero entries, and (14) is an invertible frame. All three summands must be retained when computing this residue.

The reciprocal finite-target boundary is compatible with the actual kernel, rather than merely with valuation balance. For instance, choosing the exterior particle at \(z_3=-ba\) gives \(R(-1)=1\) and \(R(-a)R(-a^{-1})=1\). On \(y=x^2v\), the limiting multipliers consequently have the form

$$
(A_0,A_1,A_2,A_3)\longrightarrow(t,1,t^{-1},1),
\qquad t=\alpha v,\quad\alpha\ne0.
\tag{18}
$$

This does not assert an exact positive-dimensional Bethe fiber at a generic four-particle flavor. It establishes that the nonzero coefficient in (17) is compatible with the genuine untwisted finite-target boundary.

## Exterior particle factor at the original rank

The cancellation and residue formula do not require changing the original rank to four. Order a proper triple first, and let \(O\) denote all exterior particles, including the reference \(N\). Define

$$
d_N=1,\qquad d_j=-h_j\quad(j\in O,\ j<N),
$$
$$
S_e=\sum_{j\in O}\frac{d_je_j}{B_j},
\qquad
S_r=\sum_{j\in O}\frac{d_jr(z_j)}{B_j},
\qquad
K_i=S_er(z_i)-e_iS_r.
\tag{19}
$$

The outside \(B_j\) and \(d_j\) are units in the stated chart. Expanding the same rank-one formula, with the outside columns retained, gives

$$
\boxed{
\mathsf C_1(\Omega p)=
U\mathcal H_\chi\left(\prod_{j\in O}B_j\right)
\bigl[C_1C_2K_0-B_0C_2K_1+B_0B_1K_2\bigr].
}
\tag{20}
$$

This is the full-rank coefficient formula with the original gamma source and target normalization. If \(S_e(0)\ne0\), the three \(K_i(0)\) are linearly independent: as covectors on the full root evaluation algebra, their cluster coordinates are the three independent coordinates multiplied by \(S_e\), while their compensating terms are supported outside the cluster. Each annihilates the mark, so this argument takes place in the actual marked quotient. The residue in (20) is therefore nonzero under the explicit condition

$$
\boxed{S_e(0)\ne0.}
\tag{21}
$$

For one exterior particle, (21) is automatic from the valid mark chart. At higher rank it is a real condition on the exterior marked cofactor; it is not silently inferred from invertibility of the full evaluation matrix. If it fails, the displayed bracket in (20) remains the exact test for cancellation.

## Ordinary normal jet

Suppose an actual physical pencil branch passes through the contact, and in the preceding root chart it has

$$
y=y_*(x)=v_0x^2+O(x^3),\qquad v_0\ne0.
\tag{22}
$$

All other root coordinates can follow their holomorphic values on the branch. Since the roots stay distinct, \(n=y-y_*(x)\), together with the remaining transverse coordinates, is an ordinary holomorphic normal coordinate to that branch in coefficient space. Under (21), equation (20) has the exact meromorphic decomposition

$$
\mathsf C_1(\Omega p)=\frac{\mathscr R(x)}{y}+\mathscr Q(x,y),
\qquad
\mathscr R(x)=x^4\bigl(V_0+O(x)\bigr),\quad V_0\ne0,
\tag{23}
$$

where \(\mathscr Q\) is holomorphic. Hence its normalized order-\(h\) normal coefficient is

$$
[n^h]\mathsf C_1(\Omega p)
=\frac{(-1)^h\mathscr R(x)}{y_*(x)^{h+1}}
+[n^h]\mathscr Q(x,y_*(x)+n).
\tag{24}
$$

The second term is holomorphic at \(x=0\). It cannot cancel the leading pole of the first. In particular,

$$
\boxed{
[n^h]\mathsf C_1(\Omega p)
=(-1)^hv_0^{-h-1}x^{2-2h}\bigl(V_0+O(x)\bigr)
+\text{holomorphic},\qquad h\ge2.
}
\tag{25}
$$

The second normal jet has a nonzero double pole. It is not locally square-integrable in any smooth positive metric on the ordinary jet bundle. The quotient metric of \(\mathcal J_r\) in the intrinsic splitting theorem is such a metric. Thus multiplying this primitive by an overlap coefficient nonzero at the contact does not itself furnish the theorem's required bounded input for \(r\ge2\).

There is no conflict with canonical regularity. In the finite-target chart \(y=x^2v\), the coefficient in (17) is \(x^2(1-xv)^2/v\) times a holomorphic vector. The pulled-back canonical differential contributes an additional \(x^2\) in the \((x,v)\) directions. Ordinary transverse differentiation at fixed coefficient base instead differentiates across a tube whose width shrinks like \(|x|^2\).

## Relation with the actual contact divisor

The contact criterion (22) is testable in the actual pencil. In [the contact-divisor calculation](finite-beta-wall-pencil-contact-unfolding.md), its Casoratians are

$$
H_1=c_1R(z)R(z-\eta_*),\qquad H_2=c_2R(z)^2.
\tag{26}
$$

A zero \(r\) of the eigen-section gives roots \(r,r+\eta_*,r+2\eta_*\) in the same pencil member. If \(r\) is simple, \(R(r\pm\eta_*)\ne0\), and the universal root map is unramified at these three roots, then the first adjacent contact has order one and the distance-two contact has order two along the pencil. The second adjacent contact likewise has order one. Choosing the first separation as \(x\) gives (22), with nonzero \(v_0\).

To apply (25) directly to the selected full-rank pencil also requires the exterior-unit hypothesis of (13) and the noncancellation condition (21), or a corresponding calculation retaining simultaneous exterior contacts. The known pullback pencil can have many simultaneous contact copies; their extra source zeros must be retained. This note does not assert that the simple isolated-triple hypothesis holds uniformly on that pencil. It identifies the exact data to inspect and the residue formula to use when it does.

## What a target boundary can remove

Let \(b\) be the meromorphic degree-one representative in (20), and \(a\) its scalar source representative. Its exact chain identity is

$$
\delta_{\sigma_*}b=(1-T_C)a.
\tag{27}
$$

Taking the simple residue at \(y=0\) gives

$$
\boxed{
\delta_{\sigma_*|_{y=0}}\operatorname{Res}_{y=0}b
=(1-T_C)|_{y=0}\operatorname{Res}_{y=0}a.
}
\tag{28}
$$

The right side is not identically zero merely because \(T_C=1\) on the physical pencil. Thus the residue need not even be a cycle in the Koszul complex on the contact divisor. In that case a degree-two Koszul boundary alone cannot subtract its pole, since every such boundary is closed. If the right side does vanish, an actual degree-two filler for the residue, together with its normal compatibility and quantitative norm, is still required; closedness alone is insufficient.

The scalar contraction being polynomial and bounded in [the intrinsic splitting theorem](finite-beta-pencil-intrinsic-splitting-26.md) does not change this input issue. Its target vanishes on the reduced pencil, but positive normal orders retain its derivatives and can couple to the pole in (25).

Other changes of local scalar representatives and overlap cochains remain possible. In particular, flattening the period gauge in a contact neighborhood can move the transition support away from the pole. Quantitative use then requires the actual neighborhood radius, the associated normal Cauchy scale, and cutoff derivative bounds. Neither canonical regularity nor the bounded target-space replacement (10) supplies those ordinary coefficient estimates. The improved product primitive removes one artificial singular term and makes the remaining comparison explicit.

## Actual regular normal pivot

There is a direct local cochain replacement stronger than merely observing the pole. Retain the proper triple chart, write \(z\) for all exterior root coordinates, and suppose

$$
\boxed{e_1=e_*(z_1)\ne0\text{ at the contact}.}
\tag{29}
$$

Here particle \(1\) is the middle particle in (12). The following linear functional on root evaluations annihilates the mark and therefore defines an actual component of the marked target:

$$
\eta=F_0-\frac{e_0}{e_1}F_1,
\qquad F_i=B_i+C_i.
\tag{30}
$$

It also annihilates \(qV_2\), because evaluation at a root does. Thus (30) descends to the true quotient bundle; it is not an equation added to the marked system. Invertibility of the full evaluation matrix permits completing it to a holomorphic target frame near the contact.

The exact factorizations (13) imply

$$
\partial_y\eta(0,0,z_0)=c_0(0,0,z_0)\ne0,
$$
$$
\eta(x,0,z)=x^2
\left[b_0-\frac{e_0}{e_1}(b_1+c_1)\right](x,0,z).
\tag{31}
$$

At an untwisted finite-target contact, the middle multiplier tends to one, so \(c_1=-b_1\) at the center. The bracket in (31) is consequently \(b_0\ne0\) there. The holomorphic implicit-function theorem and (31) give

$$
\boxed{
\eta=U_\eta(x,y,z)\bigl(y-\phi(x,z)\bigr),
\qquad \phi(x,z)=x^2u(x,z),
\qquad U_\eta u\ne0.
}
\tag{32}
$$

The factor \(x^2\) holds for every nearby exterior normal \(z\), not only after restricting \(z\) to its physical-pencil value. Indeed \(\eta(x,0,z)\) is divisible by \(x^2\) identically, and its \(y\)-derivative remains a unit. Equivalently, the implicit solution has \(\phi(0,z)=\partial_x\phi(0,z)=0\). The use of the two triple evaluations in (30) is what preserves this divisibility; an arbitrary pivot mixing exterior targets would not provide it automatically.

If (29) fails, the exact criterion for a normal pivot is that the full vector \(\partial_y(F_i)\) is not proportional to the evaluation vector \((e_i)\). For example,

$$
c_0e_2-b_2e_0\ne0
\tag{33}
$$

suffices by using \(e_2F_0-e_0F_2\). That alternative still involves only triple evaluations and has the same \(x^2\) divisibility. No uniform lower bound for (29) or (33) is asserted.

## Local holomorphic replacement of the cochain

The scalar source has the same residue divisibility needed for the period primitive. To see this directly, the scalar determinant is \(\det D(1-h^TD^{-1}u)\). For the triple, (13) and the actual prefix products give \(h_0=O(x^2/y)\), \(h_1=O((x-y)^2/y)\), and \(h_2\) a unit; all exterior \(h_j\) are units. Each term of the scalar numerator is therefore divisible by \(x^2(x-y)^2\), with a holomorphic quotient. After multiplication by \(\mathcal H_\chi\), its residue is divisible by \(x^4\). This deduction retains the off-shell target matrix.

Consequently both the actual scalar source coefficients and the coefficients of the product primitive (20) belong to the local module

$$
\mathscr M=\left\{\frac{x^4V(x,z)}{y}+Q(x,y,z): V,Q\text{ holomorphic}\right\}.
\tag{34}
$$

Multiplication by holomorphic functions or by a holomorphic invertible target-frame matrix preserves this module. Evaluation at the actual pivot zero is now holomorphic:

$$
\boxed{
\left.\left(\frac{x^4V}{y}+Q\right)\right|_{y=\phi}
=\frac{x^2V}{u}+Q(x,x^2u,z).
}
\tag{35}
$$

This is more than the restriction to the reduced physical pencil: it is holomorphic in every exterior normal variable.

Here is the complete local Koszul operation, which also explains why a scalar substitution alone would be incomplete. Normalize the first target to \(\zeta=y-\phi(x,z)\) by the unit in (32). For every other target \(\tau_j\), use the holomorphic identity

$$
\tau_j(x,y,z)=\tau_j(x,\phi,z)
+\zeta\,k_j(x,y,z)
\tag{36}
$$

and subtract \(k_j\) times the first target. These are invertible holomorphic target operations, with their actual complementary source transformations retained. The resulting complex is

$$
K\bigl(\zeta,\tau^0(x,z)\bigr),\qquad
\tau^0_j(x,z)=\tau_j(x,\phi(x,z),z).
\tag{37}
$$

Let \(p\) evaluate coefficients at \(y=\phi\) and kill every term containing \(e_\zeta\); let \(i\) extend a coefficient independently of \(y\). On a term without \(e_\zeta\), define

$$
H(a)=e_\zeta\wedge
\frac{a-a|_{y=\phi}}{y-\phi},
\qquad H(e_\zeta\wedge b)=0.
\tag{38}
$$

The usual exterior signs give the exact chain homotopy

$$
\boxed{\delta H+H\delta=\operatorname{id}-ip.}
\tag{39}
$$

It applies to the scalar chart representatives and their finite-period overlap cochains together. Their relation \(\delta b=a_\alpha-a_\beta\) is preserved by \(p\), so (35) supplies compatible holomorphic scalar and degree-one representatives in the reduced regular-factor complex. Inclusion \(i\) and the inverse holomorphic target transformations return holomorphic ordinary representatives in the original local coefficient complex. The change of overlap includes the degree-two term \(H(b)\); it is not justified by asserting that the raw residue was already a degree-two boundary.

For the polar part of any coefficient in (34), the nontrivial divided difference in (38) is exactly

$$
\frac{x^4V/y-x^4V/\phi}{y-\phi}
=-\frac{x^2V}{u y}.
\tag{40}
$$

On the actual finite-target chart \(y=x^2v\), this is \(-V/(uv)\), which is regular because \(u\) and \(v\) are units. The holomorphic divided difference of \(Q\) is regular as well. Thus the local cochain replacement has a genuine regular homotopy on the same physical resolution, with no new unsupported source class.

This resolves the isolated-triple local lifting issue for the scalar source and the improved common-period overlap under (29), or under an alternative pivot satisfying (33). It does not by itself assemble the complete global overlap atlas or control simultaneous exterior contact components.

## Quantitative cost of the local replacement

The local estimate now asks for explicit units rather than a general inverse of a growing matrix. It depends on the mark ratio in (30), the nonzero pivot derivative in (31), the resulting unit \(u\), the holomorphic target shear (36), and bounds for the actual source factors on that chart.

Concretely, one needs a complex source chart of radius \(R\), upper bounds for its theta/gamma units and target-frame factors, lower bounds for \(|e_1|\), \(|\partial_y\eta|\), and \(|u|\), and a finite-target subchart

$$
0<v_{\min}\le|v|\le v_{\max},\qquad y=x^2v.
\tag{41a}
$$

The leading actual multiplier \(A_0=\alpha v+O(x)\), \(\alpha\ne0\), supplies such a local \(v\)-collar after shrinking around the untwisted target, but its uniform size as the rank and contact vary is not assumed. If \(|u|\ge u_{\min}>0\), the polar part of the homotopy has the direct bound

$$
\left|\frac{x^2V}{uy}\right|
\le\frac{\|V\|}{u_{\min}v_{\min}}.
\tag{41b}
$$

These are the actual quantities entering the implicit pivot and the source-specific homotopy.

Suppose a smaller complex chart of radius \(\rho\) is available on which these factors, their indicated inverses, and the holomorphic representatives in (35) are bounded by \(M\). Cauchy's estimate gives normalized coefficient jets of order \(m\) bounded by \(M(C/\rho)^m\); including the Hilbert count of normal monomials adds only \(\exp[O(N+m)]\) when \(m=O(N)\). Thus the logarithmic jet cost is bounded by

$$
\log M+m\log(C/\rho)+O(N+m).
\tag{41}
$$

For a fixed controlled chart this is linear in the requested order. No such uniform chart radius or uniform lower pivot bound is proved here. Establishing them at the actual contact parameters, and treating the simultaneous contacts carried by the full pencil, are the remaining steps before this local replacement supplies the global quantitative input to \(\mathcal G_r\).
