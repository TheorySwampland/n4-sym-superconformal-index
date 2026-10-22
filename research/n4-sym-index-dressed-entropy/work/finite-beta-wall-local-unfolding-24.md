# Local unfolding of the actual critical pencil surface

Date: 2026-10-22. Batch 24. Near the inversion fiber of an isolated soft pair, the two exact Darboux pencil families give two smooth critical surfaces meeting along the packet curve. The nonzero actual quartic makes their central potential analytically equivalent to \((xy)^2\). The critical scheme has generic multiplicity one on each surface and an intrinsic embedded module of length one along their intersection.

For the actual flavor displacement \(\varepsilon=\nu-\nu_*\), every off-packet critical point in a sufficiently small chart satisfies \(|xy|\asymp|\varepsilon|\). A fixed product collar \(|xy|=\delta\) has a quantitative gradient lower bound for \(|\varepsilon|\ll\delta\), independently of the angular locking coefficients. This is a transverse collar relative to the lateral boundary along the critical surfaces. It is not yet a proper group over their whole compact closure.

There is also a bounded analytic division of the actual holomorphic source into two axis functions and one mixed coefficient. At the crossing, the latter is just the order-two mixed jet. Away from it, the remainder includes a convergent all-order correction. The construction retains the tangent equation and does not replace the full physical source class by a scalar restriction. These deductions await independent review.

## Scope and actual retained model

Use [the finite-theta pencil theorem](finite-beta-wall-exact-theta-pencil.md) at a deep dangerous auxiliary crossing \(\nu_*\), with character order \(d>4\). Work near its ordinary inversion fiber. Assume the opposite pair is the only additional kernel, so that the entire complementary block is invertible on the chosen neighborhood. This includes its regular zero-mode normal direction. The packet tangent \(q\) remains.

The exact partial elimination gives a holomorphic potential

$$
V(q,x,y,\varepsilon),\qquad \varepsilon=\nu-\nu_*,
\tag{1}
$$

and the actual equations are \(V_q=V_x=V_y=0\). The packet curve can be fixed as \(x=y=0\) for every \(\varepsilon\). Its critical value depends only on \(\varepsilon\), so subtracting that value makes \(V(q,0,0,\varepsilon)=0\). This does not change a target equation.

The cyclic action is one common action

$$
(q,x,y)\longmapsto(q,\zeta x,\zeta^{-1}y),\qquad \zeta^d=1.
\tag{2}
$$

No independent cyclic symmetry is imposed. The construction does not cover a chart with several retained pairs. All source changes below refer to the actual hard graph, hard determinant, target unit, and period class specified in [the physical source interface](finite-beta-pencil-physical-source-interface-23.md).

## Two smooth critical surfaces

Along a small ordinary segment of the packet curve, the selected kernel line and its exact theta interpolant can be chosen holomorphically. The plus pencil is therefore a holomorphic map of \((q,a)\), with tangent directions \(\partial_q,e_+\) at \(a=0\). Its rank is two. The minus pencil similarly has tangent directions \(\partial_q,e_-\). Their images are smooth surfaces \(S_+,S_-\) of actual critical points. Their tangent planes meet in the packet tangent, so their local intersection is exactly the packet curve \(C\).

In retained coordinates they are graphs

$$
S_+:y=h_+(q,x),\qquad
S_-:x=h_-(q,y),
\qquad h_\pm=O((x,y)^{d-1}).
\tag{3}
$$

The order follows from (2), since the first possible monomial mapping weight \(+1\) to weight \(-1\) is \(x^{d-1}\). The coordinate change

$$
X=x-h_-(q,y),\qquad Y=y-h_+(q,x)
\tag{4}
$$

is holomorphically invertible near \(C\), is cyclically equivariant, and sends the surfaces to \(Y=0\) and \(X=0\). Their critical value is the same as that on \(C\). Because the full gradient vanishes on each surface, the central potential is divisible by the square of each defining equation:

$$
V(q,X,Y,0)=X^2Y^2 A(q,X,Y).
\tag{5}
$$

At the inversion fiber, \(A(q_0,0,0)\) is the nonzero actual Schur quartic from [the wall quartic calculation](finite-beta-wall-soft-quartic.md). It is a complex nonzero number; positivity is not needed. Shrink the chart so that \(A\) is a unit. Taking a holomorphic fourth root and replacing \((X,Y)\) by \((XA^{1/4},YA^{1/4})\) gives the exact normal form

