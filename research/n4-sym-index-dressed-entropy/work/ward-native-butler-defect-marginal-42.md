# Native Butler defect marginal

Date: 2026-10-25. Batch 42. A canonical positive rational defect polynomial is constructed for the Butler bridge from \((a,b,1)\) to \((a,b+1)\), uniformly for \(a>b\ge1\). It has the required reciprocal support and total mass, and both of its graded marginals admit explicit positive boundary decompositions. The remaining interior condition is stated precisely. No positivity of that interior condition, and hence no unrestricted three-row cone, is claimed.

## Bridge and reciprocal defect

Let

\[
\lambda=(a,b,1),\qquad \mu=(a,b+1),\qquad
a>b\ge1,
\]

and put

\[
N=a+b+1,\quad
\tau=(N-2)!,\quad
H=\binom a2+\binom b2,\quad B=b+1.
\tag{1}
\]

The [native Butler bridge](ward-native-butler-cross-piece-current-41.md) gives positive degree-two vectors

\[
V_\lambda=E+uM,\qquad
V_\mu=h^bE+M.
\tag{2}
\]

Here the full native boxes are \((H,B+1)\) for \(\lambda\) and \((H+b,B)\) for \(\mu\). Define the common-box involution

\[
\mathcal T(V)
=h^Hu^B\operatorname{swap}\bigl(V(h^{-1},u^{-1})\bigr).
\tag{3}
\]

Applying native reciprocity to both equations in (2), then solving them, gives

\[
\boxed{\mathcal T(E)=M,\qquad \mathcal T(M)=E.}
\tag{4}
\]

In terms of the full \(\lambda\)-box involution \(\rho_\lambda\), the factors are exactly

\[
\rho_\lambda(E)=uM,\qquad \rho_\lambda(M)=uE.
\tag{5}
\]

The common-box formula (4), rather than the full-box formula without its factors, is used below. Since both pieces are polynomial-positive, (4) also bounds their support by the common box \([0,H]\times[0,B]\).

Write

\[
e=(1,1),\qquad r=(1,h),\qquad s=(u,1).
\]

The [shared-defect current criterion](ward-native-butler-shared-defect-current-42.md) asks for

\[
E=C_Ee+R_Er+S_Es+J(0,1),\qquad
M=C_Me+R_Mr+S_Ms+J(1,0),
\tag{6}
\]

with all coefficients nonnegative. The compulsory Butler imbalance gives

\[
J(1,1)=\tau.
\tag{7}
\]

For a reciprocal defect

\[
\boxed{J(h,u)=h^Hu^BJ(h^{-1},u^{-1}),}
\tag{8}
\]

it is enough to construct the first decomposition in (6). Reflecting it through (4) gives the second. Explicitly,

\[
\begin{aligned}
C_M&=h^Hu^BC_E(h^{-1},u^{-1}),\\
R_M&=h^{H-1}u^BR_E(h^{-1},u^{-1}),\\
S_M&=h^Hu^{B-1}S_E(h^{-1},u^{-1}).
\end{aligned}
\tag{9}
\]

The grading bounds of a positive decomposition ensure that these reflected coefficients remain polynomials. If an arbitrary shared-defect decomposition exists, averaging it with its reflected partner makes its defect reciprocal over the rationals. Thus imposing (8) does not lose rational feasibility within this shared-defect normal form.

## Exact graded marginal constraint

Let the prescribed full-vector boundary capacities be

\[
r_\lambda(h)=R_\lambda(h,1),\quad
r_\mu(h)=R_\mu(h,1),\quad
k_\lambda(u)=S_\lambda(1,u),\quad
k_\mu(u)=S_\mu(1,u).
\]

These are fixed independently of a choice of cone by the [row- and column-layer capacity identities](ward-native-column-layer-capacity-41.md). Set

\[
j_h(h)=J(h,1),\qquad j_u(u)=J(1,u),\qquad
x(h)=R_E(h,1),\qquad t(u)=S_M(1,u).
\]

Specializing (6) and (2) gives the necessary identities

\[
\boxed{
j_h=\frac{r_\mu-r_\lambda}{[b]_h}+(1-h)x,
\qquad
0\le_{\rm coeff}x\le_{\rm coeff}r_\lambda,
}
\tag{10}
\]

\[
\boxed{
j_u=k_\lambda-k_\mu+(1-u)t,
\qquad
0\le_{\rm coeff}t\le_{\rm coeff}k_\mu.
}
\tag{11}
\]

For example, at \(u=1\),

\[
r_\lambda=x+x^*,\qquad
r_\mu=h^bx+x^*+[b]_h j_h,
\]

where \(x^*(h)=h^{H-1}x(h^{-1})\). This proves (10). At \(h=1\),

\[
k_\mu=S_E(1,u)+S_M(1,u),\qquad
k_\lambda=S_E(1,u)+uS_M(1,u)+j_u,
\]

