# Regularized matching-cycle integral

Date: 2026-10-27. Batch 61, from `e96fd06`. The zero-colored graph of a perfect matching on the doubled alphabet has degree at most two on the original labels. Its regularized absolute unitary integral has one inverse-normal factor for each even cycle and none for an odd cycle. Paths cost only logarithms. The estimate is uniform in the cycle length and includes a duplicated edge as a two-cycle.

The [entry](../ENTRY.md) was read in full, and the style-markdown skill is used. This is an elementary analytic derivation, with no numerical calculation, old rerun, or independent review. It estimates an ordinary unitary integral; no inherited-contour identification is asserted.

## Edge and graph

Let \(1/2\le s<1\), \(a=1-s\), and give the circle normalized Haar measure. Define

\[
g_s(t)=\frac{|1-t|}{|1+st|},\qquad |t|=1,
\qquad
L_a=\log(2/a).
\tag{1}
\]

For a finite loop-free multigraph \(G\) of maximum degree two, put

\[
\mathcal A_G(s)
=\int_{\mathbb T^{V(G)}}
\prod_{\{i,j\}\in E(G)}g_s(U_i/U_j)\,
\prod_{i\in V(G)}dU_i.
\tag{2}
\]

The edge orientation is immaterial because \(g_s(t^{-1})=g_s(t)\). Parallel edges are counted with multiplicity. Every nontrivial connected component is a path or a cycle; a pair of parallel edges is a cycle of length two.

For a path with \(e\) edges and a cycle with \(\ell\) edges, the estimates are

\[
\boxed{
\begin{aligned}
\mathcal A_{\mathrm{path},e}(s)&\le(CL_a)^e,\\
\mathcal A_{\mathrm{cycle},\ell}(s)
&\le
\begin{cases}
\dfrac{C}{a}(CL_a)^{\ell-2},&\ell\text{ even},\\[4pt]
C\ell^2(CL_a)^{\ell-1},&\ell\text{ odd}.
\end{cases}
\end{aligned}
}
\tag{3}
\]

The constants are absolute. Consequently, if \(G\) has at most \(N\) vertices and \(c_{\rm ev}(G)\) even-cycle components,

\[
\boxed{
\mathcal A_G(s)
\le a^{-c_{\rm ev}(G)}
\exp\!\left(CN\log(N+L_a+2)\right).
}
\tag{4}
\]

In the original coordinate \(h=1-s^2\), one has \(h/2\le a\le h\). Thus (4) is bounded by \(h^{-c_{\rm ev}(G)}\exp(O(N\log N))\) when \(h\) is an inverse polynomial in \(N\).

## Shifted edge estimates

Move the antipodal peak to the origin by setting

\[
k_s(\phi)=g_s(-e^{i\phi})
=\frac{|1+e^{i\phi}|}{|1-se^{i\phi}|},
\qquad -\pi\le\phi\le\pi.
\tag{5}
\]

Since

\[
|1-se^{i\phi}|^2
=(1-s)^2+2s(1-\cos\phi),
\tag{6}
\]

and \(s\ge1/2\),

\[
k_s(\phi)\le\frac{C}{\sqrt{a^2+\phi^2}},\qquad
\|k_s\|_1\le CL_a,\qquad
\|k_s\|_2^2\le C/a.
\tag{7}
\]

All norms use normalized circle measure. In particular, for \(|\phi|\ge\pi/\ell\),

\[
k_s(\phi)\le C\ell.
\tag{8}
\]

## Path and even cycle

Successively integrate a leaf of a path. Each leaf integration gives \(\|g_s\|_1=\|k_s\|_1\), independently of its adjacent variable. Therefore the path integral is exactly \(\|k_s\|_1^e\).

For a cycle, use the edge phase differences and eliminate the final edge. The integral is the \(\ell\)-fold circle convolution of \(g_s\), evaluated at zero. Since shifting each edge by \(\pi\) shifts the convolution by \(\ell\pi\),

\[
\mathcal A_{\mathrm{cycle},\ell}(s)
=
\begin{cases}
k_s^{*\ell}(0),&\ell\text{ even},\\
k_s^{*\ell}(\pi),&\ell\text{ odd}.
\end{cases}
\tag{9}
\]

For even \(\ell\ge2\), Cauchy–Schwarz gives \(\|k_s*k_s\|_\infty\le\|k_s\|_2^2\). Convolving the remaining \(\ell-2\) nonnegative factors gives

\[
k_s^{*\ell}(0)
\le\|k_s\|_2^2\|k_s\|_1^{\ell-2}
\le\frac{C}{a}(CL_a)^{\ell-2}.
\tag{10}
\]

No factor depending on \(a^{-1}\) is paid separately for each edge.

## Odd cycle

For an odd cycle, the shifted edge phases satisfy

\[
\phi_1+\cdots+\phi_\ell=\pi\pmod{2\pi}.
\tag{11}
\]

The circle triangle inequality implies \(\sum_i|\phi_i|\ge\pi\), with each representative chosen in \([-\pi,\pi]\). At least one edge therefore satisfies \(|\phi_i|\ge\pi/\ell\). On that part of the integration domain, bound its factor by \(C\ell\) using (8). Deleting that edge leaves a path, whose integral is \(\|k_s\|_1^{\ell-1}\). Summing the \(\ell\) possible choices gives

\[
k_s^{*\ell}(\pi)
\le C\ell^2\|k_s\|_1^{\ell-1}
\le C\ell^2(CL_a)^{\ell-1}.
\tag{12}
\]

This proves the odd-cycle bound without a normal pole. Finally, disconnected graph integrals factor, and \(\sum\ell\le N\), so multiplying (3) gives (4).

## Interface with the dense pair correction

The unordered correction associated with the finite-normal Pfaffian deformation is

\[
R_s(t)
=\frac{(1+t)(1+t^{-1})}{(1+st)(1+s/t)}
=\frac{|1+t|^2}{|1+st|^2},\qquad |t|=1.
\tag{13}
\]

It satisfies \(0\le R_s(t)\le1/s\), because the denominator of the middle expression equals \(s\) times its numerator plus \((1-s)^2\). If an unordered pair occurs \(q\in\{0,1,2\}\) times among the zero-colored matching edges, allocate \(R_s^{q/2}\) to those edges. Each edge then has magnitude

\[
\left|\frac{1-t}{1+t}\right|R_s(t)^{1/2}=g_s(t).
\tag{14}
\]

The remaining power \(R_s^{1-q/2}\) is bounded by \(s^{-(1-q/2)}\). Over all unordered pairs it adds at most \(s^{-N(N-1)/2}\), while the allocated matching graph is controlled by (4). This is an estimate after the exact matching expansion and algebraic cancellation of its apparent wall poles. It does not bound the additional colored factors, source, or continuation correction.
