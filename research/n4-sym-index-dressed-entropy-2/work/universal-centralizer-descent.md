# Universal-centralizer descent and its boundary

Date: 2026-10-28. Eighth analytic batch. Status: exact ordinary descent, exact derived boundary comparison, and evaluated \(SL_2\) group cohomology, awaiting independent review. The entry and current report were read in full. No numerical calculation, report edit, or commit was performed. This note does not evaluate the remaining large-rank signed entropy.

The original full coefficient complex is exactly the ordinary invariant subcomplex of the full matrix-letter complex on the principal Kostant section under its varying universal centralizer. The section complex must retain every transverse matrix entry, derivative mode, and original differential. Contracting its cohomology first and then taking stabilizer invariants is not the same operation.

Actual derived invariants of the universal centralizer include an additional boundary-local-cohomology term. For \(SL_2\), that term is explicitly
\(x^{-1}(\mathbb C[c,c^{-1}]/\mathbb C[c])\) in group-cohomological degree two. It is nonzero, divisible torsion supported at the nilpotent parameter, even though generic stabilizers are tori. The full-current boundary changes an explicitly identified positive physical-grade coefficient. These facts give a concrete test of the completion and descent required by this route.

## Full coefficient object

Let \(G=SL_N\), \(\mathfrak g=\mathfrak{sl}_N\), and let \(S_N\) be the full unprojected coefficient dg algebra used in [the exact CE construction](signed-cohomology-complex.md). The original complex is

\[
C_N=S_N^G,\qquad H_N=H(C_N).
\tag{1}
\]

Separate the closed scalar \(\Phi=\phi^1(0)\). Every remaining coefficient generator has positive transverse degree

\[
D=r+s+\lvert I\cap\{2,3\}\rvert
=a_2+a_3+a_4\ge1.
\tag{2}
\]

At fixed \(D\), only finitely many modes and occupations occur. Consequently, degree by degree in the cohomological grading,

\[
S_{N,D}
=\mathbb C[\mathfrak g]\otimes V_{N,D},
\tag{3}
\]

where \(V_{N,D}\) is a finite-dimensional graded rational \(G\)-module. The differential is \(\mathbb C[\mathfrak g]\)-linear because \(Q\Phi=0\). Its polynomial dependence on \(\Phi\), all nonlinear transverse terms, and every current coupling remain in (3).

Let \(U=\mathfrak g_{\rm reg}\) and \(Y=\mathfrak g\setminus U\). In type \(A\), \(Y\) has codimension three. An elementary dimension check is useful here. For a matrix stratum with \(k\) distinct eigenvalues and full \(GL_N\)-centralizer dimension \(d\), its codimension in the matrix space is \(d-k\). A nonregular matrix has at least one eigenvalue with two Jordan blocks, which gives \(d\ge N+2\), while \(k\le N-1\). Thus \(d-k\ge3\). Equality occurs for one repeated eigenvalue with two size-one blocks and all remaining eigenvalues distinct; imposing trace zero preserves the codimension.

Since \(\mathfrak g\) is normal and the omitted locus has codimension at least two, polynomial functions extend across \(Y\). Applying this to the finite free modules (3) gives

\[
\Gamma(U,\widetilde S_{N,D})=S_{N,D}.
\tag{4}
\]

This is an ordinary section statement, not a vanishing theorem for higher sheaf cohomology.

## Exact ordinary descent

Let \(\kappa:\mathfrak g/\!/G\to U\) be a principal Kostant section, identify its base with

\[
R_N=\mathbb C[P_2,\ldots,P_N],
\tag{5}
\]

and let \(J\) be the smooth commutative group scheme whose fibre at \(b\) is \(G_{\kappa(b)}\). The Kostant section trivializes the regular centralizer gerbe:

\[
[U/G]\simeq BJ.
\tag{6}
\]

