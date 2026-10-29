# Exact simultaneous-contact adjugate

Date: 2026-10-28. Seventeenth analytic batch. Status: a conditional exact end-map reduction and all-copy adjugate identity, awaiting independent review. The assumed input is the sixteenth quantitative normal anchor; the original complete-current transformation remains a separate obligation. No scan or unchanged-proof review was used. The path was checked absent before writing.

The full regular part of the endpoint equations can be retained without expanding an arbitrary higher radial jet. An exact Weierstrass-division identity removes the apparent upper-end poles after the lower rows are solved. The resulting analytic map has corank one at the simultaneous \((1,2,2)\) end whenever the inherited normal scalar \(C_F\) is nonzero. Its geometric adjugate factor has modulus \(4^{-M}\) at the contact, independently of the slope of the primitive projection.

This proves a rank statement for a specifically transformed zero-target map. It does not equate its nonzero-target fibers with the original target fibers or, by itself, define a complete physical packet.

## Actual local row

Put \(M=N/d\). For each \(h\in K\), use a moving middle-root center \(c_h\) and endpoint roots
\[
c_h+x_{h,1},\quad c_h+x_{h,2},\qquad
c_h+2\alpha+y_{h,1},\quad c_h+2\alpha+y_{h,2}.
\]
The middle root is \(c_h+\alpha\). Keep every center and every other root in the background coordinate \(z\), with the original common translation removed. Changing to these relative coordinates is a fixed linear input/dual-equation change; its original determinant and SU normalization are retained throughout.

Suppress \(h\) momentarily and write
\[
X(t)=t^2-S_x t+P_x,\qquad Y(t)=t^2-S_y t+P_y.
\tag{1}
\]
The complete local multiplier factorization is
\[
A_{x_i}=U_x(x_i)\frac{Y(x_i)}{x_i^2},\qquad
A_{y_j}=V_y(y_j)\frac{y_j^2}{X(y_j)}.
\tag{2}
\]
All regular same-copy, cross-copy, and background interactions remain in the analytic units \(U_x,V_y\). Their values at the simultaneous physical contact are \(U_x(0)=1/2\) and \(V_y(0)=2\). Pair equivariance expresses these units as analytic functions of the evaluation point and the symmetric pair coordinates. No outside displacement is frozen.

Let
\[
A(t)=U_x(t)^{-1}.
\]
Divide the actual analytic function \(Y(t)-t^2A(t)\) by the monic polynomial \(X(t)\):
\[
Y(t)-t^2A(t)=X(t)B(t)+H_0+H_1t.
\tag{3}
\]
The quotient \(B\) and remainder \(H=(H_0,H_1)\) are analytic in every retained coordinate. On distinct roots, \(H\) is the interpolation of
\[
\frac{x_i^2}{U_x(x_i)}(A_{x_i}-1).
\tag{4}
\]
Thus (3) retains the exact full lower equations. At the collapsed contact,
\[
A(0)=2,\qquad B(0)=-1,
\]
\[
H_0=P_x+P_y+O(\|q\|^2),\qquad
H_1=-(S_x+S_y)+O(\|q\|^2)+O(P_x),
\tag{5}
\]
where the last \(O(P_x)\) allows the actual regular-unit derivative. Only the normal block matters here:
\[
\left.\frac{\partial(H_0,H_1)}{\partial(S_y,P_y)}\right|_0
=\begin{pmatrix}0&1\\-1&0\end{pmatrix}.
\tag{6}
\]
The same statement holds simultaneously for all \(M\) copies. Cross-copy derivatives of this block vanish at the collapsed point because they enter multiplied by an endpoint square. The implicit-function theorem therefore solves the complete lower rows for all \((S_{y,h},P_{y,h})\) as analytic functions of \((S_{x,h},P_{x,h},z)\).

## Upper holomorphy on the exact lower graph

