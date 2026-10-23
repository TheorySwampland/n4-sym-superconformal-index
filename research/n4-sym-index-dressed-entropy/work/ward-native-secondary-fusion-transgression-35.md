# Exact secondary fusion through the collision

Date: 2026-10-23. The rank-two vacuum complex has a nonzero higher fusion differential in tridegree $q^2u^2h^2$. An odd current-cohomology class from two mixed letters maps to an even class in the four-matter sector, after a current homotopy through the intermediate sector. The calculation is over exact rational numbers at $(a,b,\kappa)=(2,3,5)$ and therefore also establishes the mechanism on a nonempty generic parameter open set. It supplies a genuine cancellation in the complete complex at the collision, beyond the separated-root cycle comparison of batch 34. It does not prove positivity of the whole $q^2u^2$ coefficient or compare the persistent full odd cohomology from batch 32. The derivation and finite certificate are new and await separate review.

## Differential convention

Use the cochain convention of [the skew-current model](ward-native-skew-current-complex-31.md). The even matrices $X_n,Y_n$ have weights $qh^n,uh^n$; the odd matrix $\Theta_n$ has weight $quh^n$; and the positive-current ghost $c_m$ is odd and traceless, of weight $h^m$. Write

$$
d=d_{\rm cur}+d_K,
\qquad d_{\rm cur}d_K+d_Kd_{\rm cur}=0.
\tag{1}
$$

The current differential raises current-cochain degree by one and preserves the number of $\Theta$ letters. The mixed differential lowers that number by one and is determined by

$$
d_K\Theta_n=\sum_{i+j=n}
\bigl(a^jX_iY_j-\kappa b^jY_iX_j\bigr),
\qquad d_KX=d_KY=d_Kc=0.
\tag{2}
$$

Total cohomological degree is current degree minus the number of $\Theta$ letters. The $q^2u^2$ coefficient contains the three matter sectors

$$
A=\operatorname{Sym}^2X\otimes\operatorname{Sym}^2Y,
\qquad B=X\otimes Y\otimes\Theta,
\qquad C=\Lambda^2\Theta.
\tag{3}
$$

The first-page mixed maps on current cohomology run $C\to B\to A$. Dualizing gives the reverse arrows in the current-homology convention.

## Odd class and exact rank certificate

Put $s=ab$. A current-closed expression, verified as a symbolic identity for $s\ne\pm1$, is

$$
x_s=
\frac{\operatorname{tr}\Theta_0\,\operatorname{tr}(c_1\Theta_1)}{1+s}
-\frac{s\,\operatorname{tr}\Theta_1\,\operatorname{tr}(c_1\Theta_0)}{s-1}
+\operatorname{tr}(c_1\Theta_0\Theta_1).
\tag{4}
$$

It lies in sector $C$, current degree one, and total degree $-1$. At $s=6$ it is a nonboundary and spans the one-dimensional current cohomology in that degree.

The [exact script](ward_native_secondary_fusion_35.py) constructs trace bases and uses integer differential matrices followed by rational row reduction. It shares only the matrix and Grassmann-sign convention with the earlier finite-complex script: its two modular arithmetic entry points are replaced before the differential is constructed. The final certificate uses no modular rank inference.

At $(a,b,\kappa)=(2,3,5)$ and loop degree two, the relevant exact dimensions and ranks are

| Current sector | Chain dimensions in degrees $0,1,2$ | Differential ranks | Degree-one cohomology |
|---|---:|---:|---:|
| $C=\Lambda^2\Theta$ | $2,5,2$ | $2,2$ | $1$ |
| $B=X\otimes Y\otimes\Theta$ | $30,36,9$ | $27,9$ | $0$ |

For the bottom sector, the degree-one closed space has dimension three and the boundary space has dimension two. The expression $x=x_6$ is checked to increase the boundary-space rank, proving that it represents the nonzero class. For the middle sector, the ranks $27+9=36$ prove exactness at current degree one.

The trace basis of the middle sector in current degree zero consists, for every $i+j+k=2$, of

$$
\begin{gathered}
\operatorname{tr}X_i\operatorname{tr}Y_j\operatorname{tr}\Theta_k,
\quad\operatorname{tr}(X_iY_j)\operatorname{tr}\Theta_k,
\quad\operatorname{tr}(X_i\Theta_k)\operatorname{tr}Y_j,\\
\operatorname{tr}(Y_j\Theta_k)\operatorname{tr}X_i,
\quad\operatorname{tr}(X_iY_j\Theta_k).
\end{gathered}
\tag{5}
$$

There are six mode triples and five invariants for each. In current degree one there are four mode patterns and nine multilinear trace invariants for each. These dimensions follow from the rank-two trace identity; the script constructs the bases by exact elimination among all cycle-contraction traces.

