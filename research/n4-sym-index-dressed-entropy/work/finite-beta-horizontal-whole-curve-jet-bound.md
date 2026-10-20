# A whole-curve bound for the horizontal normal source

Date: 2026-10-20. The actual horizontal three-packet family has a quantitative atlas on its entire effective ordered-fiber curve, including its small-nome neck and the resolved bases at multiplier value zero and infinity. After extracting the exact scalar coefficient \(B_k\), the reduced two-equation source, its first normal jet, the target and coordinate transitions needed for that jet, and the physical period data have norm at most \(\exp(O(k\log k))\). The bound includes \(5\mid k\).

The collision at multiplier value minus one is treated by the source-weighted square quotient and its quantitative regularity established separately. The estimate here is for the complement of compatible collision charts and for the overlaps with those charts. It does not identify the physical proper class with a scalar meromorphic reference. In particular, the full-class transport and the final compact trace pairing remain separate inputs.

The argument uses a genuine lower bound for an actual rank-three normal minor. The bound follows from explicit separated critical values of the degree-three multiplier; it is not inferred from fixed degree alone. These deductions await independent review.

## Statement and normalization

Use

$$
\beta=\frac{\pi}{\sqrt{15}},\qquad
\gamma=\frac{\beta}{18},\qquad
\zeta=e^{-4\pi i/5},
$$
$$
p=e^{-\beta-i\pi/5},\qquad
a=\zeta e^{-\gamma/k^2},\qquad
P=p^k,\qquad A=a^k=\zeta^k e^{-\gamma/k}.
\tag{1}
$$

The effective elliptic curve is \(E_P=\mathbb C^*/P^{\mathbb Z}\), and its actual multiplier is

$$
R_{P,A}(x)=
\frac{\theta(A^2x;P)\theta(x/A;P)^2}
{\theta(x/A^2;P)\theta(Ax;P)^2},
\qquad D_{P,A}(x)=x\partial_x\log R_{P,A}(x).
\tag{2}
$$

The continuous curve \(\mathcal C_k\) is the normalization of the ordered complete fibers

$$
R(r_1)=R(r_2)=R(r_3)=\lambda,\qquad r_1r_2r_3=1
\quad\text{on }E_P.
\tag{3}
$$

Let \(c_{k,s}\) be the actual Fourier coefficients in the [complete-curve determinant identity](finite-beta-packet-determinant-factorization.md). The [uniform horizontal coefficient estimate](finite-beta-horizontal-determinant-bound.md) supplies

$$
c k^{-10}\leq |c_{k,s}|\leq Ck^6,\qquad
\det M_s|_{\mathcal C_k}=c_{k,s}F(\lambda),\qquad
F(\lambda)=\frac{(\lambda+1)^2}{\lambda}.
\tag{4}
$$

Write \(C_\perp=\prod_{s=1}^{k-1}c_{k,s}\). With the source constants and exact cofactor normalization of the [packet normal-source formula](finite-beta-packet-normal-trace.md), put

$$
B_k=\frac{C_k^{\,3}C_*^{\,k}}{kC_\perp}.
\tag{5}
$$

Here \(C_k\) in (5) is the internal-packet source constant. In ordinary effective-center logarithmic coordinates \((z_1,z_2)\), the eliminated source is \(S_k\,dz_1\wedge dz_2\), and exactly

$$
\boxed{S_k|_{\mathcal C_k}=B_k F(\lambda).}
\tag{6}
$$

For all sufficiently large \(k\), choose the collision charts to have radii bounded below by \(e^{-Ck}k^{-C}\), shrinking the separately established regular collision charts if needed. There is an atlas of the rest of the resolved curve with the following bounds, for a uniform \(C\):

* The number of charts is at most \(e^{Ck}k^C\); all coordinate radii and the radii of nested cutoff supports are at least \(e^{-Ck}k^{-C}\).
* In each chart the two remaining equations have the form \(h,\ h\phi(h,q)\), with a smooth reduced curve \(h=0\). Their derivatives through the order needed below, coordinate and target transition derivatives through second order, and inverse normal derivatives are bounded by \(e^{Ck}k^C\).
* If the actual induced source is \((\omega_0(q)+h\omega_1(q)+O(h^2))\,dh\wedge dq\), then

