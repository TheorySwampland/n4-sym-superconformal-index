# Actual inherited recursion through nested separators

Date: 2026-10-27. Batch 57, starting from 35a9ac0. The physical root period of finitely many original even chains has an exact finite recursion into nested separator periods and complete contacts. Processed roots remain at their assigned inner radii; later deformations cannot recapture them. Every contact merges the active component into an unprocessed component, and no nonzero nome translate is crossed. The original generic radius ordering retains all zero-slope side prescriptions.

The recursion supplies the actual cycle and incidence input for the companion [growing inherited-chain band](macdonald-growing-inherited-chain-band-57.md). Its construction is made first in a defining chamber and then continued as a complete meromorphic identity. No remaining root is reset to a fresh unit circle.

The [entry](../ENTRY.md) and the current report's batch-56 section were read. The style-markdown skill is used. No numerical calculation, additional worker, unchanged review, or old rerun was used.

## Original chain period

Let the \(c\) original forward chains have even lengths \(k_1,\ldots,k_c\), with total \(N\), and original anchors \(x_1,\ldots,x_c\). Keep

\[
\tau=pt=-s,\qquad q=-sz,\qquad s=(1-h)^{1/2}.
\]

After their actual internal flags, the remaining form is the complete cross bath

\[
\Omega[F]
=F(x)\prod_{i<j}B_{k_i,k_j}(x_i/x_j)
\prod_{i=1}^{c}\frac{dx_i}{2\pi i x_i},
\tag{1}
\]

with its scalar internal factor \(\prod_iG_{k_i}\), original normalization, and incidence retained separately. \(F\) may be the exact finite original-label insertion after its Ward-history operator. Its scalar coefficients depend on the full physical fugacities; it has no additional gauge pole.

Each completed two-chain bath has at most \(2+2\min(k_i,k_j)\) denominator theta occurrences. Write

\[
\boxed{
P=\sum_{i<j}\bigl(2+2\min(k_i,k_j)\bigr)
\le(c-1)(N+c).
}
\tag{2}
\]

The numerator and every denominator are retained. \(P\) counts original theta occurrences, not separate derivative terms or nome translates.

Choose generic original anchor radii

\[
r_i^0=e^{\epsilon_i},
\qquad
r_{\min}^0=\min_i r_i^0,\quad
r_{\max}^0=\max_i r_i^0,
\tag{3}
\]

near one in a strict defining chamber. The original pure-chain form has no pole near that root torus, so these radii give its actual inherited period. Fix both their generic ordering and the processing order \(1<\cdots<c\) once. They need not be replaced or averaged later.

For the quantitative coefficient family, use the companion's explicit \(\epsilon_i=\beta\vartheta_i/(1000M)\). These radii depend on the selected coefficient scale \(M\), and remain fixed throughout its particular continuation.

## State and pole-location invariant

A recursion state consists of a complete ordered capture history \(\mathfrak h\), a set \(S\) of surviving processed roots, and a set \(U\) of surviving unprocessed roots. Every original center belongs to one forest component rooted at a surviving original label. The state's residual form is the complete iterated residue of (1), including every confluent derivative.

The current is integrated over the product contour

\[
|x_j|=R_j\quad(j\in S),
\qquad
|x_j|=r_j^0\quad(j\in U).
\tag{4}
\]

An unprocessed root retains its original radius even if earlier captures have merged other components into it.

At a generic state, every finite nonzero gauge pole in an active root \(x_i\) has the form

\[
\boxed{x_i=a\,x_jq^n,\qquad j\ne i,\quad n\in\mathbb Z,}
\tag{5}
\]

where \(a\) is a monomial in \(p,\tau\) obtained by restricting an original denominator theta factor along the current forest. There are at most \(P\) distinct zero-nome locations, after identical locations are grouped as a complete pole.

This remains true after a multiple residue. Locally, factor all coincident divisors at the selected pole before taking the Laurent coefficient. The result can raise denominator orders, but every remaining denominator zero locus is a restriction of an original factor to the extended forest. Gauge derivatives create no new theta zero locus. Poles at zero or infinity from a finite Laurent carrier lie outside the finite annuli used below. Parameter-only divisors remain in the meromorphic coefficient.

Choose a uniform envelope \(\Lambda>1\) such that

\[
\boxed{\Lambda^{-1}\le |a|\le\Lambda}
\tag{6}
\]

