# Gauss-law cohomology by color representation

Date: 2026-10-28. Ninth analytic batch. Status: exact low-rank and adjoint-module character calculations, plus two bounded exact rank certificates, awaiting independent review. The entry and current report were read. No report edit or commit was performed. No new full-index entropy rate or density is evaluated.

Every physical color representation is trivial on the center of \(SL_N\). This condition removes a misleading rank-two torsion example. For every physical \(SL_2\) representation, both finite Gauss-law cohomology modules are free and their scalar degrees are explicitly reflected. For every physical \(SL_3\) representation, all three Gauss-law degrees are free and have computed characters in terms of generalized exponents. The adjoint packet has a closed formula at every rank.

These calculations retain the complete physical source when reassembled. Their free summands are not small error terms: the signed source multiplicities remain unevaluated at growing rank. Two exact \(SL_4\) tests also show no middle-degree jump in specified physical packets. They support neither a general flatness theorem nor a claim that physical torsion must occur.

## Representation packet

Use the full principal-section coefficient complex and its commuting Gauss-law derivations from [centralizer-signed-descent.md](centralizer-signed-descent.md). Write

\[
R_N=\mathbb C[P_2,\ldots,P_N],\qquad
\mathcal D_N(x)=\prod_{j=2}^N(1-x^j),\qquad
\ell=N-1,\qquad E_N=\frac{N(N-1)}2.
\tag{1}
\]

For a finite-dimensional \(SL_N\)-representation \(V\), define

\[
K_N^\bullet(V)
=
(R_N\otimes V)\otimes
\Lambda^\bullet\langle\epsilon_1,\ldots,\epsilon_\ell\rangle,
\qquad
d_{\rm G}=\sum_{r=1}^{\ell}\epsilon_r\rho_V(T_r(\Phi)).
\tag{2}
\]

The ghost has scalar weight \(x^{-r}\). The \(V\)-coordinates carry the compensated principal grading. The polynomial operators have scalar degree \(r\), so (2) preserves the original scalar degree. Let \(F_N^q(V)=H^q(K_N^\bullet(V))\), with horizontal degree \(q\) not yet counted as a sign.

At a fixed transverse degree, the full source coefficient space is a finite sum of such representations. Its center action is trivial because every letter is adjoint. Thus only root-lattice representations occur. It is incorrect to test a claimed physical torsion bound using a representation with nontrivial central character.

Let \(K_V(x)\) denote the generalized-exponent numerator in

\[
\operatorname{ch}F_N^0(V)
=\frac{K_V(x)}{\mathcal D_N(x)}.
\tag{3}
\]