$$
\boxed{
|\omega_0|+|\omega_1|
\leq |B_k|\,e^{Ck}k^C.
}
\tag{7}
$$

* Period lifts, their first derivatives, the first jets of their source transition units, and the derivatives of the partition of unity have the same \(e^{Ck}k^C\) bound. Keeping fixed Fourier-frame normalizations without simplifying their determinants weakens this harmlessly to \(e^{Ck\log k}\).

All norms are in the displayed normalized local coordinates. The chart count times any fixed product of these bounds is still \(e^{O(k\log k)}\). Only the already reduced two-dimensional problem is covered this way. No estimate involving the volume of a ball in \(3k-1\) dimensions is used.

More generally, the same statement holds at every fixed derivative order \(J\), with a constant \(C_J\). In particular one may retain the reduced source through order four, the target and coordinate maps through order five, and the derivatives required after removing the explicit resolved-base factors. The order \(J\) is fixed independently of \(k\). Collision divisions and the corresponding derivatives belong to the separately supplied collision calculation; the present estimates apply on its noncollision overlaps.

## Explicit ordinary critical value

The small-nome rational multiplier is

$$
R_{0,A}(x)=
-\frac{(1-A^2x)(x-A)^2}{(x-A^2)(1-Ax)^2}.
\tag{8}
$$

Besides its double zero \(A\) and double pole \(A^{-1}\), its critical points are the two roots of

$$
T_A(x)=Ax^2+(A+1)^2x+A.
\tag{9}
$$

Their discriminant is

$$
\operatorname{disc}_xT_A=(A^2+1)(A^2+4A+1).
\tag{10}
$$

The cubic fiber polynomial is

$$
H_A(x,\lambda)=-(1-A^2x)(x-A)^2
-\lambda(x-A^2)(1-Ax)^2.
\tag{11}
$$

Direct polynomial calculation gives

$$
\operatorname{disc}_xH_A
=-\lambda(A-1)^6(A+1)^2Q_A(\lambda),
\tag{12}
$$
$$
\boxed{
Q_A(\lambda)=
4A(A^2+A+1)^3(\lambda-1)^2
-(A-1)^6(A+1)^2\lambda.
}
\tag{13}
$$

In particular,

$$
\begin{aligned}
\operatorname{disc}_\lambda Q_A
&=(A-1)^6(A+1)^2(A^2+1)(A^2+4A+1)^3,\\
Q_A(1)&=-(A-1)^6(A+1)^2,\\
Q_A(-1)&=(A^2+1)(A^2+4A+1)^3.
\end{aligned}
\tag{14}
$$

These are exact identities. They can also be verified by differentiating (8): its derivative numerator is

$$
-(x-A)(A-1)^3(A+1)(Ax-1)\,T_A(x).
\tag{15}
$$

For every nonidentity fifth root \(A_0\), none of the factors in (10), (13)'s leading coefficient, or (14) vanishes. Indeed, \(A_0\) has order five, whereas \(A^2+1\) and \(A^2+A+1\) require order four and three; the roots of \(A^2+4A+1\) are real and off the unit circle. Thus the two values \(\Lambda_\pm(A)\) from (13) remain distinct and separated from \(0,\infty,1,-1\) as \(A\to A_0\).

For \(5\mid k\), put \(A=e^{-\varepsilon}\), \(\varepsilon=\gamma/k\). Equations (9) and (13) instead give

$$
r_\pm=-2\pm\sqrt3+O(\varepsilon),
\qquad
\Lambda_\pm
=1\pm\frac{\varepsilon^3}{3\sqrt3}
+O(\varepsilon^4).
\tag{16}
$$

In particular, the two ordinary critical values remain separated on the \(\varepsilon^3\) scale. The degenerating coefficient of the multiplier is retained in (16).

## Actual neck critical value

On a middle annulus the exact logarithm is

