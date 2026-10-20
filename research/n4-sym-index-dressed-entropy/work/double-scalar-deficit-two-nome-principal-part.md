# Complete deficit-two first-nome principal part

Continuation (2026-10-20): [the signed first-layer estimate](double-scalar-deficit-two-nome-signed-bound.md) now bounds this complete principal part on its stationary compact chart. It is not uniform in nome depth or period coalescence and does not sum the layers.

Date: 2026-10-20. At the first pure wall \(t_0^2=p^{-1}\), the complete deficit-two physical current has three polar shape types: two horizontal pairs, one horizontal pair together with one vertical pair, and one three-box horizontal row. Their two negative-power coefficients are given below with the original factorials, Fourier marks, relative root faces, and scalar Jacobian. The horizontal-pair double pole includes the diagonal and row–core contact currents from the first normal jet.

The remaining shape \((2,1)\) has a one-sided moving root pole but no internal nome pole. Its compact original-root pairing is at worst logarithmic at this wall in the specified isolated parameter patch, so it contributes no negative power. This distinction is needed to justify completeness of the polar list after the root pairing.

This is an exact one-layer current formula. It does not provide a signed large-rank bound or a sum over successive nome layers.

## Physical setting

Use the complete physical factors

$$
\Gamma(z)=\Gamma_e(z;p,q),\qquad
\varkappa=(p;p)_\infty(q;q)_\infty,
\tag{1}
$$

$$
\mathfrak K(z)=
\frac{\Gamma(tz)\Gamma(uz)\Gamma(t/z)\Gamma(u/z)}
{\Gamma(z)\Gamma(tuz)\Gamma(1/z)\Gamma(tu/z)},
\qquad
\mathfrak c=\varkappa\frac{\Gamma(t)\Gamma(u)}{\Gamma(tu)}.
\tag{2}
$$

Keep balance \(tuw=pq\). The regular exponential source, its diagonal terms, and its balance dependence are already included in (2). The original \(U\)-to-\(SU\) scalar divisor remains outside this expression.

Take

$$
t_0^2=p^{-1},\qquad
x=pt^2=1-h,\qquad
t(h)=t_0(1-h)^{1/2},
\tag{3}
$$

and approach with \(0<x<1\). Fix generic \(u,p,q\), and an actual compact central original-root chart on which no additional scalar or nome sheet meets the chain. This is a local parameter patch around the specified wall. For example, a sufficiently small central chart, generic scalar phases, and separated nomes allow the nonlisted divisors to remain clear. At additional intersections, their joint currents must be added; the formula is not a prescription to ignore them.

Pair the actual central and diffuse filters on this common current. Their sum is one, including all \(h\)-jets, by [nome filter recombination](double-scalar-nome-filter-recombination.md). Every physical slot remains in the full kernel. There is no freely chosen insertion replacing the physical source.

Let \(r=N-2\), and retain the inherited \(r\)-root chart \(\Omega_r\), its boundary and orientation, and the original factor

$$
\exp\!\left(2\pi i\lambda\sum_{a=1}^{r}\xi_a\right).
\tag{4}
$$

This factor is included in every pairing below. Its marks are the original roots only. Relabeling root roles uses the permutation symmetry of this same chart.

## Complete shape list

Write \(H=(2)\), \(V=(1,1)\), \(T=(3)\), \(L=(2,1)\), and \(W=(1,1,1)\). A total deficit of two consists of one three-box shape or two two-box shapes. At the wall in (3), their internal nome orders are

| Shape type | Pole order | Original combinatorial factor |
|---|---:|---:|
| \(H,H\) and \(N-4\) singletons | \(2\) | \(1/(2!(N-4)!)\) |
| \(H,V\) and \(N-4\) singletons | \(1\) | \(1/(N-4)!\) |
| \(T\) and \(N-3\) singletons | \(1\) | \(1/(N-3)!\) |
| \(V,V\) and \(N-4\) singletons | \(0\) | \(1/(2!(N-4)!)\) |
| \(L\) or \(W\), with \(N-3\) singletons | \(0\) | \(1/(N-3)!\) |

