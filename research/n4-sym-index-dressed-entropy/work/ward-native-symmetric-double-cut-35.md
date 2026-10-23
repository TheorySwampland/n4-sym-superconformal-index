# Symmetric double cut and the second mixed current coefficient

Date: 2026-10-23. At rank two, symmetrizing two equal-speed matter letters preserves the complete source-normalization embedding after both endpoint balances. The proof uses the actual conductor module, its Cohen–Macaulay property, and the sign of the redundant constraint. A third generic-speed matter letter is then current-acyclic for every free source. Consequently the entire coefficient of $q^2u$ is the Hilbert series of an actual even kernel. Its numerical nonnegativity was already contained in the stronger rank-two analytic theorem; the new result is a conductor-preserving geometric realization. The higher-rank double cut remains open. This derivation uses the preceding source and current results and awaits separate review.

## Statement

Let $V=\mathbb C^2$, let $E_s$ be the complete free source with $s$ positive and $s$ negative endpoints, and write

$$
P_s=H_0(\mathfrak{sl}_2[t],\mathfrak{sl}_2;E_s),
\qquad
R_s=\mathbb C[z_1,\ldots,z_s,w_1,\ldots,w_s].
\tag{1}
$$

The [source-normalization theorem](ward-native-source-normalization-34.md) gives an injection

$$
0\longrightarrow P_s\longrightarrow
\mathcal N_s:=\bigoplus_\pi\mathbb C[L_\pi]
\longrightarrow C_s\longrightarrow0.
\tag{2}
$$

Because the fundamental representation is self-dual, the rank-two diagrams $\pi$ are all perfect matchings of the $2s$ labeled endpoints. The ring of each diagram is a polynomial ring in its $s$ pair roots. Fix two distinguished positive-negative pairs $(x_1,y_1)$ and $(x_2,y_2)$ and set

$$
\ell_i=y_i-a x_i,\qquad
\ell_+=\ell_1+\ell_2,\qquad
\ell_-=\ell_1-\ell_2.
\tag{3}
$$

The involution $\tau$ exchanges the two distinguished positive labels and the two distinguished negative labels. It preserves $\ell_+$ and negates $\ell_-$. Assume

$$
a\in\mathbb C^\times,\qquad a^2\ne1.
\tag{4}
$$

**Symmetric double-cut theorem.** For every $s\ge2$, the natural map

$$
\boxed{
\left(P_s/(\ell_1,\ell_2)P_s\right)^{\tau}
\hookrightarrow
\left(\bigoplus_\pi
\mathbb C[L_\pi]/(\ell_1,\ell_2)\right)^{\tau}
}
\tag{5}
$$

is injective. It retains every labeled source and the extensions inside $P_s$.

For the current consequence, take $s=r+3$, regard the remaining distinguished pair $(z,w)$ as a third matter letter, and put

$$
X_a=\operatorname{End}V\otimes\mathbb C[t],
\quad
(Tt^m)(Xt^n)=(TX-a^mXT)t^{m+n}.
\tag{6}
$$

Let $Y_b$ have the same action with speed $b$. If $a$ is not a root of unity and

$$
b\notin\{a^k:-2\le k\le2\},
\tag{7}
$$

then

$$
\boxed{
H_i(\mathfrak{sl}_2[t],\mathfrak{sl}_2;
\operatorname{Sym}^2X_a\otimes Y_b\otimes E_r)=0
\quad(i>0).
}
\tag{8}
$$

Combining (8) with the lower mixed term and the bracket surjection in [the second mixed Euler reduction](ward-native-second-mixed-euler-35.md) gives

$$
\boxed{
[q^2u]\mathcal F_{2,r}(q,h,u)
=\operatorname{Hilb}\ker\!\left(
H_0^{\rm cur}(\operatorname{Sym}^2X_a\otimes Y_b\otimes E_r)
\twoheadrightarrow
H_0^{\rm cur}(X_a\otimes\Theta_{ab}\otimes E_r)
\right).
}
\tag{9}
$$

Here $\mathcal F_{N,r}=\mathcal S_{N,r}/(1-h)^{2r}$ and $\kappa$ is chosen away from the exceptional values $a^m$, $m\ge0$. Thus (9) holds as a nonnegative Hilbert series at every source order.

At the admissible resonances $b=a$ and $b=a^2$, the same embedding instead proves that the canonical Bockstein is an odd-to-even injection. With $M=H_0^{\rm cur}(\operatorname{Sym}^2X_a\otimes E_{r+1})$ and the complete even kernel $K_b^{(2)}$ from the companion reduction,

$$
\beta_b^{(2)}:\operatorname{Ann}_M(w-bz)(-1)
\hookrightarrow K_b^{(2)},
\qquad m\longmapsto-zm\pmod{(w-bz)M}.
$$

