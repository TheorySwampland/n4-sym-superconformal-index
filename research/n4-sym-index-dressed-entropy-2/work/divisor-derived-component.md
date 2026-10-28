# An exactly cancelling component inside the derived divisor

Date: 2026-10-28. Tenth analytic batch. Status: full-current odd action, finite internal cancellation, and a nonemptiness argument by filtered block lifting, awaiting independent review. The entry and ninth continuation were read in full. No report edit, commit, numerical scan, or delegation was used.

The complete derived channel for \(E=\operatorname{Tr}(X^2Y)\) contains a further finite-graded subquotient whose signed coefficient is exactly zero at every original charge. Its ordinary-dimension rates equal those of the scalar-regular part from which it is cut. The remaining signed character is carried by two explicit actual modules: one is torsion under a pure \(X\)-scalar polynomial, and the other is annihilated by a product containing \(\operatorname{Tr}(XY)\).

The cancellation acts on both homology endpoints of the derived quotient, including its multiplication annihilator. It uses a new quadratic odd action and an even derivation tangent to the original divisor. A block-lifting argument shows that the paired subquotient is nonzero for sufficiently large rank inside the actual collision/normal construction. This is only nonemptiness: the lift and its denominator clearing do not provide a quadratic-charge witness at either unresolved target. The residual entropy and the retained segment entropy remain unevaluated.

## Complete channel and notation

Let \(M_N\) be either of the actual collision/normal ideals used in [divisor-localized-entropy.md](divisor-localized-entropy.md): the small-charge ideal with cuts \((N/1024,N^2/1024,N^2/1024)\), or the benchmark ideal with cuts \((N/14,N^2/24,N^2/10)\). All formulas below also hold for any ideal formed by the same Levi restriction kernels and complete normal-order images.

Write

\[
X=X_1,\qquad Y=X_2,\qquad Z=X_3,\qquad
P_r=\operatorname{Tr}X^r,
\]
\[
g=P_2,\qquad E=\operatorname{Tr}(X^2Y),\qquad
H=\operatorname{Tr}(XY),\qquad
W=P_4-\frac{g^2}{N}.
\tag{1}
\]

Scalar traces without an argument refer to zero derivative order. For a matrix \(A\), put \(A^0=A-\operatorname{Tr}(A)I/N\).

Use the global fine-positive sector and the full odd action of [scalar-divisor-spectral-bound.md](scalar-divisor-spectral-bound.md):

\[
M_N^+=(M_N)_{\nu>0},\qquad \nu=n_1+n_3,
\qquad K_N=\ker(\delta:M_N^+\to M_N^+),
\tag{2}
\]

where

\[
\delta\Psi_{12}=X,\qquad
\delta\Psi_{23}=-Z,\qquad
\delta F=2\Psi_{13},
\tag{3}
\]

and the remaining generating fields are annihilated. The original channel is the complete two-term complex

\[
\mathbf D_E(K_N)
=\bigl[\Pi K_N\langle\mu\rangle\xrightarrow{\ E\ }K_N\bigr],
\qquad \mu=(2,1,0,0).
\tag{4}
\]

Let \(V_N\) denote its total homology with total physical parity:

\[
V_N=(K_N/EK_N)\oplus
\Pi\operatorname{Ann}_{K_N}(E)\langle\mu\rangle.
\tag{5}
\]

Both summands in (5) are retained. Multiplication by \(E\) annihilates \(V_N\), and every original charge piece is finite. Its supercharacter is exactly the completed divisor coefficient array \(A_N\) used in the finite inverse segment.

## Quadratic odd action

Define an odd derivation \(\delta_2\) on every coefficient of the generating fields by

\[
\boxed{
\begin{aligned}
\delta_2\Psi_{12}(z)&=(X(z)^2)^0,\\
\delta_2\Psi_{23}(z)&=-\bigl(X(z)Z(z)+Z(z)X(z)\bigr)^0,\\
\delta_2F(z)&=2\bigl(X(z)\Psi_{13}(z)+\Psi_{13}(z)X(z)\bigr)^0,
\end{aligned}}
\tag{6}
\]

with zero action on \(X,Y,Z,\Psi_{13}\), and \(\lambda\). Products in (6) are full generating-field products, including their convolution in both derivative orders.

For the full differential, including positive-current gauge terms,

