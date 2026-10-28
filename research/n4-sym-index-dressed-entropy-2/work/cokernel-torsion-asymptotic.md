# Collision torsion with complete small-block gluing

Date: 2026-10-28. Tenth analytic batch. Status: exact vanishing, finite nonvanishing tests, and a zero-rate completed image theorem, awaiting independent review. The unit entry and ninth continuation were read in full. No new full-index entropy value is proved.

The actual torsion complex in the one-operator Gauss-law cokernel has no \(Q\)-cohomology on the entire simple-discriminant locus: one double eigenvalue and all other eigenvalues distinct. This includes every normal order and all spectator interactions. The assertion fails for the next collision types. Exact complete two-scalar coefficients give nonzero torsion for a triple cluster and for two distinct double clusters.

Those nonzero contributions can still be assembled with zero quadratic rate. A bounded-pole restriction argument controls the complete image of torsion cohomology on every factorization chart whose blocks have sizes at most three. It keeps all source modes, all normal orders, and the common-image gluing. The remaining torsion is an actual supported subspace on the locus with a scalar root of multiplicity at least four. The free reflected quotient must remain added to this subspace with its original signs; neither summand's macroscopic entropy is evaluated separately.

## Actual torsion object

Let \(\mathscr B_N\) be the full principal-slice coefficient dg algebra, and put

\[
R_N=\mathbb C[P_2,\ldots,P_N],\qquad
A=\mathsf D_1=[\Phi,-],\qquad
C_N^A=\mathscr B_N/A\mathscr B_N,
\qquad
T_N=\operatorname{tors}_{R_N}C_N^A.
\tag{1}
\]

Here \(C_N^A\) is a module cokernel, not a quotient algebra. The original differential \(Q\) commutes with \(A\) and is \(R_N\)-linear, so \(T_N\) is a genuine subcomplex.

At fixed transverse degree
\[
D=a_2+a_3+a_4,
\tag{2}
\]
the full slice algebra is a bounded complex of finite free \(R_N\)-modules, using the critical-complex cohomological grading. Its scalar-compensated letters may have negative scalar weights, but their depth is at least \(-(N-1)D\). Every original charge piece remains finite.

Write
\[
\mathsf H_N=H_Q(T_N),\qquad
\tau_N(a)=\operatorname{sdim}(\mathsf H_N)_a.
\tag{3}
\]
The preceding [degree-localization theorem](gauss-law-degree-localization.md) proves that \(\mathsf H_N\) is supported on the scalar discriminant. The stronger support and actual image bound below concern precisely (3).

## A contraction that descends to torsion

Take an ordered characteristic-polynomial factorization
\[
P_\Phi(T)=\prod_{i=1}^k P_i(T),\qquad
\deg P_i=n_i,\qquad
\mathcal R_\lambda=\prod_{i<j}\operatorname{Res}(P_i,P_j).
\tag{4}
\]
The factor-coefficient ring \(R_\lambda\), with the total trace set to zero, is a polynomial ring in \(N-1\) positive-scalar-weight variables and is finite flat over \(R_N\). Localize at \(\mathcal R_\lambda\). On this chart, the scalar companion module splits into companion blocks of sizes \(n_i\).

The full off-block \(Q\)-contraction from [torsion-finite-stratum.md](torsion-finite-stratum.md) can be chosen to commute with \(A\). At its linear step the inter-block operator is the invertible Sylvester map
\[
L_{ij}(Y)=\Phi_iY-Y\Phi_j.
\tag{5}
\]
Its inverse commutes with the same infinitesimal conjugation. The homotopy acts linearly on each paired letter and preserves the number of positive-\(D\) letters. Take the complete internal differential together with the linear off-block differential as the unperturbed tensor-product complex. The remaining nonlinear cross-block perturbation is \(A\)-equivariant and increases the positive-letter number. At fixed \(D\), its perturbation series terminates. The off-block ideal is differential-stable, so the transferred differential on the internal target is its original complete differential. Hence the resulting projection, corrected inclusion, and homotopy are all linear over \(R_\lambda[\mathcal R_\lambda^{-1}]\), preserve the original charges, and commute with \(A\).

