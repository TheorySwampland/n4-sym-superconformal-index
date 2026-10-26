# Component-band assessment after the two-chain result

Date: 2026-10-27. This is the targeted closing assessment for batch 54. The two-chain theorem is complete. The next issue is the contact completion for several even chains with their spectators retained. The original separated base torus has a favorable quantitative budget. That result does not supply a uniform component-number theorem for the physical period.

The [entry](../ENTRY.md) was read in full for this batch. The style-markdown skill is used. No numerical calculation, new worker, old rerun, or further family expansion was undertaken.

## Exact spectator identity

Let \(B_{k,l}(v)\) be the full bath of two forward chains from the [inherited-contact formula](macdonald-two-chain-inherited-contact-54.md). Retain a third chain of length \(m\), and set \(w=Y/Z\).

At the zero-color joining contact \(X/Y=\tau^l\), the two blocks concatenate. Their entire spectator interaction satisfies the exact identity

\[
\boxed{
B_{k,m}(\tau^l w)B_{l,m}(w)
=B_{k+l,m}(w).
}
\tag{1}
\]

This follows directly by adjoining the index intervals \(0,\ldots,l-1\) and \(l,\ldots,k+l-1\). It is valid with the full source and normal dependence.

At a colored contact \(X/Y=\tau^a/p\), the spectator interaction is instead

\[
\boxed{
B_{k,m}(\tau^a w/p)B_{l,m}(w).
}
\tag{2}
\]

It is the bath of a cluster containing two shifted chains. It cannot be replaced off the wall by (1) or by a scalar. At the wall both even chains remain balanced and (2) becomes \(p^{2(k+l)m}\), but its normal derivatives retain the shifted spectator factors. Further captures must act on that full product. If a spectator also meets the contact stratum, the complete higher residue includes it; it is not an independent point evaluation.

Thus the first colored capture already leaves the class of single pure chains. This is the exact obstruction to iterating the two-chain theorem by an unmodified rank-reduction rule.

## Proved base-torus budget

For \(c\) pure even chains with total length \(N\), the original cross bath contains at most

\[
4\sum_{i<j}\min(k_i,k_j)+4\binom c2=O(Nc)
\tag{3}
\]

theta occurrences after the pair telescoping. The length-weighted part of the paired logarithmic-displacement budget, including the internal chain quotients, is

\[
\boxed{
\sum_i k_i^2+2\sum_{i<j}k_i k_j=N^2.
}
\tag{4}
\]

The four endpoint factors per pair add at most \(O(Nc)\) to this coefficient. Since \(c\le N/2\), the full displacement remains \(O(N^2|\log s|)\).

For the separated base term, take center radii

\[
R_i=e^{-Li/M},\qquad
|p|=e^{-\beta/M},\qquad
|z|=e^{-\gamma_c/M},\qquad
|h|\le\frac{\eta}{NM},
\tag{5}
\]

with fixed \(L>2\beta\), sufficiently small \(\eta\), and \(\gamma_c\) a sufficiently large fixed multiple of \((c+1)L\). All original pair-wall divisors are separated on this torus. Applying the paired-theta logarithmic derivative estimate with (4) and its endpoint terms bounds the complete \(h^c\)-regularized unitary base integrand by
\(\exp(O(N\log M))\). The complete special-unitary quotient adds at most \(\exp(O(M))\).

The original letters on (5) have radial spread \(O(c/M)\). The assembled Ward-filter estimate therefore gives the base-term bound

\[
\boxed{
\exp\!\left(
O(N\log(NM))+O(M)+O(Bc/M)
\right),
\qquad B=K+r.
}
\tag{6}
\]

This uses the fully assembled finite insertion and its exact charge-dependent operator.
For coefficient recovery one may take
\(M=N+\sqrt{(c+1)(P+D+1)}\); the recovery cost then fits within \(\exp(O(M))\). At \(c=O(\log N)\), cubic source windows and quadratic insertion degree give a subquadratic budget for this base term. Finite normal extraction through \(O(N)\) orders adds the usual \(O(N\log(NM))\) logarithmic cost.

This is the original separated base period only. It is not an estimate of the physical period after its complete contact sum has been added.

## Remaining quantitative contact statement

To turn the favorable base budget into a fixed or growing component band, one still needs a uniform completion of the actual transported cycle after colored captures. It must retain the shifted products (2), their parameter denominators and nome windings, all complete confluent residues, and the remaining spectator periods.

A local normal-order statement would still leave the coefficient norms, the number and incidence of the transported cycle pieces, and the continued spectator-period norm to be controlled on the coefficient contours. A colored cluster has several \(p\)-heights; a separate paired estimate on the original pure-chain torus does not provide those missing controls.

Thus the exact next target is a uniform contact-completion estimate for these balanced shifted clusters, with their actual inherited cycles and spectators. The two-chain result and the base budget (6) support that route. They do not yet prove an \(O(\log N)\) component band, and no universal neutral-current bound is inferred.