\[
\boxed{
\{Q,\delta_2\}=0,\qquad
\delta_2^2=0,\qquad
\{\delta,\delta_2\}=0.}
\tag{7}
\]

Here is the nontrivial generator check. Omitting only the gauge terms while writing the check,

\[
QF=[X,\Psi_{23}]-[Y,\Psi_{13}]+[Z,\Psi_{12}],
\]

so

\[
\delta_2(QF)=-2[X^2,Z],\qquad
Q(\delta_2F)=2\{X,[X,Z]\}=2[X^2,Z].
\]

The other checks use that \(\delta_2\) annihilates every scalar and \(\Psi_{13}\). Trace subtractions disappear from commutators. Gauge terms cancel because (6) is an odd gauge-equivariant derivation and \(\delta_2\lambda=0\). The two remaining identities in (7) follow directly on the generators.

The original charge shift of \(\delta_2\) is

\[
\eta=(1,-1,0,0).
\tag{8}
\]

It raises \(\nu\) by one and preserves physical grade. Thus it preserves the positive sector in (2), and its anticommutation with \(\delta\) makes it an action on \(K_N\).

Every replacement in (6) preserves a Levi restriction and every off-block ideal power. For an off-block matrix entry, every product term has at least one off-block factor. Its action therefore preserves the actual collision kernel and the image of every complete normal ideal. Since \(\delta_2E=0\), it also acts on (4) and on both summands of (5). On the odd Koszul generator it acts by zero, with the usual graded sign on its product with a coefficient. No annihilator term is removed in passing to \(V_N\).

## Two equal-charge multipliers

The zero-mode odd classes

\[
O_1=\operatorname{Tr}(\Psi_{12}X),\qquad
O_2=\operatorname{Tr}(\Psi_{12}X^2)
\]

are \(Q\)-closed. Define

\[
\boxed{
T=gO_2-P_3O_1,\qquad
D=gW-P_3^2,\qquad
B=g^2H.}
\tag{9}
\]

The even \(B\) and odd \(T\) have the same original charge

\[
\omega=(5,1,0,0).
\tag{10}
\]

They preserve (4). Indeed,

\[
\delta O_1=g,\qquad \delta O_2=P_3,
\qquad \delta T=0,
\]

and

\[
\delta_2O_1=P_3,\qquad
\delta_2O_2=P_4-g^2/N=W.
\]

Consequently, as actual operators on the entire \(V_N\),

\[
\boxed{
\delta_2T=D,\qquad
\{\delta_2,m_T\}=m_D,\qquad
\delta_2 B=0.}
\tag{11}
\]

The polynomial \(D\) has weight \(x_1^6\). It is the Gram determinant of \(X\) and \((X^2)^0\) for the trace form:

\[
D=\det\begin{pmatrix}g&P_3\\P_3&W\end{pmatrix}.
\tag{12}
\]

This identity is used algebraically over \(\mathbb C\); no positivity of the trace form on the physical cohomology is assumed.

## Tangent regularity on the derived quotient

Define an even generating-field derivation \(\nabla_\top\) by

\[
\begin{aligned}
\nabla_\top Y(z)
&=W X(z)-P_3(X(z)^2)^0,\\
\nabla_\top\Psi_{23}(z)
&=W\Psi_{13}(z)
-P_3\bigl(X(z)\Psi_{13}(z)+\Psi_{13}(z)X(z)\bigr)^0,
\end{aligned}
\tag{13}
\]

with zero action on the other generating fields. Here \(W,P_3\) are the closed zero-mode scalars in (1). This is \(W\) times the linear shear \(Y\mapsto X\), minus \(P_3\) times the complete quadratic derivation from [collision-parity-module.md](collision-parity-module.md).

The full generator identities give

\[
[Q,\nabla_\top]=0,\qquad
[\delta,\nabla_\top]=[\delta_2,\nabla_\top]=0.
\tag{14}
\]

The derivation is locally nilpotent: each application decreases the number of \(Y\) and \(\Psi_{23}\) coefficient factors. It preserves the collision and normal ideals by the same block-product argument used for (6). Most importantly,

\[
\boxed{
\nabla_\top E=WP_3-P_3W=0,\qquad
\nabla_\top H=D,\qquad
\nabla_\top B=g^2D,\qquad
\nabla_\top(gD)=0.}
\tag{15}
\]

