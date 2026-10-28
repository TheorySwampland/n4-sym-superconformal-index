# Positive Schur compression of the actual singlet norm

Date: 2026-10-28. Eighth analytic batch. The full entry, current report, four-charge localization, replica obstruction, and existing singlet/forbidden-character reductions were read. Status: a new evaluated complete representation-sector error, awaiting independent review. No full upper bound below gravity, new-density lower bound, or entropy counterexample is established.

## Evaluated result

Let \(f^\lambda=\chi^\lambda(1^{|\lambda|})\) be the dimension of the irreducible symmetric-group representation indexed by the ordinary Schur diagram \(\lambda\). This is an auxiliary diagram dimension, not the dimension of a gauge or flavor representation.

In the complete forbidden-Schur tail of the original SU index, discard every diagram satisfying

\[
\ell(\lambda)>N,\qquad
f^\lambda\le\exp\left(\frac7{15}N^2\right).
\tag{1}
\]

Every physical source mode, symmetric degree, and SU convolution is included. The discarded signed coefficient array has local upper rate at most \(7/15\), and its whole four-charge Gaussian norm has upper rate at most \(7/15\) for every fixed \(\kappa>0\), uniformly when \(\kappa\ge\kappa_0>0\).

At

\[
\alpha_\star=\left(1,\frac{544}{3375},\frac{544}{3375},0\right),
\qquad S_\star=\frac{8\pi\sqrt2}{75},
\]

the strict gap is

\[
\boxed{S_\star-\frac7{15}>\frac1{150}.}
\tag{2}
\]

After the already controlled stable gas is removed, the original equality test is therefore equivalent to that for the complete signed remainder

\[
\boxed{\ell(\lambda)>N,\qquad
f^\lambda>e^{7N^2/15}.}
\tag{3}
\]

This is a global coefficient-array and Gaussian reduction. No intersection with a sharp phase restriction or an auxiliary Gaussian-field event is inferred.

## Singlet and existing exact input

Retain the original unintegrated index and its signed coefficient characters,

\[
\mathcal A_N(U;X)=\sum_a A_{N,a}(U)X^a,
\qquad c_N(a)=\int_{SU(N)}A_{N,a}(U)\,dU,
\qquad q=x_1x_2x_3/p.
\]

The original Gaussian norm is exactly

\[
Z_{N,\kappa}(\alpha)
=\int_{SU(N)}\!\int_{SU(N)}
\sum_a e^{-2\kappa|a-N^2\alpha|^2/N^2}
A_{N,a}(U)\overline{A_{N,a}(V)}\,dU\,dV.
\tag{4}
\]

The two gauge variables remain independent. In particular, (4) is not replaced by the gauge-diagonal trace that has the exponential pure-scalar gap proved in [localized-norm.md](localized-norm.md).

Use the already established Frobenius/singlet identity from [character-singlet-lower.md](character-singlet-lower.md):

\[
E(X)=\exp\left[-\sum_{m\ge1}\frac{f(X^m)}m\right],
\qquad f_\nu(X)=\prod_m f(X^m)^{\nu_m},
\quad z_\nu=\prod_m m^{\nu_m}\nu_m!,
\]
\[
\mathcal I_N=\mathcal S-\mathcal T_N,
\qquad
\mathcal T_N
=E\sum_D\sum_{\substack{\lambda\vdash D\\\ell(\lambda)>N}}
\sum_{\nu\vdash D}\frac{\chi^\lambda(\nu)^2}{z_\nu}f_\nu.
\tag{5}
\]

The rank-independent stable gas \(\mathcal S\) already has zero local and whole-Gaussian rate. Those facts and the saved subquadratic-degree reduction are inputs here, not new conclusions.

For any selected diagram family \(\mathcal C_N\), define its complete signed contribution

\[
F_{N,\mathcal C}
=E\sum_{\lambda\in\mathcal C_N}
\sum_{\nu\vdash|\lambda|}
\frac{\chi^\lambda(\nu)^2}{z_\nu}f_\nu.
\tag{6}
\]