## Nonzero higher differential

Since $H^1_{\rm cur}(B)=0$, the closed element $d_Kx$ has a current homotopy. Exact rational linear algebra gives $y\in B$ of current degree zero satisfying

$$
d_{\rm cur}y=d_Kx.
\tag{6}
$$

All 27 nonzero coefficients of $y$ in the explicitly labeled basis (5) are saved in [the exact JSON certificate](ward-native-secondary-fusion-exact-35.json). This records the complete element, not just the rank or existence of a solution.

Set

$$
z=d_Ky\in A.
\tag{7}
$$

The script verifies $d_{\rm cur}z=0$ exactly. More strongly, $z$ is nonzero modulo the first-page mixed image. The closed degree-zero subspace in $B$ has dimension three; its image under $d_K$ has rank three. Adjoining $z$ increases that rank to four. There is no incoming current boundary in current degree zero, so this is precisely the required independence in

$$
H^0_{\rm cur}(A)\big/
d_KH^0_{\rm cur}(B).
\tag{8}
$$

Consequently the higher differential represented by

$$
\boxed{\qquad d_2[x]=\pm[z]\ne0\qquad}
\tag{9}
$$

is injective on the odd line. The overall sign depends only on the spectral-sequence convention. At the chain level there is no sign ambiguity:

$$
\boxed{\qquad d(x-y)=-z,\qquad dz=0.\qquad}
\tag{10}
$$

Thus the complete complex contains an explicit two-term cancellation pair, both elements of weight $q^2u^2h^2$, in total degrees $-1$ and zero. In the dual homological convention, (9) is the incoming differential from an even degree-zero current class to the odd class of $\Lambda^2\Theta$.

This is exactly the additional information absent from the separated-root calculation. The isolated current-degree-one row has an odd bottom class at loop degree two while its intermediate current cohomology is zero. A degree-preserving comparison inside that row cannot remove the class. Equation (10) instead uses the current-degree-zero row through the homotopy (6). It is defined on the original matrix complex and requires neither inversion of the root coordinate nor passage to its normalization.

## Generic parameter inference

Every chain space used here is finite in the fixed tridegree, with a basis independent of $a,b,\kappa$. Its differential matrices are polynomial in those parameters. The exact nonzero minors and the chosen linear-system pivots remain nonzero on a Zariski-open neighborhood of $(2,3,5)$. On this open set the relevant current-cohomology dimensions are constant, the homotopy can be chosen rationally in the parameters, and the rank increase from three to four persists.

Therefore the nonzero higher fusion mechanism is generic, not a jump class supported on an equal-speed parameter locus. This statement does not identify it with the persistent full cohomology of the batch-32 obstruction: the class in (4) is present on an intermediate current page and is removed in the complete complex.

The certificate can be reproduced by

```sh
uv run --with sympy research/n4-sym-index-dressed-entropy/work/ward_native_secondary_fusion_35.py
```

The earlier modular sector diagnostic is retained separately in [the sector script](ward_native_cycle_fusion_35.py) and its [degree-one](ward-native-cycle-fusion-h1-35.json) and [degree-two](ward-native-cycle-fusion-h2-35.json) outputs. It located the relevant row; the assertions in this note use the rational certificate above.

## Source-conductor input

A separate structural observation used in [the symmetric double-cut theorem](ward-native-symmetric-double-cut-35.md) is complete. In rank two, let $P_s$ be the pure-source module and let

$$
0\longrightarrow P_s\longrightarrow\mathcal N_s
\longrightarrow\mathcal C_s\longrightarrow0
\tag{11}
$$

be its established embedding into the sum of perfect-matching component rings. Both $P_s=K_{(s,s)}$ and $\mathcal N_s$ are Cohen–Macaulay of dimension $s$. The map is an isomorphism at every minimal component, so $\dim\mathcal C_s\le s-1$. The depth lemma gives depth at least $s-1$. For $s\ge2$, a generic collision of exactly two matching pairs has the nonzero four-endpoint conductor, so its dimension is exactly $s-1$. Hence $\mathcal C_s$ is Cohen–Macaulay of dimension $s-1$; for $s=1$ it is zero.

At a generic four-endpoint collision the local conductor is the common-root line carrying the sign representation of $S_4$, tensored with the alternating tensors of the untouched pairs. Indeed, the four-source module has Hilbert series $(2+h)/(1-h)^2$, while its three matching components give $3/(1-h)^2$. Their difference is $1/(1-h)$; the missing degree-zero representation is the sign line. This explains the equivariant Tor cancellation used in the double-cut theorem. It does not justify extending the isolated square-row comparison through every higher collision; the explicit secondary differential (10) shows why additional current rows already matter at the next mixed degree.
