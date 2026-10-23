# Hesse classification of the regular torsion Bethe locus

Date: 2026-10-23. At the one-nome specialization, every regular solution of the reduced Bethe equations is either a finite-subgroup configuration of Hong–Liu type or belongs to one of the three explicit linear theta-section families. The latter alternative is possible only when $3\mid N$. The proof uses a threefold elliptic cover to treat every rank, a discrete Fourier decomposition, and the Hesse cubic. This is a classification of the regular reduced solution set, not a prescription for its periods or a proof that singular pole strata contribute nothing. It does not determine the signed index pressure. The new derivation awaits separate review.

## Exact reduced equation and scope

Keep the parameters of [the torsion family](one-nome-torsion-bethe-family-31.md):

$$
\omega=\frac{-5/4+3i\theta/(2\pi)}{51},\qquad
\Delta=17\omega+\frac23,\qquad \theta>0.
$$

Write $E=\mathbb C/(\mathbb Z+\omega\mathbb Z)$ and $a=1/3\in E$. The reduced physical Bethe operator is

$$
S(z)=-\left[\frac{\theta_0(z+a;\omega)}{\theta_0(z-a;\omega)}\right]^3,
\qquad
Q_i=\prod_{j=1}^NS(u_i-u_j)=(-1)^{N-1}.
\tag{1}
$$

