# Finite spectral restriction and collision entropy

Date: 2026-10-28. Status: analytic derivation, awaiting independent review. The unit entry and the signed-cohomology reduction were read in full. The construction below controls the complete contribution visible away from scalar eigenvalue collisions of multiplicity greater than \(M\), with all normal orders included. It does not evaluate the remaining macroscopic collision entropy or assume quantum survival of individual classical classes.

For every \(1\le M\le N\), the intersection of the ordinary Levi restriction kernels is exactly the part of classical cohomology supported on the scalar locus with an eigenvalue of algebraic multiplicity greater than \(M\). Its complementary signed contribution has total dimension through grade \(KN^2\) at most

\[
\exp\left[O(N)+B_0K^{2/3}N^2(M/N)^{1/3}\right].
\tag{1}
\]

Thus all submacroscopic collision blocks together, including their nonlinear inter-block normal terms and their common-image compatibility conditions, have zero quadratic entropy when \(M=o(N)\). Localization is used only to prove an identity of cohomological restriction kernels. Every coefficient estimate is applied afterward to ordinary, unlocalized, positively graded spaces.

## Original complex and scalar base

Use the exact relative complex of [signed-cohomology-complex.md](signed-cohomology-complex.md):

\[
A=\mathbb C[z_+,z_-]\otimes\Lambda(\theta_1,\theta_2,\theta_3),
\qquad
C_N=C^\bullet(\mathfrak{sl}_N[A],\mathfrak{sl}_N;\mathbb C),
\qquad H_N=H^\bullet(C_N).
\tag{2}
\]

Its cochain supercharacter and cohomology supercharacter are the specified full \(SU(N)\) index. In particular,

\[
c_N(a)=\operatorname{sdim}(H_N)_a.
\tag{3}
\]

Fix \(\Phi=\phi^1(0)\). It is closed under the classical differential. The scalar invariant ring

\[
R_N=\mathbb C[\mathfrak{sl}_N]^{SL_N}
=\mathbb C[P_2,\ldots,P_N]
\tag{4}
\]

acts on both \(C_N\) and \(H_N\). The generator \(P_r=\operatorname{Tr}\Phi^r\) has weight \(x_1^r\). Every module and restriction map below retains the original four index charges and physical grading
\(j=2(a_1+a_2+a_3)+3a_4\).

For an ordered list \(\lambda=(n_1,\ldots,n_k)\), with positive \(n_i\) and \(\sum_i n_i=N\), let

\[
\mathfrak l_\lambda
=\left(\bigoplus_{i=1}^k\mathfrak{gl}_{n_i}\right)\cap\mathfrak{sl}_N,
\qquad
L_\lambda=S\left(\prod_{i=1}^kGL_{n_i}\right),
\tag{5}
\]

and define the full Levi complex and its cohomology by

\[
C_\lambda=C^\bullet(\mathfrak l_\lambda[A],\mathfrak l_\lambda;\mathbb C),
\qquad H_\lambda=H^\bullet(C_\lambda).
\tag{6}
\]

Restricting every matrix letter to these blocks gives an ordinary graded dg map

\[
\rho_\lambda:C_N\longrightarrow C_\lambda,
\qquad
\rho_\lambda:H_N\longrightarrow H_\lambda.
\tag{7}
\]

No scalar matrix is assumed diagonalizable. Every block retains its entire matrix algebra, all derivative modes, all fermions, and the relative current differential.

## Ordered spectral factorization

Write the characteristic polynomial of \(\Phi\) as \(P_\Phi(T)\). Let \(R_\lambda\) be the polynomial ring in the coefficients of monic polynomials \(P_i(T)\) of degrees \(n_i\), subject only to the vanishing of the total coefficient of \(T^{N-1}\) in \(\prod_iP_i\). The map

\[
R_N\longrightarrow R_\lambda,
\qquad
P_\Phi(T)\longmapsto\prod_iP_i(T)
\tag{8}
\]

is the scalar invariant restriction in (7). Equivalently,

\[
R_N=\mathbb C[\mathfrak h]^{S_N},
\qquad
R_\lambda=\mathbb C[\mathfrak h]^{S_{n_1}\times\cdots\times S_{n_k}}.
\tag{9}
\]