On \(H=0\), equation (3) gives
\[
P_y=P_xB(0).
\tag{7}
\]
Hence \(P_y/P_x\) is an analytic unit, with value \(-1\) at the contact. Evaluating (3) at an upper root gives the exact identity
\[
X(y_j)=-\frac{y_j^2A(y_j)}{B(y_j)}.
\]
Consequently the actual upper multiplier is
\[
\boxed{A_{y_j}=-\frac{V_y(y_j)B(y_j)}{A(y_j)}.}
\tag{8}
\]
The right-hand side is analytic and nonzero even when \(y_j=0\), \(P_y=0\), or the pair coincides. Its contact value is one. This proves the needed cancellation with the full physical regular unit, rather than a truncated first-unit model.

Choose the local logarithm \(g_y(t)=\log[-V_y(t)B(t)/A(t)]\). Its pair-gradient interpolation is defined by
\[
g_y(y_j)=K_S+(S_y-y_j)K_P.
\tag{9}
\]
Analytic divided differences make \(K_S,K_P\) analytic across the discriminant. At distinct roots, these are exactly the symmetric-coordinate gradients of the original local potential, because
\[
\begin{pmatrix}g_{y_1}\\g_{y_2}\end{pmatrix}
=J_y^{\mathsf T}\begin{pmatrix}K_S\\K_P\end{pmatrix},
\qquad
J_y=\frac{\partial(S_y,P_y)}{\partial(y_1,y_2)}.
\tag{10}
\]
The middle multiplier contains the ratio \((P_x/P_y)^2\), which is also an analytic unit by (7). The center equation is its original sum with the endpoint rows; the remaining background equations are regular. Thus the full remaining map
\[
\mathscr F=(K_{S,h},K_{P,h},g_z)_{h\in K}
\tag{11}
\]
is analytic on the exact lower graph. It keeps every copy and every background response.

## Exact scalar discrepancy

Write the original centered logarithmic derivative as \(L_u\), with the inherited identity along the physical family
\[
\operatorname{adj}L_u=F_u\,v_uv_u^{\mathsf T},\qquad
v_u=du/db,\qquad F_u=C_F f_B^M.
\tag{12}
\]
Fixed input/dual-equation frame factors are understood in the same normalization on both sides. Let
\[
\Delta_x=x_2-x_1,\qquad\Delta_y=y_2-y_1.
\]
The pair-symmetric input determinant is \(\Delta_x\Delta_y\). On the physical zero set, the exact lower row transform in (4) has determinant
\[
\frac{P_x^2}{U_x(x_1)U_x(x_2)\Delta_x},
\]
whereas the upper gradient transform (10) has determinant \(-1/\Delta_y\) in the displayed \((S_y,P_y)\) order. Therefore the target/input scalar for all copies is
\[
\boxed{
\mathcal K_*=(-1)^M\prod_{h\in K}
\frac{P_{x,h}^2}
{U_{x,h}(x_{h,1})U_{x,h}(x_{h,2})\Delta_{x,h}^2\Delta_{y,h}^2}.}
\tag{13}
\]
Equation (13) includes both input and equation determinants. Logarithmic versus multiplier equations differ by their actual analytic units; their derivatives agree at the physical zero set.

Let \(A_H\) denote the full lower normal block in (6), continued along the family, and put
\[
y=(S_{x,h},P_{x,h},z)_{h\in K},\qquad
\widetilde y=(S_{y,h},P_{y,h},z)_{h\in K}.
\]
Block elimination and the adjugate transformation law give the exact punctured-family identity
\[
\boxed{
\operatorname{adj}D_y\mathscr F
=\frac{F_u\mathcal K_*}{\det A_H}\,
\frac{dy}{db}\left(\frac{d\widetilde y}{db}\right)^{\mathsf T}.}
\tag{14}
\]
For clarity, the upper target covector is finite because its transformation is exactly \(J_yv_y=d(S_y,P_y)/db\). Equivalently, starting from cleared upper rows, the singular covector
\[
w_y=\left(-\frac{d(S_y/P_y)}{db},\frac{d\log P_y}{db}\right)
\]
obeys
\[
w_y\begin{pmatrix}-P_y&0\\S_y&P_y\end{pmatrix}
=\left(\frac{dS_y}{db},\frac{dP_y}{db}\right).
\tag{15}
\]
This is the exact cancellation missed by counting only the source powers in a radial chart.

