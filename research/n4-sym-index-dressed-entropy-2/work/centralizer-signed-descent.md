# Signed centralizer descent and its exact correction

Date: 2026-10-28. Eighth analytic batch. Status: exact original-complex descent, completed Euler identity, and evaluated auxiliary contribution, awaiting independent review. The entry and current report were reread. No benchmark equality or interior counterexample is proved.

The missing gauge operation can now be stated exactly. The original complex is the ordinary invariant complex of the full principal-slice coefficient algebra under its varying universal centralizer. It is not the invariant part of the smaller complex obtained after contracting the nilpotent adjoint pairs. A finite system of commuting Gauss-law operators computes these ordinary invariants.

The finite Gauss-law complex has an explicit, nonzero signed Euler factor with zero \(N^2\) rate, including complete original coefficient and Gaussian tails. Its higher Gauss-law cohomology supplies an exact correction. The aggregate correction has precisely the original local and Gaussian rates. Thus the small local factor can be discarded rigorously, but the higher correction cannot.

A second, proper-resolution construction gives a complete Borel constant-term formula after an explicit scalar normalization. It retains all Jordan boundaries. Its gauge-modulus estimator is no better than the original normalized estimator, so it does not bypass the recorded benchmark modulus obstruction.

These statements distinguish ordinary group invariants, derived rational group invariants, and finite Lie-algebra cohomology throughout. Their difference is already visible in exact rank-two coefficients.

## Full principal-slice complex

Use the original relative coefficient complex

\[
C_N=S_N^{SL_N},\qquad H_N=H(C_N),
\qquad c_N(a)=\operatorname{sdim}(H_N)_a.
\tag{1}
\]

Fix the scalar \(\Phi=\phi^1(0)\). Its invariant base is

\[
R_N=\mathbb C[P_2,\ldots,P_N],
\qquad P_r=\operatorname{Tr}\Phi^r.
\tag{2}
\]

Let \(\mathcal S\subset\mathfrak{sl}_N\) be the principal Kostant section, parametrized by \(R_N\), and let

\[
J=\{(\Phi,g)\in\mathcal S\times SL_N:g\Phi=\Phi g\}
\longrightarrow\mathcal S
\tag{3}
\]

be its universal centralizer. This is the actual varying group scheme. Its principal nilpotent fibre has a unipotent identity component, while its generic fibre is a torus.

Write \(\mathscr B_N\) for the **full** polynomial coefficient algebra obtained by restricting only the constant scalar \(\Phi\) to \(\mathcal S\). Every transverse matrix entry, every derivative mode, every positive-mode current ghost, and the complete nonlinear differential remain in \(\mathscr B_N\). This is the principal target from [nilpotent-derived-slice.md](nilpotent-derived-slice.md), before any adjoint-pair contraction.

The universal centralizer acts by conjugation on those full matrix letters and fixes the scalar base. Its action commutes with the original differential. The compensated scalar action preserves all four original charges on the invariant domain.

## Exact ordinary descent

The [universal-centralizer companion](universal-centralizer-descent.md) proves

\[
\boxed{C_N\cong(\mathscr B_N)^J}
\tag{4}
\]

as complexes with the original four-charge grading.

Here is the finite extension mechanism behind (4). At each fixed transverse degree
\(D=a_2+a_3+a_4\), only finitely many derivative modes and positive-\(D\) factors occur. Before gauge invariants,

\[
(S_N)_D\cong\mathbb C[\mathfrak{sl}_N]\otimes V_D
\tag{5}
\]

for a finite-dimensional coefficient representation \(V_D\). The nonregular scalar locus has codimension at least three. Indeed, a Jordan stratum with \(r\) distinct eigenvalues and full matrix centralizer dimension \(c\) has codimension \(c-r\). A nonregular matrix has \(c\ge N+2\) and \(r\le N-1\).

Hartogs extension therefore gives
\(\Gamma(\mathfrak g_{\rm reg},\widetilde{S_N}_D)=(S_N)_D\), component by component. The Kostant section identifies
\([\mathfrak g_{\rm reg}/SL_N]\) with \(BJ\). Ordinary global sections under this equivalence are exactly the ordinary invariants in (4). The construction is compatible with the full differential and every original charge.

Equation (4) is not an exactness statement for the invariant functor on arbitrary \(J\)-modules. In particular,

