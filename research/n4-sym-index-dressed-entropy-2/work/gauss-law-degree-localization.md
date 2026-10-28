# Gauss-law endpoint duality and degree localization

Date: 2026-10-28. Ninth analytic batch. Status: exact endpoint and support results, awaiting independent review. The entry and current report were read in full. No new full-index entropy bound or equality region is proved.

For every finite coefficient representation occurring in the original source, the degree-zero and top-degree Gauss-law cohomology modules are free over the scalar invariant ring. They have a perfect dual pairing. This evaluates the full signed top-degree channel as a scalar-reference reflection of the harmonic source character, with the physical source left unchanged.

All Gauss-law degrees are locally free, with the generic binomial dimensions, wherever the scalar characteristic polynomial has no root of multiplicity four or greater. Any intermediate-degree failure of this property must therefore lie over the multiplicity-at-least-four locus. This is a statement about the finite Gauss-law complex before the original \(Q\)-cohomology; it does not make its higher signed correction small.

For the parent route's single Gauss-law operator, the unshifted cokernel has a canonical torsion submodule and a free quotient given by the same endpoint dual. Its torsion can have additive weight resonances away from eigenvalue collisions at the cochain level. The complete \(Q\)-cohomology of that torsion is nevertheless supported on the scalar discriminant. The free quotient and the aggregate correction still require a signed entropy estimate.

## Actual coefficient representation

Let

\[
R=\mathbb C[P_2,\ldots,P_N],\qquad
r=N-1,\qquad e=\frac{N(N-1)}2,\qquad
D_N(x)=\prod_{j=2}^N(1-x^j).
\tag{1}
\]

On the principal Kostant section, let
\(\mathfrak a=\operatorname{Lie}J\) have the basis of traceless powers of the scalar matrix,
\[
T_j(\Phi)=\Phi^j-\frac1N\operatorname{Tr}(\Phi^j)\mathbf1,
\qquad 1\le j\le r.
\tag{2}
\]

Its basis weights are \(x^j\), and the dual exterior variables have weights \(x^{-j}\).

At fixed transverse degree \(D=a_2+a_3+a_4\), the complete coefficient alphabet gives a finite sum of finite-dimensional \(SL_N\)-representations. Each representation is formed from tensor, symmetric, and exterior powers of the adjoint. Consequently its center acts trivially, or equivalently its weights lie in the root lattice. All derivative modes and all physical fermion signs are included in this assertion.

For one such representation \(V\), with its external physical monomial temporarily separated, put

\[
M(V)=R\otimes V,\qquad
\mathcal K^q(V)=M(V)\otimes\Lambda^q\mathfrak a^\vee,
\qquad
d_{\rm G}=\sum_{j=1}^r\epsilon_j\rho_V(T_j(\Phi)).
\tag{3}
\]

The scalar grading of \(M(V)\) is the compensated grading on the principal section. Let
\[
F^q(V)=H^q(\mathcal K^\bullet(V),d_{\rm G}).
\tag{4}
\]
The representation \(V^\vee\) below is the contragredient gauge representation. Its external source monomial is not inverted.

## Constant endpoint rank

