# Parity cancellation in the macroscopic collision kernel

Date: 2026-10-28. Seventh analytic batch. Status: exact translation and cancellation results, with an inherited ordinary-core amplitude used at its recorded evidence status; awaiting independent review. The entry, current report, macroscopic collision geometry, signed-character lower, exterior filtration, and complete BMN character notes were read. No numerical study, report edit, commit, or quantum-survival assumption is used.

The actual retained collision/normal/high-flavor-depth kernel is not parity pure, even at one identical macroscopic flavor highest weight and one identical original four-charge value. Both parity populations there have at least the established ordinary-core exponential size. They also survive intersection with the flavor-invariant kernel of the complete small-centralizer nilpotent-slice restrictions. This gives an exponential lower bound on the absolute cancellation in its Euler characteristic. It does not prove a gap between the unsigned and signed entropy exponents.

There is also a new-density signed-subspace result: injective holomorphic translations transport a complete signed rectangle band into angular-dressed charge densities, preserving its evaluated exponential rate. The complementary cohomology remains uncontrolled, so this is not a lower bound for the full index at those destinations and does not extend the established equality region.

A separate global odd-module construction identifies an exactly cancelling finite subquotient inside the collision/normal ideal. Its ordinary-dimension rate can equal that of the entire scalar-regular part. The remaining signed character is carried by explicit scalar-divisor subquotients, whose entropy is still unknown.

## Actual retained space

Use the complete relative CE cohomology

\[
H_N=H^\bullet\!\left(
\mathfrak{sl}_N[\mathbb C[z_+,z_-]\otimes
\Lambda(\theta_1,\theta_2,\theta_3)],
\mathfrak{sl}_N;\mathbb C\right),
\qquad c_N(a)=\operatorname{sdim}(H_N)_a.
\tag{1}
\]

Every original physical charge piece is finite. The two derivative directions and the full quotient \(pq=x_1x_2x_3\) remain in (1).

Retain the exact benchmark cutoffs of [macroscopic-collision-geometry.md](macroscopic-collision-geometry.md):

\[
M_N=\max\{1,\lfloor N/14\rfloor\},
\qquad
\mathcal P_N=\{\pi:\dim\mathfrak l_\pi\le N^2/24\},
\qquad R_N=\lfloor N^2/10\rfloor,
\]
\[
F_N=C_N\cap\bigcap_{\pi\in\mathcal P_N}J_\pi^{R_N+1},
\qquad
\mathcal J_N=K_{N,>M_N}\cap\operatorname{im}[H(F_N)\to H_N].
\tag{2}
\]

Thus \(\mathcal J_N\) has the actual joint scalar-collision support and extensive normal representatives proved there. For the fixed sufficiently small positive depth fraction \(\delta\) from [signed-character-lower.md](signed-character-lower.md), write

\[
\mathcal J_N^{\rm high}
=P_{>\lfloor\delta N^2\rfloor}\mathcal J_N.
\tag{3}
\]

The new parity statements below concern this same space, not a Cartan-visible substitute or a differently chosen small-rank family.

## Exponential opposite signs inside the fixed kernel

The [weight/parity companion](collision-weight-parity.md) proves that there is a fixed sufficiently large point

\[
\alpha_0=(a_0,a_0,a_0,0),\qquad
S_0=\widehat s_{\mathrm{dress}}(\alpha_0)>0,
\tag{4}
\]

in the inherited ordinary-core region, a fixed integer \(Q\), a constant \(c>0\), and integers \(k_N/N^2\to a_0\), such that every sufficiently large integer rank has offsets \(q_+,q_-\in\{0,\ldots,Q\}\) with

\[
\begin{aligned}
m_{\mathcal J_N^{\rm high}}((k_N+q_+)^3,0)
&\ge cN^{-9}e^{(N^2-1)S_0},\\
m_{\mathcal J_N^{\rm high}}((k_N+q_-)^3,0)
&\le-cN^{-9}e^{(N^2-1)S_0}.
\end{aligned}
\tag{5}
\]