\[
H((\mathscr B_N)^J)
\quad\text{is not identified with}\quad
H(\mathscr B_N)^J.
\tag{6}
\]

Passing the small unprojected cohomology through ordinary invariants would require precisely the missing exactness. No such passage is used below.

## Finite Gauss law

On the companion section, the traceless powers

\[
T_r(\Phi)=\Phi^r-\frac1N\operatorname{Tr}(\Phi^r)\mathbf1,
\qquad 1\le r\le N-1,
\tag{7}
\]

form a global \(R_N\)-basis of \(\operatorname{Lie}J\). Let \(\mathsf D_r\) be the induced infinitesimal conjugation derivation on every positive-\(D\) matrix letter. Thus

\[
\mathsf D_rY=[T_r(\Phi),Y],
\qquad
\mathsf D_rP_s=0.
\tag{8}
\]

The derivations commute with each other and with \(Q\). They have scalar degree \(r\).

The companion also proves the ordinary invariant identity

\[
\boxed{
(\mathscr B_N)^J
=\bigcap_{r=1}^{N-1}\ker\mathsf D_r.}
\tag{9}
\]

After inverting the scalar discriminant, \(J\) is a connected torus, whose ordinary invariants equal its infinitesimal invariants. The coaction difference then vanishes generically. Since \(\mathscr B_N\) is free over \(R_N\) and \(J\) is smooth and flat over \(R_N\), it vanishes everywhere. This proves (9) without replacing the varying group by a constant stabilizer.

Introduce odd variables \(\epsilon_r\) of scalar weight \(x^{-r}\), and define the finite Koszul complex

\[
\mathcal K_N^q
=\mathscr B_N\otimes\Lambda^q
\langle\epsilon_1,\ldots,\epsilon_{N-1}\rangle,
\qquad
d_{\rm G}=\sum_{r=1}^{N-1}\epsilon_r\mathsf D_r.
\tag{10}
\]

The ghost weights make \(d_{\rm G}\) preserve the original charges. The original differential and \(d_{\rm G}\) give a bicomplex, with the usual total sign. Put

\[
F_N^q=H^q(\mathcal K_N^\bullet,d_{\rm G}).
\tag{11}
\]

It carries the remaining differential \(Q\), and

\[
\boxed{F_N^0=C_N.}
\tag{12}
\]

This finite Lie-algebra complex is not the complex of rational group cohomology of \(J\). Equation (12) uses only its degree-zero invariants, where (9) is valid.

## Original-charge completion

Let

\[
e_N=\sum_{r=1}^{N-1}r=\frac{N(N-1)}2.
\tag{13}
\]

The scalar weight contributed by the new exterior variables lies between \(-e_N\) and zero. The positive-\(D\) matter letters have scalar depth at least \(-(N-1)D\), while scalar slice coordinates have weights at least one. Consequently, at fixed original charge \(a\), the scalar-coordinate degree in (10) is bounded by

\[
a_1+e_N+(N-1)D(a).
\tag{14}
\]

There are at most \(D\) positive-\(D\) factors and at most \(N-1\) exterior Gauss-law variables. Thus every original charge piece of the bicomplex is finite and bounded in both cohomological directions. All Euler identities and spectral sequences below are coefficientwise finite. No infinite degree-zero group-coordinate series is substituted for (10).

For \(\chi_Q(F_N^q)\), include the scalar ghost weights but use the parity inherited from the original coefficient complex, before adding the horizontal degree \(q\). The total Euler identity is then

\[
\operatorname{sch}H(\operatorname{Tot}\mathcal K_N)
=\sum_{q=0}^{N-1}(-1)^q\chi_Q(F_N^q).
\tag{15}
\]

Define

\[
\mathcal E_N=\operatorname{sch}H(\operatorname{Tot}\mathcal K_N),
\qquad
\mathcal R_N=\sum_{q=1}^{N-1}(-1)^{q+1}\chi_Q(F_N^q).
\tag{16}
\]

Equations (12) and (15) give the exact original Euler decomposition

\[
\boxed{\mathcal I_N=\mathcal E_N+\mathcal R_N.}
\tag{17}
\]

The second term is an actual finite alternating sum of higher Gauss-law cohomology complexes. It is not deleted, assumed small, or identified with a positive multiplicity.

## Evaluated auxiliary Euler factor

For the principal slice, write

