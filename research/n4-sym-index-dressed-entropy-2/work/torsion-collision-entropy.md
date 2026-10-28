# Entropy of the complete small-collision contribution

Date: 2026-10-28. Fifth analytic batch. Status: proved collision-support reduction and evaluated signed contribution, awaiting independent review. The entry and current report were reread in full. No numerical calculation, report edit, or commit was performed. The macroscopic signed torsion entropy remains unresolved.

All submacroscopic scalar collision blocks together have zero quadratic entropy, with every normal order and the original Euler signs retained. More precisely, the part of the full cohomology visible where every scalar eigenvalue has multiplicity at most \(M_N=o(N)\) has total dimension \(\exp[o(N^2)]\) through quadratic physical charge. Removing it preserves both original local rates and the complete Gaussian rate at every fixed localization strength.

This is an estimate of an actual contribution, rather than a conditional replacement of a collision stratum by a Levi algebra. The key new step is a complete restriction theorem: ordinary polynomial restrictions to all small block Levis detect exactly the complement of cohomology supported on larger collisions. Spectral localization is used only to prove that detection statement. No localized Euler character is formed.

At the benchmark \(\alpha_*=(5,3,3,0)\), the complete contribution visible on collision blocks of size at most \(N/180\) has local upper rate

\[
4+\frac{121}{72}\zeta(3)<6.026,
\tag{1}
\]

and full Gaussian upper rate below \(6.07\) for \(\kappa\ge4\). Both are below \(S_*=\pi\sqrt{15}/2\). Thus testing the benchmark equality can be restricted to an actual signed torsion subspace supported on a scalar collision of multiplicity greater than \(N/180\).

## Exact supported subspace

Let

\[
A=\mathbb C[z_+,z_-]\otimes\Lambda(\theta_1,\theta_2,\theta_3),
\qquad
C_N=C^\bullet(\mathfrak{sl}_N[A],\mathfrak{sl}_N;\mathbb C),
\qquad H_N=H^\bullet(C_N).
\tag{2}
\]

The previous [signed-cohomology construction](signed-cohomology-complex.md) proves directly from the full letter character that

\[
c_N(a)=\operatorname{sdim}(H_N)_a.
\tag{3}
\]

All original four charges, both derivative directions, the current differential, and the \(SU(N)\) subtraction remain in (2). Its positive physical grading is

\[
j(a)=2(a_1+a_2+a_3)+3a_4.
\]

Fix \(\Phi=\phi^1(0)\), and let

\[
R_N=\mathbb C[P_2,\ldots,P_N],\qquad
P_r=\operatorname{Tr}\Phi^r,
\tag{4}
\]

be its scalar invariant ring. This ring acts on \(H_N\), with \(P_r\) of original weight \(x_1^r\). For \(1\le M\le N\), let \(Z_{N,>M}\subset\operatorname{Spec}R_N\) be the closed locus on which the scalar characteristic polynomial has a root of algebraic multiplicity at least \(M+1\). If \(I_{N,>M}\) is its homogeneous radical ideal, define

\[
K_{N,>M}
=\Gamma_{Z_{N,>M}}H_N
=\{h\in H_N:I_{N,>M}^{\,r}h=0
\text{ for some }r\ge1\}.
\tag{5}
\]

This is a finite-graded supervector subspace in the original charge completion. For \(M=1\), it is the complete non-Coulomb/discriminant-torsion kernel \(T_N\) of the previous note. For larger \(M\),

\[
K_{N,>M}\subset T_N.
\tag{6}
\]

The support in (5) concerns the actual classical cohomology module. It is not an assumption that a black-hole state has a specified scalar expectation value.

## Complete restriction theorem

For an integer partition \(\lambda=(n_1,\ldots,n_k)\vdash N\), put

\[
\mathfrak l_\lambda
=\mathfrak s\left(\bigoplus_i\mathfrak{gl}_{n_i}\right),
\qquad
H_\lambda
=H^\bullet\!\left(\mathfrak l_\lambda[A],\mathfrak l_\lambda;\mathbb C\right).
\tag{7}
\]

