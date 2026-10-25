# Reciprocal Butler bridge obstruction

Date: 2026-10-25. Batch 42. A positive Butler bridge does not transfer the three-generator cone using only positive pieces, the known-side cone, reciprocal duality, and the native zeroth and first moments. An explicit infinite family below satisfies all these conditions and has an unmatched coefficient on the other side. These are abstract polynomial vectors with the numerical parameters of actual predecessor pairs; they are not the corresponding native Macdonald vectors.

## Cone and local condition

Write

\[
d=(1,1),\qquad r=(1,h),\qquad s=(u,1),
\qquad e_A=(1,0),\quad e_B=(0,1).
\]

A positive cone is a vector \(V=(A_V,B_V)=Cd+Rr+Ss\), where \(C,R,S\) have nonnegative polynomial coefficients. At every lattice point \((i,j)\), its \(B_V\)-coefficient can only be paired with an \(A_V\)-coefficient at

\[
(i,j),\qquad(i-1,j),\qquad(i,j+1).
\tag{1}
\]

Indeed these are respectively the contributions of \(C_{ij}\), \(R_{i-1,j}\), and \(S_{ij}\). Consequently

\[
(B_V)_{ij}>0,
\qquad
(A_V)_{ij}=(A_V)_{i-1,j}=(A_V)_{i,j+1}=0
\tag{2}
\]

is a complete obstruction to a positive cone, including a cone with real coefficients.

For a vector of equal component totals, define its forced first-moment masses by

\[
\begin{aligned}
\mathcal R(V)&=
\left.\frac{A_V(h,1)-B_V(h,1)}{1-h}\right|_{h=1},\\
\mathcal S(V)&=
\left.\frac{B_V(1,u)-A_V(1,u)}{1-u}\right|_{u=1},\\
\mathcal C(V)&=A_V(1,1)-\mathcal R(V)-\mathcal S(V).
\end{aligned}
\tag{3}
\]

If a cone exists, these are \(R(1,1),S(1,1),C(1,1)\). They are defined here without assuming cone existence. For a native vector of degree \(N\), its known moment laws are

