# Normal functional and complete companion residue

Date: 2026-10-23. Batch 26. The actual local normal form admits an exact dual formulation: a functional annihilating the actual target boundaries is determined by its action on the two axis functions and one mixed coefficient. The bounded division from batch 24 deforms this statement with operator norm at most two. Thus the normal functional can be separated from the source reduction without selecting a scalar representative globally.

A polynomial unfolding with the same local critical-surface geometry and symmetry makes the remaining norm issue explicit. The sum over its complete companion orbit admits a one-variable contour formula. That formula is uniformly controlled in the angular amplitude for a precise source sector. For a cyclic and inversion invariant source outside that sector, an inverse angular amplitude survives the full orbit sum. The model does not determine the unknown coefficients of the physical unfolding or its actual transformed numerator. It isolates a quantitative condition that those data must satisfy, or that a larger proper physical group must replace. These new deductions await independent review.

## Actual central dual

Work in the retained chart of [the actual local unfolding](finite-beta-wall-local-unfolding-24.md), after the hard equation, target unit, canonical coordinate factor, and local period homotopy have been included. At the auxiliary crossing,

$$
V_0(q,x,y)=(xy)^2,
\qquad I_0=(V_{0,q},V_{0,x},V_{0,y})=(xy^2,x^2y).
\tag{1}
$$

Put \(t=xy\). Every holomorphic scalar coefficient has the unique remainder

$$
R_0h=h(q,x,0)+h(q,0,y)-h(q,0,0)
+t\,h_{xy}(q,0,0),
\qquad h-R_0h\in I_0.
\tag{2}
$$

The remainder space is the direct sum of the full \(x\)-axis germ, the \(y\)-axis germ with zero constant term, and \(t\) times a germ in \(q\). Consequently every linear functional \(\Lambda_0\) annihilating \(I_0\) has the exact form

$$
\begin{split}
\Lambda_0(h)={}&\lambda_+\bigl(h(q,x,0)\bigr)
+\lambda_-\bigl(h(q,0,y)-h(q,0,0)\bigr)\\
&+\lambda_C\bigl(h_{xy}(q,0,0)\bigr).
\end{split}
\tag{3}
$$

Conversely every such triple defines a functional annihilating the actual central boundaries. The last functional includes its multiplication by \(t\): explicitly, \(\lambda_C(g)=\Lambda_0(tg)\). No tangent residue, longitudinal contour, or support datum is selected by (3). Those are part of the three functionals, rather than consequences of the local ideal.

This algebra has a useful geometric interpretation. If \(D=S_+\cup S_-\) is the reduced union of the two critical surfaces, then

$$
I_D=(t),\qquad I_D^2\subset I_0\subset I_D,
\qquad (t)/I_0\simeq\mathcal O_C.
\tag{4}
$$

Thus the scalar normal algebra is a square-zero extension of the reduced union by one copy of the intersection curve. It factors through the first thickening of that union. The same statement does not hold for a single pencil or a single surface. For example, \(y^{r+1}\notin I_0\) for every \(r\), although it vanishes to order \(r+1\) along \(y=0\). Its class is visible on the opposite surface. Hence no finite ordinary thickening of one pencil captures the full central local quotient. A finite normal-order assertion must first retain the entire reduced support, or provide the actual operation that integrates out the omitted family.

Equation (4) concerns the scalar quotient. It does not identify ordinary restriction of the complete Koszul complex with its supported trace. The nonzero central higher Koszul homology recorded in the local-unfolding note remains present.

## Quantitative dual reduction at the nearby parameter

The actual unfolding has the form

$$
V_\varepsilon=t^2+\varepsilon W(q,x,y,\varepsilon),
\qquad W\in(x,y)^2.
\tag{5}
$$

Use the weighted absolute Taylor norm on the fixed smaller chart from the local-unfolding note. Let \(D_1,D_2\) be its bounded monomial divisions and set

$$
P_Wh=W_xD_1h+W_yD_2h,
\qquad R_\varepsilon=R_0(1+\varepsilon P_W)^{-1}.
\tag{6}
$$