\[
A_N(x)=\sum_{r=1}^{N-1}x^{-r},
\qquad
B_N(x)=\sum_{r=2}^{N}x^r,
\qquad
\mathcal C=\frac{(1-u)(1-v)}{(1-p)(1-q)},
\quad pq=xuv.
\tag{18}
\]

The exact full slice Euler factor from the seventh batch is

\[
\operatorname{sch}\mathscr B_N
=\operatorname{PE}[A_N+(B_N-A_N)\mathcal C].
\tag{19}
\]

The exterior variables in (10) contribute \(\operatorname{PE}[-A_N]\). Therefore

\[
\boxed{
\mathcal E_N
=\operatorname{PE}[(B_N-A_N)\mathcal C].}
\tag{20}
\]

This is an exact full-source expression, not a linearized approximation. Splitting off its \(D=0\) part gives the explicit nonzero factor

\[
\boxed{
\mathcal E_N
=(-1)^{N-1}x^{-e_N}\frac{1-x}{1-x^N}
\operatorname{PE}[(B_N-A_N)(\mathcal C-1)].}
\tag{21}
\]

The rational prefactor follows by canceling the products
\(\prod_{r=1}^{N-1}(1-x^{-r})\) and
\(\prod_{r=2}^{N}(1-x^r)\). All fields and derivative modes remain in the second factor.

There is also a complete dimension bound for the total cohomology, obtained from the other spectral sequence. First take the original \(Q\)-cohomology of \(\mathscr B_N\), then retain the finite exterior alphabet. With the seventh-batch function

\[
F(t)=8\sum_{m\ge1}\frac{t^m}{m(1-t^m)^2},
\tag{22}
\]

one gets

\[
\boxed{
\begin{aligned}
\sum_a\dim H(\operatorname{Tot}\mathcal K_N)_a
r^{a_1}t^{D(a)}
\le{}&
2^{N-1}r^{-e_N}(1-r)^{-(N-1)}\\
&\times
\exp[(N-1)F(t r^{-(N-1)})],
\end{aligned}}
\tag{23}
\]

whenever \(t r^{-(N-1)}<1\). The dimension bound is applied after taking unprojected \(Q\)-cohomology; it is not passed through ordinary \(J\)-invariants.

At \(r_N=e^{-1/N^2}\), the logarithm of (23) is \(O_t(N\log N)\) for every fixed \(t<1\). The usual original-charge Cauchy estimate followed by \(t\uparrow1\) proves

\[
\boxed{s_\pm^{\mathcal E}(\alpha)=0.}
\tag{24}
\]

Completing the square with
\(w_N=(N^{-2},\beta,\beta,\beta)\), \(\beta=-\log t\), in the complete weighted \(\ell^1\) bound gives

\[
\boxed{
G^{\mathcal E}_{N,\kappa}(\alpha)\longrightarrow0
\qquad(\kappa>0).}
\tag{25}
\]

Every charge tail is included. The added one covers any vanishing coefficient window.

On the legal four-phase torus with scalar modulus \(r_N\) and fixed transverse modulus \(t<1\), (21) is itself nonzero and has raw pressure zero uniformly in phase. Its plethystic logarithm has magnitude \(O_t(N)\), while the rational factor has only polynomial upper and lower size. This is a complete signed amplitude for the auxiliary total; it is not an amplitude for the original index.

## Exact entropy retained by the higher correction

Write \(e_N(a)\) and \(r_N(a)\) for the coefficients of (16). Equation (17) gives

\[
c_N(a)=e_N(a)+r_N(a).
\tag{26}
\]

The zero-rate bounds (24)–(25) and the weighted norm triangle inequality imply

\[
\boxed{
s_\pm^{\mathcal R}(\alpha)=s_\pm(\alpha),
\qquad
G^{\mathcal R}_{N,\kappa}(\alpha)-G_{N,\kappa}(\alpha)
\longrightarrow0.}
\tag{27}
\]

All limits retain the original rank order and the original four-charge windows. Thus the missing signed entropy is carried by the aggregate higher Gauss-law correction, not by the evaluated local factor.

This is not a closed bootstrap. Already at transverse degree zero,

\[
F_N^q\big|_{D=0}
=R_N\otimes
\Lambda^q\langle\epsilon_1,\ldots,\epsilon_{N-1}\rangle,
\tag{28}
\]

because the Gauss-law operators kill the scalar base. The higher terms retain shifted copies of the scalar invariant ring. For \(N=2\), for example,