Every coefficient is initially a finite sum in the original positive physical grading
\(j(a)=2(a_1+a_2+a_3)+3a_4\).
The entire-charge bound below proves absolute convergence in every strict grading norm for the families used here.

## Positive finite Schur compression

Fix a physical grading prefix \(j(a)\le J\). Since every monomial of \(f(X^m)\) has grade at least \(2m\), only \(D\le J/2\) contributes. Work in the finite ordinary Hall Hilbert space

\[
\mathscr H_J=\bigoplus_{0\le D\le\lfloor J/2\rfloor}\Lambda^D,
\]

whose Schur basis is orthonormal. The normalized power sums
\(e_\nu=p_\nu/\sqrt{z_\nu}\) are another orthonormal basis. Let \(\Pi_{\mathcal C,J}\) be the orthogonal projection onto the selected Schur diagrams of degree at most \(J/2\).

For each physical charge \(a\), let \(A_a\) be the diagonal operator in the power-sum basis with entries

\[
b_\nu(a)=[X^a]\,E(X)f_\nu(X).
\tag{7}
\]

The full signed SU coefficient convolution has already been performed in (7). Frobenius orthogonality gives the exact singlet coefficient

\[
[X^a]F_{N,\mathcal C}
=\operatorname{Tr}(\Pi_{\mathcal C,J}A_a)
\qquad(j(a)\le J).
\tag{8}
\]

Hilbert–Schmidt Cauchy–Schwarz supplies a genuine positive upper inequality:

\[
\boxed{
|[X^a]F_{N,\mathcal C}|^2
\le\operatorname{rank}(\Pi_{\mathcal C,J})
\operatorname{Tr}(\Pi_{\mathcal C,J}A_aA_a^*).}
\tag{9}
\]

The diagonal entries of this projection in the normalized power-sum basis are

\[
k_{\mathcal C}(\nu)
=\frac1{z_\nu}\sum_{\substack{\lambda\in\mathcal C_N\\|\lambda|=|\nu|}}
\chi^\lambda(\nu)^2.
\tag{10}
\]

Thus the last trace in (9) is
\(\sum_\nu k_{\mathcal C}(\nu)|b_\nu(a)|^2\).
Multiplying (9) by the actual four-charge heat weight and summing preserves the inequality. It does not assert equality with this diagonal cycle sum; the physical cycle vectors can have negative cross terms, as the saved two-scalar example demonstrates.

The positive space in (9) is a finite ordinary symmetric-function space after exact singlet integration. It is not gauge \(L^2\), and its trace is not the forbidden gauge-diagonal replacement in (4).

## Dimension dependence

Suppose the entire selected family satisfies

\[
f^\lambda\le d_N\qquad(\lambda\in\mathcal C_N),
\qquad d_N\ge1.
\tag{11}
\]

A finite-group representation can be made unitary, so its character is a sum of \(f^\lambda\) numbers of modulus one. Therefore \(|\chi^\lambda(\nu)|\le f^\lambda\). If \(p(D)\) is the partition number, (10) yields

\[
k_{\mathcal C}(\nu)\le\frac{p(D)d_N^2}{z_\nu}
\qquad(|\nu|=D).
\tag{12}
\]

Set

\[
P_J=\sum_{D\le\lfloor J/2\rfloor}p(D)
\le(\lfloor J/2\rfloor+1)e^{\pi\sqrt{J/3}}.
\tag{13}
\]

Both the rank of the projection in (9) and every \(p(D)\) in the prefix are at most \(P_J\). This cost is subquadratic at \(J=O(N^2)\).

Use the complete physical coefficient majorant already recorded in the singlet notes:

\[
F_m(b)=
\frac{3e^{-2bm}+3e^{-4bm}+2e^{-3bm}+2e^{-6bm}}
{(1-e^{-3bm})^2}
\le\frac{10}{b^2m^2},
\qquad b>0.
\tag{14}
\]