$$
\boxed{V(q,x,y,0)=(xy)^2.}
\tag{6}
$$

This change preserves both axes and the cyclic action. At the inversion fiber, the initial graphs and the root can be chosen compatibly with inversion, giving \((q,x,y)\mapsto(-q,y,x)\).

The factorization (5) uses the actual critical surfaces, rather than just their tangent lines. In fixed Fourier root coordinates the same curves can bend, and a higher pure-power term in that earlier coordinate system is compatible with (6).

## Central scheme and embedded module

Let \(\mathcal O=\mathbb C\{q,x,y\}\). The central gradient ideal is

$$
\boxed{I_0=(xy^2,x^2y)=xy(x,y).}
\tag{7}
$$

Its reduced ideal is \((xy)\), and one primary decomposition is

$$
I_0=(x)\cap(y)\cap(x^2,y^2).
\tag{8}
$$

Localization at a generic point of either surface makes its normal equation a simple factor. Thus each reduced surface has generic multiplicity one. The intrinsic embedded part is described without choosing a primary decomposition:

$$
0\longrightarrow (xy)/I_0
\longrightarrow\mathcal O/I_0
\longrightarrow\mathcal O/(xy)\longrightarrow0,
$$
$$
\boxed{(xy)/I_0\simeq\mathcal O_C,\qquad [xy]\text{ is its generator}.}
\tag{9}
$$

Indeed \(I_0:(xy)=(x,y)\). Its normal length is one and its normal degree is two. The length four of the particular primary quotient \(\mathcal O/(x^2,y^2)\) is not the intrinsic embedded multiplicity. Nor is (9) a zero-dimensional residue multiplicity: the support contains the two critical surfaces and the curve \(C\).

For any holomorphic numerator \(\Sigma\),

$$
\boxed{
\Sigma\equiv
\Sigma(q,x,0)+\Sigma(q,0,y)-\Sigma(q,0,0)
+xy\,\Sigma_{xy}(q,0,0)\pmod{I_0}.
}
\tag{10}
$$

Every mixed monomial other than \(xy\) lies in (7). Equivalently, double Hadamard division gives \(\Sigma-\Sigma|_{y=0}-\Sigma|_{x=0}+\Sigma|_C=xyh\), and \(h-h|_C\in(x,y)\). Thus the mixed normal jet has order two. The full functions along the two surfaces remain; (10) does not reduce a positive-dimensional trace to finitely many point values.

The same fixed-order structure appears in the central Koszul homology. The two-target complex for \((2xy^2,2x^2y)\) has first homology generated by

$$
x e_x-y e_y,
\qquad H_1\simeq\mathcal O/(xy),\qquad H_2=0.
\tag{11}
$$

Tensoring with the zero \(q\)-target gives

$$
\begin{aligned}
H_0&=\mathcal O/I_0,\\
H_1&=\mathcal O/(xy)\oplus\mathcal O/I_0,\\
H_2&=\mathcal O/(xy),\qquad H_3=0.
\end{aligned}
\tag{12}
$$

The second summand in \(H_1\) comes from the zero tangent target. Thus even the excess central complex has axis functions and fixed normal generators, of degree at most two. Its complete physical representative still includes the transported period and cutoff data.

## Actual flavor unfolding

Keep the coordinate change giving (6) fixed while varying \(\varepsilon\). Holomorphic division by the parameter gives exactly

$$
\boxed{V(q,x,y,\varepsilon)=t^2+\varepsilon W(q,x,y,\varepsilon),
\qquad t=xy.}
\tag{13}
$$

The packet curve is critical for all parameters, so \(W\in(x,y)^2\). Cyclic invariance yields the exact decomposition

$$
\boxed{
W=tM(q,x,y,\varepsilon)
+x^d b(q,x^d,\varepsilon)
+y^d c(q,y^d,\varepsilon),
}
\tag{14}
$$

where \(M\) is invariant under (2). Set \(m(q,\varepsilon)=M(q,0,0,\varepsilon)\). The actual mass crossing is simple, and the regular factors of the selected block are invertible. Consequently \(m(q_0,0)\ne0\), and \(m\) is a unit on a smaller chart. In the initial soft normalization,

$$
m(q,0)=\frac{\partial_\nu\mu(q,\nu_*)}{\sqrt{\beta(q,\nu_*)}},
\tag{15}
$$