They therefore descend to the module cokernel of \(A\). They also preserve its canonical scalar-base torsion submodule. The latter assertion is elementary: a linear map sends an element annihilated by a nonzero base polynomial to another such element.

Torsion formation commutes with the flat domain base changes here. Indeed, after quotienting a finitely generated module by its torsion, it embeds in a finite-dimensional vector space over the fraction field. Flat base change preserves that embedding, and the resulting localized free module is torsion-free over the new domain.

Thus, on every chart (4), there is a \(Q\)-homotopy equivalence

\[
\boxed{
T_N\otimes_{R_N}R_\lambda[\mathcal R_\lambda^{-1}]
\simeq
T_\lambda[\mathcal R_\lambda^{-1}],}
\tag{6}
\]

where \(T_\lambda\) is the scalar-base torsion in the single-operator cokernel of the complete block-Levi coefficient algebra. All internal current couplings, central spectator letters, and nilpotent normal directions are retained. Equation (6) is a statement about actual complexes, not equality of separately localized Euler series.

## Exact vanishing on one double cluster

Let \(\mathcal U_{\rm simple}\) be the scalar-base locus consisting of distinct roots or one double root with every other root simple. Its factorization charts have at most one block of size two and all other blocks of size one.

After (6), the surviving dg algebra is the complete \(SL_2\) principal-slice coefficient algebra tensored with its abelian spectator coefficient algebra. The latter has zero \(Q\)-differential and zero \(A\)-action. All relative scalar center parameters are free.

