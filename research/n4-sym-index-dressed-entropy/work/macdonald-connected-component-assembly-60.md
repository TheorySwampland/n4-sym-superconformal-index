# Exact connected-component assembly

Batch 60, starting from `7cf92a3`. The complete signed even-chain current has an exact expansion over set partitions of the original chains. A block of \(s\) chains carries a connected inherited-current operator divisible by \(h^{s-1}\). No restriction on block size is imposed in the identity. Separating its large blocks gives an explicit remainder, including their weights, their complementary background operator, the original Ward carrier, and the single complete \(SU\) quotient.

For the full normal packet through \(O(N)\), the part with every interaction block of size at most \(L\) has logarithmic coefficient norm at most

\[
C_A\bigl[N^{3/2}+N\log(N+2)+NL\bigr].
\tag{1}
\]

The bound pays the source, Ward, and finite-jet costs once for the complete assembly. It is valid even when the original chain population and the requested normal width are both macroscopic. For \(L=\lfloor\varepsilon N\rfloor\), any positive quadratic rate exceeding \(C_A\varepsilon\) must therefore lie in the explicit large-block remainder. There are only \(O(1/\varepsilon)\) large blocks in each term of that remainder.

For a genuine terminal Ward history whose terminal components are the ordinary forward chains, an additional exact reduction applies: the transformed carrier is independent of all chain anchors after the simple internal residues. The large-block operators then act on the constant carrier \(1\). The complete transformed filter remains as one parameter-dependent scalar; all its normal and source derivatives are retained. This identifies a more specific remaining problem than a norm for arbitrary large-block insertions.

The [entry](../ENTRY.md) was read in full. The style-markdown skill is used. The inputs are the [signed graph valuation](macdonald-polar-deficit-active-chain-projection-58.md), the [finite-jet source and root-flow estimate](macdonald-finite-jet-root-flow-band-58.md), the [vertex-circle completion](macdonald-vertex-circle-contact-cycle-59.md), and the [original-label Ward operator](macdonald-ward-filter-operator-53.md). The argument below is a new regrouping of their full current, rather than a new maximum-block assumption on the original model. No numerical calculation, old rerun, or independent review was used.

## Complete original normalization

Let the original even forward chains be indexed by \(I=[c]\), with lengths \(k_i\in2\mathbb N\), total length \(N\), and original letters \(Z_{i,a}=\tau^a x_i\), \(0\le a<k_i\). Use

\[
\tau=-e^\nu,\qquad q=-e^\nu z,\qquad
h=1-e^{2\nu},\qquad m=N/2.
\tag{2}
\]

The original finite carrier, after its history-dependent Ward operator and chain restriction, is denoted by \(F_h(\boldsymbol x)\). Until the terminal-neutrality specialization below, it can depend on every anchor and need not factor across any partition.

Keep the exact normalized factors

\[
\begin{aligned}
g_i&=[h^0](hG_{k_i})
=\frac{(-1)^{k_i/2+1}}{k_i/2}p^{k_i^2},\\
a_i(h)&=hG_{k_i}/g_i,\qquad
D_{ij}=p^{-2k_i k_j}B_{k_i,k_j}-1,\\
a_I&=\prod_{i\in I}a_i,\qquad
\gamma_I=\prod_{i\in I}\frac{(-1)^{k_i/2+1}}{k_i/2},\\
Q_U&=1,\qquad Q_{SU}=c_{\rm ab}^{-1}.
\end{aligned}
\tag{3}
\]

Then the actual current, with its original incidence coefficient understood, is

\[
\boxed{
h^c\mathcal J_I^G[F]
=p^{N^2}\gamma_I Q_G a_I\,
\operatorname{CT}_{\Gamma_I^0}
\left[\prod_{i<j}(1+D_{ij})F_h\right].
}
\tag{4}
\]

