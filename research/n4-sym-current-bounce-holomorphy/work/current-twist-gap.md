# Low twist selection in the planar current trace

At each fixed dimension and spin, the leading generalized-free double-current contribution to the Euclidean current trace has twist at least six. Its entire twist-four double-trace source vanishes after quotienting translation descendants. This is stronger than treating the infinite twist-four double-current family as an arbitrary unknown thermal coefficient sequence.

Under a local large-\(N\) expansion with the usual thermal factorization, the only factorized twist-four double-trace mean capable of compensating an \(N^{-2}\) trace source is the derivative-free spin-four double-stress operator. It gives a finite \(u^5\) retarded term. The trace selection removes the leading source that would otherwise generate a thermally enhanced twist-four logarithm.

These are fixed-sector statements. They do not justify interchanging the unbounded spin sum with the planar limit. They also do not turn a fixed-spin string dimension gap into a uniform single-trace twist gap. The note gives the resulting conditional spectral reduction and an exact distributional transform for the borderline twist-four sector.

## Trace selection at leading large \(N\)

Use the normalized protected current \(j_\mu\), of exact dimension three. In the standard vacuum large-\(N\) operator expansion, the leading double-trace term is the generalized-free normal-ordered bilocal. Taking the external trace gives

\[
\delta^{\mu\nu}:j_\mu(x)j_\nu(0):
=\sum_{\ell\geq0}\frac{x^{\alpha_1}\cdots x^{\alpha_\ell}}{\ell!}
:\partial_{\alpha_1}\cdots\partial_{\alpha_\ell}j_\mu(0)j^\mu(0):.
\tag{1}
\]

This identity is used coefficient by coefficient in the local OPE; no convergence of its complete thermal expectation has yet been assumed. The coefficient at Taylor order \(\ell\) has dimension \(6+\ell\) and, after contraction of the current indices, transforms with at most \(\ell\) free symmetric traceless indices. Thus a conformal primary with nonzero homogeneous thermal mean in that coefficient has

\[
J\leq\ell,
\qquad
\boxed{\tau=\Delta-J\geq6.}
\tag{2}
\]

Conformal-primary completion can introduce descendants of lower-dimension primaries, including twist-four primaries. Every translation descendant has zero homogeneous thermal mean, so those terms do not change (2). Conservation removes representations or relates descendants; it cannot create a rank-\(\ell+2\) primary in a rank-\(\ell\) Taylor coefficient.

The untraced generalized-free current product does contain leading double-current primaries with \(\Delta=6+\ell\), \(J=\ell+2\), and twist four. Equation (1) shows why they do not contribute to the traced thermal OPE at leading order. This is a property of the traced source, not a statement that the operators or their connected thermal one-point functions vanish.

Equivalently, let \(V_{4,J}\) be the full degenerate leading twist-four double-trace subspace at a fixed even spin. The leading source vector for the trace obeys

\[
\boxed{f_{0,4,J}^{\rm tr}=0\quad\text{on }V_{4,J}.}
\tag{3}
\]

It is a basis-independent statement. Rotating among \([JJ]\), other stress-multiplet bilinears, and their degenerate conformal-primary representatives does not restore a nonzero vector. The only disconnected vacuum pairings at this order identify the external current with the constituent currents; the trace of that entire generalized-free source is already accounted for by (1).

This also answers a point-splitting question about the thermal coefficient functional. At leading order its traced double-current part is the homogeneous expectation of the bilocal (1), with the vacuum contraction removed. The twist-four light-ray projection of that source is zero modulo translations. One therefore need not prove a separate spin-moment norm for its connected twist-four means in this traced channel. The twist-six-and-higher point-split functional remains nontrivial and is not bounded by this selection argument.

## Protected constituent and thermal mean

The standard protected single-particle spectrum gives only the stress tensor among the twist-two constituents with a nonzero homogeneous, R-singlet one-point function. The other stress-multiplet components are R-nonsinglets, fermionic, or odd-spin; their selected thermal means vanish. Translation derivatives of every homogeneous mean vanish as well.

