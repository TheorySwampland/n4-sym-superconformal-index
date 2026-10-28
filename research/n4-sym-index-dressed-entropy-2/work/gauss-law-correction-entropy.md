# One Gauss-law correction and its entropy

Date: 2026-10-28. Ninth analytic batch. Status: exact cohomological-degree localization with an evaluated complete error, together with character calculations, awaiting independent review. The entry and current report were reread. No new full-index equality region or interior counterexample is established.

The entire higher Gauss-law correction can be placed in one actual cokernel complex. On the full principal-slice coefficient algebra, the first infinitesimal conjugation operator already has the original invariant complex as its global kernel. The resulting one-ghost total has zero original local and complete Gaussian rate. The shifted cokernel consequently has exactly the original entropy rates at every intensive charge.

This reduces the earlier alternating sum over \(1,\ldots,N-1\) horizontal degrees to a single degree-one target, without deleting a generic torus term or assuming an exact invariant functor. It does not evaluate that target's signed rate at the small-density test point or the benchmark.

The cokernel has a canonical torsion part and a reflected covariant quotient. Its cochain torsion can occur on additive weight resonances away from scalar eigenvalue collisions. The original differential removes those off-discriminant resonances. The remaining torsion cohomology and the signed reflected quotient are still unevaluated at growing rank.

## Completed input

Let \(R_N=\mathbb C[P_2,\ldots,P_N]\) be the scalar invariant ring, and let \(\mathscr B_N\) be the full coefficient dg algebra on the principal Kostant section. Every positive-transverse-degree matrix entry, derivative mode, ghost, and nonlinear term remains in this algebra. The eighth-batch [ordinary descent theorem](universal-centralizer-descent.md) gives

\[
C_N=(\mathscr B_N)^J
=\bigcap_{r=1}^{N-1}\ker\mathsf D_r,
\qquad
\mathsf D_rY=[\Phi^r,Y],
\tag{1}
\]

where \(J\) is the varying universal centralizer and \(Q\) commutes with every \(\mathsf D_r\). Trace-free powers give the same derivations. Each fixed transverse-degree packet is a finite free \(R_N\)-module before taking \(Q\)-cohomology.

The complete original index is
\(\mathcal I_N=\operatorname{sch}H(C_N)\). Ordinary invariants in (1) have not been moved through the adjoint-pair contraction.

## One global constraint suffices

In fact,

\[
\boxed{C_N=\ker\mathsf D_1.}
\tag{2}
\]

To prove (2), work at fixed transverse degree and cochain degree, so the coefficient representation is finite dimensional. Extend the fraction field of \(R_N\) to its ordered eigenvalue splitting field. The generic eigenvalues \(\lambda_1,\ldots,\lambda_N\) satisfy only
\(\sum_i\lambda_i=0\). On a torus weight \(\mu\), the operator \(\mathsf D_1\) acts by

\[
\mu(\lambda)=\sum_i\mu_i\lambda_i.
\tag{3}
\]

This is nonzero in that field unless \(\mu\) is the zero \(SL_N\)-weight. Hence the generic kernel of \(\mathsf D_1\) is exactly the torus zero-weight space, which is killed by every \(\mathsf D_r\).

Now let \(b\in\mathscr B_N\) obey \(\mathsf D_1b=0\). Each \(\mathsf D_rb\) vanishes over the fraction field. The coefficient module is \(R_N\)-torsion-free, so \(\mathsf D_rb=0\) already over \(R_N\). Equation (1) proves (2). The reverse inclusion is immediate.

This argument is global over the scalar base. It does not assert that the first generator detects every other generator after specializing to an individual scalar matrix.

## Actual cokernel complex

Define

\[
\mathscr C_N=\mathscr B_N/\mathsf D_1\mathscr B_N.
\tag{4}
\]

This is a quotient of graded \(R_N\)-modules and a genuine \(Q\)-complex, since
\([Q,\mathsf D_1]=0\). It is generally not a quotient algebra: the image of a derivation need not be an ideal.

It is nevertheless a dg module over the original invariant algebra \(C_N\). If \(a\in\ker\mathsf D_1\), then
\(a\,\mathsf D_1b=\mathsf D_1(ab)\), so invariant multiplication descends to (4). This observation alone does not supply an entropy estimate for such multiplication.

Introduce one odd variable \(\epsilon\) of scalar weight \(x^{-1}\). The two-term horizontal complex is

\[
\mathscr B_N
\xrightarrow{\ \epsilon\mathsf D_1\ }
x^{-1}\mathscr B_N.
\tag{5}
\]

Its horizontal cohomology is

\[
H_{\rm hor}^0=C_N,\qquad
H_{\rm hor}^1=x^{-1}\mathscr C_N.
\tag{6}
\]