Every operator below is first defined on the same original defining torus, with the appropriate subset of its circles, and then continued along the original parameter path. A deleted edge or variable does not authorize a new contour prescription. Fixed-pole sides, complete higher contacts, and the absence of nonzero-nome crossings are inherited from the batch-57 recursion.

## Connected operator and its exact weight

For a nonempty subset \(B\subseteq I\), define the connected graph polynomial

\[
U_B(\boldsymbol x_B)=
\begin{cases}
1,&|B|=1,\\
\displaystyle\sum_{\substack{H\text{ connected}\\V(H)=B}}
\prod_{e\in E(H)}D_e,&|B|\ge2.
\end{cases}
\tag{5}
\]

The corresponding operator integrates only those original anchors:

\[
\mathsf C_B H
=\operatorname{CT}_{\Gamma_B^0}[U_B H].
\tag{6}
\]

Its argument can also depend on all anchors outside \(B\). Operators on disjoint subsets commute, because they are ordinary iterated periods in the original chamber. Their continuations commute by the same finite meromorphic identity. This does not commute overlapping physical residue flags.

The batch-58 valuation holds for every connected graph in (5), including its full inherited contact completion. Thus

\[
\boxed{
\mathsf C_B=h^{|B|-1}\mathsf K_B,
\qquad \mathsf K_B\text{ is normal-holomorphic}.
}
\tag{7}
\]

For a singleton, \(\mathsf K_{\{i\}}=\operatorname{CT}_{x_i}\). For a nontrivial block, (7) is a statement about the completed current, not pointwise divisibility of the integrand on a pinching contour. It includes all the carrier derivatives in higher contacts.

Every graph has a unique partition into connected components. Consequently, before a period or a norm,

\[
\prod_{i<j}(1+D_{ij})
=\sum_{\pi\in\Pi(I)}\prod_{B\in\pi}U_B.
\tag{8}
\]

Here \(\Pi(I)\) is the set of partitions of the original labeled chain set, including singleton blocks. Equations (4), (6), and (8) give the complete identity

\[
\boxed{
h^c\mathcal J_I^G[F]
=p^{N^2}\gamma_I Q_G a_I
\sum_{\pi\in\Pi(I)}
h^{r(\pi)}
\left(\prod_{B\in\pi}\mathsf K_B\right)F_h,
\qquad
r(\pi)=\sum_{B\in\pi}(|B|-1)=c-|\pi|.
}
\tag{9}
\]

The scalar units \(a_i\) are kept as their complete product; no mark subset is needed. A relative packet through order \(t\) retains only \(r(\pi)\le t\), and takes at most \(t-r(\pi)\) additional normal derivatives of the complete product in that term. The full \(SU\) inverse is outside the partition sum and inside this final derivative.

There is an equivalent formula that explicitly exposes the signed connected weight. Let

\[
\mathsf M_B H
=\operatorname{CT}_{\Gamma_B^0}
\left[\prod_{i<j\in B}(1+D_{ij})H\right].
\]

Partition inversion gives

\[
\boxed{
\mathsf C_B
=\sum_{\sigma\in\Pi(B)}
(-1)^{|\sigma|-1}(|\sigma|-1)!
\prod_{A\in\sigma}\mathsf M_A.
}
\tag{10}
\]

One direct proof introduces commuting variables \(\eta_i\) with \(\eta_i^2=0\). The coefficient of \(\eta_B=\prod_{i\in B}\eta_i\) in the formal logarithm of \(\sum_{A\subseteq I}\eta_A\mathsf M_A\), with products only on disjoint slots, is the right side of (10). Expanding that logarithm partitions each selected graph according to its connected components, leaving exactly (5). This is a finite algebraic identity; no convergence or positive polymer measure is assumed.

## Original block-charge projection

Every bath factor in \(U_B\) depends only on ratios of anchors in \(B\). Simultaneously rotating those anchors therefore proves

