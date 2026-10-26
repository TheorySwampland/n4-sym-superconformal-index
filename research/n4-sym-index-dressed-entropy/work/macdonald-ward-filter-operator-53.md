# Exact operator encoding of the charge-dependent Ward tree

Date: 2026-10-27. Batch 53, starting from 83186bc. The monomial-dependent component choice in the actual annular hierarchy can be encoded by commuting operators on the original finite Laurent insertion. Every history contains at most \(N-1\) Ward inverses and one compact averaging projector. The projector incorporates all intermediate zero-charge tests and terminal neutrality, has norm one, and can be represented using at most \(N-1\) independent constraints. No expansion into exponentially many zero/nonzero patterns is needed.

This is an exact encoding of the [complete inherited-current hierarchy](macdonald-component-annular-hierarchy-50.md). It preserves the original insertion through every captured and confluent residue. It does not bound the remaining neutral bath periods or identify a neutral parameter-dependent insertion with an unmarked scalar packet. The [analytic companion](macdonald-compact-fourier-filter-bound-53.md) estimates the assembled filter and the scalar inverse operators.

The [entry](../ENTRY.md) was reread in full. The style-markdown skill is used. No numerical calculation, old rerun, additional worker, or independent review was used.

## Original-label carrier space

Let

\[
\mathcal V_B
=\operatorname{span}\left\{
Z^{\boldsymbol\kappa}:
\sum_{i=1}^N\kappa_i=0,\quad
\sum_i(\kappa_i)_+\le B
\right\}.
\tag{1}
\]

Its coefficients may be meromorphic in the physical parameters. For every subset \(C\subseteq\{1,\ldots,N\}\), the component charge

\[
K_C(\boldsymbol\kappa)=\sum_{i\in C}\kappa_i
\tag{2}
\]

lies in \([-B,B]\). A polynomial of degree at most \(K+r\) in \(X_N=p_1p_{-1}\), including the literal central or diffuse filter and either an \(X_N^r\) or an \((X_N-1)^r\) mark, belongs to \(\mathcal V_{K+r}\). All operators below preserve its gauge support.

Define the carrier-only rotation

\[
(\mathscr R_C(\theta)F)(Z)
=F(Z_1',\ldots,Z_N'),
\qquad
Z_i'=\begin{cases}
e^{i\theta}Z_i,&i\in C,\\
Z_i,&i\notin C.
\end{cases}
\tag{3}
\]

The zero-charge projector and nome translation are

\[
E_CF=\frac1{2\pi}\int_0^{2\pi}\mathscr R_C(\theta)F\,d\theta,
\qquad
T_CF=F(q^{\mathbf1_C}Z).
\tag{4}
\]

For \(0<|q|<1\), define the inverse with its zero sector removed:

\[
\boxed{
D_C(q)Z^{\boldsymbol\kappa}
=
\begin{cases}
\displaystyle\frac{Z^{\boldsymbol\kappa}}{1-q^{K_C(\boldsymbol\kappa)}},
&K_C(\boldsymbol\kappa)\ne0,\\[5pt]
0,&K_C(\boldsymbol\kappa)=0.
\end{cases}
}
\tag{5}
\]

Consequently

\[
\boxed{
(1-T_C)D_C=D_C(1-T_C)=1-E_C.
}
\tag{6}
\]

For negative charge \(K_C=-a\), its coefficient is
\(-q^a/(1-q^a)\). Thus every coefficient of \(D_C\) is holomorphic at \(q=0\); the inverse itself introduces no negative nome series. Identities involving \(T_C\) are first used at nonzero \(q\) and then continued as complete identities.

All \(E_C,D_C,T_C\), for arbitrary overlapping or nested original-label subsets, commute on \(\mathcal V_B\). They are simultaneous diagonal multipliers of the same original gauge monomials. This fact does not commute distinct residue flags or their inherited cycles.

## A deterministic component step

At a captured history \(\mathfrak h\), order its current components

\[
\mathcal P_{\mathfrak h}=(C_1,\ldots,C_s)
\tag{7}
\]

by their least original label. This order is fixed by the history, independently of the insertion's monomial. Put

\[
E_{\mathcal P}=\prod_{j=1}^sE_{C_j},
\qquad
A_{\mathcal P,i}
=\left(\prod_{j<i}E_{C_j}\right)D_{C_i}.
\tag{8}
\]

The finite telescoping identity

\[
\sum_{i=1}^s
\left(\prod_{j<i}E_{C_j}\right)(1-E_{C_i})
=1-\prod_{j=1}^sE_{C_j}
\]

and (6) give the exact insertion identity

\[
\boxed{
1=E_{\mathcal P}
+\sum_{i=1}^s(1-T_{C_i})A_{\mathcal P,i}.
}
\tag{9}
\]

The apparent nonzero test at the selected component requires no separate \(1-E_{C_i}\) projector in \(A_{\mathcal P,i}\): \(D_{C_i}\) already vanishes at zero charge.