Whenever \(\|\varepsilon P_W\|\le1/2\),

$$
\boxed{\|R_\varepsilon\|\le2,
\qquad h-R_\varepsilon h\in(V_{\varepsilon,x},V_{\varepsilon,y}).}
\tag{7}
$$

Here \(\|R_0\|\le1\), since it retains a subset of the Taylor monomials. The image \(E\) of \(R_0\) is the axis-plus-mixed remainder space in (2). Both monomial divisions vanish on \(E\); hence \(R_\varepsilon|_E=1\), and \(R_\varepsilon\) is an actual projection onto that same space. Its coefficients include all-order feedback from the actual unfolding.

Let

$$
I_\varepsilon=(V_{\varepsilon,q},V_{\varepsilon,x},V_{\varepsilon,y}).
$$

There is an exact quotient presentation

$$
\boxed{\mathcal A/I_\varepsilon
\simeq E/(E\cap I_\varepsilon),
\qquad E\cap I_\varepsilon=R_\varepsilon(I_\varepsilon),}
\tag{8}
$$

in the analytic algebra on which these bounded divisions operate. Indeed (7) gives surjectivity from \(E\). If \(i\in I_\varepsilon\), its remainder differs from \(i\) by an element of \(I_\varepsilon\), and so belongs to \(E\cap I_\varepsilon\); the reverse inclusion follows from the identity on \(E\).

In particular, every bounded actual residue functional \(\Lambda_\varepsilon\) annihilating the full ideal satisfies

$$
\boxed{\Lambda_\varepsilon(h)
=\lambda_\varepsilon(R_\varepsilon h),
\qquad \lambda_\varepsilon=\Lambda_\varepsilon|_E,}
\tag{9}
$$
$$
\|\lambda_\varepsilon\|\le\|\Lambda_\varepsilon\|
\le2\|\lambda_\varepsilon\|.
\tag{10}
$$

The allowed functionals on \(E\) must annihilate \(R_\varepsilon(I_\varepsilon)\). This includes the actual tangent equation and the residual angular relation; they cannot be omitted. Conversely every bounded functional on \(E\) with that property defines a bounded functional on the full quotient by (9).

This is a quantitative reduction of the functional problem, not a bound for the functional. It transfers a bounded source to bounded axis data and one mixed coefficient without a factor proportional to the character order. The missing quantity is exactly the norm of \(\lambda_\varepsilon\) on those retained data. In particular a local comparison \(s_r-s_{\rm loc}=\delta_\sigma h\), as in [the ambient source estimate](finite-beta-ambient-anchor-source-jet-25.md), is killed by an actual local residue functional. Establishing a bounded functional on the complete physical support remains necessary to use that cancellation globally.

## Conditional polynomial unfolding

The following family tests the dual norm while retaining the local geometry, the common cyclic action, the persistent packet curve, and an angular perturbation of order \(\varepsilon^2\):

$$
V=t^2+\varepsilon m(q)t
+\varepsilon^2(ax^d+by^d),
\qquad m(q)=m_0+\frac{\lambda q^2}{2},
\tag{11}
$$

where \(d>4\) and \(m_0\lambda ab\ne0\). This is a conditional polynomial model. No equality between its coefficients and the unknown physical coefficients is asserted. In particular the actual local-unfolding theorem supplies a nonzero mass \(m_0\), but it does not supply the nonzero tangent curvature \(\lambda\) assumed here. At \(a=b\), (11) is also invariant under \((q,x,y)\mapsto(-q,y,x)\).

For an off-packet critical point, \(t\ne0\), so the tangent equation forces \(q=0\). Define

$$
A(t)=2t+\varepsilon m_0,
\qquad t_0=-\frac{\varepsilon m_0}{2},
$$
$$
F(t)=A(t)^2-\varepsilon^4d^2ab\,t^{d-2}.
\tag{12}
$$

Multiplying the two normal equations by \(x,y\), respectively, gives