For clarity, the protected singlet census includes the following entries:

| Multiplet | Singlet component | Dimension | Twist | Homogeneous thermal possibility |
| --- | --- | --- | --- | --- |
| Half-BPS \(p=2\) | Stress tensor | 4 | 2 | Nonzero |
| Half-BPS \(p=2\) | Marginal complex scalar | 4 | 4 | Allowed by thermal symmetry |
| Half-BPS \(p=3\) | Antisymmetric tensor | 6 | 5 | Zero by spatial isotropy |
| Half-BPS \(p=4\) | Real scalar | 8 | 8 | Allowed by thermal symmetry |

The protected single-particle classification is given in [Ferrara–Lledó–Zaffaroni, equations (7)–(10)](https://arxiv.org/html/hep-th/9805082). In particular, the \(p=3\) multiplet does contain a singlet; it is not an additional low-twist isotropic scalar.

The marginal scalar does not create a further separated \(JJ\) block. The exact stress-multiplet three-point function in [Korchemsky–Sokatchev, equations (5)–(7)](https://arxiv.org/html/1504.07904) is a product of superpropagators with balanced total \(\theta,\bar\theta\) degree. Current extraction is balanced, while the chiral marginal scalar is the \(\theta^4\) component and its conjugate is the \(\bar\theta^4\) component. Hence

\[
\langle JJ\mathcal L\rangle_{
\rm separated}
=\langle JJ\overline{\mathcal L}\rangle_{
\rm separated}=0.
\tag{4}
\]

Bosonic derivative subtractions in the current component do not change that degree selection. This is a vacuum Wilson-coefficient statement, not a claim that the marginal operator's thermal mean vanishes or that contact terms are absent.

For a product of \(m\) stress tensors, the maximal symmetric traceless spin is \(2m\). Its dimension without derivatives is \(4m\), so its twist is at least \(2m\). A twist-four factorized mean therefore requires \(m=2\), spin four, and no derivatives:

\[
\boxed{[TT]_{\rm STF}:\quad \Delta=8,\quad J=4,\quad\tau=4.}
\tag{5}
\]

Adding aligned derivatives can preserve twist four and produce arbitrarily large spin, but its leading factorized expectation is a sum of products of derivatives of \(\langle T\rangle\), all zero. Two constituents with vanishing one-point functions can still have connected double-trace means of order one; those are not the factorized \(N^2\) enhancement considered in (5).

Thus, within each fixed leading twist-four Fock block, the \(O(N^2)\) thermal functional has support only in the \(J=4\) double-stress direction. This uses local thermal factorization and a common renormalized conformal-primary basis. It is additional local large-\(N\) structure, not a consequence of the stipulated integrated strip limit alone.

## Fixed-block mixing and the absence of a leading logarithm

In a fixed twist-four mixing block, write \(r=\sqrt{z\bar z}\) and the large-\(N\) expansions as

\[
\mathsf D_N=(J+4)\mathbf1+N^{-2}\Gamma_J+O(N^{-4}),
\]

\[
f_N^{\rm tr}=N^{-2}f_{2,J}+O(N^{-4}),
\qquad
B_N=N^2b_{-2,J}+b_{0,J}+O(N^{-2}).
\tag{6}
\]

The missing \(f_0\) term is precisely (3). Pairing the exact dimension factor before taking the limit gives

\[
\begin{aligned}
B_N r^{\mathsf D_N-6}f_N^{\rm tr}
={}&r^{J-2}\bigl[b_{-2,J}f_{2,J}+O(N^{-2})\bigr]\\
&+N^{-2}r^{J-2}\log r\,
b_{-2,J}\Gamma_Jf_{2,J}+\cdots.
\end{aligned}
\tag{7}
\]

The leading planar contribution has no logarithm. The order-one logarithm that can arise when a nonzero \(f_0\) pairs with \(N^2b_{-2}\) and an \(N^{-2}\) anomalous dimension is absent here. By the previous section, the constant term in (7) is zero for every fixed \(J\neq4\).

Therefore the surviving twist-four planar contribution in this protected double-trace sector is a finite spin-four monomial, with a coefficient that can depend on coupling. It is not an uncontrolled infinite-spin family. Other mixing blocks at higher twist can have nonzero leading trace sources and thermally enhanced logarithms; (7) does not remove them.

Two qualifications are essential. Equation (6) assumes an ordinary local genus expansion in the isolated block, with no collision with an unprotected single-trace state of the same low twist. More importantly, \(f_{N,J}^{\rm tr}=O(N^{-2})\) at each fixed \(J\) does not justify an infinite spin sum before the limit. A sector with \(J\) growing with \(N\), or failure of the local thermal genus expansion, is not controlled by (7).

## Exact borderline transform

The twist-four block must not be discarded merely because the sine in the causal weight vanishes. In the exact distributional weight

\[
W_{J+\tau,J}
=2\sin\pi\left(\frac{J+\tau}{2}-3\right)
\pi2^{J+\tau-3}(J+1)
\frac{\Gamma(J+\tau/2-1)\Gamma(\tau/2-2)}
{\Gamma(J+\tau-2)},
\]

the sine zero cancels the endpoint pole of \(\Gamma(\tau/2-2)\). For even \(J\geq0\),

\[
\boxed{
W_{J+4,J}=-(-1)^{J/2}\pi^2 2^{J+2}.}
\tag{8}
\]

This is the lightcone-supported continuation of the block. For example, the scalar \(1/x^2\) block at \(J=0\) has a lightcone delta-function commutator whose spatial integral is \(-4\pi^2u\), agreeing with (8). The finite spin-four remainder in (7), with traced coefficient \(T_{8,4}\), gives

\[
\boxed{R_{\tau=4}(u)=-\frac{64\pi^2}{3}T_{8,4}u^5.}
\tag{9}
\]

It is entire in \(u\), regardless of the finite coupling-dependent amplitude. Its value cannot be extracted uniquely from the classical \(u^5\) coefficient without also excluding dimension-eight logarithmic blocks of other spins; the zero-momentum coefficient is generally an aggregate.

For use when the stronger fixed-block reduction is unavailable, there is also a complete-family formula. Suppose the exact combined twist-four trace coefficients at even spins \(J=J_*+2k\) satisfy

\[
T_{J+4,J}=\langle\nu,x^k\rangle,
\qquad \nu\in(C^r([0,1]))^*.
\tag{10}
\]

Then (8) sums to

\[
\boxed{
R_4(u)=-\frac{4\pi^2}{3}
(-1)^{J_*/2}2^{J_*}u^{J_*+1}
\left\langle\nu,\frac1{1+4u^2x}\right\rangle.}
\tag{11}
\]

The denominator has no zero for \(\operatorname{Re}u>0\), \(x\in[0,1]\). Its finitely many derivatives have compact bounds there, so (11) is holomorphic throughout that half-plane and agrees with the original spin germ for \(|u|<1/2\). It treats the borderline sector directly rather than falsely assigning it an ordinary integrable beta kernel.

One logarithmic dimension derivative is explicit too:

\[
\left.\partial_\tau
\bigl[W_{J+\tau,J}u^{J+\tau-3}\bigr]\right|_{\tau=4}
=W_{J+4,J}u^{J+1}
\left[\log(2u)-\frac12H_J-\frac1{J+1}\right].
\tag{12}
\]

For the moment sequence appropriate to its logarithmic coefficient, define

\[
S(u)=(-1)^{J_*/2}(2u)^{J_*}
\left\langle\nu,\frac1{1+4u^2x}\right\rangle.
\]

The summed derivative contribution is

\[
\begin{aligned}
R_{4,\log}(u)=-\frac{4\pi^2u}{3}
\Bigg[&\log(2u)S(u)
-\frac12\int_0^1\frac{S(u)-S(yu)}{1-y}\,dy\\
&-\int_0^1S(yu)\,dy\Bigg].
\end{aligned}
\tag{13}
\]

The divided difference is regular at \(y=1\), and the rational kernel is regular at \(y=0\). Hence (13) has the same right-half-plane domain. This formula is useful for a genuine logarithmic sector; (7) explains why the specified leading twist-four trace block does not itself generate one under the stated genus assumptions. A 70-digit check of the new limit and derivative at \(J=0,2,4,10\) agreed with (8) and (12), with relative limit errors below \(3\times10^{-41}\) and derivative errors in units of \(|W|\) below \(4\times10^{-31}\).

## Conditional reduction to a strict twist gap

The preceding exact selection can be assembled into a useful conditional statement. Suppose, on the sufficiently large finite-coupling tail:

* The local planar trace has an OPE with a controlled local genus expansion and an allowed interchange of the thermodynamic, planar, and operator sums required above.
* The protected one-particle and multi-particle sectors have the standard \(\mathcal N=4\) organization used in the census, with local thermal factorization.
* Every remaining unprotected R-singlet single-trace conformal primary contributing to this trace has a shared twist lower bound \(\tau\geq4+\delta_{\rm st}\), with \(\delta_{\rm st}>0\).

After subtracting the identity, protected stress, and finite spin-four term (9), the termwise planar spectrum then has

\[
\boxed{\tau_{\rm remainder}\geq
\min(6,4+\delta_{\rm st})
=4+\min(2,\delta_{\rm st}).}
\tag{14}
\]

The generalized-free traced double-current source starts at twist six by (2). Three or more factorized stress insertions have twist at least six. Products involving a marginal singlet also start at six, and R-nonsinglet constituents have no factorized thermal mean. The other protected singlet entries above do not create a lower-twist isotropic contribution. Long descendants cannot lower the twist of their superprimary because each supercharge raises spin by at most its increase in dimension.

Equation (14) is a spectral reduction, not yet an analytic continuation theorem. A shared twist gap supplies a favorable endpoint power for each term but no bound on its coefficient, on logarithmic mixing order, or on the complete transported sum. The continued branch and the second endpoint still require a common integrable majorant. Neither Hagedorn counting nor pointwise bounds on spin coefficients are used to infer such a norm here.

## What the string and QSC data do not prove

The fixed-spin string scale \(\Delta_{\rm string}\sim\lambda^{1/4}\) does not imply the third hypothesis of (14). Twist subtracts spin, so an estimate uniform over every relevant spin is needed. At each fixed finite coupling the large-spin single-trace cusp asymptotic has growing logarithmic twist, but combining that limit with a fixed-spin strong-coupling limit leaves an uncontrolled joint region of spin and coupling.

The classical folded-string trajectory has monotone \(E-S\), and its exact large-spin complex continuation was already bounded in [classical spin Hardy bound](classical-spin-hardy-bound.md). That is useful evidence about one classical trajectory; it is not an all-state, exact finite-coupling QSC lower bound. Nachtmann-type monotonicity for the lowest twist in a full positive OPE cannot simply be imposed on an isolated single-trace sector after subtracting double traces: that subtraction does not retain the positivity used by the theorem.

The full spectrum certainly has no gap above four before the trace selection. The stress-multiplet OPE contains an infinite double-trace tower with dimensions approaching \(J+4\) at planar order. [Alday–Bissi–Łukowski, Section 2](https://arxiv.org/html/1410.4717) organize these towers and their \(1/N^2\) anomalous dimensions in the strong-coupling expansion. Such dimensions do not become large with the string mass. The new result is that the leading thermal source of this particular traced current projects away its generalized-free twist-four block; it is not a removal of those operators from the theory.

The remaining task is therefore more focused: establish the local planar interchange and a uniform unprotected single-trace twist bound, then control the complete remainder on its prescribed transported branch. The fixed-spin selection and finite twist-four subtraction are substantive reductions, but they do not decide the proposition. These derivations have not received a separately commissioned independent review.