\[
\mathsf C_B H=\mathsf C_B E_B^{\rm anc}H,
\qquad
E_B^{\rm anc}H
=\frac1{2\pi}\int_0^{2\pi}
H(e^{i\theta}\boldsymbol x_B,\boldsymbol x_{I\setminus B})\,d\theta.
\tag{11}
\]

If \(\kappa_i\) is the total original Fourier charge of chain \(i\), the projector retains \(\sum_{i\in B}\kappa_i=0\). Before restriction this is exactly the original-label projector \(E_{C_B}\), where \(C_B\) is the union of the original labels in the chains of \(B\). It commutes with every original Ward multiplier and zero-charge test. It has norm one in the assembled Fourier norm.

Thus each term of (9) acts on the original carrier projected to zero total charge in each block. It does not insert a filter defined at rank \(\sum_{i\in B}k_i\), change the threshold, or factor the original polynomial filter. Internal powers of \(\tau\), the complete \(q=-e^\nu z\) dependence of the Ward multipliers, and all original-label coefficients survive this projection.

## Exact large-block remainder

For \(A\subseteq I\) and \(L\ge1\), define the small-block operator

\[
\mathsf Z_A^{\le L}
=\sum_{\substack{\pi\in\Pi(A)\\|B|\le L\ (B\in\pi)}}
h^{r(\pi)}\prod_{B\in\pi}\mathsf K_B,
\qquad \mathsf Z_\varnothing^{\le L}=1.
\tag{12}
\]

Let \(\mathcal B=\{B_1,\ldots,B_q\}\) range over unordered collections of disjoint subsets of \(I\), all with size greater than \(L\). Put \(V(\mathcal B)=\bigcup_jB_j\) and

\[
r(\mathcal B)=\sum_{j=1}^q(|B_j|-1).
\]

Classifying a partition by its entire collection of large blocks gives

\[
\boxed{
\begin{aligned}
\sum_{\pi\in\Pi(I)}h^{r(\pi)}\prod_{B\in\pi}\mathsf K_B
={}&\mathsf Z_I^{\le L}\\
&+\sum_{\substack{\mathcal B\ne\varnothing\\B_j\text{ disjoint},\ |B_j|>L}}
h^{r(\mathcal B)}
\left(\prod_{j=1}^q\mathsf K_{B_j}\right)
\mathsf Z_{I\setminus V(\mathcal B)}^{\le L}.
\end{aligned}
}
\tag{13}
\]

There is no factorial in (13), because the collections are unordered. A sum over ordered tuples instead has the factor \(1/q!\). Every original partition occurs exactly once.

The large-block part of the actual relative packet through \(t\) is obtained by multiplying the second line of (13) by \(p^{N^2}\gamma_IQ_Ga_I\), applying it to the complete \(F_h\), and taking the requested normal coefficients. Only

\[
r(\mathcal B)\le t,\qquad
q\le\min\left(\frac c{L+1},\frac tL\right),\qquad
|V(\mathcal B)|\le t+q
\tag{14}
\]

can contribute. The remaining coefficient order is \(t-r(\mathcal B)\), shared by the connected operators, the complete complementary background, the scalar units, the original carrier, and \(Q_G\). Equation (13), with this derivative prescription, defines the remainder without discarding any physical term.

## One global source and jet budget

Use the finite joint norm

\[
\|R\|_{J;P,D}
=\sum_{j=0}^J\sum_{|a|\le P}\sum_{b=0}^D
\left|[h^jp^az^b]R\right|,
\quad
J\le AN,\quad P,D\le AN^3,\quad B_{\rm carr}\le AN^2.
\tag{15}
\]

For a partition \(\pi\), write \(s_B=|B|\), \(n_B=\sum_{i\in B}k_i\), and

\[
\mathcal E(\pi)
=\sum_{\substack{B\in\pi\\s_B\ge2}}n_Bs_B.
\tag{16}
\]

Expand each connected polynomial only within its own block, and apply the actual inherited recursion separately to those disjoint blocks. The vertex-circle wall bound is then