Thus \(\nabla_\top\) acts on both homologies of the original \(E\)-quotient. This tangency distinguishes the argument from a derivation that establishes regularity only before taking that quotient.

It follows that \(B\) is a nonzerodivisor on \(V_N[(gD)^{-1}]\). If \(Bv=0\) and \(v\ne0\), choose the largest \(r\) with \(\nabla_\top^rv\ne0\). Applying \(\nabla_\top^{r+1}\) yields

\[
0=(r+1)g^2D\,\nabla_\top^rv,
\]

which is impossible there. Localization leaves local nilpotence intact because \(\nabla_\top(gD)=0\). This argument includes nilpotent module thickness and the annihilator endpoint in (5).

## Finite internal cancellation

Return to ordinary finite charge spaces and put

\[
\mathcal T_N=\operatorname{Tor}_{gD}V_N,
\qquad \overline V_N=V_N/\mathcal T_N,
\qquad L_N=\ker(\delta_2:\overline V_N\to\overline V_N).
\tag{16}
\]

Both actions preserve the torsion submodule. The quotient embeds in \(V_N[(gD)^{-1}]\), so multiplication by \(D\) and \(B\) is injective on it. Equation (11) implies that multiplication by \(T\) is injective on \(L_N\), and

\[
BL_N\cap TL_N=0.
\]

Indeed, applying \(\delta_2\) to \(B\ell_1=T\ell_2\) gives \(D\ell_2=0\), followed by \(B\ell_1=0\). Hence

\[
\boxed{
\mathcal P_N=BL_N\oplus TL_N\subset\overline V_N,
\qquad \operatorname{sch}\mathcal P_N=0.}
\tag{17}
\]

The two summands are copies of the same actual finite-graded supervector space, shifted by the same charge (10), with opposite parity. Thus the vanishing in (17) is coefficientwise in the original four-charge lattice. It is not the vanishing of a localized Euler series.

Let \(\mathcal R_N=\overline V_N/\mathcal P_N\). The identity

\[
BDv=B\delta_2(Tv)+T(B\delta_2v)
\]

shows that

\[
\boxed{
E\mathcal T_N=E\mathcal R_N=0,\qquad
BD\mathcal R_N=0,\qquad
\operatorname{sch}V_N
=\operatorname{sch}\mathcal T_N+\operatorname{sch}\mathcal R_N.}
\tag{18}
\]

The first residual is elementwise \(gD\)-torsion, with no uniform exponent asserted. The second is annihilated at first order by \(BD=g^2HD\). On the scalar-open set \(gD\ne0\), its remaining support is therefore \(E=H=0\). All Tor and annihilator terms have been retained in the two actual modules of (18).

The cancelling part retains the full ordinary-dimension exponent of the regular quotient. For each charge \(a\),

\[
v\longmapsto\bigl(\delta_2(Tv),\delta_2v\bigr)
\]

is an injection

\[
\overline V_{N,a}\hookrightarrow
L_{N,a+(6,0,0,0)}\oplus L_{N,a+\eta}.
\tag{19}
\]

If both entries vanish, (11) gives \(Dv=0\). Conversely \(L_N\subset\overline V_N\), and \(\dim\mathcal P_{N,a}=2\dim L_{N,a-\omega}\). The fixed charge shifts prove equality of both original local ordinary-dimension rates of \(\mathcal P_N\) and \(\overline V_N\). Their signed rates behave differently: the signed local rates and every complete signed Gaussian rate of \(\mathcal P_N\) are exactly zero, by (17) and the added-one convention.

## Filtered block lifting

The following finite-filtration observation supplies nonemptiness for the actual retained ideal, rather than for a Cartan-visible example.

Take \(m=N-2\) and the ordered spectral factorization \(\lambda=(m,1,1)\). On the cross-resultant chart, [torsion-finite-stratum.md](torsion-finite-stratum.md) gives

\[
H_N\otimes_{R_N}B_\lambda
\cong H_{\mathfrak l_\lambda}[\Delta_\lambda^{-1}]
\cong\bigl(H_m\otimes C_{\mathfrak z}\bigr)[\Delta_\lambda^{-1}],
\tag{20}
\]

