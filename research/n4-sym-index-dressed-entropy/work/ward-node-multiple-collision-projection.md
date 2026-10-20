# Multiple collision projection

Date: 2026-10-20. Successive complete collision operators have an exact normal order in which all source-dependent multiplication is kept outside a coupled auxiliary projection. For two captures, that middle projection has an explicit bounded extension on Laurent coefficient space. Its norm, including its Taylor coefficient majorant, grows only as the square root of the total inserted degree. This is a grouped boundary cancellation, not an estimate of individual Hall–Littlewood modes. An arbitrary-number projection bound and an estimate of the remaining source-correlated translation are still missing. The new derivation below awaits independent review.

## Successive complete capture

Use [the coupled boundary notation](ward-node-coupled-boundary.md):

\[
\begin{aligned}
C_x(G)&=\operatorname{Exp}[-xG],\\
\mathsf D_xH(F,G)&=H[F+qx,\ G+(u-1)/x],\\
\mathsf P_x&=M_{C_x}\Pi_{x>0}M_{C_x^{-1}},\\
\mathsf L_x&=\mathsf P_x\mathsf D_x.
\end{aligned}
\tag{1}
\]

Thus the exact one-collision recursion is
\[
\Phi_N(F+x,G)=C_x\Phi_N(F,G)+\mathsf L_x\Phi_{N-1}(F,G).
\]
Every \(\mathsf L_x\) in what follows is the complete collision operator, with the inverse Cauchy factor retained.

Set

\[
A_u(z)=\frac{1-uz}{1-z}.
\tag{2}
\]

The simultaneous source translations commute. Their interaction with a Cauchy multiplier is

\[
\mathsf D_xM_{C_y}
=M_{C_y}M_{A_u(y/x)}\mathsf D_x.
\tag{3}
\]

Indeed, the shift in the \(G\)-alphabet multiplies \(C_y\) by
\(\operatorname{Exp}[(1-u)y/x]=A_u(y/x)\).
This is the only noncommuting step needed below.

Let \(x_1,\ldots,x_k\) be independent auxiliary letters, and define

\[
A_i=\prod_{j=i+1}^kA_u(x_j/x_i),
\qquad
C_X=\prod_{i=1}^k C_{x_i},
\qquad
\mathsf D_X=\prod_{i=1}^k\mathsf D_{x_i}.
\]

Repeated use of (3) gives the exact normal order

\[
\boxed{
\mathsf L_{x_1}\cdots\mathsf L_{x_k}
=
M_{C_X}\,\mathsf T_k^{(u)}\,M_{C_X^{-1}}\,
\mathsf D_X,
}
\tag{4}
\]

where

\[
\boxed{
\mathsf T_k^{(u)}
=
\Pi_{x_1>0}M_{A_1}
\Pi_{x_2>0}M_{A_2}\cdots
\Pi_{x_k>0}
M_{(A_1\cdots A_{k-1})^{-1}}.
}
\tag{5}
\]

The Laurent expansions use \(x_j/x_i\) as the expansion variable for \(i<j\). Equation (5) is first a formal ordered identity. It does not assume that the separate multiplication operators \(M_{A_i}\) are bounded on a circle.

For example, at \(k=2\),

\[
\mathsf T_2^{(u)}
=
\Pi_{x>0}M_{A_u(y/x)}
\Pi_{y>0}M_{A_u(y/x)^{-1}}.
\tag{6}
\]

For general \(k\), factors depending on \(x_i,x_j\) commute with all intermediate projections except the \(i\)-th and \(j\)-th. Moving precisely those commuting factors to the right proves (5) inductively. The middle operator depends only on \(u\) and the auxiliary modes. All \(q\)-dependence and the actual \(F,G\) correlation remain in \(\mathsf D_XH\).

## Two-capture boundary cancellation

Fix the total auxiliary degree \(d\), and identify
\[
x^\ell y^{d-\ell}\longleftrightarrow|\ell\rangle,
\qquad \ell\in\mathbb Z.
\]
Use the standard \(\ell^2(\mathbb Z)\) norm on these Laurent coefficients. Let \(S|\ell\rangle=|\ell-1\rangle\), corresponding to multiplication by \(y/x\).

On this degree sector,

\[
\mathsf T_{2,d}^{(u)}
=\Pi_{\ell\ge1}A_u(S)
\Pi_{\ell\le d-1}A_u(S)^{-1}.
\tag{7}
\]

Put \(P=\Pi_{\ell\le d-1}\). Formally,

\[
A_u(S)=uI+(1-u)(I-S)^{-1},
\qquad
A_u(S)^{-1}=(I-S)(I-uS)^{-1}.
\]