The \(H,V\) factor already includes both labeled orders. These factors follow directly from the original \(1/r!\), not from multiplying scalar residues. For \(N=3\), only the single-three-box rows of the table are present.

The internal orders follow either from the full hook formula or from equation (15) of [successive nome layer](double-scalar-nome-layer-row.md) with \(\ell=2,A=1,B=0\). In particular, the \(L\) shape has two leg-zero hooks of length one, so it has no internal pure-\(t\) nome pole.

## Horizontal pair and its contact jet

In this section set \(n=N-4\). The two-row activities and spectator products are precisely the full physical quantities in [two-row nome contact](double-scalar-nome-diagonal-contact.md). For clarity, define their wall values here:

$$
V_2=
\frac{\theta(ut_0;q)\theta(u/p;q)}
{\theta(t_0;q)\theta(p^{-1};q)},
\tag{5}
$$

$$
S(z)=
\frac{\theta(uz/p;q)\theta(ut_0/z;q)}
{\theta(z/p;q)\theta(t_0/z;q)},
\tag{6}
$$

$$
R(z)=
\prod_{j=1}^{2}
\frac{\theta(ut_0^jz;q)\theta(ut_0^j/z;q)}
{\theta(t_0^jz;q)\theta(t_0^j/z;q)}.
\tag{7}
$$

Let all unlabelled physical factors in a wall expression be evaluated at \((t_0,u)\). For two horizontal anchors \(v_1,v_2\) and retained roots \(Y=(y_1,\ldots,y_n)\), put

$$
\boxed{
H_0(V)=
V_2^2\,\mathfrak c^n
\prod_{i<j}\mathfrak K(y_i/y_j)\,
R(v_1/v_2)
\prod_{a=1}^2\prod_{j=1}^n S(v_a/y_j).
}
\tag{8}
$$

This is the literal wall value of the regularized two-horizontal-row density. Define \(H_1\) explicitly in the next section.

Use the one-sided Cauchy current

$$
\mathcal C_+(z)
=\operatorname{PV}\frac{z}{1-z}+\frac12\delta_1,
\tag{9}
$$

with the approach convention \(x\uparrow1\) in (3). The two-row current coefficients are

$$
J_0=\langle\Omega_r,H_0\rangle,
\tag{10}
$$

$$
\boxed{
\begin{aligned}
J_1={}&
\langle\Omega_r,H_1+H_0\rangle
-\frac12\langle\Omega_r\cap\Delta_{12},H_0\rangle\\
&-\sum_{a=1}^2\sum_{j=1}^n
\langle\Omega_r,\mathcal C_+(v_a/y_j)H_0\rangle.
\end{aligned}
}
\tag{11}
$$

Thus the \(H,H\) contribution is

$$
\frac{1}{2!\,n!}
\left(\frac{J_0}{h^2}+\frac{J_1}{h}+o(h^{-1})\right).
\tag{12}
$$

Equation (11) follows from the exact physical normal factors

$$
Q_x(z)=
\frac{(1-z)(1-z^{-1})}{(1-xz)(1-x/z)},
\qquad
B_x(z)=\frac{1-z}{1-xz},
\tag{13}
$$

whose current jets are

$$
Q_{1-h}=1+h\left(1-\frac12\delta_1\right)+o(h),
\qquad
B_{1-h}=1-h\mathcal C_++o(h).
\tag{14}
$$

These formulas retain the contact layer. Replacing (14) by pointwise derivatives would omit the delta term in the first formula.

## Explicit physical first jet

The first jet in (11) can be written using finitely many gamma logarithmic derivatives. Set

$$
\Psi(z)=z\frac{d}{dz}\log\Gamma(z),
\qquad
\Psi_1(z)=
z\frac{d}{dz}\log\!\bigl[(1-pz)\Gamma(z)\bigr].
\tag{15}
$$

The second expression is regular near \(z=p^{-1}\). All functions below are evaluated at \(t=t_0\); the formulas are interpreted after canceled multiplication if a displayed logarithmic derivative is evaluated at a zero of the accompanying factor.

