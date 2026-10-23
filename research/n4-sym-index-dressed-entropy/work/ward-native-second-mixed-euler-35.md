# Second mixed Euler reduction and endpoint comparison

Date: 2026-10-23. The complete $q^2u$ complex reduces, at generic speeds, to one actual even bracket kernel and one current annihilator. Its relation map is explicitly surjective before taking current homology. A speed Bockstein maps the annihilator into that kernel. This note identifies the precise two-cut conductor obstruction to proving its injectivity from source normalization and classifies every resonance of the normalized endpoint components. The reduction retains the full source and the mixed relation map; it does not infer a comparison from separate positive endpoint terms.

## Complete coefficient

Let

$$
U_b=\operatorname{Sym}^2X_a\otimes Y_b\otimes E_r,
\qquad
L_b=X_a\otimes\Theta_{ab}\otimes E_r.
\tag{1}
$$

At bidegree $q^2u$, these are the only two nilpotent-sector chain terms. The bracket differential is

$$
d_\kappa:\operatorname{Sym}^2X_a\otimes Y_b
\longrightarrow X_a\otimes\Theta_{ab},
\qquad
x_1x_2\otimes y\longmapsto
x_1\otimes\beta_\kappa(x_2,y)+x_2\otimes\beta_\kappa(x_1,y),
\tag{2}
$$

where

$$
\beta_\kappa(X_n,Y_m)
=(a^mXY-\kappa b^nYX)_{n+m}.
\tag{3}
$$

The relative current complex and source $E_r$ remain attached to both terms. The Euler convention is the [total CE parity](ward-native-framed-current-complex-30.md), $(-1)^{j+A+B}$ for CE chain degree $j$ and weight $q^Au^B$. Here $A+B=3$: the term $U_b$ has nilpotent chain degree $3$, hence even total parity, while $L_b$ has nilpotent chain degree $2$, hence odd total parity. Current homological degree $i$ multiplies either sign by $(-1)^i$. Thus $H_0^{\rm cur}(U_b)$ is even and both $H_1^{\rm cur}(U_b)$ and $H_0^{\rm cur}(L_b)$ are odd, exactly as used below.

Take $a$ not a root of unity and, initially,

$$
b\notin\{a^{-2},a^{-1},1,a,a^2\}.
\tag{4}
$$

