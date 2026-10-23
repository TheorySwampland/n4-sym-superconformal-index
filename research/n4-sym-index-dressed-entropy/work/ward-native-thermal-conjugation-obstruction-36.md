# Thermal conjugation and bath obstruction

Date: 2026-10-23. Batch 36. Conjugating by the complete Whittaker thermal weight replaces the phase lowering at the last gap by a bosonic lowering. The resulting degree-one and degree-two currents obey a closed set of exact commutator identities at every rank. They give an expression for the entire second thermal coefficient with all explicit remaining thermal factors absorbed into a single bath trace. However, its individual bath summands are not positive: an exact family has a negative first nonzero geometric coefficient at every nonzero source order. Thus this normal ordering still requires cancellation between bath shapes. It does not refute positivity of the complete second thermal coefficient or any proved endpoint or source-order theorem.

## Complete thermal conjugation

Use the notation of [the complete boundary-current reduction](ward-native-second-thermal-boundary-current-35.md). For \(N\ge2\), put

\[
L=1-h,\qquad c=1+h,\qquad
T|\nu\rangle=\frac{u^{|\nu|}}{(h;h)_{\nu_N}}|\nu\rangle,
\qquad \tau(X)=\operatorname{Tr}(TX).
\tag{1}
\]

Let \(M=M_{p_1}\), let \(A\) be its finite Whittaker adjoint, and retain

\[
E=M_{e_2},\qquad C=M_{P_{(2)}(\cdot;h,0)}=M^2-LE.
\]

The stars on \(E^*,C^*\) below are finite Whittaker adjoints. Define

\[
\boxed{
D=uTAT^{-1},\qquad F=u^2TE^*T^{-1},\qquad
J=u^2TC^*T^{-1}=D^2-LF.
}
\tag{2}
\]

These definitions may be read entrywise on homogeneous operators. The powers of \(u\) cancel, so \(D,F,J\) are ordinary \(h\)-dependent operators; no inversion of a formal thermal series is required in their final entries.

Write

\[
H=h^{\nu_N},\qquad Y=h^{\nu_{N-1}-\nu_N},\qquad
M=U+X,\qquad A=V+a,
\tag{3}
\]

where \(X=M_{\rm last}\) adds the last row, \(a=A_{\rm last}\) is the phase lowering of that row, and \(U,V\) act on the first \(N-1\) rows. Set

\[
d=a(1-H),\qquad \delta=aH.
\tag{4}
\]

Thus

\[
D=V+d,\qquad A-D=\delta.
\tag{5}
\]

In particular, the last lowering coefficient in \(D\) is \(1-h^{\nu_N}\). At \(\nu_N=0\), it vanishes. Every gap site now has bosonic lowering, rather than a phase lowering at the determinant boundary. Likewise, \(F\) multiplies every vertical two-strip removal containing the bottom row by \(1-h^{\nu_N}\). All other entries are unchanged. These factors come from the full denominator in (1), rather than from discarding it.

## Universal current algebra

The conjugated currents satisfy

\[
\boxed{
\begin{aligned}
[D,M]&=LH, & [D,E]&=LUH,\\
[F,M]&=LHV, & [F,E]&=LH(UV+Y),\\
[D,C]&=LcMH, & [J,M]&=LcHD,\\
[F,C]&=LcMHV, & [J,C]&=Lc^2MHD+L^2cH^2.
\end{aligned}}
\tag{6}
\]

The order of the factors in (6) matters. For example, \(HM=(U+hX)H\), and \(HD=VH+h^{-1}dH\). The identities hold at the finite-rank boundary, including \(\nu_N=0\).

Here is a derivation retaining that boundary. The bosonic site relations telescope to

\[
[V,U]=LY,\qquad [V,X]=[a,U]=0,\qquad
[D,M]=LH.
\tag{7}
\]

The stable Whittaker adjoint of multiplication by \(p_1\) is \(L\partial_{p_1}\). Compressing the stable Pieri action to partitions with at most \(N\) rows gives \(D\). In \([D,E]\), the excluded vertical strip adds row \(N+1\) and one existing row. A nonlast existing row contributes \((1-H)U\), while the adjacent last row contributes \(X\); removing the new row supplies \(L\). Subtracting this omitted term from the stable commutator \(LM\) gives \(LUH\). Taking the adjoint in the compressed stable Whittaker form gives \([F,M]=LHV\).

For the fourth identity, the stable commutator is

\[
[E^*_{\rm stable},E]=LMD+L.
\]

