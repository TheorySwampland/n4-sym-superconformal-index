# Two-row cumulative cone criterion

Date: 2026-10-25. Batch 39. The exact two-row difference identity reduces the positive cone to a finite transport problem whose prescribed layer masses are coefficients of a smaller Hilbert polynomial. This gives necessary and sufficient cumulative inequalities entirely in two Hilbert polynomials. Gorenstein reciprocity further reduces the search to a symmetric gauge about the averaged cone. The criterion is proved here; feasibility for arbitrary unequal two-row shapes is not.

## Hilbert input and free polynomial

For \(a\ge b\ge1\), put
\[
F=F_{(a,b)},\qquad G=[b]_hF_{(a-1,b-1)},\qquad
H=\binom a2+\binom b2,\quad U=b.
\]
The [exact difference identity](ward-native-two-row-difference-reduction-39.md) gives
\[
\Delta=B-hA=(1-uh^a)G,
\qquad
A=\frac{F-(1-uh^a)G}{1+h}.
\tag{1}
\]
The displayed quotient is the complete integral polynomial \(A\), not a positivity claim based on division by \(1+h\).

In any cone
\((A,B)=C(1,1)+R(1,h)+S(u,1)\), specialization of
\(\Delta=(1-h)C+(1-hu)S\) at \(h=1\) forces
\[
\boxed{S(1,u)=G(1,u).}
\tag{2}
\]
Thus the total \(h\)-multiplicity of \(S\) is prescribed separately at every \(u\)-degree, stronger than its total dimension alone. Conversely every polynomial solution has the unique parameterization
\[
\boxed{
\begin{aligned}
S&=G+(1-h)T,\\
C&=hu[a-1]_hG-(1-hu)T,\\
R&=A-u[a]_hG+(1-u)T.
\end{aligned}}
\tag{3}
\]
Indeed (2) makes \(S-G\) divisible by \(1-h\), and substituting into (1) yields (3). Only the simultaneous positivity of these three explicit polynomials remains.

## Cumulative transport

Let \(G_{ij}=[h^iu^j]G\), \(A_{ij}=[h^iu^j]A\), and set
\[
Q_{ij}=\sum_{k=0}^{i}G_{kj},\qquad
X_{ij}=\sum_{k=0}^{i}S_{kj}.
\tag{4}
\]
Both cumulative sums vanish when \(i<0\) or \(j<0\). Since \(\deg_uG=b-1\), set \(Q_{i,U}=X_{i,U}=0\). For \(0\le j<U\), impose the terminal mass
\[
X_{H,j}=M_j:=\sum_iG_{ij}.
\tag{5}
\]
Extend \(X\) constantly in \(i\) beyond \(H\). The unknowns are a finite array; the terminal values (5) are fixed by the smaller Hilbert polynomial.

**Cumulative criterion.** A positive integral cone exists if and only if an integer array \(X\) with these boundary conditions satisfies, for \(0\le i\le H\), \(0\le j\le U\),
\[
\boxed{
\begin{aligned}
X_{i-1,j}&\le X_{ij},\\
Q_{ij}+X_{i,j-1}-Q_{i-a,j-1}-A_{ij}
&\le X_{ij}\\
&\le Q_{ij}+X_{i-1,j-1}-Q_{i-a,j-1}.
\end{aligned}}
\tag{6}
\]
The entries are recovered by
\[
\boxed{
\begin{aligned}
S_{ij}&=X_{ij}-X_{i-1,j},\\
C_{ij}&=Q_{ij}-X_{ij}+X_{i-1,j-1}-Q_{i-a,j-1},\\
R_{ij}&=A_{ij}-Q_{ij}+X_{ij}-X_{i,j-1}+Q_{i-a,j-1}.
\end{aligned}}
\tag{7}
\]

To prove this, compare the \(u^j\) coefficients of
\((1-h)C=(1-uh^a)G-(1-hu)S\), then take \(h\)-prefix sums. This gives the middle identity in (7). The first is the definition of \(X\), and \(R=A-C-uS\) gives the last. The three inequalities in (6) are exactly \(S,C,R\ge0\). Conversely, (5) gives (2), so these finite arrays define polynomials satisfying the complete vector identity. No coefficient outside the finite support is discarded.

Real feasibility is also sufficient: it gives a real positive cone, which the [integral potential theorem](ward-native-cone-potential-lattice-39.md) upgrades to an integral cone. Equation (6) does not justify a greedy layer-by-layer choice: one layer changes both bounds for the next, and terminal and top-boundary conditions must all be retained.

## Symmetric reduction

Native reciprocity is
\[
\mathsf H_\lambda[X;h,u]
=h^{n(\lambda')}u^{n(\lambda)}
\omega\mathsf H_\lambda[X;h^{-1},u^{-1}].
\tag{8}
\]
It follows directly from \(P_\lambda(h^{-1},u^{-1})=P_\lambda(h,u)\): inversion of the parameters multiplies the ordinary scalar product on degree \(d\) by the common scalar \((u/h)^d\), preserving monic orthogonal polynomials. Transforming \(c_\lambda\) and \(X/(1-u)\) then gives (8).

For the degree-two vector, (8) exchanges \(A,B\). Accordingly the involution on cone triples is
\[
(C,R,S)\longmapsto
\left(h^Hu^UC(h^{-1},u^{-1}),
h^{H-1}u^UR(h^{-1},u^{-1}),
h^Hu^{U-1}S(h^{-1},u^{-1})\right).
\tag{9}
\]
It preserves positivity and the exact vector. Averaging any positive cone with its image proves that positive-cone existence is equivalent to existence of a reciprocal positive cone with rational coefficients.

The polynomial \(G\) is reciprocal of bidegree \((H-a+1,U-1)\). The two elementary gauges in (3) with \(S=G\) and \(S=h^{a-1}G\) are exchanged by (9). Their center is precisely the averaged gauge used in [the balanced two-row theorem](ward-native-balanced-two-row-positive-cone-39.md):
\[
\bar S=\frac{1+h^{a-1}}2G,\qquad
\bar C=\frac{1+hu}{2}[a-1]_hG,\qquad
\bar R=A-\bar C-u\bar S.
\tag{10}
\]
Every reciprocal cone can therefore be sought in the form
\[
S=\bar S+(1-h)Z,
\quad C=\bar C-(1-hu)Z,
\quad R=\bar R+(1-u)Z,
\tag{11}
\]
where the correction is anti-reciprocal:
\[
\boxed{Z(h,u)=-h^{H-1}u^{U-1}Z(h^{-1},u^{-1}).}
\tag{12}
\]
The same condition follows from each component of (11). Thus failure of the averaged residual to be positive would not settle the cone: the precise remaining freedom is an anti-reciprocal correction subject to the local inequalities (6), or equivalently positivity in (11).

## Remaining inequality

The complete two-row cone problem now has an exact formulation using only \(F_{(a,b)}\) and \([b]_hF_{(a-1,b-1)}\): a nondecreasing cumulative array of the prescribed masses (5) must lie between the bounds in (6). The symmetric formulation allows the search to be restricted to (12). These are finite necessary-and-sufficient reductions, not a proof that the prescribed bounds are compatible for every gap \(a-b\). No endpoint scan was used.
