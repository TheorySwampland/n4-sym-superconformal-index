# Butler shared-defect current

Date: 2026-10-25. Batch 42. A positive Butler bridge transfers a degree-two cone if its two pieces admit a matched residual current. For a bridge with vertical shift one, a common defect polynomial is sufficient with no additional reserve. Larger shifts or unequal defect locations can be handled by an explicit diagonal reserve along directed lattice paths. These are constructive sufficient conditions; they are not proved for the unrestricted native three-row families.

## Bridge and forced boundary

Write

\[
\mathbf d=(1,1),\qquad \mathbf r=(1,h),\qquad
\mathbf s=(u,1),\qquad
\mathbf e_A=(1,0),\quad \mathbf e_B=(0,1).
\]

The [native Butler bridge](ward-native-butler-cross-piece-current-41.md) has

\[
V_\lambda=E+u^qM,
\qquad V_\mu=h^pE+M,
\qquad E,M\in\mathbb Z_{\ge0}[h,u]^2,
\tag{1}
\]

with positive integers \(p,q\). The two pieces have opposite total imbalances

\[
(E_B-E_A)(1,1)=(M_A-M_B)(1,1)=\tau,
\qquad \tau=(N-2)!.
\tag{2}
\]

For any cone vector, its boundary coefficients are forced:

\[
R(h,1)=\frac{A(h,1)-B(h,1)}{1-h},
\qquad
S(1,u)=\frac{B(1,u)-A(1,u)}{1-u}.
\]

Consequently (1) implies the exact transfer identities

\[
\boxed{
\begin{aligned}
R_\lambda(h,1)
&=R_\mu(h,1)+[p]_h(E_A-E_B)(h,1),\\
S_\lambda(1,u)
&=S_\mu(1,u)+[q]_u(M_A-M_B)(1,u).
\end{aligned}}
\tag{3}
\]

The right sides of (3) must be coefficientwise nonnegative if the target has a cone. Total imbalance alone does not ensure these signs. Even both signs, piece reciprocity, and the native total and first moments do not suffice: the [abstract counterfamily](ward-native-butler-data-insufficiency-42.md) has all those properties and an unmatched local coefficient.

## Shared defect

Suppose one can find positive integral polynomials \(C_E,R_E,S_E,C_M,R_M,S_M,J\) such that

\[
\boxed{
\begin{aligned}
E&=C_E\mathbf d+R_E\mathbf r+S_E\mathbf s+J\mathbf e_B,\\
M&=C_M\mathbf d+R_M\mathbf r+S_M\mathbf s+J\mathbf e_A.
\end{aligned}}
\tag{4}
\]

Here and below “positive” permits zero coefficients. Equation (2) forces \(J(1,1)=\tau\). Thus (4) leaves precisely the compulsory opposite imbalances unmatched, with the same multiplicity in each bidegree. It does not assign an impossible separate cone to either full Butler piece.

When \(q=1\), equation (4) immediately gives

\[
\boxed{
V_\lambda
=(C_E+uC_M)\mathbf d
+(R_E+uR_M)\mathbf r
+(S_E+uS_M+J)\mathbf s.
}
\tag{5}
\]

Therefore (4) is a sufficient integral cone criterion for the bridge from \((a,b+1)\) to \((a,b,1)\), whenever \(a>b\). The extra current consists of \(\tau\) matched pairs connecting an \(A\)-coefficient of the shifted \(M\) piece to a \(B\)-coefficient of \(E\) one vertical step below it.

For general \(q\), use the exact identity

\[
(u^q,1)+u[q-1]_u\mathbf d=[q]_u\mathbf s.
\tag{6}
\]

Thus the same shared-defect construction works if

\[
D:=C_E+u^qC_M\ge_{\rm coeff}u[q-1]_uJ.
\tag{7}
\]

The resulting cone has coefficients

\[
C=D-u[q-1]_uJ,\qquad
R=R_E+u^qR_M,\qquad
S=S_E+u^qS_M+[q]_uJ.
\tag{8}
\]

In particular a shift-two bridge requires the explicit diagonal reserve \(uJ\).

## Reciprocity reduction

Let the native reciprocity boxes of \(V_\lambda,V_\mu\) be \((A,B+q)\), \((A+p,B)\), respectively. On degree-two vectors define

