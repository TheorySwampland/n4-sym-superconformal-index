# Proper nilpotent resolution and the complete Borel current

Date: 2026-10-28. Eighth analytic batch. Status: exact global Euler descent and a quantitative limitation of its modulus estimate, awaiting independent review. The entry and current report were read in full. No numerical search or rerun of an inherited certificate was performed.

The complete scalar-normalized index has a proper Springer-resolution model retaining every nilpotent orbit boundary. Its derived Borel descent gives the explicit original-source identity

\[
\boxed{
D_N(x)\mathcal I_N
=\operatorname{CT}_{z}\!
\left[
\operatorname{PE}[g\,\chi_{\rm adj}(z)]
\prod_{i<j}\frac{1-z_i/z_j}{1-xz_i/z_j}
\right],
\qquad
D_N(x)=\prod_{r=2}^N(1-x^r).}
\tag{1}
\]

Here \(g=f-x=(1-x)h\) is the complete physical source, \(q=xuv/p\), and the original \(SU(N)\) character is \(\chi_{\rm adj}=\sum_{i,j}z_i/z_j-1\). The constant term has a finite coefficient interpretation in the original charge completion. The numerator in (1) is the Euler factor of the unipotent descent ghosts; removing it changes the object.

There is a precise limitation. At every legal fugacity point, the total variation of the Borel current in (1), on the ordinary unit gauge torus, is at least the total variation of the original scalar-normalized Haar integrand. Thus this proper resolution followed by gauge modulus cannot improve the inherited benchmark floor \(6.15327079>S_*=\pi\sqrt{15}/2\) on the stated scalar-boundary radius family. The signed Borel current remains a possible target, but its value has not been bounded at the required entropy.

The original index is recovered as \(\mathcal I_N=D_N^{-1}\mathscr P_N\), with the inverse expanded in the original scalar chamber. No equality of local coefficient rates between \(\mathscr P_N=D_N\mathcal I_N\) and \(\mathcal I_N\) is asserted.

## Full complex over the scalar adjoint

Let \(G=SL_N\), \(\mathfrak g=\mathfrak{sl}_N\), and \(\Phi=X_1(0)\). The [original coefficient complex](signed-cohomology-complex.md) can be written before gauge projection as

\[
\mathscr S_N=\mathbb C[\mathfrak g_\Phi]\otimes\mathscr E_N,
\qquad
C_N=\mathscr S_N^G.
\tag{2}
\]

The superalgebra \(\mathscr E_N\) contains every coefficient generator except the constant scalar \(\Phi\). Its signed letter character is \(g\,\chi_{\rm adj}\). In particular it includes all positive derivative-current ghosts and the full \(SU(N)\) subtraction; it is not a derivative-free critical-locus approximation.

The differential satisfies \(Q\Phi=0\) and is \(\mathbb C[\mathfrak g_\Phi]\)-linear. Use the critical-complex cohomological grading from [collision-dt-identification.md](collision-dt-identification.md): scalars have degree zero, pair-fermions degree minus one, \(F\) degree minus two, and derivative ghosts degree one. It preserves the original parity and makes \(Q\) have degree one. Also use

\[
D=a_2+a_3+a_4.
\tag{3}
\]

Every generator in \(\mathscr E_N\) has \(D\ge1\). At fixed \(D\), the space of its monomials is finite dimensional, and its cohomological degrees are bounded. Thus the fixed-\(D\) complex in (2) is a bounded complex of finite free \(\mathbb C[\mathfrak g_\Phi]\)-modules. All derived operations below can first be performed on these finite complexes.

## Scalar Koszul normalization

Set \(P_r=\operatorname{Tr}\Phi^r\), \(2\le r\le N\). These functions form a regular sequence in \(\mathbb C[\mathfrak g_\Phi]\), with common zero scheme the reduced nilpotent cone \(\mathcal N_N\).