$$
\log R_{P,A}(x)
=-\sum_{n\geq1}
\frac{L_n(A)}{n(1-P^n)}
\left(x^n-\frac{P^n}{x^n}\right),
\qquad
L_n(A)=\frac{(A^n-1)^3(A^n+1)}{A^{2n}}.
\tag{17}
$$

For \(A\) near one, every \(L_n\) contains \((A-1)^3\). The quotient is bounded by a polynomial in \(n\) times \(e^{Cn/k}\). For \(A\) near the other four fifth roots, the same bound without that common small factor suffices. Thus the following expansions and their fixed-order derivatives are uniform in all five subsequences, with errors proportional to \(L_1\):

$$
R_{P,A}(\sqrt P\,y)
=1-L_1\sqrt P(y-y^{-1})+O(|L_1|\,|P|),
\tag{18}
$$
$$
D_{P,A}(\sqrt P\,y)
=-L_1\sqrt P(y+y^{-1})
-L_2P(y^2+y^{-2})
+O(|L_1|\,|P|^{3/2}).
\tag{19}
$$

Here \(y\) ranges over fixed compact annuli around \(i\) or \(-i\); the error notation denotes a uniform absolute bound, and a local choice of \(\sqrt P\) is understood. The two zeros are

$$
x_\pm
=\pm i\sqrt P+\frac{L_2}{L_1}P+O(|P|^{3/2}),
\qquad
\frac{L_2}{L_1}
=\frac{(A+1)^2(A^2+1)}{A^2}.
\tag{20}
$$

This quotient stays bounded above and away from zero on all five actual subsequences. Their critical values are

$$
\lambda_{\mathrm n,\pm}
=1\mp2iL_1\sqrt P+O(|L_1|\,|P|).
\tag{21}
$$

For \(5\mid k\), \(L_1=-2\varepsilon^3(1+O(\varepsilon))\). Hence the neck splitting is \(\asymp\varepsilon^3\sqrt{|P|}\), rather than \(\asymp\sqrt{|P|}\). This polynomial factor does not affect the exponential bound, but it is necessary for a uniform argument.

Away from the cluster of flavor divisors, the theta product is (8) times a unit whose logarithmic derivatives are \(O(P)\) in the four nonidentity subsequences and \(O(P\varepsilon^3)\) in the identity subsequence. The latter follows either by factoring \(A-1\) in the product or from (17). At the two roots of (9), the leading derivative is respectively a nonzero constant or a nonzero constant times \(\varepsilon^3\). The implicit function theorem therefore moves those roots by \(O(P)\), and moves their critical values by \(O(P)\), respectively \(O(P\varepsilon^3)\).

The divisor of \(R\) is exactly

$$
2[A]+[A^{-2}]-2[A^{-1}]-[A^2].
\tag{22}
$$

The four points in (22) are distinct for the actual regulated sequence. The logarithmic derivative has four simple poles, hence four zeros counted with multiplicity. Equations (9), (19), and their derivative estimates have already produced four distinct simple zeros. There are no additional ordinary critical points. Together with the double zero and double pole, these are the six simple ramification points of the actual degree-three map.

Consequently, with chordal distance for the fiber values,

$$
\boxed{
\min_{\nu\ne\mu}\operatorname{dist}_{\mathbb P^1}
(\lambda_\nu,\lambda_\mu)
\geq c\,k^{-3}\sqrt{|P|},
\qquad
\{\lambda_\nu\}=
\{0,\infty,\lambda_{\mathrm o,+},\lambda_{\mathrm o,-},
\lambda_{\mathrm n,+},\lambda_{\mathrm n,-}\}.
}
\tag{23}
$$

Increasing \(k_0\) absorbs all uniform error terms. In particular, no effective totally ramified three-torsion fiber occurs at sufficiently large horizontal rank.

## Branch chart and actual normal minor

Projection to one ordered root makes \(\mathcal C_k\to E_P\) a double cover: the other two roots can be exchanged. Its six branch points are the companions of the six ramification points of \(R\). Their locations are

