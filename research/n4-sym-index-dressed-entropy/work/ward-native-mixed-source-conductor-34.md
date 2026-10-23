# Mixed source conductor and torsion support

Date: 2026-10-23. This note proves the four-endpoint support bound at arbitrary rank and develops the normalization/conductor mechanism, with a direct rank-two proof for every finite free-current source. The companion [all-rank normalization and mixed comparison theorem](ward-native-source-normalization-34.md) now proves the required normalization embedding and the canonical odd-to-even injection at every rank, including admissible resonant speeds. The local arguments and rank-two proof are retained below. These deductions concern the coefficient of $qu$, use the established current-source and one-flavor theorems, and await separate review.

## Source module and comparison

Let $V=\mathbb C^N$ and

$$
E_s=\mathbb C[z_1,\ldots,z_s,w_1,\ldots,w_s]
\otimes V^{\otimes s}\otimes(V^*)^{\otimes s},\qquad
P_s=H_0^{\mathrm{cur}}(E_s).
\tag{1}
$$

The notation $H_*^{\mathrm{cur}}$ denotes the positive special-linear current homology used in [the pure-source theorem](ward-native-pure-current-source-31.md). Every source coordinate has degree one. The constant scalar group acts trivially on $E_s$, so taking constant $GL_N$ invariants introduces no additional condition.

Set $s=r+2$ and distinguish two positive/negative endpoint pairs, written $(x,y)$ and $(z,w)$. Define

$$
\ell_a=y-ax,\qquad v_b=w-bz.
\tag{2}
$$

For $a\ne1$, pure-source concentration and the one-flavor theorem identify

$$
M_r=H_0^{\mathrm{cur}}(X_a\otimes E_{r+1})
\simeq P_s/\ell_aP_s.
\tag{3}
$$