\[
\mathcal I_2^{\rm sc}=\frac1{1-x^2},
\qquad
\mathcal E_2^{\rm sc}=-\frac1{x(1+x)},
\qquad
\mathcal R_2^{\rm sc}=\frac{x^{-1}}{1-x^2}.
\tag{29}
\]

They satisfy (17) exactly. Knowing the small auxiliary factor therefore does not evaluate the correction, even on the scalar face.

At an inherited point of positive original signed entropy, (27) forces positive signed entropy in the higher correction. Since it contains only \(N-1\) horizontal degrees, some rank-dependent higher degree must have at least that exponential signed size along the relevant local lower sequence. This does not determine a fixed horizontal degree, a parity-pure sector, or the benchmark entropy.

## Order of cohomology and invariants

The obstruction to interchanging the two operations has an actual exponential size in this problem. The principal-slice estimate used in (23), before adding any Gauss-law variable, bounds the ordinary dimension of \(H(\mathscr B_N)\) in every fixed original window by a zero \(N^2\) rate. Its ordinary \(J\)-invariant subspace is no larger.

In contrast, at any point where the inherited ordinary-core theorem gives an original signed rate \(S>0\), the exact descent (4) gives

\[
\boxed{
\text{local signed rate of }H((\mathscr B_N)^J)=S,
\qquad
\text{local dimension rate of }H(\mathscr B_N)^J=0.}
\tag{29a}
\]

The corresponding complete Gaussian upper rate of the latter is also zero. This uses the inherited ordinary-core result at its recorded evidence status; it does not establish a new equality region. It does establish that taking ordinary invariants after the unprojected cohomology loses an exponential contribution in the actual full-source family, not merely in an auxiliary counterexample.

Consequently an argument based on the small contracted alphabet needs a genuine estimate of the higher correction in (16), or another proof that controls ordinary invariants before cohomology. A rank-linear number of Gauss-law operators alone does not make that correction subquadratic.

## Rational derived descent is a different object

The true rational group-derived object satisfies a geometric boundary triangle. Let
\(Z=\mathfrak g\setminus\mathfrak g_{\rm reg}\). Then

\[
R\Gamma_Z(\mathfrak g,S_N)^{SL_N}
\longrightarrow C_N
\longrightarrow R\Gamma(BJ,\mathscr B_N)
\longrightarrow.
\tag{30}
\]

The companion [universal-centralizer-descent.md](universal-centralizer-descent.md) proves this at fixed transverse degree using the same regular-locus descent. The higher rational group cohomology is not the finite Lie cohomology in (11). Local-cohomology terms can have a different scalar completion, so (30) is not automatically a coefficientwise Euler identity in the original chamber.

For \(N=2\), the nonregular scalar locus is the origin of \(\mathbb A^3\). With no transverse letters, the actual rational derived invariants are

\[
H^0(BJ,\mathcal O)=\mathbb C[c],
\qquad
H^1(BJ,\mathcal O)=0,
\qquad
H^2(BJ,\mathcal O)
=x^{-1}\bigl(\mathbb C[c,c^{-1}]/\mathbb C[c]\bigr),
\quad \deg_x c=2.
\tag{31}
\]

The \(H^2\) weights are \(-3,-5,\ldots\). Its derived specialization supplies the degree-one additive-group class at the nilpotent fibre. Neither the generic torus calculation nor the constant nilpotent Lie algebra gives (31).

Even this fixed-charge finiteness can fail under naive derived block assembly. For two independent copies sharing the scalar grading, the vectors \(c_1^k\otimes x^{-1}c_2^{-(k+1)}\), \(k\ge0\), are independent and all have scalar weight \(-3\). This is an explicit product-family obstruction to termwise Euler assembly, not an identification with the full higher-rank universal centralizer.

The discrepancy is not confined to negative physical grade. In the full rank-two boundary complex, the coefficient at

\[
a=(1,2,2,-2),\qquad D=2,\qquad j=4,
\tag{32}
\]

has Euler value \(+1\): the local-cohomology socle \(x^{-3}\) combines with the unique invariant quadratic of the even letter \(xq\). The original coefficient at (32) is zero. Thus substituting the derived regular-locus object for the original complex can change an exact coefficient at positive physical grade.

Equations (30)–(32) supply a concrete boundary correction mechanism. They are not used to replace the finite completed identity (17).

## Proper resolution with every orbit boundary

