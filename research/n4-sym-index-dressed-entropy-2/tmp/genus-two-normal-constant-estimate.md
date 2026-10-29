# Weighted estimate for the genus-two normal constant

Date: 2026-10-28. Sixteenth analytic batch, starting from commit 5427491. Status: a new conditional estimate for the actual complete normal constant using weighted character chains, awaiting independent review. The exploration entry, sixteenth coordination, and report completion requirement were read in full. The new path was checked absent before writing. No parameter scan or unchanged proof or certificate was rerun.

The uniform outside-pair gap is not necessary for the near-node normalization estimate. Exact character covariance gives a more informative perturbation pattern: the first-order terms only couple neighboring powers of the retained character, diagonal changes start at the smoothing parameter, and more distant couplings have successively higher powers. A weighted matrix bound can therefore control the complete normal product even when an outside eigenvalue is much smaller than the square root of the smoothing parameter.

The new condition below is still a condition on the actual selected spectrum. It does not cover resonant character chains automatically. A separate local model shows why the already controlled standard product and nonzero self-cubic do not, by themselves, bound that remaining cross-normal constant. No complete packet or pressure statement is inferred outside the stated condition.

## Physical input and target

Keep the current selected regulator and the original normalizations of [the quantitative anchor](genus-two-anchor-estimate.md). In particular,

\[
\lambda_\gamma=2\pi i\omega\Lambda_\gamma,\qquad
P=C\{Y+\log(NT+e)\},\qquad
T=144Q,\qquad Y\le576Q\log(N+e).
\tag{1}
\]

The constant \(C\) is enlarged below only to absorb fixed analytic and coordinate constants. It changes no physical parameter. The selected standard product and individual eigenvalue estimates are closed inputs.

Fix a retained character \(\chi\) of order \(d>2\), with nonzero cyclic smoothing parameter \(\mu\), and put

\[
r=\sqrt{|\mu|},\qquad
\mathcal I=\widehat H\setminus\{1,\chi,\chi^{-1}\},
\qquad
w_\gamma=|\lambda_\gamma|.
\tag{2}
\]

Use the exact all-root node surface \(S(a,b)\) from the anchor record. The physical curve is \(ab=\mu\), and the logarithmic Bethe map satisfies

\[
G(S(a,b))=(ab-\mu)R(a,b),\qquad
R(0)=0,\qquad
DR(0)=\Gamma_{\rm eff}DS(0).
\tag{3}
\]

The scalar estimate gives

\[
e^{-P}\le|\Gamma_{\rm eff}|=|\lambda_\chi/\mu|\le e^P.
\tag{4}
\]

All original roots, the centered SU coordinates, and every outside mode remain. The constant sought is the physical \(C_Z/C_F\) in the original orthonormal root frame and canonical base differential \(db=da/(2\pi ia)\).

## Exact character pattern

Use the fixed Fourier frame of \(H\). Let \(D(a,b)\) be the outside-pair block of the full physical Hessian pulled back through the node surface and the fixed outside-mode coordinates. At the origin,

\[
D(0,0)=D_0=\operatorname{diag}_{\gamma\in\mathcal I}\lambda_\gamma
\tag{5}
\]

in the equivalent Fourier input/output convention. The symmetric original convention differs by the fixed inversion pairing and has the same determinant and singular-value estimates.

Translation by \(h\in H\) multiplies \(a\) by \(\chi(h)\) and \(b\) by \(\chi(h)^{-1}\), and conjugates the full Hessian by the root permutation. Consequently the coefficient of \(a^p b^q\) in its \((\gamma,\delta)\) entry can be nonzero only if

\[
\boxed{\delta/\gamma=\chi^{p-q}.}
\tag{6}
\]

The inverse convention for the two Fourier labels reverses both exponents and changes none of the bounds. Equation (6) is a statement about the actual full Jacobian, not a truncation to a toy interaction graph.

In particular,

* An entry between different \(\langle\chi\rangle\)-cosets vanishes identically.
* The first-order perturbation connects only \(\gamma\) to \(\gamma\chi\) or \(\gamma\chi^{-1}\).
* A diagonal perturbation starts at total degree two.
* The \(\chi^j\) entry starts at degree \(\ell(j)=\min(j,d-j)\).

The inherited node chart and its fixed-order analytic bounds can be expressed, after enlarging \(P\), as

\[
|a|,|b|\le R_0=e^{-P},
\qquad
\sup\|D(a,b)\|\le e^P.
\tag{7}
\]