There are two ingredients. First, the already established two-saddle rectangular formula is uniform over any fixed finite set of determinant offsets. Their phases advance by a fixed \(\omega>0\), so finitely many offsets reach neighborhoods of both zero and \(\pi\), with a uniform nonzero cosine margin. Second, the existing ordinary dimension bound on \(H_N/\mathcal J_N\), with the fixed cutoffs (2), lies strictly below \(S_0\) when \(a_0\) is sufficiently large. The same fixed high-depth projection retains all these rectangles.

The amplitude input is inherited from [flavor-asymptotic.md](flavor-asymptotic.md); the finite-offset sign completion and its placement inside the exact fixed-cut kernel are new. This does not move the full-index equality region.

## Injective translation and exact charge alignment

The [translation companion](collision-translation-parity.md) proves directly on the classical complex that both holomorphic translations \(P_+,P_-\) are injective on every nonvacuum cohomology piece. The proof uses projective vector fields on the coefficient algebra, not quantum unitarity.

Their raising/lowering triples obey

\[
[P_\pm,K_\pm]=H_\pm,
\qquad [H_\pm,P_\pm]=2P_\pm,
\qquad [H_\pm,K_\pm]=-2K_\pm,
\]
\[
H_+(a)=a_1+a_2+a_3+2a_4,
\qquad H_-(a)=a_1+a_2+a_3+a_4.
\tag{6}
\]

Both weights are positive at every nonvacuum supported charge. The lowering operators are locally nilpotent because they lower physical grade. A nonzero vector annihilated by a raising operator would generate a finite \(\mathfrak{sl}_2\) string reaching a negative \(H_\pm\) weight, which is impossible. This proves injectivity.

Levi restriction, every normal ideal in (2), and their cohomology images commute with the translations. On physical flavor and spin labels,

\[
P_+:(\lambda,v)\mapsto(\lambda,v+1),
\qquad
P_-:(\lambda,v)\mapsto(\lambda+(1,1,1),v-1).
\tag{7}
\]

Neither operation decreases effective determinant depth. Hence both preserve the actual space (3).

Apply the parity-preserving injection \((P_+P_-)^{Q-q}\) to the rectangle at offset \(q\) in (5). Both signs are thereby aligned to

\[
\lambda_N^\dagger=(k_N+Q,k_N+Q,k_N+Q),\qquad a_4=0.
\tag{8}
\]

Because a rectangle is a one-dimensional determinant representation, its multiplicity space is an actual fixed-four-charge subspace. Equation (5) therefore implies

\[
\boxed{
b_N\ge cN^{-9}e^{(N^2-1)S_0},\qquad
f_N\ge cN^{-9}e^{(N^2-1)S_0},}
\tag{9}
\]

where \(b_N,f_N\) are the even and odd dimensions of the same rectangular isotypic component of \(\mathcal J_N^{\rm high}\) at (8).

The absolute cancellation in forming its Euler difference is consequently

\[
\boxed{
b_N+f_N-|b_N-f_N|
=2\min(b_N,f_N)
\ge2cN^{-9}e^{(N^2-1)S_0}.}
\tag{10}
\]

This is a parity-mixing statement for the actual retained kernel, using the inherited ordinary-core amplitude at its stated evidence status. It concerns surviving cohomology classes with the same flavor representation and exact physical charge.

Equation (10) does not establish an entropy-rate loss: \(b_N\), \(f_N\), and \(|b_N-f_N|\) may all have rate \(S_0\). The new result is exponential absolute even–odd cancellation, with exact charge/flavor alignment. Any proposed purity theorem for this retained kernel must be compatible with its failure at these specific weights.

## Nilpotent slice intersection

The complete small-centralizer image theorem in [nilpotent-collision-pressure.md, equations (18)–(22)](nilpotent-collision-pressure.md) applies to the flavor-invariant kernel

\[
\widetilde K_N^{\mathcal S}
=\bigcap_{g\in GL_3}gK_N^{\mathcal S},
\qquad
c_\lambda\le m_N=o\!\left(\frac{N^2}{\log N}\right).
\tag{10a}
\]

It retains every scalar normal order. Its quotient is graded in the original charges and parity and is a polynomial \(GL_3\) representation at fixed physical grade and spin difference. The theorem gives, for every fixed \(\eta>0\),

\[
\log\sum_a\dim(H_N/\widetilde K_N^{\mathcal S})_a
e^{-\eta j(a)}=o(N^2).
\tag{10b}
\]