This also follows directly from
\(E=(p_1^2-p_2)/2\) and
\(E^*_{\rm stable}=L^2\partial_{p_1}^2/2-(1-h^2)\partial_{p_2}\).
The omitted vertical strip has either one or two new rows. Its complete returning contribution is

\[
L A\bigl(U(1-H)+X\bigr)+L(1-H).
\]

Consequently

\[
[F,E]=L\bigl(MD-AM+AHU+H\bigr).
\tag{8}
\]

To simplify (8), use \([V,U]=LY\) and \([a,U]=0\). The finite phase identities are

\[
Xa=(1-hY)(1-\Pi_0),\qquad
[A,M]=(1-hY)\Pi_0,\qquad
H\Pi_0=\Pi_0,
\quad \Pi_0=\mathbf1_{\nu_N=0}.
\]

They reduce (8) to \(LH(UV+Y)\), including its bottom-zero term. The remaining four identities in (6) follow algebraically from the first four, \(C=M^2-LE\), and \(J=D^2-LF\). For example,

\[
[F,C]=[F,M^2]-L[F,E]=LcMHV,
\]

\[
[J,C]=[D^2,C]-L[F,C]=Lc^2MHD+L^2cH^2.
\]

Thus no new endpoint or source-order calculation is needed to determine these degree-two commutators.

## Full normal ordering

Let \(Q_{N,r}=[q^2]\mathcal F_{N,r}\). Define the degree-\(r\) operator

\[
\begin{aligned}
\mathcal X_r={}&(C^*C+LcE^*E)M^r-M^rCJ-LcM^rEF\\
&-cAM^{r+2}D+cM^{r+2}D^2.
\end{aligned}
\tag{9}
\]

Then the complete two-module thermal coefficient is exactly

\[
\boxed{
L^{2r+2}c\,Q_{N,r}=\tau(A^r\mathcal X_r).
}
\tag{10}
\]

For example, thermal conjugation and cyclicity give

\[
u^2\tau(A^rC^*CM^r)=\tau(A^rM^rCJ),
\]

\[
u(1-u)\tau(A^{r+2}M^{r+2})
=\tau\!\left(A^r(AM^{r+2}D-M^{r+2}D^2)\right).
\]

Applying these to the exact combined initial-module formula proves (10). All determinant-layer corrections are now encoded in \(D,F,J\) and \(T\).

For an equivalent commutator form, put

\[
\Delta_E=E^*-F,\qquad \Delta_C=C^*-J.
\]

Then

\[
\begin{aligned}
\mathcal X_r={}&[J,M^r]C+M^r[J,C]+\Delta_CM^rC\\
&+Lc\left([F,M^r]E+M^r[F,E]+\Delta_EM^rE\right)\\
&-c\left([D,M^{r+2}]+\delta M^{r+2}\right)D.
\end{aligned}
\tag{11}
\]

The remaining thermal defects have exact local expressions

\[
\boxed{
\Delta_E=\frac{V\delta-h\delta V}{L},\qquad
\Delta_C=c\delta V+\delta a+d\delta.
}
\tag{12}
\]

The first follows from the vertical strip containing the last two adjacent rows; the second follows from \(C^*-J=A^2-D^2-L\Delta_E\). Both use the actual phase operator \(a\), which vanishes at bottom part zero.

In particular, the entire defect combination in \(\mathcal X_r/c\) simplifies to

\[
\begin{aligned}
&\frac{\Delta_CM^rC}{c}+L\Delta_EM^rE-\delta M^{r+2}D\\
&\quad=L\delta\sum_{i=0}^{r+1}M^iYM^{r+1-i}
+[V,\delta]M^rE-\delta M^{r+2}d
+\frac{\delta a+d\delta}{c}M^rC.
\end{aligned}
\tag{13}
\]

Here \([V,M]=LY\) has been used. This cancellation removes the two separate mixed \(E\)-terms, but it leaves a signed bottom-current term. The obstruction below shows why a positivity argument for each bath separately cannot finish this comparison.

## Negative bath family at every source order

The operator in (9) contains no \(u\). Thus (10) gives an exact complete-bath expansion

\[
Q_{N,r}(u,h)=\sum_{\ell(\nu)\le N}u^{|\nu|}\mathcal W_{\nu,r}(h),
\qquad
\mathcal W_{\nu,r}
=\frac{(A^r\mathcal X_r)_{\nu\nu}}
{L^{2r+2}c(h;h)_{\nu_N}}.
\tag{14}
\]

**Local obstruction.** Fix \(N\ge2\), \(r\ge1\), and \(b\ge2\). Let \(\nu_N=b\), and suppose every other gap satisfies

\[
\nu_i-\nu_{i+1}\ge b+2r+4
\qquad(1\le i<N).
\tag{15}
\]

