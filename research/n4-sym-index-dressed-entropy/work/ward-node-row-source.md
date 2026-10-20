# Row source at the original node

Date: 2026-10-20. The complete original-node Schur source matrix has an exact formula for every entry with a one-row source on either side. Such a row is supported only on hooks, and its full joint coefficient-majorant Euclidean norm is bounded independently of native rank and source degree. Thus this source strip has universal base \(1\) and a rank-independent background. For one letter on both sides, every positive source-degree coefficient is the same scalar, and the sole source pole has an exact rank-lowering recursion. These are statements about the original node source, not the independent-thermal source. The derivation below has not received independent review.

## Source and operator

Use the original normalized source from [the enlarged Littlewood note](ward-node-enlarged-littlewood-source.md):

\[
P_N(F,G;q,u)
=\mathbb E_{U(N)}
\operatorname{Exp}\!\left[
(q+u-qu)ZZ^{-1}
+(1-u)FZ+(1-q)GZ^{-1}
\right].
\tag{1}
\]

All alphabet operations are plethystic. Write

\[
P_N=\sum_{r\ge0}\sum_{\alpha,\beta\vdash r}
(P_{N,r})_{\alpha\beta}s_\alpha(F)s_\beta(G),
\qquad
\Phi_N=\operatorname{Exp}[-FG]P_N.
\tag{2}
\]

