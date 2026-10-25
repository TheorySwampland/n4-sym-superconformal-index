# The adjacent three-minority branch at the physical endpoint

Date: 2026-10-25. Batch 43. The adjacent primitive \((n,k)=(3,5)\) branch extends regularly and with an invertible stationary optical matrix through \(\lambda=1\). Exactly one of the seven relative branches escapes there: the zero-coupling word whose three minority sites have cyclic gaps \(3,2,3\). In the batch-41 accessory chart, that branch starts at \(r=-1-\sqrt2\), \(q=-(1+\sqrt2)^3\). The adjacent branch starts at \(r=\sqrt2-1\), \(q=(\sqrt2-1)^3\) and is one of the six regular branches.

The proof constructs every possible escape by an analytic implicit-function theorem, keeps the residual common-scaling identification, and assigns the resulting sheet by the sign of \(q\). Its stationary determinant accounts for the complete simple boundary zero of the seven-branch norm. This last step excludes stationary degeneracy on the other six branches; a simple norm zero alone would not do so, because it could otherwise come from ramified branches.

Together with the [whole-frequency disk certificate](finite-beta-three-minority-all-frequency-bloch-42.md), the result gives a common open neighborhood of \(\lambda=1\) on which the adjacent physical Bloch symbol is invertible at every nonzero frequency. The [actual-path consequence](finite-beta-three-minority-actual-path-inverse-43.md) covers the exterior part of the complete-source coupling path and retains the prescribed larger physical period. No varying-array inverse is asserted here.

Root inversion and color exchange give the same conclusion for the complementary adjacent fraction \(5/8\), with the same physical operator-norm bounds.

The [entry](../ENTRY.md) was reread in full. This is a new analytic derivation, with no computation subprocess or independent review. The exact scalar boundary input is retained in the [boundary certificate](finite-beta-three-minority-boundary-zero-43.json); the other inputs are the [stationary cover](finite-beta-three-minority-stationary-cover-41.md), [normalized norm and collision bound](finite-beta-bloch-branch-norm-degree-42.md), and [kernel-aligned factorization](finite-beta-kernel-aligned-bloch-schur-42.md). The deduction awaits separate independent review.

## Complete boundary input

Keep all seven stationary branches and their normalized acoustic-factor-removed determinants:

\[
N(s,u)=\prod_{\alpha=1}^{7}P_\alpha(s,\lambda),
\qquad u=\lambda^2,
\qquad s=\theta(1-\theta).
\tag{1}
\]

The exact boundary calculation gives

\[
N(0,u)=(u-1)G(u),\qquad G(1)\ne0.
\tag{2}
\]

The [full norm artifact](finite-beta-three-minority-whole-frequency-norm-42.json) retains the polynomial to which this calculation is applied. Every individual normalized factor remains bounded along every algebraic branch approaching a finite coupling, by the relative-collision bound. Thus no pole of another branch can cancel a zero in (1).

On a regular branch let \(\mathcal B_0\) be the full eight-dimensional normalized stationary matrix and \(C_0=-\mathcal B_0|_{\mathbf1^\perp}\). The exact acoustic normalization is

\[
P_\alpha(0,\lambda)=8\det C_{0,\alpha}(\lambda).
\tag{3}
\]

This retains seven optical directions and one translation direction. Equation (2) alone does not identify which factor vanishes, nor whether a boundary sheet is ramified. The construction below supplies both facts.

## Classification of an escape

Write the eight roots as \(w_i\), with \(h_i=5\) on the three \(A\)-roots and \(h_i=-3\) on the five \(B\)-roots. Their stationary equation is

\[
\sum_{j\ne i}\frac{w_i+w_j}{w_i-w_j}=-\lambda h_i.
\tag{4}
\]

Consider any algebraic branch approaching \(\lambda=1\). After a common ramified parameter and common root scaling, order the root valuations. If the valuations have more than one level, let \(I\) be the roots smaller than the outermost level. Put \(m=|I|\), and let \(n_I\) count its minority roots. Sum (4) over \(I\). Internal terms cancel in pairs, while every interaction with the outermost level tends to \(-1\). Therefore

\[
m(8-m)=5n_I-3(m-n_I),
\qquad
8n_I=m(11-m).
\tag{5}
\]

For \(1\le m\le7\), \(0\le n_I\le3\), with at most five majority roots, the only solution is

\[
(m,n_I)=(3,3).
\tag{6}
\]