The relevant section, smoothness, and coherent-descent results are recorded in [Riche, arXiv:1411.3112v3, Theorem 3.2.2, Proposition 3.3.9, and Proposition 3.3.11](https://arxiv.org/html/1411.3112v3#S3.SS3). In characteristic zero they apply to the present \(SL_N\). Equivalently, \(G\times\kappa(\operatorname{Spec}R_N)\to U\) is smooth and surjective, and its transition group scheme is exactly \(J\).

Define

\[
B_N
=S_N\big|_{\Phi=\kappa(P)}.
\tag{7}
\]

This is the **full unprojected** principal-section coefficient dg algebra. In particular, it contains \(N^2-1\) matrix entries for every positive-\(D\) letter; it is not the reduced linear alphabet or the cohomology of that alphabet. The universal group \(J\) acts by simultaneous conjugation on these coefficient matrices, and \(Q\) is \(J\)-equivariant.

Combining coherent descent with (4) gives an isomorphism of the original dg algebras

\[
\boxed{
C_N\cong B_N^J.}
\tag{8}
\]

The scalar action on the section is the compensated integer action described in [nilpotent-derived-slice.md](nilpotent-derived-slice.md). Compensating conjugation is trivial on the original invariant domain. Thus (8) preserves the original four charges, the physical relation \(pq=x_1x_2x_3\), and the finite original-charge completion.

No exactness of \(J\)-invariants is asserted. The original index is

\[
\boxed{
\mathcal I_N=\operatorname{sch}H(B_N^J),}
\tag{9}
\]

and neither \(H(B_N)^J\) nor the character of the unprojected \(H(B_N)\) may replace the right side.

## A finite infinitesimal kernel

The ordinary invariants in (8) have a useful finite description. The trace-free powers

\[
\kappa(P)^r-\frac1N\operatorname{Tr}\kappa(P)^r\,\mathbf1,
\qquad 1\le r\le N-1,
\tag{10}
\]

form an \(R_N\)-basis of \(\operatorname{Lie}J\). For a companion matrix, this follows directly from its degree-\(N\) minimal polynomial. Write

\[
D_r=[\kappa(P)^r,-]
\tag{11}
\]

for the induced derivations on every positive-\(D\) coefficient matrix and extend them to \(B_N\). They commute with one another and with \(Q\), and have scalar degree \(r\).

One has

\[
\boxed{
B_N^J=\bigcap_{r=1}^{N-1}\ker D_r.}
\tag{12}
\]

The nontrivial inclusion can be checked on the regular-semisimple generic fibre: there \(J\) is a connected torus, and in characteristic zero infinitesimal invariance of a rational representation is equivalent to group invariance. If an element is killed by all \(D_r\), its coaction difference therefore vanishes after inverting the discriminant. But \(B_N\otimes_{R_N}\mathcal O(J)\) is \(R_N\)-torsion-free, because \(B_N\) is free at fixed \(D\) and \(J\) is smooth, hence flat. The coaction difference already vanishes before localization.

This lemma only identifies an ordinary kernel. Higher Lie-algebra cohomology is generally different from rational algebraic-group cohomology. The [finite signed-descent construction](centralizer-signed-descent.md) retains the higher Lie correction explicitly, uses the ghosts of weights \(x_1^{-r}\), and evaluates its total Koszul expression. It does not identify that total with the actual derived \(J\)-invariants considered next.

## Derived descent and the missing boundary

The actual derived regular-locus object is

\[
\mathcal R_N
=R\Gamma(U,\widetilde S_N)^G
\simeq R\Gamma(BJ,\widetilde B_N).
\tag{13}
\]

Here \(G\)-invariants are exact on rational \(G\)-modules; the higher cohomology arises from \(U\), or equivalently from the nonreductive fibres and variation of \(J\). The closed-open local-cohomology triangle is

\[
\boxed{
R\Gamma_Y(\mathfrak g,\widetilde S_N)^G
\longrightarrow C_N
\longrightarrow\mathcal R_N
\longrightarrow
R\Gamma_Y(\mathfrak g,\widetilde S_N)^G[1].}
\tag{14}
\]

At each fixed transverse degree, (14) concerns a bounded complex of coherent modules. This supplies the actual comparison with the original complex; it does not permit deleting its first term.

The group-cohomology spectral sequence has the form

\[
R^p\Gamma_J\!\left(H^q(B_N)\right)
\Longrightarrow
H^{p+q}(\mathcal R_N).
\tag{15}
\]

The abutment is (13), not \(H(C_N)\). Treating (15) as a spectral sequence for the original index without (14) would omit the boundary term. A fixed-centralizer Lie CE model also does not compute (15).

## Exact \(SL_2\) computation

For \(N=2\), write

\[
\Phi=
\begin{pmatrix}0&1\\c&0\end{pmatrix},
\qquad R=\mathbb C[c],\qquad \deg_x c=2.
\tag{16}
\]

Its universal centralizer is

\[
J=\operatorname{Spec}
R[a,b]/(a^2-cb^2-1),
\tag{17}
\]

with multiplication

\[
\begin{aligned}
\Delta a&=a\otimes a+c\,b\otimes b,\\
\Delta b&=a\otimes b+b\otimes a.
\end{aligned}
\tag{18}
\]

The compensated scalar weights are
\(\deg_x a=0\), \(\deg_x b=-1\). A nonzero fibre is a torus. At \(c=0\), the group is \(\mu_2\times\mathbb G_a\).

The regular locus is

\[
\mathfrak{sl}_2^{\rm reg}=\mathbb A^3\setminus\{0\}.
\tag{19}
\]

Thus the group cohomology with trivial coherent coefficients is

\[
H^p(BJ,\mathcal O)
=H^p(\mathbb A^3\setminus\{0\},\mathcal O)^{SL_2}.
\tag{20}
\]

This is rational algebraic-group cohomology, meaning the derived functor of coherent invariants. It is not topological singular cohomology of the variety \(J\).

Let \(P=\mathbb C[\mathfrak{sl}_2]\), with all three linear coordinates of scalar degree one, and let \(\mathfrak m\) be their ideal. The coordinate Čech complex gives

\[
H^0(\mathbb A^3\setminus\{0\},\mathcal O)=P,\qquad
H^2(\mathbb A^3\setminus\{0\},\mathcal O)=H^3_{\mathfrak m}(P),
\tag{21}
\]

with all other cohomology zero.

The residue pairing identifies

\[
H^3_{\mathfrak m}(P)_{-3-d}
\cong P_d^\vee
\tag{22}
\]

equivariantly under \(SL_2\): the adjoint determinant character is trivial. Since \(P^{SL_2}=\mathbb C[c]\), the invariant part of (22) is one-dimensional exactly when \(d=2k\), \(k\ge0\). Multiplication by \(c\) is dual to multiplication by \(c\) on the polynomial ring; it maps each invariant basis vector to the preceding one, after normalization, and kills the top vector.

Consequently the complete answer is

\[
\boxed{
H^p(BJ,\mathcal O)=
\begin{cases}
R,&p=0,\\
x^{-1}\bigl(R[c^{-1}]/R\bigr),&p=2,\\
0,&p\ne0,2.
\end{cases}}
\tag{23}
\]

The notation \(x^{-1}\) denotes a scalar-degree shift. In particular, \(H^2\) has basis \(u_k\), \(k\ge0\), with

\[
\deg_x u_k=-3-2k,\qquad
cu_0=0,\qquad cu_k=u_{k-1}\quad(k\ge1).
\tag{24}
\]

This is a nonzero \(c\)-divisible torsion module. It vanishes on every generic torus fibre but cannot be discarded globally.

In contrast, the one-dimensional abelian Lie algebra of \(J\) has trivial-coefficient CE cohomology

\[
H^0_{\rm Lie}=R,\qquad H^1_{\rm Lie}=x^{-1}R,
\tag{25}
\]

and no higher term. Equations (23) and (25) are explicitly different over \(R\).

## Specialization and the formal logarithm

The rational cobar complex of (17) is termwise \(R\)-flat. For example, its coordinate ring is free over \(R\), with basis \(b^k,ab^k\), \(k\ge0\). Derived specialization is therefore required. The contribution of (23) to the nilpotent fibre is

\[
\operatorname{Tor}_1^R
\left(x^{-1}(R[c^{-1}]/R),R/(c)\right)
\cong x^{-1}\mathbb C,
\tag{26}
\]

in group-cohomological degree one. Thus

\[
H^\bullet(BJ_0,\mathcal O)
\cong\mathbb C\oplus x^{-1}\mathbb C[-1],
\tag{27}
\]

as expected for \(\mu_2\times\mathbb G_a\). Ordinary tensoring the cohomology module in (23) with \(R/(c)\) would miss (26), since the torsion module is \(c\)-divisible.

The same phenomenon explains the formal group logarithm. On the identity component,

\[
\ell(b)
=\frac{\operatorname{arsinh}(\sqrt c\,b)}{\sqrt c}
=b-\frac{cb^3}{6}+\cdots
\tag{28}
\]

is additive. Every term has scalar weight minus one. At finite nilpotent base order the series truncates; in the complete \(c\)-adic Hopf algebra it is an infinite same-charge expression.

Let \(\widehat R=\mathbb C[[c]]\). From the exact sequence
\(0\to R\to R[c^{-1}]\to R[c^{-1}]/R\to0\),
derived \(c\)-adic completion gives

\[
\mathbf L\Lambda_c\bigl(R[c^{-1}]/R\bigr)
\simeq\widehat R[1].
\tag{29}
\]

Accordingly, derived completion of the degree-two term in (23) becomes
\(x^{-1}\widehat R[-1]\). The formal additive degree-one ghost in (28) comes from the global degree-two torsion through derived completion. It is not evidence that the uncompleted algebraic group was a constant additive group.

At the level of original scalar sums, the two cohomology characters in (23) require opposite convergence chambers:

\[
\operatorname{ch}H^0=\frac1{1-x^2}\quad(|x|<1),\qquad
\operatorname{ch}H^2=\frac{x^{-3}}{1-x^{-2}}\quad(|x|>1).
\tag{30}
\]

There is no common absolute-convergence chamber. Combining the two rational functions and re-expanding in one chamber changes the coefficient prescription. Likewise, summing the formal logarithm charge by charge before specifying its completion is not a finite operation.

## Full-current boundary at \(SL_2\)

The calculation extends to the full coefficient complex without dropping a derivative. At fixed transverse degree \(D\), (3) and (21) give the actual boundary dg module

\[
L_{2,D}
=
\left(H^3_{\mathfrak m}(P)\otimes V_{2,D}\right)^{SL_2},
\tag{31}
\]

with the differential induced by the complete original \(Q\). Thus (14) becomes

\[
\boxed{
L_{2,D}[-3]\longrightarrow C_{2,D}
\longrightarrow\mathcal R_{2,D}
\longrightarrow L_{2,D}[-2].}
\tag{32}
\]

All original-charge pieces in (31) are finite: \(V_{2,D}\) is finite-dimensional and the graded pieces in (22) are finite. Hence the Euler consequence of (32) is legitimate coefficient by coefficient:

\[
\boxed{
\operatorname{sch}C_{2,D}
=\operatorname{sch}\mathcal R_{2,D}
-\operatorname{sch}L_{2,D}.}
\tag{33}
\]

Here the character on a derived object includes its sheaf-cohomological sign as well as the original physical parity.

Writing \(f=x+g\), the boundary cochain Euler series also has the exact scalar-reference inversion form

\[
\boxed{
\operatorname{sch}L_2
=x^{-3}
\int_{SU(2)}dU\,
\operatorname{PE}\!\left[
\bigl(x^{-1}+g(x,u,v,p)\bigr)\chi_{\rm adj}(U)
\right].}
\tag{34}
\]

Only the pure scalar factor is inverted; the complete physical source \(g\), including \(q=xuv/p\), is unchanged. The scalar factor in (34) is expanded in negative scalar powers. The identity follows from (22) and self-duality of the adjoint representation; it is not an analytic contour deformation.

There is a concrete positive-physical-grade test of the correction. Put

\[
a^\dagger=(1,2,2,-2),\qquad D(a^\dagger)=2,\qquad
j(a^\dagger)=4.
\tag{35}
\]

The even derivative-scalar letter \(xq=x^2uv/p\) has scalar degree two and transverse degree one. Its unique invariant quadratic has weight
\(x^4u^2v^2p^{-2}\). Multiplying by the local-cohomology socle of weight \(x^{-3}\) gives exactly (35), with coefficient \(+1\). At \(D=2\), no other source monomial has scalar degree four, and every lower local-cohomology basis term would require scalar source degree greater than four. Therefore

\[
\boxed{
[X^{a^\dagger}]\operatorname{sch}L_2=1.}
\tag{36}
\]

The original index coefficient at (35) is zero: physical grade four contains only invariant quadratic zero-derivative scalars, all with fourth charge zero. Equation (33) consequently gives

\[
\boxed{
c_2(a^\dagger)=0,\qquad
[X^{a^\dagger}]\operatorname{sch}\mathcal R_2=1.}
\tag{37}
\]

Thus the derived regular-locus object overcounts an actual positive physical-grade coefficient. Its difference from the original index is not confined to an irrelevant negative-grade tail.

## Completion under block assembly

Even the coefficientwise finiteness of (23) is not stable under naive tensor-product assembly with a shared scalar fugacity. Consider two independent copies of the \(SL_2\) family, with \(c_1,c_2\) both assigned scalar degree two. The degree-two group cohomology contains

\[
R_1\otimes
x^{-1}\bigl(R_2[c_2^{-1}]/R_2\bigr).
\tag{38}
\]

The infinitely many independent vectors

\[
c_1^k\otimes x^{-1}c_2^{-(k+1)},\qquad k\ge0,
\tag{39}
\]

all have scalar degree minus three. Hence (38) has an infinite-dimensional fixed-charge piece after that shared grading.

This is a statement about the explicit product family, not an identification of the full \(SL_N\) universal-centralizer cohomology with that product. It nevertheless rules out a general procedure that separately Euler-counts such derived block terms and then assembles them in the original scalar completion. The complete boundary and its gluing must be combined before applying a coefficient norm.

## Entropy consequence and remaining estimate

The actual original observable is the ordinary invariant complex (8). Its charge pieces remain finite by the original construction. The finite infinitesimal kernel (12) leads to the exact signed correction and the evaluated zero-rate total in [centralizer-signed-descent.md](centralizer-signed-descent.md).

The actual rational derived descent (13) is a different object with the boundary (14). Equations (23), (36), and (39) evaluate that distinction and its completion cost explicitly. They exclude a purported entropy estimate obtained by deleting the boundary, replacing \(J\) by its Lie algebra, or using formal additive descent as though it preserved the uncompleted coefficient series.

No large-rank estimate of the full boundary correction in (14), or of the higher finite Lie correction in the companion construction, has been proved here. Those signed corrections can still contain the entire retained entropy. The ordinary descent is an exact global model of the original index; the \(SL_2\) calculation specifies why its remaining descent terms must be kept.