For the absolute grading norm \(\|F\|_b=\sum_a|[X^a]F|e^{-bj(a)}\),

\[
\|E\|_b\le e^{10\zeta(3)/b^2},\qquad
\|Ef_\nu\|_b\le\|E\|_b\prod_mF_m(b)^{\nu_m}.
\tag{15}
\]

The complete cycle square sum is evaluated exactly by its exponential generating function:

\[
\sum_\nu\frac1{z_\nu}\prod_mF_m(b)^{2\nu_m}
=\exp\left(\sum_{m\ge1}\frac{F_m(b)^2}{m}\right)
\le e^{100\zeta(5)/b^4}.
\tag{16}
\]

For \(j(a)\le J\), the unweighted coefficient \(\ell^2\) norm of \(Ef_\nu\) is at most \(e^{bJ}\|Ef_\nu\|_b\). Insert this into (9), then use (12)–(16). The result is

\[
\boxed{
\left(\sum_{j(a)\le J}|[X^a]F_{N,\mathcal C}|^2\right)^{1/2}
\le d_NP_J
\exp\left(bJ+\frac{10\zeta(3)}{b^2}
+\frac{50\zeta(5)}{b^4}\right).}
\tag{17}
\]

This is the evaluated compression estimate. Its dimension cost is \(d_N\), rather than \(d_N^2\). Taking the physical coefficient before the positive compression is essential to that improvement.

For a fixed \(J=HN^2\), choose \(b=N^{-2/5}\). Every term on the right side of (17) except \(\log d_N\) is \(o(N^2)\). The physical charge prefix contains only polynomially many lattice points: each generating monomial satisfies \(|a|_\infty\le j(a)\), and this property is preserved by products. Consequently its \(\ell^1\) and \(\ell^2\) rates agree. Hence

\[
\limsup_N\frac1{N^2}
\log\left(1+\|F_{N,\mathcal C}\|_{j\le HN^2}\right)
\le\limsup_N\frac{\log d_N}{N^2}.
\tag{18}
\]

No symmetric degree or insertion order has been dropped from a selected complete diagram in this estimate.

## Entire-charge convergence and Gaussian tail

A coarser whole-series bound supplies the tail needed to pass from (17) to the exact Gaussian norm. By (11) and the character bound,

\[
\|F_{N,\mathcal C}\|_b
\le d_N^2\|E\|_b
\sum_{D\ge0}p(D)[z^D]
\exp\left(\sum_{m\ge1}\frac{F_m(b)z^m}{m}\right).
\]

The elementary partition estimate
\(p(D)\le e^{bD+\pi^2/(6b)}\)
and the minimum grade \(2m\) give
\(e^{bm}F_m(b)\le F_m(b/2)\).
Thus

\[
\boxed{
\|F_{N,\mathcal C}\|_b
\le d_N^2
\exp\left(\frac{50\zeta(3)}{b^2}+\frac{\pi^2}{6b}\right).}
\tag{19}
\]

This proves absolute coefficient convergence for every strict grading radius, even for an unbounded collection of degrees. It retains the complete SU factor.

Let

\[
\sigma=\limsup_N\frac{\log d_N}{N^2}<\infty,
\qquad g=(2,2,2,3),\quad |g|^2=21.
\]

Fix a compact set of charge centers, \(\kappa\ge\kappa_0>0\), and any fixed \(b_0>0\). The coefficient bound from (19), followed by Gaussian square completion and a split of the residual Gaussian penalty, bounds the contribution with \(j(a)>HN^2\) by normalized logarithmic square-root rate at most

\[
2\sigma+b_0j(\alpha)+\frac{21b_0^2}{2\kappa_0}
-\frac{\kappa_0[H-j(\alpha)]^2}{84},
\qquad H>j(\alpha).
\tag{20}
\]

The remaining translated lattice Gaussian has polynomial size. Increasing the fixed \(H\) makes (20) arbitrarily negative, uniformly over the chosen centers and \(\kappa\ge\kappa_0\).