The normalized horizontal activity is

$$
a_2(h):=h\mathfrak A_2(t,u)
=
\varkappa
\frac{\Gamma(t)\,[(1-pt^2)\Gamma(t^2)]\,
\Gamma(u)\Gamma(u/t)}
{\Gamma(t^{-1})\Gamma(ut)\Gamma(ut^2)}.
\tag{16}
$$

Its logarithmic jet is

$$
\begin{aligned}
g_A:=
\left.\partial_h\log a_2(h)\right|_0
={}&-\frac12\Psi(t_0)-\Psi_1(p^{-1})
+\frac12\Psi(u/t_0)\\
&-\frac12\Psi(t_0^{-1})
+\frac12\Psi(ut_0)+\Psi(u/p).
\end{aligned}
\tag{17}
$$

The Cartan and retained-pair jets are

$$
g_c=-\frac12\Psi(t_0)+\frac12\Psi(t_0u),
\tag{18}
$$

$$
g_K(z)=
-\frac12\bigl[
\Psi(t_0z)+\Psi(t_0/z)
-\Psi(t_0uz)-\Psi(t_0u/z)
\bigr].
\tag{19}
$$

For the regular part of the horizontal row–core factor, after removing \(B_x(z)\), the jet is

$$
\begin{aligned}
g_S(z)={}&
-\Psi_1(z/p)
-\frac12\Psi(t_0/z)
+\frac12\Psi(u/(t_0z))\\
&+\Psi(uz/p)
-\frac12\Psi(1/(t_0z))
+\frac12\Psi(t_0u/z).
\end{aligned}
\tag{20}
$$

For the regular part of the two-horizontal-row interaction, after removing \(Q_x\), it is

$$
\begin{aligned}
g_U(z)=\sum_{\epsilon=\pm1}
\bigl[
&-\tfrac12\Psi(t_0z^\epsilon)
+\tfrac12\Psi(uz^\epsilon/t_0)
-\tfrac12\Psi(z^\epsilon/t_0)\\
&+\tfrac12\Psi(ut_0z^\epsilon)
-\Psi_1(z^\epsilon/p)
+\Psi(uz^\epsilon/p)
\bigr].
\end{aligned}
\tag{21}
$$

These formulas follow by differentiating the full gamma products with
\(\partial_h\log t|_0=-1/2\), after their nome and vector factors have been paired as in (13). In particular, the gamma pole is regularized before its derivative is taken.

The complete first jet is therefore

$$
\boxed{
H_1=H_0\left[
2g_A+ng_c
+\sum_{i<j}g_K(y_i/y_j)
+g_U(v_1/v_2)
+\sum_{a=1}^2\sum_{j=1}^n g_S(v_a/y_j)
\right].
}
\tag{22}
$$

Equation (22) includes the derivative of every original physical factor in the two-row block. It contains no filter derivative and no change to the Fourier trace.

## Three-box row

The complete physical horizontal-row activity is

$$
\mathfrak A_3(t,u)=
\varkappa
\frac{\Gamma(t)\Gamma(t^2)\Gamma(t^3)
\Gamma(u)\Gamma(u/t)\Gamma(u/t^2)}
{\Gamma(t^{-1})\Gamma(t^{-2})
\Gamma(ut)\Gamma(ut^2)\Gamma(ut^3)}.
\tag{23}
$$

Let

$$
W_3=\lim_{h\to0}h\mathfrak A_3(t,u).
\tag{24}
$$

The gamma functional equation gives the explicit coefficient

$$
\boxed{
W_3=
\mathfrak c\,V_2\,
\frac{\theta(u;q)\theta(ut_0/p;q)}
{(q;q)_\infty^2\,\theta(t_0/p;q)}.
}
\tag{25}
$$

For example, this follows by using \(t_0^{-1}=pt_0\), \(t_0^{-2}=p\), and
\(\varkappa\Gamma(p)=(q;q)_\infty^2\) in (23). The residue of \(\Gamma(t^2)\) supplies \(1/[\varkappa\theta(p^{-1};q)]\).

