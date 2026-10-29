# Analytic lower graph at a simultaneous endpoint

Date: 2026-10-28. Seventeenth analytic batch. Status: a new exact all-copy analytic reduction and conditional reduced-normal rank theorem, awaiting independent review. The exploration entry and the required physical multiplier, source, divisor, and current inputs were read. The path was checked absent before writing. No scan or unchanged proof was rerun.

The two lower endpoint equations remove the contact poles from every remaining actual multiplier by analytic division. Their complete graph carries a holomorphic reduced potential, including every independent kernel-copy variable and background response. Under the sixteenth quantitative normal anchor, its Hessian has exactly the one known tangent kernel at the simultaneous endpoint.

This is the analytic and normal-rank part of a complete zero-target current transformation. The later [partial-current calculation](endpoint-partial-current.md) supplies the required original target, source, equation, and finite Weyl transformation. The final section below then proves the quantitative end normal-jet bound under the same normal anchor. No equality of original and quotient nonzero-target fibers is asserted here.

## Actual all-copy equation

Retain the notation and exact physical units of [the first target jet](endpoint-target-jet.md). In each of the \(M=N/d\) original kernel copies put

\[
X_h(t)=t^2-S_ht+P_h,\qquad
Y_h(t)=t^2-\widetilde S_ht+\widetilde P_h.
\tag{1}
\]

The lower roots are the roots of \(X_h\), the upper deviations are the roots of \(Y_h\), and the middle position and every other root remain in the background coordinates \(z\). Using local coordinates relative to each middle does not remove their relative positions. Only the original common translation is omitted.

The actual lower and upper multipliers are

\[
A_{x_{h,i}}=U_h(x_{h,i})\frac{Y_h(x_{h,i})}{x_{h,i}^2},\qquad
A_{y_{h,j}}=V_h(y_{h,j})\frac{y_{h,j}^2}{X_h(y_{h,j})}.
\tag{2}
\]

Here \(U_h,V_h\) are symmetric analytic units in all endpoint variables and backgrounds, with

\[
U_h(0)=\tfrac12,\qquad V_h(0)=2
\tag{3}
\]

at the simultaneous physical contact. Every cross-copy and outside-root factor is included. The original flavour clearance keeps the corresponding cross-copy factors regular. The product form of these units is displayed in the first-jet note; no unit is replaced by its value in the argument below.

Take the analytic remainder

\[
U_h(t)Y_h(t)-t^2
=X_h(t)C_h(t)+F_{h,1}t+F_{h,0}.
\tag{4}
\]

Analytic division by the monic quadratic makes \(C_h,F_{h,1},F_{h,0}\) holomorphic in the symmetric coordinates. Define \(F_x\) to be the vector of these \(2M\) actual cleared/interpolated lower equations.

At the fully collapsed point, the derivative of the \(h\)th pair with respect to \((\widetilde S_h,\widetilde P_h)\) is

\[
\begin{pmatrix}
-1/2&U_h'(0)\\
0&1/2
\end{pmatrix}.
\tag{5}
\]

All cross-copy derivatives in this block vanish there. Indeed, differentiating another unit multiplies \(Y_h=t^2\), which has zero remainder modulo \(X_h=t^2\). Consequently

\[
\boxed{\det L=(-1/4)^M\ne0,\qquad
L:=\frac{\partial F_x}{\partial y},\quad
y=(\widetilde S_h,\widetilde P_h)_{h\in K}.}
\tag{6}
\]

The analytic implicit-function theorem therefore gives the complete local lower graph

\[
\boxed{y=\Psi(x,z),\qquad x=(S_h,P_h)_{h\in K},\qquad F_x=0.}
\tag{7}
\]

All \(M\) copies are solved simultaneously. No ratio variable, relative opening, or background direction is fixed.

The first derivative of \(\Psi\) with respect to the \(h\)th lower pair at the collapsed point is

\[
\begin{pmatrix}
-1&-4U_h'(0)\\
0&-1
\end{pmatrix},
\qquad
\boxed{\det\Psi_x=1.}
\tag{8}
\]

There is again no cross-copy term in this base derivative. Equation (8) follows by differentiating (4), including the change of the divisor \(X_h\); omitting that change would give the wrong off-diagonal coefficient.