Inside that fixed prefix, the Gaussian weight is at most one, so (17) applies. Taking the rank limit first, then increasing \(H\), proves

\[
\boxed{
\limsup_N\frac1{N^2}
\log\left(1+\|F_{N,\mathcal C}\|_{N,\kappa,\alpha}\right)
\le\sigma.}
\tag{21}
\]

The conclusion is uniform for \(\kappa\ge\kappa_0\) and compact centers. In particular, a family with \(\log d_N=o(N^2)\) has zero local and complete Gaussian rate, even when its degree and its forbidden-diagram length are macroscopic.

## Complete small-charge remainder

Apply (21) to the forbidden family in (1), with \(d_N=e^{7N^2/15}\). Let \(L_N=F_{N,\mathcal C}\), and retain

\[
R_N=E\sum_{\substack{\ell(\lambda)>N\\f^\lambda>e^{7N^2/15}}}
\sum_{\nu\vdash|\lambda|}
\frac{\chi^\lambda(\nu)^2}{z_\nu}f_\nu.
\tag{22}
\]

Then the exact original signed decomposition is

\[
\mathcal I_N=\mathcal S-L_N-R_N.
\tag{23}
\]

The complete error \(\mathcal S-L_N\) has both local and whole-Gaussian upper rate at most \(7/15\). The strict target comparison (2) follows without approximate entropy evaluation: \(\pi>157/50\), \(\sqrt2>707/500\), and

\[
\frac{8(157/50)(707/500)}{75}-\frac7{15}
=\frac{12992}{1875000}>\frac1{150}.
\]

The usual added-one triangle inequality therefore gives clipped identities for both original local rates and both fixed-strength Gaussian pressure limits, with clipping threshold \(7/15\). In particular, the desired equality at \(\alpha_\star\) is equivalent to the same assertion for the signed remainder \(-R_N\). The rank limit is taken before \(\kappa\to\infty\), and no finite-strength Gaussian pressure is identified with \(S_\star\).

The removed class contains substantial macroscopic diagrams. For example, take hooks \(\lambda=(D-r,1^r)\) with \(D\le N^2\) and \(N\le r\le N^2/10\). Their length exceeds \(N\), while

\[
f^\lambda=\binom{D-1}{r}
\le\left(\frac{eN^2}{r}\right)^r
\le\exp\left[\frac{N^2}{10}\log(10e)\right]
<e^{7N^2/20}<e^{7N^2/15}.
\tag{24}
\]

Their transposes have the same dimension and are also forbidden whenever their length exceeds \(N\). More generally, on a quadratic degree prefix, diagrams with only \(o(N^2/\log N)\) boxes outside a single row or column have subquadratic log dimension and zero error rate by (21).

## Relation to the replica obstruction

The Schur compression passes the exact scalar test that obstructs the gauge-diagonal trace. For \(f=x\), the operator \(A_a\) in a fixed degree is a scalar multiple of the identity on that degree, and \(\operatorname{Tr}\Pi_{\mathcal C,D}\le p(D)\). The degreewise version of (9), with the exact factor \(E=1-x\), bounds a strict-radius scalar coefficient norm by

\[
2(1+r^2)\sum_{D\ge0}p(D)^2r^{2D},\qquad0<r<1,
\tag{25}
\]

which is finite and independent of gauge rank. Thus this positive upper comparison has zero scalar pressure, whereas the gauge-diagonal replica trace can have positive quadratic pressure. The two comparisons are different operators on different Hilbert spaces.

For the general physical source, (9) remains only an upper inequality. It supplies no lower bound from an isolated diagram, no monotonicity of a signed diagram deletion, and no guarantee that the heavy-diagram norm in (22) is small. The saved negative cross terms remain present in that completed assembly.

The new quantitative progress is the full-Gaussian removal of the dimension class (1), with the complete physical source and original singlet retained. The high-dimension forbidden Schur remainder is unevaluated. Its intersection with a sharp phase or auxiliary-field restriction would require a separately proved overlap bound; none is assumed here.