The full row–spectator telescope on the wall is

$$
\boxed{
S_3(z)=
\mathfrak K(z)\,
\frac{\theta(ut_0z/p;q)\theta(u/z;q)}
{\theta(t_0z/p;q)\theta(1/z;q)}.
}
\tag{26}
$$

At \(z=1\), the reciprocal theta zero in (26) cancels one of the two vector zeros of \(\mathfrak K(z)\). A simple zero remains. In the isolated patch this is an ordinary regular function, not a new diagonal Cauchy current.

For one row anchor \(v\) and \(N-3\) retained roots, define the actual physical pairing

$$
\boxed{
L_3=
\left\langle\Omega_r,\,
W_3\,\mathfrak c^{N-3}
\prod_{i<j}\mathfrak K(y_i/y_j)
\prod_{j=1}^{N-3}S_3(v/y_j)
\right\rangle.
}
\tag{27}
$$

The original alphabet is \(\{v,t_0v,p^{-1}v\}\sqcup Y\), with one original Fourier mark at \(v\). This shape contributes \(L_3/((N-3)!\,h)+o(h^{-1})\).

## Mixed horizontal and vertical pair

The vertical-pair activity is regular at this pure wall:

$$
A_V=
\varkappa
\frac{\Gamma(u)\Gamma(u^2)\Gamma(t_0)\Gamma(t_0/u)}
{\Gamma(u^{-1})\Gamma(t_0u)\Gamma(t_0u^2)}.
\tag{28}
$$

Its spectator interaction is

$$
S_V(z)=
\frac{\Gamma(u^2z)\Gamma(t_0z)\Gamma(u/z)\Gamma(t_0/(uz))}
{\Gamma(z)\Gamma(t_0u^2z)\Gamma(1/(uz))\Gamma(t_0u/z)}.
\tag{29}
$$

It has the usual simple zero at the central diagonal. The mixed cross product is particularly simple. Before the nome limit,

$$
\mathfrak R_{H,V}(z;t,u)=
\mathfrak S_2(z;t,u)\mathfrak S_2(z/u;t,u).
\tag{30}
$$

The apparent factors \(B_x(z)\) and \(B_x(z)^{-1}\) cancel in this product. Equivalently, its canceled full gamma form is

$$
\frac{\Gamma(uz)\Gamma(t/z)\Gamma(t^2z/u)\Gamma(u^2/(tz))}
{\Gamma(ut^2z)\Gamma(1/(tz))\Gamma(z/u)\Gamma(tu^2/z)}.
\tag{31}
$$

On the wall this becomes

$$
\boxed{
R_{H,V}(z)=
\frac{\theta(uz/p;q)\theta(u^2t_0/z;q)}
{\theta(z/(up);q)\theta(t_0/z;q)}.
}
\tag{32}
$$

It is regular at the anchor diagonal in the specified generic patch. Thus the mixed pair has no additional paired normal contact of the type (14).

For \(n=N-4\), define

$$
\boxed{
\begin{aligned}
L_{H,V}=
\biggl\langle\Omega_r,\,
&V_2A_V\,\mathfrak c^n
\prod_{i<j}\mathfrak K(y_i/y_j)
R_{H,V}(v/w)\\
&\times\prod_{j=1}^{n}S(v/y_j)S_V(w/y_j)
\biggr\rangle.
\end{aligned}
}
\tag{33}
$$

All four exceptional slots \(\{v,t_0v,w,uw\}\) remain, and \(v,w\) retain their two original Fourier marks. The horizontal row–core factors approach their wall values through bounded \(B_x\) factors. Because this block has only a simple activity pole, their first jets contribute to its finite part, not to its \(h^{-1}\) coefficient. The mixed block therefore contributes \(L_{H,V}/(n!\,h)+o(h^{-1})\).

## Why the remaining shape contributes no polar power

The \(L=(2,1)\) alphabet is \(\{v,tv,uv\}\). Its complete spectator product is