where \(\dim\mathfrak z=2\), and its full central cochain algebra is free, with zero internal differential. Neither derivative towers nor current modes are truncated.

There is also compatibility with the common normal ideal in the direction needed here. Suppose a rank-\(m\) closed representative belongs to every normal ideal power associated with Levi dimension at most \(d_m\), to order greater than \(R_m\). If

\[
d_m\ge d_N,\qquad R_m\ge R_N,
\tag{21}
\]

then its product with any central cochain has a closed lift through (20) belonging to the rank-\(N\) common normal ideal with parameters \((d_N,R_N)\).

Here is the common-ideal argument. Work first at fixed transverse degree, so that only finitely many positive-degree generators occur and the perturbation filtration has finite length. The spectral comparison has one equivariant quasi-inverse obtained by contraction of the four complete inter-block pairs followed by finite homological perturbation. Its coefficients are spectral projectors and inverse Sylvester operators; all are regular after \(\Delta_\lambda\) is inverted.

Fix any allowed rank-\(N\) Levi partition \(\pi\). To test membership in its normal ideal power, work in the finite jet algebra along that Levi locus inside the spectral chart. Spectral projectors modulo the normal ideal preserve every \(\pi\)-block. A frame adapted to their images refines the Levi into intersections with the three spectral blocks. In the rank-\(m\) block, the resulting partition \(\pi_m\) has

\[
\dim\mathfrak l_{\pi_m}\le\dim\mathfrak l_\pi\le d_N\le d_m.
\tag{22}
\]

The zeroth-order inclusion of the rank-\(m\) representative therefore lies in the \((R_N+1)\)-st normal power. The finite contraction and perturbation preserve this power. In detail, an off-\(\pi\)-block target of a linear pair is replaced by an off-\(\pi\)-block source; any correction using an internal source has a coefficient vanishing modulo the normal ideal, because the projector and Sylvester inverse preserve the \(\pi\)-blocks at zeroth order. The normal factor removed by the homotopy's derivative is consequently restored by its coefficient or by its paired source. The inter-block letter-counting operator preserves the same ideal powers by this block argument. On a fixed transverse-degree piece its positive eigenvalues range over a finite set of integers, so its inverse on the positive part, with zero on its kernel, is a polynomial in that counting operator. The normalization of the contracting homotopy therefore preserves the ideal powers as well. Thus the full homotopy preserves every normal ideal power. The nonlinear differential also preserves those powers, so every finite perturbation term does.

The quasi-inverse is fixed before choosing \(\pi\); equivariance permits the adapted-frame calculation for each partition without changing that map. It therefore preserves the intersection of all the required powers before cohomology is taken. This avoids the invalid inference that an injection of common quotient complexes must be injective on their cohomology.

These ideal tests may equivalently be made in formal completions along the Levi locus. At the fixed transverse cutoff the rings are Noetherian; local completion is faithfully flat, and only the finite jet order \(R_N\) is being tested. No completed Euler character is taken. Flat scalar base change commutes with the finite intersection of kernel ideals. This proves (21) in the ordinary localized complex; the complete derivative statement follows degree by degree.

## Nonzero regular support

For the rank-\(m\) seed, take the stronger cuts

\[
M_m^{\rm seed}=\max\{1,\lfloor m/8\rfloor\},\qquad
d_m=m^2/16,\qquad R_m=\lfloor m^2/8\rfloor.
\tag{23}
\]

This actual collision/normal ideal is nonzero for every sufficiently large \(m\). To see this using an existing evaluated region only, use the inherited unequal onset at a sufficiently large fixed \(s\). The general scalar-separated quotient estimate of [scalar-divisor-quotient-pressure.md](scalar-divisor-quotient-pressure.md), with transverse radius \(e^{-1/s}\) and normal marker \(1/400\), bounds its two discarded rates by

\[
\frac94s^2-1,
\qquad
\frac{33}{20}s^2-1+\frac1{399}+\frac34.
\tag{24}
\]

Both are strictly below the inherited signed rate \(S_s\), since \(S_s/s^2\to\pi\sqrt3/2>5/2\). Hence a nonzero class with a representative in (23) exists in each sufficiently large rank. No statement about a new density is used for this seed.