$$
A^{-2},\quad A^2,\quad r_+^{-2}(1+O(P)),
\quad r_-^{-2}(1+O(P)),\quad
-1\mp2i\frac{L_2}{L_1}\sqrt P+O(P).
\tag{24}
$$

The last two formulas use \(P/x_\pm^2\) as the representative on \(E_P\). At a nonidentity fifth-root limit all limiting groups in (24) are separated: equality of two companions would force equality of their critical values, excluded by (13)--(14), while the neck companion has rational value one. At \(A\to1\), the first two points have separation \(\asymp\varepsilon\), the middle pair approaches \((-2\pm\sqrt3)^{-2}\), and the last pair has separation \(\asymp\sqrt{|P|}\). Thus this projection supplies ordinary root charts, six square-root charts, and explicit nested neighborhoods with separation at least \(e^{-Ck}k^{-C}\).

A second fact is needed to make these intrinsic charts compatible with the actual two Bethe equations. At a point of (3), their logarithmic Jacobian has entries that are fixed linear combinations of

$$
d_i=D_{P,A}(r_i),\qquad
d_1d_2+d_2d_3+d_3d_1=0.
\tag{25}
$$

For example, in suitable center coordinates it is

$$
\begin{pmatrix}
d_1+d_2&-d_2\\
-d_2&d_2+d_3
\end{pmatrix}.
\tag{26}
$$

Its entries determine all three \(d_i\) by fixed linear operations. It suffices to bound one \(d_i\) from below.

Here is a quantitative form of that bound outside the base charts. The four zeros of \(D\) are the simple points just located. Factoring its elliptic divisor into four theta zeros and four theta poles, and using the product bounds in the annulus \(|P|^{1/2}\leq |x|\leq |P|^{-1/2}\), shows that a value of \(D\) outside an \(\eta\)-neighborhood of its zeros is at least \(\eta^C e^{-Ck}k^{-C}\). The normalization constant is controlled by evaluating at \(x=1\):

$$
D_{0,A}(1)=-\frac{A^2+4A+1}{A^2-1}.
\tag{27}
$$

This is bounded away from zero at the four nonidentity limits and is \(\asymp\varepsilon^{-1}\) at the identity limit. Its theta correction is exponentially smaller. Thus the divisor factorization has no uncontrolled vanishing scalar.

Choose \(\eta=e^{-C_1k}k^{-C_1}\) with \(C_1\) large. If every \(r_i\) were in one of those four zero neighborhoods, two distinct critical neighborhoods could not occur in a fiber: the upper derivative bounds for \(R\), together with (23), exclude equal values there. All three roots also cannot lie in a single such neighborhood, because each critical point is simple and its local map has degree two. Quantitatively, the second logarithmic-coordinate derivative of \(R\) at a neck critical point is a nonzero constant times \(L_1\sqrt P(1+O(\sqrt P))\), and at an ordinary critical point it is bounded below by a constant times \(|A-1|^3\). Thus each has magnitude at least \(e^{-Ck}k^{-C}\). The higher derivative upper bounds and a further fixed shrink of \(\eta\) make the quadratic term dominate in its local disk. This proves the asserted local degree two with the same type of radius. The separated companions (24) lie outside those disks. At least one \(r_i\) is therefore outside every critical neighborhood. It follows that

$$
\boxed{
\max_i|d_i|\geq e^{-Ck}k^{-C},
\qquad
\max_{\alpha,\beta}
\left|\frac{\partial f_\alpha}{\partial z_\beta}\right|
\geq e^{-Ck}k^{-C}
}
\tag{28}
$$

on the ordinary part, using \(f_\alpha=1-\mathcal A_\alpha\) or the logarithmic targets. On their common zero set the two choices have the same derivative up to sign.

This also covers projection ramification. If two ordered roots coincide at an ordinary critical point, their \(d_i\)'s vanish, but the companion derivative does not. The other center coordinate, rather than the ramified projection coordinate, then gives the tangent parameter. Thus (28) does not divide by a normal minor that vanishes at such a point.