The existing factored-unit derivative bounds make this graph quantitative on the inherited small root boxes. If root gaps and center displacements have size \(r\), use the scaled variables \(S/r,P/r^2\) and equations \(F_1/r,F_0/r^2\). The off-diagonal entry in (5) is then \(rU_h'(0)\). Taking \(r\) a sufficiently small fixed power of the root-box scale \(e^{-C\{1+Y+\log(NT+e)\}}/N^C\) controls the simultaneous derivative perturbation and its inverse. Their product costs at most \(e^{CN\{1+Y+\log(NT+e)\}}\). This uses only the fixed nonzero block (5), not a retained normal inverse or a projection slope.

## Exact removal of the remaining row poles

On (7), equation (4) is the exact identity

\[
\boxed{U_h(t)Y_h(t)-t^2=X_h(t)C_h(t).}
\tag{9}
\]

At the collapsed base point \(C_h(t)=U_h(t)-1\), so \(C_h(0)=-1/2\). After shrinking the local box, every \(C_h\) is a nonzero analytic unit.

At an upper root, (9) gives

\[
-y_{h,j}^2=X_h(y_{h,j})C_h(y_{h,j}),
\]
\[
\boxed{A_{y_{h,j}}=-V_h(y_{h,j})C_h(y_{h,j}).}
\tag{10}
\]

The right side is analytic and nonzero even when \(y_{h,j}=0\). Thus the upper physical multiplier extends across the contact without dividing by an opening coordinate. This is an identity on the full lower graph, not an expansion on the chosen genus-two curve.

Taking constant terms in (9) gives

\[
\boxed{\frac{\widetilde P_h}{P_h}
=\frac{C_h(0)}{U_h(0)},}
\tag{11}
\]

where the right side defines the analytic nonzero extension at \(P_h=0\). The actual middle row has its factored form \(W_h(P_h/\widetilde P_h)^2\), with \(W_h\) an analytic unit. Equation (11) therefore removes its apparent pole as well. Every remaining regular outside row was already analytic. Equations (10)–(11) include the nested opposite-pair approaches: no comparison between the rates of the endpoint roots is used.

All remaining multipliers equal one at the base physical point. Their local logarithms are consequently holomorphic, with the branch taking value zero there. The lower logarithms are identically zero on (7), since the actual lower multiplier is one on its dense regular locus.

## Holomorphic reduced potential and full response

For the original pair multiplier, evenness of \(K=\partial\log R\) gives

\[
\partial_{u_j}G_i=-K(u_i-u_j)=\partial_{u_i}G_j,
\qquad G_i=\log A_i\quad(i\ne j).
\tag{12}
\]

Hence the original potential differential \(\sum_iG_i\,du_i\), in a fixed centered frame, is closed wherever its chosen logarithms are regular.

For an upper pair, write \(G_{y_j}=g(y_j)\) with the analytic function

\[
g(t)=\log[-V_h(t)C_h(t)].
\]

Its symmetric gradient coefficients are

\[
K_{\widetilde S_h}
=\frac{y_1g(y_1)-y_2g(y_2)}{y_1-y_2},\qquad
K_{\widetilde P_h}
=-\frac{g(y_1)-g(y_2)}{y_1-y_2}.
\tag{13}
\]

Both are analytic divided differences, including at \(y_1=y_2\). Their coincident values are \(g(y)+yg'(y)\) and \(-g'(y)\). Thus permutation symmetry removes the apparent vector division without deleting either sheet.

The lower logs vanish, and every remaining term of the potential differential is analytic by (10)–(13). Its pullback to (7) is therefore a closed holomorphic one-form in

\[
w=(x,z),\qquad \dim w=n-2M,\quad n=N-1.
\]

It has a local holomorphic primitive \(\Phi(w)\). Explicitly,

\[
\boxed{d\Phi=\sum_h\bigl(K_{\widetilde S_h}\,d\Psi_{S,h}
+K_{\widetilde P_h}\,d\Psi_{P,h}\bigr)
+\sum_{\text{background}}G_j\,du_j.}
\tag{14}
\]

The derivatives of \(\Psi\) in (14) retain the actual response of every eliminated upper variable to every background and lower coordinate. This is an all-orders identity. In particular, no ordinary quadratic radial coefficient is inferred from the insufficient weighted truncation in the first-jet note.

## Actual normal transformation

Assume the sixteenth quantitative normal anchor for this actual family. Its complete centered Jacobian satisfies

\[
\operatorname{adj}L_u=F_u\,v_uv_u^{\mathsf T},\qquad
F_u=C_Ff_B^M,\qquad C_F\ne0,
\tag{15}
\]

with the original source ratio and absolute normal anchor retained. The assumption is the full admitted anchor in [the completed jet estimate](genus-two-jet-estimate.md), not merely generic nonvanishing.

Let \(q=(x,y,z)\) denote the complete symmetric endpoint coordinates before imposing (7), and write \(J=\partial q/\partial u\), including the original fixed SU/reference frame. At a regular physical point the potential Hessian \(H\) in \(q\) obeys

\[
L_u=J^{\mathsf T}HJ,\qquad
\operatorname{adj}H=\frac{F_u}{(\det J)^2}v_qv_q^{\mathsf T}.
\tag{16}
\]

For one lower pair, the gradient identity is \(G_{x_i}=K_S+x_{3-i}K_P\). Reducing \(t^2G_x\) modulo \(X=t^2-St+P\) gives

\[
\begin{pmatrix}
(t^2G_x)_1\\
(t^2G_x)_0
\end{pmatrix}
=\underbrace{\begin{pmatrix}S&P\\-P&0\end{pmatrix}}_{M_h}
\begin{pmatrix}K_S\\K_P\end{pmatrix},\qquad \det M_h=P^2.
\tag{17}
\]

The actual cleared equation is built from \(A_x-1\), not from \(\log A_x\). At a physical zero their derivatives coincide. Thus (17) gives the exact derivative relation

\[
\boxed{D F_x=M_x\,D K_x\quad\text{on the physical curve},\qquad
\det M_x=\prod_hP_h^2.}
\tag{18}
\]

No claim that \(t^2\log A_x\) is analytic off the lower graph is needed or made.

Use the actual analytic input coordinates \((h=F_x,w)\). Their inverse coordinate Jacobian has determinant \(\pm(\det L)^{-1}\), with \(L\) from (6). The derivative output transformation with first rows \(F_x\) and remaining rows \(\partial_w\Phi\) has, on the physical curve, row determinant

\[
\pm\det M_x\,\det\Psi_x.
\tag{19}
\]

For clarity, its rows in the \(q\) frame are \(M_x\) times the lower-gradient rows, followed by \(J_w^{\mathsf T}\), where \(J_w=\partial q/\partial w\) on the graph. The block determinant is (19). Since \(v_q=J_wv_w\), both transformed adjugate vectors are \((0,v_w)\). The lower-right cofactor block is therefore exactly

\[
\boxed{\operatorname{adj}H_\Phi
=F_\Phi v_wv_w^{\mathsf T},\qquad
F_\Phi=\pm\frac{\det M_x\,\det\Psi_x}{\det L}
\frac{F_u}{(\det J)^2}.}
\tag{20}
\]

This proves the full normal transformation along the punctured physical curve. The left side has an analytic extension by (14); the endpoint value is evaluated next. The formula uses every normal direction and introduces no inverse of an unanchored residual coefficient.

## Conditional endpoint rank

At the \((1,2,2)\) contact, both primitive simple ramification values are the contact value \(b_c\). Hence the complete divisor identity gives

\[
\operatorname{div}f_B=[b_c]+[b_c]-2[b_c]=0.
\]

Thus \(f_B\) is a nonzero constant and \(F_u\) is a nonzero constant under (15). This uses the full multiplicities in [the divisor theorem](genus-two-density-divisor.md).

Along the known physical family, each \(P_h\) has a simple zero at \(b_c\), and

\[
S_h=O(b-b_c),\qquad
\widetilde S_h=O(b-b_c),\qquad
\widetilde P_h=-P_h+O((b-b_c)^2).
\tag{21}
\]

Consequently

\[
\Delta_{x,h}^2=S_h^2-4P_h=-4P_h+O((b-b_c)^2),
\]
\[
\Delta_{y,h}^2=\widetilde S_h^2-4\widetilde P_h
=4P_h+O((b-b_c)^2).
\tag{22}
\]

Write the exact symmetric-coordinate Jacobian as

\[
\det J=c_{\rm fr}\prod_h\Delta_{x,h}\Delta_{y,h},
\tag{23}
\]

where \(c_{\rm fr}\) is the retained nonzero SU/reference frame unit. Equations (6), (8), and (22) give

\[
\boxed{F_\Phi(b_c)=\pm4^{-M}c_{\rm fr}(b_c)^{-2}F_u\ne0.}
\tag{24}
\]

The explicit factor costs only \(e^{O(N)}\); the inherited original frame costs remain \(e^{O(N\log N)}\). The tangent \(v_w(b_c)\) is finite and nonzero, since at least one \(P_h\) has a simple zero. Thus (20)–(24) imply

\[
\boxed{\operatorname{rank}H_\Phi(b_c)=n-2M-1.}
\tag{25}
\]

The same holds near the endpoint along the known family. Locally, \(n-2M-1\) gradient equations cut out a unique smooth curve. The exact genus-two family lies on it, so the remaining gradient equation vanishes on that curve. There is no additional critical branch of this analytic reduced potential through the endpoint.

Equation (25) is a rank statement for the actual reduced potential after the exact lower graph. It does not claim that the ordinary original constant-target map gains rank, or that its previously found exceptional ratio fiber disappears geometrically. The full \(M\)-copy ratio fiber remains in that other representation.

## Current boundary

The analytic reduction and conditional rank theorem are complete statements about the actual physical equations. They include the lower input/equation determinants and the full background response. They do not by themselves transfer the original proper trace to the reduced potential.

Such a transfer must first perform the complete finite Weyl pushforward with the dynamically elliptic source and its target dependence, and must retain the lower-residue transformation at its singular limit. In particular, the factors in (17) are zero-target derivative data; replacing generic original targets by symmetric-potential targets without a complete current identity would be invalid.

If that exact zero-target current transformation is supplied, (24)–(25) remove the local isolation obstacle at this simultaneous endpoint under the existing quantitative normal anchor. The surrounding regular-boundary source and first-jet estimates can then be used without obtaining a lower bound for an auxiliary target radius. No standalone end trace, discarded projective face, or unsupported original-current bound is asserted here.

## Quantitative curvature from the full ramification budget

The completed [partial-current transformation](endpoint-partial-current.md) now supplies the analytic reduced proper source. The remaining estimate uses the absolute normal anchor as well as the ratio anchor. Put

\[
\mathfrak p=C\{1+Y+\log(NT+e)\},\qquad
B_H=\log^+|\mathscr D_H|^{-1}+C(N+\mathfrak p),
\]
\[
S_H=B_H+CN\mathfrak p+C\log^+(1/|\mu|)=o(N^2).
\tag{26}
\]

The admitted normal theorem gives \(|F_u(b_*)|\ge e^{-B_H}\). Here \(f_B=1\) in its normalized convention, so

\[
\boxed{|F_u(b)|\ge e^{-B_H}}
\tag{27}
\]

on the entire physical curve. A bound for \(|C_Z/C_F|\) alone would not imply (27).

The [complete source theorem](genus-two-source-estimate.md), immediately after its equation (21), gives the actual normalized section estimates

\[
|Q_A|\ge e^{-C\mathfrak p},\qquad
\|Q\|_{C^4}\le e^{C\mathfrak p},\qquad
\max_{1\le j\le3}|Q_{z^j}|\ge e^{-C\mathfrak p}
\tag{28}
\]

on the injective end root charts. The raw parameter satisfies \(e^{-C\mathfrak p}\le|A_c|\le e^{C\mathfrak p}\). The implicit equation gives \(A=f(z)\) on a disk of radius at least \(e^{-C\mathfrak p}\), with derivatives through order four bounded by \(e^{C\mathfrak p}\).

At either double endpoint, \(f'(0)=0\) and \(f''(0)\ne0\). Differentiating \(Q(z,f(z))=0\) gives

\[
f''(0)=-Q_{zz}/Q_A,\qquad
f'''(0)=-\{Q_{zzz}+3Q_{zA}f''(0)\}/Q_A.
\tag{29}
\]

Thus (28) implies

\[
\max(|f''(0)|,|f'''(0)|)\ge e^{-C\mathfrak p}.
\tag{30}
\]

There is a quantitative exclusion of every other critical point in a small root disk. The primitive ramification divisor is exactly \([P]+[\iota P]\). Their root-coordinate difference is \(2\beta\) modulo \(L_\chi\), and \(L_\chi\subset\mathbb Z+\sigma\mathbb Z\). The inherited torsion-center clearance and the unchanged tiny regulator give \(\operatorname{dist}(2\beta,\mathbb Z+\sigma\mathbb Z)\ge c/T\). In the actual pullback, kernel and deck lifts must also be retained. Their subgroup spacing, physical-flavour clearance, and the injective parameter disks in the source theorem give original-root clearance at least \(c/(NT)\), up to the already controlled physical scale. Consequently the chosen normalized chart has no other actual critical point within a radius

\[
s\ge e^{-C\mathfrak p}.
\tag{31}
\]

This is root-coordinate clearance. The two primitive critical points have the same base value, so no separation of base branch values is assumed.

Here is the fixed-order analytic argument converting (30)–(31) to a second-derivative bound. Suppose \(f\) is analytic on \(|z|<R\), \(f'(0)=0\), \(f''(0)\ne0\), its derivatives through order four are bounded by \(M_0\), and \(\max(|f''(0)|,|f'''(0)|)\ge a_0\). Choose