The first relation is regular on $P_s$. The [exact mixed-source criterion](ward-native-mixed-pieri-conductor-33.md#exact-source-comparison-criterion) gives

$$
O_r=\operatorname{Ann}_{M_r}(v_b)(-1),\qquad
K_r=\ker\left(M_r/v_bM_r\twoheadrightarrow
T_r\right),
\quad
T_r=H_0^{\mathrm{cur}}(\Theta_{ab}\otimes E_r).
\tag{4}
$$

Here $O_r$ and $K_r$ are respectively the odd and even groups of the complete coefficient of $qu$, provided $ab\ne1$ and the bracket is onto. The sufficient condition

$$
\kappa\notin\{a^m:m\ge0\}
\tag{5}
$$

makes it onto, since $I\,t^0\otimes Z\,t^m$ brackets to $(a^m-\kappa)Z\,t^m$. A finite loop cutoff needs only the corresponding finite subset of exclusions.

Thus proving $v_b$ regular on $M_r$ proves positivity at this mixed bidegree. This statement concerns only the coefficient of $qu$; it makes no concentration claim for the full two-flavor complex.

## Current vector field

For a polynomial $f(T)$, simultaneous reparametrization acts on the source polynomial ring by

$$
D_f=\sum_i f(z_i)\partial_{z_i}
+\sum_j f(w_j)\partial_{w_j}.
\tag{6}
$$

It descends to $P_s$. Indeed, its commutator with the current action of $At^m$ is the action of $A\,m f(t)t^{m-1}$; constant-current terms are already killed in the coinvariant quotient. This proves stability of the defining relation submodule. Multiplication by a source polynomial times such an operator remains a connection for the corresponding polynomial vector field.

In particular $D_1$ is locally nilpotent on every graded module in question, and

$$
[D_1,\ell_a]=1-a.
\tag{7}
$$

An elementary consequence used below is that $\ell_a$ is injective on every bounded-below graded module carrying this degree-minus-one connection. If $\ell_a m=0$, choose the largest $k$ for which $D_1^km\ne0$. Applying $D_1^{k+1}$ gives
$(k+1)(1-a)D_1^km=0$, a contradiction.

For the quotient (3), take

$$
f_k(T)=(T-x)(T-ax)T^k,\qquad k\ge0.
\tag{8}
$$

Here the coefficients involving $x$ act by multiplication in the linear combination of operators (6). Since

$$
D_{f_k}\ell_a=f_k(y)-a f_k(x)
\in(\ell_a),
\tag{9}
$$

these connections descend to $M_r$.

## Associated-prime lemma

Let $R$ be a Noetherian algebra over a field of characteristic zero, $M$ a finite $R$-module, and $D$ a connection on $M$ for a derivation $\delta$ of $R$. Then every associated prime $\mathfrak p$ of $M$ is $\delta$-stable.

To prove this, localize at $\mathfrak p$ and put

$$
L=H^0_{\mathfrak pR_{\mathfrak p}}(M_{\mathfrak p}).
\tag{10}
$$

It is a nonzero finite-length module. The connection preserves $L$: if $\mathfrak p^n m=0$, applying the Leibniz rule to a product of $n+1$ elements of $\mathfrak p$ shows $\mathfrak p^{n+1}Dm=0$. Now suppose $f\in\mathfrak p$ but $\delta f\notin\mathfrak p$. The latter is a unit after localization. Choose the least $n$ with $f^nL=0$. Differentiating $f^nL=0$, and using $DL\subseteq L$, gives

$$
n f^{n-1}(\delta f)L=0,
\tag{11}
$$

contradicting the minimality of $n$. This proves the lemma, including embedded associated primes.

This argument is necessary: differentiating $v_bm=0$ only gives
$(D v_b)m=-v_bDm$. It does not show that $Dv_b$ annihilates each individual element of $\operatorname{Ann}(v_b)$.

## Four-endpoint support theorem

Assume

$$
a,b\ne0,\qquad a\ne1,\qquad b\notin\{1,a,a^{-1}\}.
\tag{12}
$$

Then, for every $N$ and $r$,

$$
\boxed{\quad
\operatorname{Supp}O_r\subseteq\{x=y=z=w=0\}.
\quad}
\tag{13}
$$

The other source coordinates remain unrestricted.

To prove it, let $\mathfrak p$ be an associated prime of $\operatorname{Ann}_{M_r}(v_b)$. It is an associated prime of $M_r$ and contains $v_b$. The preceding lemma applied to (8) implies that $D_{f_k}v_b\in\mathfrak p$. Work in the fraction field of the quotient by $\mathfrak p$, where $y=ax$ and $w=bz$. Write

$$
A=(bz-x)(bz-ax),\qquad B=(z-x)(z-ax).
\tag{14}
$$

The cases $k=0,1$ give

$$
A-bB=0,\qquad bzA-bzB=0.
\tag{15}
$$

Because $b\ne0,1$, these imply $zB=0$. If $z=0$, the first equation becomes $a(1-b)x^2=0$, so $x=0$. Otherwise $A=B=0$. Then $x\ne0$ and both $z,bz$ belong to $\{x,ax\}$, forcing $b\in\{1,a,a^{-1}\}$, contrary to (12). Therefore $x=z=0$ in every such associated prime. Equations (2) give $y=w=0$, proving (13).

Since the modules are finite, some power of the ideal of these four endpoints annihilates $O_r$. The theorem is a support statement, not a proof that this collision-supported module vanishes. It explains why a generic speed can remove the extended resonance components while leaving a potential infinitesimal obstruction at the origin of the four marked coordinates.

## Evaluation normalization

There is a natural finite collection of linear components for the support of $P_s$. A minimal invariant diagram partitions the $2s$ source labels into blocks of the following types:

* A pair containing one $V$ and one $V^*$, contracted by evaluation.
* A block of $N$ copies of $V$, contracted by the alternating tensor.
* A block of $N$ copies of $V^*$, contracted by the dual alternating tensor.

Let $\Lambda_D$ be the coordinate subspace on which all endpoint coordinates in each block agree, with independent coordinates for distinct blocks. The numbers of positive and negative alternating blocks agree because the full source is balanced. The tensor contraction therefore has trivial constant $GL_N$ weight. On $\Lambda_D$ it kills every special-linear current, giving a natural map

$$
\iota:P_s\longrightarrow
\mathcal N_s:=\bigoplus_D\mathbb C[\Lambda_D].
\tag{16}
$$

The support is the union of these components. To see this, specialize all source coordinates to a point. Polynomial interpolation makes the current algebra act as independent copies of $\mathfrak{sl}_N$ at the distinct evaluation values. Coinvariants factor over those evaluation clusters. The invariant tensor theorem says that a cluster invariant is generated by evaluation and alternating contractions; equivalently, each admissible cluster refines into blocks of the displayed types. Conversely each diagram supplies a nonzero invariant on its component.

At a generic point of a minimal component, its block evaluations are distinct. More than a fiber-dimension assertion is available here. Invert the resultants between the block polynomials $\prod_{i\in B}(T-\xi_i)$. The Chinese remainder theorem gives polynomials which act as one on one block and zero on every other block, so the current relations split into independent block relations over this localized source ring.

Each minimal block coinvariant is reduced. A mixed pair gives $\mathbb C[z,w]/(z-w)$. A pure $N$-fundamental block has only the alternating singlet; applying $At$ with $A$ diagonal and traceless to $e_1\otimes\cdots\otimes e_N$ gives every linear combination $\sum_i A_{ii}z_i$. These generate all coordinate differences, so its coinvariant module is $\mathbb C[z_1,\ldots,z_N]/(z_i-z_N)$. The dual block is identical. Consequently (16) is an isomorphism after localization at every minimal component, without an infinitesimal thickening there.

The local calculation confines any possible kernel to proper collision subspaces, including possible embedded torsion. The companion [source-normalization theorem](ward-native-source-normalization-34.md) rules out that kernel at every rank. Injectivity is stronger than identifying fibers at generic points; the reduced block calculation supplies the generic localization statement used both here and in that theorem.

## Conditional conductor theorem

Suppose (16) is injective. Then the first-cut module $M_r$ embeds into

$$
\mathcal N_s/\ell_a\mathcal N_s.
\tag{17}
$$

Indeed, the cokernel of (16) inherits the simultaneous translation connection $D_1$, since every diagram contraction and restriction is translation-equivariant. Equation (7) and local nilpotence make $\ell_a$ regular on this cokernel. Tensoring the exact sequence by the first-cut ring therefore introduces no left Tor term, proving (17).

On every minimal diagram, the two relations $\ell_a,v_b$ are independent under (12). The only potentially dependent arrangements of the four distinguished marks are:

* The old endpoints are paired together and the new endpoints are paired together: dependence would require $a=1$ or $b=1$.
* Each positive endpoint is paired with the other negative endpoint: dependence would require $ab=1$.
* The positive endpoints share an alternating block and the negative endpoints share another alternating block: dependence would require $a=b$.

If one or more distinguished marks belong to additional blocks, the corresponding independent block coordinate makes the two equations independent. Thus $v_b$ is regular on (17), and hence on its submodule $M_r$.

Consequently injectivity of the actual evaluation map (16), together with (12), implies

$$
O_r=0,
\tag{18}
$$

and the complete $qu$ coefficient is the Hilbert series of $K_r$ after choosing (5). This is a global conductor criterion. It retains the full source module, including sections which were off diagonal before further sources were added; it does not tensor the two-section vacuum conductor sequence through a source filtration.

The injectivity hypothesis in this criterion is now supplied at every rank by [the source-normalization theorem](ward-native-source-normalization-34.md), which retains the full current-pair depth argument. Individual Pieri-section freeness alone does not supply that conclusion. In particular, a section for a column partition of height less than $N$ can have a one-dimensional parameter ring, so depth two cannot be inferred by assigning that bound to every split section.

## Rank-two theorem

For $N=2$, the symplectic tensor identifies $V^*$ with $V$ as a current module. Hence

$$
E_s\simeq V[t]^{\otimes2s}
\tag{19}
$$

for the special-linear current problem. Apply [Feigin–Khoroshkin–Makedonskyi, Theorem 4.11 and Corollary 4.9(ii)](https://arxiv.org/pdf/1906.03290#page=22), in the parameter convention of [the current-source proof](ward-native-pure-current-source-31.md#tensor-source-theorem). Relative current homology kills every global Weyl section except the one with trivial $\mathfrak{sl}_2$ highest weight, namely $\lambda=(s,s)$. Its surviving module is

$$
P_s\simeq K_{(s,s)},
\tag{20}
$$

the corresponding global Kato module. It is free over $A_{(s,s)}$, a polynomial algebra in $s$ column-root elementary symmetric functions.

This also proves Cohen–Macaulayness over the full source-coordinate ring. The current Schur–Weyl central parameter map records two copies of every column root, so the power sums of $A_{(s,s)}$ are one half of the power sums of the $2s$ source coordinates acting on this module. Thus a polynomial system of parameters for $A_{(s,s)}$ acts through the source ring, and freeness provides a regular sequence of length $s$. The support has dimension $s$, as can also be seen directly below. Therefore $P_s$ is Cohen–Macaulay of dimension $s$ as a source-parameter module.

In rank two, all blocks in the minimal invariant diagrams have size two. Their support components are exactly the perfect-matching diagonals of the $2s$ labels. A specialized evaluation cluster has invariants precisely when its size is even; it then refines into a perfect matching. Every component has dimension $s$, and its generic invariant has dimension one.

Because $P_s$ is Cohen–Macaulay and equidimensional, it has no embedded associated primes. The map (16) is generically injective on every component, so its kernel is zero. This supplies a direct rank-two proof of the conductor hypothesis; the [companion theorem](ward-native-source-normalization-34.md) supplies it at arbitrary rank.

Equivalently, one can apply the same Cohen–Macaulay argument directly: the two endpoint equations in (2) have height two on every perfect-matching component under (12), so they form a regular sequence on $P_s$. This yields

$$
H_i^{\mathrm{cur}}(X_a\otimes Y_b\otimes E_r)=0
\qquad(i>0, N=2)
\tag{21}
$$

for every $r\ge0$ and the stated speeds. Choosing (5), the full mixed coefficient consequently satisfies

$$
\boxed{\quad
[qu]\mathcal F_{2,r}(q,h,u)
=\operatorname{Hilb}\ker\left(
P_{r+2}/(\ell_a,v_b)P_{r+2}
\twoheadrightarrow T_r\right)
\in\mathbb Z_{\ge0}[[h]].
\quad}
\tag{22}
$$

The corresponding injection $O_r\hookrightarrow K_r$ is the inclusion of the zero module. Numerical speeds and $\kappa$ change the realizing complex but not its Euler character, so this proves coefficient positivity at $qu$ for every finite rank-two source.

At the excluded equal-speed locus $a=b$, the two equations become dependent on matching components which pair the two positive marks and the two negative marks. This is exactly the component responsible for the nonzero vacuum odd module $L(-2)$ in [the batch-33 conductor calculation](ward-native-mixed-pieri-conductor-33.md#rank-two-odd-remainder). The normalization embedding also controls that resonance with arbitrary sources, as follows.

## Resonant comparison with every source

The [all-rank mixed comparison theorem](ward-native-source-normalization-34.md) extends the injection below to every rank under the same admissibility conditions. This section retains the direct rank-two proof through perfect-matching components.

Continue with $N=2$ and $s=r+2$. Assume only

$$
a,b\in\mathbb C^*,\qquad a\ne1,\qquad ab\ne1,
\tag{23}
$$

and choose $\kappa$ as in (5). Then the canonical map

$$
\boxed{\quad
\beta_b:O_r\longrightarrow K_r,\qquad
m\longmapsto-zm\pmod{v_bM_r}
\quad}
\tag{24}
$$

is an injective graded map for every $r$. It is linear over the remaining source-parameter algebra. In particular, the complete Euler coefficient is the Hilbert series of the actual comparison quotient

$$
[qu]\mathcal F_{2,r}
=\operatorname{Hilb}\bigl(K_r/\beta_bO_r\bigr).
\tag{25}
$$

Unlike the generic-speed argument, this includes nonzero odd groups at $b=1$ and $b=a$ whenever those parameters satisfy (23).

To prove the assertion, use the established embedding (17):

$$
M_r\hookrightarrow
\bigoplus_D B_D,
\qquad
B_D=\mathbb C[\Lambda_D]/(\ell_a).
\tag{26}
$$

Every $B_D$ is a polynomial domain. Indeed, $\ell_a$ is a nonzero linear form on each matching component, since simultaneous translation sends it to $1-a$. This embedding preserves the actual module and its extension maps; it does not replace it by a direct sum.

For any $b$, an element of $\operatorname{Ann}_{M_r}(v_b)$ has zero coordinate on every component where $v_b$ is nonzero. Conversely every element of $v_bM_r$ has zero coordinate on each component where $v_b$ vanishes identically. Therefore

$$
\operatorname{Ann}_{M_r}(v_b)\cap v_bM_r=0.
\tag{27}
$$

The resonant components of (26) are precisely the following:

| Speed | Required distinguished matching | Restriction of the new coordinate |
| --- | --- | --- |
| $b=1$ | $\{z,w\}$ is one pair | $z$ is a free block coordinate |
| $b=a$ | $\{x,z\}$ and $\{y,w\}$ are pairs | $z=x$, with $x$ free after $y=ax$ |
| $b=a^{-1}$ | $\{x,w\}$ and $\{y,z\}$ are pairs | $z=ax$, with $x$ free after $y=ax$ |

Other distinguished labels may be paired with the remaining source labels, but that cannot create another dependence of the two endpoint forms. In every displayed case $z$ is nonzero in the corresponding domain. Consequently multiplication by $z$ is injective on $\operatorname{Ann}_{M_r}(v_b)$. If $\beta_b(m)=0$, then $zm\in v_bM_r$ and also $zm\in\operatorname{Ann}(v_b)$. Equation (27) gives $zm=0$, and then $m=0$. This proves injectivity into $M_r/v_bM_r$.

For completeness, the first-cut components also remain distinct. Two distinct matching planes intersect in dimension at most $s-1$. Their intersection is stable under simultaneous translation, so $\ell_a$ is not identically zero on it. Intersecting once more with $\ell_a=0$ therefore gives dimension at most $s-2$, whereas each cut plane has dimension $s-1$. No two cut components merge. This observation is compatible with (26), although the injectivity argument only needs the embedding into the cut domains.

It remains to verify that (24) lands in the bracket kernel. Vary $b$ near a chosen $b_0$ satisfying $ab_0\ne1$, while keeping $a,\kappa$ fixed. The mixed-sector current homology is concentrated in degree zero throughout this neighborhood by the one-flavor theorem. In every finite loop degree its degree-zero homology family $T_b$ is therefore locally free over the parameter $b-b_0$. Let $\phi_b:M_r\to T_b$ be the bracket map; it satisfies

$$
\phi_b(v_bm)=0\qquad(m\in M_r).
\tag{28}
$$

If $v_{b_0}m=0$, then $v_bm=-(b-b_0)zm$. Since $T_b$ has no $(b-b_0)$-torsion, equation (28) implies $\phi_b(zm)=0$, and specialization gives $\phi_{b_0}(zm)=0$. Thus (24) lands in $K_r$. The degree shift in $O_r=\operatorname{Ann}(v_b)(-1)$ exactly compensates for multiplication by $z$.

At $b=a^{-1}$ the algebraic map into $M_r/v_bM_r$ remains injective, but the mixed sector has speed $ab=1$. Its current concentration and the required flatness of $T_b$ no longer follow. Accordingly (24) as a map into the full-complex even group is asserted only under (23); the reciprocal-speed case requires the additional mixed-sector homology to be retained.

When $r=0$ and $b=a$, formula (24) reproduces the concrete injection $L(-2)\hookrightarrow L$ by a nonzero multiple of $t^2$ from the previous batch. The argument above proves its extension to every free-current source without discarding the revived off-diagonal Pieri sections.
