# Component annular hierarchy and neutral-current reduction

Date: 2026-10-27. Batch 50, starting from `798924b`. Repeated captures in the complete physical annular identity admit a finite component hierarchy. A capture merges two components; translating a remaining component by the nome translates every original gauge letter in that component. For a nonzero component charge, the exact Ward factor can be inverted and the complete current reduced to lower-dimensional captured currents. After at most \(N-1\) steps, the remaining tests are neutral on every component.

This is an exact joint resummation to scalar fused partition-current and jet periods. The number of unexpanded pole-location histories is at most \(N^{2(N-1)}\) for a prescribed component-selection rule. The neutral periods themselves are not determined by annular differences and remain the analytic norm problem. No residue form or inherited cycle is replaced by a fresh torus, and no individual captured term is set to zero.

The [entry](../ENTRY.md) was reread in full. The style-markdown skill is used. Inputs are the complete [annular-current identity](macdonald-q-annular-current-49.md), its [backward-edge exchange](macdonald-backward-edge-stokes-exchange-49.md), and the companion [capture-bath boundary calculus](macdonald-capture-bath-boundary-50.md). No numerical computation, old calculation, or subagent activation is used.

## Capture history and component coordinate

Retain the actual specialized physical form

\[
\mathcal I_N^U[F]
=\frac{c^N}{N!}\operatorname{CT}_{\rm phys}F(Z)W_N(Z),
\qquad
W_N(Z)=\prod_{i<j}w(Z_i/Z_j),
\tag{1}
\]

where \(w(qv)=w(v)=w(v^{-1})\), with the complete theta quotient and abelian scalar \(c\) of batch 49. All finite insertions, including the original filter, remain in \(F\).

A capture history \(\mathfrak h\) records the ordered pole choices, their signed incidences, complete residues at multiple poles, and the inherited remaining cycle. Its gauge constraints have a spanning forest on the original labels. If \(C\) is one connected component, choose a center \(x_C\) and write

\[
Z_i=\lambda_i x_C,\qquad i\in C.
\tag{2}
\]

The \(\lambda_i\) are nonzero fugacity monomials determined by the captured ratios, including their integer nome translations. A new capture between different centers merges two components. A closed relation inside a component is a parameter condition and stays in the meromorphic coefficient; it is not counted as removal of another gauge variable.

The history is not identified with its unlabelled forest. Distinct residue orders can have different inherited cycles or confluent terms. Let

\[
\Omega_{\mathfrak h}[F]
=\operatorname{Res}_{\mathfrak h}
\left[F(Z)W_N(Z)\prod_i\frac{dZ_i}{Z_i}\right]
\tag{3}
\]

denote its full residual form, and let \(\mathcal J_{\mathfrak h}[F]\) be its inherited period with the original normalization and incidences. At a higher-order pole, (3) includes the resulting derivatives of both insertion and bath. It is not assumed to be a simple product of scalar pair residues.

## Exact component covariance

Define the insertion translation

\[
T_CF(Z)=F(Z_1',\ldots,Z_N'),
\qquad
Z_i'=\begin{cases}qZ_i,&i\in C,\\Z_i,&i\notin C.\end{cases}
\tag{4}
\]

Multiplying the center \(x_C\) by \(q\) preserves every internal ratio in (2). It multiplies every cross-component ratio by \(q\) or \(q^{-1}\), so the full original weight is unchanged. If \(S_C\) is this center translation on the remaining variables, then

\[
\boxed{
S_C^*\Omega_{\mathfrak h}[F]
=\Omega_{\mathfrak h}[T_CF].
}
\tag{5}
\]

This also holds for confluent flags. In logarithmic coordinates, take the normal capture variables to be ratios \(Z_i/(a_eZ_j)\). They are unchanged by the simultaneous translation of a component. The center pullback therefore commutes with the complete normal residue operation and its derivatives. No extra power of \(q\) is introduced by a derivative if its full logarithmic residue Jacobian is retained.

Equation (5) is a covariance of the actual residual form. It does not assert that the inherited cycle equals a newly chosen center torus.

## Complete annular step

Apply the same Cauchy–Stokes operation as in batch 49 to a center \(x_C\), retaining its full fundamental annulus and the induced cycles. The exact identity is

\[
\boxed{
\mathcal J_{\mathfrak h}[(1-T_C)F]
=\sum_{\beta\in\mathscr P(\mathfrak h,C)}
\mathcal J_{\mathfrak h\star\beta}[F].
}
\tag{6}
\]

Here \(\mathscr P(\mathfrak h,C)\) is the complete signed collection of pole captures in that annulus. Each resulting history retains the inherited cycle, all remaining bath factors, and any residue derivatives. A coincident pole is captured as its complete higher-order residue; its constituent factors are not assigned separate values before the sum.

