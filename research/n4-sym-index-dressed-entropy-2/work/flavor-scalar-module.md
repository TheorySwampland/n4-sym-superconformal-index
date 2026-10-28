# Scalar annihilator and determinant transport

Date: 2026-10-28. Status: analytic deduction using two newly read primary-source results, not independently reviewed. No new local lower bound for the full signed index is established.

There is an explicit all-rank classical cohomology family for which determinant dressing never vanishes, while a power of the scalar discriminant does vanish. For its displayed generator, the radical scalar annihilator is exactly the discriminant ideal. This excludes freeness over the whole scalar invariant ring and supplies a concrete domain of surviving determinant dressings. Its multiplicity at quadratic charge is still subquadratic in the exponent. Independently, the exact index's determinant difference retains the complete entropy on the inherited ordinary-core region, so injectivity alone cannot make the quotient contribution negligible.

## Source input and scope

Let \(\mathcal C_N\) be the classical BMN complex with differential \(Q_0\), scalar \(\Phi=\phi^1\), and scalar invariant ring

\[
R_N=\mathbb C[\operatorname{tr}\Phi^2,\ldots,
\operatorname{tr}\Phi^N].
\tag{1}
\]

The following two inputs are kept separate from the new deductions.

* [de Mello Koch–Kim–Liu, arXiv:2610.21592v2, Theorem 3.1 and equations (73), (90), (91)](https://arxiv.org/html/2610.21592v2#S3) construct a nonzero fortuitous class \(v_N^{(K)}=[O_N^{(K)}]\) for every \(N\ge3\), \(K\ge13\). A block restriction \(\rho_t:\mathcal C_N\to\mathcal C_2[t]\) preserves exact and stable classes. With \(2+\sum_{a=3}^Nb_a=0\), \(u=\tfrac12\operatorname{tr}(\varphi^1)^2\), it gives
    \[
    \rho_t(O_N^{(K)})
    =\prod_{a=3}^N\bigl(t^2(1-b_a)^2-u\bigr)^K O_{24},
    \tag{2}
    \]
    where \([O_{24}]\ne0\) is the fortuitous \(SU(2)\) threshold class.
* [Kibe–van Leuven–Mathieson, arXiv:2610.22332v2, §6.2, equation (111)](https://arxiv.org/html/2610.22332v2#S6.SS2) prove that every classical multi-trace class with zero Cartan restriction is annihilated by some power of the discriminant
    \[
    \Delta_N(\Phi)=\prod_{a<b}(\lambda_a-\lambda_b)^2.
    \tag{3}
    \]
    The power is at fixed rank and for the chosen class; no uniform charge/rank bound is supplied. The result includes derivative letters but concerns \(Q_0\), not an assertion of quantum survival.

Only these stated inputs are imported. The scalar-module rationality in the pinned old [scalar-module.md](../../n4-sym-index-dressed-entropy/work/scalar-module.md) concerns the exact Euler series, and does not assert interacting-cohomology freeness. The proof below does not replace that distinction.

## Determinant survives on the detected family

The same block restriction sends

\[
\Phi\longmapsto(\varphi^1+tI_2)
\oplus t\,\operatorname{diag}(b_3,\ldots,b_N).
\tag{4}
\]

For \(D_N=\det\Phi\) and \(B=\prod_{a=3}^Nb_a\),

\[
\boxed{\rho_t(D_N)=B\,t^{N-2}(t^2-u).}
\tag{5}
\]

Choose the spectator parameters with \(B\ne0\) and every \(b_a\ne1\); for example \(b_a=-2/(N-2)\). The polynomial (5) has degree \(N\) in \(t\), with nonzero scalar leading coefficient \(B\). Multiplication by it is injective on \(H(\mathcal C_2)[t]\): the highest nonzero coefficient of any vector-valued polynomial cannot disappear under multiplication by a polynomial whose leading coefficient is an invertible scalar. This argument does not require multiplication by \(u\) to be injective.

Consequently every class detected nontrivially by \(\rho_t\) remains nonzero after any number of determinant multiplications. In particular,

\[
\boxed{D_N^r v_N^{(K)}\ne0
\quad(N\ge3,\ K\ge13,\ r\ge0).}
\tag{6}
\]

These classes remain fortuitous. If \(h=2K(N-2)\), the coefficient of \(t^{h+rN}\) in their restriction is

\[
B^r\prod_{a=3}^N(1-b_a)^{2K}[O_{24}],
\tag{7}
\]

which is nonzero. A stable ancestor would give a stable ancestor for this coefficient at rank two, contrary to the imported detector property.

The relevant index charges in the BMN equal-spin sector are

\[
(a_1,a_2,a_3,a_4)
=(4+2K(N-2)+rN,\ 4,\ 4,\ 0).
\tag{8}
\]

Thus fixed \(K\) and \(r\asymp N\) give actual surviving classical classes at quadratic scalar charge through all ranks. Their intensive transverse charges tend to zero. Equation (6) proves survival of this family, not injectivity on the entire cohomology or a lower bound on an already-signed index coefficient.

## Scalar annihilator

Let

\[
I_{N,K}=\operatorname{Ann}_{R_N}(v_N^{(K)}).
\tag{9}
\]

Then

\[
\boxed{
I_{N,K}\subseteq(\Delta_N),\qquad
\Delta_N^{k_{N,K}}\in I_{N,K}\text{ for some }k_{N,K}\ge1,
\qquad
\sqrt{I_{N,K}}=(\Delta_N).
}
\tag{10}
\]

For the first inclusion, take a homogeneous scalar invariant \(F\in I_{N,K}\) of scalar degree \(d\). The coefficient of the highest possible power \(t^d\) in \(\rho_t(F)\) is the scalar

\[
F\bigl(\operatorname{diag}(1,1,b_3,\ldots,b_N)\bigr).
\tag{11}
\]

Multiplying (2) shows that the coefficient of \(t^{d+h}\) in \(\rho_t(FO_N^{(K)})\) is (11) times the nonzero coefficient of \([O_{24}]\) in (2). Since \(FO_N^{(K)}\) is exact, this coefficient must vanish in cohomology. Therefore (11) vanishes for every generic choice of \(b_a\) satisfying the trace constraint.

After scaling, these spectra cover a dense subset of the scalar discriminant hypersurface: they have precisely one repeated eigenvalue, and that eigenvalue can be taken nonzero. The discriminant is irreducible and squarefree in the coefficients of a monic traceless characteristic polynomial. One direct verification is to parameterize a polynomial with one double root and its remaining roots, imposing the trace constraint. The parameter space is irreducible and maps densely to the discriminant locus; at a generic double root, a perturbation splitting that root makes the discriminant vanish to first order in the coefficient-space normal parameter. Its vanishing ideal is consequently \((\Delta_N)\). Thus \(\Delta_N\mid F\).

The class and differential are homogeneous in the conserved index-charge grading, and multiplication by a degree-\(d\) polynomial in \(R_N\) shifts that charge by \(d e_1\). Distinct homogeneous degrees of \(F\) therefore cannot mix in an exactness relation, so the annihilator is graded by \(d\) and the inclusion holds for arbitrary \(F\) as well. This does not treat the number of scalar letters as a grading preserved by \(Q_0\).

For the second inclusion in (10), the displayed class has zero Cartan restriction. On diagonal letters the effective two-colour fermions in the source construction are all odd scalar multiples of a single traceless diagonal matrix. Each summand of the threshold expression contains a squared such fermion, and vanishes. The source's polynomial continuation then gives zero Cartan restriction for \(O_N^{(K)}\). The discriminant-torsion input applies and supplies \(k_{N,K}\). Combining the two inclusions proves the radical identity.

The support statement in (10) is over the invariant ring of **one scalar**. It does not determine support in the joint commuting-scalar space or the full Coulomb moduli space.

Because \(\deg\Delta_N=N(N-1)\), no nonzero homogeneous scalar invariant of smaller degree annihilates the displayed generator. Equivalently, for each \(d<N(N-1)\), the vector-space map

\[
(R_N)_d\longrightarrow H(\mathcal C_N),\qquad
F\longmapsto Fv_N^{(K)}
\tag{12}
\]

is injective. This is a statement about linear independence of dressings of this generator at that degree. It does not imply that every invariant outside \((\Delta_N)\) acts injectively on the whole cyclic module: (10) alone does not exclude embedded associated primes or prove that the annihilator is primary. The determinant tower (6) instead follows from the direct restriction argument.

## Multiplicity at the entropy scale

The entire cyclic scalar module is a quotient of a shifted copy of \(R_N\), so, for fixed \(L\), its number of dressings through scalar degree \(LN^2\) is at most

\[
\sum_{d\le LN^2}[x^d]\prod_{j=2}^N(1-x^j)^{-1}
\le(LN^2+1)\exp\left(\pi\sqrt{2LN^2/3}\right)
=\exp[O_L(N)].
\tag{13}
\]

This uses only the elementary unrestricted-partition bound. Even allowing every \(K\ge13\) whose seed charge fits a fixed quadratic prefix gives only \(O(N)\) such displayed generators and preserves the bound at speed \(N^2\).

Flavor rotation does not change that conclusion. At fixed total electric degree \(s=O(N^2)\), flavor acts polynomially with degree \(s\) in a \(3\times3\) matrix. The linear span of these action matrices has dimension at most \({s+8\choose8}\), the number of degree-\(s\) monomials in nine matrix entries. Saturating any of the preceding spaces under \(SU(3)\) therefore costs only a polynomial in \(N\). These explicit towers, even with their flavor orbit and all allowed scalar invariants, have zero \(N^2\) entropy.

Thus (6) and (12) provide genuine classical dressing survival at the relevant scalar-distance scale, but their known multiplicity is too small for the requested positive lower rate. Higher quantum differentials and opposite-parity classes in the original index line remain additional issues.

## Exact Euler defect

For a parity-graded cohomology model with scalar multiplication by a degree-\(d\) invariant, let \(K\) and \(C\) denote its kernel and cokernel, graded at the domain and target charges respectively. The degreewise exact sequence gives

\[
\chi_C(x)-x^d\chi_K(x)=(1-x^d)\chi_H(x).
\tag{14}
\]

At classical \(Q_0\), scalar multiplication is a chain map. Formula (14) is the Euler identity for its derived quotient, with both the kernel and cokernel retained. When the Euler series is the exact superconformal index, the right side is the actual signed coefficient difference. This identity does not infer multiplication laws for quantum-corrected cohomology from the classical Leibniz rule.

For determinant multiplication, the exact original array on the right is

\[
b_N(k,\beta)=c_N(k,\beta)-c_N(k-N,\beta),
\qquad B_N=(1-x^N)\mathcal I_N.
\tag{15}
\]

The pinned input [scalar-transport.md, “Entropy on the established open patch”](../../n4-sym-index-dressed-entropy/work/scalar-transport.md) proves that both local rates of \(B_N\) equal the already established positive entropy \(S(\alpha)\) at every point of its ordinary-core open set. This uses the complete original index. In the strict scalar-radius neighborhood employed there, \(1-x^N\) and its inverse are uniformly bounded and nonzero, and the full coefficient localization theorem is preserved.

Consequently a proof that determinant multiplication is injective on all relevant cohomology would identify its cokernel Euler series with an array that still has the full ordinary-core entropy. It would not make the quotient contribution negligible. If a kernel is present, (14) retains both terms, and their separate sizes cannot be discarded either.

The missing input for transport to a dressed target remains a relative bound on the actual signed defect throughout the scalar corridor, or a corresponding phase-coherent estimate in the localized norm. Neither the denominator \(\prod_{j=2}^N(1-x^j)^{-1}\), the survival of the explicit towers, nor the scalar annihilator calculation supplies that bound. No benchmark entropy equality or failure of the original proposition follows.

## Record

The two new literature inputs are pinned above to their v2 versions and used only at their stated classical-cohomology scope. The annihilator inclusion, determinant transport, and counting bounds are deductions in this note. No numerical experiment or independent review was performed.
