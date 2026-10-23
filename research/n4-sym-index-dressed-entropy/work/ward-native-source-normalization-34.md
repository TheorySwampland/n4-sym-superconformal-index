# Source normalization and all-rank mixed comparison

Date: 2026-10-23. The complete pure-source current coinvariant module embeds in the sum of the coordinate rings of its minimal evaluation diagrams at every rank. Polynomial vector fields and the full current-pair depth estimate rule out the embedded collision information that could obstruct this embedding. The conductor cokernel retains simultaneous translation, so the embedding survives a nonunit-speed endpoint balance. This proves that the canonical mixed Bockstein is an odd-to-even injection for every rank and every source, including admissible resonant speeds. The result concerns the complete coefficient of $qu$; higher mixed degrees and the generic packet bound remain open. This is a new derivation, using the preceding current-source and equivariant Pieri results, and awaits separate review.

## Statement

Let $N\ge2$, $s\ge1$, $V=\mathbb C^N$, and

$$
R_s=\mathbb C[z_1,\ldots,z_s,w_1,\ldots,w_s],
\qquad
P_s=H_0\!\left(\mathfrak{sl}_N[t],\mathfrak{sl}_N;
R_s\otimes V^{\otimes s}\otimes(V^*)^{\otimes s}\right).
\tag{1}
$$

The current acts by evaluation at each endpoint. This is the full source module from [the pure-current theorem](ward-native-pure-current-source-31.md), before any endpoint identification. It is finite over $R_s$, since it is a quotient of a finite free $R_s$-module.

A minimal evaluation diagram $\pi$ partitions the endpoint labels into blocks of three allowed types:

* One positive and one negative label.
* $N$ positive labels.
* $N$ negative labels.

Let $L_\pi$ be the linear subspace on which positions in each block agree. Distinct blocks have independent root coordinates. Each block has a one-dimensional invariant tensor, given by evaluation or an alternating tensor. Restricting positions and applying these contractions gives

$$
\boxed{
\iota_s:P_s\longrightarrow
\mathcal N_s:=\bigoplus_\pi\mathbb C[L_\pi].
}
\tag{2}
$$

**Normalization theorem.** The map (2) is injective for every $N,s$. It is an isomorphism after localization at each minimal component. In particular, $P_s$ has no associated prime supported on a proper collision stratum inside a minimal component.

The word normalization refers to the target, the sum of the normal component rings. The theorem does not assert that $P_s$ is itself a ring or that (2) is surjective.

Now set $s=r+2$, distinguish two endpoint pairs $(x,y)$ and $(z,w)$, and put

$$
\ell_a=y-ax,\qquad v_b=w-bz,\qquad M_r=P_s/\ell_aP_s.
\tag{3}
$$

Assume

$$
a,b\in\mathbb C^\times,\qquad a\ne1,\qquad ab\ne1,
\qquad
\kappa\notin\{a^m:m\ge0\}.
\tag{4}
$$

In the complete mixed-current model, write

$$
T_b=H_0^{\rm cur}(\Theta_{ab}\otimes E_r),\qquad
K_b=\ker(M_r/v_bM_r\twoheadrightarrow T_b),
\qquad
O_b=\operatorname{Ann}_{M_r}(v_b)(-1).
\tag{5}
$$

