# Global parity module inside the collision remainder

Date: 2026-10-28. Seventh analytic batch. Status: global odd action, exact finite cancellation subquotient, and a kernel-specific purity obstruction, awaiting independent review. The entry, current report, collision geometry, signed flavor reduction, exterior filtration, and BMN completion were read. No quantum-survival assumption, numerical calculation, report edit, or commit is used.

The macroscopic collision/normal ideal admits global odd derivations. Together with two closed classes of equal original weight and opposite parity, these give an exact cancellation mechanism inside that ideal. No spectral projector or discriminant denominator must be cleared to construct the operators.

Write \(X=\phi^1(0)\), \(Y=\phi^2(0)\), and

\[
g=P_2=\operatorname{Tr}X^2,
\qquad E=\operatorname{Tr}(X^2Y),
\qquad O=\operatorname{Tr}(\Psi_{12}X),
\]
\[
W=P_4-\frac{P_2^2}{N},
\qquad S=P_2W.
\tag{1}
\]

The even \(E\) and odd \(O\) have the same four-charge weight \((2,1,0,0)\). For the actual collision/normal ideal \(M=\mathcal J_N\), remove its \(S\)-torsion and put \(\overline M=M/\operatorname{Tor}_S M\). There is a finite-graded subquotient of \(\overline M\) with identically zero signed coefficient at every original charge, and with the same local ordinary-dimension rate as \(\overline M\). The remaining Euler character is exactly the sum of three finite-graded modules supported on explicit scalar divisors:

\[
\boxed{
\operatorname{sch}M
=\operatorname{sch}(\operatorname{Tor}_S M)
+\operatorname{sch}(K/EK)
+\operatorname{sch}\bigl(\overline M/(K\oplus OK)\bigr),
\qquad K=\ker(\delta:\overline M\to\overline M).
}
\tag{2}
\]

The second quotient is annihilated by \(E\); the third by \(P_2\). All characters in (2) are taken in the original positive grading, never in a localized coefficient ring. Their signed entropy is not estimated here, so (2) does not establish a new index rate.

## Complete odd action

Normalize the full generating fields so their non-gauge part is

\[
QX_i=0,\qquad Q\Psi_{ij}=[X_i,X_j],
\qquad
QF=[X_1,\Psi_{23}]-[X_2,\Psi_{13}]+[X_3,\Psi_{12}].
\tag{3}
\]