\[
\exp\!\left(C\sum_{B\in\pi,\ s_B\ge2}n_Bs_B\right).
\tag{17}
\]

There are at most \(2^{\binom{s_B}2}\) connected graph choices in block \(B\). Their product count has logarithm \(O(\sum_Bs_B^2)\), absorbed by (16) because \(n_B\ge2s_B\). The actual contact and vertex-cycle counts contribute \(O(\sum_Bs_B\log(N+2))=O(N\log(N+2))\). The number of original set partitions is at most \(c^c\), with the same logarithmic scale. No graph count \(2^{\binom c2}\) is paid independently of the block profile.

The non-wall cost is paid globally. After the exact wall cancellation, take the finite normal jet of the product over all blocks. The logarithms of their positive-order Lambert factors add, with at most \(O(N^2)\) total original occurrences and polynomial slopes. The global normal-order budget is \(J\), rather than one independent budget \(J\) per block. The finite coefficient majorant is therefore the same polynomial-to-the-\(O(N+J)\) bound as in batch 58.

The root-flow band is also global. Each block has its own inherited ordered surviving roots. The union of these directed acyclic flow systems is still acyclic. The original carrier has one total positive-charge budget \(B_{\rm carr}\); positive-source terms have one total source budget \(D\). The previous sufficient nome window

\[
P_{\rm eff}=P+N^2+CN^2(B_{\rm carr}+D+1)
\tag{18}
\]

therefore contains every possible translation in the complete product. In particular, one does not truncate a block to the final \(p\)-window before allowing cancellations of its negative nome powers against another block. The same retained global window is used before coefficient convolution.

The complete original Fourier carrier and at most \(N-1\) Ward inverses contribute \(\exp(O_A(N\log(N+2)))\), as before. There is one \(SU\) inverse, whose wall Euler product contributes \(\exp(O(\sqrt{D+1}))\); it is not introduced separately for each block. The product of all internal chain units is also treated once. This proves, for any chosen collection \(\mathcal P\subseteq\Pi(I)\),

\[
\boxed{
\begin{aligned}
&\left\|
p^{N^2}\gamma_IQ_Ga_I
\sum_{\pi\in\mathcal P}
h^{r(\pi)}\left(\prod_{B\in\pi}\mathsf K_B\right)F_h
\right\|_{J;P,D}\\
&\qquad\le
\exp\!\left(
C_A[N^{3/2}+N\log(N+2)]
+C_A\max_{\pi\in\mathcal P}\mathcal E(\pi)
\right).
\end{aligned}
}
\tag{19}
\]

The empty collection gives the zero expression. Shifting back to the original deficit coordinate uses \(h^m\mathcal J=h^{m-c}(h^c\mathcal J)\), with the original polar restriction unchanged.

For every partition in \(\mathsf Z_I^{\le L}\),

\[
\mathcal E(\pi)\le L\sum_{B\in\pi}n_B=NL.
\tag{20}
\]

Equations (19)--(20) prove (1) for the exact small-block part of the full current. In particular, all fragmented assemblies with \(L=o(N)\) have subquadratic cost throughout the full \(O(N)\) normal packet, even at \(c=\Theta(N)\) and relative order \(t=\Theta(N)\). Their complementary large-block contribution remains explicitly present in (13).

## Terminal Ward scalarization

Now impose the additional physical hypothesis that the actual Ward history terminates at the disjoint ordinary forward chains used in (4). Its terminal partition is exactly their original-label partition. The initial internal chain residues are simple at generic parameters, so their action on the finite carrier is substitution of the letters \(Z_{i,a}=\tau^a x_i\), multiplied by the already displayed \(G_{k_i}\). This specialization does not include an arbitrary confluent neutral geometry before those chain residues.

Every earlier Ward subset is contained in one final chain, because the Ward history only merges components. The commuting original-label operator consequently factors as

