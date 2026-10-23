# Mixed source depth and complete first comparison

Date: 2026-10-23. The full coefficient of $qu$ has a positive Hilbert-series realization for every finite rank and every paired free source. The proof retains the complete current module before the two endpoint balances. It excludes the residual annihilator from [the mixed conductor criterion](ward-native-mixed-pieri-conductor-33.md#exact-source-comparison-criterion) by a local depth argument, including the off-diagonal Weyl sections which can return after adding sources. This is a theorem for the complete $qu$ coefficient. It does not assert even concentration of the full two-flavor complex.

## Statement

Let $X_a,Y_b,\Theta_{ab}$ and $E_r$ be the current modules of the [skew-current construction](ward-native-skew-current-complex-31.md). Assume

$$
a\in\mathbb C^\times\setminus\{1\},
\qquad
b\in\mathbb C^\times\setminus\{1,a,a^{-1}\}.
\tag{1}
$$

Then, for every $N\ge2$ and $r\ge0$,

$$
\boxed{
H_i^{\rm cur}(X_a\otimes Y_b\otimes E_r)=0
\qquad(i>0).
}
\tag{2}
$$

Here $H^{\rm cur}$ is relative $\mathfrak{sl}_N[t]$ homology relative to constant $\mathfrak{sl}_N$. The original balanced modules have trivial constant scalar action, so this is the constant-$GL_N$ convention of the packet.

Choose also

$$
\kappa\notin\{a^m:m\ge0\}.
\tag{3}
$$

The bracket $X_a\otimes Y_b\to\Theta_{ab}$ is then surjective, since $I_0\otimes Z_m$ maps to $(a^m-\kappa)Z_m$. At any fixed loop cutoff, only finitely many exclusions in (3) are needed. Because $ab\ne1$, the one-letter theorem applies to $\Theta_{ab}\otimes E_r$. Taking current homology and retaining the mixed bracket therefore realizes the entire coefficient as

$$
\boxed{
[qu]\mathcal F_{N,r}(q,h,u)
=\operatorname{Hilb}\ker\left[
H_0^{\rm cur}(X_a\otimes Y_b\otimes E_r)
\twoheadrightarrow H_0^{\rm cur}(\Theta_{ab}\otimes E_r)
\right]
\in\mathbb Z_{\ge0}[[h]].
}
\tag{4}
$$

The kernel is a module over all remaining source-position polynomials. For $N=1$ the current algebra vanishes, and the same bracket argument proves (4) directly; explicitly the coefficient is $h/(1-h)^{2r+2}$.

## Pure-source cluster module

For arbitrary nonnegative $p,q$, define the unbalanced special-linear source

$$
P_{p,q}
=H_0^{\rm cur}\!\left(
\mathbb C[z_1,\ldots,z_p,w_1,\ldots,w_q]
\otimes V^{\otimes p}\otimes(V^*)^{\otimes q}
\right),
\tag{5}
$$

and let $S_{p,q}$ be its source polynomial ring. All position variables have degree one. No constant-$GL_N$ scalar projection is taken separately on an individual unbalanced cluster. Such clusters can carry determinant charges; only the complete source is balanced.

The current Schur–Weyl filtrations on the two tensor sides, together with the [global Weyl pair lemma](ward-native-pure-current-source-31.md), show that every higher current group in (5) vanishes. Its degree-zero module has a finite filtration preserved by $S_{p,q}$. The matching sections have labels

$$
\lambda\vdash p,\qquad \mu\vdash q,\qquad
\bar\lambda=\bar\mu,
\tag{6}
$$

with at most $N$ rows. Thus $\lambda-\mu=c(1^N)$ for an integer $c$. Nonmatching sections contribute no homology. This statement uses the full bimodule filtration of [Feigin–Khoroshkin–Makedonskyi, Theorem 4.11](https://arxiv.org/pdf/1906.03290#page=22), not a filtration obtained after discarding off-diagonal pairs in a smaller source problem.

Write $K_\lambda,K_\mu$ for the global Kato multiplicity modules. Each is finite free over its colored-root parameter algebra. After current pairing, a matching section is finite free over

$$
Q_{\lambda\mu}
=A_{\bar\lambda}\otimes D_{\lambda_N}\otimes D_{\mu_N},
\qquad
\dim Q_{\lambda\mu}=\lambda_1+\mu_N.
\tag{7}
$$

The two determinant lists remain independent. The freeness follows by tensoring $K_\lambda$ and $K_\mu$ over their separate parameter algebras with (7).

Each section is Cohen–Macaulay as an $S_{p,q}$-module of the dimension in (7). Here is the necessary source-ring justification. The source symmetric centers record the complete eigenvalue lists; a colored root of height $j$ occurs $j$ times in that list. Every colored root is integral over the corresponding symmetric center because it is a root of the monic total-eigenvalue polynomial. Hence $Q_{\lambda\mu}$ is finite over the image of the source symmetric centers. Choose a homogeneous Noether normalization in that image. Its parameters form a system of parameters in the polynomial ring $Q_{\lambda\mu}$, hence a regular sequence there and on every finite free $Q_{\lambda\mu}$-module. This proves the asserted depth over $S_{p,q}$, rather than inferring source flatness merely from freeness over an unrelated parameter ring.

## Depth at a zero cluster

**Lemma.** If $p,q\ge2$, then either $P_{p,q}=0$ or

$$
\operatorname{depth}_{S_{p,q,+}}P_{p,q}\ge2.
\tag{8}
$$

**Proof.** First suppose (6) can hold. If $p\ne q$, interchange the two sides if necessary so that $\lambda=\mu+c(1^N)$ with $c\ge1$. Since $q\ge2$, every matching section has

$$
\lambda_1+\mu_N=\mu_1+\mu_N+c\ge2.
\tag{9}
$$

If $p=q=m\ge N$, a matching section has $\lambda=\mu$. The only way $\lambda_1+\lambda_N$ could equal one would be a column of length less than $N$, contradicting $m\ge N$. Thus every section again has depth at least two. The depth lemma applied to the finite current-pair filtration proves (8) in both cases. If there are no matching labels, the module is zero.

It remains to treat $p=q=m<N$. In this stable range there is an explicit matching decomposition

$$
P_{m,m}\cong
\bigoplus_{\sigma\in S_m}
S_{m,m}/(w_j-z_{\sigma(j)}:1\le j\le m).
\tag{10}
$$

For the map, restrict the coordinates to the indicated matching diagonal and contract each paired $V\otimes V^*$ to its invariant line. Every current action is killed, so the map descends from the coinvariants. On the degree-zero permutation tensors the matrix of all contractions is the Gram matrix

$$
G_{\sigma\tau}=N^{\#\operatorname{cycles}(\sigma^{-1}\tau)}.
\tag{11}
$$

It is invertible for $N\ge m$ by the faithful Schur–Weyl pairing. Thus degree-zero vectors already isolate each summand in (10), and multiplication by the positive-position variables proves surjectivity. For $N>m$, the finite Whittaker Gram pairing equals its stable value, giving

$$
\operatorname{Hilb}P_{m,m}=\frac{m!}{(1-h)^m}.
\tag{12}
$$

For example, this is the stable power-sum norm $m!(1-h)^m$ divided by the source factor $(1-h)^{2m}$; it is the same pure-source normalization used in [the current source theorem](ward-native-pure-current-source-31.md). The target of (10) has exactly (12), so the graded surjection is an isomorphism. Each summand has depth $m\ge2$. This completes the lemma. $\square$

In particular, there are two elements in the ideal of all zero-cluster positions forming a regular sequence on its nonzero module. This is a local depth statement about the complete module. It does not claim that every already-balanced Pieri section has depth two.

## First balance and derivation connection

Set $s=r+2$ and $P=P_{s,s}$. Denote the two distinguished positive-negative pairs by $(x,y)$ and $(z,w)$. Introduce

$$
\ell=y-ax,
\qquad M=P/\ell P,
\qquad v=w-bz.
\tag{13}
$$

The simultaneous translation derivation $D_0=\sum\partial_{z_i}+\sum\partial_{w_j}$ descends to $P$, is locally nilpotent, and satisfies $[D_0,\ell]=1-a$. The [one-letter argument](ward-native-current-howe-contraction-32.md#one-matter-letter-with-arbitrary-source) therefore makes $\ell$ regular on $P$ and identifies

$$
M=H_0^{\rm cur}(X_a\otimes E_{r+1}).
\tag{14}
$$

The second balance gives

$$
H_1^{\rm cur}(X_a\otimes Y_b\otimes E_r)
=\operatorname{Ann}_M(v)(-1),
\tag{15}
$$

with $H_0=M/vM$ and no higher groups. Thus proving (2) reduces to regularity of $v$ on the actual extension module $M$.

For every polynomial $f(T)$, the source vector field

$$
D_f=\sum_i f(z_i)\partial_{z_i}
+\sum_j f(w_j)\partial_{w_j}
\tag{16}
$$

descends to $P$. Polynomial source-dependent coefficients in $f$ are allowed: they commute with the current action. The commutator with a current is a polynomial linear combination of current actions, so the current-image submodule is preserved.

Put $Q(T)=(T-x)(T-ax)$. The two fields $D_Q,D_{TQ}$ preserve the ideal $(\ell)$ and hence give derivation connections on $M$. If $\mathfrak p$ is an associated prime of $M$ containing $v$, it is stable under both fields.

For clarity, the associated-prime assertion uses characteristic zero and finite generation, not the invalid inference that $vm=0$ forces $(D_fv)m=0$. Localize a finite module with connection at an associated prime and take its nonzero finite-length maximal-ideal torsion submodule $L$. Leibniz shows that the connection preserves $L$. If $f$ belongs to that prime but $Df$ is a unit, differentiate $f^nL=0$ for the least such $n$; this gives $n f^{n-1}(Df)L=0$, a contradiction. Thus every associated prime is derivation-stable.

In the residue field of $\mathfrak p$, write $w=bz$. Stability gives

$$
Q(bz)-bQ(z)=0,
\qquad bzQ(bz)-bzQ(z)=0.
\tag{17}
$$

If $z\ne0$, conditions $b\ne0,1$ imply $Q(z)=Q(bz)=0$. Then the two distinct roots $z,bz$ must be $x,ax$, forcing $b=a$ or $b=a^{-1}$. Both are excluded by (1). Hence $z=w=0$. The first equation of (17) becomes $(1-b)ax^2=0$, so $x=y=0$ as well. We have proved

$$
\mathfrak p\in\operatorname{Ass}(M),\ v\in\mathfrak p
\quad\Longrightarrow\quad
x,y,z,w\in\mathfrak p.
\tag{18}
$$

## Cluster localization removes the residual support

Suppose, for contradiction, that the annihilator in (15) is nonzero. Choose an associated prime $\mathfrak p$ of that submodule. It is also associated to $M$, contains $v$, and therefore contains all four distinguished marks by (18).

Let $J$ consist of every source-position variable which belongs to $\mathfrak p$. It contains at least two positive and two negative positions. Every difference between a position in $J$ and a position outside $J$ is a unit after localization at $\mathfrak p$.

This gives a literal factorization of the source coinvariant module. Indeed, over the ring obtained by inverting those cross differences, the two polynomials

$$
P_J(T)=\prod_{\alpha\in J}(T-\alpha),
\qquad
P_{J^c}(T)=\prod_{\beta\notin J}(T-\beta)
\tag{19}
$$

are coprime. Polynomial Chinese remainder separates the evaluation-current image into its two cluster current images. Quotienting the tensor source by these images gives

$$
P\big|_{\rm separated}
\cong
\left(P_{p_J,q_J}\otimes_{\mathbb C}P_{p_{J^c},q_{J^c}}\right)
\big|_{\rm separated}.
\tag{20}
$$

The second factor can itself contain any number of other clusters; its structure is not needed. Equation (20) is an equality of current coinvariant modules, before imposing either distinguished line. It is not a tensor rule for coinvariants after a smaller vacuum pairing.

The zero cluster satisfies $p_J,q_J\ge2$. By (8), its nonzero module has a regular sequence of length two in the ideal generated by its position variables. Tensoring over $\mathbb C$ with the other cluster module preserves this sequence, as does localization. Both elements belong to $\mathfrak p$. Consequently

$$
\operatorname{depth}P_{\mathfrak p}\ge2.
\tag{21}
$$

The first line $\ell$ is regular and belongs to $\mathfrak p$. Therefore

$$
\operatorname{depth}M_{\mathfrak p}
=\operatorname{depth}P_{\mathfrak p}-1\ge1.
\tag{22}
$$

This contradicts $\mathfrak p\in\operatorname{Ass}(M)$, which requires depth zero. Thus $\operatorname{Ann}_M(v)=0$. Equations (15) and (3) now prove (2) and (4).

## Scope of the comparison

In the notation of the batch-33 criterion,

$$
O_r=\operatorname{Ann}_{M_r}(w-bz)(-1)=0,
\qquad
K_r=\ker(M_r/(w-bz)M_r\to T_r)
\tag{23}
$$

at the parameter choices (1)–(3), for every rank and source. The required complete comparison is therefore realized by the genuine kernel $K_r$, with no residual odd module at this bidegree. At equal speeds the rank-two odd module from [the conductor note](ward-native-mixed-pieri-conductor-33.md#rank-two-odd-remainder) remains, and its separate multiplication-by-$t^2$ comparison is still needed in that special fiber.

The proof does not require an embedding of every higher-rank pure-source module into its component normalization. It uses only the stable matching normalization when the zero cluster has size below rank, and the complete Kato-pair depth estimate in the remaining cases. The full off-diagonal source information is retained throughout (5)–(20). The subsequent [all-rank source normalization theorem](ward-native-source-normalization-34.md) supplies the stronger global embedding and extends the resonant odd-to-even Bockstein comparison to every rank and source.

Higher mixed degrees contain more endpoint balances and more relation terms. The depth-two argument cannot simply be iterated: [the coupled odd-homology obstruction](ward-native-coupled-current-odd-obstruction-32.md) still applies to the complete family. Thus (4) is a complete mixed-coefficient theorem and a concrete instance of the requested Euler comparison, not a proof of the full generic positivity conjecture.
