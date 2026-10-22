# Physical source restriction to an exact theta pencil

Date: 2026-10-22. An exact theta pencil on a smaller cyclic quotient lifts to a literal projective line in the full rank coefficient space. Its auxiliary theta section is quadratic along that line. Thus the full physical source class, with its original regulator and all complementary directions, can be used without replacing it by a scalar source restriction to the smaller model.

The target bundle on this line has a useful positivity property. It implies that the restriction of the complete physical Koszul class to the reduced pencil is determined by a global holomorphic section of degree \(4N-3\). The positive Dolbeault-degree period term on the reduced line is cohomologically zero. More generally, through normal order \(2N-5\), any coefficient-space class has a global holomorphic scalar representative on the ordinary coefficient thickening. This last statement is a precise algebraic interface; identifying such an ordinary thickening with a physical finite-target neighborhood still requires the actual comparison.

These results do not compute the pencil's physical trace. A trace sees its normal equations, any embedded structure, and its compatible support. Neither the reduced restriction nor the existence of a bounded-degree representative supplies that information or a bound on its norm. The deductions await independent review.

## Exact pencil and full rank

Let \(E\) be the original fixed elliptic curve and let \(H'\subset E\) be a finite subgroup. Write

$$
\pi:E\longrightarrow E'=E/H',\qquad |H'|=g.
\tag{1}
$$

Suppose that the exact smaller-packet Bethe system has a theta pencil

$$
Q'_{[s:t]}=sQ'_0+tQ'_1\in H^0(E',M'),
\qquad \deg M'=3d,
\tag{2}
$$

and that the two sections are linearly independent. Its flavor is the image of the original flavor under the isogeny; it is not assigned a regulator at rank \(3d\). The [exact finite-theta pencil theorem](finite-beta-wall-exact-theta-pencil.md) supplies such a pencil at the selected deep dangerous-mode auxiliary crossing, using [the squared-eigenfunction mechanism](finite-beta-volterra-squared-eigenfunction-pencil-23.md). The source conclusions below are stated for an exact pencil, and retain that theorem's regime when applied to this construction.

Pullback is linear and injective:

$$
H^0(E',M')\lhook\joinrel\longrightarrow H^0(E,\pi^*M').
$$

Consequently

$$
\boxed{
Q_{[s:t]}=s\pi^*Q'_0+t\pi^*Q'_1,
\qquad L=\deg\pi^*M'=3dg=N,
}
\tag{3}
$$

is a literal line \(\mathscr L\simeq\mathbb P^1\) in the full projective theta space \(\mathcal B=\mathbb P(V_1)\), \(V_r=H^0(E,M^r)\), \(M=\pi^*M'\). In a horizontal presentation the pullback is simply substitution by the quotient monomial. The intrinsic statement (3) does not depend on that presentation.

The Bethe theta equation commutes with the pullback: flavor translation commutes with \(\pi\), and both cubic terms have the same balanced translation character. Thus an exact identity \(F_{Q'}=Q'T'\) pulls back to

$$
F_Q=QT,
\qquad T=\pi^*T'.
\tag{4}
$$

This proves the full equation, including the packet tangent. It also shows why taking a product of separately parameterized factors would give the wrong degree count: the section of the full invariant divisor is a linear pullback of the quotient section.

The source used below is the full rank-\(L\) physical class of [the theta coefficient construction](finite-beta-theta-coefficient-source-class.md). No hard Fourier mode is eliminated in (3), and no identity between a smaller-model scalar density and the full complementary source is assumed.

## Complete auxiliary lift

Use the nontrivial third-torsion mark \(e_*\) from the coefficient construction. On \(\mathcal B\), it gives the exact sequence

$$
0\longrightarrow V_2\otimes\mathcal O(2)
\xrightarrow{\ m_Q\ }
(V_3/\mathbb Ce_*)\otimes\mathcal O(3)
\longrightarrow\mathcal C_*\longrightarrow0,
\tag{5}
$$

where \(\operatorname{rank}\mathcal C_*=L-1\), and \(m_Q\) is injective at every projective point. Let \(\sigma_*=[F_Q]\). An exact pencil has \(\sigma_*|_{\mathscr L}=0\).

Its unique auxiliary lift is a section of \(V_2\otimes\mathcal O_{\mathscr L}(2)\). In homogeneous pencil coordinates it therefore has the form

$$
\boxed{
T_{[s:t]}=s^2T_{00}+stT_{01}+t^2T_{11}.
}
\tag{6}
$$

This follows from the injective bundle map (5) and does not require division by one chosen value of \(Q\), a monic convention, or an assumption that \(Q_0,Q_1\) have disjoint divisors. If the pencil is first established for ordinary parameters, the exact section identity extends to its compact closure. There is no auxiliary zero at infinity in the marked model.

The compact line can still meet root collision and chiral contact. Its generic physical target is \(A_i=1\), so its strict transform in a resolution of the target graph stays over that finite target. This is a compact physical lift of the line, not a statement that an arbitrary neighborhood in coefficient space avoids the polar target.

## Auxiliary flavor and contact extension

The coefficient source construction proves contact extension by unwrapping a finite contact graph into flavor levels. The same argument applies to a balanced auxiliary flavor whenever it has no short flavor-period relation. The relevant deep-wall crossing has this property.

In the original additive coordinate write \(\alpha_0=-2/5\), \(\omega=w/k\), and use the wall parameter \(\nu\). The original flavor is

$$
a_*=e^{2\pi i\alpha_*},\qquad
\alpha_*=\alpha_0+\frac{\omega\nu_*}{2\pi i}.
\tag{7}
$$

For the selected transition collar in [the quartic theorem](finite-beta-wall-soft-quartic.md),

$$
0<|\nu_*|\asymp|\nu_{\rm phys}|,
\qquad |\nu_{\rm phys}|=\frac{\beta}{18k|w|}.
$$

Hence

$$
\boxed{0<|\alpha_* -\alpha_0|\le Ck^{-2}.}
\tag{8}
$$

Let \(\Lambda=\mathbb Z+\tau\mathbb Z\), whose nonzero vectors have a fixed positive minimum length. If \(r\alpha_*\in\Lambda\) for some \(1\le r\le cL\), then

$$
5r(\alpha_* -\alpha_0)\in\Lambda.
$$

Its norm is \(O(k^{-1})\), since \(L=3k\). For large \(k\), it must be zero, contradicting the first inequality in (8). Thus no such relation occurs, for every fixed \(c\). In particular, every contact cycle involving the \(L\) particles unwraps. This excludes the fifth-torsion center itself, which is not the nonzero selected crossing.

The contact circulation estimate of the coefficient-source note consequently applies at this auxiliary crossing. It extends the holomorphic coefficient, every lower Dolbeault component, and the coherent period homotopies on the resolved finite-target lift of the complete pencil. This uses the original gamma source at the balanced auxiliary flavor; it does not substitute a source at another rank.

On the reduced physical pencil, all period characters \(A^n\) equal one. Therefore the holomorphic core is a single-valued section of the coefficient source line

$$
\mathcal S=K_{\mathcal B}\otimes\det\mathcal C_*
\simeq\mathcal O_{\mathcal B}(4L-3).
\tag{9}
$$

The center factor, finite Weyl trace, root Jacobian, target cofactor, and auxiliary determinant are exactly those of equations (17)–(29) in the coefficient-source note. They are not newly normalized along the pencil. The contact estimate concerns the coefficient in (9) without relying on a discrepancy factor of the canonical differential, so its restriction is regular on the normalized compact line.

## Target splitting on the pencil

Restrict (5) to \(\mathscr L\), and twist by \(\mathcal O(-3)\):

$$
0\longrightarrow\mathcal O(-1)^{2L}
\longrightarrow\mathcal O^{3L-1}
\longrightarrow\mathcal C_*|_{\mathscr L}(-3)
\longrightarrow0.
\tag{10}
$$

The quotient is globally generated. Write its splitting as

$$
\mathcal C_*|_{\mathscr L}
\simeq\bigoplus_{i=1}^{L-1}\mathcal O(a_i).
$$

Global generation in (10) and the determinant of (5) give

$$
\boxed{
a_i\ge3,\qquad
\sum_i a_i=5L-3,\qquad
a_i\le2L+3.
}
\tag{11}
$$

More generally, the sum of any \(j\) of the \(a_i\)'s is at most \(2L+3j\). Indeed the other \(L-1-j\) summands contribute at least \(3(L-1-j)\) to the fixed total.

Set

$$
\mathcal F_j=\mathcal S\otimes\bigwedge^j\mathcal C_*^\vee.
\tag{12}
$$

For \(j\ge1\), every line summand of \(\mathcal F_j|_{\mathscr L}\) has degree at least

$$
\boxed{2L-3-3j.}
\tag{13}
$$

In particular,

$$
H^1(\mathscr L,\mathcal F_1|_{\mathscr L})=0,
\qquad L\ge3.
\tag{14}
$$

No estimate for a splitting frame or its inverse follows from (11). The proof below uses its cohomological consequence only.

## Reduced complete source

Since \(\sigma_*\) vanishes on \(\mathscr L\), the differential of the restricted Koszul complex is zero. A curve has coherent cohomology only in degrees zero and one. Therefore the total-degree-zero hypercohomology is

$$
\mathbb H^0\!\left(\mathscr L,
\mathcal S\otimes K(\sigma_*)|_{\mathscr L}\right)
\simeq
H^0(\mathscr L,\mathcal S|_{\mathscr L})
\oplus
H^1(\mathscr L,\mathcal F_1|_{\mathscr L}).
\tag{15}
$$

Combining (14) and (15) gives the exact reduced-class statement

$$
\boxed{
\mathbb H^0\!\left(\mathscr L,
\mathcal S\otimes K(\sigma_*)|_{\mathscr L}\right)
\simeq H^0\!\left(\mathbb P^1,\mathcal O(4L-3)\right).
}
\tag{16}
$$

Here restriction means the derived restriction of the coefficient-space class from the coefficient construction. It can be calculated from its locally free complex; it is not an undefined pullback of a singular current. A representative first constructed on a common resolution must be compared with that coefficient-space class before this operation.

The degree-zero component of the physical period cocycle restricts to the holomorphic core, because \(\log A_i=0\) on the line. Its positive Dolbeault component restricts to a class in the vanishing second summand of (15). Thus it is removable by a homotopy on the reduced line. Formula (16) concerns the entire restricted class, rather than merely asserting that the scalar period character is one.

This removal on the line does not remove the period homotopy in a neighborhood. That distinction is essential for a continuous-fiber trace.

## Finite normal jet interface

Let \(\mathcal I\) be the ideal of the literal line in \(\mathcal B\), and define its ordinary coefficient thickening by

$$
\mathscr L_r=(\mathscr L,\mathcal O_{\mathcal B}/\mathcal I^{r+1}),
\qquad r\ge0.
\tag{17}
$$

The conormal bundle is \(\mathcal I/\mathcal I^2\simeq\mathcal O(-1)^{L-2}\). Its order-\(h\) layer is a direct sum of copies of \(\mathcal O(-h)\). By (13), the coherent group

$$
H^1(\mathscr L_r,\mathcal F_j|_{\mathscr L_r})
$$

vanishes whenever

$$
\boxed{r\le2L-2-3j,\qquad j\ge1.}
\tag{18}
$$

This follows by induction through the ideal filtration, using \(H^1(\mathbb P^1,\mathcal O(b))=0\) for \(b\ge-1\). There is no higher coherent cohomology on these thickenings.

For \(0\le r\le2L-5\), take \(j=1\). The hypercohomology edge map is consequently surjective:

$$
\boxed{
H^0(\mathscr L_r,\mathcal S|_{\mathscr L_r})
\twoheadrightarrow
\mathbb H^0\!\left(\mathscr L_r,
\mathcal S\otimes K(\sigma_*)|_{\mathscr L_r}\right).
}
\tag{19}
$$

One can see (19) directly on the two standard affine charts of the line. A total-degree-zero Čech cocycle consists of scalar local sections and an overlap section of \(\mathcal F_1\). Vanishing of its \(H^1\) splits the overlap section into two local sections. Subtracting their Koszul coboundary makes the scalar sections agree. This argument retains the target differential on the thickening; it does not set the normal equations to zero.

If also \(r\le2L-8\), then \(H^1(\mathcal F_2|_{\mathscr L_r})=0\), and there are no additional degree-two Čech relations. In that range one has the sharper presentation

$$
\mathbb H^0\!\left(\mathscr L_r,
\mathcal S\otimes K(\sigma_*)|_{\mathscr L_r}\right)
\simeq
\frac{H^0(\mathscr L_r,\mathcal S)}
{\delta_{\sigma_*}H^0(\mathscr L_r,\mathcal F_1)}.
\tag{20}
$$

Only the surjectivity (19) is claimed in its larger range. At \(r=0\), the direct argument (15)–(16) applies for every \(L\ge3\).

The scalar space in (19) is explicit. Choose a linear complement to the two-dimensional pencil plane. The open set where the pencil coordinates do not vanish simultaneously is the total space of \(\mathcal O(1)^{L-2}\) over the line. Hence

$$
\boxed{
H^0(\mathscr L_r,\mathcal S)
\simeq\bigoplus_{h=0}^{r}
H^0\!\left(\mathbb P^1,\mathcal O(4L-3-h)\right)
\otimes\operatorname{Sym}^h(\mathbb C^{L-2})^\vee.
}
\tag{21}
$$

For \(r\le2L-5\), all the displayed degrees are nonnegative. Its dimension is at most

$$
(4L-2)\binom{L+r-2}{r}=e^{O(L)}
\qquad\text{when }r=O(L).
\tag{22}
$$

Thus the ordinary coefficient jet problem has linear longitudinal degree and exponential, rather than unbounded, coefficient count. Neither (19) nor (22) bounds the operator that produces the scalar representative from a physical cocycle.

## Norm and support boundary

For the reduced section there is a simple, conditional propagation estimate. Let \(D=4L-3\), use pencil coordinates \([1:\varepsilon]\), and trivialize the actual source line by the corresponding fixed determinant-line frame. If its polynomial coefficient \(s(\varepsilon)\) satisfies

$$
|s(\varepsilon)|\le M\qquad (|\varepsilon|\le\rho),
$$

Cauchy's estimate gives

$$
\boxed{
\sup_{\mathbb P^1}\|s\|_{\mathrm{FS}}
\le(D+1)M\max(1,\rho^{-D}).
}
\tag{23}
$$

The cyclic construction avoids an arbitrary conditioning problem for the pencil plane itself. Average a Hermitian metric on \(V_1\) over the finite cyclic action. The two sections have distinct characters, so they are orthogonal; normalizing each gives an orthonormal pencil basis and its standard Fubini–Study metric. The source frame in the local bound must still be the same determinant-line frame as in (23). Converting the physical soft coordinate to this normalized pencil coordinate, and converting the partial hard source to the full coefficient source, are actual comparisons.

The [hard partial-source tube](finite-beta-cyclic-hard-partial-source.md) supplies local analytic information in its own actual frames. If that comparison were proved with cost \(e^{O(k\log k)}\), and supplied the standard-frame bound \(M=e^{O(k\log k)}\) on a disk of radius \(\rho\ge e^{-C(H+\log^2k)}\), equation (23) would immediately give

$$
\log\sup\|s\|_{\mathrm{FS}}
\le O(kH+k\log^2k).
\tag{24}
$$

Since \(H\asymp k/R\), this is \(o(k^2)\) when \(R\to\infty\). Equation (24) is conditional on the stated full coefficient-frame estimate. The polynomial propagation (23) is proved; the missing comparison involves the partial hard Jacobian, the full coefficient determinant line, and the ambient normal source value.

In particular, this note does not establish any of the following from degree alone:

* A controlled ordinary coefficient thickening of the entire finite-target pencil, including its contact points.
* A bound for the homotopy used to remove lower components in (19), or for the normal order needed by the actual embedded zero scheme.
* A compatible isolating neighborhood for the complete physical group, or a bound for its normal residue.

The new conclusion is the exact source interface: a full-rank literal pencil, its quadratic auxiliary lift, complete finite-target source extension at the selected auxiliary crossing, and a degree-\(4L-3\) description of the entire reduced source class. The finite-jet statement (19) specifies how much more can be represented by scalar polynomial data once the ordinary coefficient-neighborhood comparison is available.