which proves (11). Under (4), the reciprocal splitting conditions are

\[
\boxed{
x+h^{H-1}x(h^{-1})=r_\lambda,\qquad
t+u^{B-1}t(u^{-1})=k_\mu.
}
\tag{12}
\]

Equations (10)--(12) constrain the complete graded marginals. They do not determine them uniquely from their total mass.

## Canonical polynomial

The following candidate uses the same first-column minor that appears in the three-row projection:

\[
\boxed{
J_{\rm nat}(h,u)
=\frac{N-2}{3ab}\,
[a]_h[b]_h[3]_u\,
F_{(a-1,b-1)}(h,u).
}
\tag{13}
\]

It is a positive rational polynomial, because the smaller Hilbert polynomial has the established positive two-row path expansion. Its bidegree is \((H,B)\). Reciprocity of the smaller Hilbert polynomial and of each geometric factor proves (8).

The full derivative of the smaller shape has degree \(N-3\), so

\[
J_{\rm nat}(1,1)
=\frac{N-2}{3ab}\,ab\cdot3\cdot(N-3)!
=\tau.
\tag{14}
\]

The row and column specializations of the smaller Hilbert polynomial give

\[
\boxed{
j_h=\frac{\tau}{a!b!}[a]_h![b]_h!,
}
\tag{15}
\]

\[
\boxed{
j_u=\frac{\tau}{3\cdot2^{b-1}}
(1+u)^{b-1}(1+u+u^2).
}
\tag{16}
\]

For instance, at \(u=1\),

\[
F_{(a-1,b-1)}(h,1)
=\frac{(N-3)!}{(a-1)!(b-1)!}
[a-1]_h![b-1]_h!,
\]

and at \(h=1\),

\[
F_{(a-1,b-1)}(1,u)
=\frac{(N-3)!}{2^{b-1}}(1+u)^{b-1}.
\]

These prove (15)--(16) with the normalization in (13). Both marginals are reciprocal and have mass \(\tau\).

The common first-column origin can also be made explicit. Apply
\(\partial_{p_1}^{N-3}\) to the full Butler pieces and then the degree-three functional
\(\mathcal L(Xs_3+Ys_{21}+Zs_{111})=h^2X-hY+Z\).
The two-row member has zero \(\mathcal L\), while the [three-row column projection](ward-native-three-row-column-projection-41.md) gives the target value. Solving the two Butler equations yields

\[
\boxed{
\mathcal L(E)=(1-h^au^2)F_{(a-1,b-1)},\qquad
\mathcal L(M)=-h^b(1-h^au^2)F_{(a-1,b-1)}.
}
\tag{17}
\]

Equation (13) is not inferred to be an actual defect from (17); (17) identifies the shared smaller Hilbert input.

## Positive column split

The capacity formulas specialize here to

\[
k_\lambda=(b+2)j_u,\qquad
k_\mu=\frac{(b+1)\tau}{2^b}(1+u)^b.
\tag{18}
\]

Define

\[
\boxed{
\begin{aligned}
S_M(1,u)
&=\frac{(b+1)\tau}{3\cdot2^b}
(1+u)^{b-1}(1+2u),\\
S_E(1,u)
&=\frac{(b+1)\tau}{3\cdot2^b}
(1+u)^{b-1}(2+u).
\end{aligned}}
\tag{19}
\]

Both polynomials are nonnegative, add to \(k_\mu\), and are reciprocal partners of degree \(B-1=b\). Direct substitution proves

\[
j_u=k_\lambda-k_\mu+(1-u)S_M(1,u).
\tag{20}
\]

Thus (11)--(12) hold for the candidate's entire vertical marginal, uniformly in \(a>b\ge1\).

## Positive row split

Write

\[
L=a(a-1)+b(b-1),\qquad [m]=[m]_h.
\]

The row capacities are

\[
r_\lambda=\frac{L}{1+h}j_h,\qquad
r_\mu=\frac{L+2b}{b+1}\frac{[b+1]}{1+h}j_h.
\tag{21}
\]

Define

\[
\boxed{
x(h)=
\frac{j_h}{(1+h)[b](b+1)}
\sum_{i=0}^{b-1}
\bigl(L(b-i)+2i-b+1\bigr)h^i.
}
\tag{22}
\]

Every displayed coefficient in the sum is positive: its minimum is \(L+b-1>0\). The quotient
\([a]![b]!/((1+h)[b])\) is a product of geometric factors after literal cancellation. At \(b=1\), \([b]=1\) and \(a\ge2\) supplies \([2]\); at \(b\ge2\), the two factorials supply the required factors separately. Hence \(x\) is a positive rational polynomial.

Its complementary polynomial is

\[
\boxed{
r_\lambda-x=
\frac{j_h}{(1+h)[b](b+1)}
\sum_{i=0}^{b-1}
\bigl(L(i+1)-2i+b-1\bigr)h^i.
}
\tag{23}
\]

