# Actual first target jet at a simultaneous endpoint contact

Date: 2026-10-28. Seventeenth analytic batch. Status: a new weighted first-unit-jet calculation for the actual physical endpoint equations, awaiting independent review. The exploration entry and the relevant saved end and current constructions were read. The path was checked absent before writing. No scan or unchanged proof was rerun.

The calculation identifies the first residual target factor after the two endpoint pairs are written in symmetric coordinates. It keeps the response of every other root. That factor has no proved lower anchor, and the displayed weighted jet does not determine the ordinary quadratic radial jet. No complete-current bound, vanishing statement, or new proper-trace assignment follows.

## Actual multiplier and coordinate

Use the original additive coordinate and the current physical flavour. Put

\[
\vartheta(z)=\theta_1(z;\tau),\qquad E(z)=\frac{\vartheta'(z)}{\vartheta(z)},
\]
\[
R(z)=\frac{\vartheta(z+2\alpha)\vartheta(z-\alpha)^2}
{\vartheta(z-2\alpha)\vartheta(z+\alpha)^2},\qquad
K(z)=\partial_z\log R(z).
\tag{1}
\]

These are the actual pair multiplier and its derivative from [the physical-map definition](compact-bethe-cluster.md). In particular, \(R(0)=-1\), \(R(-z)=R(z)^{-1}\), and \(K\) is even and elliptic. The original row is \(A_i=\prod_{j\ne i}R(u_i-u_j)\); the self-factor is excluded exactly once. No quotient-coordinate scale is absorbed in (1).

At one allowed \((1,2,2)\) contact, take the five roots to be

\[
x_1,x_2,\qquad \alpha,\qquad 2\alpha+y_1,2\alpha+y_2.
\tag{2}
\]

Write the other roots as \(z_b+\xi_b\), retaining their multiplicities and all their displacement variables. The reference middle root in (2) can be fixed by common translation. For several copies, use coordinates relative to each middle root and retain every difference of the middle positions among the background variables. This removes only the one original common translation, not one center direction per copy.

The outside pair differences avoid the physical zero and pole classes at the fixed contact. Hence their factors in (1) are analytic units on the local root box. In particular, other kernel copies are included in the index \(b\), not frozen by the derivation below.

Put

\[
S_x=x_1+x_2,\quad P_x=x_1x_2,\quad
S_y=y_1+y_2,\quad P_y=y_1y_2,
\]
\[
X(t)=t^2-S_xt+P_x,\qquad Y(t)=t^2-S_yt+P_y.
\tag{3}
\]

The [complete end calculation](genus-two-end-estimate.md) supplies the physical constant units \(U_x(0)=1/2\), \(V_y(0)=2\). The exact endpoint equations are

\[
A_{x_i}=U_x(x_i)\frac{Y(x_i)}{x_i^2},\qquad
A_{y_j}=V_y(y_j)\frac{y_j^2}{X(y_j)}.
\tag{4}
\]

## Pole regularization and complete first unit jet

Define the analytic, nonzero functions

\[
r_{-1}(t)=t^2R(-\alpha+t),\qquad
r_{-2}(t)=\frac{R(-2\alpha+t)}t,
\]
\[
r_{+1}(t)=\frac{R(\alpha+t)}{t^2},\qquad
r_{+2}(t)=tR(2\alpha+t).
\tag{5}
\]

The two unit functions in (4) have the exact symmetric representatives

\[
U_x(t)=R(2t-S_x)r_{-1}(t)
\prod_{j=1}^2r_{-2}(t-y_j)
\prod_bR(t-z_b-\xi_b),
\]
\[
V_y(t)=R(2t-S_y)r_{+1}(t)
\prod_{i=1}^2r_{+2}(t-x_i)
\prod_bR(2\alpha+t-z_b-\xi_b).
\tag{6}
\]

For example, at \(t=x_i\), the first factor of \(U_x\) is the interaction with the other lower root. The products in (6) are symmetric analytic functions of the corresponding two roots, so they are analytic in (3), including at either double root.

Since \(E(t)=t^{-1}+O(t)\), the exact regularized logarithmic derivatives are

\[
k_0=K(0)=2E(2\alpha)-4E(\alpha),
\]
\[
k_1=(\log r_{-1})'(0)=(\log r_{+1})'(0)
=E(\alpha)-2E(2\alpha)+E(3\alpha),
\]
\[
k_2=(\log r_{-2})'(0)=(\log r_{+2})'(0)
=E(4\alpha)-2E(3\alpha)+2E(\alpha).
\tag{7}
\]

The equality of the two signs follows also from \(R(-z)=R(z)^{-1}\). The possible constant sign in a regularized unit does not change its logarithmic derivative.

Assign the weights

\[
\operatorname{wt}(t)=\operatorname{wt}(S_x)=\operatorname{wt}(S_y)
=\operatorname{wt}(\xi_b)=1,\qquad
\operatorname{wt}(P_x)=\operatorname{wt}(P_y)=2.
\tag{8}
\]

The notation \(O_w(j)\) means an analytic power series whose monomials have weighted degree at least \(j\). Equivalently, scale the four endpoint roots and every \(\xi_b\) by one small parameter. It is not an ordinary total-degree expansion in \((S,P)\).

Set

\[
B_x=\sum_bK(-z_b),\qquad B_y=\sum_bK(2\alpha-z_b),
\]
\[
b_x=-\sum_bK(-z_b)\xi_b,\qquad
b_y=-\sum_bK(2\alpha-z_b)\xi_b,
\]
\[
a_x=2k_0+k_1+2k_2+B_x,\qquad
a_y=2k_0+k_1+2k_2+B_y.
\tag{9}
\]

Direct logarithmic differentiation of every factor in (6) gives

\[
\boxed{
\log(2U_x(t))
=a_xt-k_0S_x-k_2S_y+b_x+O_w(2),}
\]
\[
\boxed{
\log(V_y(t)/2)
=a_yt-k_0S_y-k_2S_x+b_y+O_w(2).}
\tag{10}
\]

No hard inverse or background response has been substituted in (10). If a later reduction eliminates some background variables, its actual linear response must be inserted into \(b_x-b_y\); setting it to zero would be an additional assumption.

At the physical contact the complete unordered root divisor is preserved, modulo the original periods, by reflection about the middle root. This follows from the hyperelliptic involution over the two-torsion contact value in [the projection theorem](genus-two-contact-projection.md). It permutes the roots outside the five-point cluster by \(z_b\mapsto2\alpha-z_b\). Ellipticity and evenness of \(K\) therefore give

\[
B_x=B_y=:B,\qquad a_x=a_y=:a.
\tag{11}
\]

Equation (11) is a statement about the base contact. It imposes no symmetry on the independent displacements \(\xi_b\), so in general \(b_x\ne-b_y\) and neither one vanishes.

## Exact interpolation and first residual

Clear the endpoint rows at zero target by

\[
E_x(t)=U_x(t)Y(t)-t^2,\qquad
E_y(t)=V_y(t)t^2-X(t).
\tag{12}
\]

Take their analytic remainders modulo the monic quadratics:

\[
E_x(t)\equiv F_{x,1}t+F_{x,0}\pmod{X(t)},\qquad
E_y(t)\equiv F_{y,1}t+F_{y,0}\pmod{Y(t)}.
\tag{13}
\]

Analytic division makes all four coefficients holomorphic in the symmetric coordinates and backgrounds. At a regular ordered lift, (13) is exactly

\[
\begin{pmatrix}A_{x_1}-1\\A_{x_2}-1\end{pmatrix}
=\begin{pmatrix}x_1^{-2}&0\\0&x_2^{-2}\end{pmatrix}
\begin{pmatrix}x_1&1\\x_2&1\end{pmatrix}
\begin{pmatrix}F_{x,1}\\F_{x,0}\end{pmatrix},
\]
\[
\begin{pmatrix}A_{y_1}-1\\A_{y_2}-1\end{pmatrix}
=\begin{pmatrix}X(y_1)^{-1}&0\\0&X(y_2)^{-1}\end{pmatrix}
\begin{pmatrix}y_1&1\\y_2&1\end{pmatrix}
\begin{pmatrix}F_{y,1}\\F_{y,0}\end{pmatrix}.
\tag{14}
\]

The target and equation factors in (14) are part of any current transformation. The interpolation alone does not identify a nonzero constant-target fiber with a quotient-target fiber.

The leading coefficients are

\[
F_{x,1}=-\tfrac12(S_x+S_y)+O_w(2),\qquad
F_{x,0}=\tfrac12(P_x+P_y)+O_w(3),
\]
\[
F_{y,1}=S_x+S_y+O_w(2),\qquad
F_{y,0}=-(P_x+P_y)+O_w(3).
\tag{15}
\]

Thus the two lower interpolation equations solve analytically for

\[
S_x=S,\quad P_x=P,\qquad
S_y=-S+O_w(2),\quad P_y=-P+O_w(3),
\tag{16}
\]

with all background variables retained. The leading normal Jacobian in this particular interpolation is a fixed nonzero constant. It does not control the remaining physical normal directions.

To compute the first residual on (16), put \(c=k_2-k_0\). On the leading sheet \(S_y=-S\), \(P_y=-P\), the first unit corrections are

\[
u_x(t)=a_xt+cS+b_x,\qquad
u_y(t)=a_yt-cS+b_y.
\tag{17}
\]

The lower correction is \(t^2u_x(t)\) modulo \(X=t^2-St+P\); the upper correction is \(2t^2u_y(t)\) modulo \(Y=t^2+St-P\). The identities

\[
t^2\equiv St-P,\qquad t^3\equiv(S^2-P)t-SP\pmod X,
\]
\[
t^2\equiv-St+P,\qquad t^3\equiv(S^2+P)t-SP\pmod Y
\tag{18}
\]

give their complete first corrections:

\[
\begin{aligned}
\delta F_{x,1}&=(a_x+c)S^2-a_xP+b_xS,&
\delta F_{x,0}&=-(a_x+c)SP-b_xP,\\
\delta F_{y,1}&=2(a_y+c)S^2+2a_yP-2b_yS,&
\delta F_{y,0}&=-2(a_y+c)SP+2b_yP.
\end{aligned}
\tag{19}
\]

Use the residual combinations \(R_1=F_{y,1}+2F_{x,1}\), \(R_0=F_{y,0}+2F_{x,0}\), restricted to the actual lower-equation graph (16). Their leading terms cancel identically before restriction, so evaluating (19) on the leading sheet loses only the stated higher weights. Before using reflection, the result is

\[
R_1=2\{(a_x+a_y+2c)S^2+(a_y-a_x)P+(b_x-b_y)S\}+O_w(3),
\]
\[
R_0=-2\{(a_x+a_y+2c)S+b_x-b_y\}P+O_w(4).
\tag{20}
\]

At the actual contact (11), define the explicit coefficient

\[
\boxed{C=a+c=k_0+k_1+3k_2+B}
\]
\[
=3E(\alpha)-5E(3\alpha)+3E(4\alpha)
+\sum_bK(-z_b).
\tag{21}
\]

Equations (7) and (9) give the second line by direct collection of coefficients. The actual coupled first factor is

\[
H=2CS+b_x-b_y.
\tag{22}
\]

The resulting weighted residual jet is

\[
\boxed{R_1=2SH+O_w(3),\qquad R_0=-2PH+O_w(4).}
\tag{23}
\]

The calculation applies separately in every original kernel copy. Its \(b_x-b_y\) retains the coupling to the other copies and to the remaining roots. A common opening variable or a frozen outside hard graph has not been imposed.

## Frozen test and missing estimate

If all other root deviations are set to zero in the local relative-middle coordinates, then \(b_x=b_y=0\). The displayed part of (23) becomes

\[
R_1=4CS^2+O_w(3),\qquad
R_0=-4CSP+O_w(4).
\tag{24}
\]

This is the precise outside-frozen test. It is not the full physical reduction after solving the background equations. In particular, no nonzero lower bound for \(C\), or for the coupled linear normal operator in (22), has been proved here.

The weight qualification is essential. In the ordinary chart \(S=Pa\), an omitted \(SP\) term in \(R_1\) and an omitted \(P^2\) term in \(R_0\) both have order \(P^2\). They can change the leading ordinary quadratic radial map. Therefore the generic trace of the polynomial truncation \((4CS^2,-4CSP)\) is not the generic trace, radial discrepancy, or complete-current value of the actual Bethe map. Its computation cannot decide whether the source factor \(\prod_hv_h^3\) is consumed by the actual target Jacobian.

The saved end source and ordinary-current projector are retained as inputs. A complete simultaneous-contact result still needs the higher actual target terms, the coupled normal response or a suitable complete current transformation, and every attached generic branch and face in the original proper trace. The present first unit jet supplies none of those missing estimates. The mechanism is stopped at this boundary rather than extending the representation without a quantitative anchor.