For \(m=N-2\) and sufficiently large \(N\), (23) dominates both rank-\(N\) choices stated above: its collision threshold exceeds theirs, its allowed Levi dimension contains every induced partition in (22), and its normal order is larger. The lift (21) therefore lies in the rank-\(N\) normal-image ideal. Its collision support also lies in the required rank-\(N\) collision locus: adding two scalar spectators and translating block means does not reduce the multiplicity of the joint point carried by the seed. The exact support theorem then places this nonzero localized class in \(M_N\).

It remains nonzero after inverting \(gDW\). Let \(u\) be the central coordinate that translates the two spectators by \(u,-u\), leaving the rank-\(m\) block mean fixed. The leading scalar profile in this coordinate is

\[
\underbrace{0,\ldots,0}_{m\ {\rm entries}},\ u,-u.
\]

Its leading terms are

\[
g=2u^2+\cdots,\qquad
W=\frac{2m}{N}u^4+\cdots,\qquad
D=\frac{4m}{N}u^6+\cdots.
\tag{25}
\]

The cross-resultant likewise has nonzero constant leading coefficient as a polynomial in \(u\). The central cochain algebra is polynomial-free in \(u\); a polynomial with invertible constant leading coefficient is injective on this polynomial extension of any coefficient module. Thus neither the resultant nor \(gDW\) kills the lifted seed. This proves

\[
M_N[(gDW)^{-1}]\ne0
\tag{26}
\]

for sufficiently large rank, with the understanding that nonvanishing is first witnessed on the faithfully flat factorization chart and hence implies nonvanishing of the original localized module.

After inverting \(g\), the positive sector equals the whole module: multiplication by \(g\) sends the fine-zero quotient into positive \(\nu\). A nonzero module with square-zero \(\delta\) has a nonzero kernel. Therefore \(K_N[(gDW)^{-1}]\ne0\).

Finally use the original complete even derivation \(\nabla\) with \(\nabla E=W\), \(\nabla W=0\), and \([\nabla,\delta]=0\). It preserves the collision and normal ideals. After the displayed scalar localization it is still locally nilpotent. Choose a nonzero highest derivative \(k\) of any nonzero element of \(K_N\), so that \(\nabla k=0\). This \(k\) cannot lie in \(EK_N\): if \(k=Ev\), applying one more derivative than the largest nonzero derivative of \(v\) gives a nonzero multiple of \(W\nabla^rv\), contradicting \(\nabla k=0\). Hence

\[
V_N[(gD)^{-1}]\ne0,
\qquad \overline V_N\ne0,
\qquad \mathcal P_N\ne0
\tag{27}
\]

for every sufficiently large rank. The last implication follows because \(\delta_2^2=0\) gives a nonzero kernel on \(\overline V_N\), and both copies in (17) are injective.

This proof uses a non-Cartan rank-\(m\) seed and preserves the actual common normal ideal. A pure scalar or Cartan-visible example would not prove (27).

## Contribution to the finite signed segment

Let \(L\) be any finite inverse length used for the original \(E\)-segment. The current

\[
(1-x_2)\sum_{r=0}^{L-1}X^{r\mu}\operatorname{sch}V_N
\tag{28}
\]

can be formed from finite direct sums of shifted copies of \(V_N\), with the \(-x_2\) copy parity reversed. The corresponding component formed from \(\mathcal P_N\) is an actual subquotient of this finite assembly and has identically zero signed array. Here \(X^{r\mu}\) means a grading shift, not multiplication by \(E^r\) on \(V_N\), which is already annihilated by \(E\). Its local and complete Gaussian signed rates are exactly zero at every intensive charge.

The remaining current is obtained by replacing \(V_N\) in (28) with the two actual residuals in (18). The original endpoint and quotient errors from the ninth batch are unchanged. There is no omission of the derived annihilator, the scalar torsion, or any derivative/current mode.

Nonemptiness (27) is deliberately weaker than a quadratic-charge witness. The finite spectral lift can require growing powers of the cross-resultants; clearing them may move the scalar degree by order \(N^3\) or worse. No useful uniform degree bound is proved here. Consequently this note does not assert a nonzero ordinary population of \(\mathcal P_N\) in either unresolved target window, nor an entropy lower bound for it. What is evaluated is its exact signed cancellation, together with a proof that the actual retained construction does not make this component identically empty. The two residuals in (18), and their completed finite signed segment, remain the open contribution.