with the chosen holomorphic square root. The exact determinant factorization supplies the simple mass, and the quartic theorem supplies the nonzero denominator. No generic unfolding assumption has been inserted.

The tangent and angular equations are retained explicitly:

$$
\boxed{V_q=\varepsilon W_q,\qquad
(x\partial_x-y\partial_y)V
=\varepsilon(x\partial_x-y\partial_y)W.}
\tag{16}
$$

In the inversion-compatible frame, \(m(-q,\varepsilon)=m(q,\varepsilon)\), so \(m_q(0,\varepsilon)=0\). A second tangent derivative or a first nonzero angular coefficient is not determined merely by (13). They remain in the actual function \(W\).

For example, the balanced companion scaling \(\varepsilon=s^2\), \(x=sX\), \(y=sY\) has limiting equations

$$
Y(2XY+m(q,0))=0,\qquad
X(2XY+m(q,0))=0,\qquad
m_q(q,0)XY=0.
\tag{17}
$$

Thus an off-packet companion has \(XY=-m/2\) and requires tangent stationarity of \(m^2\) at leading order. Equation (17) is a consequence of the actual unfolding; it does not discard the higher angular equation or assert a nonzero second tangent derivative.

## Transverse product collar

There is a useful target estimate that does not divide by an angular coefficient. Shrink a polydisk \(|x|,|y|<r\) so that \(m\) is bounded above and away from zero. If \(0<|x|\le|y|\), (14) gives

$$
\frac{V_x}{y}
=2xy+\varepsilon\left[
M+xM_x+
d\frac{x^{d-1}}y\{b+x^d b_X\}\right]
=2xy+\varepsilon\{m+\mathcal E\}.
\tag{18}
$$

Here \(\mathcal E\) can be made uniformly smaller than half the lower bound for \(|m|\). The mixed term differs from \(m\) by \(O(r^2)\), and \(|x^{d-1}/y|\le|x|^{d-2}\). Cauchy bounds for the actual analytic \(W\) make this choice uniform in \(d>4\): a fixed smaller-radius ratio bounds \(d(r/R)^{d-2}\) by a constant. If \(|y|\le|x|\), use \(V_y/x\) instead.

For \(\varepsilon\ne0\), a point on either punctured axis is not critical, since the opposite derivative is \(\varepsilon\) times its nonzero coordinate and a unit. Every off-packet critical point therefore has \(xy\ne0\), and (18) proves

$$
\boxed{c|\varepsilon|\le|xy|\le C|\varepsilon|.}
\tag{19}
$$

This includes all three-target critical points: imposing the tangent equation can only reduce this support.

Fix \(0<\delta<r^2\). On the product collar \(|xy|=\delta\), choose the derivative in (18) corresponding to the larger denominator coordinate. For \(|\varepsilon|\le c_1\delta\), its bracket has modulus at least \(\delta\), while the denominator coordinate has modulus at least \(\sqrt\delta\). Hence

$$
\boxed{\max(|V_x|,|V_y|)\ge c_2\delta^{3/2}
\quad\text{on }|xy|=\delta.}
\tag{20}
$$

There is no retained small eigenvalue or angular locking coefficient in the denominator of this estimate.

Equations (19), (20) give a transverse isolating collar relative to the lateral faces \(|x|=r\), \(|y|=r\), and the boundary of the chosen \(q\)-chart. At \(\varepsilon=0\), the actual critical surfaces reach those faces; they cannot be removed from the complete support. Thus a cutoff in \(|xy|\) has a controlled zero-free normal annulus, while its lateral continuation must be glued along the actual ruled family. A finite atlas of this form on an isolated compact part where the unit hypothesis holds would give a proper transverse tube relative to its remaining boundary. The present local theorem does not establish those hypotheses over the entire projective pencil closure.

## Bounded source division for the nearby parameter

The order-two central reduction has a convergent deformation. This is an analytic statement about the actual source, not a truncation of its Taylor series.

Use the weighted absolute Taylor norm in \(x,y\) on radius \(\rho\), with coefficients holomorphic and uniformly bounded in a smaller \((q,\varepsilon)\)-polydisk. Analyticity on a larger polydisk makes this norm finite. Let \(R_0\) retain exactly the two axes and the monomial \(xy\), as in (10). Define bounded monomial divisions \(D_1,D_2\) by assigning a mixed monomial \(x^ay^b\) with \(b\ge2\) to \(2xy^2D_1\), and a monomial with \(b=1,a\ge2\) to \(2x^2yD_2\). Then