All speeds are nonzero. The [one-flavor theorem](ward-native-equivariant-pieri-32.md#one-flavor-source-consequence) makes

$$
M_r^{(2)}
=H_0^{\rm cur}(\operatorname{Sym}^2X_a\otimes E_{r+1})
\tag{5}
$$

the only current homology before imposing the distinguished $Y$ endpoint equation $v_b=w-bz$. Consequently

$$
\begin{aligned}
H_0^{\rm cur}(U_b)&=M_r^{(2)}/v_bM_r^{(2)},\\
H_1^{\rm cur}(U_b)&=\operatorname{Ann}_{M_r^{(2)}}(v_b)(-1),\\
H_i^{\rm cur}(U_b)&=0\quad(i>1).
\end{aligned}
\tag{6}
$$

The lower term $L_b$ has no higher current homology by [the first mixed depth theorem](ward-native-mixed-source-depth-34.md), applied to the two speeds $a,ab$. For this use alone it suffices to exclude $b=a^{-2},a^{-1},1$.

## Explicit relation surjection

Assume

$$
\kappa\notin\{a^m:m\ge0\},
\qquad A_m=a^m-\kappa.
\tag{7}
$$

Write $e=I\,t^0\in X_a$. For any target $X_n\otimes\Theta_m(Z)$, define

$$
C=a^mXZ-\kappa b^nZX.
$$

Then

$$
\boxed{
\frac1{A_m}\left[
eX_n\otimes Y_m(Z)
-\frac{e^2\otimes Y_{n+m}(C)}{2A_{n+m}}
\right]
}
\tag{8}
$$

maps under (2) exactly to $X_n\otimes\Theta_m(Z)$. Indeed, the first term maps to
$A_mX_n\otimes\Theta_m(Z)+e\otimes\Theta_{n+m}(C)$, and the second cancels the latter summand. This is a graded linear right inverse, not a claimed current-equivariant splitting. Surjectivity is all that is needed. At a fixed loop cutoff, (7) involves only finitely many exclusions.

Tensoring by the source and applying the right-exact current coinvariant functor therefore gives

$$
\phi_b:
M_r^{(2)}/v_bM_r^{(2)}
\twoheadrightarrow
T_b^{(2)}:=H_0^{\rm cur}(L_b).
\tag{9}
$$

The complete coefficient has precisely the even and odd groups

$$
\boxed{
K_b^{(2)}=\ker\phi_b,
\qquad
O_b^{(2)}=\operatorname{Ann}_{M_r^{(2)}}(v_b)(-1),
}
\tag{10}
$$

with no other groups. In particular,

$$
[q^2u]\mathcal F_{N,r}
=\operatorname{Hilb}K_b^{(2)}
-\operatorname{Hilb}O_b^{(2)}.
\tag{11}
$$

This is a statement about the full mixed differential, not merely the Euler character of its separate two terms.

There is also a general $u$-linear observation. At any finite jet cutoff the matrix of the relations
$X(t)Y(at)-\kappa Y(t)X(bt)$, regarded as equations linear in the $Y$ entries over the polynomial ring in the $X$ entries, has nonzero determinant. Specializing $X_0=I$ and all higher $X$ modes to zero makes its diagonal blocks $A_mI$. Hence there are no polynomial linear-$Y$ syzygies. Dualizing finite homogeneous pieces gives surjectivity of the relation map in every $q^ku$ chain coefficient. This does not establish the current-homology comparison in those higher rows.

## Canonical Bockstein

Away from the lower-term resonances $b=a^{-2},a^{-1},1$, the family $T_b^{(2)}$ is locally free in each homogeneous degree. Its current complex is finite in that degree, has no higher homology, and has parameter-independent Euler character. The same flat-target argument as in [the first mixed Bockstein](ward-native-mixed-bockstein-34.md#canonical-map) therefore gives

$$
\boxed{
\beta_b^{(2)}:O_b^{(2)}\longrightarrow K_b^{(2)},
\qquad
m\longmapsto-zm\pmod{v_bM_r^{(2)}}.
}
\tag{12}
$$

Indeed, the universal bracket kills $v_bM_r^{(2)}$. If $v_{b_0}m=0$, then $v_bm=-(b-b_0)zm$; torsion-freeness of the target family makes the class of $zm$ land in the bracket kernel.

As before, injectivity is the exact condition

$$
\{m\in\operatorname{Ann}(v_b):zm\in v_bM_r^{(2)}\}=0.
\tag{13}
$$

A persistent family of annihilators is killed by the first parameter derivative, so (12) does not by itself remove generic odd homology. A normalization embedding or a separate depth argument must establish (13).

## Two repeated cuts and the symmetry projector

Set $s=r+3$, and let $P_s$ be the complete pure-source current coinvariant module. Distinguish the two $X$ pairs $(x_1,y_1),(x_2,y_2)$ and the $Y$ pair $(z,w)$. The two equal-speed equations are

$$
\ell_1=y_1-ax_1,\qquad
\ell_2=y_2-ax_2.
\tag{14}
$$

The transposition $\tau\in S_2$ exchanges the two $X$ pairs, their tensor factors, and their Koszul generators. The exact one-flavor theorem identifies

$$
M_r^{(2)}
=H_0\!\left(K(\ell_1,\ell_2;P_s)\right)^{S_2},
\qquad
H_{i>0}\!\left(K(\ell_1,\ell_2;P_s)\right)^{S_2}=0.
\tag{15}
$$

It is essential to include the Koszul sign representation in this assertion.

Use the [all-rank source normalization](ward-native-source-normalization-34.md),

$$
0\longrightarrow P_s\longrightarrow\mathcal N_s
\longrightarrow C_s\longrightarrow0,
\tag{16}
$$

where $\mathcal N_s$ is the sum of the coordinate rings of minimal pair and alternating-block diagrams. Put

$$
\ell_+=\ell_1+\ell_2,\qquad
\ell_-=\ell_1-\ell_2.
\tag{17}
$$

The first is $S_2$-even and satisfies
$[D_0,\ell_+]=2(1-a)$ for locally nilpotent simultaneous translation. It is therefore regular on the conductor $C_s$. The second is $S_2$-odd. The exact obstruction to carrying the embedding through the two symmetric cuts is

$$
\boxed{
H_1K(\ell_1,\ell_2;C_s)^{S_2}
=
\left(\operatorname{Ann}_{C_s/\ell_+C_s}(\ell_-)\right)^{-}(-1),
}
\tag{18}
$$

where the superscript means the anti-invariant part. Its odd character cancels the character of the remaining Koszul generator.

On a normalization component, the two cut forms are either independent or identical. For $a^2\ne1$, the only dependence is the diagram in which both positive $X$ endpoints belong to one alternating block and both negative $X$ endpoints belong to another. The redundant relation is $\ell_1-\ell_2$. Its Koszul class is $S_2$-odd, while the component's tensor character is even because the two alternating signs cancel. Hence

$$
H_{i>0}K(\ell_1,\ell_2;\mathcal N_s)^{S_2}=0.
\tag{19}
$$

The long exact sequence for (16), (15), and (19) now identifies (18) with the kernel of

$$
M_r^{(2)}
\longrightarrow
H_0K(\ell_1,\ell_2;\mathcal N_s)^{S_2}.
\tag{20}
$$

Thus one-flavor concentration alone does not imply the desired embedding. Equation (18) is the precise conductor assertion still needed in a general-rank normalization proof.

## Complete component resonance list

Before the $Y$ balance, each summand on the right of (20) comes from a polynomial domain obtained by imposing two linear equations on independent block roots. Connect the block containing $x_i$ to the block containing $y_i$ by an edge of ratio $a$.

A block forced to root zero is either an internally matched $X$ pair or a two-$X$ mixed matching cycle. These are occupied minimal mixed blocks containing only $X$ labels. Neither new $Y$ mark can lie in them.

All remaining roots are free component coordinates related along paths with at most two $X$ edges. Therefore

$$
v_b=w-bz\text{ vanishes identically on a component}
\quad\Longrightarrow\quad
b\in\{a^{-2},a^{-1},1,a,a^2\}.
\tag{21}
$$

On every such resonant component, $z$ is a nonzero scalar multiple of a free root. This includes length-zero paths, when the $Y$ marks occupy their own mixed pair. No component forces both $Y$ marks to zero for every $b$.

Consequently, if the conductor term (18) vanishes, (20) embeds the actual symmetric-bath module into a sum of cut domains. Then $v_b$ is regular under (4), so $O_b^{(2)}=0$ and (11) is the Hilbert series of the even kernel. At a resonance where the lower target remains concentrated, the same component argument gives
$\operatorname{Ann}(v_b)\cap v_bM_r^{(2)}=0$ and regularity of $z$ on the annihilator, proving injectivity of (12).

For non-root-of-unity $a$, the resonances $b=a,a^2$ are admissible for this latter conclusion. The other three values in (21) are resonances of the lower current target and require additional homology terms, so the simple two-group reduction (10) is not asserted there.

## Current scope

Equations (8)–(13) give an exact all-rank, all-source reduction of the complete $q^2u$ coefficient and its actual comparison map. Equations (18)–(21) isolate the global two-cut issue without discarding revived current sections or conductor extensions.

The [rank-two symmetric double-cut theorem](ward-native-symmetric-double-cut-35.md) proves the vanishing in (18) for every source and supplies the resulting complete rank-two even-kernel realization under (4) and (7). A general-rank reflection statement for (18), or an alternative depth proof of (13) which permits a nonzero conductor term, remains the open step in this lane. An anti-invariant vector in the conductor fiber alone is not an obstruction: multiplication by $\ell_-$ can map it nontrivially into a higher-degree nilpotent layer. That coordinate action must be retained.