$$
ax^d=by^d=-\frac{tA(t)}{\varepsilon^2d}.
\tag{13}
$$

Thus \(F(t)=0\). For sufficiently small nonzero \(\varepsilon\), exactly two roots lie near \(t_0\). Each has \(d\) angular points, obtained from

$$
x^d=-\frac{tA(t)}{\varepsilon^2da},
\qquad y=t/x.
\tag{14}
$$

These are the complete \(2d\)-point companion orbit in this chart. They are generically simple. The packet curve \(x=y=0\) remains critical and is not part of this orbit.

At such a point the tangent Hessian factor is \(\varepsilon\lambda t\). Using (13), the determinant of the two normal Hessian entries is

$$
\begin{split}
\det\operatorname{Hess}_{x,y}V
&=\{2t-(d-1)A\}^2-(2t+A)^2\\
&=-dA\{4t-(d-2)A\}=-dtF'(t).
\end{split}
\tag{15}
$$

The cross derivatives with \(q\) vanish at \(q=0\). Therefore

$$
\boxed{\det\operatorname{Hess}V
=-\varepsilon\lambda d\,t^2F'(t).}
\tag{16}
$$

Use the matching coordinate and target order \((q,x,y)\). The ordinary simple-zero Grothendieck residue is the numerator divided by this Jacobian; this convention agrees with [Perotti, *Multidimensional residues and ideal membership*](https://perotti.maths.unitn.it/res.pdf). Summing all \(d\) angular points at each root gives the exact companion functional

$$
\boxed{
T_\varepsilon(h)
=-\frac1{\varepsilon\lambda}
\sum_{F(t)=0\ \mathrm{near}\ t_0}
\frac{P_dh(t)}{t^2F'(t)},}
\tag{17}
$$

where \(P_d\) is the angular average. A monomial \(x^ry^s\) contributes zero unless \(r-s\) is divisible by \(d\). This cancellation retains all cyclic points and both radial roots.

## Contour and divided odd source

A uniform contour formula must compare the two angular sheets while retaining the source on both. Choose holomorphic branches of the required roots of \(t\) on

$$
|t-t_0|\le|t_0|/2,
$$

and choose \(c^2=ab\). Put

$$
B(t)=\varepsilon^2dc\,t^{d/2-1}.
\tag{18}
$$

The two sheets are parameterized by

$$
x^d=s\sqrt{b/a}\,t^{d/2},\qquad y=t/x,
\qquad s\in\{+1,-1\}.
\tag{19}
$$

At a critical point on sheet \(s\), its equation is \(A+sB=0\). Let \(H_s(t)\) be the angular average of the actual numerator \(h(0,x,y)\) along (19). Assume both sheet circles remain in the source's holomorphic domain. Define

$$
E(t)=\frac{H_+(t)+H_-(t)}2,
\qquad
J(t)=\frac{H_+(t)-H_-(t)}{2B(t)}.
\tag{20}
$$

Since \(A=-sB\) on sheet \(s\), the holomorphic function \(E-AJ\) interpolates the correct source value at both radial roots. Hence

$$
\boxed{
T_\varepsilon(h)
=-\frac1{\varepsilon\lambda}\frac1{2\pi i}
\oint_{|t-t_0|=|t_0|/2}
\frac{E(t)-A(t)J(t)}{t^2F(t)}\,dt.}
\tag{21}
$$

Suppose \(|B|^2\le|A|^2/2\) on this circle. Rouché then gives exactly the two radial zeros inside, counting multiplicity, and \(|F|\ge|A|^2/2\). On the circle, \(|A|=|t_0|\) and \(|t|\ge|t_0|/2\). Direct estimation gives

$$
\boxed{
|T_\varepsilon(h)|
\le
\frac{32\|E\|_\infty}{|\lambda||m_0|^3|\varepsilon|^4}
+\frac{16\|J\|_\infty}{|\lambda||m_0|^2|\varepsilon|^3}.}
\tag{22}
$$

There is no inverse angular amplitude in (22) if the divided odd source \(J\) is uniformly bounded. Equality \(H_+=H_-\) is one sufficient condition. A source depending only on \(t\) satisfies it. A more general source can satisfy it through quantitative divisibility of \(H_+-H_-\) by the actual angular splitting \(B\). The latter is a statement about the numerator and the equations together; a bound for the numerator alone does not imply it.

The separate point residues can be much larger than (22). Equation (21) retains the cancellation between both radial roots and every cyclic point. It also shows the exact source datum that this cancellation leaves uncontrolled.

## Invariant numerator obstruction

For \(h=1\) and \(h=t\), the divided odd source vanishes. Expansion of (21) around the double root of \(A^2\) yields

$$
T_\varepsilon(1)
\sim-\frac4{\lambda m_0^3\varepsilon^4},
\qquad
T_\varepsilon(t)
\sim\frac1{\lambda m_0^2\varepsilon^3}
\tag{23}
$$

as \(\varepsilon\to0\) with the other coefficients fixed. The leading terms are simply the residues of \(t^{-2}/A^2\) and \(t^{-1}/A^2\).

For \(h=x^d\), (13) instead gives the exact formula

$$
T_\varepsilon(x^d)
=\frac1{\varepsilon^3\lambda da}\frac1{2\pi i}
\oint\frac{A(t)}{tF(t)}\,dt.
\tag{24}
$$

At \(ab=0\), the integral has limiting value \(1/(2t_0)=-1/(\varepsilon m_0)\). Expanding \(1/F\) geometrically on the fixed circle shows that every correction to this leading term contains a factor \(ab\). Thus the inverse-\(a\) pole is genuine:

$$
T_\varepsilon(x^d)
\sim-\frac1{\lambda da m_0\varepsilon^4}.
\tag{25}
$$

Equivalently, its divided odd source is \(J=t/(\varepsilon^2da)\). The cyclic average does not remove \(x^d\).

The obstruction persists after inversion symmetry is imposed. Take \(a=b=c\) and the numerator

$$
h=x^d+y^d.
$$

Both the potential and the numerator are cyclic and inversion invariant. At fixed sufficiently small nonzero \(\varepsilon\),

$$
\boxed{
T_\varepsilon(x^d+y^d)
=-\frac2{\lambda dc m_0\varepsilon^4}+O(c)
\qquad(c\to0).}
\tag{26}
$$

The numerator has a fixed bounded norm on a fixed source bidisk. All \(2d\) companion points remain at scale \(|x|,|y|\asymp\sqrt{|\varepsilon|}\), since the angular ratio is balanced. Therefore the pole in (26) is not caused by unbalanced coordinates or by omitting part of the finite companion orbit. As \(c\to0\), the limiting critical locus contains the whole hyperbola \(xy=t_0\); a finite local orbit does not furnish a uniformly proper neighborhood of that limiting support. Equation (26) is an explicit measurement of that geometric loss.

The source used in (26) is a test numerator, not an asserted component of the physical source. It proves that bounded ambient jets, the central order-two embedded term, and cyclic or inversion symmetry do not by themselves imply an angular-amplitude-independent companion trace bound. A proof for the physical numerator must identify additional divisibility in (20), supply a lower bound for the actual angular coefficient, or include a larger proper group with a controlled cancellation.

## Consequence for the physical trace problem

The actual central functional is explicitly dual to full axis data and the single mixed coefficient. Its nearby version is obtained by the bounded projection (6), and it annihilates actual local target boundaries exactly. The conditional polynomial computation then shows both a working cancellation mechanism and a sharp obstruction to applying it to an arbitrary bounded source.

The next local target is therefore concrete: compute or bound the divided odd source for the actual angular unfolding after all physical source and target factors have been included. The next global target remains a complete proper support containing the ruled family, its intersecting branch, and any continuation required at the contact boundary. Nothing here replaces that support by one pencil thickening, identifies the unknown physical tangent curvature, or supplies the full nearby physical trace.