The identity is first formed on the generic inherited contours of the preceding annular calculation, with all pole families and boundary pieces included. Cauchy–Stokes then identifies its meromorphic continuation. If a relative-chain representative has additional boundary pieces, their translated tube terms are part of the same complete sum in (6). The formula is not an assertion that an isolated relative chain has no boundary. The closed physical current and its complete induced annular sum are what are continued.

No gauge pole can involve only one remaining component: its internal ratios are the fixed monomials \(\lambda_i/\lambda_j\). Thus every capture in (6) joins \(C\) to another component and decreases the number of centers by one. All parameter singularities, including source-cycle closures, remain in the residual coefficients and are retained.

This gives a finite hierarchy of actual inherited currents with capture depth at most \(N-1\). It does not commute distinct capture histories or discard their signs.

## Pole-location bookkeeping

For \(i\in C\), \(j\in D\ne C\), a possible center pole is inherited from the original pair \(w(Z_i/Z_j)\). Modulo \(q^{\mathbb Z}\), its locations satisfy

\[
\frac{x_C}{x_D}
\in\frac{\lambda_j}{\lambda_i}
\left\{t,pt,t^{-1},(pt)^{-1}\right\}q^{\mathbb Z}.
\tag{7}
\]

Each orbit has one representative in a generic fundamental annulus. Differentiating a residual bath can raise a pole order, but does not create a new zero locus of its theta denominators. Consequently, for a chosen component,

\[
\boxed{
\#\mathscr P(\mathfrak h,C)
\le4|C|(N-|C|)\le N^2,
}
\tag{8}
\]

where coincident locations are kept as complete residues, rather than expanded into factorially many derivative terms. Internal scalar parameter factors do not add center poles.

For any prescribed rule selecting the next component, the number of unexpanded pole-location histories of length at most \(N-1\) is bounded by a geometric sum with maximal term

\[
\boxed{N^{2(N-1)}=\exp(O(N\log N)).}
\tag{9}
\]

Summing all choices of next component adds at most another factor \(N\) per level and leaves the same \(\exp(O(N\log N))\) order. This is bookkeeping, not a bound on residue coefficients, internal parameter poles, normal derivatives, or the inherited-period norm.

## Exact reduction to neutral components

Take a gauge monomial

\[
Z^k=\prod_iZ_i^{k_i},\qquad \sum_i k_i=0,
\]

and define its charge on a component by

\[
K_C=\sum_{i\in C}k_i.
\tag{10}
\]

Since \(T_CZ^k=q^{K_C}Z^k\), (6) gives

\[
(1-q^{K_C})\mathcal J_{\mathfrak h}[Z^k]
=\sum_{\beta\in\mathscr P(\mathfrak h,C)}
\mathcal J_{\mathfrak h\star\beta}[Z^k].
\tag{11}
\]

If \(K_C\ne0\), its coefficient is nonzero for \(0<|q|<1\), and therefore

\[
\boxed{
\mathcal J_{\mathfrak h}[Z^k]
=\frac1{1-q^{K_C}}
\sum_{\beta\in\mathscr P(\mathfrak h,C)}
\mathcal J_{\mathfrak h\star\beta}[Z^k].
}
\tag{12}
\]

At the next stage choose a component with nonzero charge if one exists. Every use of (12) merges components, so this process terminates after at most \(N-1\) steps. Its exact result is a finite signed sum of the form

\[
\boxed{
\mathcal J_{\varnothing}[Z^k]
=\sum_{\mathfrak h\in\mathscr T_k}
\left[\prod_{\nu\in\mathfrak h}
\frac1{1-q^{K_{C_\nu}}}\right]
\mathcal J_{\mathfrak h}[Z^k],
\qquad
K_C=0\text{ for every terminal component }C.
}
\tag{13}
\]

All summed intermediate captures are complete Stokes currents. Their signed incidences are retained in \(\mathcal J_{\mathfrak h}\). The nonzero-charge choice is a deterministic rule for each monomial, so the history bound (9) applies. The empty history is terminal for a gauge-constant insertion.

At a terminal forest, substitution (2) gives

\[
\boxed{
Z^k\big|_{\mathfrak h}
=\prod_i\lambda_i^{k_i},
}
\tag{14}
\]

with no dependence on any remaining center. Confluent derivatives preserve each component charge; their action on this monomial contributes only parameter coefficients multiplying the corresponding bath derivatives. Thus the terminal objects in (13) are scalar fused partition-current and jet periods indexed by capture geometry. They are not periods with an arbitrary remaining gauge carrier.