These are the even and odd groups of the entire $qu$ coefficient, as established in [the mixed conductor reduction](ward-native-mixed-pieri-conductor-33.md#exact-source-comparison-criterion). The notation $(-1)$ shifts the generator degree upward by one.

**Comparison theorem.** Under (4), the canonical Bockstein

$$
\boxed{
\beta_b:O_b\longrightarrow K_b,\qquad
m\longmapsto-zm\pmod{v_bM_r}
}
\tag{6}
$$

is an injective graded map for every $N\ge2$ and $r\ge0$. It is linear over the remaining source-position algebra. Consequently

$$
\boxed{
[qu]\mathcal F_{N,r}(q,h,u)
=\operatorname{Hilb}(K_b/\beta_bO_b)
\in\mathbb Z_{\ge0}[[h]].
}
\tag{7}
$$

This includes $b=1$ and $b=a$ whenever $ab\ne1$, where $O_b$ can be nonzero. For $b\notin\{1,a,a^{-1}\}$ its domain vanishes, recovering the [generic mixed depth theorem](ward-native-mixed-source-depth-34.md).

## Polynomial vector field and associated support

Use a common notation $\xi_1,\ldots,\xi_{2s}$ for all source positions. Every polynomial vector field

$$
D_f=\sum_{i=1}^{2s}f(\xi_i)\frac{\partial}{\partial\xi_i}
\tag{8}
$$

descends to $P_s$. Its commutator with the action of $At^m$ is the current action of $A\,m f(t)t^{m-1}$, so the current-image submodule is preserved. The same assertion holds for an unbalanced source with any number of positive and negative endpoints.

We use the associated-prime lemma proved in [the source conductor note](ward-native-mixed-source-conductor-34.md#associated-prime-lemma): a finite module with a derivation connection in characteristic zero has derivation-stable associated primes. The argument includes embedded primes. After localization at an associated prime, the nonzero maximal-ideal torsion module is preserved by the connection; differentiating its least nilpotence relation excludes an element of the prime whose derivative is a unit.

It follows that every $\mathfrak p\in\operatorname{Ass}_{R_s}(P_s)$ is stable under all $D_{T^m}$, $m\ge0$. Such a prime is necessarily a diagonal-stratum ideal.

Here is the elementary classification. Put two labels in the same block precisely when $\xi_i-\xi_j\in\mathfrak p$, and let $I_\rho$ be the ideal of the resulting diagonal partition. In

$$
R_s/I_\rho\simeq\mathbb C[t_1,\ldots,t_k],
$$

the prime $\mathfrak p/I_\rho$ contains no difference $t_i-t_j$. Localize at their product. The fields $D_1,D_T,\ldots,D_{T^{k-1}}$ become

$$
\sum_{j=1}^k t_j^m\partial_{t_j},
\qquad 0\le m<k.
\tag{9}
$$

The Vandermonde determinant is a unit, so these fields span every $\partial_{t_j}$ over the localized ring. Hence the localized prime is stable under all partial derivatives. A nonzero polynomial of least total degree in its contraction would have a nonzero derivative of smaller degree in the same prime. Characteristic zero excludes this. Therefore the prime is zero after the diagonal quotient, and

$$
\boxed{\operatorname{Ass}(P_s)
\text{ consists of diagonal-stratum primes.}}
\tag{10}
$$

This classification concerns the actual finite source module, without replacing it by a sum of Pieri sections.

## Depth of a nonminimal invariant cluster

For a cluster containing $p$ positive and $q$ negative labels, let

$$
P_{p,q}=H_0^{\rm cur}\!\left(
S_{p,q}\otimes V^{\otimes p}\otimes(V^*)^{\otimes q}\right),
\quad
S_{p,q}=\mathbb C[z_1,\ldots,z_p,w_1,\ldots,w_q].
\tag{11}
$$

The constant group for this individual cluster is special linear. Its determinant charge need not vanish. The full source in (1) remains balanced.

A cluster has invariant tensors if and only if $p-q$ is divisible by $N$. Such a cluster can be partitioned into the three minimal block types above. If it is not already a minimal block, then

$$
\boxed{
\operatorname{depth}_{S_{p,q,+}}P_{p,q}\ge2.
}
\tag{12}
$$

The proof extends the zero-cluster lemma in [the mixed depth note](ward-native-mixed-source-depth-34.md#depth-at-a-zero-cluster) to the cases with zero or one endpoint on one side. The full current Schur–Weyl pair filtration has surviving labels

$$
\lambda\vdash p,\qquad\mu\vdash q,\qquad
\lambda-\mu=c(1^N).
\tag{13}
$$

Each section is finite free over the polynomial parameter ring

$$
Q_{\lambda\mu}
=A_{\bar\lambda}\otimes D_{\lambda_N}\otimes D_{\mu_N},
\qquad
d_{\lambda\mu}=\lambda_1+\mu_N=\mu_1+\lambda_N.
\tag{14}
$$

As justified in that note, the colored roots are integral over the source symmetric centers. A Noether normalization from those centers acts as a regular sequence on the finite free $Q_{\lambda\mu}$-module. Thus the section is Cohen–Macaulay over the source polynomial ring, of dimension $d_{\lambda\mu}$.

If both $p,q$ are positive, the only way a surviving section can have $d_{\lambda\mu}=1$ is

$$
p=q=m<N,\qquad \lambda=\mu=(1^m).
\tag{15}
$$

Outside this balanced stable case, all sections have depth at least two unless the cluster is the minimal mixed pair. In the stable case, the complete module is

$$
P_{m,m}\simeq
\bigoplus_{\sigma\in S_m}
S_{m,m}/(w_j-z_{\sigma(j)}:1\le j\le m).
\tag{16}
$$

The proof in the mixed depth note uses the invertible degree-zero contraction matrix
$N^{\#\operatorname{cycles}(\sigma^{-1}\tau)}$ and the exact stable Hilbert series $m!/(1-h)^m$. For $m\ge2$, (16) has depth at least two.

If $q=0$, the only surviving label is $\lambda=(k^N)$ with $p=kN$. The parameter dimension in (14) is $k$. Thus depth is at least two unless $k=1$, which is precisely the minimal positive alternating block. The case $p=0$ is identical. These cases prove (12).

The depth lemma is applied to the complete finite filtration. The argument does not assign depth two to the individual column section in (15).

## Remove the common translation coordinate

For any nonempty cluster, choose one position as $t$ and write the other positions as $t+y_i$. Simultaneous translation is locally nilpotent on $P_{p,q}$ and satisfies

$$
[D_1,t]=1,\qquad [D_1,y_i]=0.
\tag{17}
$$

The finite Taylor projection

$$
\operatorname{hor}(m)=
\sum_{j\ge0}\frac{(-t)^j}{j!}D_1^jm
\tag{18}
$$

lands in $\ker D_1$. The sum is finite on every element. It gives an isomorphism

$$
P_{p,q}\simeq\mathbb C[t]\otimes Q_{p,q},
\qquad
Q_{p,q}=\ker D_1\simeq P_{p,q}/tP_{p,q},
\tag{19}
$$

over $\mathbb C[t,y_1,\ldots]$. The module $Q_{p,q}$ is finite over the difference-coordinate polynomial ring. Equivalently, one can generate it by the horizontal projections of finitely many source generators and their finitely many nonzero translation derivatives.

For a nonminimal invariant cluster, (12) and (19) imply

$$
\operatorname{depth}_{(y_i)}Q_{p,q}\ge1.
\tag{20}
$$

Consequently $P_{p,q}$ has depth at least one after localization at the ideal of its full diagonal, where the common coordinate is free. This is the step that excludes embedded diagonal strata; depth at the ideal of all positions alone would not state that conclusion.

## No embedded collision prime

Let $\mathfrak p=I_\rho$ be an associated prime from (10). At its generic point, distinct blocks of $\rho$ have distinct evaluation roots. Inverting all cross-block differences and applying polynomial Chinese remainder separates the current-action image into independent block actions. Therefore the source coinvariants factor as the tensor product of the modules (11), followed by that localization. This is the literal factorization of the full source module described in [the mixed depth proof](ward-native-mixed-source-depth-34.md#cluster-localization-removes-the-residual-support).

Every block must admit invariant tensors. Otherwise its localized coinvariant module, and hence $(P_s)_{\mathfrak p}$, is zero by Nakayama.

Suppose one block is nonminimal. By (20), its module has a regular element in its difference ideal after localization at the full diagonal. Tensoring over $\mathbb C$ with all other block modules preserves that regular element; further localization does as well. It belongs to $\mathfrak p$, so

$$
\operatorname{depth}(P_s)_{\mathfrak p}\ge1.
\tag{21}
$$

This contradicts the depth-zero characterization of an associated prime. Therefore every block of $\rho$ is minimal. We have proved

$$
\boxed{
\operatorname{Ass}(P_s)
\subseteq\{I_\pi:\pi\text{ is a minimal evaluation diagram}\}.
}
\tag{22}
$$

The diagrams in (22) are exactly the irreducible components of the support. In particular, (22) excludes all embedded associated primes even when those components have different dimensions.

## Generic block calculation and the embedding

At a generic point of one minimal diagram, Chinese remainder reduces the module to independent minimal blocks. Their current coinvariants are reduced diagonal rings.

For a mixed pair, the constant invariant is the evaluation tensor. The first traceless current forces the difference of its two positions to vanish, and no relation remains after they agree. Its module is $\mathbb C[z,w]/(z-w)$.

For a positive block of size $N$, the constant invariant is the alternating tensor. Apply $At$ to a pure tensor with $e_1,e_2$ in any chosen pair of positions and choose $A=\operatorname{diag}(1,-1,0,\ldots,0)$. Projection to the alternating singlet gives a nonzero multiple of the difference of those two positions. All differences therefore vanish in the coinvariant module. Conversely the alternating tensor survives when all positions agree. The module is exactly the reduced ring of that diagonal. The dual block is the same.

Thus (2) is an isomorphism at each minimal prime, including its local module structure, rather than only its residue-field dimension. Its kernel is a submodule of $P_s$, so its associated primes are among (22). But it vanishes after localization at every prime in (22). A nonzero finite module has an associated prime, hence the kernel is zero. This proves the normalization theorem.

## The first balance preserves the embedding

Let $C_s=\operatorname{coker}\iota_s$. The contraction and restriction maps in (2) commute with simultaneous translation. Hence $C_s$ inherits the locally nilpotent degree-minus-one connection $D_1$.

For $a\ne1$,

$$
[D_1,\ell_a]=1-a.
\tag{23}
$$

Multiplication by $\ell_a$ is injective on any of these modules. Indeed, if $\ell_a m=0$ and $k$ is largest with $D_1^km\ne0$, applying $D_1^{k+1}$ gives
$(k+1)(1-a)D_1^km=0$, a contradiction.

In particular, $\operatorname{Tor}_1^{R_s}(C_s,R_s/(\ell_a))=0$. Specializing the exact sequence for (2) proves

$$
\boxed{
M_r\hookrightarrow
\bigoplus_\pi B_\pi,\qquad
B_\pi=\mathbb C[L_\pi]/(\ell_a).
}
\tag{24}
$$

Every $B_\pi$ is a polynomial domain: the linear form $\ell_a$ is nonzero on $L_\pi$, as is also immediate from (23). This uses the complete conductor, and preserves the extension information inside its submodule $M_r$.

## Injectivity of the Bockstein

An element of $\operatorname{Ann}_{M_r}(v_b)$ has zero component in (24) wherever $v_b$ is nonzero, because $B_\pi$ is a domain. Conversely every element of $v_bM_r$ has zero component wherever $v_b$ vanishes identically. Therefore

$$
\operatorname{Ann}_{M_r}(v_b)\cap v_bM_r=0.
\tag{25}
$$

On every component where $v_b$ vanishes identically, $z$ is nonzero in $B_\pi$. To see all possibilities, use the independent block roots before the first balance.

* If $z,w$ lie in one block, that block must be their minimal mixed pair. Neither $x$ nor $y$ belongs to it. Resonance requires $b=1$, and $z$ remains its free root.
* If $z,w$ lie in different blocks, the only relation available between their roots is $y=ax$. Thus their blocks must be the two blocks containing $x,y$. The same ordering gives $b=a$; this requires $x,z$ in a positive alternating block and $y,w$ in a negative alternating block. The opposite ordering gives $b=a^{-1}$, with the crossed mixed pairs. In either ordering, $z$ is a nonzero scalar multiple of the free root $x$.

If $x,y$ were in one minimal block, it would be their mixed pair; neither new mark could belong to that occupied pair, and no additional resonance is possible. This proves the classification and nonvanishing of $z$ on every resonant domain.

It follows that multiplication by $z$ is injective on $\operatorname{Ann}_{M_r}(v_b)$. If $\beta_b(m)=0$, then $zm$ lies both in that annihilator and in $v_bM_r$. Equation (25) gives $zm=0$, hence $m=0$.

Finally, (6) lands in the actual bracket kernel, not merely in $M_r/v_bM_r$. This is the flat-target argument from [the canonical Bockstein note](ward-native-mixed-bockstein-34.md#canonical-map). Near a fixed $b_0$ with $ab_0\ne1$, the one-letter current theorem makes $T_b$ locally free degree by degree. The universal bracket $\Phi_b:M_r\to T_b$ kills $v_bM_r$. For $v_{b_0}m=0$,

$$
v_bm=-(b-b_0)zm.
$$

Torsion-freeness of $T_b$ in $b-b_0$ implies $\Phi_b(zm)=0$, and specialization proves $\beta_{b_0}(m)\in K_{b_0}$. The shift in (5) makes multiplication by $z$ degree preserving. This proves (6)–(7).

## Scope

The normalization theorem is an all-rank statement about pure-source current coinvariants. The comparison theorem is an all-rank, all-source statement about one $X$ letter and one $Y$ letter, including their mixed relation. It supplies the explicit injection requested by the batch-33 conductor criterion while retaining every endpoint and every current section.

For $N=1$, the current algebra is zero and the mixed coefficient is directly $h/(1-h)^{2r+2}$. No diagram-normalization theorem is needed there.

At the reciprocal speed $ab=1$, the module-theoretic injection into $M_r/v_bM_r$ still follows from (24)–(25), but the mixed target can have higher current homology. The identification with the full even group in (5) and the flat-target argument therefore require the stated exclusion.

More thermal letters impose more endpoint balances. The conductor cokernel after the first balance no longer retains the same translation argument, and the known generic odd classes remain an obstruction to full concentration. Neither (2) nor (7) proves a comparison in all mixed degrees or the fixed-radius normalized packet bound.