\[
A_V(1,1)=B_V(1,1)=\frac{N!}{2},
\qquad
\mathcal R(V)=(N-2)!n(\lambda'),
\qquad
\mathcal S(V)=(N-2)!n(\lambda).
\tag{4}
\]

## General reciprocal construction

Let \(p\ge2\), \(q\ge1\), \(i,j\ge2\), and \(\tau>0\). Set

\[
H=2i+p-1,\qquad U=2j,
\]

and define the base-box reciprocal operation

\[
V^*(h,u)
=h^Hu^U\bigl(B_V(h^{-1},u^{-1}),A_V(h^{-1},u^{-1})\bigr).
\tag{5}
\]

In particular,

\[
d^*=h^Hu^Ud,
\qquad r^*=h^{H-1}u^Ur,
\qquad s^*=h^Hu^{U-1}s.
\tag{6}
\]

More generally, if \(V=Cd+Rr+Ss\), then

\[
V^*=
h^Hu^UC(h^{-1},u^{-1})d
+h^{H-1}u^UR(h^{-1},u^{-1})r
+h^Hu^{U-1}S(h^{-1},u^{-1})s.
\]

Thus reciprocal exchange preserves a positive polynomial cone whenever the supports of \(C,R,S\) lie respectively in the nonnegative boxes of bidegrees \((H,U),(H-1,U),(H,U-1)\). The constant coefficients used below meet these bounds, so \(P^*\) is explicitly a positive polynomial cone.

Choose nonnegative constants \(c,r_0,s_0\) and put

\[
P=cd+r_0r+s_0s,
\qquad
E=\tau h^iu^j e_B+P,
\qquad
M=\tau h^{i+p-1}u^j e_A+P^*.
\tag{7}
\]

Both entries of both pieces are nonnegative polynomials, and \(M=E^*\). Their component imbalances are

\[
(B_E-A_E)(1,1)=(A_M-B_M)(1,1)=\tau.
\tag{8}
\]

Form the exact bridge

\[
V_-=E+u^qM,
\qquad
V_+=h^pE+M.
\tag{9}
\]

Its known side has the explicit positive cone

\[
\boxed{
V_+=\tau h^{i+p-1}u^j r+h^pP+P^*.
}
\tag{10}
\]

The other side is

\[
V_-=
\tau\bigl(h^{i+p-1}u^{j+q},h^iu^j\bigr)
+P+u^qP^*.
\tag{11}
\]

Its \(B\)-coefficient at \((i,j)\) is \(\tau\). None of the three neighboring \(A\)-coefficients in (1) is present. The first summand places its sole \(A\)-coefficient at \((i+p-1,j+q)\), which has larger \(h\)-degree because \(p\ge2\). The \(A\)-support of \(P\) lies at \((0,0),(0,1)\), and that of \(u^qP^*\) lies at the opposite boundary with \(h\)-degree at least \(H-1=2i+p-2>i\). Thus (2) proves that \(V_-\) has no positive cone.

Both full vectors satisfy the correct reciprocal form:

\[
\begin{aligned}
V_-(h,u)
&=h^Hu^{U+q}\operatorname{swap}V_-(h^{-1},u^{-1}),\\
V_+(h,u)
&=h^{H+p}u^U\operatorname{swap}V_+(h^{-1},u^{-1}).
\end{aligned}
\tag{12}
\]

These identities follow immediately from \(M=E^*\). They are the native reciprocal boxes prescribed by the bridge.

The positive diagonal cumulative inequalities from the [native Butler bridge](ward-native-butler-cross-piece-current-41.md) also hold automatically: solving (9) gives

\[
E=\frac{V_--u^qV_+}{1-h^pu^q},
\qquad
M=\frac{V_+-h^pV_-}{1-h^pu^q},
\tag{13}
\]

and these quotients are exactly the positive polynomials (7).

## Matching the native first moment

The first summand in (11) has masses

\[
\mathcal R=-\tau(p-1),
\qquad
\mathcal S=\tau q,
\qquad
\mathcal C=\tau(p-q).
\tag{14}
\]

The two added cones contribute twice the masses of \(P\). Hence, for a chosen target component dimension \(\tau T\), set

\[
\boxed{
r_0=\tau(i+p-1),\qquad
s_0=\tau j,\qquad
c=\frac{\tau}{2}\bigl(T-2i-2p-2j+1\bigr).
}
\tag{15}
\]

Whenever \(c\) is a nonnegative integer, all coefficients remain nonnegative integral and

\[
\begin{array}{c|ccc}
&A(1,1)=B(1,1)&\mathcal R&\mathcal S\\\hline
V_-&\tau T&\tau H&\tau(U+q)\\
V_+&\tau T&\tau(H+p)&\tau U.
\end{array}
\tag{16}
\]

Thus taking \(T=\binom N2\) and \(\tau=(N-2)!\) reproduces the native total and first-moment laws for both reciprocal boxes. The local obstruction remains unchanged.

## Actual predecessor parameter family

There is an infinite family for which every parameter in (16) is that of an actual three-row/two-row corner pair. Let

\[
a\ge6,\qquad a\equiv2\text{ or }3\pmod4,
\qquad
\lambda=(a,3,1),\quad\mu=(a,4),\quad N=a+4.
\]

Use

\[
p=3,\quad q=1,\quad j=2,\quad
i=\frac{\binom a2+1}{2},\quad
H=2i+2=\binom a2+3,\quad U=4,
\quad\tau=(a+2)!.
\tag{17}
\]

The parity condition makes \(i\) integral. Use the moment-preserving row refinement proved below, with padding

\[
\boxed{
P=\tau\bigl(i+h^i(1+h)\bigr)r+2\tau s+2\tau(a-1)d.
}
\tag{18}
\]

Equations (7)--(13), with this polynomial row coefficient, give a positive reciprocal bridge with a known-side positive cone and an obstructed other side. The new row terms have \(u\)-degree zero, and their reflected terms in \(V_-\) have \(u\)-degree five, so the obstruction at \((i,2)\) remains intact. Its two component totals equal \(N!/2\), while

\[
\begin{aligned}
\mathcal R(V_-)&=\tau\left(\binom a2+3\right)
=\tau n(\lambda'),
&\mathcal S(V_-)&=5\tau=\tau n(\lambda),\\
\mathcal R(V_+)&=\tau\left(\binom a2+6\right)
=\tau n(\mu'),
&\mathcal S(V_+)&=4\tau=\tau n(\mu).
\end{aligned}
\tag{19}
\]

The isolated obstruction is \((B_{V_-})_{i,2}=\tau\), with all three neighboring \(A\)-coefficients zero.

## Nonnegative boundary strengthening

The same construction can make both complete forced boundary polynomials coefficientwise nonnegative while retaining every moment in (16). In the padding specified by (15), replace its constant row coefficient \(r_0=\tau(i+p-1)\) by

\[
\widehat R(h)=\tau\bigl(i+h^i[p-1]_h\bigr).
\tag{20}
\]

This replacement preserves its total coefficient mass because \(\widehat R(1)=\tau(i+p-1)\). It therefore preserves the native zeroth and first moments of both full vectors. Its support lies inside the row box of (6), so reciprocal exchange remains a positive polynomial operation. The new row terms occur in \(V_-\) only at \(u\)-degrees zero and \(U+q=2j+q\), neither of which reaches the three neighboring \(A\)-coefficients of the defect at \((i,j)\).

The polynomial \(h^i[p-1]_h\) is reciprocal of degree \(H-1=2i+p-2\). Consequently the forced row-boundary polynomial becomes

\[
\frac{A_{V_-}(h,1)-B_{V_-}(h,1)}{1-h}
=\tau i(1+h^{H-1})+\tau h^i[p-1]_h\ge0.
\tag{21}
\]

The column-boundary polynomial is unchanged and was already

\[
\frac{B_{V_-}(1,u)-A_{V_-}(1,u)}{1-u}
=\tau u^j[q]_u+s_0(1+u^{U+q-1})\ge0.
\tag{22}
\]

Thus positivity of both complete forced boundary polynomials, together with all previously imposed reciprocal and native moment conditions, still fails to guarantee a cone. Formula (18) incorporates this refinement with \(p=3\). The exact native layer profiles are not imposed.

## Scope

This construction proves that positivity of both Butler pieces, positivity of the known-side cone, diagonal cumulative positivity, reciprocal exchange of the pieces, native reciprocity of the full vectors, nonnegativity of both complete forced boundary polynomials, and the exact native total and first moments do not jointly imply cone transfer.

The vectors are abstract. They are not asserted to equal \(V_\lambda,V_\mu\); in particular, the full native row-layer and column-layer capacity polynomials are not imposed. The actual family \((a,3,1)\) already has a positive cone by the [batch-41 theorem](ward-native-three-row-a31-cone-41.md). Its appearance here supplies exact native numerical parameters and does not contradict that theorem.

A successful Butler transfer argument therefore needs additional local compatibility, a stronger matching condition, or further native coefficient structure. No endpoint scan or symbolic computation was used.