\[
\mathcal O_{\mathfrak h}=\prod_{i\in I}\mathcal O_i,
\qquad
E_{C_i}\mathcal O_i=\mathcal O_i,
\tag{21}
\]

where \(\mathcal O_i\) contains the original zero tests and Ward inverses supported inside chain \(C_i\). The last equality is terminal neutrality. Every surviving original Fourier monomial has total charge zero separately on each \(C_i\). Therefore its chain restriction has no power of any \(x_i\), and

\[
\boxed{
F_h(\boldsymbol x)=\Phi_{\mathfrak h,F_0}(h,z).
}
\tag{22}
\]

For a polynomial first-mode filter and mark, this scalar has no additional \(p\)-dependence: its substitutions involve only powers of \(\tau\), and the Ward multipliers depend on \(q=-e^\nu z\). More general scalar fugacity coefficients can be kept explicitly if present in the original insertion.

Equation (22) is an exact transformed-carrier identity at generic nonzero \(h\), before the later root contacts. Thus those root-contact residues, including their confluent derivatives, act on a constant in the anchor variables. Their parameter derivatives still act on \(\Phi\) when the final normal or source coefficient of the complete product is taken. Define the scalar connected cumulants and background by

\[
k_B(h,p,z)=\mathsf K_B[1],
\qquad
Z_A^{\le L}(h,p,z)=\mathsf Z_A^{\le L}[1].
\tag{23}
\]

The complete terminal history reduces to

\[
\boxed{
h^c\mathcal J_I^G[\mathcal O_{\mathfrak h}F_0]
=p^{N^2}\gamma_IQ_Ga_I\Phi_{\mathfrak h,F_0}
\sum_{\pi\in\Pi(I)}h^{r(\pi)}\prod_{B\in\pi}k_B.
}
\tag{24}
\]

Its exact large-block remainder is the scalar version of (13), with \(\prod_j k_{B_j}\), \(Z_{I\setminus V(\mathcal B)}^{\le L}\), and the same weights and normal derivative prescription. This specialization uses only the genuine terminal Ward histories just specified. Equation (9) remains the valid general statement for carriers outside that hypothesis.

The original filter has not been replaced by its paired raw value. An explicit generating formula keeps its full signed polynomial. If \(F_0=P(X_N)\), \(X_N=p_1p_{-1}\), and \(P(X)=\sum_{r=0}^{B_{\rm carr}}a_rX^r\), introduce two formal sources and set

\[
\begin{aligned}
f_i(\xi,\eta;h,z)
={}&\left.
\mathcal O_i\exp\!\left(
\xi\sum_{a\in C_i}Z_a+
\eta\sum_{a\in C_i}Z_a^{-1}
\right)\right|_{Z_{i,a}=\tau^a},\\
\mathcal L_P H
={}&\sum_{r=0}^{B_{\rm carr}}a_r(r!)^2[\xi^r\eta^r]H.
\end{aligned}
\tag{25}
\]

Only the finite bidegree through \(B_{\rm carr}\) is needed. Then

\[
\boxed{
\Phi_{\mathfrak h,F_0}
=\mathcal L_P\prod_{i\in I}f_i.
}
\tag{26}
\]

Terminal neutrality makes each \(f_i\) a series in \(\xi\eta\). Formula (26) follows from the factorization (21) and

\[
(r!)^2[\xi^r\eta^r]
e^{\xi p_1+\eta p_{-1}}=X_N^r.
\]

All original polynomial coefficients, threshold parameters, and normalized marks are included in the one functional \(\mathcal L_P\). No absolute norm of its power-basis coefficients is taken. The previously proved assembled Fourier bound instead gives, through \(J\le AN\) and \(D\le AN^3\),

\[
\sum_{j=0}^J\sum_{b=0}^D
\left|[h^jz^b]\Phi_{\mathfrak h,F_0}\right|
\le\exp(O_A(N\log(N+2))).
\tag{27}
\]

