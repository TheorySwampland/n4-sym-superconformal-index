# Native Butler cross-piece current

Date: 2026-10-25. Batch 41. The recent Butler positivity theorem supplies two Schur-positive native pieces for every pair of corner predecessors. Their exact parameter shifts give positive diagonal cumulative differences between the three-row family \((a,b,1)\) and known two-row forms. Each piece nevertheless has a fixed nonzero transposition-character imbalance, so neither can have a separate three-generator cone. The useful object is a current connecting the pieces. The positive bridge and its compulsory cross-piece imbalance are proved below; a three-row cone does not follow yet.

## External positive decomposition

Let \(\lambda,\mu\vdash N\) be two distinct corner predecessors of a partition \(\nu\vdash N+1\). Order them so that

\[
n(\lambda')=A,\qquad n(\mu')=A+p,
\qquad
n(\lambda)=B+q,\qquad n(\mu)=B,
\tag{1}
\]

where \(p,q\) are positive integers. Moving the removed corner upward decreases its column coordinate and increases its row coordinate, so the two differences have these opposite signs.

The external result used here is [Guo, Kang and Xiong, *A solution to Butler's positivity conjecture*, arXiv:2608.11543, Theorems 1.3 and 2.3](https://arxiv.org/html/2608.11543v1). This August 2026 preprint proves Schur positivity of the intersection polynomial. Its equivariant bundle decomposition gives the stronger simultaneous form

\[
\widetilde H_\lambda=I+T_\lambda J,
\qquad
\widetilde H_\mu=I+T_\mu J,
\qquad
T_\rho=h^{n(\rho')}t^{n(\rho)}.
\tag{2}
\]

Here \(I\), \(T_\lambda J\), and \(T_\mu J\) are characters of actual graded representations and are Schur-positive polynomials. The character \(J\) itself may have Laurent degrees; no polynomial-positivity claim about \(J\) is needed. Equation (2) comes from the two fibers of the exact sequence in Theorem 2.3. Because the summands are positive characters, their grading support is contained in that of the corresponding full Macdonald polynomial.

## Exact native bridge

Use \(\mathsf H_\rho(h,u)=u^{n(\rho)}\widetilde H_\rho(h,u^{-1})\). Set

\[
M(h,u)=u^B I(h,u^{-1}),
\qquad
E(h,u)=h^A J(h,u^{-1}).
\tag{3}
\]

The common piece \(I\) has \(t\)-degree at most \(B\), since it occurs positively in \(\widetilde H_\mu\). Thus \(M\) is Schur-positive with nonnegative native exponents. Similarly

\[
E=u^{B+q}\bigl(T_\lambda J\bigr)(h,u^{-1})
\]

is the native reversal of a positive piece supported inside \(\widetilde H_\lambda\), so \(E\) is also a Schur-positive polynomial. Substituting (1)--(3) yields the exact bridge

\[
\boxed{
\mathsf H_\lambda=E+u^qM,
\qquad
\mathsf H_\mu=h^pE+M,
\qquad
E,M\in\bigoplus_\theta\mathbb Z_{\ge0}[h,u]s_\theta.
}
\tag{4}
\]

Equivalently,

\[
\boxed{
E=\frac{\mathsf H_\lambda-u^q\mathsf H_\mu}{1-h^pu^q},
\qquad
M=\frac{\mathsf H_\mu-h^p\mathsf H_\lambda}{1-h^pu^q}.
}
\tag{5}
\]

Their positivity follows from the external module decomposition and the native grading bounds, not from formal division of a signed numerator.

Applying \(\partial_{p_1}^{N-2}\) preserves Schur positivity by the ordinary branching rule. Write the resulting vectors as \(V_\lambda,V_\mu,V_E,V_M\). Then

\[
\boxed{V_\lambda=V_E+u^qV_M,
\qquad V_\mu=h^pV_E+V_M,}
\tag{6}
\]

with both entries of \(V_E,V_M\) nonnegative integral polynomials.

## Three-row specialization

For the genuine three-row target \(\rho=(a,b,1)\), with \(a\ge b+1\), use the common parent \((a,b+1,1)\). Its other relevant predecessor is the two-row shape \(\sigma=(a,b+1)\). Equation (1) has \(p=b,q=1\), so

\[
\boxed{
\mathsf H_{(a,b,1)}=E_1+uM_1,
\qquad
\mathsf H_{(a,b+1)}=h^bE_1+M_1,
}
\tag{7}
\]

where both pieces are Schur positive. In particular,

\[
E_1=\frac{\mathsf H_{(a,b,1)}-u\mathsf H_{(a,b+1)}}{1-h^bu},
\qquad
M_1=\frac{\mathsf H_{(a,b+1)}-h^b\mathsf H_{(a,b,1)}}{1-h^bu}.
\tag{8}
\]

For every \(a\ge b\), the common parent \((a+1,b,1)\) instead gives the uniform bridge

\[
\boxed{
\mathsf H_{(a,b,1)}=E_2+u^2M_2,
\qquad
\mathsf H_{(a+1,b)}=h^aE_2+M_2,
}
\tag{9}
\]

with \(p=a,q=2\). This includes the boundary \(a=b\). These formulas connect the target to the [complete two-row cone family](ward-native-all-two-row-positive-cone-40.md), although cone inheritance from the two-row member is not automatic.

## Diagonal cumulative constraint

For either entry \(X=A\) or \(X=B\), set \(X_{ij}=[h^iu^j]X\), with negative indices interpreted as zero. Equation (5) gives the exact finite sums

\[
\boxed{
\begin{aligned}
(E_X)_{ij}
&=\sum_{k\ge0}
\left((X_\lambda)_{i-kp,j-kq}
-(X_\mu)_{i-kp,j-(k+1)q}\right)\ge0,\\
(M_X)_{ij}
&=\sum_{k\ge0}
\left((X_\mu)_{i-kp,j-kq}
-(X_\lambda)_{i-(k+1)p,j-kq}\right)\ge0.
\end{aligned}}
\tag{10}
\]

Thus Butler positivity provides coefficientwise cumulative inequalities along every diagonal of slope \(q/p\), separately for the two degree-two entries. For (7), these are diagonals with step \((b,1)\); for (9), they have step \((a,2)\). The sums are polynomials because they equal the actual positive pieces; the eventual zero coefficients encode complete support cancellation.

These are substantive constraints on the three-row derivative vector relative to a known two-row vector. They are distinct from the unit-step cone-potential inequalities: a positive diagonal cumulative difference does not itself construct the simultaneous horizontal, vertical and diagonal matching required by the cone.

## Compulsory cross-piece imbalance

For a native degree-two vector \(V_f=(A_f,B_f)\), let \(D_f=B_f-A_f\). The [column-layer capacity identity](ward-native-column-layer-capacity-41.md) gives, for every partition \(\tau\vdash N\),

\[
D_\tau(1,u)=(1-u)K_\tau(u),
\qquad
K_\tau(1)=(N-2)!\,n(\tau).
\tag{11}
\]

This identity is available independently of cone existence. Set \(h=1\) in (6), subtract its two equations, and then take the entry difference. The result is

\[
(1-u^q)D_M(1,u)
=D_\mu(1,u)-D_\lambda(1,u).
\]

After canceling \(1-u\), equation (11) gives

\[
\boxed{
D_M(1,u)=\frac{K_\mu(u)-K_\lambda(u)}{[q]_u}.
}
\tag{12}
\]

Evaluating at \(u=1\), and using \(n(\lambda)-n(\mu)=q\), proves the universal imbalance

\[
\boxed{
(A_M-B_M)(1,1)=(N-2)!,
\qquad
(B_E-A_E)(1,1)=(N-2)!.
}
\tag{13}
\]

The second equality follows from \(V_\lambda(1,1)=V_E(1,1)+V_M(1,1)\) and the regular-representation equality \(A_\lambda(1,1)=B_\lambda(1,1)\).

Every three-generator cone has equal component totals at \((h,u)=(1,1)\). Consequently neither \(V_E\) nor \(V_M\) can itself have such a cone, for any predecessor pair of size \(N\ge2\). This is an obstruction to assigning a separate cone to each Butler piece. It does not disprove the cone of either full Macdonald vector. Any successful use of (7)--(9) must transfer exactly the opposite imbalances in (13) between the pieces.

## Shifted two-row rewrite

A useful exact rewrite of known two-row branches follows from combining the rational two-row derivative rule with the positive native recursion. For \(A>B\ge1\),

\[
\boxed{
(1-u h^{A-B})\mathsf H_{(A-1,B)}(h,hu)
=(1-u h^A)\mathsf H_{(A-1,B)}(h,u)
-u(1-h)[B]_h\mathsf H_{(A,B-1)}(h,u).
}
\tag{14}
\]

Indeed the rational derivative identity is

\[
\begin{aligned}
(1-u h^{A-B})\partial_{p_1}\mathsf H_{(A,B)}
={}&[A-B]_h(1-u h^A)\mathsf H_{(A-1,B)}\\
&+[B]_h(1-u^2h^{A-B})\mathsf H_{(A,B-1)}.
\end{aligned}
\]

Subtract the [native Garsia--Haglund rule](ward-native-two-row-ballot-reduction-39.md), multiplied by \(1-u h^{A-B}\). The remaining second-branch coefficient is
\(-u(1-h^{A-B})[B]_h\), and division by \([A-B]_h\) gives (14).

For the two upper branches of the \((a,b)\) Pieri product, set \(A=a+1,B=b+1\). With \(\alpha=(a+1,b)\), \(\beta=(a,b+1)\), and \(a>b\), equation (14) becomes

\[
(1-u h^{a-b})\mathsf H_\beta(h,hu)
=(1-u h^{a+1})\mathsf H_\beta(h,u)
-u(1-h)[b+1]_h\mathsf H_\alpha(h,u).
\tag{15}
\]

Thus a particular signed combination of the two-row branches is exactly a cross-dilated two-row current. This identity is useful when reorganizing the Pieri bridge; it does not authorize dropping the remaining signed terms.

For completeness, this gives an explicit uniform vector bridge to the three-row target. Let \(\eta=(a,b)\), \(n=a+b\), \(d=a-b>0\), and \(\gamma=(a,b,1)\). Its native Pieri identity is

\[
p_1\mathsf H_\eta
=e_\alpha\mathsf H_\alpha
+e_\beta\mathsf H_\beta
+e_\gamma\mathsf H_\gamma,
\tag{16}
\]

with

\[
\begin{aligned}
e_\alpha&=\frac{(1-u)(1-h^du^2)}{(1-h^au^2)(1-h^du)},\\
e_\beta&=\frac{(1-u)(1-h^d)}{(1-h^bu)(1-h^du)},\\
e_\gamma&=\frac{(1-h^au)(1-h^b)}{(1-h^au^2)(1-h^bu)}.
\end{aligned}
\tag{17}
\]

Set \(\delta=u(1-h)[b+1]_h=u(1-h^{b+1})\), and define

\[
L=\frac{e_\alpha(1-u h^d)}{\delta},
\qquad
Q=e_\beta+\frac{e_\alpha(1-u h^{a+1})}{\delta}.
\tag{18}
\]

The product rule gives the exact degree-two vector of \(p_1\mathsf H_\eta\) as
\((n-1)V_\eta+F_\eta(1,1)\), where the last \((1,1)\) is a vector, not a parameter specialization. Using (15) to eliminate \(V_\alpha\) therefore proves

\[
\boxed{
e_\gamma V_\gamma
=(n-1)V_\eta+F_\eta(1,1)
+L\,V_\beta(h,hu)-Q\,V_\beta(h,u).
}
\tag{19}
\]

Both two-row vectors on the right have positive cones, including the cross-dilated one by [the batch-41 shifted two-row construction](ward-native-two-row-cross-dilation-cone-41.md). Nevertheless the final branch in (19) is subtracted. Also, although \(L,Q\) are positive as real rational functions when \(0<h,u<1\), they are not asserted to be coefficientwise-positive formal polynomials: the displayed expressions contain \(u^{-1}\) and signed factors. Their singular terms cancel only in the complete identity. Thus (19) identifies the exact product reserve still required; it does not prove positivity by treating its summands separately.

## Limit of the simple three-row recursion

The two-row parameter shift does not extend unchanged to a first-row deletion from \((a,b,c)\). The native row-Schur coefficient is

\[
\mathsf H_{(a,b,c)}[1]=u^{b+2c}.
\]

The corresponding coefficient of its derivative is

\[
[s_{a+b+c-1}]\partial_{p_1}\mathsf H_{(a,b,c)}
=u^{b+2c}\bigl([a]_h+u^{-1}[b]_h+u^{-2}[c]_h\bigr).
\tag{20}
\]

Here (20) uses the standard modified coefficient
\(\widetilde K_{(n-1,1),\lambda}=\sum_{s\in\lambda}h^{a'(s)}t^{\ell'(s)}-1\), followed by native reversal and one Schur derivative. A direct first-row analogue of the two-row term would contain
\([a-b]_h\mathsf H_{(a-1,b,c)}(h,hu)\), whose row-Schur coefficient carries \(h^{b+2c}\). The row-length excess in (20) instead is \(h^b[a-b]_h\). For \(c=1\), the mismatch is already an extra \(h^2\). Dividing the entire branch by \(h^2\) would not be a positive polynomial operation, because the native form has nonzero terms at \(h=0\).

This rules out that unchanged first-row branch in the direct three-row imitation of the two-row recurrence. It does not rule out selective grading deformations or positive combinations of several pieces. The [Garsia--Haglund discussion of \((3,2,1)\), §5](https://scispace.com/pdf/a-new-recursion-in-the-theory-of-macdonald-polynomials-85882tb39k.pdf) uses such additional lattice-diagram and intersection pieces; it does not provide a uniform three-column parameter-shift formula of the two-row form.

## Scope

The new usable result is the native positive two-piece bridge (4), its explicit connections (7)--(9) to the genuine three-row family, and the diagonal cumulative inequalities (10). Equation (13) proves that separate cones for the positive Butler pieces are impossible, so a construction must match across those pieces. Equations (15)--(19) reorganize the three-row Pieri bridge around a cross-dilated two-row current, retaining the complete negative branch and rational coefficients.

No three-row endpoint cone or signed endpoint bound is asserted by this note. The source theorem, the native conversion, and the fixed imbalance are retained as structural input to a future cross-piece construction. No endpoint scan or numerical computation was performed.

The companion [three-row augmented-family theorem](ward-native-three-row-a31-cone-41.md) now proves the full cone for every \((a,3,1)\), \(a\ge3\), using an explicit reciprocal gauge and exact coefficient-region identities. That separate result does not establish a cone for each intermediate bridge piece or for arbitrary \((a,b,1)\); the structural distinctions above remain necessary.