Restricting every coefficient matrix to these blocks gives a polynomial graded cohomology map \(\rho_\lambda:H_N\to H_\lambda\). The [finite spectral-restriction proof](torsion-finite-stratum.md) establishes

\[
\boxed{
K_{N,>M}
=\bigcap_{\substack{\lambda\vdash N\\\max\lambda\le M}}
\ker\rho_\lambda.}
\tag{8}
\]

Three features of that proof are essential for the entropy application.

* On an ordered factorization chart \(P_\Phi=\prod_iP_i\), invert only the cross-resultants \(\operatorname{Res}(P_i,P_j)\). Spectral projectors put \(\Phi\) into the corresponding blocks. The blocks may have arbitrary Jordan form; no internal nilpotent direction is discarded.
* Filter by the number of letters with positive transverse degree \(D=a_2+a_3+a_4\). Only \(\Phi\) has degree zero, so the filtration is finite at fixed \(D\). Its linear differential pairs every inter-block letter through the invertible Sylvester operator \(Y\mapsto\Phi_iY-Y\Phi_j\). The filtered comparison therefore contracts all normal orders for the full nonlinear differential. The resulting localized cohomology is exactly the full Levi cohomology.
* Cross-resultant multiplication is injective on unlocalized Levi cohomology. Indeed, its central scalar means are free polynomial variables, and the resultant product is monic, up to a nonzero constant, along a generic relative-center coordinate. Hence polynomial Levi restriction has the same kernel before and after this localization.

The factorization charts with \(\max n_i\le M\) cover precisely the locus where all root multiplicities are at most \(M\). Faithfully flat detection on those charts proves (8). This argument is about cohomology modules; it does not take Euler coefficients of their localized versions. In particular, the infinite-dimensional localized zero-charge pieces identified in the previous note are never used in a coefficient estimate.

Define the actual common image

\[
V_{N,\le M}
=\operatorname{im}\left[
H_N\longrightarrow
\bigoplus_{\substack{\lambda\vdash N\\\max\lambda\le M}}H_\lambda
\right].
\tag{9}
\]

Equation (8) gives a short exact sequence of finite-graded supervector spaces

\[
0\longrightarrow K_{N,>M}\longrightarrow H_N
\longrightarrow V_{N,\le M}\longrightarrow0.
\tag{10}
\]

The overlaps and compatibility between every factorization chart remain in this one common image. Replacing it by the direct sum only supplies an upper dimension bound; it is not the definition of the contribution. No independent positive contribution is assigned to an individual stratum.

## Evaluated dimension bound

Let

\[
k_{N,M}(a)=\operatorname{sdim}(K_{N,>M})_a,
\qquad
v_{N,M}(a)=\operatorname{sdim}(V_{N,\le M})_a.
\]

Then (10) gives the exact signed decomposition

\[
\boxed{c_N(a)=k_{N,M}(a)+v_{N,M}(a).}
\tag{11}
\]

The complete one-color ordinary generator majorant is

\[
b(t)=\frac{(1+t^2)^3}{(1-t^3)^2}-1,
\qquad
b(e^{-s})\le\frac{10}{s^2}.
\tag{12}
\]

It comes from the original \(2|3\) coefficient alphabet, with exterior generators replaced by polynomial generators only for this upper bound. A Levi in (9) has color dimension

\[
m_\lambda=\sum_i n_i^2-1\le NM-1.
\tag{13}
\]

Taking invariant cohomology cannot increase the total dimension of its cochain algebra. There are at most \(2^{N-1}\) integer partitions of \(N\). It follows that, for every \(\beta>0\),

\[
\boxed{
\sum_a|v_{N,M}(a)|e^{-\beta j(a)}
\le\sum_{j\ge0}\dim(V_{N,\le M})_j e^{-\beta j}
\le2^{N-1}\exp\left[\frac{A_0(NM-1)}{\beta^2}\right],
\quad A_0=10\zeta(3).}
\tag{14}
\]

This is an estimate of the complete signed error in (11). All modes and the whole physical charge tail are included.