Both carry the full original differential \(Q\). No higher horizontal degree occurs.

The charge completion is finite. Positive-\(D\) matter letters have scalar depth at least \(-(N-1)D\), scalar section coordinates have positive scalar weights, and the one new exterior variable lowers scalar charge by at most one. At fixed original charge \(a\), scalar-coordinate degree is therefore bounded by

\[
a_1+1+(N-1)D(a).
\tag{7}
\]

Thus every charge piece of (5) is finite in both cohomological directions. The exterior variable is a bookkeeping device for the finite complex, not an expansion of universal-centralizer group coordinates.

Let

\[
\mathcal A_N=x^{-1}\operatorname{sch}H_Q(\mathscr C_N),
\qquad
\mathcal E_N^{(1)}
=\operatorname{sch}H(\operatorname{Tot}(5)).
\tag{8}
\]

In \(\mathcal A_N\), the displayed scalar shift is included while parity is inherited from the original \(Q\)-complex. The horizontal degree-one sign belongs to the total Euler formula. Equations (2), (5), and (6) give the exact identity

\[
\boxed{\mathcal I_N=\mathcal E_N^{(1)}+\mathcal A_N.}
\tag{9}
\]

## Evaluated error

Write

\[
A_N(x)=\sum_{r=1}^{N-1}x^{-r},\qquad
B_N(x)=\sum_{r=2}^{N}x^r,\qquad
\mathcal C=\frac{(1-u)(1-v)}{(1-p)(1-q)},
\quad pq=xuv,
\tag{10}
\]

and

\[
D_N(x)=\prod_{r=2}^N(1-x^r).
\tag{11}
\]

The full principal-slice Euler factor is
\(\operatorname{PE}[A_N+(B_N-A_N)\mathcal C]\). Consequently the complete one-ghost factor is

\[
\boxed{
\begin{aligned}
\mathcal E_N^{(1)}
&=(1-x^{-1})
\operatorname{PE}[A_N+(B_N-A_N)\mathcal C]\\
&=\frac{1-x^{-1}}{D_N(x)}
\operatorname{PE}[(B_N-A_N)(\mathcal C-1)].
\end{aligned}}
\tag{12}
\]

This is a nonzero full-source factor in the stated completion. No source mode or transverse phase is omitted.

For a complete coefficient bound, first take \(Q\)-cohomology on the unprojected slice, then use the two-term spectral sequence of (5). The seventh-batch all-normal estimate gives

\[
\boxed{
\begin{aligned}
\sum_a\dim H(\operatorname{Tot}(5))_a\,
r^{a_1}t^{D(a)}
\le{}&(1+r^{-1})(1-r)^{-(N-1)}\\
&\times
\exp[(N-1)F(t r^{-(N-1)})],
\end{aligned}}
\tag{13}
\]

where

\[
F(t)=8\sum_{m\ge1}\frac{t^m}{m(1-t^m)^2},
\qquad t r^{-(N-1)}<1.
\tag{14}
\]

This dimension estimate is made before imposing ordinary invariants. Equation (2) is used in the other horizontal spectral sequence, whose cokernel is retained explicitly.

Set \(r_N=e^{-1/N^2}\). For every fixed \(t<1\), the logarithm of (13) is \(O_t(N\log N)\). Original local Cauchy extraction, followed by \(t\uparrow1\), proves zero local error rate. Completing the square for
\((N^{-2},-\log t,-\log t,-\log t)\), then taking \(t\uparrow1\), controls the entire four-charge Gaussian tail as well:

\[
\boxed{
s_\pm^{\mathcal E^{(1)}}(\alpha)=0,
\qquad
G_{N,\kappa}^{\mathcal E^{(1)}}(\alpha)\longrightarrow0
\quad(\kappa>0).}
\tag{15}
\]

A quantitative choice is \(t_N=e^{-N^{-1/3}}\). Since
\(F(e^{-\beta})\le8\zeta(3)/\beta^2\), (13) gives normalized error
\(O_{\alpha,\kappa}(N^{-1/3})+O(\log N/N)\), uniformly on fixed compact charge sets. The full source and scalar Laurent tail remain in this estimate.

On the legal phase torus with scalar modulus \(r_N\) and fixed transverse modulus \(t<1\), (12) is uniformly nonzero and has raw pressure zero. Its source logarithm is \(O_t(N)\), and its scalar product has logarithm \(O(N\log N)\) in both directions. This is an evaluated auxiliary amplitude, not a statement that the original index is nonzero on that entire torus.

## Localization of the complete higher correction

Let \(a_N(a)\) denote the coefficient of \(\mathcal A_N\). From (9) and (15),

