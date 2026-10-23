# Balanced baryon conductor and reflection

Date: 2026-10-23. Batch 36. The exceptional pure-source cluster with $N$ positive and $N$ negative marks has an exact conductor description in every rank. Its conductor is one reduced diagonal line with character $\operatorname{sgn}\boxtimes\operatorname{sgn}$. Consequently it contributes no anti-invariant obstruction after the two symmetric thermal cuts. This removes the unique minimal-diagram type of dimension at most two that can contain all three positive and all three negative marks in the second mixed coefficient. It does not establish the depth bound for arbitrary larger collision clusters.

## Source module

Let $N\ge2$, let

$$
S=\mathbb C[z_1,\ldots,z_N,w_1,\ldots,w_N],
\qquad
P=H_0\!\left(\mathfrak{sl}_N[t],\mathfrak{sl}_N;
V[z_1]\otimes\cdots\otimes V[z_N]
\otimes V^*[w_1]\otimes\cdots\otimes V^*[w_N]\right).
\tag{1}
$$

The [all-rank normalization theorem](ward-native-source-normalization-34.md) embeds $P$ into the direct sum of coordinate rings of its minimal pair and baryon diagrams. In this case there are precisely two kinds:

* the $N!$ complete matchings $\sigma\in S_N$, with
  $I_\sigma=(z_i-w_{\sigma(i)}:1\le i\le N)$ and ring $R_\sigma=S/I_\sigma$;
* the single diagram with all positive marks in one alternating $N$-block and all negative marks in another, with ring $B=\mathbb C[u,v]$, where $z_i\mapsto u$ and $w_j\mapsto v$.

The baryon summand carries the one-dimensional character
$\chi=\operatorname{sgn}\boxtimes\operatorname{sgn}$ of the two endpoint permutation groups. Thus the normalization module is

$$
\mathcal N=R_{\rm match}\oplus(B\otimes\chi),
\qquad
R_{\rm match}=\bigoplus_{\sigma\in S_N}R_\sigma.
\tag{2}
$$

All maps below preserve endpoint parameters and the permutation actions.

## Exact conductor theorem

**Theorem.** There are exact sequences

$$
0\longrightarrow (u-v)B\otimes\chi
\longrightarrow P
\longrightarrow R_{\rm match}
\longrightarrow0
\tag{3}
$$

and

$$
\boxed{
0\longrightarrow P\longrightarrow\mathcal N
\longrightarrow \mathbb C[c]\otimes\chi
\longrightarrow0,
}
\qquad z_i=w_j=c\text{ on the last term}.
\tag{4}
$$

In particular the conductor has no additional transverse nilpotent layer.

**Proof.** The module $P$ is generated over $S$ by its degree-zero invariant tensors. Indeed the source is $S\otimes(V^{\otimes N}\otimes V^{*\otimes N})$, and taking coinvariants for the constant reductive Lie algebra is exact and commutes with $S$. Subsequent positive-current coinvariants only impose relations.