Theta products and their derivatives give matching upper bounds \(e^{Ck}k^C\) after deleting neighborhoods of physical poles of radius \(e^{-Ck}k^{-C}\). Apply the quantitative implicit function theorem with a nonzero entry from (28). It yields coordinates \(h=f_\alpha,q=z_\beta\), the reduced equations \(h,h\phi\), and their inverse and transition derivatives through any fixed order with the same kind of bound. In particular, the first normal derivative of a transition, rather than just its value on the curve, is controlled.

## Resolved base chart

The actual simultaneous physical blowup and the exact transverse elimination are those of [the packet base extension](finite-beta-packet-base-extension.md). Use effective logarithmic coordinates

$$
u=w^2\xi
\tag{29}
$$

at a zero base, with the inverse construction at an infinite base. At the double zero \(Ae^w\),

$$
\lambda=c_Hw^2(1+O(w)),\qquad
c_H=
-\frac{A(A^2+A+1)}{(A^2-1)^2}
\bigl(1+O(Pk^C)\bigr).
\tag{30}
$$

Hence \(c_H\) and \(c_H^{-1}\) have polynomial bounds, including \(c_H\asymp\varepsilon^{-2}\) in the identity subsequence. The remaining simple inverse branch and the finite-target equation give a nonzero \(\xi(0)\), also with polynomial bounds for it and its inverse. For \(A\to1\) this can be seen directly by scaling \(x=1+\varepsilon y\):

$$
R_{0,A}(1+\varepsilon y)\longrightarrow
\frac{(y-2)(y+1)^2}{(y+2)(y-1)^2}.
\tag{31}
$$

The displayed zero and pole factors are distinct, and the finite-target weighted chart uses nonzero leading coefficients of the double and simple branches. Normalize \(\xi\) by \(\xi(0)\). The effective normal derivative of an extreme target with respect to this normalized \(\xi\) is a nonzero unit. It and its inverse, as well as fixed-order chart derivatives, have polynomial bounds. The other four subsequences require no bubble scaling.

For precision, an effective logarithmic displacement is \(k\) times an original displacement. In the physical Fourier chart the coordinate matrix is therefore

$$
B_{\mathrm{eff}}=
\begin{pmatrix}
1&0&0\\
1&1/k&0\\
1&2w\xi/k&w^2/k
\end{pmatrix},
\qquad
\det B_{\mathrm{eff}}=w^2/k^2.
\tag{32}
$$

Thus

$$
\widehat D_s=w^2\det M_s
=k^2\det(M_sB_{\mathrm{eff}})
\tag{33}
$$

is the determinant of the actual resolved block up to the stated constant. Its entries extend holomorphically. On the curve,

$$
\widehat D_s=c_{k,s}w^2F(\lambda),\qquad
\widehat D_s(0)=c_{k,s}/c_H.
\tag{34}
$$

No merely formal rescaling of a polar matrix is used.

The original cross-triple theta divisors have separation at least \(ck^{-C}\): their arguments are \(a^j\omega^\ell\), with bounded \(j\), and the smallest relevant radial displacement is of order \(k^{-2}\). After the weighted factors have been removed, Cauchy estimates on disks of polynomial radius therefore bound the actual resolved block entries and fixed-order derivatives polynomially. The constants in (4), (30), and (34), followed by the \(3\times3\) adjugate formula, give polynomial bounds for each resolved block inverse. A common base-chart radius \(k^{-C}\) suffices for all modes.

Put \(W_*=W_{\mathrm{eff}}(r_1)W_{\mathrm{eff}}(r_2)W_{\mathrm{eff}}(r_3)\), and \(U=w^2W_*\) after substitution (29). The physical scalar pole and the coordinate Jacobian make \(U\) a holomorphic unit in this chart. Its logarithmic derivatives have polynomial bounds. One may verify this either from the physical triple factorization or by extracting the finitely many rational zero and pole factors from the small-nome gamma products. The bubble (31) handles \(A\to1\).

The coefficient of the reduced canonical form is, up to the fixed orientation,

$$
\frac{C_k^{\,3}}{k}\,
\frac{U^k}{\prod_{s=1}^{k-1}\widehat D_s}.
\tag{35}
$$