This is a finite flat extension, of rank
\(N!/\prod_i n_i!\). Here is one commutative-algebra justification. Finiteness follows because each ordered eigenvalue is integral over the elementary symmetric polynomials. Both rings in (9) are polynomial rings of dimension \(N-1\). The homogeneous basic generators of \(R_N\) form a system of parameters in \(R_\lambda\), hence a regular sequence because the latter is a polynomial ring. Lifting a homogeneous basis of the finite quotient by this regular sequence gives a free \(R_N\)-basis. Its rank is the number of ordered groupings of a generic set of distinct roots.

Define the cross-resultant

\[
\mathcal R_\lambda
=\prod_{i<j}\operatorname{Res}(P_i,P_j),
\qquad B_\lambda=R_\lambda[\mathcal R_\lambda^{-1}].
\tag{10}
\]

It is homogeneous in the scalar grading and has transverse degree zero. On this open factorization chart, the factors \(P_i\) are pairwise coprime. The Chinese remainder theorem gives polynomial spectral projectors
\(e_i(\Phi)\) whose images have ranks \(n_i\). Consequently the scalar base change has the equivariant presentation

\[
\mathfrak{sl}_N\times_{\operatorname{Spec}R_N}
\operatorname{Spec}B_\lambda
\cong
SL_N\times^{L_\lambda}
\left\{(\Phi_1,\ldots,\Phi_k)\in\mathfrak l_\lambda:
\mathcal R_\lambda\ne0\right\}.
\tag{11}
\]

This can be checked as a functor using the spectral projectors: choosing compatible bases of their image subbundles gives the right side, and changing those bases gives exactly the \(L_\lambda\) quotient. The construction is valid for arbitrary Jordan forms inside each block.

Before inverting the resultants, (8) is finite flat. After inversion the map to its image is an étale, quasi-finite, surjective cover, and is faithfully flat there. It need not remain finite: for example, the number of admissible coprime groupings can decrease when roots collide within a factor. No fixed cover degree after localization is used below.

## Full normal contraction