Hence every escape separates all three minority roots toward zero relative to all five majority roots. No further valuation level is possible inside the minority cluster: applying the same sum to a smaller innermost subset of \(r\) minority roots would give \(r(8-r)=5r\), hence \(r=3\).

The relative-collision bound excludes a collision at a finer scale within either level. The limiting roots in each level are therefore distinct. For a majority root, the three inner interactions tend to \(+1\), and its remaining force equation is the zero-coupling five-root equation. The outer polynomial is consequently \(z^5+\text{constant}\). The inner equation is likewise the zero-coupling three-root equation after rescaling.

Choose the common root scale so that \(B(0)=1\). Every escape then has the same coefficient limit

\[
A(z)\longrightarrow z^3,
\qquad
B(z)\longrightarrow z^5+1.
\tag{7}
\]

If there is no valuation split, common scaling gives a finite nonzero root limit, and the relative-collision bound makes every pair distinct. Such a limit is a regular physical cell. Thus (7) exhausts every possible loss of physical root regularity at \(\lambda=1\), modulo common scale.

## Local analytic construction

In the gauge \(B(0)=1\), write

\[
\begin{aligned}
A(z)&=z^3+az^2+bz+\varepsilon,\\
B(z)&=z^5+c_4z^4+c_3z^3+c_2z^2+c_1z+1,\\
\lambda&=1+\delta.
\end{aligned}
\tag{8}
\]

For ascending coefficients \(A_i,B_j\), the seven stationary equations are

\[
F_m=\sum_{i+j=m}
\bigl[m(m-8)+\lambda(5i-3j)\bigr]A_iB_j=0,
\qquad 1\le m\le7.
\tag{9}
\]

At the point \(\varepsilon=0\), \(A=z^3\), \(B=z^5+1\), \(\delta=0\), their Jacobian in the ordered unknowns \((b,a,\delta,c_1,c_2,c_3,c_4)\) is

\[
\begin{pmatrix}
-2&0&0&0&0&0&0\\
0&-2&0&0&0&0&0\\
0&0&15&0&0&0&0\\
0&0&0&-4&0&0&0\\
0&0&0&0&-6&0&0\\
-22&0&0&0&0&-6&0\\
0&-12&0&0&0&0&-4
\end{pmatrix},
\qquad \det=34560\ne0.
\tag{10}
\]

The analytic implicit-function theorem therefore gives a unique local coefficient solution as a function of \(\varepsilon\). Its coefficients are real for real \(\varepsilon\).

The remaining fifth-root scaling is essential. For \(\zeta^5=1\), the common change

\[
A(z)\mapsto\zeta^{-3}A(\zeta z),
\qquad B(z)\mapsto B(\zeta z)
\tag{11}
\]

preserves \(B(0)=1\), sends \(\varepsilon\mapsto\zeta^{-3}\varepsilon\), and leaves \(\delta\) unchanged. By local uniqueness, the analytic functions in (8) have the forms

\[
\begin{gathered}
\delta=f(\varepsilon^5),\qquad
a=\varepsilon^2\widetilde a(\varepsilon^5),\qquad
b=\varepsilon^4\widetilde b(\varepsilon^5),\\
c_4=\varepsilon^2\widetilde c_4(\varepsilon^5),\qquad
c_3=\varepsilon^4\widetilde c_3(\varepsilon^5),\qquad
c_2=\varepsilon\widetilde c_2(\varepsilon^5),\qquad
c_1=\varepsilon^3\widetilde c_1(\varepsilon^5).
\end{gathered}
\tag{12}
\]

In particular \(\delta=O(\varepsilon^5)\). To obtain the first coefficients, the equations at \(\lambda=1\) are

\[
\begin{aligned}
b&=-5\varepsilon c_1,\\
a&=-9\varepsilon c_2-5bc_1,\\
0&=3\varepsilon c_3+2bc_2+ac_1,\\
c_1&=-7\varepsilon c_4-5bc_3-3ac_2,\\
c_2&=-5\varepsilon-\tfrac{11}{3}bc_4-\tfrac73ac_3,\\
c_3&=-\tfrac{11}{3}b-\tfrac73ac_4,\\
c_4&=-3a.
\end{aligned}
\tag{13}
\]

For the third equation, restore the leading change \(15\delta\) in the original equation (9). The grading (12) then gives successively