Then

\[
\boxed{
[h^j]\mathcal W_{\nu,r}=0\quad(0\le j<b-1),\qquad
[h^{b-1}]\mathcal W_{\nu,r}=-K_{N,r}<0,
}
\tag{16}
\]

where the positive integer is

\[
\boxed{
K_{N,r}=\operatorname{CT}_{z_1,\ldots,z_N}
\left(\sum_i z_i^{-1}\right)^r
e_2(z)\left(\sum_i z_i\right)^r z_N^{-2}.
}
\tag{17}
\]

This includes the complete determinant factor \((h;h)_b^{-1}\) and the requested source normalization. It is a family of exact coefficients derived below, not a finite coefficient scan.

To prove it, every word in \(A^r\mathcal X_r\) has at most \(2r+4\) elementary box moves. Under (15), each factor involving a nonbottom gap contributes only from degree \(h^b\) onward. Through degree \(h^{b-1}\), these factors may therefore be replaced by one. No top ordering boundary is encountered. The right-hand current word lowers the bottom at most twice, so \(b\ge2\) also retains all relevant bottom paths. A diagonal returning source path cannot lower the bottom below its final value \(b\).

In this exact low-degree reduction, use commuting Laurent shifts

\[
\mathsf M=\sum_i z_i,\qquad
\mathsf A=\sum_i z_i^{-1},\qquad
\mathsf E=e_2(z),\qquad a=z_N^{-1}.
\]

The only remaining noncommuting diagonal is \(H\), with \(Ha=h^{-1}aH\). Let \(\mathsf A_0=\sum_{i<N}z_i^{-1}\). Then

\[
D=\mathsf A-aH,\qquad
F=e_2(z^{-1})-aH\mathsf A_0.
\tag{18}
\]

Substitute (18) into (9). The terms independent of \(H\) cancel. The terms linear in \(a\mathsf A_0H\) also cancel, leaving the exact reduced expression

\[
\boxed{
\mathcal X_r
=-\frac{Lc}{h}\,\mathsf E\mathsf M^r a^2H
+\frac1h(h\mathsf M^2+L\mathsf E)\mathsf M^r a^2H^2.
}
\tag{19}
\]

Equation (19) is an identity in the reduced shift algebra; its use under (15) is valid through the specified geometric degree. The second term starts at degree \(h^{2b-1}\). Taking the diagonal coefficient after multiplying by \(\mathsf A^r\) therefore gives

\[
(A^r\mathcal X_r)_{\nu\nu}
=-LcK_{N,r}h^{b-1}+O(h^b).
\tag{20}
\]

Both \((h;h)_b^{-1}\) and \(L^{-2r-2}c^{-1}\) have constant coefficient one. Dividing (20) by the denominator in (14) proves (16).

Every Laurent monomial contributing to (17) has a nonnegative integer coefficient. For each \(j<N\), choose \(z_jz_N\) from \(e_2\), \(z_Nz_j^{r-1}\) from \(\mathsf M^r\), and \(z_j^{-r}\) from \(\mathsf A^r\). This alone contributes \(r(N-1)>0\). In particular,

\[
K_{N,1}=N-1,
\qquad
K_{2,r}=\binom{2r}{r-1}.
\tag{21}
\]

The second identity follows from
\((z_1^{-1}+z_2^{-1})^r=(z_1+z_2)^r/(z_1z_2)^r\) and one binomial coefficient extraction.

## Consequence for the remaining comparison

Equations (6), (10)--(13) retain arbitrary rank, every source order, and the complete determinant layer. They replace separate thermal-defect estimates by a fixed current algebra and explicit bottom operators. This is useful exact structure for a further grouping.

However, (16) rules out coefficientwise positivity of the individual summands in the resulting full thermal-bath expansion. The obstruction persists after both initial second-thermal modules have been combined and after the full determinant correction has been absorbed by conjugation. It is stronger than merely observing a negative matrix entry that cannot enter a source trace: (16) is the actual diagonal contribution after the entire source word closes.

A proof through this representation must therefore group distinct partitions of the same remaining thermal size, or give a trace-level injection involving their bottom occupations and top gaps. Positivity of the commutators in a stronger entrywise normalization, or a positive local two-layer matrix considered at one bath partition, cannot by itself supply that step. No absolute-value replacement is made here.

The negative summands in (14) do not imply a negative coefficient after summing all \(\nu\) of the same size. They do not affect the established rank-two second thermal row, the proved endpoint-cone families, or the complete all-rank source-order results. The all-source, all-rank second thermal theorem and the full packet remain open in this route.