$$
h=R_0h+2xy^2D_1h+2x^2yD_2h,
\qquad \|D_1h\|+\|D_2h\|\le\frac{\|h\|}{2\rho^3}.
\tag{21}
$$

Since \(W\in(x,y)^2\), write

$$
\|W_x\|+\|W_y\|\le M_2\rho,
\qquad P_Wh=W_xD_1h+W_yD_2h.
\tag{22}
$$

Thus \(\|P_W\|\le CM_2\rho^{-2}\). Whenever

$$
|\varepsilon|CM_2\rho^{-2}<1/2,
\tag{23}
$$

the Neumann inverse \((1+\varepsilon P_W)^{-1}\) is bounded by two. Substituting \(2xy^2=V_x-\varepsilon W_x\) and \(2x^2y=V_y-\varepsilon W_y\) in (21) gives the exact division

$$
\boxed{
h=R_0(1+\varepsilon P_W)^{-1}h
+V_xD_1(1+\varepsilon P_W)^{-1}h
+V_yD_2(1+\varepsilon P_W)^{-1}h.
}
\tag{24}
$$

Therefore the actual numerator is equivalent modulo the actual gradient ideal to a bounded analytic remainder of the form

$$
F_+(q,x,\varepsilon)+F_-(q,y,\varepsilon)
+xy F_C(q,\varepsilon).
\tag{25}
$$

At \(\varepsilon=0\), this is exactly (10). For nonzero parameter, the functions in (25) include the convergent higher-jet feedback in (24); they are not obtained by simply restricting the undeformed source to the two axes. The tangent target \(\varepsilon W_q\) supplies further relations and remains in the residue problem.

Apply (24) to the complete holomorphic source coefficient after all actual hard and coordinate factors have been included. The two discarded terms have explicit Koszul primitives. Using an inner cutoff transports those primitives to the zero-free annulus, with the original period and target-unit corrections retained as in the source interface. Thus this division is compatible with that complete-class construction. It does not by itself evaluate the resulting relative pairing or remove its lateral boundary.

## Size of the local construction

No unquantified inverse of an angular coefficient enters the normal form or (20)--(24). Quantitative control uses the actual analytic retained chart, its hard inverse bound, the simple mass derivative, and the nonzero quartic.

For clarity, suppose an initial retained chart has analytic radius \(R\), analytic norm at most \(M\), and quartic lower bound \(b=|\beta(q_0)|\). After straightening the two analytic pencil graphs, division in (5) bounds \(A\) and its first derivative by fixed powers of \(R^{-1}\) times \(M\). Shrinking to a radius of size at least

$$
c\min\{R,bR^5/M\}
\tag{26}
$$

keeps \(A\) within half its central nonzero value, after harmless fixed changes of the norm constants. Root extraction and its fixed-order derivatives then cost fixed powers of \(b^{-1},M,R^{-1}\). The kernel and pencil graph conditioning must be included in the initial chart norm; invertibility of the complementary block without a bound would not supply this input.

In particular, if those actual chart bounds have logarithm \(O(H+\log^2(k+1))\), and the quartic and mass derivative have the polynomial lower bounds supplied by the wall calculation, all smaller radii, the product collar, and the parameter range (23) have the same exponential scale with a changed constant. The inverse normal collar cost and each fixed-order source primitive then have logarithm \(O(H+\log^2(k+1))\). There is no factor proportional to \(d\) from normal jet extraction.

This parameter range must be checked for the physical displacement \(\nu_{\rm phys}-\nu_*\); it is not asserted merely because both parameters lie in the broad transition region. Outside it, this particular local unfolding chart is not a substitute for a separate normal inverse estimate.

## Remaining proper group

The local actual target and its multiplicity are now explicit: two critical surfaces with the embedded module (9), the exact unfolding (13), a transverse product collar, and the bounded source division (24). The unresolved step is to extend this relative construction over a complete compact nearby group, through the rest of the ruled pencil surface and its physical boundary charts. The local quartic unit near the inversion fiber does not prove such a unit everywhere on the compact family.

The angular and tangent parts of \(W\) determine the nearby critical support inside the band (19). They can be retained as equations on that group without using an inverse angular coefficient in the local transverse collar. A proper global source pairing, including every component meeting the boundary of this atlas and the actual parameter unfolding, is still required.
