# Second thermal boundary current

Date: 2026-10-23. Batch 35. The complete second thermal coefficient has an exact boundary-current expression at every rank and source order. It combines the two initial thermal modules before source propagation and retains every determinant-layer correction. The resulting formula isolates one signed boundary combination; it does not prove the remaining all-rank, all-source positivity conjecture. In particular, the already proved rank-two second thermal row is not rederived here.

## Combined initial current

Use the Whittaker gap representation and full thermal operator from [the first thermal theorem](ward-native-first-thermal-coefficient-31.md). Write

\[
L=1-h,\qquad c=1+h,\qquad
T|\nu\rangle=\frac{u^{|\nu|}}{(h;h)_{\nu_N}}|\nu\rangle.
\]

Let \(M=M_{p_1}\), \(A=M^*\), and set

\[
E=M_{e_2},\qquad C=M_{P_{(2)}(\cdot;h,0)}=M^2-LE.
\tag{1}
\]

The star on an operator in this note denotes the finite Whittaker adjoint, not the signed symmetric-function pairing. Thus \(C^*=A^2-LE^*\). Multiplication operators commute with one another, and their adjoints commute with one another.

For the actual normalized packet put

\[
Q_{N,r}:=[q^2]\mathcal F_{N,r},\qquad
V_r(G):=\operatorname{Tr}(TA^rG^*GM^r),\qquad
S_s:=\operatorname{Tr}(TA^sM^s).
\]

The complete order-two Cauchy quotient is

\[
\boxed{
L^{2r}Q_{N,r}
=(1-u^2)\left(\frac{V_r(C)}{L^2c}+\frac{V_r(E)}L\right)
-\frac{u(1-u)}{L^2}S_{r+2}.
}
\tag{2}
\]

This is the two-initial-module identity of the linked first-thermal note. Expanding \(M^2=C+LE\) gives its exact two-component form

\[
\begin{aligned}
L^{2r}Q_{N,r}
=(1-u)\operatorname{Tr}\!\Bigg(TA^r\Bigg[
&\frac{1-hu}{L^2c}C^*C
+\frac{1+hu}{L}E^*E\\
&-\frac uL(C^*E+E^*C)
\Bigg]M^r\Bigg).
\end{aligned}
\tag{3}
\]

The determinant of the scalar matrix inside (3) is

\[
\frac{1-u^2}{L^3c}.
\tag{4}
\]

Equations (3)--(4) retain the mixed term. Real positive definiteness for parameters in \((0,1)\) does not imply formal coefficient positivity. In particular, diagonalizing this matrix or replacing its mixed term by a norm bound would not settle the packet.

## Full thermal defect

Let \(G\) be one of \(M,C,E\), and let \(d\) be its homogeneous degree. Define the exact thermal defect by its matrix entries:

\[
(K_G)_{\lambda\nu}
=\left(\frac{(h;h)_{\nu_N}}{(h;h)_{\lambda_N}}-1\right)G_{\lambda\nu}.
\tag{5}
\]

An entry can be nonzero only if \(\lambda_N>\nu_N\). No determinant layer has been deleted. Direct comparison of the diagonal weights gives

\[
\boxed{TG=u^d(G+K_G)T.}
\tag{6}
\]

For \(G=M\), this is the known identity with
\(K_M=M_{\rm last}h^{\mathsf n_N+1}/(1-h^{\mathsf n_N+1})\).
For the degree-two currents, (5) automatically includes a possible increase of two in the bottom part for \(C\), and an increase of one for \(E\).

The map \(G\mapsto G+K_G\) is multiplicative on homogeneous multiplication operators. Consequently

\[
\boxed{
K_C=MK_M+K_MM+K_M^2-LK_E.
}
\tag{7}
\]

This follows from (1) and (6), or directly from the bottom-part ratios. The subtraction in (7) should not be replaced by an entrywise bound: the complete left side is the actual row-current defect.

For any such \(G\), cyclicity and (6) give the complete Ward identity

\[
\boxed{
(1-u^d)V_r(G)
=\operatorname{Tr}\!\left(T[A^rG^*,G]M^r\right)
+u^d\operatorname{Tr}\!\left(K_GT A^rG^*M^r\right).
}
\tag{8}
\]

Indeed, move the rightmost \(G\) past \(A^rG^*\), and then move the resulting leftmost multiplication operator past \(T\). Since \(G\) commutes with \(M^r\), the term without \(K_G\) is precisely \(u^dV_r(G)\). The same argument gives

\[
(1-u)S_{r+2}
=\operatorname{Tr}\!\left(T[A^{r+2},M]M^{r+1}\right)
+u\operatorname{Tr}\!\left(K_MT A^{r+2}M^{r+1}\right).
\tag{9}
\]

## Complete boundary formula

Combining (2), (8), and (9) yields