Optimizing \(\beta\) for a physical prefix \(j\le L\) gives

\[
\boxed{
\sum_{j\le L}\dim(V_{N,\le M})_j
\le2^{N-1}\exp\left[B_0(NM-1)^{1/3}L^{2/3}\right],
\qquad
B_0=\frac3{2^{2/3}}A_0^{1/3}.}
\tag{15}
\]

Thus the exponent through \(L=KN^2\) is bounded by

\[
(N-1)\log2+B_0K^{2/3}N^2(M/N)^{1/3}.
\tag{16}
\]

For the torsion kernel itself, the quotient \(T_N/K_{N,>M}\) injects into (9). Therefore the same bound evaluates the complete small-collision part of the signed torsion kernel, rather than only a collection of trial classes. Its remaining even–odd imbalance is bounded in absolute value by (14)–(16).

## Original local rate

Let \(L^K_{N,\epsilon}(\alpha)\) be the original added-one local logarithm formed with \(k_{N,M_N}(a)\), where \(1\le M_N\le N\). A fixed window lies in \(j(a)\le KN^2\) for a fixed \(K=K(\alpha,\epsilon)>0\). Equation (11) and the triangle inequality yield

\[
\boxed{
\left|L_{N,\epsilon}(\alpha)-L^K_{N,\epsilon}(\alpha)\right|
\le B_0K^{2/3}(M_N/N)^{1/3}
+\frac{(N-1)\log2+\log2}{N^2}.}
\tag{17}
\]

The estimate retains the added one, so it also covers zero coefficients and empty windows. Consequently,

\[
\boxed{
M_N=o(N)
\quad\Longrightarrow\quad
s_-^K(\alpha)=s_-(\alpha),\qquad
s_+^K(\alpha)=s_+(\alpha).}
\tag{18}
\]

Both limits run through all integer ranks, in the original order of limits. This proves a subquadratic bound for all submacroscopic collision blocks with their complete gluing, not merely for a fixed block partition or a fixed normal jet.

For a fixed fraction \(M_N/N\le\delta+o(1)\), (14) also gives the explicit local error cap

\[
\boxed{
\lim_{\epsilon\downarrow0}\limsup_N L^V_{N,\epsilon}(\alpha)
\le\inf_{\beta>0}
\left[\beta j(\alpha)+\frac{A_0\delta}{\beta^2}\right]_+.}
\tag{19}
\]

At \(j(\alpha)>0\), the right side is
\(B_0\delta^{1/3}j(\alpha)^{2/3}\). If this cap is below a positive rate already under consideration, (11) transfers that rate to the larger-collision supported subspace. For fixed \(\delta\), equality of both original rates with a target strictly above the cap is equivalent to equality with that target for the retained coefficients. No unconditional equality of rates below the error cap is asserted.

## Complete Gaussian bound

Let \(G^V_{N,\kappa}(\alpha)\) be the original complete added-one Gaussian logarithm with \(v_{N,M_N}\) in place of \(c_N\). Since the coefficient vector of \(j\) has squared Euclidean norm \(21\),

\[
\sup_{a\in\mathbb R^4}
\left\{\beta j(a)-\frac\kappa{N^2}|a-N^2\alpha|_2^2\right\}
=N^2\left[\beta j(\alpha)+\frac{21\beta^2}{4\kappa}\right].
\tag{20}
\]

The weighted \(\ell^1\) bound (14) and the weighted \(\ell^2\) triangle inequality therefore give

\[
\boxed{
\limsup_NG^V_{N,\kappa}(\alpha)
\le\inf_{\beta>0}
\left[\beta j(\alpha)+\frac{A_0\delta}{\beta^2}
+\frac{21\beta^2}{4\kappa}\right]_+,
\quad \delta=\limsup_N M_N/N.}
\tag{21}
\]

This estimate integrates no truncated charge tail. For a submacroscopic sequence, taking \(\beta_N=(M_N/N)^{1/3}\) in the finite-rank version proves a zero error rate at every fixed \(\kappa>0\). Equation (11), with an extra coordinate one for the added one, then gives