The primary input is [Ginzburg, arXiv:math/9803141v2, Proposition 4.2](https://arxiv.org/html/math/9803141v2#S4): for a finite representation with weights in the root lattice, the dimension of its invariants under the Lie centralizer is constant on the entire regular scalar locus. At a regular semisimple scalar this is the dimension of the zero-weight space. Every scalar on the Kostant section is regular, so

\[
\dim V^{\mathfrak g^\Phi}=\dim V[0]=:m_V
\quad\text{at every point of }\operatorname{Spec}R.
\tag{5}
\]

The first differential in (3) therefore has constant rank. Its common kernel

\[
K(V)=F^0(V)
\tag{6}
\]

is a vector subbundle of \(M(V)\), and formation of this kernel commutes with every scalar specialization. The original covariant interpretation in [universal-centralizer-descent.md](universal-centralizer-descent.md) identifies it with

\[
K(V)\cong(\mathbb C[\mathfrak{sl}_N]\otimes V)^{SL_N}.
\tag{7}
\]

Kostant's separation theorem makes (7) a graded free \(R\)-module of rank \(m_V\). The same primary source proves this freeness in Section 4. Write its generalized-exponent polynomial as

\[
K_V(x)=\sum_{\ell=1}^{m_V}x^{d_\ell(V)},
\qquad
\operatorname{ch}K(V)=\frac{K_V(x)}{D_N(x)}.
\tag{8}
\]

The degrees \(d_\ell(V)\) are nonnegative because (7) is an ordinary polynomial covariant module.

The last differential has constant corank as well. Pair \(M(V)\) with \(M(V^\vee)\). The annihilator of \(\sum_j\rho_V(T_j)M(V)\) is precisely \(K(V^\vee)\). Equation (5) for \(V^\vee\) gives constant fiber dimension \(m_V\), so the quotient is a vector bundle. The resulting pairing is perfect:

\[
\boxed{
F^r(V)
\cong
\operatorname{Hom}_R(K(V^\vee),R)
\otimes_R\det(\mathfrak a^\vee).}
\tag{9}
\]

The determinant character is \(x^{-e}\). In particular,

\[
\boxed{
\operatorname{ch}F^r(V)
=\frac{x^{-e}K_{V^\vee}(x^{-1})}{D_N(x)}.}
\tag{10}
\]

This is a graded \(R\)-dual, not a Matlis dual or an inverse-scalar expansion of \(R\). Its denominator is expanded in nonnegative scalar powers, exactly as in the original chamber.

The argument proves only the endpoint pairing. It does not assume that all intermediate cohomology is free or that its fiber dimensions equal \(\binom rq m_V\).

## Complete signed top channel

Keep the physical variables \(X=(x,u,v,p)\), \(q=xuv/p\), and the complete source
\[
g(X)=f(X)-x.
\tag{11}
\]
Introduce a separate scalar-reference variable \(s\), used only for this representation calculation:

\[
\mathcal H_N(s;X)
=D_N(s)\int_{SU(N)}dU\,
\operatorname{PE}\!\left[(s+g(X))\chi_{\rm adj}(U)\right].
\tag{12}
\]

The physical source \(g(X)\), including its \(x\)-dependence and its balance relation, is held fixed when \(s\) changes. Thus (12) is auxiliary bookkeeping, not an index with a changed physical balance constraint.

At every fixed transverse degree \(D\), the full source is a finite signed sum of finite coefficient representations:
\[
\operatorname{PE}[g(X)\chi_{\rm adj}]_D
=\sum_\gamma(-1)^{p_\gamma}w_\gamma(X)\chi_{V_\gamma}.
\tag{13}
\]
The original nonlinear \(Q\) may mix these packets, but its finite-charge Euler character is still their signed sum. By (8),

\[
\mathcal H_N(s;X)\big|_D
=\sum_\gamma(-1)^{p_\gamma}w_\gamma(X)K_{V_\gamma}(s).
\tag{14}
\]

Consequently (12) is polynomial in \(s\) at fixed \(D\). The positive-root occupation argument in [centralizer-orbit-resolution.md](centralizer-orbit-resolution.md) gives
\[
\deg_s\mathcal H_N(s;X)\big|_D\le(N-1)D.
\tag{15}
\]
The physical scalar degree of the source monomials \(w_\gamma\) is at most \(2D\).

Each homogeneous occupation packet in (13) is self-dual as a gauge representation, because the adjoint has a nondegenerate invariant bilinear form and the corresponding symmetric and exterior powers inherit dualities. Therefore summing (10) with the actual signs gives the exact top Gauss-law Euler channel

\[
\boxed{
\chi_Q(F_N^{N-1})(X)
=
\frac{x^{-e}}{D_N(x)}
\mathcal H_N(x^{-1};X).}
\tag{16}
\]

Here \(\chi_Q\) includes the original physical parity and the weights of the Gauss ghosts, but excludes the extra horizontal sign \((-1)^{N-1}\), as in [centralizer-signed-descent.md](centralizer-signed-descent.md). That sign is inserted only when this channel enters the total Gauss-law Euler sum.

Formula (16) retains every source mode and every original charge. Its numerator at fixed \(D\) has scalar support bounded below by \(-e-(N-1)D\); expanding \(D_N(x)^{-1}\) at zero is therefore coefficientwise finite at every original charge. No infinite localized charge-zero sum appears.

This is a full-channel character identity, but it is not an evaluation of the harmonic character (12). It does not give an entropy upper or lower bound by itself.

## Why scalar reflection does not close the current

The reflected reference in (16) has a prescribed formal order. Compute the positive-root constant term as a polynomial in \(s\) first, and only then substitute \(s=x^{-1}\).

There is a tempting but invalid change of that order. The rational Borel kernel satisfies

\[
R_N(x^{-1},z)=x^eR_N(x,z^{-1}),
\qquad
R_N(s,z)=\prod_{i<j}\frac{1-z_i/z_j}{1-sz_i/z_j}.
\tag{17}
\]

Its positive-root expansion at \(s=0\) does not turn into the unit-torus expansion at \(|x|<1\) under \(s=x^{-1}\). Poles cross the gauge contour.

At \(N=2\), the actual adjoint representation has \(K_{\rm adj}(s)=s\). Formal reference reflection gives \(x^{-1}\). In contrast, (17), integrated on the ordinary unit gauge torus at \(|x|<1\), gives

\[
\operatorname{CT}_{\mathbb T}
\left[\chi_{\rm adj}(z)R_2(x^{-1},z)\right]
=x\,K_{\rm adj}(x)=x^2.
\tag{18}
\]

The same discrepancy occurs in the complete physical source coefficient linear in \(u\), whose source factor is \((1-x)\chi_{\rm adj}\): the two results are \((1-x)x^{-1}\) and \((1-x)x^2\), respectively. Thus this is already a mismatch on an actual physical coefficient packet, rather than an arbitrary invented representation.

Equation (18) is a finite normalization and completion test. It is not an asymptotic counterexample to the entropy proposition. It prevents replacing the top channel by a copy of the original signed current without the crossed-pole term.

## Duality in the intermediate degree

The exterior pairing gives an exact derived identity for the finite free complex (3):

\[
\boxed{
\mathbf R\operatorname{Hom}_R(\mathcal K(V),R)
\simeq
\mathcal K(V^\vee)[r]\otimes\det(\mathfrak a).}
\tag{19}
\]

With cohomology degrees \(0,\ldots,r\), its universal-coefficient spectral sequence is

\[
\boxed{
\operatorname{Ext}_R^p(F^q(V),R)
\Longrightarrow
x^e F^{\,r+p-q}(V^\vee),}
\tag{20}
\]

where the abutment is grouped by total degree \(p-q\). Equation (9) is the perfect endpoint pairing obtained directly from constant rank. In the middle, the terms with \(p>0\) cannot be omitted unless their vanishing is proved.

If all \(F^q(V)\) were projective, (20) would collapse to pairwise graded dualities. That hypothesis is not adopted here for arbitrary rank and arbitrary physical coefficient representation. Even such pairwise dualities would concern a contragredient coefficient complex; they would not identify the original \(Q\) with its transpose or establish cancellation of the physical four-charge Euler coefficients.

## Localization of a possible degree defect

Let \(\mathcal U_{\le3}\subset\operatorname{Spec}R\) be the open locus where every root of the scalar characteristic polynomial has multiplicity at most three. On this locus one has the stronger statement

\[
\boxed{
F^q(V)\big|_{\mathcal U_{\le3}}
\text{ is locally free and commutes with base change},
\qquad
\operatorname{rank}F^q(V)=\binom rq m_V.}
\tag{21}
\]

The proof uses full spectral block factorization, without forming a localized Euler character. Around any point of \(\mathcal U_{\le3}\), take an ordered coprime factorization of the scalar characteristic polynomial. After the corresponding étale base change, the regular scalar is conjugate to regular companion blocks of sizes one, two, or three. Its centralizer Lie algebra splits into the relative scalar center and the trace-free centralizers of those blocks.

Restrict \(V\) to the associated Levi. A nonzero weight for the relative center makes its center Koszul complex contractible, because some center generator acts by a nonzero constant. On its zero-center-weight part, each block representation has weights in the root lattice of the corresponding \(SL_2\) or \(SL_3\). Indeed, a global root-lattice weight has integer coordinates with sum zero; vanishing on the relative center forces the sum within every block to be zero.

For a block of rank one, the two endpoint dimensions from (5) are both \(m\), so its entire Koszul cohomology has dimensions \((m,m)\). For rank two, the endpoints both have dimension \(m\), and the Euler dimension of its three-term Koszul complex is zero. Thus the middle dimension is \(2m\). These dimensions are constant throughout the respective regular block families. Constant rank of their differentials proves local freeness and base change in all degrees.

Tensor these block complexes and the zero-action exterior complex of the relative center. Their cohomology modules are locally free, so Künneth has no higher Tor term. The resulting dimensions are the binomial dimensions in (21). Their zero-weight multiplicity is exactly \(m_V\). Descent along the factorization cover proves (21).

It follows in particular that every higher \(\operatorname{Ext}\) term in (20), and every failure of Gauss-law cohomology base change, is supported on

\[
\mathcal Z_{\ge4}
=\{\text{the scalar characteristic polynomial has a root
of multiplicity at least four}\}.
\tag{22}
\]

For \(N\ge4\), this closed set has codimension three in the scalar invariant base. The assertion does not claim that a defect actually occurs there, nor does it identify that defect with the original collision-torsion subspace after \(Q\)-cohomology.

When \(N=2\) or \(N=3\), (21) applies everywhere, and every Gauss-law cohomology module is graded free. The [companion representation calculation](gauss-law-representation.md) records explicit characters in these ranks. For larger \(N\), (21) is a genuine localization of the possible unresolved middle-degree behavior; it supplies no quadratic entropy estimate on that behavior.

## Comparison with one Gauss-law operator

The parent route reduces the ordinary invariant kernel further to the single operator
\[
A=\rho_V(\Phi).
\tag{23}
\]
Its global kernel equals \(K(V)\). Generically, a nonzero gauge weight \(\mu\) has \(\mu(\Phi)\ne0\), so the kernel equals the full torus-invariant kernel. Torsion-freeness over \(R\) extends the equality globally.

This does not say that the kernel of the specialized matrix \(A(\Phi)\) has constant dimension. Extra zero eigenvalues can occur on additive weight-resonance loci, even when the scalar matrix is regular semisimple. The global module \(K(V)\) is nevertheless a subbundle of \(M(V)\), by the full-centralizer theorem (5).

Let
\[
C_A(V)=M(V)/A M(V)
\tag{24}
\]
be the unshifted cokernel. Pairing with the subbundle \(K(V^\vee)\) gives a surjection \(M(V)\to K(V^\vee)^\vee_R\), and it annihilates \(A M(V)\). Hence

\[
\boxed{
0\longrightarrow T_A(V)
\longrightarrow C_A(V)
\longrightarrow K(V^\vee)^\vee_R
\longrightarrow0.}
\tag{25}
\]

The kernel has generic rank zero. It is precisely the \(R\)-torsion submodule of \(C_A(V)\), because the quotient is projective and torsion-free. Thus (25) splits as a sequence of graded \(R\)-modules, though a chosen splitting need not commute with the original \(Q\).

For the full coefficient complex, \(Q\) is \(R\)-linear and commutes with \(A\). It therefore preserves the canonical torsion subcomplex \(T_A\) and induces a differential on the quotient. There is no need to assume that \(Q\) is self-dual. The quotient's signed cochain character is determined packetwise by (8):

\[
\operatorname{sch}(C_A/T_A)
=\frac{\mathcal H_N(x^{-1};X)}{D_N(x)}.
\tag{26}
\]

The degree-one single Gauss-law ghost contributes an additional factor \(x^{-1}\), in place of the top-degree factor \(x^{-e}\) in (16). Equation (26) evaluates the free quotient's Euler character as a reflected harmonic character; it does not make that character small.

## Resonance torsion after the original differential

Let \(\Delta\) be the scalar discriminant. On the ordered regular-semisimple cover obtained after inverting \(\Delta\), decompose the complete finite-\(D\) coefficient complex into torus weights:

\[
M_D=\bigoplus_\mu M_{D,\mu},
\qquad
A|_{M_{D,\mu}}=\mu(\lambda_1,\ldots,\lambda_N).
\tag{27}
\]

The original \(Q\) preserves these weights and commutes with multiplication by the scalar base. On this cover, (25) identifies its torsion part exactly with

\[
T_{A,D}
\cong
\bigoplus_{\mu\ne0}
M_{D,\mu}/\mu(\lambda)M_{D,\mu}.
\tag{28}
\]

These summands can be nonzero on additive resonance hyperplanes \(\mu(\lambda)=0\) where no pair of scalar eigenvalues coincides. They are therefore not cochain modules supported only on the discriminant.

After the full \(Q\)-differential, however, the conclusion changes. The [finite normal contraction](torsion-finite-stratum.md) at the regular-semisimple scalar contracts every off-diagonal pair, keeping all positive derivative modes and every nonlinear term. It is equivariant for the diagonal torus. Its surviving Cartan alphabet has torus weight zero. Therefore

\[
H_Q(M_{D,\mu})=0\qquad(\mu\ne0)
\tag{29}
\]

over this root-localized cover. The complex \(M_{D,\mu}\) is bounded and consists of finite free modules. A bounded acyclic complex of projective modules is contractible: split its terminal surjection and continue inductively. Its contracting homotopy is linear over the scalar base, so it passes to the quotient by \(\mu(\lambda)\).

Consequently every summand in (28) remains \(Q\)-acyclic, and

\[
\boxed{
H_Q(T_{A,D})[\Delta^{-1}]=0.}
\tag{30}
\]

Faithfully flat descent removes the ordered-root cover. At each fixed \(D\), the module is finitely generated over \(R\), so a power of \(\Delta\) annihilates its \(Q\)-cohomology. No uniform exponent is supplied.

Equation (30) distinguishes a cochain resonance from actual \(Q\)-cohomological support. It uses localization only for a module-vanishing proof, not for an Euler series or a coefficient norm. The single-operator torsion correction is an actual \(Q\)-complex; the reflected free quotient and their signed aggregate still need an estimate in the original completion.

## Scope of the remaining estimate

The endpoint pairing, full top-channel reflection, and single-operator torsion sequence are exact original-source statements. They do not replace the source by independent exterior copies or by an unsigned invariant count.

No concentration into one of the full-centralizer middle degrees is proved. No cancellation of the higher correction follows from the generic binomial ranks, from local freeness away from (22), or from the graded duality spectral sequence. Likewise, (30) gives support, not a quantitative bound on the generator multiplicity, nilpotent thickness, or even–odd imbalance on that support.

The strongest new information here is the explicit separation of the free reflected channel from genuine scalar-supported \(Q\)-cohomology in the single-operator cokernel, together with the all-rank endpoint formula (16). The parent single-constraint identity remains the sharper cohomological-degree reduction. Its actual signed cokernel entropy is not evaluated by the present results.

## Source record

* [Ginzburg, arXiv:math/9803141v2, Section 4, Proposition 4.2](https://arxiv.org/html/math/9803141v2#S4) supplies constant regular-centralizer invariant dimensions and the associated Kostant freeness theorem.
* [centralizer-signed-descent.md](centralizer-signed-descent.md) supplies the complete finite Gauss-law bicomplex, physical parity convention, finite original-charge completion, and evaluated total auxiliary factor.
* [centralizer-orbit-resolution.md](centralizer-orbit-resolution.md) supplies the complete harmonic/Borel character and finite root-occupation bound used in (15) and the reflection test.
* [gauss-law-representation.md](gauss-law-representation.md) records the explicit low-rank and adjoint representation calculations.
* [torsion-finite-stratum.md](torsion-finite-stratum.md) supplies the full normal contraction used only to prove the localized vanishing (29).
* The perfect endpoint pairing, full signed reflection (16), possible-defect localization (21)–(22), and single-cokernel torsion proof (25)–(30) are the deductions recorded here.

The original dressed coefficient-window entropy proposition remains unresolved.
