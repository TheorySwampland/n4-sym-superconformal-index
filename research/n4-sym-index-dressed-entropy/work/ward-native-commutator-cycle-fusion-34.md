# Commutator-cycle fusion on the separated-root diagram

Date: 2026-10-23. The first balanced two-flavor cycle in the rank-two matching diagram has a concrete fusion comparison. Away from the collision of its evaluation roots, the cycle row is the super-exterior square of the two-path relation $d\Theta=XY-\kappa YX$. Its four-term complex is acyclic, and an explicit odd-to-even isomorphism preserves $q,u,h$. This is a calculation on the separated-root normalization diagram. It does not establish extension through the actual current-source conductor at the origin, and therefore does not prove a new full-packet positivity statement. The local derivation is new and awaits separate review.

## Balanced square

For $N=2$, the pure-source parameter module is the global Kato rectangle module supported on perfect-matching diagonals, as established in [the mixed-source conductor note](ward-native-mixed-source-conductor-34.md#rank-two-theorem). Its normalization components have one coordinate for each matched pair. A thermal endpoint relation joins two such coordinates by a weighted linear equation.

Take two $X$ edges of weight $a$ and two $Y$ edges of weight $b$. The first balanced cycle involving both colors has four root coordinates

$$
t,\qquad at,\qquad bt,\qquad abt.
\tag{1}
$$

Its two directed paths from $t$ to $abt$ are

$$
A=X_1Y_1,\qquad B=Y_2X_2.
\tag{2}
$$

Traversing $A$ forward and $B$ backward gives the word
$a b a^{-1}b^{-1}$. The product of its weights is one for independent nonresonant $a,b$; this cycle is not a parameter-resonance artifact.

Assume $1,a,b,ab$ are distinct and localize at $t\ne0$. The four evaluation clusters are then distinct. Polynomial interpolation splits the current algebra into its actions on the individual clusters. On a matching component, an internal mixed pair contributes its one-dimensional evaluation contraction, while the two outer same-sign pairs contribute the rank-two alternating contractions. Thus each path in (2) behaves as one effective edge between the outer clusters. This is the setting in which the following fusion map is computed.

## Root Koszul map

Let $u,v,w$ denote the roots along an $X$-then-$Y$ path. Its endpoint equations are

$$
\ell_X=v-au,\qquad \ell_Y=w-bv.
$$

The fused edge of weight $ab$ has equation

$$
\ell_\Theta=w-abu=\ell_Y+b\ell_X.
\tag{3}
$$

Consequently the map of root Koszul complexes sends its degree-one generator to

$$
e_\Theta\longmapsto e_Y+b e_X.
\tag{4}
$$

Contracting the regular equation $\ell_X$ gives the inverse identification on the remaining complex. The $Y$-then-$X$ path uses the analogous formula with $a$ and $b$ interchanged. Both transformations are homogeneous in loop degree: every displayed equation and Koszul generator has degree one.

Matrix multiplication contracts the internal evaluation pair. For the two paths, the full mixed differential is therefore

$$
d\vartheta=A-\kappa B,
\tag{5}
$$

after choosing the nonzero evaluation contractions consistently. Here $\vartheta$ denotes the fused odd edge, of weight $qu$, and is not an additional source variable. The paths $A,B$ have the same weight $qu$. Formula (5) is the restriction of the native relation $d\Theta=XY-\kappa YX$, not an independently chosen graph differential.

For a balanced cycle, the root Koszul homology has one degree-one class, represented by the dependence among its edge equations. Exchanging the two paths reverses that orientation class. This sign must be retained when identical thermal letters are symmetrized.

More explicitly, use root variables $r_0,r_A,r_B,r_2$ for the square. The two expressions for $r_2-ab r_0$ are

$$
\ell_{Y_1}+b\ell_{X_1}
=\ell_{X_2}+a\ell_{Y_2}.
$$

Its oriented Koszul cycle is therefore

$$
\psi_{AB}=e_{Y_1}+b e_{X_1}-e_{X_2}-a e_{Y_2}.
\tag{5a}
$$

Fusing $A$ sends this to $e_\vartheta-e_{X_2}-a e_{Y_2}$, and fusing $B$ sends it to $e_{Y_1}+b e_{X_1}-e_\vartheta$. These are nonzero triangle cycles, with opposite orientation conventions. Fusing the remaining two-edge path in either triangle sends its cycle to $e_{\vartheta_1}-e_{\vartheta_2}$. The latter is antisymmetric under exchange of the fused edges; combining it with their odd coefficient sign gives a nonzero class after projection. Thus the maps on the cycle row are actual nonzero root-Koszul fusion maps, rather than an inference from Euler dimensions.

The other two possible $X,Y$ pairings in the square do not contribute on the separated locus: the restrictions required by either matrix product force one of $a=1$, $b=1$, $ab=1$, or $t=0$. The two surviving contractions are exactly those in (5).

## Orientation and the four-term row

Let

$$
P=\left(\mathbb C\vartheta
\xrightarrow{\ A-\kappa B\ }
\mathbb CA\oplus\mathbb CB\right)
\tag{6}
$$

with $A,B$ in even degree zero and $\vartheta$ in odd degree one. The oriented cycle construction gives the super-exterior square of this two-path complex:

$$
0\longrightarrow\mathbb C\frac{\vartheta^2}{2}
\xrightarrow{\ d_2\ }
\mathbb C(\vartheta\wedge A)\oplus
\mathbb C(\vartheta\wedge B)
\xrightarrow{\ d_1\ }
\mathbb C(A\wedge B)
\longrightarrow0.
\tag{7}
$$

The signs can also be read directly from the matching diagram. Two identical $XY$ paths, or two identical $YX$ paths, have an orientation-reversing exchange. The $X$ and $Y$ coefficients are symmetric, so those cycle terms vanish. A mixed pair $A,B$ survives. With one fused odd edge, both $\vartheta A$ and $\vartheta B$ survive. With two fused odd edges, the exchange sign of the odd coefficients cancels the orientation sign, so the last term is symmetric in the fused edge. This explains all four dimensions in (7).

Extending (5) by the graded Leibniz rule gives

$$
d_2=\begin{pmatrix}-1\\\kappa\end{pmatrix},
\qquad
d_1=\begin{pmatrix}\kappa&1\end{pmatrix}.
\tag{8}
$$

Their product is zero. The first map is injective, the second is onto, and their middle kernel and image agree. Thus (7) is acyclic over $\mathbb C[t]$, and also after $t$ is inverted. The cycle's current-homological degree adds one to total parity. Hence its two end terms are odd and its middle term is even.

An explicit comparison of those parity spaces is

$$
\begin{aligned}
A\wedge B&\longmapsto\vartheta\wedge B,\\
\frac{\vartheta^2}{2}&\longmapsto
-\vartheta\wedge A+\kappa\vartheta\wedge B.
\end{aligned}
\tag{9}
$$

Its matrix has determinant one. All four generators have thermal weight $q^2u^2$ and the same loop shift from the oriented current cycle. Multiplying by a common power of the root coordinate preserves the comparison. Equation (4) shows explicitly why fusing an edge does not change this loop shift.

Thus the normalized cycle row admits a concrete comparison of its odd and even terms. The construction uses the $\Theta$ fusion differential and applies at independent generic speeds; it is different from a Bockstein supported on $a=b$.

## Conductor boundary

The identification with the actual current-source diagram above is asserted on the separated evaluation locus. At $t=0$, all four roots in (1) collide, and the Chinese-remainder splitting is unavailable. The source module there need not be the direct sum of its matching normalizations. Its conductor can impose different vanishing orders on the square, triangle, and doubled-edge terms.

Although the abstract maps (8) are polynomial and exact, this does not prove that they preserve those actual conductor submodules or that their restrictions remain exact. Inverting $t$ also destroys the bounded-below loop grading needed for a formal Hilbert-series positivity argument. The unproved global step is therefore precise: identify the conductor lattices in the four terms of (7) and prove that (9), or another homogeneous comparison, sends the actual odd lattice into the actual even lattice.

The persistent generic odd classes from [the coupled obstruction](ward-native-coupled-current-odd-obstruction-32.md) are not contradicted by this local cancellation. That theorem detects a derived contribution using a finite source; it does not identify that class with the separated-root cycle treated here. Neither the present calculation nor parameter-torsion Bocksteins compare its generic odd and even groups.