The block extension of the off-diagonal contraction can be proved with a finite filtration. The component transformations are those of [Chang–Yin, arXiv:1305.6314v2, equations (2.7)–(2.10)](https://arxiv.org/html/1305.6314v2#S2). The scalar-eigenvalue version of the four pairs is displayed in [Kibe–van Leuven–Mathieson, arXiv:2610.22332v1, equations (101)–(104)](https://arxiv.org/html/2610.22332v1#S6.SS2). The filtered block argument that follows uses the original transformations directly.

Use the nonnegative transverse degree

\[
D=n_{z_+}+n_{z_-}+n_{\theta_2}+n_{\theta_3}
=a_2+a_3+a_4.
\tag{12}
\]

The equality on the right follows from the original balance relation \(pq=x_1x_2x_3\). The only coefficient generators of degree zero are the entries of \(\Phi\). Every other letter has \(D\ge1\). Work over the scalar ring on the right of (11), and filter the remaining polynomial superalgebra by the number of positive-\(D\) letters. At any fixed total \(D\), this descending filtration has length at most \(D\).

The differential has a decomposition

\[
Q_0=d_{\mathrm{lin}}+d_{\mathrm{nl}},
\tag{13}
\]

where \(d_{\mathrm{lin}}\) preserves that number, while \(d_{\mathrm{nl}}\) increases it. The scalar entries \(\Phi_i\) are closed parameters. On an inter-block entry \(Y\in\operatorname{Hom}(\mathbb C^{n_j},\mathbb C^{n_i})\), put

\[
\mathcal L_{ij}(Y)=\Phi_iY-Y\Phi_j.
\tag{14}
\]

Its determinant is, up to the fixed resultant sign convention,

\[
\det\mathcal L_{ij}=\operatorname{Res}(P_i,P_j).
\tag{15}
\]

The identity holds first for matrices with distinct eigenvalues and then as a polynomial identity for all block matrices. Thus \(\mathcal L_{ij}\) is invertible over the chart (10), including when either block is nilpotent after subtracting its scalar mean.

The complete inter-block linear pairs are

\[
\begin{array}{c|c}
\text{source}&d_{\mathrm{lin}}\text{ of the source}\\ \hline
\phi^1(z)-\Phi&i\mathcal L_{ij}\lambda(z)\\
\psi_3(z)&-2i\mathcal L_{ij}\phi^2(z)\\
\psi_2(z)&2i\mathcal L_{ij}\phi^3(z)\\
f(z)&i\mathcal L_{ij}\psi_1(z)
\end{array}
\tag{16}
\]

The first pair starts at positive \(z\)-degree, since \(\lambda(0)=0\); the inter-block part of \(\Phi\) itself has already disappeared through the spectral-projector presentation (11). All other pair towers start at zero \(z\)-degree. These four pairs exhaust the inter-block letters. Their targets have zero linear differential.

After an invertible linear change by \(\mathcal L_{ij}\), each pair has the form \(d u=v\), \(d v=0\). Its entire polynomial/exterior algebra contracts to the scalar ring, over characteristic zero. This contracts every power of the normal variables, not merely a fixed normal jet. Tensoring all such pairs is harmless at fixed \(D\), where only finitely many positive-degree generators can occur. The contraction is \(L_\lambda\)-equivariant.

Restriction to the internal block letters is a filtered dg map. On the first page of the positive-letter filtration, (16) makes it a quasi-isomorphism: the inter-block factor is contractible, and the internal factor retains its complete linear differential. Because the filtration is finite at fixed \(D\), the filtered comparison theorem gives a quasi-isomorphism for the full differential. The nonlinear terms are not omitted; their contribution is covered by that finite spectral sequence.

Taking constant-group invariants is exact because \(L_\lambda\) is reductive. Flat scalar base change commutes with cohomology, and (11) identifies \(SL_N\)-invariant functions with \(L_\lambda\)-invariant functions on the block slice. We obtain

\[
\boxed{
C_N\otimes_{R_N}B_\lambda
\longrightarrow C_\lambda[\mathcal R_\lambda^{-1}]
\text{ is a quasi-isomorphism},
}
\tag{17}
\]

and therefore

\[
\boxed{
H_N\otimes_{R_N}B_\lambda
\cong H_\lambda[\mathcal R_\lambda^{-1}].}
\tag{18}
\]

The map is the localization of ordinary restriction (7). The proof neither diagonalizes the internal scalar blocks nor discards their nilpotent directions. It also requires no infinite field completion: the transverse degree (12) makes the relevant filtration finite.

## Removing localization from the restriction kernel

It remains essential that localization cannot erase a nonzero class already in \(H_\lambda\). This is a separate algebraic fact, not a positivity assertion.

There is a direct-sum decomposition

\[
\mathfrak l_\lambda
=\bigoplus_i\mathfrak{sl}_{n_i}\oplus\mathfrak z_\lambda,
\qquad \dim\mathfrak z_\lambda=k-1.
\]

Consequently its relative cohomology is a tensor product of the block cohomologies and the free central cochain algebra. In particular it is free over the polynomial algebra in the scalar block means

\[
\Phi_i=X_i+t_i\mathbf1_{n_i},\qquad
\operatorname{Tr}X_i=0,\qquad \sum_i n_it_i=0.
\tag{19}
\]

Choose distinct constants \(c_i\) with \(\sum_i n_ic_i=0\). Choose a coordinate \(u\) on the center so that \(t_i=c_i u+t'_i\), where the \(t'_i\) are independent of \(u\). As a polynomial in \(u\),

\[
\operatorname{Res}(P_i,P_j)
=(c_i-c_j)^{n_in_j}u^{n_in_j}
+\text{terms of lower }u\text{-degree},
\tag{20}
\]

up to the same harmless sign convention. Hence \(\mathcal R_\lambda\) has nonzero constant leading coefficient in this variable. Multiplication by a monic polynomial is injective on \(M[u]\) for every coefficient module \(M\), including a supermodule with torsion and nilpotents. The highest \(u\)-coefficient proves this directly. Therefore

\[
\boxed{\mathcal R_\lambda\text{ is a nonzerodivisor on }H_\lambda.}
\tag{21}
\]

For \(k=1\) the resultant is one, so the statement is immediate.

Combining (18) and (21), an original polynomial class obeys

\[
\boxed{
\rho_\lambda(h)=0
\quad\Longleftrightarrow\quad
h\otimes1=0
\text{ in }H_N\otimes_{R_N}B_\lambda.}
\tag{22}
\]

Thus an ordinary restriction kernel detects the complete vanishing on the corresponding spectral-factorization chart. No bound on a denominator-clearing exponent and no normal-order cutoff is needed.

## Collision support theorem

Let \(Z_{N,>M}\subset\operatorname{Spec}R_N\) be the closed locus of characteristic polynomials with a root of algebraic multiplicity at least \(M+1\). It is closed because its inverse image on the ordered-eigenvalue cover is a finite union of linear coincidence subspaces. Let \(I_{N,>M}\) be its homogeneous radical ideal, and define

\[
\Gamma_{Z_{N,>M}}H_N
=\{h\in H_N:I_{N,>M}^{\,r}h=0
\text{ for some }r\ge1\}.
\tag{23}
\]

The union of the open images of the charts (10) over all partitions \(\lambda\vdash N\) with \(\max_i n_i\le M\) is exactly

\[
U_{N,\le M}=\operatorname{Spec}R_N\setminus Z_{N,>M}.
\tag{24}
\]

Indeed, a root of a product of pairwise coprime factors belongs to exactly one factor, so its multiplicity is at most that factor's degree. Conversely, if every root multiplicity is at most \(M\), group equal roots into factors of their complete multiplicities. Their degrees form one of the allowed partitions and their resultants are nonzero.

Each chart is faithfully flat over its open image. Therefore (22) shows that a class lies in every ordinary restriction kernel exactly when it vanishes on (24). For an individual class \(h\), its cyclic \(R_N\)-module \(R_Nh\) is finitely generated. Its support lies in \(Z_{N,>M}\) exactly when some power of \(I_{N,>M}\) annihilates it. No finite-generation hypothesis on the whole \(H_N\) is needed for this step. We conclude

\[
\boxed{
\bigcap_{\substack{\lambda\vdash N\\\max\lambda\le M}}
\ker\!\left(H_N\xrightarrow{\rho_\lambda}H_\lambda\right)
=\Gamma_{Z_{N,>M}}H_N.}
\tag{25}
\]

For \(M=1\), this recovers the discriminant-torsion/Cartan-kernel identification. For \(M=N\), both sides vanish. For intermediate \(M\), it retains precisely the cohomology whose scalar-base support requires a collision larger than \(M\).

This support statement includes nilpotent scalar matrices inside every block and all orders of inter-block normal variables. Those terms were present in the slice complex before the finite comparison (17). They are not removed by setting the scalar nilpotent part to zero or by estimating a reduced collision variety.

## Unlocalized signed entropy bound

Define the actual common image

\[
V_{N,\le M}
=\operatorname{im}\left[
H_N\longrightarrow
\bigoplus_{\substack{\lambda\vdash N\\\max\lambda\le M}}
H_\lambda\right].
\tag{26}
\]

Equation (25) gives a graded short exact sequence

\[
0\longrightarrow\Gamma_{Z_{N,>M}}H_N
\longrightarrow H_N
\longrightarrow V_{N,\le M}\longrightarrow0.
\tag{27}
\]

All terms in (27) have finite original charge pieces. In particular its signed Euler identity is legitimate coefficient by coefficient. The object in (26) is one common image, with all overlaps and compatibility constraints retained. It is not a sum of separately counted cohomologies.

The complete one-color ordinary generator majorant from the earlier note is

\[
b(t)=\frac{(1+t^2)^3}{(1-t^3)^2}-1,
\qquad
b(e^{-s})\le10s^{-2}.
\tag{28}
\]

The Levi color dimension satisfies

\[
m_\lambda=\dim\mathfrak l_\lambda
=\sum_i n_i^2-1\le NM-1.
\tag{29}
\]

Forget parity only to majorize the contribution (26), and bound each cohomology by its complete cochain algebra. With

\[
B_0=\frac3{2^{2/3}}(10\zeta(3))^{1/3},
\]

the same elementary optimization as in the Cartan estimate gives

\[
\sum_{j\le L}\dim(H_\lambda)_j
\le\exp\left[B_0m_\lambda^{1/3}L^{2/3}\right].
\tag{30}
\]

There are at most \(2^{N-1}\) integer partitions of \(N\), since this already counts all compositions. Gauge invariance identifies conjugate placements of the same block sizes, so no additional color-label multiplicity is required. Thus

\[
\boxed{
\sum_{j\le L}\dim(V_{N,\le M})_j
\le2^{N-1}\exp\left[B_0(NM-1)^{1/3}L^{2/3}\right].}
\tag{31}
\]

For \(L=KN^2\), this is (1). In particular, if \(M_N=o(N)\), the entire complementary signed coefficient array from (27) has zero local quadratic rate, uniformly on compact intensive-charge sets. Its superdimension can have either sign; the bound is on the total dimension of a proved discarded contribution.

The complete Gaussian tail is controlled as well. Grouping by \(j\), whose linear functional has squared norm \(21\), bounds its squared weighted norm by

\[
4^{N-1}\sum_{j\ge0}
\exp\left[
2B_0(NM-1)^{1/3}j^{2/3}
-\frac{2\kappa}{21N^2}(j-N^2j(\alpha))^2
\right].
\tag{32}
\]

Splitting the Gaussian in half and maximizing the remaining \(|j-N^2j(\alpha)|^{2/3}\) term gives normalized logarithm

\[
O(N^{-1})
+B_0|j(\alpha)|^{2/3}(M/N)^{1/3}
+\frac{(2B_0)^{3/2}}{3\sqrt3}
\sqrt{\frac{21}{\kappa}}(M/N)^{1/2}
+O_\kappa\!\left(\frac{\log(N+1)}{N^2}\right)
\tag{33}
\]

for the added-one square-root norm. Hence this full Gaussian rate also vanishes for \(M=o(N)\), at every fixed \(\kappa>0\). No signed window sum or tail truncation was substituted for the original coefficient norm.

## Finite cochain realization

A related construction makes the finite gluing explicit before cohomology. Let \(S_N\) be the unprojected polynomial superalgebra of matrix coefficient letters, with \(C_N=S_N^{SL_N}\). For a set partition \(\pi\) of the color labels, let \(J_\pi\subset S_N\) be the ideal generated by entries joining different blocks. Matrix multiplication shows \(Q_0J_\pi\subset J_\pi\). Put

\[
J_{N,\le M}=\bigcap_{\max\text{ block}(\pi)\le M}J_\pi,
\qquad
F_{N,\le M}=C_N/(C_N\cap J_{N,\le M}).
\tag{34}
\]

This is a positively graded finite-piece dg quotient, with an exact cochain sequence. Its target is the union of the full block matrix spaces, not a diagonal or reduced-scalar locus. In each coordinate monomial, draw an edge for every off-diagonal entry that occurs, ignoring its mode and multiplicity. Then the monomial survives \(S_N/J_{N,\le M}\) exactly when every connected color component has size at most \(M\). Arbitrarily high occupation and all nilpotent directions inside such a component are retained.

The union has an exact finite Čech dg resolution with terms \(S_N/(J_{\pi_0}+\cdots+J_{\pi_r})\). To see exactness, decompose by coordinate monomials: a surviving monomial sees the augmented simplex on precisely the set of partitions allowing it. Its augmented simplex complex is exact. Sums of the coordinate ideals correspond to common block refinements. This proof keeps the full alternating Čech sum; separately taking absolute values of all its simplices would create an unnecessary enormous overcount.

The physical quotient in (34) is the image of \(C_N\) in the glued degree-zero object. It embeds in the finite direct sum of the ordinary Levi cochain algebras, one for each integer partition, and therefore obeys the same bounds (31)–(33). No assertion that \(H(F_{N,\le M})\) equals (26) is needed or generally justified. The geometric support theorem is supplied by (17)–(25), which additionally control the inter-block normal cohomology missed by bare block-diagonal evaluation.

## Scope

The localization comparison concerns cohomology modules, never a localized Hilbert series. The infinite-dimensional localized degree-zero spaces identified in the earlier note therefore cause no exchange of coefficient sums here. The actual entropy estimate is (31) for the unlocalized common image, and (25) identifies exactly what was removed geometrically.

The remaining signed kernel is supported where a scalar eigenvalue has multiplicity greater than \(M_N\). For any submacroscopic choice \(M_N=o(N)\), removing the complete small-collision contribution preserves both original local rates and the complete fixed-strength Gaussian rate. A quantitative estimate of the macroscopic supported kernel is still required to decide the specified dressed-entropy equality.
