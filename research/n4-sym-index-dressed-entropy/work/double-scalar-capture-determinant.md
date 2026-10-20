# Capture determinant

Date: 2026-10-20. Simultaneous forward-node captures admit an exact determinant-cofactor representation with at most one changed row per captured slot in the appropriate color determinant. Two color sets may overlap at an original root. The representation therefore retains mixed forks and their composite square divisors. It is an algebraic finite-rank interface, not a uniform norm of the determinant quotient or a deformation theorem for the inherited physical current. The new derivation awaits independent review.

The pair-kernel determinant quotient is established in [double-scalar-cubic-current.md](double-scalar-cubic-current.md). The complete mean-restored current, including its joint prescription at simultaneous contacts, is [double-scalar-closed-mean-current.md](double-scalar-closed-mean-current.md). The present identity can be applied to a generic subset term of that prescription; it does not replace the prescription by independent contours.

## Generic identity

For two ordered alphabets of equal length, define

$$
C_a(A,B)_{ij}=\frac{1}{1-aA_i/B_j},\qquad C_a(A)=C_a(A,A).
\tag{1}
$$

Use the original rational pair kernel and scalar factor

$$
Q(z)=\frac{(1-z)(1-z^{-1})(1-tu z)(1-tu/z)}{(1-tz)(1-t/z)(1-uz)(1-u/z)},
\qquad c=\frac{1-tu}{(1-t)(1-u)},
$$

$$
\mathcal K_m(B)=c^m\prod_{i<j}Q(b_i/b_j)
=\frac{\det C_t(B)\det C_u(B)}{\det C_{tu}(B)}.
\tag{2}
$$

Let $B=(b_1,\ldots,b_m)$ be the full uncaptured background, including every remaining auxiliary slot. Choose subsets $J_t,J_u$ of its original-root indices. Put

$$
T=tB_{J_t},\qquad U=uB_{J_u},\qquad
k_t=|J_t|,\quad k_u=|J_u|,\quad k=k_t+k_u.
\tag{3}
$$

The subsets may overlap. Define $B^{t,J_t}$ by replacing $b_j$ by $tb_j$ at precisely the positions $j\in J_t$; define $B^{u,J_u}$ likewise. Initially assume generic roots and scalars, so the prescribed capture nodes are distinct and all other denominators and numerator determinants used below are finite and nonzero there.

Let $F$ be holomorphic near the full captured configuration. Denote by $\operatorname{Cap}_{J_t,J_u}$ the logarithmic residues in labeled auxiliary variables $x_j=tb_j$ and $y_j=ub_j$, with residue measure $dx_j/x_j$ or $dy_j/y_j$. Then

$$
\boxed{
\begin{aligned}
&\operatorname{Cap}_{J_t,J_u}
\bigl[\mathcal K_{m+k}(B,X,Y)F(B,X,Y)\bigr]\\
&\quad=(-1)^k
\frac{
\det C_t(B^{t,J_t}\cup U,\,B\cup U)
\det C_u(B^{u,J_u}\cup T,\,B\cup T)
}{\det C_{tu}(B\cup T\cup U)}
F(B,T,U).
\end{aligned}}
\tag{4}
$$

Every displayed alphabet carries all its physical slots. There is no change of the regular source, balancing parameter, real trace, or original auxiliary normalization. Formula (4) is a residue identity; signs from a contour difference, and the subset coefficients of a normalized $P_D$ translation, must still be included separately.

To prove (4), first take a $t$-capture $x_j=tb_j$. The singular Cauchy entry is the entry with row $b_j$ and column $x_j$ in $C_t$:

$$
\operatorname*{Res}_{x_j=tb_j}
\frac{1}{1-tb_j/x_j}\frac{dx_j}{x_j}=1.
\tag{5}
$$

At generic parameters the other numerator determinant and the denominator determinant are holomorphic there. Selecting the $k_t$ singular entries deletes the corresponding original-root rows and captured-slot columns. Reorder the surviving rows so the captured row $tb_j$ occupies the deleted row's original position. The total cofactor and row-order sign is $(-1)^{k_t}$, leaving the first determinant in (4). The same argument for $u$ gives $(-1)^{k_u}$ and the second determinant. The two singular selections lie in different determinants even when $J_t\cap J_u\ne\varnothing$; hence no overlap is excluded. The holomorphic source is simply evaluated at the capture sites.