\[
\begin{aligned}
c_2&=-5\varepsilon+O(\varepsilon^6),&
a&=45\varepsilon^2+O(\varepsilon^7),\\
c_4&=-135\varepsilon^2+O(\varepsilon^7),&
c_1&=1620\varepsilon^3+O(\varepsilon^8),\\
b&=-8100\varepsilon^4+O(\varepsilon^9),&
c_3&=43875\varepsilon^4+O(\varepsilon^9).
\end{aligned}
\tag{14}
\]

The remaining equation is

\[
15\delta
-24\varepsilon c_3-16bc_2-8ac_1
+O(\varepsilon^{10})=0.
\]

Consequently

\[
\boxed{\delta=152280\varepsilon^5+O(\varepsilon^{10}).}
\tag{15}
\]

The quotient coordinate \(x=\varepsilon^5\) therefore satisfies \(\delta=f(x)\) with \(f'(0)=152280\ne0\). For each small nonzero \(\delta\), the five values of \(\varepsilon\) are exactly the five common-scale choices (11). They are one relative physical branch, not five branches. Together with the classification (7), this proves uniqueness of the escaping relative branch.

## Assignment by a sign

The accessory coordinates of the stationary-cover theorem are

\[
r=\frac b{a^2},\qquad q=\frac{\varepsilon}{a^3}.
\tag{16}
\]

Equations (14)–(15) give

\[
\boxed{
r=-4+O(\lambda-1),
\qquad
q=\frac{376}{225(\lambda-1)}+O(1).
}
\tag{17}
\]

For real \(\lambda<1\) sufficiently close to one, choose the real solution \(\varepsilon<0\). The escaping branch is a real accessory branch and has \(q<0\).

The stationary-cover theorem gives seven holomorphic branches on \(|\lambda|<1\). Its [chart-clearance argument](finite-beta-three-minority-stationary-cover-41.md#chart-clearance) additionally proves that the quadratic coefficient of \(A\) never vanishes there; this is stronger than physical root regularity alone. In the constant-term-one gauge used in that argument, loss of the quadratic coefficient with a nonzero linear coefficient would send \(r\) to infinity, contrary to the nonvanishing leading coefficient of the degree-seven accessory polynomial. Simultaneous loss of both coefficients would give \(A=z^3+1\). The descending \(B\)-recursion is nonresonant in the open disk and then leaves only degrees five and two, forcing \(B(0)=0\), also excluded. The condition that the quadratic coefficient is nonzero is invariant under common nonzero scaling and therefore applies to (16).

Also \(A(0)\ne0\), so the scale-invariant ratio \(q=A(0)/a^3\) is holomorphic, finite, and nonzero on the disk. The escaping real branch agrees with its complex conjugate near the real endpoint; uniqueness of analytic continuation makes it a real branch along the complete interval \(0\le\lambda<1\). Its sign of \(q\) cannot change there.

At zero coupling the three real relative states are

| \(r(0)\) | \(q(0)\) | Minority word |
| --- | --- | --- |
| \(\sqrt2-1\) | \((\sqrt2-1)^3>0\) | Three consecutive sites |
| \(1\) | \(1>0\) | The remaining real state |
| \(-1-\sqrt2\) | \(-(1+\sqrt2)^3<0\) | Cyclic gaps \(3,2,3\) |

The first and third rows can be checked without elimination. Before fixing the quadratic coefficient, their minority polynomials are respectively

\[
z^3+(1+\sqrt2)z^2+(1+\sqrt2)z+1,
\qquad
z^3+(\sqrt2-1)z^2+(1-\sqrt2)z-1.
\tag{18}
\]

Their roots are subsets of the eighth roots of unity. The second polynomial has minority positions \(\{0,3,5\}\); the first has three consecutive positions. The state \(r=q=1\) is represented by \(z^3+z^2+z+1\). The other four states have nonreal \(r\), by the exact zero-coupling factorization in the stationary-cover theorem.

Only the third row has negative \(q\). It is therefore the unique escaping branch. In particular the adjacent branch cannot escape at \(\lambda=1\).

## The escape consumes the simple norm zero

It remains to exclude stationary degeneracy on a branch whose roots stay regular. This does not follow merely from the sign argument.

For the constructed family, \(\operatorname{Res}(A,B)\to\operatorname{Res}(z^3,z^5+1)=1\). Hence the multiplication map \(K\) in the full coefficient pencil stays invertible, including at \(\varepsilon=0\). The normalized polynomial

\[
P(s,\lambda)=\frac{\det H_\theta}{s\det K}
\]

is analytic in \(\varepsilon\) coefficientwise in \(s\). Division by the universal acoustic polynomial and conversion from \(\theta\) to \(s\) introduce no \(\varepsilon\)-denominator. Common root scaling leaves this normalized determinant unchanged. Thus (11) makes each coefficient a holomorphic function of \(x=\varepsilon^5\), and (15) makes it holomorphic in \(\delta=\lambda-1\).

The stationary coefficient tends to zero. Indeed, the minority roots form a small regular triple and the majority roots tend to the regular five-root configuration. The cross entries

\[
(\mathcal B_0)_{ij}
=-\frac{2w_iw_j}{(w_i-w_j)^2}
\]

tend to zero between the two groups. The limiting matrix is the direct sum of the three-root and five-root stationary matrices. Each has its own translation kernel, so this eight-dimensional limit has two zero modes. Equation (3) therefore gives

\[
P_{\rm esc}(0,\lambda)\longrightarrow0.
\tag{19}
\]

Because this factor is holomorphic in \(\delta\), its vanishing order is an integer at least one. Every other branch factor has nonnegative Puiseux order by the finite-coupling boundedness theorem. But (2) has order exactly one in \(\delta\), since \(u-1=2\delta+\delta^2\). Therefore

\[
\operatorname{ord}_{\lambda=1}P_{\rm esc}(0,\lambda)=1,
\qquad
\lim_{\lambda\to1}P_\alpha(0,\lambda)\ne0
\quad(\alpha\ne\mathrm{esc}).
\tag{20}
\]

All six other branches have regular root limits by the escape classification, and (3) makes their stationary optical matrices invertible at those limits. An ordinary root or coefficient chart transverse to common scale now supplies analytic continuation through \(\lambda=1\). The particular accessory chart need not remain valid at the endpoint; its possible loss is distinct from physical root or stationary degeneracy.

This proves regularity and stationary nondegeneracy at \(\lambda=1\) for the adjacent branch and the other five nonescaping branches, while preserving the complete seven-branch calculation until the assignment is established.

## Local frequency consequence

For every \(0<s\le1/4\), batch 42 gives \(N(s,1)\ne0\). All branch factors have finite limits there. Thus each regular branch has \(P_\alpha(s,1)\ne0\), and (20) supplies its nonzero endpoint value at \(s=0\). Compactness in \(s\in[0,1/4]\) gives one open coupling neighborhood of one on which each of the six regular branches has no additional Bloch zero at any physical frequency. The root and logarithmic gauges are bounded on a smaller closed neighborhood, so its physical inverse obeys a uniform \(s\)-weighted bound.

Near \((s,\lambda)=(0,1)\), all six regular factors are analytic units. Every nearby zero of the complete norm is consequently a zero of the escaping factor. In particular the [local spectral curve](finite-beta-three-minority-local-spectral-curve-43.md) is an obstruction for the word with gaps \(3,2,3\); it is not an obstruction for the selected adjacent word. This assigns the boundary zero before applying it to the actual coupling path.

## Complementary fraction

Root inversion \(w_i\mapsto w_i^{-1}\) changes the sign of every quotient in (4), so it sends the same colored cell at coupling \(\lambda\) to a cell at coupling \(-\lambda\). Reflection of three consecutive zero-coupling sites is again the same adjacent word up to a cyclic rotation. Uniqueness of the seven disk branches therefore identifies the inverted adjacent branch with the adjacent branch at the opposite coupling. Its regular, stationary-nondegenerate limit at \(\lambda=1\) gives the same conclusion at \(\lambda=-1\).

Color exchange changes \((n,k)=(3,5)\) into \((5,3)\) and sends \(h\) to \(-h\). Combining it with root inversion consequently produces the complementary adjacent \(5/8\) cell at the original coupling \(\lambda\). No change of the common actual coupling path is required.

The full normalized Bloch matrices obey the exact identity

\[
\mathcal B_\theta(w^{-1})=\mathcal B_\theta(w)^T.
\tag{21}
\]

Choose the inverted logarithms to be the negatives of the original ones. Restoring the diagonal logarithmic gauge then gives \(J_\theta(w^{-1})=J_\theta(w)^T\). Color relabeling adds only a permutation. Thus the two selected fractions have the same singular values and the same physical \(2\)-norm inverse bounds. The endpoint neighborhood, compact actual-path containment, and larger-period folding in the [actual-path note](finite-beta-three-minority-actual-path-inverse-43.md) apply to both fractions with one primitive constant.