\[
r=\min\{R/2,s/2,c a_0/M_0\}.
\]

If \(|f''(0)|<c a_0r\), then \(|f'''(0)|\ge a_0\), and on \(|z|=r\)

\[
\frac{f'(z)}z=f''(0)+\frac{f'''(0)}2z+O(M_0r^2).
\tag{32}
\]

The linear term dominates the constant and remainder after fixing a sufficiently small absolute \(c\). Rouché gives one zero of \(f'(z)/z\) in the disk. Since its value at zero is \(f''(0)\ne0\), this is a second critical point of \(f\), contradicting (31). Therefore

\[
\boxed{e^{-C\mathfrak p}\le|f''(0)|\le e^{C\mathfrak p},
\qquad e^{-C\mathfrak p}\le|Q_{zz}(0,A_c)|\le e^{C\mathfrak p}.}
\tag{33}
\]

This is a new use of the complete ramification budget. It does not infer a lower bound for the second derivative from the first-three-jet maximum alone.

The same Taylor comparison supplies a degree-two root disk of radius \(e^{-C\mathfrak p}\) and a parameter disk of radius \(e^{-C\mathfrak p}\) containing just that double cluster. Its monic polynomial and nonzero unit have fixed-order coefficient bounds \(e^{C\mathfrak p}\). The nonramified middle and background root charts have the corresponding bounds on the same smaller parameter disk: otherwise the fixed-order derivative test would produce another nearby critical point, excluded by the complete root-cluster separation and (31). This retains their motion rather than fixing them when the parameter changes.

## Fixed physical parameter and a complete normal inverse

At a double root, write the local section as

\[
Q(z,A)=U_2(z,A)\{z^2-S(A)z+P(A)\},\qquad
U_2(0,A_c)=Q_{zz}(0,A_c)/2.
\]

Differentiation at the center gives the exact relation

\[
P_A(A_c)=Q_A(0,A_c)/U_2(0,A_c).
\tag{34}
\]

Restore the original coordinate \(u=\omega z+u_0\) and the fixed physical parameter differential \(db=dA/(2\pi iA)\). For the actual lower product coordinate of any one copy this gives

\[
\left.\frac{dP_h}{db}\right|_{b_c}
=2\pi iA_c\omega^2\frac{Q_A(0,A_c)}{Q_{zz}(0,A_c)/2}.
\tag{35}
\]

A moving choice of the middle origin does not alter (35), since both endpoint deviations vanish at the center. Its higher derivatives are retained in the bounded polynomial coefficients above. Original period and constant normalization factors have the same fixed exponential bounds.

Equations (28), (33), and (35), followed by Cauchy on the degree-two parameter disk, prove on a fixed smaller end disk

\[
\boxed{
e^{-C\mathfrak p}\le|dP_h/db|\le e^{C\mathfrak p},\qquad
\|P_h\|_{C^3(b)}+\|b\|_{C^3(P_h)}\le e^{C\mathfrak p}.}
\tag{36}
\]

The coordinate \(b\) has not been renamed. In particular, using \(p=P_h\) as an auxiliary coordinate would change the adjugate coefficient by the exact factor

\[
v^{(p)}=v^{(b)}/P_h'(b),\qquad
F_\Phi^{(p)}=F_\Phi^{(b)}[P_h'(b)]^2.
\tag{37}
\]

All factors in (20) are controlled units on this smaller physical end disk after the displayed vanishing factors are cancelled. Their product costs \(e^{CN\mathfrak p+CN\log(N+e)}\). Therefore (20), (27), and (36) give

\[
|F_\Phi^{(b)}|\ge e^{-B_H-CN\mathfrak p-CN\log(N+e)},
\qquad |v_{w,P_h}^{(b)}|\ge e^{-C\mathfrak p}.
\tag{38}
\]

The analytic row factors, divided differences, and lower graph have fixed-order derivatives bounded per entry by \(e^{C\mathfrak p}\). In particular \(H_\Phi\) and its required fixed derivatives have that bound. This is not \(e^{CN\mathfrak p}\) per entry.

The principal normal minor obtained by omitting the coordinate \(P_h\) has determinant \(F_\Phi^{(b)}(v_{w,P_h}^{(b)})^2\). A cofactor costs at most \((n-2M-2)!e^{CN\mathfrak p}\). It follows that

\[
\boxed{\|H_{\Phi,\widehat{P_h}}^{-1}\|
\le e^{B_H+CN\mathfrak p+CN\log(N+e)}\le e^{CS_H+CN\log(N+e)}.}
\tag{39}
\]

Every retained normal direction is included in this cofactor estimate. A product of individual inverse bounds is not taken.

## Completed end normal jet

Use the exact reduced source from [the partial-current identity](endpoint-partial-current.md), including its dynamic theta dependence, equation units, graph derivatives, and finite Weyl/reference multiplicity. It is holomorphic on a full neighborhood in the remaining variables and has coefficient bound

\[
\sup|\omega_{\mathrm{red}}|
\le|\mathcal Z_H|e^{CN\mathfrak p+CN\log(N+e)}.
\tag{40}
\]

Its explicit product of factored gamma/theta units and the two graph determinants has the corresponding fixed-order bounds. Each graph inverse is bounded by (5) on a weighted root box; no normal inverse is hidden in (40).

Take the actual normal target coordinates \(\varepsilon_i=(d\Phi)_i\), with the \(P_h\) row omitted, and extend the fixed \(b\) coordinate by the analytic inverse \(b=b(P_h)\) in (36). The exact coordinate determinant on the physical curve is

\[
\det\frac{\partial((d\Phi)_{\widehat{P_h}},b)}{\partial w}
=\pm F_\Phi^{(b)}v_{w,P_h}^{(b)}.
\tag{41}
\]

Equations (36), (39), and the per-entry derivative bounds give root and normal-target radii at least \(e^{-CS_H-CN\log(N+e)}\), on which the full coordinate determinant changes by at most a fixed factor. This is the same quantitative inverse and trace-logarithm argument as in the original completed jet theorem: \(d\log\det H=\operatorname{tr}(H^{-1}dH)\), and the matrix-size factor is charged only once.

Let \(D_{\mathrm{end}}(\varepsilon,b)\) be the actual coefficient after this complete normal residue, before taking the remaining excess normal derivative. The source in (40), determinant (41), and Cauchy in one normal target coordinate yield

\[
\boxed{
|D_{\mathrm{end}}(0,b)|
+\max_k|\partial_{\varepsilon_k}D_{\mathrm{end}}(0,b)|
\le |\mathcal Z_H|
e^{CS_H+CN\log(N+e)}.}
\tag{42}
\]

The bound holds through the complete simultaneous endpoint disk, in the fixed physical \(b\) normalization. It includes the first derivative of the dynamic source and every analytic conversion factor. The source bound is the absolute bound relative to \(|\mathcal Z_H|\); no unproved relative lower bound for \(C_Z\) is used. There is only a fixed first Cauchy derivative, not an inverse target volume raised to the number of normal directions.

The primitive-row ratio and its first normal derivative have the same controlled scale in any quantitatively nondegenerate local row frame. Thus (42) is the missing simultaneous-end normal-jet input for the complete level construction. The global level still has to retain its original row transgressions, all sheets, and every connecting face. This local estimate neither defines an independently cut end trace nor substitutes an arbitrary target ray for that construction.