For completeness, this can be checked directly in type \(A\). Newton identities identify their common zero set with nilpotent matrices. Every nilpotent is conjugate into a fixed triangular nilradical, so the set is irreducible. The principal nilpotent orbit has dimension \(N^2-N\), and every other nilpotent centralizer has dimension at least \(N\) in \(\mathfrak{gl}_N\). Hence the common zero set has codimension \(N-1\). The polynomial ring is Cohen–Macaulay, so the \(N-1\) equations form a regular sequence. At a principal nilpotent \(e\), their differentials are the independent linear forms \(r\operatorname{Tr}(e^{r-1}d\Phi)\), \(2\le r\le N\). The complete intersection is therefore generically reduced and has no embedded component; irreducibility makes its defining ideal radical. It is also normal: for a nonprincipal partition, \(\sum_r(\lambda'_r)^2-N=\sum_r\lambda'_r(\lambda'_r-1)\) is a positive even integer. Thus the complement of the smooth principal orbit has codimension at least two, and the complete intersection satisfies both parts of Serre's normality criterion.

Introduce odd Koszul variables \(\eta_r\) of weight \(x^r\), with \(d\eta_r=P_r\). The scalar Koszul differential commutes with \(Q\). Its termwise exactness on (2), followed by exact reductive invariants, gives a quasi-isomorphism

\[
\left(
\mathscr S_N\otimes\Lambda(\eta_2,\ldots,\eta_N),
Q+d_{\rm Kos}
\right)^G
\simeq
\left(
\mathbb C[\mathcal N_N]\otimes\mathscr E_N,Q
\right)^G.
\tag{4}
\]

Every Koszul variable has positive physical grade \(2r\), and each physical charge piece is finite. Consequently

\[
\boxed{
\mathscr P_N:=D_N(x)\mathcal I_N
=
\operatorname{sch}
H^\bullet\!\left[
\left(
\mathbb C[\mathcal N_N]\otimes\mathscr E_N,Q
\right)^G
\right].}
\tag{5}
\]

This is a derived scalar specialization of the complete cochain complex. It does not identify the right side with an ordinary specialization of \(H_N\); the Koszul complex retains the possible higher homology of that specialization.

## Proper pushforward with every boundary

Choose a Borel subgroup \(B_-=TU_-\), with nilradical \(\mathfrak n_-\), and let

\[
\widetilde{\mathcal N}_N
=G\times^{B_-}\mathfrak n_-
\cong T^*(G/B_-),
\qquad
\pi:\widetilde{\mathcal N}_N\longrightarrow\mathcal N_N.
\tag{6}
\]

The Springer map is proper and birational, with smooth source. The nilpotent cone is normal and has rational singularities, so

\[
\boxed{R\pi_*\mathcal O_{\widetilde{\mathcal N}_N}
\simeq\mathcal O_{\mathcal N_N}.}
\tag{7}
\]

The characteristic-zero rational-singularity input is the theorem of [Hinich, *On the singularities of nilpotent orbits*, Israel Journal of Mathematics 73 (1991)](https://link.springer.com/article/10.1007/BF02773843). A type-\(A\) construction establishing the corresponding structure-sheaf vanishing is also given by [Mehta–van der Kallen, Theorem 4.6 and its proof](https://webspace.science.uu.nl/~kalle101/simsplit.pdf). These are imported geometric theorems, not new entropy estimates.

Pull back the full complex in (5), including its differential. At fixed \(D\) it is a bounded finite free complex over the scalar base, so the projection formula and (7) give

\[
R\Gamma\!\left(
\widetilde{\mathcal N}_N,
L\pi^*(\mathcal O_{\mathcal N_N}\otimes\mathscr E_N,Q)
\right)
\simeq
(\mathbb C[\mathcal N_N]\otimes\mathscr E_N,Q).
\tag{8}
\]

Taking \(G\)-invariants is exact in every finite physical grade. Equations (5) and (8) therefore retain the complete original signed coefficient after scalar normalization. No Jordan orbit, exceptional divisor, flag intersection, or normal coupling has been discarded.

This is why the proper map is useful here. An individual nilpotent fiber or an open regular-orbit chart does not have property (7), and its local Euler factor need not assemble to (5).

## Finite Borel descent

The associated-bundle presentation in (6) identifies the derived invariant global sections in (8) with derived \(B_-\)-invariants of
\[
(\mathbb C[\mathfrak n_-]\otimes\mathscr E_N,Q).
\]
Since \(T\) is reductive and \(U_-\) is unipotent in characteristic zero, the latter can be computed by the finite Lie-algebra cochain complex

\[
\boxed{
\mathscr K_N=
\left[
\mathbb C[\mathfrak n_-]\otimes
\mathscr E_N\otimes\Lambda^\bullet\mathfrak u_-^\vee,
\ Q+d_{\rm CE}
\right]^T.}
\tag{9}
\]

The differential \(d_{\rm CE}\) contains both the \(U_-\) action on the coefficient algebra and its Lie bracket. It commutes with the original \(Q\). Its exterior degree is at most \(N(N-1)/2\). It cannot be replaced by projection onto the ordinary \(U_-\)-invariants.

The ghosts in \(\Lambda\mathfrak u_-^\vee\) are new resolution variables for the constant-group descent on the flag resolution. They do not replace or remove any of the original positive derivative ghosts in \(\mathscr E_N\). The original relative complex had no constant current ghost; (9) is a different, derived presentation of its gauge projection after (6)–(8).

Choose positive roots so that the weights of coordinate functions on \(\mathfrak n_-\) and of \(\mathfrak u_-^\vee\) are \(z_i/z_j\), \(i<j\). The scalar coordinates have weight \(x z_i/z_j\); the exterior descent variables have physical weight one and root weight \(z_i/z_j\). Their signed product is

\[
R_N(x,z)=\prod_{i<j}
\frac{1-z_i/z_j}{1-xz_i/z_j}.
\tag{10}
\]

Taking the \(T\)-invariant Euler character of (9) gives exactly (1). This provides a full boundary-completed Euler current, rather than a proposed identification of an isolated centralizer factor with the original index.

## Original completion and finite root occupation

Expand the denominators in (10) in their positive-root cone. At fixed transverse degree \(D\), the source
\[
F_N(x,u,v,p;z)=\operatorname{PE}[g\,\chi_{\rm adj}(z)]
\tag{11}
\]
is a finite Laurent polynomial in the gauge variables, with polynomial scalar coefficients. Every source generator has positive \(D\), and an Adams factor of order \(m\) consumes transverse degree at least \(m\).

Let \(\operatorname{ht}\) be the root-lattice functional satisfying
\[
\operatorname{ht}(e_i-e_j)=j-i\qquad(i<j).
\tag{12}
\]

A root contribution of any one source letter has absolute height at most \(N-1\). Therefore every gauge weight \(\nu\) occurring in transverse degree \(D\) satisfies
\[
\operatorname{ht}(\nu)\ge-(N-1)D.
\tag{13}
\]

The numerator of (10) contributes only nonnegative root height. If a term of its denominator expansion with occupation numbers \(k_\alpha\ge0\) contributes to the constant term, then

\[
\sum_{\alpha>0}k_\alpha\operatorname{ht}(\alpha)
\le(N-1)D.
\tag{14}
\]

Every positive root has height at least one. Thus at most \((N-1)D\) denominator factors can occur, and only finitely many positive-root occupations contribute. This proves coefficientwise finiteness without inverting any scalar discriminant or summing a localized charge-zero space.

The original source letters have nonnegative scalar powers, with scalar degree at most twice their transverse degree. Combining this with (14) gives the useful support statement

\[
\boxed{
\mathscr P_N\big|_D
\text{ is a polynomial in }x
\text{ supported in }[0,(N+1)D].}
\tag{15}
\]

The stated upper endpoint is a bound, not a sharpness claim. In particular the \(D=0\) constant term equals one. Dividing by \(D_N\), expanded at \(x=0\), then recovers the original scalar chamber coefficient by coefficient. At every fixed original physical grade, only finitely many denominator terms enter.

For analytic fugacities with \(|x|<1\) and strict physical transverse radii, (1) is also an ordinary constant-term integral over the unit gauge torus. The denominator expansions converge absolutely there. Formal equality and analytic equality therefore agree on the defining chamber.

## Weyl normalization and a rank-two check

Let
\[
\Delta_{\rm all}(z)=\prod_{i\ne j}(1-z_i/z_j),
\qquad
E_x(z)=\prod_{i\ne j}(1-xz_i/z_j),
\qquad
W_N(x)=\prod_{r=1}^N\frac{1-x^r}{1-x}.
\tag{16}
\]

The exact symmetrization identity is

\[
\boxed{
\sum_{w\in S_N}R_N(x,wz)
=W_N(x)\frac{\Delta_{\rm all}(z)}{E_x(z)},
\qquad
W_N(x)=\frac{D_N(x)}{(1-x)^{N-1}}.}
\tag{17}
\]

Here is an algebraic proof of the scalar factor. After multiplication by the common denominator \(E_x\), divide by \(\Delta_{\rm all}\). The remaining sum is
\[
\sum_w\prod_{\alpha>0}
\frac{1-xz^{w\alpha}}{1-z^{w\alpha}}.
\tag{18}
\]
Its apparent poles on \(z_i=z_j\) cancel in transposition pairs. The resulting Laurent polynomial is bounded as any one \(z_i\) tends to zero or infinity with the other variables generic and fixed, because each factor in (18) has a finite limit there. Its exponent in every variable is therefore zero, so it is constant. Evaluate in a chamber \(z_1\gg z_2\gg\cdots\gg z_N\): each permutation contributes \(x^{N(N-1)/2-\ell(w)}\). Reversal of a permutation replaces this exponent by its length. Inserting the largest element of a permutation in its \(N\) possible positions proves inductively
\(\sum_wx^{\ell(w)}=\prod_{r=1}^N(1+x+\cdots+x^{r-1})=W_N(x)\). This gives (17).

At \(N=2\), write \(z=z_1/z_2\). Direct rational simplification gives

\[
\frac{1-z}{1-xz}
+\frac{1-z^{-1}}{1-xz^{-1}}
=
(1+x)
\frac{(1-z)(1-z^{-1})}
{(1-xz)(1-xz^{-1})}.
\tag{19}
\]

This fixes both the \(1/N!\) factor and the scalar normalization. Since \(F_N\) in (11) is Weyl invariant, averaging (1) by (17) gives

\[
\begin{aligned}
\operatorname{CT}_z(F_NR_N)
&=
\frac{D_N(x)}{N!(1-x)^{N-1}}
\operatorname{CT}_z
\left[F_N\frac{\Delta_{\rm all}}{E_x}\right]\\
&=D_N(x)\mathcal I_N.
\end{aligned}
\tag{20}
\]

Thus the proper-resolution current can also be checked directly against the original normalized Haar integral, with the complete source and the \(SU(N)\) Cartan factor retained.

## A mandatory orbit boundary

The principal nilpotent open orbit cannot be substituted for the full resolution. This already fails in the source-free \(D=0\) sector.

For \(N=2\), the Springer resolution is \(T^*\mathbb P^1\). The inverse image of the regular nilpotent orbit is its complement of the zero section, the nonzero part of \(\mathcal O_{\mathbb P^1}(-2)\). Its function sheaf over \(\mathbb P^1\) is

\[
q_*\mathcal O_{\mathcal O(-2)^\times}
=\bigoplus_{m\in\mathbb Z}\mathcal O_{\mathbb P^1}(2m)x^m.
\tag{21}
\]

For \(m\ge0\), the only \(SL_2\)-invariant \(H^0\) occurs at \(m=0\). For \(m<0\), Serre duality identifies \(H^1(\mathcal O(2m))\) with the dual of \(H^0(\mathcal O(-2m-2))\); its only invariant occurs at \(m=-1\). Consequently

\[
\boxed{
\chi_{SL_2}\,R\Gamma(\mathcal O(-2)^\times,\mathcal O)
=1-x^{-1},
\qquad
\chi_{SL_2}\,R\Gamma(T^*\mathbb P^1,\mathcal O)=1.}
\tag{22}
\]

The exceptional zero-section support term contributes \(+x^{-1}\) in the localization triangle. Deleting it is incorrect before any large-rank estimate is attempted.

The same point is visible in general rank. The regular nilpotent orbit is \(G/J\), where \(J\) has finite center and connected abelian unipotent part of dimension \(N-1\). Under the compensating scalar action its Lie-cohomology generators have weights \(x^{-1},\ldots,x^{-(N-1)}\). Hence its derived invariant structure-sheaf Euler factor is

\[
\prod_{r=1}^{N-1}(1-x^{-r}),
\tag{23}
\]

whereas the complete nilpotent cone has invariant Euler factor one. Equation (22) is the explicit rank-two instance. These are statements about coherent descent, not about the signed entropy of the physical interior problem.

## Modulus domination

Let \(d\lambda\) be normalized Haar measure on the diagonal unit torus, and keep every physical fugacity fixed in the convergence chamber. Define the Borel total variation

\[
\mathcal V_N^B
=\int_{\mathbb T^N}|F_N(x,u,v,p;z)R_N(x,z)|\,d\lambda^N.
\tag{24}
\]

Define \(\mathcal V_N^{\rm Haar}\) as the total variation of the exact scalar-normalized Weyl integral for \(\mathscr P_N=D_N\mathcal I_N\):

\[
\mathcal V_N^{\rm Haar}
=
\frac{|D_N(x)|}{N!|1-x|^{N-1}}
\int_{\mathbb T^N}
|F_N|\,
\frac{|\Delta_{\rm all}|}{|E_x|}
\,d\lambda^N.
\tag{25}
\]

This is the same positive quantity as the pinned cache's complete normalized Haar total variation, with its original regular \(SU(N)\) factor included in \(F_N\).

By (17), the integrand in (25) is
\(|F_N\sum_wR_N(wz)|/N!\). The triangle inequality and Weyl invariance of both the measure and \(|F_N|\) give the exact finite-rank comparison

\[
\boxed{
\mathcal V_N^{\rm Haar}
\le
\frac1{N!}\sum_w
\int|F_NR_N(wz)|\,d\lambda^N
=\mathcal V_N^B.}
\tag{26}
\]

This comparison is pointwise in the physical fugacities. It does not invoke a saddle approximation, a phase-independent replacement of \(g\), or a large-rank limit.

At \(x_N=r_Ne^{i\theta_x}\), \(r_N=e^{-\tau/N^2}\), the scalar factor has uniform subquadratic logarithmic size:

\[
\prod_{r=2}^N(1-r_N^r)
\le|D_N(x_N)|\le2^{N-1},
\qquad
|\log|D_N(x_N)||=O_\tau(N\log(N+1)).
\tag{27}
\]

More generally, the same conclusion follows from
\(-\log(1-r_N)=o(N)\). Thus division by \(D_N\) changes no quadratic torus-pressure upper estimate on these radius sequences. It still does not justify identifying the two local coefficient arrays.

The pinned [total-variation theorem](https://github.com/TheorySwampland/research-atlas-cache/blob/3849a09b2b61bb6bf30c028093dedc8b27f6e213/problem/0081-n4-sym-index-dressed-entropy/attempt/20261027-common-moment-obstruction/work/total-variation-pressure.md) identifies the exact pressure of (25), on balanced transverse radii \(t\), with the full common-measure functional \(J(t)\). The pinned [four-moment certificate](https://github.com/TheorySwampland/research-atlas-cache/blob/3849a09b2b61bb6bf30c028093dedc8b27f6e213/problem/0081-n4-sym-index-dressed-entropy/attempt/20261027-common-moment-obstruction/work/common-moment-obstruction.md) proves

\[
\inf_{0<t<1}\{-6\log t+J(t)\}>6.15327079>S_*.
\tag{28}
\]

Combining those imported results with the new finite-rank inequality (26) shows that the Borel-current modulus estimator inherits the same obstruction. The cache's [radial-symmetry theorem](https://github.com/TheorySwampland/research-atlas-cache/blob/3849a09b2b61bb6bf30c028093dedc8b27f6e213/problem/0081-n4-sym-index-dressed-entropy/attempt/20261027-common-moment-obstruction/work/radial-symmetry.md) extends that scope to its independent transverse radii and single-electric-boundary choices. These cache conclusions retain their recorded evidence status; no certificate was rerun here.

Equation (28) is a lower bound on an upper estimator. Neither (26) nor (28) is an original-index lower bound or an entropy counterexample. A signed evaluation of (1), a different gauge contour with its complete boundary terms, or another coefficient method is not ruled out.

## Remaining global task

The proper resolution does solve a specific assembly issue: the full source and every Jordan boundary now lie in one explicit finite descent complex, (9), and its complete Euler character is the original normalized coefficient array. No finite-flat framing assumption or unproved equality between a local slice and the original image is needed.

It does not make the full index a sum of the small-centralizer local bounds from the preceding batch. The ordinary torus fixed points of the Springer resolution lie on its zero section, where the scalar is zero and the centralizer has dimension \(N^2-1\). The Borel differential and the orbit-boundary terms carry the additional information. Its Euler factor cannot be replaced by the complete Euler factor of a principal nilpotent slice, as (22) demonstrates.

The remaining target is therefore a signed estimate of the full Borel current or of the finite descent complex, including its positive-root transport and unipotent cohomology differential. Taking gauge modulus after this resolution has the quantified obstruction (26)–(28). No stronger complete coefficient bound or new entropy equality region has been obtained.

## Source record

* [signed-cohomology-complex.md](signed-cohomology-complex.md) and [collision-dt-identification.md](collision-dt-identification.md) supply the original full relative/double-jet differential.
* The scalar regular-sequence argument, finite original-charge specialization, root-occupation bound, Borel character normalization, and modulus comparison are derived here.
* [Hinich (1991)](https://link.springer.com/article/10.1007/BF02773843) supplies rational singularities of the normalized nilpotent orbit closure; [Mehta–van der Kallen, Theorem 4.6](https://webspace.science.uu.nl/~kalle101/simsplit.pdf) supplies a type-\(A\) structure-sheaf vanishing construction. Their use is confined to (7)–(8).
* The cache total-variation, radial-symmetry, and numerical floor results are read-only inputs pinned to commit \(\texttt{3849a09b2b61bb6bf30c028093dedc8b27f6e213}\), linked at their use above.

The universal original coefficient-window entropy assertion remains unresolved.