Its restriction is \(B_kw^2F(\lambda)\), whose relative norm is polynomial by (30). Its logarithmic derivative in the remaining normal direction is

$$
\boxed{
k\,\partial\log U
-\sum_{s=1}^{k-1}\partial\log\widehat D_s.
}
\tag{36}
$$

Every summand in (36) has a polynomial bound. Thus the first jet relative to \(B_k\) has a polynomial bound in the resolved base charts. This estimates the jet of the physical extended source, not just the restriction \(F(\lambda)\).

## Ordinary first normal jet

In an ordinary chart, partial residue in the nonzero Fourier directions gives

$$
S_k=\frac{C_k^{\,3}}{k}\,
\frac{W_*^k}{\prod_{s=1}^{k-1}\det M_s}.
\tag{37}
$$

Its first logarithmic derivative along any effective center direction \(v\) is exactly

$$
\boxed{
\partial_v\log S_k
=k\,\partial_v\log W_*
-\sum_{s=1}^{k-1}
\operatorname{tr}(M_s^{-1}\partial_vM_s).
}
\tag{38}
$$

The value of \(\det M_s\) in this formula may use (4); its derivative is the actual off-curve derivative. Differentiating \(c_{k,s}F(\lambda)\) in a normal direction is not justified and is not done here.

All poles of a sampled \(D\) on the curve lie over \(\lambda=0,\infty\). The effective pair-source logarithmic derivative additionally has the vector collision pole over \(-1\). On the ordinary chart complement, these divisors are at distance at least \(e^{-Ck}k^{-C}\). Original pair arguments are \(k\)-th roots of the effective ratios; taking that root loses at most a factor \(k\) in the separation. The original nome \(p\) is fixed. Theta-product bounds for \(D\), and their fixed-order derivatives, consequently bound the entries of \(M_s,\partial_vM_s\) by \(e^{Ck}k^C\), uniformly in \(s\).

By (4), each inverse is bounded using a single \(3\times3\) adjugate and the lower bound for \(F\) on this complement. It follows that each trace in (38), and then their sum, is at most \(e^{Ck}k^C\). The small-nome gamma products for \(W_*\) give the same bound for \(\partial_v\log W_*\): after at most a bounded number of period shifts, the arguments lie in the effective fundamental annulus, where only the explicit rational factors can be small. The remaining products and their logarithmic derivatives converge uniformly; the shifts contribute theta logarithmic derivatives of the same size.

Together with the exact value (6), this proves

$$
|S_k|+|\partial_vS_k|
\leq |B_k|e^{Ck}k^C.
\tag{39}
$$

There is no product of \(k-1\) inverse norms in (38). Such a product would introduce an unsupported quadratic exponential cost.

For example, let \(h=f_1\), \(q=z_2\), and \(T=\partial_{z_1}f_1\ne0\). The induced source coefficients are, with the canonical coordinate orientation,

$$
\omega_0=\frac{S_k}{T},\qquad
\omega_1=
\frac{\partial_{z_1}S_k}{T^2}
-\frac{S_k\,\partial_{z_1}T}{T^3}.
\tag{40}
$$

Equations (28), (39), and the upper derivative bounds prove (7). The other choices of nonzero entry give the same conclusion, with their explicit coordinate transition. The derivatives of \(\phi\), and the target-frame changes used when switching that entry, are fixed rational expressions in the same first and second target derivatives and powers of \(T^{-1}\). They therefore obey the same bound.

The \(f\)-to-logarithmic-target unit must also be retained. Its value and first derivative are given in [the full physical class transport](finite-beta-packet-full-class-transport.md), equations (15)--(20). The value is a sign on the fiber and its first derivative is a sum of target first derivatives. After regular elimination these add at most another factor \(k e^{Ck}k^C\), already allowed above.

For completeness, this reasoning controls every fixed source derivative, not only (38). A derivative of order \(j\) of \(\log\det M_s\) is a finite sum of traces of products containing at most \(j\) inverse blocks and derivatives of that same block. For fixed \(j\), the number and length of these products are independent of \(k\). Summing over \(s\) adds only a factor \(k\). The corresponding derivatives of \(\log W_*\) have the same theta/gamma bound. The ordinary derivatives of \(S_k\) are then its known value (6) times a fixed Bell polynomial in those logarithmic derivatives. Hence