The invariant tensor space has dimension $N!$. Its evaluation on the $N!$ matching diagrams is an isomorphism. One way to see this is to use the permutation contractions: their Gram matrix has entries $N^{\#\operatorname{cycles}(\sigma^{-1}\tau)}$. At rank $N$ the permutation operators on $V^{\otimes N}$ are linearly independent, since their values on $e_1\otimes\cdots\otimes e_N$ are distinct basis tensors. Their Hermitian Gram form is therefore positive definite.

Choose constant generators $g_\sigma$ whose matching evaluations are the standard basis vectors. Write $c_\sigma$ for the baryon evaluation of $g_\sigma$. At least one $c_\sigma$ is nonzero, because the product of the positive and negative alternating tensors has nonzero baryon evaluation.

The image of a general element $\sum_\sigma f_\sigma g_\sigma$ in (2) is

$$
\left(
(f_\sigma\bmod I_\sigma)_\sigma,\;
\sum_\sigma c_\sigma f_\sigma(u,\ldots,u,v,\ldots,v)
\right).
\tag{5}
$$

This proves surjectivity onto $R_{\rm match}$. The matching part of (5) vanishes exactly when every $f_\sigma\in I_\sigma$. For every matching,

$$
\operatorname{im}(I_\sigma\longrightarrow B)=(u-v)B.
\tag{6}
$$

Because some $c_\sigma\ne0$, the possible baryon components of such elements are exactly $(u-v)B$. The normalization injection makes this calculation an identification of the actual kernel, proving (3). Quotienting the normalization by $P$ now gives $B/(u-v)\otimes\chi$, which is (4). $\square$

This proof uses the full generated module and its parameter action. It is stronger than a comparison of degree-zero characters.

## Symmetric thermal cut

Distinguish positive marks $x_1,x_2$ and negative marks $y_1,y_2$. For $a\ne1$, set

$$
\ell_1=y_1-ax_1,\qquad
\ell_2=y_2-ax_2,\qquad
\ell_\pm=\ell_1\pm\ell_2.
\tag{7}
$$

Let $\tau$ exchange the two positive marks and simultaneously the two negative marks. The [second mixed reduction](ward-native-second-mixed-euler-35.md) identifies the possible kernel of the symmetric double-cut normalization map with

$$
\left(\operatorname{Ann}_{C/\ell_+C}(\ell_-)\right)^-(-1),
\qquad C=\mathcal N/P.
\tag{8}
$$

By (4),

$$
C=\mathbb C[c]\otimes\chi,\qquad
\ell_+|_C=2(1-a)c,\qquad
\ell_-|_C=0.
\tag{9}
$$

Moreover $\chi(\tau)=(-1)(-1)=1$. Hence $\ell_+$ is regular on $C$, and $C/\ell_+C$ is a one-dimensional even representation of $\tau$. Therefore

$$
\boxed{
\left(\operatorname{Ann}_{C/\ell_+C}(\ell_-)\right)^-=0.
}
\tag{10}
$$

Thus the balanced baryon cluster satisfies the exact reflection condition required in (8), for every $N\ge2$. The same statement survives tensoring with independent spectator variables carrying the trivial thermal-swap action and localizing those variables. No replacement of a nilpotent conductor by its fiber is made: (4) computes the entire conductor in this cluster.

The actual source module has depth two at the complete collision. For $N\ge3$, the depth lemma applied to (4) gives the lower bound, and the submodule $(u-v)B$ in (3) supplies an associated prime of dimension two, giving the upper bound. For $N=2$, both end terms in (3) have dimension and depth two. The reflection projector, rather than an unavailable depth-three estimate, is therefore substantive here.

## Immediate mixed comparison

Suppose $N\ge3$, so that a third positive and negative mark can be designated as the $Y$ pair $(z,w)$. Taking the two-cut Koszul complex of (4) and then the exact $S_2$ invariant functor gives, by (10), an injection

$$
M=H_0K(\ell_1,\ell_2;P)^{S_2}
\hookrightarrow H_0K(\ell_1,\ell_2;\mathcal N)^{S_2}.
\tag{13}
$$

At non-root-of-unity $a$, every normalization summand after these cuts is a polynomial domain. The matching summands have the two-edge description from [the complete component resonance list](ward-native-second-mixed-euler-35.md#complete-component-resonance-list). On the baryon summand the two equations coincide, leaving $B/(v-au)=\mathbb C[u]$; its redundant Koszul generator is odd under the thermal swap and does not affect (13).

Consequently, for $v_b=w-bz$,

$$
b\notin\{a^{-2},a^{-1},1,a,a^2\}
\quad\Longrightarrow\quad
\operatorname{Ann}_M(v_b)=0.
\tag{14}
$$

On the baryon line, $v_b=(a-b)u$, so its only resonance is $b=a$. On every resonant matching or baryon component, $z$ remains a nonzero free coordinate. The same component argument also gives

$$
\operatorname{Ann}_M(v_b)\cap v_bM=0,
\qquad
z\text{ is regular on }\operatorname{Ann}_M(v_b).
\tag{15}
$$

Thus the canonical speed Bockstein $m\mapsto-zm\bmod v_bM$ is injective whenever its flat-current-target construction applies. In particular this includes $b=a,a^2$; the lower-target resonances $a^{-2},a^{-1},1$ remain excluded from the two-group full-complex assertion.

For the complete source with exactly $N$ positive and $N$ negative marks, the one-flavor theorem identifies $M=M_{N-3}^{(2)}$ in the notation of the second mixed reduction. With $\kappa\notin\{a^m:m\ge0\}$, (14) therefore realizes the complete $[q^2u]\mathcal F_{N,N-3}$ as the Hilbert series of the even bracket kernel at generic $b$. At the two admissible resonances the Bockstein quotient gives the corresponding positive realization. More generally, (13)–(15) apply to any factorized collision calculation containing this balanced cluster and independent spectators. They do not establish the analogous embedding for a larger unfactorized collision cluster.

## Collision dimension reduction

Suppose a minimal diagram contains $p$ positive and $q$ negative marks, with $p,q\ge3$. Write $m$ for its number of mixed pairs and $b_+,b_-$ for its positive and negative alternating blocks. Then

$$
p=m+Nb_+,\qquad q=m+Nb_-,
\qquad d=m+b_++b_-,
\tag{11}
$$

where $d$ is its number of independent block roots.

If $d\le2$, neither one nor two mixed pairs can account for $p,q\ge3$. A mixed pair together with one baryon leaves one of $p,q$ equal to one. Two baryons of the same sign leave the opposite count zero. The only remaining possibility is

$$
p=q=N,\qquad m=0,\qquad b_+=b_-=1,\qquad d=2.
\tag{12}
$$

Thus (10) treats the only dimension-two minimal diagram which can carry the three positive and three negative distinguished marks of the $q^2u$ zero cluster.

This does not prove depth at least three for every other $P_{p,q}$. A module can have embedded depth defects even if all its minimal components have dimension at least three. The existing global-Weyl filtration has sections of dimension two which may cancel through extensions, so its minimum section dimension does not supply the desired stronger bound. A sequential Cohen–Macaulay statement, or a direct depth estimate for those larger collision modules, remains necessary for that route to all-source generic $Y$ regularity.