\[
\mathcal T(X_A,X_B)
=h^Au^B\bigl(X_B(h^{-1},u^{-1}),X_A(h^{-1},u^{-1})\bigr).
\tag{9}
\]

Applying native reciprocity to both equations in (1) gives

\[
E+u^qM=u^q\mathcal T(E)+\mathcal T(M),
\qquad
h^pE+M=\mathcal T(E)+h^p\mathcal T(M).
\]

Solving these two equations proves

\[
\boxed{\mathcal T(E)=M,\qquad \mathcal T(M)=E.}
\tag{10}
\]

This constraint follows from the complete native bridge and is stronger than entrywise positivity. It allows (4) to be sought on one piece. If

\[
E=C_E\mathbf d+R_E\mathbf r+S_E\mathbf s+J\mathbf e_B,
\]

then its reciprocal gives a decomposition of \(M\) with the positive coefficients

\[
\begin{aligned}
C_M&=h^Au^B C_E(h^{-1},u^{-1}),\\
R_M&=h^{A-1}u^B R_E(h^{-1},u^{-1}),\\
S_M&=h^Au^{B-1} S_E(h^{-1},u^{-1}),\\
J_M&=h^Au^B J(h^{-1},u^{-1}).
\end{aligned}
\tag{11}
\]

The nonnegative exponents follow from the componentwise support bounds in the positive decomposition of \(E\). A reciprocal defect

\[
J=h^Au^BJ(h^{-1},u^{-1})
\tag{12}
\]

therefore supplies the shared polynomial required in (4). For \(q=1\), finding a positive cone for \(E-J\mathbf e_B\) with a positive reciprocal \(J\) of mass \(\tau\) is a sufficient one-piece formulation of the joint current problem.

## Directed path reserve

The two defects need not occupy the same bidegrees. More generally suppose

\[
E=C_E\mathbf d+R_E\mathbf r+S_E\mathbf s+J_E\mathbf e_B,
\qquad
M=C_M\mathbf d+R_M\mathbf r+S_M\mathbf s+J_M\mathbf e_A,
\tag{13}
\]

where \(J_E,J_M\ge0\) have the same total mass. View each coefficient as a multiset of integer lattice vertices. Pair the \(A\)-defect vertices of \(u^qJ_M\) with the \(B\)-defect vertices of \(J_E\), and choose a lattice path for each pair. Every step must point east \((1,0)\) or south \((0,-1)\), and all vertices must have nonnegative coordinates.

For a path \(v_0,\ldots,v_k\), write \(z^{(i,j)}=h^iu^j\). If \(k\ge1\), its endpoint pair satisfies

\[
\boxed{
z^{v_0}\mathbf e_A+z^{v_k}\mathbf e_B
+\sum_{r=1}^{k-1}z^{v_r}\mathbf d
=\sum_{\text{east edges }v_r\to v_{r+1}}z^{v_r}\mathbf r
+\sum_{\text{south edges }v_r\to v_{r+1}}z^{v_{r+1}}\mathbf s.
}
\tag{14}
\]

Both sides have one copy of each internal vertex in each component, so (14) is an exact telescoping identity. A path of length zero is simply a diagonal generator.

Let \(H\) be the sum, with multiplicity, of all internal path vertices. If

\[
C_E+u^qC_M\ge_{\rm coeff}H,
\tag{15}
\]

then (14), together with the remaining internal cone coefficients in (13), constructs a positive integral cone for \(V_\lambda\). Overlapping paths consume the corresponding diagonal coefficient with their full multiplicity. The shared-defect criterion is the special case of vertical paths; for \(q=1\), those paths have no internal vertex.

## Scope

Equations (4)--(8), or the more flexible path condition (13)--(15), state a sufficient cross-piece matching requirement with its reserve fully accounted for. A cone for \(V_\mu\) and positive Butler diagonal cumulatives do not establish that requirement. The companion [defect-marginal analysis](ward-native-butler-defect-marginal-42.md) supplies exact one-variable marginal constraints and positive marginal solutions for the shift-one \((a,b,1)\) bridge; those marginal solutions still require a compatible two-variable matching. The unresolved native step is to construct the defect matching and reserve for the actual pieces of unrestricted \((a,b,1)\) or \((a,3,2)\). No endpoint scan or symbolic coefficient computation is part of this note.