In particular, every fixed quadratic prefix has subquadratic ordinary dimension. Indeed, for \(j\le L N^2\), (10b) bounds its normalized logarithm by \(\eta L+o(1)\); let \(\eta\downarrow0\).

Define the actual intersection

\[
\mathcal U_N
=\mathcal J_N^{\rm high}\cap\widetilde K_N^{\mathcal S}.
\tag{10c}
\]

There is an exact even, charge-graded, \(GL_3\)-equivariant injection

\[
\mathcal J_N^{\rm high}/\mathcal U_N
\hookrightarrow H_N/\widetilde K_N^{\mathcal S}.
\tag{10d}
\]

Apply exact isotypic projection to the aligned rectangle (8), then separate the even and odd parts. Both operations preserve exactness in the finite grade. Thus each parity loses at most \(\exp[o(N^2)]\) dimensions when passing from \(\mathcal J_N^{\rm high}\) to \(\mathcal U_N\). Since the charge in (8) lies in a fixed quadratic prefix and \(S_0>0\), (9) yields, for every sufficiently large integer rank,

\[
\boxed{
\begin{aligned}
\dim(\mathcal U_N)^{\rm even}_{\lambda_N^\dagger,0}
&\ge\frac c2 N^{-9}e^{(N^2-1)S_0},\\
\dim(\mathcal U_N)^{\rm odd}_{\lambda_N^\dagger,0}
&\ge\frac c2 N^{-9}e^{(N^2-1)S_0}.
\end{aligned}}
\tag{10e}
\]

Consequently the absolute Euler cancellation in this same exact rectangular component of \(\mathcal U_N\) is at least
\(cN^{-9}e^{(N^2-1)S_0}\). The collision support, extensive normal representative condition, and high flavor depth remain, because \(\mathcal U_N\) is a subspace of (3). In addition, it vanishes under every flavor translate of each selected complete nilpotent-slice restriction.

The order of operations matters: translations first produce the aligned populations in the old kernel; the ordinary quotient bound then transfers their dimensions to the intersection. No translation-invariance of \(\widetilde K_N^{\mathcal S}\) is needed or asserted. This conclusion concerns the flavor-invariant complete-slice kernel only. It does not also intersect the separate fixed-fraction nilpotent-fibre kernel from that note, whose available bound at the present ordinary-core density has not been used here.

## Evaluated signed subspace at a new density

Fix \(\rho,\sigma\ge0\), and let \(r_N/N^2\to\rho\), \(s_N/N^2\to\sigma\) be nonnegative integer sequences. Define

\[
\mathcal T_N^{\rho,\sigma}
=\bigoplus_{q=0}^{Q}
P_+^{r_N}P_-^{s_N}
\bigl(\mathcal J_N^{\rm high}\bigr)_{(k_N+q)^3,0}.
\tag{11}
\]

The source terms are complete isotypic subspaces, with all balanced derivative sectors already assembled. Their translated charges are distinct, and injectivity gives exact signed multiplicity preservation. The resulting original intensive density is

\[
\alpha_{\rho,\sigma}
=(a_0+\sigma,a_0+\sigma,a_0+\sigma,\rho-\sigma).
\tag{12}
\]

The signed coefficient-window rates of the explicit subspace (11) satisfy

\[
\boxed{s_-^{\mathcal T}(\alpha_{\rho,\sigma})
=s_+^{\mathcal T}(\alpha_{\rho,\sigma})=S_0.}
\tag{13}
\]

For nonzero \((\rho,\sigma)\), this is a new density, obtained by angular dressing of the source. The same translations also carry both populations in (9), and hence the cancellation bound (10), to one exact charge approaching (12).

The complementary cohomology at (12) is not bounded by this argument. Its Euler character can cancel (13). Thus (13) is a signed-subspace result, not a full-index lower bound or an affirmative dressed-phase result. It also does not implement pure electric scalar dressing, so the missing scalar-dressed plateau remains untouched.

The translated spaces in (11) are asserted to lie in the old kernel \(\mathcal J_N^{\rm high}\). Their whole images are not asserted to lie in the additional nilpotent-slice intersection (10c).

## Exact global cancellation subquotient