Indeed the carrier Fourier norm has that scale, every Ward inverse has source-band norm at most \(D+1\), and the internal \(\tau\)-slope is at most \(CN B_{\rm carr}\). Normal coefficients through \(J\) add only a polynomial-to-the-\(O(N+J)\) factor. All positive-source budgets are shared in this calculation.

The Ward projectors in (11) provide no further block-size selection after (22): each individual chain charge is already zero, so every union-of-chains projector is the identity on this carrier. The common scalar \(\Phi\) can suppress or annihilate a whole history, but terminal neutrality alone does not remove its large connected blocks. Bounding or evaluating the signed scalar cumulants \(k_B\) is therefore a concrete remaining obligation.

## Consequence at a quadratic rate

Let the complete prescribed finite coefficient packet be decomposed by (13) as \(R_N=S_{N,L}+T_{N,L}\), including all the scalar factors and original normal projection. For \(L=\lfloor\varepsilon N\rfloor\), (19) gives

\[
\log(1+\|S_{N,L}\|)
\le C_A\varepsilon N^2+o(N^2).
\tag{28}
\]

The triangle and reverse triangle inequalities apply to the already-signed coefficient vectors:

\[
\bigl|\|R_N\|-\|T_{N,L}\|\bigr|
\le\|S_{N,L}\|.
\tag{29}
\]

Thus if either the full packet or the complete large-block remainder has a well-defined positive exponential rate strictly greater than \(C_A\varepsilon\), they have the same rate. The analogous statement holds along any subsequence on which the larger rate is separated from that threshold. As \(\varepsilon\downarrow0\), the unresolved positive quadratic rate is localized to the full signed assembly of the finitely many large blocks in (13), not to an individually selected residue or partition.

For terminal forward-chain Ward histories, the missing estimate can be stated using (24): control the complete signed coefficient convolution of

\[
Q_Ga_I\Phi_{\mathfrak h,F_0}
\sum_{\substack{\mathcal B\ne\varnothing\\r(\mathcal B)\le t}}
h^{r(\mathcal B)}
\left(\prod_{B\in\mathcal B}k_B\right)
Z_{I\setminus V(\mathcal B)}^{\le L}
\tag{30}
\]

at macroscopic \(t\), with the original \(p^{N^2}\gamma_I\), incidence, and normal projection restored as in (24).

The companion [chain determinant and inherited transfer](macdonald-chain-determinant-transfer-60.md) supplies a single exact elliptic determinant for the entire scalar integrand \(\prod_iG_{k_i}\prod_{i<j}B_{k_i,k_j}\), with the full source and finite normal parameter retained. For the terminal-neutral specialization, that determinant can be inserted directly in the unchanged root period of (24), while \(\Phi\) remains outside the anchor integration. Applying the signed partition inversion (10) to the determinant formulas for all subsets gives exactly the scalar cumulants needed in (30).

The determinant kernel depends on the selected chain occupancy, so this step is not an ordinary fixed-kernel logarithm. At the rational wall, fixing the upper-layer occupancy does give an exact Hamiltonian-cycle formula for each connected layer weight. The associated residue transfer retains the original side indicators. Completing every finite pole cancels the upper-layer dressing on the constant input, and its open polynomial transfer has a controlled finite-jet composition. The actual omitted-pole defect and the closing cyclic integration remain present. These identities exhibit a signed cancellation mechanism for the large-block target, but they do not yet bound that physical defect or the full macroscopic cumulant in (30).

Equations (28)--(30) concern the stated actual chain-current packet. They do not identify its rate with the gravitational comparison, give a lower bound after the rest of the physical index is assembled, or exhaust other terminal neutral geometries. The full four-charge assertion still requires the original coefficient reconstruction and the remaining signed current assembly. The result here is the exact separation of the full chain sum and an explicit scalar large-block target, with a uniform global source and jet budget.