\[
\boxed{
s_\pm^{\mathcal A}(\alpha)=s_\pm(\alpha),
\qquad
G_{N,\kappa}^{\mathcal A}(\alpha)-G_{N,\kappa}(\alpha)
\longrightarrow0.}
\tag{16}
\]

The statement keeps every original charge, all integer ranks, the order of limits, and the added one.

Let \(\mathcal R_N\) be the eighth-batch aggregate over horizontal degrees \(1,\ldots,N-1\), with old evaluated total \(\mathcal E_N\). The two exact decompositions give

\[
\mathcal R_N-\mathcal A_N
=\mathcal E_N^{(1)}-\mathcal E_N.
\tag{17}
\]

Both terms on the right have zero complete error rate. Thus (16) is a genuine localization of the whole aggregate to a single actual degree-one cokernel. It is not a claim that the individual higher cohomology groups of the old complex vanish.

At the benchmark and at the small-density test point, the shifted cokernel in (8) is still unevaluated. No inequality below the respective gravitational entropy follows from (16) alone.

## Fibre resonance and the original differential

The global equality (2) can fail on a particular regular semisimple fibre. In \(SL_3\), two distinct even adjoint letters contain the physical torus weight

\[
\mu=(1,1,-2).
\tag{18}
\]

At \(\Phi=\operatorname{diag}(a,-a,0)\), \(a\ne0\), this weight obeys

\[
\mu(\Phi)=0,\qquad
\mu(\Phi^2)=2a^2\ne0.
\tag{19}
\]

The eigenvalues are distinct, so the scalar discriminant is nonzero. On the ordered eigenvalue cover, the corresponding one-operator cokernel contains a module supported on the weight hyperplane \(\mu(\lambda)=0\). Such additive resonances need not be scalar eigenvalue collisions. They do not produce additional global sections of \(\ker\mathsf D_1\), because the generic and torsion-free argument proving (2) still applies.

The [degree-localization companion](gauss-law-degree-localization.md) proves a further distinction. After inverting the discriminant and passing to the ordered cover, the full original \(Q\)-complex has an equivariant off-diagonal contraction. Its cohomology is the Cartan alphabet, of torus weight zero. Every nonzero-weight complex is bounded and free at fixed transverse degree, and is contractible over that cover.

The contraction can therefore be applied after quotienting a nonzero weight complex by \(\mu(\lambda)\): only root differences were inverted. Thus the nonzero-weight resonance quotients are \(Q\)-acyclic off the discriminant. They are visible as cochain modules but do not provide a new non-Cartan entropy contribution there.

This is a localization statement about the actual differential. It is not an unlocalized coefficient bound, since the localized scalar completion can have infinite fixed-charge pieces.

## Canonical torsion and the reflected quotient

Let

\[
\mathscr T_N=\operatorname{tors}_{R_N}\mathscr C_N,
\qquad
\mathscr U_N=\mathscr C_N/\mathscr T_N.
\tag{20}
\]

The torsion is canonical and \(Q\)-stable because \(Q\) is \(R_N\)-linear. Thus

\[
0\longrightarrow\mathscr T_N
\longrightarrow\mathscr C_N
\longrightarrow\mathscr U_N
\longrightarrow0
\tag{21}
\]

is an exact sequence of original-charge complexes.

For each finite physical \(G\)-packet, the common invariant kernel is a vector subbundle of the section module. The endpoint theorem of Ginzburg, used precisely in [gauss-law-degree-localization.md](gauss-law-degree-localization.md), supplies its constant dimension on every regular scalar matrix. Pairing with the dual packet therefore gives a surjection from the one-operator cokernel to the dual covariant bundle; its kernel is exactly \(R_N\)-torsion. This identifies the graded character of the quotient in (20). It does not assume that \(Q\) is self-adjoint or that the induced differential is the dual of the original invariant differential.

Introduce an independent scalar-reference variable \(s\), keeping the complete physical source \(g(X)=f(X)-x\) fixed, and define

\[
\mathcal H_N(s;X)
=D_N(s)\int_{SU(N)}dU\,
\operatorname{PE}[(s+g(X))\chi_{\rm adj}(U)].
\tag{22}
\]

At each fixed transverse degree \(D\), this is a polynomial in \(s\), of degree at most \((N-1)D\). All original source signs and physical powers of \(x\) remain in its coefficients. The reflected quotient has the exact Euler character

\[
\boxed{
\operatorname{sch}H_Q(\mathscr U_N)
=\frac{\mathcal H_N(x^{-1};X)}{D_N(x)}.}
\tag{23}
\]

Here only the independent scalar-reference variable is reflected. Replacing \(g(X)\) by a reflected or absolute source is not allowed.

Consequently (9) splits further into