for every zero-nome monomial location arising from any partial forest. Such an envelope is finite. The forest height and slope bounds give a quantitative choice; the companion note constructs it uniformly on the parameter chamber. It must cover all extended forests, not merely the poles present at the initial root torus.

Take the initial radii generic enough that no candidate pole is on a surviving initial contour, and no distinct crossing pole circles have the same modulus. There are only finitely many relevant monomial comparisons. Identically coincident locations are already grouped as one complete higher-order pole.

## Uniform separator inequalities

Assign the target radii in increasing processing order:

\[
0<R_1<R_2<\cdots<R_c.
\]

Require

\[
\boxed{
\Lambda R_i<R_{i+1}\quad(1\le i<c),
\qquad
\Lambda R_c<r_{\min}^0,
\qquad
|q|\Lambda r_{\max}^0<R_1.
}
\tag{7}
\]

These inequalities are simultaneous safeguards for every recursion state. They can first be met by choosing nested inner radii and then sufficiently small \(q\) in the defining chamber.

All surviving root radii, including those during a deformation, lie between \(R_1\) and \(r_{\max}^0\). Therefore a positive nome translate in (5) satisfies

\[
|a x_jq^n|
\le |q|\Lambda r_{\max}^0<R_1,\qquad n\ge1,
\tag{8}
\]

while a negative translate satisfies

\[
|a x_jq^n|
\ge \frac{R_1}{|q|\Lambda}>r_{\max}^0,
\qquad n\le-1.
\tag{9}
\]

The same last inequality in (7) proves both claims. No nonzero nome translate can enter any deformation annulus. This absence is maintained inductively: every selected constraint has nome exponent zero, so the next forest has no accumulated nome winding.

## Exact one-root step

At a state with \(U\ne\varnothing\), let \(i=\min U\). Deform its contour inward from \(r_i^0\) to \(R_i\), holding every other surviving contour fixed.

If \(j\in S\) is processed, then \(j<i\). Every zero-nome pole attached to it lies below the target:

\[
|a|R_j\le\Lambda R_j<R_i.
\tag{10}
\]

Thus no contact with a processed component is crossed. Conversely, for \(j\in U\setminus\{i\}\), every zero-nome location is above the target:

\[
|a|r_j^0\ge\Lambda^{-1}r_{\min}^0>R_c\ge R_i.
\tag{11}
\]

The crossed set is exactly

\[
\boxed{
\mathscr C(\mathfrak h,i)
=\{(j,a):j\in U\setminus\{i\},\ |a|r_j^0<r_i^0\},
}
\tag{12}
\]

restricted to the actual complete poles of the residual form. The lower annulus inequality is automatic by (11).

Applying the ordinary fiber residue theorem gives

\[
\boxed{
\mathcal J_{\mathfrak h,S,U}
=
\mathcal J_{\mathfrak h,S\cup\{i\},\,U\setminus\{i\}}
+
\sum_{(j,a)\in\mathscr C(\mathfrak h,i)}
\mathcal J_{\mathfrak h\star(i\to j,a),\,S,\,U\setminus\{i\}}.
}
\tag{13}
\]

The first term freezes \(i\) at \(R_i\). Each contact takes the complete residue at \(x_i=a x_j\), eliminates \(i\), and merges its component into the still-unprocessed component rooted at \(j>i\). The surviving root \(j\) keeps radius \(r_j^0\); all other surviving contours are unchanged.

Equation (13) is a product-contour identity in the defining chamber. The pole circles have parameter-independent moduli along each remaining torus, so the generic separation permits the fiber residue theorem before integration in the other roots. Complete higher-order residues are used as single terms. No bath derivative or carrier derivative is discarded.

Every unexpanded contact has geometric coefficient \(+1\), since all deformations are inward with positive logarithmic orientation. The complex sign of the residue itself, and the original internal-flag incidence, remain in the current. They are not replaced by positive numerical weights.

## Why a processed root stays processed

After the base branch freezes root \(i\), every later active root has label \(j>i\) and moves only as far inward as \(R_j\). All its zero-nome poles relative to the frozen root remain below that target, by the universal envelope and (7). Equivalently, a pole moving in the already processed variable stays outside its fixed circle. Nonzero nome translates remain outside the whole deformation band by (8)--(9).

The same argument survives every later merge because (6) covers the restricted original divisors of every extended forest. A processed component therefore cannot become a later capture target and does not require a subsequent contour reset or correction.

This is the invariant that prevents repeated separator deformations from reopening earlier contour crossings.

## Finite actual decomposition and incidence