\[
\boxed{
L^{2r+2}c\,Q_{N,r}=\mathfrak B_{N,r}+u^2\mathfrak D_{N,r},
}
\tag{10}
\]

where

\[
\begin{aligned}
\mathfrak B_{N,r}={}&
\operatorname{Tr}\!\left(T[A^rC^*,C]M^r\right)
+Lc\operatorname{Tr}\!\left(T[A^rE^*,E]M^r\right)\\
&-uc\operatorname{Tr}\!\left(T[A^{r+2},M]M^{r+1}\right),
\end{aligned}
\tag{11}
\]

\[
\begin{aligned}
\mathfrak D_{N,r}={}&
\operatorname{Tr}\!\left(K_CT A^rC^*M^r\right)
+Lc\operatorname{Tr}\!\left(K_ET A^rE^*M^r\right)\\
&-c\operatorname{Tr}\!\left(K_MT A^{r+2}M^{r+1}\right).
\end{aligned}
\tag{12}
\]

There is no remaining unrestricted bulk norm in (10). Every term is either a boundary commutator or a determinant-layer defect. Both terms in each positive-current sum are retained before the subtraction is taken.

The source dependence in (11) can be expanded without any endpoint enumeration. Put

\[
B=[A,M],\qquad R_C=[A,C],\qquad R_E=[A,E].
\]

Then

\[
\begin{aligned}
[A^rC^*,C]
&=A^r[C^*,C]
+\sum_{j=0}^{r-1}A^{r-1-j}R_CA^jC^*,\\
[A^rE^*,E]
&=A^r[E^*,E]
+\sum_{j=0}^{r-1}A^{r-1-j}R_EA^jE^*,\\
[A^{r+2},M]
&=\sum_{j=0}^{r+1}A^{r+1-j}BA^j.
\end{aligned}
\tag{13}
\]

Empty sums are zero. The already established local current formulas are

\[
\begin{aligned}
B&=(1-h^{\mathsf n_{N-1}+1})\Pi_0,\\
R_C&=(cM_{\rm nonlast}+M_{\rm last})B,\\
R_E&=M_{\rm nonlast}B
+M_{N-1}h^{\mathsf n_{N-1}+1}\Pi_0,
\qquad \Pi_0=\mathbf1_{\mathsf n_N=0}.
\end{aligned}
\tag{14}
\]

Thus the only new primitive commutators in (13) are \([C^*,C]\) and \([E^*,E]\); all source orders use the same two primitives. Their explicit two-layer form is given below. This is a uniform closure problem, rather than a new coefficient slice.

## Boundary support and normalization gap

The support statement has a direct Laurent interpretation. Extend the Whittaker basis to integer signatures and let \(P\) project to signatures with nonnegative bottom part. For polynomial multiplication operators \(F,G\), multiplication preserves the range of \(P\), while their Laurent adjoints can leave it. Since the unrestricted Laurent multiplication operators commute,

\[
\boxed{
[F^*,G]=P\widehat G(1-P)\widehat F^{\,*}P.
}
\tag{15}
\]

For \(F=C\), the intermediate bottom part can only be \(-1\) or \(-2\); for \(F=E\), it can only be \(-1\). Therefore the two primitive commutators in (13) are determined entirely by one- and two-step excursions through the bottom boundary. In particular, \([C^*,C]\) can start only at bottom part zero or one, and \([E^*,E]\) can start only at bottom part zero.

## Explicit two-layer current

Set \(m=N-1\), and write a boundary partition as \((\mu,b)\), where \(\mu\) has \(m\) rows and \(b=0\) or \(1\). Let \(n=\mu_m\), so the two boundary spaces are

\[
\mathcal H_0=\operatorname{span}\{\mu:n\ge0\},\qquad
\mathcal H_1=\operatorname{span}\{\mu:n\ge1\}.
\]

On the top rows let \(U\) be rank-\(m\) Whittaker multiplication by \(p_1\), and write \(U=U_{\rm nonlast}+U_{\rm last}\). Thus an addition to top row \(i\) has coefficient one for \(i=1\), and \(1-h^{\mu_{i-1}-\mu_i}\) otherwise. Define two lowering operators by

\[
\begin{array}{c|c|c}
\text{removed row}&V&\widetilde A\\ \hline
i<m&1-h^{\mu_i-\mu_{i+1}}&1-h^{\mu_i-\mu_{i+1}}\\
i=m&1-h^n&1
\end{array}
\tag{17}
\]

The last removal in \(\widetilde A\) is allowed to take \(n=0\) to \(-1\). This temporary Laurent state is necessary. In contrast, \(V\) preserves the top polynomial chamber. Let

\[
\beta=1-h^{n+1},\qquad
\gamma=1-h^n,\qquad
\delta=1-h^{n+2},\qquad
\Omega=\beta\gamma,
\tag{18}
\]