The full central-shift sum selects these reduced equations: [Aharony–Mamroud–Nowik–Weissman, section 3, equations (3.2)–(3.5)](https://arxiv.org/html/2402.03977v2#S3) gives the exact finite geometric-series projector. The theta specialization in (1) is derived in [the companion Jacobian calculation](one-nome-jacobian-31.md). No large-rank approximation enters (1).

Here **regular** means that the $u_i$ are distinct in $E$ and

$$
u_i-u_j\not\equiv\pm a\pmod{\mathbb Z+\omega\mathbb Z}
\quad(i\ne j).
\tag{2}
$$

Thus every theta ratio in (1) is finite and nonzero, and the Weyl stabilizer is trivial. The term does not require a nonzero Bethe Jacobian: admissible continuous families are included.

Choose lifts with $\sum_i u_i=0$ and form

$$
Q(z)=\prod_{i=1}^N\theta_0(z-u_i;\omega).
\tag{3}
$$

It obeys

$$
Q(z+1)=Q(z),\qquad
Q(z+\omega)=(-1)^Ne^{-2\pi iNz}Q(z).
\tag{4}
$$

Equation (1) is exactly

$$
\left[\frac{Q(u_i+a)}{Q(u_i-a)}\right]^3=-1.
\tag{5}
$$

## Threefold cover

Use

$$
\widetilde E=\mathbb C/(\mathbb Z+3\omega\mathbb Z)
\longrightarrow E.
\tag{6}
$$

The same function $Q$ is now a degree-$3N$ section, with automorphy

$$
Q(z+3\omega)=(-1)^{3N}e^{-6\pi iNz-6\pi iN\omega}Q(z).
\tag{7}
$$

Its zero divisor consists of the three lifts $u_i,u_i+\omega,u_i+2\omega$. Translation

$$
(AQ)(z)=Q(z+a)
$$

preserves (7), at every rank, and satisfies $A^3=1$. Put $\zeta=e^{2\pi i/3}$ and

$$
Q_j=\frac13\sum_{k=0}^2\zeta^{-jk}A^kQ,
\qquad AQ_j=\zeta^jQ_j,
\qquad Q=Q_0+Q_1+Q_2.
\tag{8}
$$

All three components belong to the same degree-$3N$ line bundle on $\widetilde E$.

Condition (2) says that the zero divisors of $Q,AQ,A^2Q$ are pairwise disjoint on this cover. Hence $Q_0,Q_1,Q_2$ have no common zero. Moreover, (5) holds at all $3N$ lifted zeros of $Q$. Indeed, translating $z$ by $\omega$ multiplies the ratio $Q(z+a)/Q(z-a)$ by $e^{-4\pi iN/3}$, whose cube is one.

## Divisor saturation

The elementary Fourier identity

$$
Q^3+(AQ)^3+(A^2Q)^3-3Q(AQ)(A^2Q)
=27Q_0Q_1Q_2
\tag{9}
$$

shows that (5), at a zero of $Q$, is equivalent to $Q_0Q_1Q_2=0$. Exactly one component vanishes at each such zero: two vanishing components would force the third to vanish, contrary to the absence of a common zero.

First assume that none of $Q_0,Q_1,Q_2$ vanishes identically. Let $n_j$ count the zeros of $Q$ assigned to $Q_j$. Each zero of $Q_j$ generates its full three-point $a$-orbit, because $AQ_j=\zeta^jQ_j$. Distinct zeros of $Q$ belong to distinct $a$-orbits by (2). Since $Q_j$ has degree $3N$,

$$
3n_j\le3N,
\qquad n_0+n_1+n_2=3N.
$$

Therefore $n_j=N$ for all $j$. Every zero of every $Q_j$ is accounted for by these three-point orbits. They are simple, and the three component divisors are pairwise disjoint.

At a zero of $Q$ assigned to $Q_0$, one has $Q_1+Q_2=0$, and hence $Q_0^3+Q_1^3+Q_2^3=0$. Cubing removes the $A$-eigencharacters, so this sum also vanishes at the other two points of that orbit. The same holds for the other assignments. Thus the two degree-$9N$ sections $Q_0^3+Q_1^3+Q_2^3$ and $Q_0Q_1Q_2$ have the same complete zero divisor, unless the former is identically zero. In either case their quotient is constant:

$$
\boxed{Q_0^3+Q_1^3+Q_2^3=\lambda Q_0Q_1Q_2}
\tag{10}
$$

for some $\lambda\in\mathbb C$.

## Smooth Hesse curve and subgroup divisor

Because the components have no common zero, they define a holomorphic map

$$
\Phi:\widetilde E\longrightarrow\mathbb P^2,
\qquad z\longmapsto[Q_0(z):Q_1(z):Q_2(z)].
\tag{11}
$$

Its image lies on

$$
C_\lambda:\quad X^3+Y^3+Z^3=\lambda XYZ.
\tag{12}
$$

The map is nonconstant: nonzero sections in three distinct $A$-eigenspaces cannot be proportional. The cubic is smooth unless $\lambda^3=27$. In those exceptional cases it is a union of three lines, every line having all three coefficients nonzero. An irreducible curve mapping into this union must map into one line; that would give a nontrivial linear relation among the three distinct eigensections. Hence $\lambda^3=27$ is impossible here.

The relevant geometry of the Hesse pencil is recorded in [Artebani–Dolgachev, section 2](https://dept.math.lsa.umich.edu/~idolga/hesserev.pdf). The particular flex and degree arguments needed below can also be checked directly.

Since $\Phi^*\mathcal O_{\mathbb P^2}(1)$ is the degree-$3N$ source line bundle, while a hyperplane has degree three on the smooth cubic,

$$
\deg\Phi=N.
\tag{13}
$$

A nonconstant map between smooth genus-one curves is unramified by Riemann–Hurwitz. After choosing compatible origins it is an isogeny. Equivalently, on the complex universal covers its derivative is doubly periodic and entire, hence constant, so it is an affine homomorphism.

The line $X+Y+Z=0$ meets $C_\lambda$ at

$$
P_0=[0:1:-1],\qquad P_1=[1:0:-1],\qquad P_2=[1:-1:0].
\tag{14}
$$

Indeed, on that line $X^3+Y^3+Z^3=3XYZ$, and $\lambda\ne3$. These three points are flexes. For example, the tangent at $P_0$ is $\lambda X+3Y+3Z=0$; substitution into (12) leaves $(1-\lambda^3/27)X^3=0$, proving intersection multiplicity three. The other cases follow by permutation.

Choose $P_0$ as origin on the cubic. The flexes are three-torsion, and collinearity gives $P_0+P_1+P_2=0$. Thus the set in (14) is an order-three subgroup. Its inverse image under the affine isogeny (11) is a coset of a subgroup $\widetilde H\subset\widetilde E$ of order $3N$. But this inverse image is exactly the zero divisor of $Q=Q_0+Q_1+Q_2$.

That divisor is invariant under the deck translation by $\omega$. A subgroup coset invariant under a translation contains that translation in its stabilizer, so

$$
\langle\omega\rangle\subset\widetilde H.
$$

Quotienting by the order-three deck subgroup gives

$$
\boxed{\{u_1,\ldots,u_N\}=u_0+H\subset E,
\qquad |H|=N.}
\tag{15}
$$

Every finite subgroup of $E$ admits the usual Hermite-normal-form presentation underlying the Hong–Liu configurations. Hence (15) is precisely a Hong–Liu type divisor, with the determinant-one center condition retained.

## Vanishing component and rank divisibility

It remains to consider an identically zero component in (8). The automorphy (4) gives

$$
Q_j(z+\omega)=(-1)^Ne^{-2\pi iNz}Q_{j+N}(z),
\qquad j\pmod3.
\tag{16}
$$

If $3\nmid N$, the shift $j\mapsto j+N$ cycles through all three components. One zero component would force all three to vanish, contradicting $Q\ne0$. Thus this alternative is impossible at such ranks.

If $N=3K$, the components individually descend to degree-$N$ sections on $E$. The vanishing of $Q_j$ is exactly

$$
Q\in\ker\!\left(\frac13\sum_{k=0}^2\zeta^{-jk}A^k\right).
\tag{17}
$$

Its projectivization has dimension $2K-1$. The companion [torsion-family note](one-nome-torsion-bethe-family-31.md) proves that each of these three spaces contains a nonempty open set satisfying regularity (2), and every such section solves (5). Two components cannot vanish identically on the regular locus: a pure $A$-eigensection has a translation-invariant zero divisor and violates (2).

Consequently the classification is

$$
\boxed{
\begin{array}{ll}
3\nmid N:&\text{every regular reduced solution is Hong--Liu type};\\[2pt]
N=3K:&\text{every regular reduced solution is Hong--Liu type}\
&\text{or belongs to one of the three admissible }\mathbb P^{2K-1}
\text{ families.}
\end{array}}
\tag{18}
$$

The linear-family alternative is the coordinate-triangle limit of the Hesse pencil, formally $\lambda=\infty$. It must not be confused with the finite singular values $\lambda^3=27$, which were excluded in the nonzero-component case.

## Implication for the signed sum

This result controls the regular reduced root set at every rank and every $\theta>0$ in the stated one-nome family. It does not evaluate the $50^{N-1}$ physical shift sum attached to an isolated root, the generalized residue of a continuous component, or the contribution of a Weyl or chiral-pole stratum excluded by (2). A complete Bethe formula must treat those issues separately; no completeness assertion for an isolated-root-only residue formula is made here.

At the confined control $\theta=2$, [the exact-integral argument](one-nome-bethe-cancellation-30.md) gives a nonzero finite large-rank limit, while [the explicit Jacobian theorem](one-nome-jacobian-31.md) validates a positive-rate individual cyclic summand. For $3\nmid N$, equation (18) removes regular nonstandard continuous roots as a possible explanation. Cancellation must then occur in the complete standard-root and nome-shift organization, or involve excluded singular strata if the relevant contour prescription retains them. At $3\mid N$, the three large continuous components are an additional explicit part of that organization.

No sign or magnitude for the resulting full trace is inferred from the classification. Its practical contribution is an exact finite-dimensional geometric separation of the regular root sectors, replacing an unrestricted search over unknown regular nonstandard roots at this torsion point.

The complementary [full Whittaker trace](one-nome-whittaker-trace-31.md) expresses the complete gauge integral through a finite-rank operator and the [contracting physical source](one-nome-source-contraction-31.md). Its first auxiliary-degree defect is explicit, while the required uniform complex operator estimate remains open. This supplies an alternative formulation of the same cancellation problem without assuming an isolated-root Bethe prescription.