Since
\[
[S,P]=-\,|d-1\rangle\langle d|,
\]
the resolvent commutator gives

\[
A_u(S)PA_u(S)^{-1}
=
P-(1-u)(I-S)^{-1}
|d-1\rangle\langle d|(I-uS)^{-1}.
\tag{8}
\]

The apparently unbounded resolvent \((I-S)^{-1}\) is now cut off by the positive projection. Therefore, for \(d\ge2\),

\[
\boxed{
\mathsf T_{2,d}^{(u)}
=
\Pi_{1\le\ell\le d-1}
-(1-u)
\left(\sum_{\ell=1}^{d-1}|\ell\rangle\right)
\left(\sum_{m\ge0}u^m\langle d+m|\right).
}
\tag{9}
\]

For \(d\le1\), the operator is zero. Formula (9) defines a bounded extension whenever \(|u|<1\), even though the separate factors in (7) do not all have bounded extensions.

The identity block and the boundary covector in (9) use orthogonal input subspaces. The boundary output vector has squared norm \(d-1\), and the covector has squared norm \((1-|u|^2)^{-1}\). Thus

\[
\boxed{
\|\mathsf T_{2,d}^{(u)}\|_{\mathrm{op}}^2
=
1+\frac{|1-u|^2}{1-|u|^2}(d-1),
\qquad d\ge2.
}
\tag{10}
\]

This is an exact norm, not just an upper estimate. The same identity holds for Laurent coefficients taking values in any Hilbert space, by tensoring the operator with the identity. In particular, no scalarization of the \(F,G\) coefficient space is required for this middle block.

## Taylor majorant

Let \(\overline{\mathsf T}_{2,d}(U)\) be the entrywise absolute Taylor coefficient majorant in \(u\), evaluated at \(0\le U<1\), in the Laurent basis used above. For each boundary entry,

\[
\|-(1-u)u^m\|_U=(1+U)U^m.
\]

The majorant still consists of the identity block and one rank-one boundary block on disjoint input subspaces. Consequently,

\[
\boxed{
\|\overline{\mathsf T}_{2,d}(U)\|_{\mathrm{op}}^2
=
1+\frac{(1+U)^2}{1-U^2}(d-1)
=1+\frac{1+U}{1-U}(d-1),
\quad d\ge2.
}
\tag{11}
\]

For \(d\le1\), its norm is zero. Thus the two-capture projection has polynomial degree cost after complete grouping and after Taylor majorization. The cancellation in (8) must occur before that majorization; an absolute expansion of the separate \(A_u\) factors would retain the false singularity at the unit shift.

## Actual source input

The translations in (4) remain fully coupled:

\[
\mathsf D_XH
=H\!\left[
F+q\sum_i x_i,\;
G+(u-1)\sum_i x_i^{-1}
\right].
\tag{12}
\]

On the actual origin kernel \(C(F,G)=\operatorname{Exp}[-FG]\), this becomes

\[
\begin{aligned}
\mathsf D_X C(F,G)
={}&C(F,G)\,
\operatorname{Exp}\!\left[
(1-u)F\sum_i x_i^{-1}
-qG\sum_i x_i
\right]\\
&\times
\prod_{i,j=1}^k
\frac{1-qux_i/x_j}{1-qx_i/x_j}.
\end{aligned}
\tag{13}
\]

Multiplication by \(C_X^{-1}\) in (4) combines the \(G\)-creation factors into
\(\operatorname{Exp}[(1-q)G\sum_i x_i]\).
Equation (13) exhibits the remaining correlated pair interaction; it is not replaced by an independent norm for each hook or source letter.

The [Frobenius dressing identity](ward-node-frobenius-dressing.md) supplies a complementary exact description of the same actual correlation: the origin kernel is a signed partial permutation and a determinant of complete hook packets, while thermal dressing charges a \(D\)-packet by
\(D(N+D)\le r+a+b\).
That statement concerns the internal packet label and does not impose the same inequality on either endpoint partition's Durfee rank separately.

## Remaining bound

Equations (4)–(5) are valid for an arbitrary number of complete captures, while (10)–(11) give the proved quantitative improvement for two captures. They do not imply a polynomial cost per capture for the general operator \(\mathsf T_k^{(u)}\): the nested projections in (5) share auxiliary variables and cannot be replaced by independent copies of (9).

Even a bound for \(\mathsf T_k^{(u)}\) must still be combined with the outer Cauchy multipliers and the correlated translation (12). No separate bound for those factors is asserted. The full thin or mixed source estimate with subquadratic rank cost remains open; the new controlled component is the complete two-capture projection, including its Taylor majorant.