The separate [parity-module companion](collision-parity-module.md) supplies a cancellation mechanism on \(M=\mathcal J_N\), before the high-depth isotypic projection. Write

\[
X=\phi^1(0),\quad Y=\phi^2(0),\quad
g=\operatorname{Tr}X^2,\quad
E=\operatorname{Tr}(X^2Y),\quad
O=\operatorname{Tr}(\Psi_{12}X),
\]
\[
W=\operatorname{Tr}X^4-\frac{(\operatorname{Tr}X^2)^2}{N},
\qquad S=gW.
\tag{14}
\]

Here \(E\) is even and \(O\) is odd, both with original weight \((2,1,0,0)\). A global odd derivation \(\delta\) of the full generating-field complex obeys

\[
\delta^2=0,\qquad \delta O=g,\qquad\delta E=0,
\qquad \{\delta,m_O\}=m_g.
\tag{15}
\]

It preserves the actual collision/normal ideal, including every derivative mode and normal order. A global locally nilpotent even dg derivation obeys \(\nabla E=W\), \(\nabla W=0\). The highest nonzero derivative of a hypothetical \(E\)-annihilated class proves that \(E\) acts injectively after inverting \(W\), including on arbitrary nilpotent module thickness.

Now form the finite-graded quotient and kernel

\[
\overline M=M/\operatorname{Tor}_S M,
\qquad K=\ker(\delta:\overline M\to\overline M).
\tag{16}
\]

Both \(g\) and \(E\) act injectively on \(\overline M\). Equation (15) makes multiplication by \(O\) injective on \(K\), and gives the actual direct sum

\[
\boxed{P=EK\oplus OK\subset\overline M,
\qquad \operatorname{sch}P=0.}
\tag{17}
\]

The two copies have the same original charge shift and opposite parity. Their cancellation is exact at every four-charge value. Moreover, the injection

\[
\overline M_a\hookrightarrow
K_{a+(2,0,0,0)}\oplus K_{a-(0,1,0,0)},
\qquad h\mapsto(\delta(Oh),\delta h),
\tag{18}
\]

shows that \(P\) has the same local ordinary-dimension rates as \(\overline M\). Thus a whole ordinary entropy rate of the scalar-regular part can occur inside an exactly zero-Euler subquotient.

The remaining signed character has the finite identity

\[
\boxed{
\operatorname{sch}\mathcal J_N
=\operatorname{sch}(\operatorname{Tor}_S M)
+\operatorname{sch}(K/EK)
+\operatorname{sch}\bigl(\overline M/(K\oplus OK)\bigr).}
\tag{19}
\]

The last two quotients are annihilated by \(E\) and \(g\), respectively. Their entropy is not estimated. Localization was used solely to prove injectivity; every character in (17)–(19) belongs to the original finite positive grading.

The high-depth projection is not claimed to commute with \(\delta\). That operator lowers effective depth by at most one, and the companion states precisely the deeper-source version for actual parity pairs. The exact character identity (19) is applied to \(\mathcal J_N\) itself; it is not asserted on the additional nilpotent-slice intersection (10c).

## Weight and Hodge conclusion

The [weight companion](collision-weight-parity.md) records the full polynomial \(GL(2|3)\) symmetry. Its rank-two odd differential excludes column covariant summands from \(\mathcal J_N\), a real restriction that does not determine the remaining parity. It also exhibits explicit typical hook pairs whose supercharacters become exact negatives after \(pq=x_1x_2x_3\), even at arbitrary determinant depth. That last statement is a representation-ring obstruction; occurrence of both particular hooks in the retained cohomology is not asserted.

A coordinate-weight assignment preserved by the CE differential is additive in the five primitive coordinate degrees. Giving such weights a split Tate interpretation does not tie them to CE parity. The stronger natural degree-parity purity candidate fails in the actual retained kernel by (5), and arbitrary one-parity concentration at the exact weights (8) fails by (9).

No ordinary vanishing-cycle purity theorem or unsigned cohomology count is substituted for the coherent CE Euler characteristic. The useful new conclusions are the exact same-charge parity overlap, the cancellation lower bound (10), the evaluated signed angular-translation subspace (13), and the finite exact cancellation mechanism (17)–(19). The benchmark signed rate and the full complementary contribution at new dressed densities remain unresolved.