Every finite source packet of the \(SL_2\) algebra is a representation with trivial center, hence a sum of even highest-weight representations. For \(SL_2\), the one operator \(A\) is already the full centralizer Lie algebra. The constant-rank endpoint theorem makes its cokernel a free module over the scalar invariant parameter. This is the explicit rank-two result in [gauss-law-representation.md](gauss-law-representation.md), based on [Ginzburg, arXiv:math/9803141v2, Proposition 4.2](https://arxiv.org/html/math/9803141v2#S4).

Tensoring with the free spectator algebra and localizing cross-resultants preserves this torsion-freeness. The right side of (6) therefore has zero torsion complex. Faithfully flat detection gives

\[
\boxed{\mathsf H_N\big|_{\mathcal U_{\rm simple}}=0.}
\tag{7}
\]

Consequently

\[
\boxed{
\operatorname{Supp}_{R_N}\mathsf H_N
\subset
\{\text{a triple root or at least two distinct double roots}\}.}
\tag{8}
\]

The set in (8) is the singular locus of the discriminant and has codimension at least two. No normal-order truncation was used. In particular this is stronger than merely saying that an additive-weight resonance disappears away from the discriminant.

## Triple-cluster nonvanishing

The stronger statement that all collision torsion vanishes is false. There is an exact calculation at \(N=3\) on the complete two-scalar coefficient face \(v^0p^0\). This face contains only \(\Phi=x\), the even scalar \(Y=u\), and the odd pair-fermion of weight \(xu\). Derivative modes cannot enter: \(v^0\) forces the \(q\)-degree to vanish, and then \(p^0\) forces the other derivative degree to vanish.

For a coefficient representation \(V\), let \(K_V(x)\) be its generalized-exponent polynomial and let \(\chi_V^{\rm pr}(x)\) be its character under the compensated principal grading. The exact kernel–cokernel sequence and the free-quotient pairing from the preceding batch give

\[
\operatorname{ch}T_V
=
\frac{
xK_V(x)+(1-x)\chi_V^{\rm pr}(x)-K_{V^\vee}(x^{-1})
}{D_N(x)}.
\tag{9}
\]

For \(SL_3\), use
\[
\begin{aligned}
\operatorname{Sym}^2(8)&=1+8+27,\\
8\otimes8&=1+2\cdot8+10+\overline{10}+27,\\
\Lambda^2(8)&=8+10+\overline{10}.
\end{aligned}
\tag{10}
\]
The scalar invariant denominator is \(D_3=(1-x^2)(1-x^3)\). The required harmonic polynomials are
\[
K_{10}=K_{\overline{10}}=x^3,\qquad
K_{27}=x^2+x^3+x^4.
\tag{11}
\]

These can be obtained directly from the type-\(A_2\) positive-root constant term. For \(r,s\ge0\), its root-partition polynomial is
\[
P_x(r\alpha_1+s\alpha_2)
=\sum_{j=0}^{\min(r,s)}x^{r+s-j}.
\]
For highest weight \(3\omega_1=2\alpha_1+\alpha_2\), the two nonzero Weyl contributions are \(x^3+x^2\) and \(-x^2\). For highest weight \(2\omega_1+2\omega_2=2\alpha_1+2\alpha_2\), only the identity contribution \(x^4+x^3+x^2\) remains.

Write \(C_j(x)=\sum_{m=-j}^j x^m\). The principal characters are
\[
\chi_{10}^{\rm pr}=C_3+C_1,\qquad
\chi_{27}^{\rm pr}=C_4+C_3+2C_2+C_0.
\tag{12}
\]
For example, the second identity follows by taking the symmetric square of \(\chi_8^{\rm pr}=C_2+C_1\) and subtracting the trivial and adjoint summands.

Equation (9) now yields

\[
\operatorname{ch}T_{10}
=\operatorname{ch}T_{\overline{10}}
=\frac{x^{-1}}{1-x^2},
\qquad
\operatorname{ch}T_{27}
=
\frac{x^{-2}+1-x-x^3}{D_3}.
\tag{13}
\]

The full physical source packet at \(u^2\) is
\[
\operatorname{Sym}^2(8)-x(8\otimes8)+x^2\Lambda^2(8).
\tag{14}
\]
The trivial and adjoint torsion modules vanish. Keeping all the remaining terms from (10) gives

\[
\begin{aligned}
[u^2]\,\operatorname{sch}H_Q(T_3)
&=(1-x)\left(\operatorname{ch}T_{27}
-2x\,\operatorname{ch}T_{10}\right)\\
&=\boxed{x^{-2}-x^{-1}}.
\end{aligned}
\tag{15}
\]

Euler invariance is legitimate at every displayed charge. Thus the \(Q\)-cohomology is nonzero. By (8), its scalar support at rank three is the triple-root point. Equation (15) does not assert a macroscopic lower rate; it proves that this deeper support cannot be deleted by extending (7).

## Two double clusters also contribute

There is a distinct exact nonvanishing test for two separated double clusters. Let \(K_i\) and \(B_i\) denote the signed ordinary-invariant and unprojected Euler series of two complete \(SL_2\) principal-slice complexes. Their individual one-operator cokernels have no scalar-base torsion. Their free quotient characters are therefore

\[
F_i=xK_i+(1-x)B_i.
\tag{16}
\]

For the product algebra, use the sum of the two Gauss operators. Its global kernel is the tensor product of their invariant modules, and the dual free quotient is the tensor product of the two free quotients. The exact torsion Euler series is consequently

\[
\begin{aligned}
\operatorname{sch}H_Q(T_{\rm pair})
&=xK_1K_2+(1-x)B_1B_2-F_1F_2\\
&=\boxed{x(1-x)(K_1-B_1)(K_2-B_2)}.
\end{aligned}
\tag{17}
\]

On the complete two-scalar face, the scalar constants in \(K_i-B_i\) vanish, while
\[
[u](K_i-B_i)=-x^{-1}.
\tag{18}
\]
This follows from \(K_{\rm adj}^{SL_2}(x)=x\) and
\(\chi_{\rm adj}^{\rm pr}=x^{-1}+1+x\), with denominator \(1-x^2\). Therefore

\[
\boxed{
[u^2]\,\operatorname{sch}H_Q(T_{\rm pair})
=x^{-1}-1\ne0.}
\tag{19}
\]

The relative block-center scalar and its complete abelian current tensor freely with this calculation. At the two nilpotent block parameters, the cross-resultant is a nonzero power of the relative center difference. Localizing to distinct centers therefore preserves the nonzero module. Thus (7) does not extend to arbitrarily many disjoint double clusters.

Equations (15) and (19) are local coefficient tests with the complete allowed source on that face. They do not assign either sign to the original index's macroscopic window.

## Bounded-pole global restriction

The nonzero small collision contributions nevertheless have zero quadratic rate after their full gluing is retained. Let
\[
\mathcal P_{N,\le3}=\{\lambda\vdash N:\max_i n_i\le3\}.
\tag{20}
\]
For each such partition, retain the localized target of (6). Define the actual common image

\[
V_{N,\le3}^T
=
\operatorname{im}\left[
\mathsf H_N
\longrightarrow
\bigoplus_{\lambda\in\mathcal P_{N,\le3}}
H_Q(T_\lambda)[\mathcal R_\lambda^{-1}]
\right].
\tag{21}
\]

The localized target spaces may themselves have infinite-dimensional original charge pieces. Equation (21) does not take their Euler characters. It is one actual image of a finite-charge source, and the following prescribed pole bound estimates that image directly.

For a monic factorization (4), the Chinese-remainder map
\[
R_\lambda[T]/\bigl(\prod_iP_i\bigr)
\longrightarrow
\bigoplus_iR_\lambda[T]/(P_i)
\tag{22}
\]
has a polynomial matrix \(S_\lambda\) in the standard power bases. Its determinant is, up to sign, \(\mathcal R_\lambda\). One can see this first on distinct roots by the quotient of the full Vandermonde determinant by the block Vandermonde determinants; polynomiality gives the identity everywhere.

Thus \(S_\lambda^{-1}\) has denominator \(\mathcal R_\lambda\). This change of basis also preserves the compensated original grading: in a power basis, the coefficient of \(T^s\) in the remainder of \(T^r\) has scalar weight \(r-s\), exactly compensating the difference of the global and block basis weights. Conjugating one positive-\(D\) matrix letter introduces at most one such denominator. A cochain of transverse degree \(D\) contains at most \(D\) positive-\(D\) letters. After conjugation and block restriction its image therefore has a representative with

\[
\boxed{\text{denominator dividing }\mathcal R_\lambda^{\,D}.}
\tag{23}
\]

Restriction to the internal block letters is a \(Q\)-chain map and commutes with \(A\). The bound (23) applies to representatives of actual torsion-cokernel classes; no denominator-clearing bound for a primitive is required. To estimate the cohomology image, it suffices to bound the finite vector space of representatives with this prescribed denominator, even if a representative becomes closed only after localization.

The scalar degree of \(\mathcal R_\lambda\) is
\[
d_\lambda=\sum_{i<j}n_in_j\le N^2/2.
\tag{24}
\]
All scalar-base variables in \(R_\lambda\) have positive weights. The internal block letters have scalar depth at least \(-2D\). Hence after multiplying (23) by \(\mathcal R_\lambda^D\), a representative of original scalar charge \(a_1\) has scalar-base polynomial degree at most

\[
B_N(a,D)=(a_1)_++(N^2+2)D.
\tag{25}
\]

This deliberately loose bound is enough. The \(N-1\) positive-weight scalar-base variables contribute at most
\[
\binom{B_N(a,D)+N-1}{N-1}
\tag{26}
\]
monomials. A large prescribed pole order therefore costs only \(O(N\log N)\) at quadratic charges: it enlarges a polynomial scalar base rather than creating extra source colors.

## Complete dimension estimate

The internal Levi color dimension is
\[
m_\lambda=\sum_i n_i^2-1\le3N-1.
\tag{27}
\]
At scalar coefficient radius one, its complete ordinary positive-\(D\) letter count is
\[
\frac{8m_\lambda t}{(1-t)^2}.
\tag{28}
\]
This includes every derivative tower and the odd current letters. Replacing exterior generators by polynomial generators only for an upper bound gives
\[
\log Z_\lambda(e^{-\beta})
\le\frac{8\zeta(3)m_\lambda}{\beta^2}.
\tag{29}
\]
Here \(e^{-s}/(1-e^{-s})^2\le s^{-2}\) was used in each plethystic term.

Optimizing the usual prefix estimate at transverse degree at most \(D\), and including (26) and at most \(2^{N-1}\) partition types, proves

\[
\boxed{
\dim(V_{N,\le3}^T)_a
\le
2^{N-1}
\binom{B_N(a,D)+N-1}{N-1}
\exp\!\left[
(54\zeta(3))^{1/3}(3N)^{1/3}(D+1)^{2/3}
\right].}
\tag{30}
\]

The cokernel and its torsion submodule only decrease the representative-space dimension. The common image in (21) retains every overlap; the direct sum is used solely for the upper bound.

In a fixed original quadratic-charge window, (30) gives
\[
\boxed{
\log\left(1+\sum_{\rm window}\dim(V_{N,\le3}^T)_a\right)
=O_\alpha(N^{5/3}+N\log(N+1))=o(N^2).}
\tag{31}
\]

There is also a complete Gaussian estimate. If
\(z=|a-N^2\alpha|_2\), then
\[
D\le N^2|D(\alpha)|+\sqrt3\,z.
\]
The logarithm of the right side of (30) is bounded by
\[
O_\alpha(N^{5/3}+N\log(N+1))
+O(N^{1/3}z^{2/3})
+O(N\log(1+z)).
\tag{32}
\]
One half of the Gaussian controls the lattice sum. Maximizing the second term in (32) against the remaining quadratic penalty costs \(O_\kappa(N^{3/2})\); the logarithmic term costs \(O_\kappa(N\log(N+1))\). Therefore, for every fixed \(\kappa>0\),

\[
\boxed{
\frac1{2N^2}\log\left(
1+\sum_a
\bigl|\operatorname{sdim}(V_{N,\le3}^T)_a\bigr|^2
e^{-2\kappa|a-N^2\alpha|_2^2/N^2}
\right)\longrightarrow0.}
\tag{33}
\]

No charge tail has been truncated. The estimate does not depend on forming a scalar character of a localized chart.

## The retained supported torsion

Let \(Z_{N,\ge4}\subset\operatorname{Spec}R_N\) be the closed locus where the characteristic polynomial has a root of multiplicity at least four, with radical ideal \(I_{N,\ge4}\). Define

\[
\mathsf K_N^{(4)}
=\Gamma_{Z_{N,\ge4}}\mathsf H_N
=\{h:I_{N,\ge4}^{\,m}h=0
\text{ for some }m\ge1\}.
\tag{34}
\]

The coprime factorization charts with block sizes at most three cover exactly the complement of \(Z_{N,\ge4}\). Equation (6) detects cohomology there, and faithful flatness detects the vanishing of each cyclic module. Hence

\[
\boxed{
0\longrightarrow\mathsf K_N^{(4)}
\longrightarrow\mathsf H_N
\longrightarrow V_{N,\le3}^T
\longrightarrow0.}
\tag{35}
\]

No uniform annihilator exponent or reduced-support replacement is used. All nilpotent thickness stays in (34).

This is distinct from the ninth batch's local-freeness theorem for the cohomological degrees of the full \(N-1\)-operator Gauss-law complex. That theorem concerns coefficient modules before \(Q\)-cohomology and supplies no torsion entropy estimate. Here \(T_N\) is the single-operator torsion subcomplex, \(\mathsf H_N\) is its actual \(Q\)-cohomology, and \(V_{N,\le3}^T\) is only the common restriction image of that cohomology. Its zero rate follows from (23)–(33), not from local freeness.

Writing \(k_N^{(4)}=\operatorname{sdim}\mathsf K_N^{(4)}\), equations (31)–(35) prove equality of both original-order local rates of \(\tau_N\) and \(k_N^{(4)}\), and equality of their complete Gaussian rates at every fixed strength.

To retain the required cancellation with the free quotient, let \(\sigma_N\) denote its actual signed \(Q\)-Euler coefficient array. The one-constraint identity is

\[
\mathcal I_N
=\mathcal E_N^{(1)}
+x^{-1}(\sigma_N+\tau_N),
\tag{36}
\]

where \(\mathcal E_N^{(1)}\) has already been evaluated at zero local and full Gaussian rate. Substituting (35), the original rates are therefore unchanged by the single signed replacement

\[
\boxed{\mathcal I_N\ \rightsquigarrow\
x^{-1}\bigl(\sigma_N+k_N^{(4)}\bigr).}
\tag{37}
\]

The reflected quotient and the deeper torsion are kept in the same signed array. Their individual rates are not identified with the original rate, and neither term is replaced by its dimension.

## Evaluated layer and remaining estimate

The final [reflected-channel calculation](reflected-covariant-asymptotic.md), assembled in [cokernel-signed-asymptotic.md](cokernel-signed-asymptotic.md), evaluates the entire torsion channel near the positive scalar root. Let
\[
\mathcal T_N(X)=x^{-1}\operatorname{sch}H_Q(T_N),
\qquad x=e^{-z/N^2},
\qquad z\in K\Subset\{\operatorname{Re}z>0\}.
\]
Write
\[
\mathcal H(u,v,p)
=\sum_{m\ge1}\left[
1-\frac{(1-u^m)(1-v^m)}
{(1-p^m)(1-(uv/p)^m)}
\right].
\]
Uniformly for every transverse phase at \(|u|=|v|=|p|=t\le t_+<1\), the complete second-order expansion gives
\[
\boxed{
D_N(x)\mathcal T_N(X)
=\frac{z\bigl(e^{z\mathcal H}-1-z\mathcal H\bigr)}{N^2}
+O_{K,t_+}\!\left(
\frac{\sqrt{\log(N+1)}}{N^{5/2}}
\right).}
\tag{38}
\]
Equation (38) includes every source and normal order. It gives eventual nonvanishing wherever its leading coefficient stays away from zero; for example, \(z>0\), \(u=v=t\), and \(p=-t\) give \(\mathcal H>0\). The result is pointwise on a shrinking scalar layer and does not give a full-phase or local coefficient bound. The complete expansion and its uniform error are proved in the linked companion; no new calculation or proof review is performed here.

The present note evaluates the simple-collision torsion as zero and bounds the complete globally glued contribution visible on block sizes at most three at zero quadratic rate. The finite tests (15) and (19) show that this bound controls real nonzero contributions, rather than deleting those collision types by an incorrect vanishing claim.

What remains in (37) can still carry the entire entropy. The macroscopic signed coefficient of the reflected quotient plus the higher-multiplicity torsion has not been evaluated at either the small-charge target or the benchmark. No new original-index lower rate, complete below-gravity upper bound, or equality region is obtained.

## Source record

* [gauss-law-correction-entropy.md](gauss-law-correction-entropy.md) supplies the exact single-constraint identity and the zero-rate auxiliary contribution.
* [gauss-law-degree-localization.md](gauss-law-degree-localization.md) supplies the canonical cokernel torsion/free-quotient sequence and the earlier discriminant support.
* [gauss-law-representation.md](gauss-law-representation.md) supplies the torsion-free \(SL_2\) one-operator calculation.
* [torsion-finite-stratum.md](torsion-finite-stratum.md) supplies the complete cross-block contraction. Its \(A\)-equivariance and passage through the module cokernel and canonical torsion are made explicit above.
* The exact simple-collision vanishing, the two codimension-two tests, prescribed-pole bound, common-image estimate, and full Gaussian transfer are the new deductions of this note.

All conclusions concern the complete original \(SU(N)\) source and its specified four-charge completion. The universal entropy proposition remains unresolved.