Thus these resonant realizations give the same coefficient as the Hilbert series of the quotient by the actual odd group, without requiring concentration of the upper matter term.

## The rank-two conductor

The [rank-two Kato-module calculation](ward-native-mixed-source-conductor-34.md#rank-two-theorem) identifies $P_s$ with the global Kato module $K_{(s,s)}$. It is Cohen–Macaulay of dimension $s$ over the full source-position ring. The normalization $\mathcal N_s$ is a direct sum of polynomial rings of that same dimension. The map in (2) is an isomorphism at the generic point of every matching component. Consequently

$$
\dim C_s\le s-1,
\qquad
\operatorname{depth}_{R_{s,+}}C_s\ge s-1.
\tag{10}
$$

For $s\ge2$, the conductor is nonzero at a generic configuration in which exactly two matching pairs merge into a four-endpoint cluster. Therefore $\dim C_s=s-1$, and (10) proves that $C_s$ is Cohen–Macaulay. In particular it has no embedded associated prime, and all its localizations are Cohen–Macaulay.

Its minimal support strata have one cluster of four endpoints and $s-2$ separate matched pairs. To see that this describes all of them, the contraction map is an isomorphism wherever all evaluation clusters are minimal pairs, by polynomial Chinese remainder and the elementary two-endpoint calculation. A proper collision of pair roots lowers the dimension at least once, and equality occurs precisely by merging two pairs. More complicated collisions have smaller dimension and cannot be a new minimal component of the Cohen–Macaulay conductor.

The generic four-endpoint conductor is a line over the common root ring and carries the sign representation of the four endpoint permutations. More explicitly,

$$
\operatorname{Hilb}P_2=\frac{2+h}{(1-h)^2},
\qquad
\operatorname{Hilb}\mathcal N_2=\frac3{(1-h)^2},
\qquad
C_2\cong\mathbb C[t]\otimes\operatorname{sgn}_{S_4}.
\tag{11}
$$

The representation statement follows from the three alternating pair contractions: their permutation module has the two-dimensional invariant-tensor representation and a one-dimensional sign quotient. On an additional two-endpoint block, exchanging its endpoints also acts by a minus sign through the alternating contraction. This sign convention is compatible with identifying negative endpoints with fundamentals by the fixed rank-two alternating form.

## The average constraint is regular

Simultaneous translation

$$
D=\sum_j\partial_{z_j}+\sum_j\partial_{w_j}
\tag{12}
$$

descends to the entire exact sequence (2). It lowers degree and is locally nilpotent. Since

$$
[D,\ell_+]=2(1-a)\ne0,
\tag{13}
$$

multiplication by $\ell_+$ is injective on $C_s$. The elementary proof applies one more derivative than the largest nonzero derivative of a putative annihilated element. Thus

$$
C'_s:=C_s/\ell_+C_s
\tag{14}
$$

is Cohen–Macaulay of dimension $s-2$, and

$$
\operatorname{Tor}_1^{R_s}
\left(C_s,R_s/(\ell_1,\ell_2)\right)
\cong\operatorname{Ann}_{C'_s}(\ell_-)(-1).
\tag{15}
$$

The Koszul generator on the right has $\tau$-character $-1$. This character is part of the equivariant identification (15).

At a generic minimal component of $C_s$, use the independent pair or four-cluster roots as coordinates. The sum of the coefficients of $\ell_+$ in those coordinates is $2(1-a)$. Therefore its hyperplane cannot force a new equality between two distinct roots: a root difference has coefficient sum zero. Every minimal component of $C'_s$ consequently retains the generic four-cluster configuration from (11), with the single additional average constraint. This also shows that no intersection with a deeper collision becomes a minimal component after the average cut.

## The redundant constraint has the wrong exchange sign

An associated prime of $\operatorname{Ann}_{C'_s}(\ell_-)$ is an associated prime of $C'_s$ containing $\ell_-$. Since $C'_s$ is Cohen–Macaulay, it is enough to examine the generic points of its minimal components.

On a component with independent cluster roots, the two forms $\ell_1,\ell_2$ become proportional only in the following case under (4): the two positive endpoints $x_1,x_2$ belong to the same root block, and the two negative endpoints $y_1,y_2$ belong to the same root block. The two blocks are allowed to coincide. Indeed, two forms each involving a positive root with coefficient $-a$ and a negative root with coefficient $1$ can have the same root support only with the same ordering, or with the ordering reversed. Reversing the ordering requires $a^2=1$. A self-paired endpoint gives $(1-a)$ times its root and yields dependence only when both pairs use that same block. This proves the stated classification.

Every component in this classification is fixed by $\tau$. Its roots are fixed, and the coefficient line of the conductor has $\tau$-character $+1$: the exchange performs two endpoint transpositions, each contributing a minus sign in its alternating pair block or in the sign representation of the four-cluster conductor. If both occur in the four-cluster block, their product is again positive.

The generator for the second Koszul constraint has the opposite character. Hence

$$
\left(\operatorname{Ann}_{C'_s}(\ell_-)(-1)\right)^\tau
=0
\tag{16}
$$

at every generic associated component. There is no smaller-dimensional remainder: the annihilator is a submodule of a Cohen–Macaulay module with no embedded associated primes. A nonzero invariant element would generate a nonzero submodule and survive at one of those associated primes. Equation (16) therefore holds globally.

Taking the exact base-change sequence of (2) and then $\tau$-invariants, which is exact in characteristic zero, gives (5).

## The third balance is regular

Every summand

$$
B_\pi=\mathbb C[L_\pi]/(\ell_1,\ell_2)
\tag{17}
$$

is a polynomial domain, since the constraints are linear; either one or two independent equations occur. The matching roots and the two relations $y_i=a x_i$ can be represented as a graph with two oriented edges of ratio $a$.

Suppose the new balance $v_b=w-bz$ vanishes identically on a domain (17). If the roots of $z,w$ lie on a nonzero connected component, they must be joined by a path containing at most two of the $a$-edges. Thus $b=a^k$ for some $-2\le k\le2$.

A component can instead be forced to zero by a self-loop or by a two-edge cycle of nontrivial total ratio. In a perfect-matching diagram such a cycle uses every endpoint of its root blocks: an internal $X$ pair occupies its two-endpoint block, and a two-$X$ cycle occupies both blocks with the four $X$ endpoints. Neither of the new $Y$ endpoints can attach to a forced-zero component. Thus this case never makes $v_b$ identically zero.

Under (7), multiplication by $v_b$ is injective on every domain (17), hence on the source module in (5). The one-flavor theorem gives

$$
H_{i>0}^{\rm cur}(\operatorname{Sym}^2X_a\otimes E_{r+1})=0
\tag{18}
$$

at a non-root-of-unity speed. Its degree-zero group is the left side of (5), with $s=r+3$. The two-term derived base change for $v_b$ now proves (8).

The lower module $X_a\otimes\Theta_{ab}\otimes E_r$ is current-acyclic by the generic two-letter theorem, because (7) excludes its possible speed resonances. The bracket map is surjective before taking current coinvariants; an explicit right inverse is given in [the second mixed Euler reduction](ward-native-second-mixed-euler-35.md). Coinvariants preserve surjections. The two-term mixed complex therefore has only the even kernel in (9).

## Admissible resonance

Keep $a$ non-root-of-unity, but take $b=a$ or $b=a^2$. These are resonances of the upper endpoint graph, while the lower term remains current-acyclic: its excluded values are $b=a^{-2},a^{-1},1$. The companion reduction consequently still identifies the complete even and odd groups as $K_b^{(2)}$ and $\operatorname{Ann}_M(v_b)(-1)$ and constructs the Bockstein by the flat-target argument.

The embedding (5) proves its injectivity. In the sum of domains (17), an annihilated element has zero component wherever $v_b$ is nonzero. An element of $v_bM$ has zero component wherever $v_b$ vanishes identically. Therefore

$$
\operatorname{Ann}_M(v_b)\cap v_bM=0.
$$

On a component with $v_b=0$, the path description above makes $z$ a nonzero scalar multiple of a free root. The forced-zero cycles cannot contain a $Y$ endpoint. Thus multiplication by $z$ is injective on the annihilator. If its Bockstein image vanishes, then $zm$ belongs both to the annihilator and to $v_bM$, so $zm=0$ and $m=0$.

This proves an all-source odd-to-even comparison for the complete $q^2u$ complex at those resonances. The quotient is graded, since the annihilator's Koszul shift is matched by multiplication by $z$.

## Scope

The [rank-two Hermite reduction](ward-native-rank-two-hermite-reduction-32.md) already proves nonnegativity of the whole $q^2$ coefficient for arbitrary $h,u,r$, with a weaker source normalization. Equation (9) does not enlarge that coefficient range. It proves that one part of that positive answer admits a complete current-homological realization after the actual conductor extension is retained.

The argument uses the rank-two fact that the source conductor is Cohen–Macaulay with a one-dimensional sign representation at its generic collision. At higher rank, alternating blocks have more than two endpoints, and a conductor may have a higher-dimensional generic representation. The sign argument in (16) has not been extended to that setting. Full three-parameter packet positivity and the required fixed-radius source bound remain open.