The constant-dimension statement needed below is [Ginzburg, arXiv:math/9803141v2, Proposition 4.2](https://arxiv.org/html/math/9803141v2#S4): for a representation whose weights lie in the root lattice, the dimension of invariants under the Lie centralizer is constant on the regular locus and equals the zero-weight multiplicity. The polynomial-freeness and normal-fibre background is also stated in [Ginzburg, arXiv:0710.1443v2, Theorem 4.1.1](https://arxiv.org/html/0710.1443v2#S4). No assertion about all middle Koszul degrees is imported from these results.

In particular, with \(d_V=\dim V[0]\), the bottom and top fibre dimensions are \(d_V\). The top follows by the perfect pairing between coinvariants and invariants of \(V^*\). The corresponding endpoint character is

\[
\operatorname{ch}F_N^\ell(V)
=
\frac{x^{-E_N}K_{V^*}(x^{-1})}{\mathcal D_N(x)}.
\tag{4}
\]

Only the harmonic scalar numerator is reflected in (4). No physical source fugacity is inverted.

The all-rank vector-bundle pairing, its full-source form, and its extension over scalar root-multiplicity at most three are developed in [gauss-law-degree-localization.md](gauss-law-degree-localization.md). The calculations below give explicit characters in the first two ranks and for the adjoint module.

## Exact \(SL_2\) calculation

Let \(V_m=\operatorname{Sym}^m\mathbb C^2\), with highest weight \(m\). The Kostant parameter is \(c\), of scalar degree two, and the single operator is

\[
A_m(c)=\rho_{V_m}(e+cf),\qquad R_2=\mathbb C[c].
\tag{5}
\]

At \(c=0\), \(e\) has a single Jordan block of size \(m+1\). Hence \(A_m(c)\) has an \(m\times m\) minor which is a nonzero constant. All but at most one of its Smith factors are therefore units.

For \(m=2j\), the operator has one zero eigenvalue at every nonzero \(c\), so its rank is \(2j\) everywhere. Its kernel and cokernel are free of rank one. The degree-zero invariant generator has generalized exponent \(j\), and the compensated character of \(V_{2j}\) is

\[
\chi_{2j}^{\rm comp}(x)=\sum_{a=-j}^{j}x^a.
\tag{6}
\]

The two-term Euler identity gives the complete graded answer:

\[
\boxed{
F_2^0(V_{2j})\cong x^jR_2,\qquad
F_2^1(V_{2j})\cong x^{-j-1}R_2.}
\tag{7}
\]

Indeed,
\((1-x^{-1})\sum_{a=-j}^{j}x^a=x^j-x^{-j-1}\).
The ghost weight \(x^{-1}\) is already included in \(F_2^1\).

For contrast, take \(m=2j+1\). The generic operator is invertible. Its determinant is a nonzero constant times \(c^{j+1}\), as follows from the eigenvalues
\((m,m-2,\ldots,-m)\sqrt c\). The Smith calculation then gives

\[
\boxed{
F_2^0(V_{2j+1})=0,\qquad
F_2^1(V_{2j+1})
\cong
x^{-j-3/2}R_2/(c^{j+1}).}
\tag{8}
\]

Half-integer scalar degrees here refer to the double-cover compensated action. These modules have nontrivial \(SL_2\) center character and do not occur in the physical adjoint-built source. Formula (8) is consequently not a physical torsion obstruction.

The complete physical rank-two higher Gauss-law module is torsion-free horizontally, before the remaining differential \(Q\) is applied. This does not imply that its \(Q\)-cohomology, or its signed Euler coefficients, vanish.

## Exact physical \(SL_3\) character

Let \(V\) be any finite-dimensional \(SL_3\)-representation with trivial center action. There are two Gauss-law operators. At every point of the Kostant base,

\[
\dim H^0=d_V,\qquad
\dim H^2=d_{V^*}=d_V.
\tag{9}
\]

The cochain dimensions are
\(\dim V,2\dim V,\dim V\). Euler invariance therefore forces

\[
\boxed{
\dim H^q=\binom2q d_V,\qquad q=0,1,2,}
\tag{10}
\]

on every fibre. Equivalently, both differentials in the three-term family have constant rank. Their kernels and images are vector bundles, and the cohomology modules are locally free over \(R_3=\mathbb C[P_2,P_3]\). Their positive grading then gives homogeneous free bases.

Let \(\chi_V^{\rm comp}(x)\) be the principal compensated color character. It can be evaluated at \(\operatorname{diag}(x^{-1},1,x)\); the representation is trivial on the center, so this is an integer grading. Set

\[
\begin{aligned}
P_{V,0}(x)&=K_V(x),\\
P_{V,2}(x)&=x^{-3}K_{V^*}(x^{-1}),\\
P_{V,1}(x)&=
K_V(x)+x^{-3}K_{V^*}(x^{-1})
-(1-x^{-1})(1-x^{-2})\chi_V^{\rm comp}(x).
\end{aligned}
\tag{11}
\]

Then

\[
\boxed{
\operatorname{ch}F_3^q(V)
=\frac{P_{V,q}(x)}{(1-x^2)(1-x^3)},
\qquad q=0,1,2.}
\tag{12}
\]

All coefficients of each \(P_{V,q}\) are nonnegative integers: they are the degrees of a homogeneous free basis. The formula for \(q=1\) follows from the finite Koszul Euler identity, not from a claim of parity purity. Formula (12) computes every horizontal degree for every physical rank-three color packet.

For \(\ell\ge3\), the endpoint dimensions and the Euler identity alone no longer determine the middle dimensions. Additional middle-degree jumps can occur in a general family of complexes with the same endpoint data. No theorem excluding them for every physical representation is proved here.

## Adjoint packet at every rank

The adjoint module admits an additional exact reduction. It is convenient to calculate first on \(\operatorname{End}\mathbb C^N\), then remove its trivial direct summand. Let \(L\) and \(R\) denote left and right multiplication by the universal companion matrix \(\Phi\). These operators commute, and

\[
L^r-R^r
=(L-R)H_{r-1}(L,R),\qquad
H_{r-1}(L,R)=\sum_{j=0}^{r-1}L^{r-1-j}R^j.
\tag{13}
\]

The commuting coefficient algebra permits an invertible triangular change of exterior basis in the Koszul complex. Namely,

\[
\epsilon_1'
=\epsilon_1+
\sum_{r=2}^{N-1}H_{r-1}(L,R)\epsilon_r,
\qquad \epsilon_r'=\epsilon_r\ (r\ge2).
\tag{14}
\]

Every summand in \(\epsilon_1'\) has scalar degree minus one. The new sequence is \(L-R\) followed by \(N-2\) zero operators. No approximation or specialization of \(\Phi\) has been made.

The kernel of \(L-R\) has basis
\(\mathbf1,\Phi,\ldots,\Phi^{N-1}\), of scalar degrees \(0,\ldots,N-1\). Its cokernel pairs perfectly with that kernel under the trace form, because the commutator has constant rank on the regular companion section. Including the first ghost, its degrees are \(-1,\ldots,-N\).

Write \(e_q(x^{-2},\ldots,x^{-(N-1)})\) for the elementary symmetric polynomial, with \(e_0=1\) and \(e_q=0\) outside its allowed range. After subtracting the trivial matrix summand, the result is

\[
\boxed{
\begin{aligned}
\operatorname{ch}F_N^q(\mathfrak{sl}_N)
=\frac1{\mathcal D_N(x)}
\bigg[
&\left(\sum_{k=1}^{N-1}x^k\right)
e_q(x^{-2},\ldots,x^{-(N-1)})\\
+&\left(\sum_{k=1}^{N-1}x^{-k-1}\right)
e_{q-1}(x^{-2},\ldots,x^{-(N-1)})
\bigg].
\end{aligned}}
\tag{15}
\]

All these modules are graded free. The temporary use of \(\operatorname{End}\mathbb C^N\) is an algebraic direct-sum calculation; the final result is exactly for the traceless physical adjoint.

This formula evaluates the single-adjoint source packet at every rank. It does not extend to an arbitrary tensor packet by multiplying characters: the Gauss-law derivations act diagonally on a tensor product, and its Koszul cohomology is not the tensor product of the individual cohomologies.

## Complete physical source assembly

Keep \(g(X)=f(X)-x\) exactly as in the original index, with \(q=xuv/p\). Decompose its full signed coefficient representation as

\[
\operatorname{PE}[g(X)\chi_{\rm adj}(z)]
=\sum_\mu M_{N,\mu}(X)\chi_\mu(z).
\tag{16}
\]

At each fixed transverse degree, this is a finite representation-ring identity. All scalar powers in the source, every derivative mode, and every physical exterior sign remain in the multiplicities \(M_{N,\mu}\).

For the explicitly computed ranks,

\[
\boxed{
\chi_Q(F_N^q)
=\sum_\mu
M_{N,\mu}(X)\,
\operatorname{ch}F_N^q(V_\mu),
\qquad N=2,3.}
\tag{17}
\]

The remaining \(Q\)-differential can mix these representation packets through scalar coefficients. That does not affect (17): it is their finite-charge Euler character, so it can be computed before that differential.

For \(N=2\), write \(M_j=M_{2,2j}\). Equations (7) and (17) give

\[
\boxed{
\mathcal I_2(X)
=\frac{\sum_{j\ge0}M_j(X)x^j}{1-x^2},
\qquad
\chi_Q(F_2^1)
=\frac{\sum_{j\ge0}M_j(X)x^{-j-1}}{1-x^2}.}
\tag{18}
\]

The \(x\)-dependence inside \(M_j(X)\) is unchanged. Reflecting it as well would alter the physical source. The difference of the two expressions in (18) is the previously evaluated auxiliary total.

Formula (17) similarly computes both higher horizontal degrees for \(SL_3\) using (11). It is not a large-rank estimate: the signed multiplicities in (16) still require evaluation as the color rank and charge grow.

## Two bounded physical rank-four tests

Two exact tests were made to decide whether a small physical packet already disproves middle-degree flatness. They are not numerical entropy searches.

For \(V=\operatorname{End}(\mathbb C^4)^{\otimes3}\), identify the principal-nilpotent action with multiplication on

\[
A=\mathbb C[s_1,s_2,s_3,t_1,t_2,t_3]/
(s_1^4,s_2^4,s_3^4,t_1^4,t_2^4,t_3^4).
\tag{19}
\]

The three operators are
\(p_r(s)-p_r(t)\), \(r=1,2,3\). This is a \(4096\)-dimensional physical representation. Its zero-weight multiplicity is

\[
4+12\cdot9+4\cdot36=256,
\tag{20}
\]

obtained by matching the three positive and three negative color labels as multisets.

The exact modular middle-differential rank is \(7680\). This is already the characteristic-zero upper bound: the bottom rank is \(4096-256\), while semicontinuity from the generic torus requires middle cohomology dimension at least \(3\cdot256\). A rank modulo a prime is a lower bound for the rational rank. Thus the two bounds meet and certify

\[
\boxed{
\dim H^\bullet=(256,768,768,256).}
\tag{21}
\]

The [script](../tmp/gauss_law_tensor_probe.py) and [certificate](../tmp/gauss_law_tensor_probe.json) retain every graded matrix rank and the exact prime. No characteristic-zero equality is inferred merely from agreement of several primes.

The second representation is
\(V=\operatorname{Sym}^4(\Lambda^2\mathbb C^4)\), of dimension \(126\). It has trivial center action and occurs in \(\operatorname{End}(\mathbb C^4)^{\otimes4}\): the self-duality of \(\Lambda^2\mathbb C^4\), with its determinant twist, realizes it as a direct summand after balancing two factors against two dual factors. Its zero-weight multiplicity is six, represented by the three four-cycles and the three doubled perfect matchings on four labels.

Direct rational matrix ranks of the three Koszul differentials are
\((120,240,120)\), so

\[
\boxed{
\dim H^\bullet=(6,18,18,6).}
\tag{22}
\]

The corresponding [script](../tmp/gauss_law_wedge_probe.py) and [certificate](../tmp/gauss_law_wedge_probe.json) use exact rational arithmetic.

Both packets therefore have the generic Betti dimensions at the principal nilpotent point. The contracting scalar action and upper semicontinuity then give the same dimensions throughout the Kostant base. Since each physical irreducible summand has a nonnegative possible jump, no summand of either packet has a middle-degree jump.

These finite statements do not prove general physical flatness at \(SL_4\), or at larger rank. No torsion counterexample was found in these tests, and none is claimed.

## Remaining large-rank question

The calculations show why torsion alone is not an adequate target. The entire physical rank-two and rank-three higher correction is horizontally free; at every rank the adjoint packet is free as well. Nevertheless, its complete signed source sum is not determined by the rank or number of free generators.

The large-rank problem still requires either a uniformly computed graded middle character for every representation contributing at quadratic source degree, or a direct signed estimate of the complete assembly (16)–(17). A generic torus exterior algebra gives only ungraded ranks and does not supply those scalar degrees or the physical cancellations. Conversely, an example with nontrivial center, such as (8), cannot establish a failure in the actual adjoint-built family.

No complete entropy bound follows from the two rank-four certificates. They delimit the representation-theoretic obstruction precisely and support retaining general physical middle-degree flatness as a possible theorem to investigate, rather than assuming it fails.
