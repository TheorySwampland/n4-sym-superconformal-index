# Positive scalar sector at quadratic charge

Date: 2026-10-28. Status: analytic exploration, not independently reviewed. No new lower bound for the full signed index is established.

The familiar positive scalar chiral-ring sector cannot supply a positive \(N^2\) entropy at charge \(O(N^2)\), even at interior electric charge ratios and before addressing cancellation with the rest of the index. Its entire cumulative dimension is at most \(\exp[O(N\log N)]\). The same conclusion holds for a diagonal eigenvalue gas with a sublinear number of bosonic and fermionic species per eigenvalue. A genuinely useful positive-sector lower bound must therefore retain more than these commuting degrees of freedom.

## Exact scalar sector

Let \(R_N^{(3)}\) be the ring of simultaneous-conjugation invariants of three commuting complex \(N\times N\) matrices. Over characteristic zero it is the ring of multisymmetric polynomials in \(N\) triples,

\[
R_N^{(3)}\cong
\mathbb C[z_{a,i}:1\le a\le N,\ 1\le i\le3]^{S_N}.
\tag{1}
\]

The invariant-theory identification is a theorem about the commuting scheme, including its invariant ring, rather than an assumption of simultaneous diagonalizability at every point; see [Vaccarino, *Symmetric products, linear representations and the commuting scheme*](https://arxiv.org/abs/math/0602660). Its use for the scalar chiral-ring counting problem in \(\mathcal N=4\) SYM is discussed in [Dolan, *Counting BPS operators in N=4 SYM*](https://arxiv.org/abs/0704.1038). Tracelessness imposes three invariant linear relations, so the corresponding \(SU(N)\) quotient has no larger homogeneous dimension.

The elementary inclusion into the polynomial ring with \(3N\) variables gives, for every integer \(J\ge0\),

\[
\boxed{
\sum_{d\le J}\dim (R_N^{(3)})_d
\le {J+3N\choose3N}.
}
\tag{2}
\]

For \(J\le LN^2\), the standard bound \({a\choose b}\le(ea/b)^b\) yields

\[
\log\left(1+\sum_{d\le LN^2}\dim (R_N^{(3)})_d\right)
\le3N\log\left(\frac{e(LN^2+3N)}{3N}\right)+O(1)
=O_L(N\log N).
\tag{3}
\]

Every electric weight space and every flavor-isotypic multiplicity is bounded by this total dimension. Thus, uniformly over all bounded intensive electric charges, this entire positive scalar sector has zero entropy at speed \(N^2\). The bound holds through every integer rank. Restricting to a local charge window or to an \(SU(3)\) highest weight cannot increase it.

This includes interior electric ratios \((a_1,a_2,a_3)\) with all \(a_i>0\) and vanishing physical spins. It does not identify the full four-charge index coefficient with the chiral-ring dimension. The index line also contains other physical spin sectors and both parities. Consequently the scalar-sector dimension is not automatically a lower bound on the signed coefficient; even granting such a lower bound would produce only rate zero.

## Growing diagonal species

Consider more generally a diagonal eigenvalue model with \(r_N\) bosonic and \(f_N\) fermionic generators per eigenvalue. Assume every bosonic generator has positive integer grading, and retain only states of total grading at most \(LN^2\). Before taking permutations or other relations, its dimension is bounded by

\[
2^{Nf_N}{LN^2+Nr_N\choose Nr_N}.
\tag{4}
\]

If

\[
r_N=o(N),\qquad f_N=o(N),
\tag{5}
\]

then (4) is \(\exp[o(N^2)]\). Indeed, with \(\delta_N=r_N/N\), its normalized logarithm is at most

\[
\frac{f_N}{N}\log2
+\delta_N\log\frac{e(L+\delta_N)}{\delta_N}
\longrightarrow0.
\tag{6}
\]

Taking invariants, quotients, or flavor-isotypic summands can only decrease this unsigned dimension. This applies to the specified diagonal model; it is not a claim that arbitrary fermionic commuting schemes or the complete \(1/16\)-BPS cohomology admit such an eigenvalue presentation.

In particular, adding any fixed finite set of derivative modes to the scalar eigenvalue gas does not change its zero \(N^2\) rate. A finite-mode commuting truncation cannot become an entropy-bearing core merely by allowing macroscopic occupation of its modes.

## Rank-independent gas

There is a complementary bound when the number of species is infinite but independent of gauge rank. Suppose a positive one-particle spectrum has integer grading and degeneracy \(d_h\le C(h+1)^{k-1}\), for fixed \(C,k\), and form its bosonic Fock gas. Fermionic species only reduce the positive generating function relative to bosons with the same grading. Then for \(0<\beta\le1\),

\[
\log Z(e^{-\beta})
=\sum_{m\ge1}\frac1m\sum_{h\ge1}d_he^{-\beta mh}
\le C'\beta^{-k}.
\tag{7}
\]

The bound follows by comparing the inner polynomially weighted geometric series with its integral and summing \(m^{-k-1}\). For the cumulative state count \(D(J)\),

\[
D(J)\le e^{\beta J}Z(e^{-\beta}).
\]

Taking \(\beta\asymp J^{-1/(k+1)}\) proves

\[
\boxed{\log D(J)=O(J^{k/(k+1)}).}
\tag{8}
\]

At \(J=O(N^2)\), this is again \(o(N^2)\). Thus a proposed positive graviton or descendant gas with a proved rank-independent polynomial one-particle degeneracy bound also cannot by itself supply a positive entropy at the required speed. Equation (8) is conditional on the stated spectrum bound; no unproved identification of the entire index with that gas is made.

## Noncommuting source obstruction

The most immediate attempt to leave the commuting sector is to keep the noncommuting scalar adjoints and the three negative degree-two letters in the exact source. A physical charge character cannot make their coefficients simultaneously nonnegative. The scalar weights are \(e_i\), while the degree-two negative letters have weights \(e_i+e_j\). Any multiplicative phase twist that leaves each positive scalar letter positive has phase one on \(e_i\), hence also phase one on \(e_i+e_j\), and leaves the latter coefficients negative.

Nor can an electric monomial specialization keep all three scalar variables nonzero while deleting their pairwise products. This elementary obstruction concerns letterwise positivity only. It does not exclude a signed integral whose complete flavor multiplicities enjoy a more subtle sign rule. The actual cubic identity in [flavor-character.md](flavor-character.md) shows that common-sign ordinary flavor multiplicities are already false for every \(N\ge3\).

No genuinely noncommuting, sign-isolated protected sector with a proved \(\exp(cN^2)\) multiplicity was obtained in this exploration. A positive count of a free noncommuting Fock subspace would not suffice: its states can pair with the omitted letters in the index, and its cohomology injection and noncancellation would have to be proved. The bounds above rule out the simplest positive scalar and diagonal-gas candidates as carriers of the missing lower entropy; they do not limit the full signed index or the gravitational comparison.

## Scope

The new estimates are elementary dimension bounds on explicit candidate sectors. They require no numerical calculation. The exact source and the local-window problem are unchanged. The main flavor investigation can instead use the full signed character extraction and the already established ordinary-core saddle estimates, where a nonzero multiplicity need not arise from a separately positive subsector.