At positive derivative order these equations include the usual covariant gauge terms with the odd current \(\lambda(z)\). One consistent convention is \(Q\lambda=-\lambda^2\) and the additional term \(-[\lambda,\cdot]_{\rm s}\) on every other generating field. The original generating-field description is [Chang–Yin, arXiv:1305.6314v2, equations (2.7)–(2.10)](https://arxiv.org/html/1305.6314v2#S2). The following derivations are deductions from those transformations, not a quantum nonrenormalization statement.

Define three odd derivations \(\iota_i\) on every coefficient of the generating fields by

\[
\iota_i X_j=0,\qquad \iota_i\lambda=0,
\qquad
\iota_i\Psi_{jk}=\delta_{ij}X_k-\delta_{ik}X_j,
\tag{4}
\]

\[
\iota_1F=2\Psi_{23},\qquad
\iota_2F=-2\Psi_{13},\qquad
\iota_3F=2\Psi_{12}.
\tag{5}
\]

They preserve both derivative orders and extend by the graded Leibniz rule. They are gauge equivariant, preserve traceless matrices, and obey

\[
\boxed{Q\iota_i+\iota_iQ=0,
\qquad \iota_i\iota_j+\iota_j\iota_i=0.}
\tag{6}
\]

It suffices to check the generators. For example,

\[
\iota_2(QF)=2[X_1,X_3],
\qquad Q(\iota_2F)=-2[X_1,X_3].
\]

The scalar and pair-generator checks are immediate from (3)–(4). The two contractions on \(F\) cancel with opposite exterior signs, proving the second identity in (6). The gauge terms also cancel: \(\iota_i\lambda=0\), and \(\iota_i\) is an odd gauge-equivariant derivation. These checks are identities of generating fields, hence retain all positive-current and derivative modes.

Under polynomial flavor \(GL_3\), the three operators form the dual defining representation. Each \(\iota_i\) shifts the original charge by \(-e_i\), changes physical parity, and leaves the spin difference unchanged. Set

\[
\delta=-\iota_2.
\tag{7}
\]

Then \(\delta\Psi_{12}=X\), \(\delta\Psi_{23}=-X_3\), and \(\delta F=2\Psi_{13}\). On the zero-derivative classes in (1),

\[
\boxed{\delta^2=0,\qquad \delta O=g,\qquad \delta E=0.}
\tag{8}
\]

The class \(O\) is closed because \(\operatorname{Tr}([X,Y]X)=0\); \(E\) and \(g\) are closed scalar polynomials. For multiplication by \(O\), (8) gives the global relation

\[
\boxed{\delta\,m_O+m_O\,\delta=m_g.}
\tag{9}
\]

## Preservation of the actual remainder

Let \(\mathcal J_N\) be the actual subspace in [macroscopic-collision-geometry.md, equation (33)](macroscopic-collision-geometry.md):

\[
\mathcal J_N
=K_{N,>M_N}\cap
\operatorname{im}[H(F_N)\longrightarrow H_N].
\tag{10}
\]

Both factors are ideals of the cohomology algebra. The first is an intersection of kernels of algebra restriction maps, equivalently a scalar-support submodule. The second is an ideal because \(F_N\) is a dg ideal of the full complex. Thus multiplication by \(E\), \(O\), and every closed scalar preserves \(\mathcal J_N\).

The operators (4)–(5) also preserve both factors of (10). They commute with every Levi restriction, so they preserve its kernel. They annihilate the scalar subring, which gives the same conclusion directly for the joint collision-support description. On a matrix coefficient they retain the same color indices, merely changing its species. Consequently they preserve every off-block ideal power \(J_\pi^{R+1}\), its intersection with the gauge-invariant complex, and \(F_N\). Equation (6) then gives their action on the image of \(H(F_N)\).

Therefore (8)–(9) hold inside the actual macroscopic collision/normal ideal, with its full normal thickness and all derivative sectors. They are not restricted to the Cartan-visible classes discarded in the preceding parity note.

The high-depth summand \(\mathcal J_N^{>D}\) is not asserted to be \(\delta\)-stable. Tensoring a polynomial \(GL_3\) representation with the dual defining representation lowers its third highest-weight coordinate by at most one. The spin difference is unchanged. Hence

\[
\boxed{\delta\mathcal J_N^{>D+1}\subset\mathcal J_N^{>D}.}
\tag{11}
\]

Multiplication by a zero-spin polynomial flavor representation cannot lower that coordinate, by the Littlewood–Richardson containment condition. Thus \(E\) and \(O\) preserve \(\mathcal J_N^{>D}\). The existing low-depth estimate of [signed-character-lower.md](signed-character-lower.md) applies to the raised source cutoff \(D_N+1\) as well. For a fixed positive cutoff fraction, choose it with a strict error margin; adding one is absorbed by an arbitrarily small enlargement of that fraction inside the margin. This does not claim that an isolated one-unit strip at a positive depth has zero unsigned dimension.

## Global regularity of the even multiplier

It is not enough that \(E\) be generically nonzero on a reduced collision variety. Its injectivity on thickened cohomology follows from a global derivation.

For a traceless matrix, write \(A^0=A-\operatorname{Tr}(A)I/N\). Define an even derivation \(\nabla\) on generating fields by

\[
\nabla X=\nabla X_3=\nabla\lambda=0,
\qquad \nabla Y=(X^2)^0,
\]
\[
\nabla\Psi_{23}=(X\Psi_{13}+\Psi_{13}X)^0,
\qquad
\nabla\Psi_{12}=\nabla\Psi_{13}=\nabla F=0.
\tag{12}
\]

The products in (12) are generating-field products, so the coefficient formulas include the full convolution over both derivative orders. Directly from (3),

\[
Q\nabla\Psi_{23}
=\{X,[X,X_3]\}=[X^2,X_3]
=\nabla Q\Psi_{23},
\]

while the extra terms on \(F\) cancel by

\[
[X,X\Psi_{13}+\Psi_{13}X]-[X^2,\Psi_{13}]=0.
\]

Trace subtractions disappear from commutators. The remaining generator checks and gauge-covariant terms give

\[
\boxed{[Q,\nabla]=0.}
\tag{13}
\]

The derivation is locally nilpotent: on each polynomial it strictly reduces the number of \(Y\) and \(\Psi_{23}\) coefficient factors. It therefore induces a locally nilpotent even operator on the full cohomology. At zero derivative order,

\[
\boxed{\nabla E=W,
\qquad \nabla W=0.}
\tag{14}
\]

This proves

\[
\boxed{E\text{ is a nonzerodivisor on }H_N[W^{-1}].}
\tag{15}
\]

Indeed, suppose \(Eh=0\) there and \(h\ne0\). Choose the largest integer \(r\) with \(\nabla^rh\ne0\); localization by \(W\) preserves local nilpotence because \(\nabla W=0\). Applying \(\nabla^{r+1}\) gives

\[
0=\nabla^{r+1}(Eh)=(r+1)W\nabla^rh,
\]

a contradiction. This argument works for arbitrary module torsion and nilpotent thickness. It makes no reducedness or finite-generation assumption.

Localization in (15) is used solely to establish an injective multiplication map. No Euler series or charge-space dimension of the localized module is taken.

## Global opposite-parity classes at bounded charge cost

Let \(h\in\mathcal J_N^{>D+1}\) be homogeneous in physical parity and original charge \(a\), and suppose its image in \(H_N[S^{-1}]\) is nonzero. There are actual global opposite-parity classes in \(\mathcal J_N^{>D}\) at one of the charges

\[
\boxed{a+(2,0,0,0)
\quad\text{or}\quad a+(4,1,0,0).}
\tag{16}
\]

To prove this, first consider \(u=\delta h\). If its localization is nonzero, it satisfies \(\delta u=0\). Otherwise take \(u=\delta(Oh)\); relation (9) makes its localization equal \(gh\ne0\), and again \(\delta u=0\). This uses only global polynomial operators, with no denominator-clearing power.

The two classes \(Eu\) and \(Ou\) have the same original charge and opposite parity. The even one is nonzero by (15). The odd one is nonzero because \(\delta(Ou)=gu\ne0\) after localization. Nonzero localization implies that the original global classes are nonzero. Equations (10)–(11) place both classes in the stated high-depth collision/normal sector. Their charges are exactly the two possibilities in (16).

The shift is independent of rank. Thus a sequence of surviving seeds at \(a_N/N^2\to\alpha\) gives mixed parity inside the retained sector at the same intensive charge \(\alpha\), rather than after an order-one displacement in intensive charge. The existence of such seeds on this open part of the macroscopic kernel at a new density is not proved here.

As a purity obstruction, if all charges in a retained high-depth region were parity pure, every seed from the one-unit-deeper region covered by (16) would have to be \(S\)-torsion. Purity cannot hold on a nonzero \(S\)-regular part of that region.

## Finite cancellation subquotient

Work first on the \(\delta\)-stable ideal \(M=\mathcal J_N\), before taking the high-depth isotypic summand. Put

\[
T=\operatorname{Tor}_S M
=\{h:S^rh=0\text{ for some }r\ge1\},
\qquad \overline M=M/T.
\tag{17}
\]

Because \(\delta S=0\), the action descends to \(\overline M\). This quotient has finite original charge pieces and embeds in \(M[S^{-1}]\). Multiplication by \(g=P_2\) is injective on it, and (15) makes multiplication by \(E\) injective as well. Let

\[
K=\ker(\delta:\overline M\longrightarrow\overline M).
\tag{18}
\]

For \(k\in K\), \(\delta(Ok)=gk\). Hence multiplication by \(O\) is injective on \(K\), and

\[
K\cap OK=0.
\tag{19}
\]

Also \(EK\subset K\), since \(\delta E=0\). The finite-graded subspace

\[
\boxed{P=EK\oplus OK\subset\overline M}
\tag{20}
\]

has exactly zero signed Euler character. Both summands are copies of \(K\) shifted by the same original weight \(\mu=(2,1,0,0)\); the second copy has reversed parity. Directness follows by applying \(\delta\) to a proposed equality \(Ek_1=Ok_2\), which gives \(gk_2=0\), then using injectivity of \(E\).

This cancellation occurs coefficient by coefficient in the original four-charge lattice, after all physical quotient identifications. It is not a cancellation between formal terms of an uncompleted spectral sequence.

There are two useful exact residual descriptions. Relation (9) gives

\[
g\overline M\subset K\oplus OK,
\tag{21}
\]

so \(C=\overline M/(K\oplus OK)\) is annihilated by \(g\). Since multiplication by \(E\) is injective on \(K\),

\[
\operatorname{sch}(K/EK)=(1-X^\mu)\operatorname{sch}K
=\operatorname{sch}(K\oplus OK).
\]

Combining these finite exact sequences proves the announced identity (2):

\[
\boxed{
\operatorname{sch}M
=\operatorname{sch}T+\operatorname{sch}(K/EK)+\operatorname{sch}C,
\qquad gC=0.}
\tag{22}
\]

Equivalently, \(R=\overline M/P\) has \(\operatorname{sch}R=\operatorname{sch}\overline M\) and is annihilated by \(Eg\). Indeed,

\[
Eg h=E\delta(Oh)+O(E\delta h)\in EK\oplus OK.
\tag{23}
\]

All these spaces are modules over the pure-scalar cohomology ring: \(\delta\) annihilates that ring, so it preserves \(K\), \(P\), and the displayed quotients. Their support remains inside the prior macroscopic collision support. The scalar divisors in (22)–(23) are additional restrictions on subquotients, not a claim that the original collision module itself was already supported there.

## Size of the exactly cancelling part

The subquotient in (20) can retain the entire ordinary-dimension exponent of \(\overline M\). For each original charge \(a\), the map

\[
h\longmapsto\bigl(\delta(Oh),\delta h\bigr)
\tag{24}
\]

is an injection

\[
\overline M_a\hookrightarrow
K_{a+(2,0,0,0)}\oplus K_{a-(0,1,0,0)}.
\tag{25}
\]

If both components vanish, (9) gives \(gh=0\), and \(g\) is injective. Conversely \(K\subset\overline M\). The finite shifts in (25) therefore give equality of both local ordinary-dimension rates of \(K\) and \(\overline M\), with the same rank-first window limit. Since \(\dim P_a=2\dim K_{a-\mu}\), the same rates hold for \(P\).

Thus even an exponentially large ordinary population on the \(S\)-regular part of the macroscopic kernel can be carried by a subquotient whose signed coefficient is identically zero. This is a precise cancellation mechanism, not a lower bound on the physical index and not a claim about the quantum unsigned spectrum.

The identity (22) supplies the genuine coefficient bound

\[
|\operatorname{sdim}M_a|
\le\dim T_a+\dim(K/EK)_a+\dim C_a.
\tag{26}
\]

Its right side has not been bounded at quadratic entropy scale. Fixed-degree annihilators alone do not bound the number or parity of module generators, so no improved complete index cap is inferred from (26).

## Relation to a generic macroscopic profile

The open condition \(S\ne0\) is nonempty on every scalar profile \((m,1,\ldots,1)\) with \(m>1\) and at least one spectator. For the two-block example \(N=m+1\), take eigenvalues

\[
\underbrace{t,\ldots,t}_{m\text{ times}},\ -mt,
\qquad t\ne0.
\]

Then

\[
P_2=m(m+1)t^2,
\qquad W=m(m-1)^2(m+1)t^4,
\tag{27}
\]

so \(S\ne0\). Adding arbitrarily small distinct spectator eigenvalues, while maintaining the trace constraint, proves nonemptiness for the other profiles. The condition is algebraic and open, so it holds generically there.

This does not prove that \(\mathcal J_N\) has a nonzero component on that generic profile. It could be supported on the additional divisor \(S=0\), including the punctual nilpotent locus. Those possibilities are precisely the first residual term in (22). The argument rules out a purity explanation for a nonzero regular component; it does not invent such a component or give it a new entropy rate.

## Same highest-weight multipliers

There is a useful variant closer to the representation labels in [signed-parity-filter.md](signed-parity-filter.md). Put

\[
O_3=\operatorname{Tr}(\Psi_{12}X^3),
\qquad
E_3=P_2\operatorname{Tr}(X^2Y)-P_3\operatorname{Tr}(XY).
\tag{28}
\]

Both are highest-weight vectors of flavor weight \((4,1,0)\), with original charge \((4,1,0,0)\), and have opposite parity. The even raising variation \(Y\mapsto X\) cancels between the two terms of \(E_3\). One has \(\delta O_3=P_4\), \(\delta E_3=0\).

The global regularity proof extends without spectral descent. Let

\[
A(X)=P_2X^2-P_3X-\frac{P_2^2}{N}I,
\qquad E_3=\operatorname{Tr}(YA(X)).
\]

Use the even locally nilpotent dg derivation with generating-field formulas

\[
\nabla_3Y(z)=\bigl(P_2X(z)^2-P_3X(z)\bigr)^0,
\quad
\nabla_3\Psi_{23}(z)
=\bigl(P_2(X(z)\Psi_{13}(z)+\Psi_{13}(z)X(z))-P_3\Psi_{13}(z)\bigr)^0,
\]

and zero on the other generators. Here \(P_2,P_3\) are taken from the zero-derivative \(X\), so they are closed and unchanged by this derivation; at zero derivative order \(\nabla_3Y=A(X)\). The same telescoping commutator calculation as in (12)–(13) proves it commutes with \(Q\). It obeys

\[
\nabla_3E_3=W_3,
\qquad
W_3=\operatorname{Tr}(A(X)^2)
=\frac{P_2}{N}\left[N(P_2P_4-P_3^2)-P_2^3\right].
\tag{29}
\]

Thus \(E_3\) is injective after inverting \(W_3\), including all nilpotent module thickness. Replacing \((E,O,g,S)\) by \((E_3,O_3,P_4,P_4W_3)\) repeats the entire finite cancellation construction.

The open set is generically nonempty on profiles with at least three distinct eigenvalues. For example, multiplicity \(m=N-2\) at zero and two spectators at \(1,-1\) give \(P_2=P_4=2\), \(P_3=0\), and the bracket in (29) equal to \(4(N-2)\ne0\). The resulting actual mixed-parity pairs have charge shifts \((4,0,0,0)\) or \((8,1,0,0)\), still independent of rank.

The multipliers in (28) have identical highest-weight labels. The kernel \(\ker\delta\), however, is not claimed to be a full \(GL_3\)-submodule. Therefore the general cancelling subquotient need not be a sum of whole flavor irreducibles. If a nonzero highest-weight seed in that kernel is supplied, multiplication by (28) does give opposite-parity highest-weight classes at the same shifted highest weight. Such a seed at a new intensive density is not established here. The unconditional representation conclusion is the bounded depth leakage (11), together with the actual fixed-four-charge cancellation mechanism.

## Entropy scope

At the benchmark, the prior collision/normal quotient already gives a complete error below gravity when replacing the original index by \(\operatorname{sch}\mathcal J_N\). Equation (22) is an exact further replacement of that retained signed character by finite scalar-divisor subquotients; its prior coefficient and Gaussian error are unchanged. One may work on \(\mathcal J_N\) for this identity and use the existing low-depth estimate separately. No unproved stability of the high-depth isotypic summand under \(\delta\) is required.

For actual parity pairs inside \(\mathcal J_N^{>D}\), equation (16) uses the one-unit-deeper source \(\mathcal J_N^{>D+1}\). The established depth projection bounds still apply after that finite change of cutoff. There is no need for a class-dependent discriminant power or an order-\(N^2\) dressing displacement.

The complete residual terms in (22) can still carry quadratic signed entropy. Their multiplicities are not bounded here, and the existence of a regular macroscopic seed at a previously uncontrolled density remains unknown. The new conclusions are the global action preserving the retained collision ideal, the exact finite cancellation subquotient, and the resulting purity obstruction on its regular support.