$$
|\partial^\alpha S_k|_{\mathcal C_k}
\leq |B_k|e^{C_Jk}k^{C_J},
\qquad |\alpha|\leq J.
\tag{41}
$$

The base version uses \(U,\widehat D_s\) in place of \(W_*,\det M_s\) and the known value \(B_kw^2F\). The inverse target-coordinate derivatives are bounded by repeated differentiation of the implicit identities, using the one lower bound (28), or the base unit in (31). Alternatively, Cauchy estimates on a fixed number of nested two-dimensional disks lose only a fixed power of their radius. These arguments prove the stated source-order-four and target-order-five bounds without asking for a derivative order growing with rank.

## Atlas size, transition, and period

Equip the effective center surface \(E_P^2\) with its logarithmic flat coordinates. A fundamental rectangle has height \(O(k)\) and bounded horizontal period. Cover its product by a grid of radius \(r=e^{-Ck}k^{-C}\), choosing \(C\) large enough for the quantitative implicit charts above. The number of grid pieces is \(O(k^2r^{-4})=e^{O(k)}k^{O(1)}\). Retain the pieces meeting the curve, add the finitely many resolved base charts, and use the separately supplied collision charts. This bounds the atlas size without asserting a uniform fixed number of local coordinate disks.

On overlaps the coordinate maps come from the original two center coordinates, the weighted base chart, or the nonzero-minor implicit charts. Their first and second derivatives are controlled by (28)--(34) and the inverse function formulas. A physical period changes a logarithmic lift by at most a bounded number of effective periods on neighboring fundamental representatives. A change of packet root adds a constant root of unity and conjugates the Fourier block by a diagonal unit; it does not introduce a new small denominator. The first normal derivatives of these transitions are included in the same estimates.

A basic effective period coordinate is the real affine coordinate along \(\log P\); its derivatives in the logarithmic flat rectangle are \(O(1/k)\). Its local pullbacks have norm at most \(e^{Ck}k^C\). Horizontal physical source descent uses \(k\) times the effective character, as established in [the period-character calculation](finite-beta-packet-period-character.md). On the Bethe curve the corresponding transition unit is one; its first normal derivative is \(k\) times a sum of effective target derivatives, again \(e^{Ck}k^C\).

Smooth cutoffs on the nested grid and base charts can have derivatives of every fixed order bounded by a fixed power of \(r^{-1}\), hence by \(e^{Ck}k^C\). Their overlap homotopies use the actual transported source and period units. Locally flattening a period coordinate uses the explicit homotopy of the full-class transport; its first-jet coefficients involve only the bounded period coordinate, its first derivative, and the already bounded reduced source coefficients. The chart count and a fixed number of products of such coefficients preserve the bound \(e^{O(k\log k)}\).

The intrinsic projection description (24) is compatible with this ambient-grid construction. It explains the neck and the branch points, while (28) supplies the actual Bethe normal coordinate. At a square-root branch chart one switches the ambient tangent coordinate when necessary, rather than allowing an inverse projection derivative to diverge.

## Scope of the estimate

The input from the determinant calculation is both its exact \(F(\lambda)\) dependence and the polynomial nonvanishing of every coefficient. The additional geometric input proved here is the explicit six-value separation (23), which excludes total ramification and yields the actual normal minor bound (28). The base argument uses the physical weighted resolution, including its source and its resolved Fourier blocks.

After these steps, the only rank-growing sum in the first normal source is (38), or its holomorphic base version (36). All other analytic operations take place in a fixed-dimensional two-equation problem. Thus extracting \(B_k\) leaves no additional quadratic exponential cost in the noncollision atlas, in its source first jet, or in its period and overlap bounds.

This statement does not itself compute the signed trace. Its use in a compact trace bound requires the independently controlled collision quotient and the actual physical-class gluing. In particular, a scalar source agreeing only with (6) is not substituted for that class.