The independent [orbit-resolution companion](centralizer-orbit-resolution.md) constructs a global alternative. Define

\[
\mathcal D_N(x)=\prod_{j=2}^{N}(1-x^j),
\qquad
g=f-x=(1-x)h.
\tag{33}
\]

The scalar invariant sequence \(P_2,\ldots,P_N\) is regular on the full scalar matrix ring and its coefficient-module extension. Its finite Koszul complex identifies
\(\mathcal D_N\mathcal I_N\) with the full coefficient complex restricted to the nilpotent cone.

The Springer resolution \(T^*\mathrm{Fl}_N\to\mathcal N_N\), with its proper structure-sheaf pushforward, then retains every nilpotent Jordan boundary. Derived Borel induction gives the exact original-chamber identity

\[
\boxed{
\mathcal D_N(x)\mathcal I_N(X)
=\operatorname{CT}_{z}
\left[
\operatorname{PE}\bigl(g(X)\chi_{\rm adj}(z)\bigr)
\prod_{\alpha>0}
\frac{1-z^\alpha}{1-xz^\alpha}
\right].}
\tag{34}
\]

The numerator is the finite unipotent-cohomology factor; the denominator is expanded in nonnegative scalar powers. The companion proves the finite root-occupation and original-charge completion, records the primary proper-pushforward input, and checks the exact Weyl normalization.

The original series is recovered by dividing by \(\mathcal D_N\) in its specified scalar chamber. Multiplication by this polynomial shifts scalar coefficient windows, so no equality of local coefficient rates between the normalized and original arrays is asserted. On \(|x|=e^{-\tau/N^2}\), both the normalization and its reciprocal have uniform subquadratic logarithm; torus pressure and Cauchy upper estimates therefore transfer after division.

The proper boundary is indispensable. At \(N=2\), removing the zero section from \(T^*\mathbb P^1\) changes the invariant derived scalar Euler factor from \(1\) to \(1-x^{-1}\). The missing \(+x^{-1}\) comes from the boundary. A regular orbit alone cannot replace the proper current in (34).

## Quantitative limitation of the Borel modulus

Weyl symmetrization of the Borel factor in (34) gives exactly the normalized original scalar/Haar kernel. The complete physical source is Weyl invariant. Pointwise triangle inequality followed by integration therefore shows

\[
\boxed{
\text{Borel gauge-modulus estimator}
\ \ge\
|\mathcal D_N(x)|
\times
\text{original gauge-modulus estimator}.}
\tag{35}
\]

This is a comparison of upper estimators, not of signed index values. The subquadratic normalization on the original scalar regulator preserves their leading rate comparison.

Consequently, the recorded optimized original-modulus floor above \(6.15327079\) at \((5,3,3,0)\) also obstructs this proper resolution followed by the same gauge-modulus step. It remains above \(S_*=\pi\sqrt{15}/2\). The complete signed Borel current can still cancel; that cancellation is not evaluated here.

## Remaining target

The exact missing operation is now explicit in two complementary forms:

* Ordinary universal-centralizer invariants give the original complex. The finite Gauss-law total has a computed zero-rate Euler factor, while the higher correction in (16) retains all original entropy.
* Proper Springer pushforward gives a complete signed Borel current with every Jordan boundary. Its modulus estimator has a proved obstruction, leaving the signed current itself as the target.

Neither route allows the small contracted principal-slice cohomology to pass through ordinary invariants without correction. Neither replaces the varying group by a fixed centralizer. The original benchmark coefficient rate remains unevaluated; the strongest complete upper bound remains \(8.133312\), and no new lower bound or equality region is obtained.

## Source and scope

* [universal-centralizer-descent.md](universal-centralizer-descent.md) proves the full ordinary descent, infinitesimal-kernel identity, rational boundary triangle, and explicit rank-two correction.
* [centralizer-orbit-resolution.md](centralizer-orbit-resolution.md) proves the proper nilpotent resolution, completed Borel current, and modulus comparison, with primary sources pinned there.
* [nilpotent-derived-slice.md](nilpotent-derived-slice.md) supplies the full unprojected slice character and all-normal weighted dimension bound. It is used only before taking the finite total cohomology, not through ordinary group invariants.
* Equations (10)–(29) give the new finite completed Gauss-law assembly, evaluated total factor, and exact original-rate transfer to its higher correction.

No unchanged proof was rerun and no numerical search was used. The new signed identities and estimates await independent review.