## Contact limit and conditional rank

At the physical \((1,2,2)\) end, each endpoint discriminant has a simple zero in a primitive base coordinate, and each product \(P_x,P_y\) has a simple zero. Their center sums vanish to first order in that coordinate. Hence
\[
\frac{\Delta_x^2}{P_x}\longrightarrow-4,\qquad
\frac{\Delta_y^2}{P_y}\longrightarrow-4,\qquad
\frac{P_y}{P_x}\longrightarrow-1.
\tag{16}
\]
Using \(U_x(x_1)U_x(x_2)\to1/4\), each unsigned rational factor in (13) tends to \(-1/4\). With the displayed row and coordinate order, this gives
\[
\boxed{\mathcal K_*(0)=4^{-M},\qquad |\det A_H(0)|=1.}
\tag{17}
\]
There is no inverse primitive-projection slope in (17).

Both ramification points coincide with the physical contact value. The divisor identity \(\operatorname{div}f_B=[r_1]+[r_2]-2[b_c]\) therefore makes \(f_B\) a nonzero constant in this case. Under the assumed quantitative normal anchor, \(C_F\ne0\), so \(F_u(0)\ne0\). Keep the inherited base parameter \(b\). For one copy \(h_0\), the right vector in (14) has \(P_{x,h_0}'(0)\ne0\), and (7) makes the corresponding left component \(P_{y,h_0}'(0)=-P_{x,h_0}'(0)\ne0\). Equation (14) extends holomorphically to the contact and has a nonzero entry there. If \(m=\dim y\),
\[
\boxed{\operatorname{rank}D\mathscr F(0)=m-1.}
\tag{18}
\]
The remaining determinant is zero because the known physical curve lies in the zero set. The implicit-function theorem then says that the current-supported zero set would be this unique local curve if the complete zero-target current projector permits the reduction (11). Other ordinary resolved ratio directions have not been deleted merely because their original positions coincide.

No quantitative lower bound for \(P_{x,h_0}'(0)\) has been proved. Replacing \(b\) by \(t=P_{x,h_0}\) would rescale the adjugate scalar to \(F_t=F_u(dt/db)^2\); it would not preserve the old \(C_F\) normalization. Thus (18) is a nonzero rank statement, not a new quantitative endpoint inverse estimate. The explicit slope cancellation in (17) concerns \(\mathcal K_*\) only.

## Relative density and current boundary

The physical zeroth source and the adjugate acquire the same factor \(\mathcal K_*/\det A_H\). Since \(\mathcal Z=C_Zf_B^M\), their ratio stays
\[
\boxed{\mathcal Z/F_u=C_Z/C_F.}
\tag{19}
\]
The geometric inverse cost visible in (17) is only \(4^M=e^{O(N)}\), and the full Weyl degree, reference frame, and original normalization remain. This does not bound the complete minor, which also contains the inherited tangent components. Equation (19) uses the unchanged inherited parameter and is a zeroth-density identity; it is not a bound for the completed first normal jet by itself.

The reduction used multipliers that vanish on the electric base divisor and then took the lower zero residue. Its validity for the original physical current requires the complete finite Weyl/reference pushforward, the original target deformation, and all electric faces. Dynamic-source target derivatives must be transformed with those frames. Holomorphy of the map (11) does not identify its generic target fibers with the original ones. The exact rank and scalar identities (14)–(19) are available to that projector argument; they do not replace it.

Conditional on that complete current transformation, this calculation removes the local simultaneous-end rank obstruction. A quantitative packet estimate can instead use a controlled whole level on the regular end-boundary and holomorphic continuation through the isolated transformed end, if those current operations are established. Without those additional current hypotheses this note proves only the analytic-map and adjugate statement recorded here, not a complete packet estimate.