The coefficient lists in (22) and (23) reverse each other. Including the reciprocal prefactor proves
\(r_\lambda-x=h^{H-1}x(h^{-1})\).

For the remaining equality in (10), use

\[
\sum_{k=1}^{b}[k]
=\sum_{i=0}^{b-1}(b-i)h^i,
\qquad
1-\frac{[b+1]}{b+1}
=\frac{1-h}{b+1}\sum_{k=1}^{b}[k],
\]

and

\[
(1+h)[b]-\frac{2b}{b+1}[b+1]
=\frac{1-h}{b+1}
\sum_{i=0}^{b-1}(2i-b+1)h^i.
\]

Substituting (21)--(22) then gives exactly

\[
j_h=\frac{r_\mu-r_\lambda}{[b]}+(1-h)x.
\tag{24}
\]

Thus the candidate also satisfies the full horizontal marginal constraint with positive reciprocal capacities.

## Complete boundary decomposition

The boundary compatibility includes the diagonal part, not only the two generator marginals.

At \(h=1\), put

\[
c_0(u)=\frac{\tau}{3\cdot2^b}(1+u)^{b-1},\qquad
K_0=\frac{N(N-1)}2-(b+1).
\]

The positive diagonal remainder for the \(E\)-piece is

\[
\boxed{
D_v(u)=\frac{c_0(u)}2
\left(K_0(1+u)(2+u)-2(1+u+u^2)\right).
}
\tag{25}
\]

Indeed \(K_0\ge4\), so the quadratic's coefficients
\(2K_0-2,\ 3K_0-2,\ K_0-2\) are positive. The exact specialization is

\[
E(1,u)=D_v(u)(1,1)+S_E(1,u)(u,1)+j_u(u)(0,1).
\tag{26}
\]

To verify it, the column factorization and the Butler bridge give

\[
F_E(1,u)
=\frac{N!}{3\cdot2^{b+1}}(1+u)^b(2+u),
\]

and \(D_v=(F_E-j_u-(1+u)S_E)/2\).

At \(u=1\), put \(D_0=N(N-1)-L\). The positive diagonal remainder is

\[
\boxed{
D_h(h)=
\frac{j_h}{2[b](b+1)}
\sum_{i=0}^{b-1}
\bigl(D_0(b-i)-2(i+1)\bigr)h^i.
}
\tag{27}
\]

Here \(D_0=2ab+2a+2b\), and the smallest coefficient in the sum is
\(D_0-2b=2a(b+1)>0\). Literal factorial cancellation again proves polynomial positivity. The exact specialization is

\[
E(h,1)=D_h(h)(1,1)+x(h)(1,h)+j_h(h)(0,1).
\tag{28}
\]

For verification, row factorization gives

\[
F_E(h,1)
=\frac{N(N-1)j_h}{(b+1)[b]}
\sum_{k=1}^{b}[k],
\]

and \(D_h=(F_E-j_h-(1+h)x)/2\). Substitution of (22) yields (27).

Consequently \(E-J_{\rm nat}(0,1)\) has positive cone decompositions on both parameter boundary lines. These are exact specializations of the actual Butler piece. They do not assert compatibility of the two boundary constructions throughout the two-dimensional coefficient grid.

## Conditional interior target

The remaining concrete assertion would be

\[
\boxed{
E-J_{\rm nat}(0,1)
=C_E(1,1)+R_E(1,h)+S_E(u,1),
\qquad C_E,R_E,S_E\ge_{\rm coeff}0.
}
\tag{29}
\]

If (29) holds, (4), (8), and (9) supply the companion decomposition of \(M\), and

\[
\boxed{
V_\lambda
=(C_E+uC_M)(1,1)
+(R_E+uR_M)(1,h)
+(S_E+uS_M+J_{\rm nat})(u,1)
}
\tag{30}
\]

is a positive rational cone. The existing integral potential theorem then gives an integral cone for the native integer vector.

This is a prescribed shared-defect normal form: all unmatched atoms are exactly \(J_{\rm nat}\), the cross-piece pairs use only one column step, and their total is the compulsory minimum \(\tau\). It is stronger than asking for an arbitrary cone of \(V_\lambda\). Failure of (29) would not disprove the full cone, nor exclude a different defect polynomial or a longer cross-piece current.

The new proved result is the canonical candidate (13), its reciprocal normalization, the complete graded constraints (10)--(12), and their explicit positive boundary realization (19), (22)--(28). The [abstract data-insufficiency example](ward-native-butler-data-insufficiency-42.md) explains why positivity, reciprocity, coarse moments, and nonnegative boundary signs alone cannot replace the missing interior native argument. That example is not a Macdonald counterexample. No symbolic computation, endpoint scan, or new three-row cone claim is used here.