Apply (9) to the actual inherited period \(\mathcal J_{\mathfrak h}\). The complete Stokes identity of batch 50 gives

\[
\boxed{
\mathcal J_{\mathfrak h}[F]
=\mathcal J_{\mathfrak h}[E_{\mathcal P_{\mathfrak h}}F]
+\sum_{i=1}^{s}
\sum_{\beta\in\mathscr P(\mathfrak h,C_i)}
\mathcal J_{\mathfrak h\star\beta}
\left[A_{\mathcal P_{\mathfrak h},i}F\right].
}
\tag{10}
\]

The pole collection \(\mathscr P(\mathfrak h,C_i)\) is the full signed collection, with complete coincident residues and inherited boundary pieces retained. No isolated relative-chain representative is assigned an annular identity after dropping its boundaries.

For a monomial with charges \(K_{C_j}\), exactly one charged branch in (10) survives: the first \(i\) for which \(K_{C_i}\ne0\). Its coefficient is \(1/(1-q^{K_{C_i}})\). If all charges vanish, only the first term survives. Equation (10) therefore reproduces the original monomial-dependent rule exactly while keeping the fully assembled insertion inside each current.

## Universal finite history

Expand (10) recursively. At every node, retain its projected neutral term as a terminal contribution and expand every component/pole child. The resulting universal tree is independent of the monomial. Its component choices and complete pole histories are the geometry; the operators carry all charge decisions.

Every child merges two components. There are at most \(N-1\) steps. At one remaining component, global neutrality implies \(E_{\{1,\ldots,N\}}=1\) on \(\mathcal V_B\), so all charged branches vanish.

A terminal history records partitions \(\mathcal P_0,\ldots,\mathcal P_d\), selected components \(C_{\nu,i_\nu}\) at stages \(0\le\nu<d\), and complete pole choices. Its carrier operator is

\[
\boxed{
\mathcal O_{\mathfrak h}
=E_{\mathcal P_d}
\prod_{\nu=0}^{d-1}
\left[
\left(\prod_{j<i_\nu}E_{C_{\nu,j}}\right)
D_{C_{\nu,i_\nu}}
\right].
}
\tag{11}
\]

All products in (11) act on the original-label Laurent insertion. The exact reconstruction is

\[
\boxed{
\mathcal J_{\varnothing}[F]
=\sum_{\mathfrak h\in\mathscr T}
\mathcal J_{\mathfrak h}
\left[\mathcal O_{\mathfrak h}F\right].
}
\tag{12}
\]

Incidences and the original normalization remain in \(\mathcal J_{\mathfrak h}\). Equation (12) is a finite identity of complete meromorphic physical currents.

For a prescribed selected component, batch 50 bounds the number of unexpanded pole locations by \(N^2\). The universal tree adds at most \(N\) component choices at each level. Hence

\[
\#\mathscr T
\le \sum_{d=0}^{N-1}N^{3d}
=\exp(O(N\log N)).
\tag{13}
\]

This counts unexpanded histories, including their terminal contribution, not individual terms in a confluent derivative formula. It bounds neither those residue coefficients nor their inherited period norms.

## All zero tests form one contraction

Let \(\mathcal Z_{\mathfrak h}\) be the collection of component subsets occurring in the zero tests in (11), including every terminal component. Commutativity gives

\[
\boxed{
\mathcal O_{\mathfrak h}
=E_{\mathcal Z_{\mathfrak h}}
\prod_{\nu=0}^{d-1}D_{C_{\nu,i_\nu}},
\qquad
E_{\mathcal Z_{\mathfrak h}}
=\prod_{C\in\mathcal Z_{\mathfrak h}}E_C.
}
\tag{14}
\]

Before compression there are at most
\(\sum_{\nu=0}^{d-1}(|\mathcal P_\nu|-1)+|\mathcal P_d|=O(N^2)\)
zero tests. Their product is nevertheless a single averaging projection: it retains precisely the monomials satisfying

\[
\boldsymbol\kappa\cdot\mathbf1_C=0
\quad\text{for every }C\in\mathcal Z_{\mathfrak h}.
\tag{15}
\]

Equivalently, it is Haar averaging over the compact subtorus generated by these component rotations. On any set invariant under the original coordinate phases, it has supremum norm at most one.

There is also an explicit rank compression. Work modulo the all-ones vector, since every carrier in (1) has total charge zero. Choose a maximal linearly independent subset of the indicator vectors \(\mathbf1_C\), modulo that vector. At most \(N-1\) original constraints are selected. Their vanishing is equivalent to all of (15), so the product of their zero-charge projectors equals \(E_{\mathcal Z_{\mathfrak h}}\) on \(\mathcal V_B\). No noncompact average or nonintegral charge test is introduced.

Thus the zero/nonzero decision mechanism contributes neither a \(2^{O(N^2)}\) pattern count nor an exponentially costly product of differences \(1-E_C\). Only at most \(N-1\) nonzero-sector inverses remain in each history.