\[
\boxed{
M_N=o(N)
\quad\Longrightarrow\quad
G_{N,\kappa}(\alpha)-G^K_{N,\kappa}(\alpha)
\longrightarrow0.}
\tag{22}
\]

Thus the existing [strong-localization recovery theorem](four-charge-localization.md) applies unchanged to the supported subspace (5).

## Fixed benchmark exclusion

At \(\alpha_*=(5,3,3,0)\), one has \(j(\alpha_*)=22\). Set

\[
M_N=\max\{1,\lfloor N/180\rfloor\},
\qquad \beta=2/11.
\tag{23}
\]

Equation (19) gives precisely

\[
\lim_{\epsilon\downarrow0}\limsup_N L^V_{N,\epsilon}(\alpha_*)
\le4+\frac{121}{72}\zeta(3).
\tag{24}
\]

For an elementary rational certificate,

\[
\zeta(3)
<\sum_{m=1}^6\frac1{m^3}+\int_6^\infty\frac{dx}{x^3}
=\frac{260103}{216000}<\frac{241}{200}.
\tag{25}
\]

Hence the coefficient cap is strictly below

\[
\frac{86761}{14400}<6.026<S_*.
\tag{26}
\]

For the full Gaussian, (21) gives

\[
\boxed{
\limsup_NG^V_{N,\kappa}(\alpha_*)
\le4+\frac{121}{72}\zeta(3)
+\frac{21}{121\kappa}.}
\tag{27}
\]

For every \(\kappa\ge4\), this is strictly below

\[
\frac{86761}{14400}+\frac{21}{484}
<\frac{607}{100}<S_*.
\tag{28}
\]

The last comparison can already be certified by
\(\pi>157/50\) and \(\sqrt{15}>387/100\), which give
\(S_*>60759/10000>607/100\).

Therefore the desired benchmark entropy, if established, must be carried by \(K_{N,>M_N}\), an actual subspace of the complete signed torsion kernel. The discarded small-collision contribution cannot supply it or erase a contribution at rate \(S_*\). This is a new controlled exclusion of a geometric cohomology sector; it is not a lower bound for the retained sector.

## Scalar choice and normal complexity

The restriction maps in (8) act on color indices and commute with flavor transformations of every coefficient letter. Their common kernel therefore does not depend on which coordinate scalar is used in the support proof. In particular, the same \(K_{N,>M}\) is supported on a multiplicity-greater-than-\(M\) locus for each of \(\phi^1(0),\phi^2(0),\phi^3(0)\), separately in their original homogeneous scalar bases. The abstract support statement also extends to a nonzero linear scalar combination; the three coordinate versions suffice here and preserve the original grading transparently.

A separate [thickened block quotient](torsion-sector-bound.md) gives an independent finite normal-order constraint. It intersects the differential ideals generated by more than \(R\) off-block factors for every allowed partition. Its exact quotient retains all lower normal couplings and has an evaluated joint entropy bound. At the benchmark, block color mass \(\sum_i n_i^2-1\le N^2/512\) and \(R\le N^2/50\) have complete quotient rate below \(5.28\), with Gaussian cap \(5.28+1/(8\kappa)\). That construction supplies actual high-normal-order torsion representatives through a long exact sequence.

The normal-jet construction and the geometric support theorem are distinct exact statements. No equality between their quotient cohomologies is required. The present support theorem controls every normal order on the small-collision locus; the jet estimate additionally constrains polynomial representatives without making a scalar-factorization choice.

## Remaining macroscopic problem

The earlier Cartan estimate removed only the regular-semisimple visible part. Equations (8) and (14) now remove all collision blocks whose rank is submacroscopic, with a quantitative fixed-fraction benchmark exclusion as well. The required nonlinear and normal contributions are handled by a finite filtration, and global gluing is retained in an actual common image.

What remains is the signed Euler coefficient of cohomology supported on a scalar collision block of order \(N\). Neither its entropy nor its even–odd imbalance has been evaluated. A positive dimension of that supported cohomology would still not provide an original-index lower bound. No quantum-survival assumption enters the completed Euler identities or the new exclusion.