denote diagonal operators, and put

\[
J=U_{\rm nonlast}\beta+U_{\rm last}.
\tag{19}
\]

Products below act from right to left, so the diagonal factors are evaluated at the indicated intermediate top partition. The exact primitive blocks are

\[
\boxed{
[E^*,E]\big|_{\mathcal H_0\oplus\mathcal H_1}
=\begin{pmatrix}J\widetilde A&0\\0&0\end{pmatrix},
}
\tag{20}
\]

\[
\boxed{
[C^*,C]\big|_{\mathcal H_0\oplus\mathcal H_1}
=\begin{pmatrix}
c^2U\beta V+\delta\beta&cU\beta\\
c\Omega V&\Omega
\end{pmatrix}.
}
\tag{21}
\]

All other bottom-part blocks vanish. The output restrictions to \(\mathcal H_0\) and \(\mathcal H_1\) are automatic: \(\Omega\) vanishes at \(n=0\), and \(V\) cannot lower the top last row below zero. In (20), if \(\widetilde A\) reaches \(n=-1\), the nonlast return term vanishes because \(\beta=0\); \(U_{\rm last}\) returns that state to \(n=0\).

Here is a direct derivation, valid at every rank. A vertical two-strip lowering leaves the full polynomial chamber only by removing the bottom row and one top row from bottom part zero. The corresponding top lowering coefficient is precisely \(\widetilde A\). To return, adding the bottom row and a nonlast top row has coefficient \(U_{\rm nonlast}\beta\); adding the last top row together with the bottom row is a single vertical block and has coefficient \(U_{\rm last}\). This proves (20).

For the row current \(C^*=A^2-LE^*\), a move from bottom part zero to \(-1\) also removes one top row. Summing the two orders in \(A^2\) and subtracting the vertical-strip term gives \(cV\). This includes adjacent top and bottom rows: their two factors give

\[
(1-h^n)+(1-h^{n+1})-L=c(1-h^n).
\tag{22}
\]

Removing the bottom row twice has coefficient one, and leaves the chamber when the initial bottom part is zero or one. Conversely, a return from bottom part \(-1\) by adding one top row and one bottom row has coefficient \(cU\beta\); a return by two bottom additions has coefficient \(\Omega\). From bottom part \(-2\), the only return consists of two bottom additions, with coefficient \(\delta\beta\). Composing these outgoing and returning maps gives (21).

The row-current block also has the exact factorization

\[
\begin{pmatrix}
c^2U\beta V+\delta\beta&cU\beta\\
c\Omega V&\Omega
\end{pmatrix}
=\begin{pmatrix}cU\beta\\\Omega\end{pmatrix}
\begin{pmatrix}cV&1\end{pmatrix}
+\begin{pmatrix}\delta\beta&0\\0&0\end{pmatrix}.
\tag{23}
\]

These are operator identities, not assertions that the displayed entries are coefficientwise positive before normalization. They explicitly supply both primitive currents in (13), including their off-diagonal bottom-layer blocks. Consequently, (10)--(14) together with (17)--(23) are a closed formula for the complete boundary comparison at all ranks and all source orders.

## Remaining comparison

This observation does not establish the sign of (10). The Whittaker Pieri matrices \(M/L,A/L,C/L^2,C^*/L^2,E/L^2,E^*/L^2\) have coefficientwise nonnegative entries; the degree-two assertion follows from the horizontal and vertical Pieri factors, including the finite adjoint boundary. Their corresponding thermal defects inherit this property from (5). However, these coarse denominators are stronger than the powers available term by term in (10). For example, \(E/L\) need not be entrywise positive when the vertical strip has two separate blocks. The same geometric-factor issue occurs when attempting to infer positivity directly from the excursion formula (15).

The first-thermal commutator identity supplies one extra cancellation of \(1-h\). Formula (10) exposes the additional cancellation needed at thermal degree two, including its \(-uc\) boundary term and the matching determinant correction in (12). Positivity of the two norms separately, or positivity of individual Laurent path weights after extra division by \(1-h\), is insufficient.

All traces and identities above are formal degreewise identities: prescribed thermal degree bounds the initial partition, and the source word and current excursions have fixed finite lengths. No infinite cyclic trace operation requires an analytic convergence assumption.

At rank one the scalar calculation is already complete:

\[
Q_{1,r}
=\frac1{(1-h)^{2r}(h;h)_2(uh^2;h)_\infty}
\in\mathbb Z_{\ge0}[[h,u]].
\tag{24}
\]

For higher rank, (10)--(23) reduce the all-source second thermal question to an explicit combined one- and two-step boundary comparison with full determinant defects. They do not yet prove that comparison positive, do not establish positivity for all endpoints, and do not settle the full packet conjecture.
