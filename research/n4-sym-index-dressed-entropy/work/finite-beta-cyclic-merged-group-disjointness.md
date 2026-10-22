# Disjointness of the bounded-height cyclic grouping

Date: 2026-10-22. For any fixed quotient-height bound, the rank-dependent cyclic groupings in [the thick grouped-trace theorem](finite-beta-cyclic-thick-grouped-trace.md) are eventually disjoint, after the same physical labeling and translation convention is used. In particular, distinct cyclic curves cannot acquire the same nearby order-three companion in those groupings. Their complete signed sum therefore inherits a subquadratic upper bound without inclusion–exclusion or a separate bound on an almost colliding companion.

The key point is a fixed non-CM limit, not a quantitative estimate for a small actual discriminant. At the dangerous nonzero triple fiber, the limiting flavor has order five and the limiting Tate parameters are \(b=c=-1/8\). The corresponding rational nonintegral \(j\)-invariant rules out two distinct degree-three isogenies with the same limiting target. The new deduction awaits independent review.

## Fixed grouping

Keep \(N=3k\), the actual regulator \(\delta_k=\beta/(9k^2)\), and

\[
H_s=\left\langle\frac{\tau+s}{k}\right\rangle
\subset E_\tau,
\qquad s\in\mathbb Z/k\mathbb Z.
\tag{1}
\]

These are distinct subgroups of order \(k\). Fix \(H_0<\infty\), and retain the slopes for which the reduced modulus \(Z_s\) of \(E_\tau/H_s\) satisfies

\[
\sqrt3/2\le\operatorname{Im}Z_s\le H_0.
\tag{2}
\]

Let \(\mathcal G_s\) be precisely the grouping in the thick theorem. It contains the complete continuous packet group. In the window \(|c_s-1|<k^{-A}\), it also retains the three-coincident-center group. In the disjoint window

\[
|c_s+1/8|<k^{-A},
\tag{3}
\]

it retains the approaching nonzero three-torsion companion, with its complete physical orbit. That companion is a translate of a subgroup \(G\subset E_\tau\) of order \(3k\), with \(H_s\subset G\). Its two inverse generators in the effective quotient describe the same subgroup and are counted once.

The claim is that there exists \(k_0(H_0)\) such that the \(\mathcal G_s\) are pairwise disjoint for \(k\ge k_0(H_0)\). As in the thick theorem, these are complete source-weighted proper groups, not separate local residue expressions at individual inverse branches.

## A fixed non-CM limit

On the compact marked family (2), the normalized physical flavor is within \(O_{H_0}(k^{-3/2})\) of a nonidentity point of order five. There are only finitely many limiting characteristics. The Tate-coordinate map is holomorphic near each such marked point, because its order is neither two nor three. The order-five Tate relation is \(b=c\). Consequently

\[
b_s-c_s=O_{H_0}(k^{-3/2}).
\tag{4}
\]

This uses the actual normalized displacement from the thick spectrum, rather than treating a growing original period as a fixed coordinate.

For the exact order-five Tate curve, [the ramification calculation](finite-beta-cyclic-ramification.md) gives

\[
j(E_{b,b})
=\frac{(b^4-12b^3+14b^2+12b+1)^3}
{b^5(b^2-11b-1)}.
\tag{5}
\]

Thus (3)–(4) imply, uniformly along any sequence in that window,

\[
\boxed{
j(E_\tau/H_s)\longrightarrow
j_*:=\frac{46969655}{32768}.
}
\tag{6}
\]

The numerator in (6) is odd, so this rational number is not an integer. A CM \(j\)-invariant is an algebraic integer; therefore the nonsingular elliptic curve with invariant \(j_*\) is not CM. The elliptic discriminant at \(b=c=-1/8\) is nonzero, so (6) is an interior limit, not a degeneration to a cusp.

No estimate for how closely an actual CM invariant may approach \(j_*\) is required below.

## Two degree-three maps cannot have that common limit

We use the following elementary isogeny fact. If \(E_0\) is isogenous to a non-CM elliptic curve \(E_*\), and

\[
f_1,f_2:E_0\longrightarrow E_*
\]

are isogenies of the same degree, then \(f_2=\pm f_1\). Indeed, \(\operatorname{End}^0(E_*)=\mathbb Q\), so the rational homomorphism space between the two isogenous curves has dimension one over \(\mathbb Q\). Write \(f_2=qf_1\) in that space. Equality of degrees gives \(q^2=1\). In particular, two degree-three isogenies to this same non-CM target cannot have distinct kernels.

Suppose, contrary to the claim, that for an unbounded sequence of \(k\), two distinct slopes \(s_1,s_2\) satisfying (2)–(3) acquire the same companion \(G\). Put

\[
E_i=E_\tau/H_{s_i},\qquad E_0=E_\tau/G.
\tag{7}
\]

The natural maps \(E_i\to E_0\) have degree three. Their duals are degree-three isogenies

