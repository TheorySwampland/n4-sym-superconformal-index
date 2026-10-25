# Deferred actual leading-family transfer

Date: 2026-10-25. Batch 47, starting from `6ef4c95`. The physical theta specialization and isolated permutation-cycle normalization are proved, but the transported spectator current has not been identified for growing rank. The actual leading-family norm promotion attempted during this batch is therefore withdrawn. The filename is retained to make that scope correction explicit.

The [entry](../ENTRY.md) was reread in full. The style-markdown skill is used. No numerical calculation or old computation is rerun.

## Proved input

The [specialized-cycle normalization](macdonald-specialized-cycle-normalization-47.md) starts from a genuine physical chamber and obtains an equality of the entire specialized index with a theta-kernel period. Its first theta layer has an exact Frobenius determinant representation. For the isolated source permutation cycle on \(qt^\ell=1\), \(\ell>N/2\), the complete scalar factor is

\[
p^{-(\ell+2r)}t^{-(\ell+1)(\ell+2r)},
\qquad r=N-\ell.
\]

This is the factor in the candidate reduced current \(\widetilde R_{N,\ell}\). The normalization calculation retains every finite insertion, including the original quadratic-degree filter.

Independently, the [batch-45 coefficient estimate](macdonald-long-source-leading-family-bound-45.md) proves \(e^{O(N\log N)}\) for the explicit leading expressions

\[
Q_j(h,p,z)=
\frac{h^{-j}p^{N^2}f_N(Y_{N-2j}(p))}
{2^j j!\,[1+zp^{-(N-2j)}(1-h)^{(N-2j+1)/2}]},
\]

summed over \(1\le j\le\lfloor(N-1)/4\rfloor\), through all required normal coefficients and the original quadratic nome/source window. It retains the literal filter and the complete normal-dependent special-unitary abelian quotient. That estimate remains valid as an estimate of these explicit expressions.

## Missing current identification

The [direct specialized-current route](macdonald-direct-specialized-source-reduction-47.md) records the remaining physical orientation issue. A reciprocal theta denominator has both forward and backward pole sequences. In particular, the factors associated with \(ptv\) and \(q/(ptv)\) carry opposite first-nome exponents when oriented by the physical contour. Hence an argument assigning every theta pole a positive \(pt\) color does not exclude the mixed transported contact.

The isolated cycle calculation fixes its algebraic residue factor; it does not prove that every captured spectator current is the standard physical rank-\(r\) current or vanishes. Complete removability of the old mixed parameter divisor, proved in batch 46, also does not supply this missing finite-current identification.

Accordingly, neither \(R_{N,\ell}=\widetilde R_{N,\ell}\) for growing spectator rank nor the assertion that all the displayed \(Q_j\) are actual leading source subtractions is promoted in batch 47. Previously established small-spectator identities remain unchanged. The bounded local four-spectator calculation is recorded separately in [its own note](macdonald-four-spectator-contact-47.md), with its local-current scope.

The next missing step is an identity for the complete transported spectator cycle, or an explicit sum of its finite corrections with the literal-filter coefficient norm controlled. The distinct pure source families also confluence at the normal wall; that separate problem is not resolved by the isolated-cycle normalization. Work stopped at the requested weekly quota boundary after recording these distinctions.