By linearity, (13) applies to every finite Laurent insertion, including the original quadratic-degree filter and all marks. The original coefficients and their signed sum are retained. Expanding into charge sectors is an exact reorganization; it does not authorize taking separate absolute values before the filter and current cancellations are assembled.

## Neutral-sector obstruction

When \(K_C=0\), equation (11) reads

\[
0=\sum_{\beta\in\mathscr P(\mathfrak h,C)}
\mathcal J_{\mathfrak h\star\beta}[Z^k].
\tag{15}
\]

It gives a balance of further captured currents, not a value or bound for \(\mathcal J_{\mathfrak h}[Z^k]\). There is no inverse Ward factor in this sector.

This obstruction occurs before all variables need be captured. For \(F=Z_1/Z_2\), the first capture joining labels \(1\) and \(2\) makes that component neutral; every other singleton is already neutral. The remaining carrier is a parameter monomial, but the full fused bath still has \(N-1\) centers and its inherited period remains to be controlled.

The zero-charge ambiguity is intrinsic to annular residue data. In one variable, adding a constant to a meromorphic elliptic density changes its zero Fourier period and changes no pole residue. For every finite Laurent test, the integral of its \(q\)-difference against that added constant is zero. Thus all annular Ward identities remain valid while the neutral period changes. This does not claim that the physical weight is arbitrary; it shows that its neutral period requires input beyond those identities.

An actual small-rank illustration is the terminal pair residue: the four coefficients satisfy
\(\kappa_t+\kappa_{pt}+\kappa_{q/t}+\kappa_{q/(pt)}=0\),
while the individual \(\kappa_t\) and \(\kappa_{pt}\) are generically nonzero. Replacing the zero on the left of (15) by a conclusion that each terminal period vanishes would be incorrect.

## Finite carrier cost with the full band retained

For a nonzero integer charge, rewrite the scalar inverse as

\[
\frac1{1-q^K}
=\begin{cases}
\displaystyle\sum_{n\ge0}q^{nK},&K>0,\\[4pt]
\displaystyle-\frac{q^{|K|}}{1-q^{|K|}},&K<0.
\end{cases}
\tag{16}
\]

There is no negative nome series in (16). However, the finite carrier or neutral coefficient multiplying it may already begin at degree \(-B\). To retain an output window through degree \(D\), one must retain inverse coefficients through \(D+B\). Let \(D_{\rm eff}\) cover all such translations throughout the chosen history. Then a single inverse has truncated unweighted coefficient norm at most \(D_{\rm eff}+1\), and a product of at most \(N-1\) inverses is bounded by

\[
\boxed{(D_{\rm eff}+1)^{N-1}.}
\tag{17}
\]

No earlier truncation to the original unshifted band is made. When \(D_{\rm eff}\) is polynomial in \(N\), this carrier cost and the history count (9) are both \(\exp(O(N\log N))\).

For the physical chart \(q=-sz\), \(s=(1-h)^{1/2}\), on \(\rho_h=c_0/N^2\), put \(\Sigma=(1-\rho_h)^{-1/2}\). The inverse series with total retained nome degree at most \(D_{\rm eff}\) has normal factor at most \(\Sigma^{D_{\rm eff}}\). This is a bound on the total degree of the product, not an independently repeated \(\Sigma^{D_{\rm eff}}\) for every inverse. If \(D_{\rm eff}=O(N^3)\), it is \(\exp(O(N))\). All additional monomial translations must still be included in the companion carrier ledger.

These estimates do not bound the neutral fused-current or jet norm in (13), nor make an uncontrolled expansion of the original filter small. They transfer a controlled finite-carrier estimate through the exact scalar inversions. A wall-first substitution has different bandwidth and normal weights and is not assigned this cost without its own accounting.

## Full source and remaining norm problem

Every identity above holds for the complete meromorphic physical current before taking a source residue or normal projection. Those operations may then be applied to the complete identities. The scalar inverses and all terminal coefficients retain their full source dependence; they are not evaluated at one source pole term by term when higher normal or source jets can mix.

Complete special-unitary division multiplies the hierarchy by the physical abelian inverse once. It does not remove the neutral sector or change which labels are shifted together.

The companion boundary calculus gives the exact intercomponent bath for each capture geometry and a special simplification for balanced profiles on the wall. Combined with (13), it identifies a sharper remaining target: a joint bound for the resulting neutral fused partition-current and confluent-jet periods, with their actual inherited cycles and parameter singularities. The finite depth, pole-location count, and scalar inverse cost do not supply that bound by themselves. No individual terminal current is promoted to zero or assigned unit norm.