\[
\boxed{
\mathcal I_N
=\mathcal E_N^{(1)}
+\frac{x^{-1}\mathcal H_N(x^{-1};X)}{D_N(x)}
+x^{-1}\operatorname{sch}H_Q(\mathscr T_N).}
\tag{24}
\]

Both terms after the evaluated error are retained. The off-discriminant contraction above shows that \(H_Q(\mathscr T_N)\) is discriminant torsion. No global estimate of its multiplicity or even–odd imbalance has been obtained. The reflected quotient in (23) also remains unevaluated at growing rank.

The reflection in (23) does not authorize reversing a Borel root-cone expansion. On \(SL_2\), the adjoint harmonic polynomial is \(K(s)=s\), so its reflected value is \(x^{-1}\). Using the same unit-torus constant-term prescription after a rational root-factor inversion instead gives \(x^2\). The companion derives this boundary discrepancy explicitly. A rational identity of kernels does not preserve the original coefficient prescription.

## Computed packet character

Two companion calculations evaluate substantial finite representation data while preserving the full physical source assembly.

The [representation calculation](gauss-law-representation.md) gives:

* For every physical \(SL_2\) packet \(V_{2j}\), the first-generator kernel and shifted cokernel are free over \(R=\mathbb C[c]\), with characters \(x^j/(1-x^2)\) and \(x^{-j-1}/(1-x^2)\). The odd highest-weight packets have torsion, but they are excluded by the center-trivial physical adjoint alphabet.
* For every physical \(SL_3\) packet, all full Gauss-law cohomology modules are graded free. Their endpoint numerators are \(K_V(x)\) and \(x^{-3}K_{V^*}(x^{-1})\); the middle numerator is fixed by these endpoints and the exact Koszul Euler character.
* The adjoint packet is computable in every rank because \(L_\Phi^r-R_\Phi^r\) is divisible by \(L_\Phi-R_\Phi\). The remaining horizontal operators reduce to zero operators after a homogeneous triangular basis change, giving a closed exterior-degree character.

These formulas include the exact physical multiplicity and parity when packets are reassembled. They do not amount to a summation of all growing-rank packets at quadratic charge.

The [degree calculation](gauss-law-degree-localization.md) proves the full endpoint reflection in every rank and localizes possible middle-degree nonflatness: over scalar characteristic polynomials with root multiplicities at most three, the full Koszul modules have the expected bundle behavior. This does not remove that region's signed contribution or bound the middle degree globally.

Two bounded exact \(SL_4\) tests, retained with their scripts and certificates, found no middle-degree dimension jump in the physical packets \(\operatorname{End}(\mathbb C^4)^{\otimes3}\) and \(\operatorname{Sym}^4(\Lambda^2\mathbb C^4)\). They are evidence for a possible wider flatness mechanism, not a proof. No broader numerical search was performed.

Even global flatness, if later established, would not alone evaluate the signed source-weighted covariant polynomials in (22) or their reflection. The scalar-source character sum and its completion would still need an estimate.

## Remaining entropy calculation

The new complete target is the single actual \(Q\)-complex \(\mathscr C_N\) in (4), with the scalar shift in (8). Its aggregate rate is the original rate by (16), with an evaluated vanishing error. The earlier sum over a rank-dependent set of horizontal degrees is no longer required.

Its decomposition (24) isolates two remaining quantities: the signed reflected covariant quotient and the cohomology of its canonical scalar-base torsion. Neither can presently be discarded at the target density. Generic torus exterior factors, low-rank freeness, or the small unprojected slice cohomology do not supply that estimate.

The strongest complete benchmark coefficient upper bound remains \(8.133312\). The complete small-density pressure still has no proved bound below gravity. The universal coefficient-window assertion is unresolved.

## Source and scope

* [centralizer-signed-descent.md](centralizer-signed-descent.md) and [universal-centralizer-descent.md](universal-centralizer-descent.md) supply the completed full-complex ordinary descent and the earlier finite correction.
* [nilpotent-derived-slice.md](nilpotent-derived-slice.md) supplies the all-normal unprojected cohomology estimate used only for the evaluated one-ghost total.
* [gauss-law-representation.md](gauss-law-representation.md) supplies the exact packet calculations and records both bounded finite certificates.
* [gauss-law-degree-localization.md](gauss-law-degree-localization.md) supplies endpoint duality, its primary-source hypotheses, the reflected-source completion, and the precise resonance/torsion distinction.
* Equations (2)–(17) give the new one-generator descent and complete cohomological-degree localization. Equations (20)–(24) assemble the canonical cokernel decomposition without deleting either unevaluated signed term.

No unchanged proof was rerun. The original four charges, physical signs, full derivative source, and all integer ranks are retained throughout.