$$
S_L(z;t,u)=
\mathfrak K(z)\mathfrak K(tz)\mathfrak K(uz)
=\mathfrak S_2(z;t,u)\mathfrak K(uz).
\tag{34}
$$

The factor \(\mathfrak K(uz)\) contains \(\Gamma(1/z)\). It cancels the numerator zero of \(B_x(z)\), leaving the local form

$$
\boxed{
S_L(z;t,u)=\frac{U_L(z,h)}{1-xz},
}
\tag{35}
$$

with \(U_L\) regular in the isolated patch. Its internal activity is regular at \(h=0\).

For fixed \(N\), the absolute integral of each one-sided denominator along a compact original unit-root arc obeys

$$
\int\frac{d\theta}{|1-(1-h)e^{i\theta}|}
\le C\bigl(1+|\log h|\bigr).
\tag{36}
$$

The \(L\)-block has only one anchor and one such denominator per retained root. Extending the absolute integral to the containing product of original arcs therefore bounds it by

$$
C_N\bigl(1+|\log h|\bigr)^{N-3}.
\tag{37}
$$

The physical regular factors and the real Fourier multiplier are retained in \(C_N\); this estimate is used only to classify negative powers at fixed \(N\), not as a large-rank entropy estimate. It also covers an endpoint contact. In particular, multiplying (37) by \(h\) gives zero as \(h\downarrow0\).

The \(W\) and \(V,V\) blocks have neither an internal pure-\(t\) pole nor a new nome contact on the chosen original-root chart. They are regular there after their ordinary canceled products are used. Hence none of the three nonpolar types contributes to the two negative-power coefficients.

## Complete polar coefficient and face prescription

For \(N\ge4\), the complete paired-filter deficit-two period has the asymptotic principal part

$$
\boxed{
\mathcal I_{D=2}(h)
=\frac{\mathcal A_{-2}}{h^2}
+\frac{\mathcal A_{-1}}{h}
+o(h^{-1}),
}
\tag{38}
$$

where

$$
\boxed{
\mathcal A_{-2}=\frac{J_0}{2!(N-4)!},
\qquad
\mathcal A_{-1}=
\frac{J_1}{2!(N-4)!}
+\frac{L_{H,V}}{(N-4)!}
+\frac{L_3}{(N-3)!}.
}
\tag{39}
$$

The exact scalar differential is

$$
\frac{dt}{t}=-\frac{dh}{2(1-h)}.
\tag{40}
$$

Consequently the coefficient of its logarithmic polar term is

$$
\boxed{
\mathcal R_{D=2}
=-\frac12\bigl(\mathcal A_{-1}+\mathcal A_{-2}\bigr).
}
\tag{41}
$$

For \(N=3\), the formula reduces to
\(\mathcal A_{-2}=0\), \(\mathcal A_{-1}=L_3\), and
\(\mathcal R_{D=2}=-L_3/2\).

Every pairing in (39) uses the same original-root chart and trace. The delta in (11) identifies root positions while preserving both Fourier marks. A row–core contact exposes one more original root; the residual signed core has rank \(N-5\). The principal-value terms can be antisymmetrized on the actual permutation-invariant chart as in the two-row contact note, keeping its endpoint faces.

If the chosen representation has a moving clipped chain \(\Omega_r(h)\), the two-row coefficient \(J_1\) includes the literal additional face term

$$
\langle\partial_h\Omega_r(0),H_0\rangle.
\tag{42}
$$

The simple-pole blocks need only the zeroth-order chain. No face term is silently assigned to an analytic source derivative. Relative endpoint logarithms may survive in the nonpolar remainder of (38), so (41) is a logarithmic polar coefficient; it does not assert that the entire clipped period is meromorphic.

Equations (38)–(41) include every deficit-two Young type at this isolated first pure wall, with the full physical source. They complete the lower-principal-part list missing from the two-row calculation. The remaining task is to estimate this combined signed current, including its Cauchy and face terms, and then extend such control to larger deficits and successive nome layers.