Repeated capture of the same color at the same anchor vanishes: the original pair kernel has a double diagonal zero, or equivalently the singular determinant selection would need to occupy one row twice. The two-color overlap has neither obstruction.

## Finite border

For a pure $t$-capture, let $J=J_t$, $J_u=\varnothing$, and $T=tB_J$. On the generic invertibility locus define

$$
M_t=C_t(tB,B)C_t(B)^{-1},
$$

$$
S_a(T;B)=C_a(T)-C_a(T,B)C_a(B)^{-1}C_a(B,T).
\tag{6}
$$

The row-replacement determinant lemma and the block determinant formula give the equivalent exact expression

$$
\boxed{
\operatorname{Cap}_{J,\varnothing}
[\mathcal K_{m+k}F]
=\mathcal K_m(B)(-1)^k
\det(M_t)_{J,J}\,
\frac{\det S_u(T;B)}{\det S_{tu}(T;B)}
F(B,T).
}
\tag{7}
$$

Every determinant beyond the original background determinants in (7) has size $k$. This is a finite border identity, not an estimate involving a bounded inverse background matrix.

The Schur kernel itself has the explicit Cauchy form

$$
S_a(x,y;B)
=\frac{1}{1-a x/y}
\prod_{i=1}^m\frac{a(x-b_i)}{a x-b_i}
\prod_{i=1}^m\frac{y-b_i}{y-a b_i}.
\tag{8}
$$

One may prove (8) by Cauchy interpolation in either variable. Its poles, values at $x=b_i$ or $y=b_i$, and behavior at infinity determine the rational function, and the $m=0$ case fixes its normalization. Thus the finite border preserves the complete cross-interaction products with all background variables; it does not eliminate them.

For mixed colors, apply the same row-replacement lemma with background $B\cup U$ in the $t$ numerator and $B\cup T$ in the $u$ numerator. The denominator is a $k$-slot border of $C_{tu}(B)$. Consequently (4) is again built from the original background matrices, borders of size at most $k$, and at most $k_t+k_u$ selected row replacements. It does not require selecting a union of roots accumulated along previous residue histories.

If the original auxiliary budget is $D$, each simultaneous subset term has $k\le D$. The number of marked original roots is

$$
|J_t\cup J_u|\le k\le D.
\tag{9}
$$

The remaining physical source has all original $N$ slots. Calling the matrix update finite rank does not itself permit removing any original root from the physical trace or applying a new lower-rank source theorem.

## Composite divisor and confluence

The determinant quotient in (4) must remain intact. In particular, suppose an anchor $b_i$ lies in both color sets, so its captured children are $tb_i,ub_i$. For any other background root $b_j$, put $w=b_j/b_i$. The captured weight contains the exact factor

$$
Q(w)Q(t/w)Q(u/w).
\tag{10}
$$

At the generic divisor $w=tu$, the first factor has a simple zero and the latter two have simple poles. Their product therefore has a simple pole with generically nonzero coefficient. Additional unmarked roots and additional captures merely multiply this local factor by their retained interactions. This remains a structural divisor at growing background rank; selecting only finitely many rows does not remove it. It is the same composite square mechanism exhibited as an actual closed local current in [double-scalar-closed-square-current.md](double-scalar-closed-square-current.md).

At color or root confluence, separate subset coefficients and the inverse matrices in (6) can be singular. Equations (4) and (7) are rational identities on the generic locus and continue wherever the corresponding meromorphic expressions do. A holomorphic confluent current requires the prescribed sum of capture terms, or the complete enclosing residue cycle, before taking the limit. No separate coefficient bound follows from the identities.

The finite-border representation therefore supplies exact preservation and an $O(D)$ mark count. It does not supply a temperature-scale separating cycle, a bound on $C_a(B)^{-1}$, or a signed-core norm uniform in the scalar regulators. In particular, replacing the quotient in (7) by bounds on its three determinants can destroy the cancellations at diagonals while retaining artificial inverse-gap losses. Any analytic use must keep the determinant quotient and the full physical contour prescription together.