Each application of (13) removes exactly one root from \(U\), either by freezing or by capturing it. The recursion stops after at most \(c\) steps. Each terminal state consists of a complete ordered zero-nome forest flag and the product of target circles \(R_j\) for its surviving roots.

There are at most \(P\) complete pole branches at any step, plus one base branch. Hence

\[
\boxed{
\#\{\text{terminal unexpanded histories}\}
\le(1+P)^c
\le\bigl(1+(c-1)(N+c)\bigr)^c.
}
\tag{14}
\]

The number of captures is at most \(c-1\), and every component is rooted at its largest surviving original label. Each capture can be witnessed by an original denominator occurrence connecting two current components, so the underlying constraints admit an original-edge spanning forest. Every additional dependent pole and zero remains in the complete residue form.

Writing \(\mathcal T\) for these terminal histories, the resulting exact identity is

\[
\boxed{
\mathcal J_{\rm physical}[F]
=\sum_{\mathfrak t\in\mathcal T}
\mathcal J_{\mathfrak t,\mathrm{nested}}[F].
}
\tag{15}
\]

The sum is over unexpanded histories. If identical terminal data are later grouped, their incidence multiplicity is bounded by (14). No factorial expansion of confluent derivatives is introduced.

## Zero-slope side labels

If a pole in (12) has \(a=1\), its inclusion is exactly

\[
\boxed{\mathbf1_{r_i^0>r_j^0}.}
\tag{16}
\]

Thus the original generic radius ordering determines the side of every induced fixed divisor. It persists even when that divisor was absent before earlier captures. A monomial redefinition of an anchor is retained in the comparison (12), rather than erased by re-centering its contour.

This directly incorporates the genuine fixed pole in the [batch-56 colored-forest example](macdonald-colored-forest-inherited-cycle-56.md). Its two inherited sides produce different selected flag pieces; the complete expansion (15) includes the corresponding additional residue on the appropriate side. No new unit-circle prescription or half-residue convention is used.

Changing the initial generic ordering can change \(\mathscr C\) and individual terminal terms. It does not change the original physical period, because both expansions are exact deformations of that period. The recursion fixes one ordering throughout and keeps its full signed contact sum.

## Continuation and complete tube realization

The crossed set (12) is selected in the defining chamber and retained under meromorphic continuation. It is not recomputed from the fixed initial radii after the physical parameters move. Every terminal current has only the nested target circles, whose separation from all restricted divisors follows from (7).

The companion note constructs a connected logarithmic-modulus chamber joining the defining region to the common coefficient contours while maintaining these separator inequalities. The resulting terminal periods and complete residues therefore continue (15) as the inherited physical germ. Source dependence and every normal coefficient remain inside this finite identity.

A terminal iterated fiber residue still needs its complete cycle matched to the quantitative logarithmic tube. The companion supplies that matching: earlier capture loops are chosen smaller than later ones. Each actual fiber coordinate is its forest-edge coordinate plus a signed path sum of earlier coordinates. The centered fiber circles can then be homotoped to the corresponding nested edge circles without crossing a dependent divisor. All original theta factors remain in those cycles, including multiple poles and exact dependencies.

The path coefficients are \(0,\pm1\). A new witness edge joins two disjoint current components; the correction consists of the two earlier paths from its endpoint labels to their respective roots. No earlier edge occurs twice. A dependent original divisor likewise uses the unique path in the completed forest. Thus the loop-separation ratio can be fixed independently of the component count; there is no hidden multiplicity factor in this coordinate change.

Combining this actual decomposition, the count (14), and that tube realization removes the physical-cycle, incidence, and nome-winding gap for the stated growing even-chain band. The quantitative coefficient and jet estimate is established in the companion theorem. It is a theorem for this chain component band, not a decomposition of every neutral geometry of the full physical index.

## Original insertion and quotient

The construction is linear in the original finite Laurent insertion. Carrier-only Ward operators add no gauge pole and preserve its finite support, so the same geometric recursion applies to the exact history-transformed filter without a monomialwise norm or threshold change. Pole multiplicities and confluent derivatives act on the whole insertion inside each complete residue.

Scalar fugacity factors commute with the contour identity. Thus \(\prod_iG_{k_i}\), the original Weyl normalization and incidence, and the complete special-unitary abelian inverse are restored once to the entire expression. Normal or source extraction is performed afterward. No Ward coefficient is evaluated at a separate source pole, and no negative source translation is dropped.