Set \(q=r/R_0=e^P r\), and assume \(q\le1/4\). Cauchy estimates and (6) retain the complete Taylor series. The needed sums have exact geometric majorants:

\[
\sum_{\substack{p,q'\ge0\\p-q'\equiv j\!\!\pmod d}}
q^{p+q'}
=\frac{q^j+q^{d-j}}{(1-q^2)(1-q^d)}
\quad(1\le j<d),
\tag{8}
\]

while the diagonal sum with \((p,q')=(0,0)\) removed is

\[
\frac{q^2}{1-q^2}
+\frac{2q^d}{(1-q^2)(1-q^d)}.
\]

Thus there is an absolute \(C_0\) such that, at every balanced point \(|a|=|b|=r\),

\[
|D_{\gamma\gamma}-\lambda_\gamma|
\le C_0e^Pq^2,
\]
\[
\boxed{
|D_{\gamma,\gamma\chi^j}|
\le C_0e^Pq^{\ell(j)}
\quad(1\le j<d).}
\tag{9}
\]

There is no factor growing with \(d\) in (9). The two geometric tails in (8), including all winding around the character cycle, have been summed.

## Weighted criterion

Define the actual spectral quantity

\[
\boxed{
\mathfrak k_\chi
=C_0e^P
\max_{\gamma\in\mathcal I}
\left[
\frac{q^2}{w_\gamma}
+
\sum_{\substack{1\le j<d\\\gamma\chi^j\in\mathcal I}}
\frac{q^{\ell(j)}}
{\sqrt{w_\gamma w_{\gamma\chi^j}}}
\right].}
\tag{10}
\]

Increase the fixed \(C_0\), if needed, so it also bounds the diagonal majorant. Empty outside sets have \(\mathfrak k_\chi=0\).

The weighted hypothesis is

\[
\boxed{r\le e^{-10P},\qquad \mathfrak k_\chi\le1/4.}
\tag{11}
\]

Choose arbitrary square roots of the nonzero selected eigenvalues. In the Fourier convention,

\[
D=D_0^{1/2}(I+A)D_0^{1/2}.
\tag{12}
\]

The entrywise majorant for \(A\) in (9) is symmetric, because \(\ell(j)=\ell(d-j)\). Hence its row and column sums are both at most \(\mathfrak k_\chi\), and

\[
\|A\|_2\le\mathfrak k_\chi.
\]

It follows that

\[
\boxed{
|\det D|^{-1}\le
(1-\mathfrak k_\chi)^{-(N-3)}
\prod_{\gamma\in\mathcal I}w_\gamma^{-1},}
\tag{13}
\]
\[
\boxed{
\|D_0^{1/2}D^{-1}D_0^{1/2}\|_2
\le(1-\mathfrak k_\chi)^{-1}.}
\tag{14}
\]

All actual modes are present in this relative product. In particular, no estimate of the form \((\min w_\gamma)^{-(N-3)}\) is used.

The criterion tests adjacent eigenvalue products at leading order, rather than only the minimum eigenvalue. Its diagonal requirement is on the scale \(|\mu|\); its nearest-neighbor requirement is on products \(w_\gamma w_{\gamma\chi}\) on the same scale.

## Coupled soft coefficient

The hard-output vector in the exact quotient \(R\) vanishes identically outside the cyclic character subgroup: the complete node surface is \(K=\ker\chi\)-invariant. Within that subgroup, the components outside \(1,\chi,\chi^{-1}\) start at character degree at least two. The same Cauchy and covariance argument therefore gives

\[
|(r_h)_{\chi^j}|\le C_0e^Pq^{\ell(j)}
\qquad(\ell(j)\ge2),
\tag{15}
\]

and all other components vanish. This stronger statement keeps the actual Schur correction from paying for \(d\) unrelated small inverses.

The diagonal term of (10) implies \(w_\gamma\ge4C_0e^Pq^2\). Combining it with (14)–(15) and

\[
\sum_{\substack{1\le j<d\\\ell(j)\ge2}}q^{2\ell(j)}
\le \frac{2q^4}{1-q^2}
\]

gives

\[
\boxed{
|r_h^{\mathsf T}D^{-1}r_h|
\le Ce^Pq^2.}
\tag{16}
\]

The fixed Fourier inversion pairing does not change this bound. It pairs equal eigenvalue moduli \(w_\gamma=w_{\gamma^{-1}}\).

The exact soft Schur block is \(\varkappa p p^{\mathsf T}\), \(p=(b,a)\), as in the anchor record. Its leading coefficient is the nonzero \(\Gamma_{\rm eff}B_0\), and its remaining direct error is \(O(e^Pr)\). Equations (4), (11), and (16), with the fixed constant in \(P\) enlarged, imply

\[
\boxed{e^{-P}\le|\varkappa|\le e^P.}
\tag{17}
\]

Thus the actual full centered corank is one at this node anchor. In particular the identically-zero \(F\) alternative is excluded under (11), rather than assumed away.

## Complete normal-constant estimate

The actual adjugate normalization, tangent-square cancellation, source variation, and conversion from \(\lambda_\gamma\) to the original \(\Lambda_\gamma\) are those of the anchor theorem. Replacing its uniform-gap estimate for \(D\) by (13) leaves every other step unchanged. The resulting bound is

\[
\boxed{
\left|\frac{C_Z}{C_F}\right|
\le|\mathcal Z_H|\,
\exp\!\left[
CN+CP+CN^2e^Pr
\right]
\prod_{\gamma\in\mathcal I}|\Lambda_\gamma|^{-1}.}
\tag{18}
\]

The constants include the original SU frame, additive logarithmic normalization, and the canonical base differential. They do not hide a power \(d\) of a tiny smoothing inverse.

The selected pair is small, so the closed standard-product estimate gives

\[
\prod_{\gamma\in\mathcal I}|\Lambda_\gamma|^{-1}
=\frac{|\Lambda_\chi|^2}{|\mathscr D_H|}
\le|\mathscr D_H|^{-1}.
\]

Since \(NP=o(N^2)\) in the transition regime and \(e^Pr\to0\), (18) proves

\[
\boxed{
\left|C_Z/C_F\right|
\le|\mathcal Z_H|e^{o(N^2)}
\quad\text{under the actual weighted condition (11)}.}
\tag{19}
\]

This is an estimate for the full leading constant, including the primitive normal direction and all nontrivial kernel-character factors. On the ordinary constant-density stratum it controls that constant on the entire family. It is not yet the completed first normal jet or proper-packet estimate.

There is also an explicit all-block version in a fixed normalization. Normalize the primitive elliptic factor by \(f_B(b_{\rm anc})=1\) at the balanced anchor. Each nontrivial \(K\)-character block is a restriction of \(D\) to one complete \(\langle\chi\rangle\)-coset, so (13) applies to it separately. The original-\(u\) conversion contributes only \(O(N\log N)\) after summing all blocks. Therefore

\[
\boxed{
\sum_{\psi\in\widehat K\setminus\{1\}}
\log^+\frac1{|C_\psi|}
\le CNP+CN\log N+
\log^+\frac1{|\mathscr D_H|}
=o(N^2).}
\tag{19a}
\]

To obtain (19a), use the individual upper bound \(w_\gamma\le e^P\) and the complete selected product to bound the sum of positive inverse logarithms:
\(\sum_\gamma\log^+(1/w_\gamma)\le\log^+(1/\prod_\gamma w_\gamma)+\sum_\gamma\log^+w_\gamma\).
Every actual nontrivial block is nonzero under (11). The normalization of \(f_B\) is stated because the separate constants \(C_\psi\) depend on it; the complete ratio in (19) does not.

The weighted hypothesis is strictly less restrictive than a uniform gap on the scale \(r\). For example, in a spectral pattern with all outside values of order one except an isolated inverse pair of order \(e^{10P}r^2\), with no first-neighbor soft adjacency, every term of (10) is small for \(r\le e^{-10P}\). A uniform requirement \(w_\gamma\gtrsim e^{4P}r\) fails for that same pattern. This comparison is only between sufficient analytic conditions; it is not a numerical claim that a selected physical label realizes the example.

## Two regular boundary circles

With the margin \(\mathfrak k_\chi\le1/16\), the same estimate holds on the two circles

\[
|a|=e^{\pm c_*}r,\qquad b=\mu/a,
\tag{19b}
\]

for a sufficiently small fixed \(c_*>0\). The first and second character distances in (10) change by at most \(e^{2c_*}\). For larger distances, its diagonal lower bound \(w_\gamma\ge c e^Pq^2\) controls the entire remaining tail by
\(C\sum_{\ell\ge3}e^{c_*\ell}q^{\ell-2}\), which is uniformly small. Thus the perturbed weighted norm remains below \(1/4\), independently of \(d\).

On these circles both \(|a|\) and \(|b|\) are comparable to \(r\). The weighted estimate also gives
\[
\|D^{-1}r_h\|
\le Cw_{\min}^{-1/2}
\left(\sum_\gamma |(r_h)_\gamma|^2/w_\gamma\right)^{1/2}
\le C,
\]
using (16) and \(w_{\min}\ge ce^Pq^2\). The hard Schur coordinate changes consequently have bounded norm, apart from the already retained \(e^P\) frame factor. A holomorphic pivot using either \(a\) or \(b\) in the rank-one soft block avoids any division by the possibly zero bilinear square \(p^{\mathsf T}p\). It gives

\[
\boxed{
\|H_\perp^{-1}\|\le e^{CP}|\mu|^{-1}
\quad\text{on both circles (19b)}.}
\tag{19c}
\]

The exponent of the tiny smoothing parameter is fixed. The closed selected eigenvalue bound and \(|\mu|\asymp_{e^P}|\lambda_\chi|\) therefore make the inverse logarithm in (19c) subquadratic. These are quantitative boundary data for the completed-jet task. They do not themselves identify the exterior end group with a complete proper packet or remove its carry correction.

## Resonant-chain boundary

The weighted condition is not automatic from the complete standard determinant. A bounded self-cubic and a bounded standard product also do not control every new cross-normal constant.

The following all-rank analytic family isolates that logical issue. In four retained coordinates put \(I=ab\), \(J=cd\), and, with every remaining centered direction having a unit quadratic term, take

\[
V_N=\varepsilon_N(I+J)
+\frac12I^2+\frac12J^2
+(1-\delta_N)IJ
+\frac12\sum_\ell z_\ell^2.
\tag{20}
\]

Let \(\varepsilon_N=e^{-E_N}\), with \(E_N=\operatorname{polylog}N\), and \(\delta_N=e^{-N^2}\). Every Taylor coefficient and fixed-order derivative is uniformly bounded. The standard Hessian has two inverse-pair eigenvalues of modulus \(\varepsilon_N\) and unit remaining eigenvalues; its logarithmic inverse determinant is \(4E_N=o(N^2)\). Each self-cubic coefficient is one.

The exact \(\chi\)-branch \(I=-\varepsilon_N,\ c=d=0\) nevertheless has transverse \(\psi\)-pair coefficient

\[
\boxed{\varepsilon_N+(1-\delta_N)I
=\varepsilon_N\delta_N.}
\tag{21}
\]

Its inverse normal product has a quadratic cost. At \(\delta_N=0\), the two branches sit in the larger-excess set \(I+J=-\varepsilon_N\). Thus bounded local coefficients, a nonzero smoothing scalar, and the closed standard product do not alone rule out either tiny new normal constants or the identically-singular alternative.

This is not a model for the full physical Bethe map, a counterexample to the index conjecture, or a substitute for estimating its actual resonant chains. It identifies the missing kind of information: a quantitative bound on the cross-coupling combination, or a complete grouped trace estimate through its zero, is required. The actual character-chain terms in (10) expose precisely where that information enters. No physical positivity or spectral rigidity has been established that excludes the analogue of (21).

## Isospectral mechanism check and scope

The physical pair multiplier is a traveling-wave specialization of the discrete Toda locus in [Krichever–Wiegmann–Zabrodin, equations (3.43)–(3.44)](https://arxiv.org/pdf/hep-th/9704090): set the two root layers a half-step apart and the lattice spacing to twice the physical flavour. Their Baker–Akhiezer and Lax construction is relevant to the exact theta geometry. It does not identify the locus Hessian used here with that Lax matrix or provide its normal determinant lower bound. No such intertwining or determinant identity has been obtained in this task, so no bound is imported from the dynamical isospectral statement.

Likewise, the finite-jet/Cartan route still needs a nonzero quantitative jet of the actual cross-normal constant on the common phase interval. Bounds above its derivatives are insufficient: the constant in (21) can be arbitrarily small with those bounds unchanged. The earlier selected regulator controls the standard eigenvalues, not every new cross-normal resonance. No additional phase is silently selected.

The new positive result is (19) under the explicit weighted condition, which extends the uniform-gap anchor to additional soft spectral patterns and retains every normal mode. The resonant chains, larger excess, completed first normal jet, full contact/intersection packet, and its original proper-trace pressure remain open. They must be estimated jointly before this conditional constant bound becomes a full genus-two packet theorem.

The later [uniform joint hard estimate](genus-two-joint-hard-estimate.md) removes the earlier moderate-radius gap by retaining at most \(T\) characters at the stronger actual threshold \(\exp[-C\{Y+\log(NT+e)\}]\). Every previously constructed node then lies in a controlled joint hard graph. This does not imply the weighted condition (10)–(11) for its retained resonant chains, and does not divide their new normal constants. No infinite-rank realization of that weighted condition is asserted here.