Let \(\mathsf A_N\) be the normally ordered shuffle operator in [the Gaussian Ward identity](ward-gaussian.md#constant-term-realization), with

\[
\sum_{N\ge0}\xi^N\mathsf A_N
=G(\xi;q,u)\mathsf R_\xi,
\qquad
G=\frac1{(\xi;q)_\infty(\xi u;u)_\infty}.
\tag{3}
\]

Its Hall coherent kernel is

\[
\mathcal K_{\mathsf A_N}(X,Y)
=\operatorname{Exp}[XY]\,
\frac1{N!}\left(\frac{1-qu}{(1-q)(1-u)}\right)^N
\operatorname{CT}_{Z}
\left[
\Delta_N(Z)
\operatorname{Exp}[-XZ+(1-q)(1-u)YZ^{-1}]
\right].
\]

Consequently the exact source substitution is

\[
\boxed{
\Phi_N(F,G)
=\mathcal K_{\mathsf A_N}
\left(-(1-u)F,\frac{G}{1-u}\right).
}
\tag{4}
\]

The diagonal factors of the node integral are included in the displayed constant-term normalization.

## Ordinary Macdonald reduction

Put \(t=u^{-1}\), initially at generic nonzero parameters. Define the Hall-self-adjoint power-sum substitutions

\[
S=\Psi_{-(1-u)},\qquad J=\Psi_{-1},
\qquad \mathsf B_N=S\mathsf A_NS^{-1}.
\]

The operator with coherent kernel (4) is \(\mathsf B_NJ\), since
\(S^{-1}J=\Psi_{1/(1-u)}\).

The defining relation between modified and ordinary Macdonald functions is

\[
\widetilde H_\lambda[X;q,u]
=u^{n(\lambda)}
J_\lambda\!\left[\frac{X}{1-u^{-1}};q,u^{-1}\right].
\tag{5}
\]

Here \(J_\lambda\) is the ordinary integral form; it is unrelated to the substitution operator \(J\). Mode by mode,

\[
\frac{-(1-u^m)}{1-u^{-m}}=u^m.
\]

Thus \(S\widetilde H_\lambda\) is a nonzero scalar multiple of the ordinary \(P_\lambda(F;q,t)\). Therefore \(\mathsf B_N\) is diagonal in that ordinary basis, with the same eigenvalue \(a_{N,\lambda}\) as \(\mathsf A_N\).

Set \(c=(1-q)/(1-t)\) plethystically. Ordinary Macdonald duality says that the Hall-dual of \(P_\lambda\) is \(Q_\lambda[cG;q,t]\). Equation (4) becomes

\[
\boxed{
\Phi_N(F,G)
=\sum_\lambda a_{N,\lambda}
P_\lambda(F;q,t)\,
Q_\lambda[-cG;q,t].
}
\tag{6}
\]

No scalar product is assumed positive. The identities are first rational identities at generic parameters and extend to the strict parameter bidisk through the original node integral.

## One-row strip

Specialize \(F=f\) to one ordinary letter. Then
\(P_\lambda(f;q,t)=0\) unless \(\lambda=(j)\), and \(P_{(j)}(f)=f^j\).
The ordinary one-row Cauchy identity gives

\[
\sum_{j\ge0}Q_{(j)}[-cG;q,t]\,z^j
=\operatorname{Exp}[-zG]
=\sum_{j\ge0}(-1)^je_j(G)z^j.
\]

Write \(a_{N,j}=a_{N,(j)}\), with \(j=0\) denoting the vacuum. Then

\[
\boxed{
\Phi_N(f,G)=\sum_{j\ge0}(-1)^j a_{N,j} f^j e_j(G),
\qquad
[f^r]P_N(f,G)=
\sum_{j=0}^r(-1)^j a_{N,j}h_{r-j}(G)e_j(G).
}
\tag{7}
\]

The Pieri identity for \(h_{r-j}e_j\) now gives the complete source row:

\[
\boxed{
(P_{N,r})_{(r),\beta}
=
\begin{cases}
(-1)^\ell(a_{N,\ell}-a_{N,\ell+1}),
&\beta=(r-\ell,1^\ell),\quad0\le\ell<r,\\
0,&\text{otherwise}.
\end{cases}
}
\tag{8}
\]

In particular, for fixed hook leg \(\ell\), this matrix entry is independent of \(r>\ell\).

For a row partition of length \(j\), the eigenvalue in (3) is

\[
\sum_{N\ge0}\xi^Na_{N,j}
=G\,\frac{(\xi;q)_j}{(\xi qu;q)_j}.
\]

Subtracting consecutive rows and canceling complete products gives

\[
\boxed{
\sum_{N\ge0}\xi^N(a_{N,\ell}-a_{N,\ell+1})
=
\frac{\xi q^\ell(1-qu)}
{(\xi q^\ell;q)_\infty
(\xi qu;q)_{\ell+1}
(\xi u;u)_\infty}.
}
\tag{9}
\]

Every denominator on the right has nonnegative joint coefficients. This formula retains the full grand normalization before coefficient estimation.

## Uniform coefficient norm

For \(0\le Q,U<1\), put

\[
B(Q,U)=
\frac1{(Q;Q)_\infty(QU;Q)_\infty(U;U)_\infty}.
\tag{10}
\]

If \(\ell\ge1\), the reciprocal denominator in (9) has no factor \(1-\xi\). Its coefficient of any nonnegative power of \(\xi\) is bounded by its value at \(\xi=1\), which is at most \(B(Q,U)\). If \(\ell=0\), first remove the factor \(1-\xi\) from \((\xi;Q)_\infty\). The remaining positive series has value

\[
\frac1{(Q;Q)_\infty(1-QU)(U;U)_\infty}
\le B(Q,U)
\]

at \(\xi=1\), and hence bounds every coefficient of the full series as well. Thus

\[
\boxed{
\|a_{N,\ell}-a_{N,\ell+1}\|_{Q,U}
\le (1+QU)Q^\ell B(Q,U)
}
\tag{11}
\]

uniformly in \(N,\ell\ge0\). The case \(Q=0\) is read by continuity, with the \(\ell=0\) factor equal to one.

Let \(\overline P_{N,r}(Q,U)\) be the entrywise absolute Taylor coefficient majorant from the enlarged-source note, and let \(E_{(r)}\) project to the single Schur vector \(s_{(r)}\). Equations (8)–(11) prove

\[
\boxed{
\|E_{(r)}\overline P_{N,r}(Q,U)\|_{\mathrm{op}}
\le
\frac{(1+QU)B(Q,U)}{\sqrt{1-Q^2}},
\qquad N\ge0,\ r\ge1.
}
\tag{12}
\]

This is an estimate of the entire row, including all its hook columns. Its source base is \(1\), and its background is independent of \(N\).

The original integral is invariant under swapping \(q,u\), \(F,G\), and \(Z,Z^{-1}\). Hence

\[
\boxed{
\|\overline P_{N,r}(Q,U)E_{(r)}\|_{\mathrm{op}}
\le
\frac{(1+QU)B(U,Q)}{\sqrt{1-U^2}}.
}
\tag{13}
\]

## Two one-letter sources and pole recursion

Set \(G=g\) and \(w=fg\). Only \(e_0(g),e_1(g)\) survive in (7), so

\[
\boxed{
P_N(f,g)
=Z_N+C_N\frac{w}{1-w},
\qquad
Z_N=a_{N,0},
\qquad
C_N=a_{N,0}-a_{N,1}.
}
\tag{14}
\]

Here

\[
\sum_{N\ge0}\xi^NZ_N=G,\qquad
C_0=0,\qquad
C_N=(1-qu)\sum_{j=0}^{N-1}(qu)^jZ_{N-1-j}\quad(N\ge1).
\tag{15}
\]

Thus every positive row/row source-degree coefficient equals \(C_N\), and \(w=1\) is the only possible source pole. The identity holds in the original \(|f|,|g|<1\) contour chamber and supplies its meromorphic continuation in \(w\).

Writing \(a=qu\), equations (14)–(15) give the exact rank recursion

\[
\boxed{
\lim_{w\to1}(1-w)P_N(w)
=C_N
=(1-a)P_{N-1}(a),
\qquad N\ge1.
}
\tag{16}
\]

The argument \(a\) means any pair of one-letter sources with product \(a\); their separate scale drops out by central \(U(1)\) invariance.

This also explains the contour mechanism without needing a contour estimate. At the colliding source pole \(z_0=g=1/f\), the diagonal node factor and the captured source residue give \(1-qu\). For each remaining variable \(z\), put \(v=fz\). Direct rational cancellation gives

\[
\frac{(1-v)(1-quv)}{(1-qv)(1-uv)}
\frac{(1-v^{-1})(1-quv^{-1})}
{(1-qv^{-1})(1-uv^{-1})}
\frac{1-uv}{1-v}\frac{1-qv^{-1}}{1-v^{-1}}
=
\frac{1-quv}{1-qv}
\frac{1-quv^{-1}}{1-uv^{-1}}.
\tag{17}
\]

The right side is precisely the remaining source after \(f\mapsto qf\), \(g\mapsto ug\). Equation (16) is established algebraically by (14)–(15), so no unproved completeness of a residue expansion is required.

The scalar node background is coefficientwise nonnegative and bounded at strict radii by
\(Z_\infty(Q,U)=((Q;Q)_\infty(U;U)_\infty)^{-1}\).
Consequently (15) gives the simpler row/row estimate

\[
\|C_N\|_{Q,U}
\le\frac{1+QU}{1-QU}Z_\infty(Q,U),
\tag{18}
\]

again uniformly in \(N\).

## Scope

Equations (12)–(13) control source rows and columns whose distinguished source partition is \((r)\). They complement the [full rectangle block bound](ward-node-rectangle-source.md), but do not control the complete source matrix or arbitrary hook-by-hook blocks. They also do not establish the independent-thermal criterion. The proved new result is a complete original-node source strip with universal base \(1\), together with its exact one-letter pole recursion.