\[
\psi_i:E_0\longrightarrow E_i.
\tag{8}
\]

Their kernels are distinct. This can be checked directly on lattices. If \(\Lambda_i\subset\Lambda_G\) are the period lattices defining (7), then \([\Lambda_G:\Lambda_i]=3\), and the dual of the quotient map is multiplication by three. Its kernel is

\[
(\tfrac13\Lambda_i)/\Lambda_G
\subset E_0[3].
\tag{9}
\]

Distinct intermediate lattices \(\Lambda_i\) give distinct subgroups in (9).

Both targets \(E_i\) tend in moduli to \(E_*\) by (6). Their degree-three isogenous sources remain in a compact nonsingular part of elliptic moduli: the degree-three isogeny correspondence has only finitely many quotient choices over a compact family. Equivalently, one may choose a local torsion marking on each target and pass to a subsequence of its finite set of order-three subgroups. After a subsequence, (8) therefore converges to

\[
\psi_{i,\infty}:E_{0,\infty}\longrightarrow E_*.
\tag{10}
\]

The two limiting kernels are still distinct. Over a nonsingular characteristic-zero family, the order-three subgroup choices form a finite unramified family; two distinct choices cannot coalesce. One may impose a finite level marking before taking this limit to remove the irrelevant automorphisms of the source. Since \(j_*\ne0,1728\), target identifications cause no extra issue either.

Equation (10) contradicts the non-CM isogeny fact. This proves that, for every fixed \(H_0\), the windows (3) cannot share a companion once \(k\) is sufficiently large. The proof is qualitative but uniform in the slopes: failure of a uniform threshold would itself produce the excluded sequence.

## Other possible overlap

For completeness, the continuous packet supports themselves are distinct at sufficiently large physical rank. A three-packet configuration associated with \(H_s\) is an \(H_s\)-invariant multiset of total multiplicity \(3k\). If the same multiset were invariant under another distinct subgroup \(H_{s'}\) of order \(k\), its stabilizer would contain the subgroup generated by both. Translation acts freely on elliptic-curve points. Its order is therefore a multiple of \(k\) dividing \(3k\), and is strictly larger than \(k\); hence it is exactly \(3k\). The multiset must then be a single coset of that subgroup, with every point of multiplicity one.

In the effective quotient by either \(H_s\), this is a nonzero order-three configuration. The three oriented differences are the same nonzero three-torsion point. For that configuration to lie on the continuous ratio curve, the degree-three multiplier must have a triple inverse point. [Uniform actual ramification](finite-beta-cyclic-ramification.md) excludes such a point for all sufficiently large \(k\). This also excludes an added order-three companion of one slope from the continuous curve of any other slope.

An added three-coincident-center configuration has support a translate of \(H_s\), each point with multiplicity three. Its translation stabilizer is exactly \(H_s\), so it cannot be a packet configuration for a different subgroup of order \(k\). It cannot equal a nonzero order-three companion, whose \(3k\) points are distinct. Distinct such coincident configurations therefore create no overlap between the groupings either.

The complete local proper-group description, including the source-weighted diagonal quotient, is the one established in the thick theorem. The support arguments above are used with that description; they do not discard its embedded structure or replace its groups by ordinary pointwise Jacobian residues.

## Sum over the thick slopes

Let \(S_k(H_0)\) be any collection of the slopes satisfying (2), with each actual subgroup included once. There are at most \(k\) such slopes. By the disjointness just proved and the uniform thick trace bound,

\[
\boxed{
\left|
\mathcal I_{3k}\left(\bigcup_{s\in S_k(H_0)}\mathcal G_s\right)
\right|
\le\sum_{s\in S_k(H_0)}|\mathcal I_{3k}(\mathcal G_s)|
\le\exp[O_{H_0}(k\log(k+1))].
}
\tag{11}
\]

The first equality underlying this estimate is additivity on disjoint complete groups. It is not inferred from bounds on overlapping signed sums. All physical source phases, packet-orbit factors, and added companions remain those of the original grouped theorem.

There is a useful combined consequence with [the all-height nonwall trace](finite-beta-cyclic-nonwall-proper-trace.md). Include every nonwall slope at arbitrary height, and every wall slope whose height is at most the fixed \(H_0\). Use the prescribed thick grouping where needed and the unmerged complete curve in the deep nonwall region. The support argument above excludes overlap between a thick added companion and any deep continuous curve, while the only possible shared added companions have already been excluded in the compact region. This enlarged disjoint union, with at most \(k\) slopes and no duplicate subgroup, also has the bound \(\exp[O_{H_0}(k\log(k+1))]\). The remaining cyclic gap is therefore a growing-height wall group, rather than a possible double counting between the established regions.

This result treats a fixed bounded-height region. The nonzero companion argument uses its compactness and the common non-CM limit (6). It supplies no new bound for a large-height wall determinant or for other types of Bethe component.