## Interchange with the actual residue operation

The operator acts on the carrier alone. For every original subset \(C\), even when it is no longer a component at the final history,

\[
\boxed{
\mathcal J_{\mathfrak h}[E_CF]
=\frac1{2\pi}\int_0^{2\pi}
\mathcal J_{\mathfrak h}[\mathscr R_C(\theta)F]\,d\theta.
}
\tag{16}
\]

The same statement holds for a finite Fourier-kernel representation of \(D_C\). These identities follow directly from the finite Laurent expansion. The rotations change the insertion but not the bath, its pole divisor, the residue flag, or its inherited cycle. Therefore they interchange with the complete local residue and then its inherited period by linearity. For a confluent pole, derivatives of the insertion and bath remain inside that complete residue; differentiating the finite Fourier integral is exact.

This is not a claim that the carrier rotation becomes a rotation of the final center or of the whole residual bath. For example, after the simple capture \(Z_2=aZ_1\), the carriers \(1\) and \(Z_2/(aZ_1)\) restrict to the same constant. Yet \(E_{\{1\}}\) sends the first to \(1\) and the second to zero. An earlier original-label projector therefore need not descend to the already-restricted scalar function.

Keeping the original Laurent carrier until all residue and confluent operations are complete avoids this loss of charge information. The residue order and inherited cycle remain exactly those of the history in (12); no independent contour transport is introduced by the Fourier averages.

The coefficients of \(D_C\) depend on the full \(q=-sz\). Normal or source extraction is performed after forming the complete operator/current product. Its parameter derivatives are not discarded by moving a Ward coefficient through a normal jet or evaluating it at a source pole.

## Terminal neutrality and remaining data

For every terminal component \(C\in\mathcal P_d\), equations (11)--(14) imply

\[
E_C\mathcal O_{\mathfrak h}F=\mathcal O_{\mathfrak h}F.
\tag{17}
\]

In particular every remaining monomial has \(K_C=0\). At a simple captured forest \(Z_i=\lambda_i x_C\), its evaluated carrier is a parameter Laurent polynomial

\[
\sum_{\substack{\boldsymbol\kappa\\
\text{all branch conditions}}}
f_{\boldsymbol\kappa}\,
\left(\prod_{\nu<d}\frac1{1-q^{K_{C_{\nu,i_\nu}}}}\right)
\prod_i\lambda_i^{\kappa_i}.
\tag{18}
\]

It has no remaining center dependence. Its parameter translations and their signed sum are still present. At a confluent flag, the derivatives of each original monomial preserve its terminal component charges but produce additional parameter coefficients multiplying bath-derivative periods. These terms remain part of the full residual current.

Neither (17) nor (18) turns that object into an unmarked scalar packet. Neutral periods, parameter translations, confluent derivatives, and inherited cycles continue to carry information. The encoding establishes no uniform bound on the radial spread of every capture or on its total confluent derivative order.

## Operator cost and physical quotient

For completeness, on \(\mathcal V_B\) the inverse has the finite convolution formula

\[
D_CF=\frac1{2\pi}\int_0^{2\pi}
K_{B,q}(\theta)\,\mathscr R_C(\theta)F\,d\theta,
\]

\[
K_{B,q}(\theta)
=\sum_{0<|a|\le B}\frac{e^{-ia\theta}}{1-q^a}.
\tag{19}
\]

For \(B\ge1\) and \(|q|<1\),

\[
\|K_{B,q}\|_{L^1(d\theta/2\pi)}
\le\sum_{0<|a|\le B}\frac1{|1-q^a|}
\le\frac{2B}{1-|q|}.
\tag{20}
\]

For negative \(a\), use
\(|1-q^{-a'}|^{-1}=|q|^{a'}|1-q^{a'}|^{-1}\)
with \(a'>0\). Hence on any phase-invariant radial domain,

\[
\boxed{
\|\mathcal O_{\mathfrak h}F\|_\infty
\le
\left(\frac{2B}{1-|q|}\right)^d
\|F\|_\infty,
\qquad d\le N-1.
}
\tag{21}
\]

The joint zero projector has cost one. If \(B\) and \((1-|q|)^{-1}\) are polynomial in \(N\), the insertion-operator cost in (21) and the history count (13) are \(\exp(O(N\log N))\). The analytic companion obtains a complementary bound directly from the assembled original gauge Fourier coefficients. Neither route requires the raw binomial coefficient norm in the variable \(X_N\).

All these operators are linear over scalar fugacity functions. The complete special-unitary abelian inverse therefore multiplies (12) once and does not change any branch, projection, or terminal charge. The entire source and every required normal jet remain in the complete identity.

The result removes the charge-dependent decision tree as an additional filter-cost obstruction. A bound for the actual neutral bath and jet currents, or sufficient signed cancellation among them, remains necessary for a bound on the full physical index.
