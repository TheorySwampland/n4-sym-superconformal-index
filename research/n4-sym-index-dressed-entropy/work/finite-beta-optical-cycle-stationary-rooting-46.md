# Rooting an optical cycle in the stationary residual

Date: 2026-10-25. Batch 46, baseline `91b79cd`. Every simple directed cycle of the positive optical coefficient matrix can be translated so that its smallest majority vertex becomes the retained constant direction. Cutting that vertex's outgoing edge leaves a path through positive stationary coefficient equations, ending in the retained stationary residual. One term from each equation bounds the original cycle's coefficient product. The resulting exact cycle bound depends only on the vertex sequence, color counts, coupling, and frequency.

This theorem supplies a general stationary restriction missing from the [harmonic-budget counterexample](finite-beta-harmonic-budget-optical-obstruction-46.md). It is an individual-cycle estimate. Different rooted paths can use the same stationary monomial, so no disjointness or aggregate cycle bound is asserted.

The [entry](../ENTRY.md) was reread in full. Inputs are the [positive coefficient chart](finite-beta-escape-positive-coefficient-schur-44.md) and [optical column normalization](finite-beta-optical-frequency-log-convexity-45.md). The derivation is analytic, with no computation, previous-certificate rerun, or independent review.

## Stationary equation and positive edge

Let \(1\le n\le k\), \(l=n+k\), and let an actual positive stationary cell be

\[
A(z)=z^n-\sum_{i=0}^{n-1}a_i z^i,
\qquad
B(z)=z^k+\sum_{j=1}^{k-1}b_jz^j-1,
\qquad a_i,b_j\ge0,
\tag{1}
\]

with \(a_0>0\), \(b_k=1\). Set

\[
\lambda=1+\delta,
\qquad 0<\delta<\frac1{2k},
\qquad c=\lambda l.
\tag{2}
\]

Use ascending degree as the coordinate shared by coefficient rows and columns. Minority column \(A_i\) has coordinate \(i\), and majority column \(B_j\) has coordinate \(n+j\). The optical vertex set is

\[
V_O=\{1,\ldots,n-1,n+1,\ldots,l-1\}.
\tag{3}
\]

For \(v\in V_O\), let

\[
x(v)=
\begin{cases}
a_v,&v<n,\\
b_{v-n},&v>n,
\end{cases}
\qquad
d_0(v)=
\begin{cases}
v(n-v-k\delta),&v<n,\\
(l-v)(v-n-n\delta),&v>n.
\end{cases}
\tag{4}
\]

Also set \(x(0)=a_0\). All the displayed optical pivots are strictly positive. For \(i<n\), \(j\ge1\), define

\[
F_0(i,j)=
-\bigl[(i+j)(i+j-l)+\lambda(ki-nj)\bigr].
\tag{5}
\]

At a fixed output degree \(v=i+j\), this can be written

\[
F_0(i,j)=
\begin{cases}
d_0(v)+cj,&v<n,\\
cj-nk\delta,&v=n,\\
d_0(v)+c(n-i),&v>n.
\end{cases}
\tag{6}
\]

Thus every weight used below is positive. The stationary equations are exactly

\[
d_0(v)x(v)=\sum_{\substack{i+j=v\\0\le i<n,\ 1\le j\le k}}
F_0(i,j)a_i b_j,
\qquad v\in V_O,
\tag{7}
\]

and

\[
\boxed{
nk\delta=\sum_{i+j=n}F_0(i,j)a_i b_j.
}
\tag{8}
\]

Each monomial in (7) gives up to two directed edges. The minority variation gives an upward edge

\[
i\longrightarrow i+j,
\qquad\text{coefficient }b_j;
\tag{9}
\]

the majority variation gives a downward edge

\[
n+j\longrightarrow i+j,
\qquad\text{coefficient }a_i.
\tag{10}
\]

The upward step is \(j\ge1\), and the downward step is \(n-i\in\{1,\ldots,n\}\). Only edges with both vertices in (3) belong to the optical graph. Formula (7) is a sum over monomials, not the sum over both possible derivative edges: this distinction matters when several paths are aggregated.

## Translation and cut

Let \(C\) be any simple directed optical cycle. Every such cycle has both colors, because a path confined to minority vertices strictly increases degree and a path confined to majority vertices strictly decreases degree.

Let its unique smallest majority vertex be

\[
v_*=n+q,\qquad q\ge1.
\tag{11}
\]

Its smallest minority vertex has an incoming edge from a majority vertex: an incoming minority edge would come from an even smaller minority vertex. A downward step is at most \(n\), so

\[
\min_{v\in C,\ v<n}v\ge q.
\tag{12}
\]

In particular \(q\le n-1\). The edge leaving \(v_*\) must lead to a minority vertex; otherwise its target would be a smaller majority vertex. Denote that edge by \(e_0\), and its target by \(v_s\). Its coefficient is

\[
a_i,\qquad i=v_s-q\in\{0,\ldots,n-1\}.
\tag{13}
\]

Translate every vertex by \(-q\). The vertex \(v_*\) becomes \(n\); all other majority vertices remain strictly greater than \(n\). All minority vertices become nonnegative and remain below \(n\). A translated zero vertex can occur only as the target of \(e_0\): equality in (12) forces its predecessor to be \(v_*\) and the downward step to be \(n\).

Delete \(e_0\). What remains is a path starting at \(i=v_s-q\), passing through optical stationary rows, and ending at the retained row \(n\). Its initial positive variable is precisely \(x(i)=a_i\), the coefficient of the deleted edge. No other retained row lies in the path.

For an upward edge, translating changes its minority column from \(i\) to \(i-q\) and leaves its coefficient \(b_j\) unchanged. For a downward edge, translating changes its majority column from \(j\) to \(j-q\) and leaves its coefficient \(a_i\) unchanged. Every remaining edge therefore occurs in the stationary coefficient equation at its translated target.

## Exact stationary path inequality

Let \(\Gamma_C\) be the product of all polynomial edge coefficients around the original cycle, including the coefficient of \(e_0\). For every other edge \(e\), denote its translated edge by \(e'\), and write \(f_0(e')\) for the stationary weight (5) of its corresponding monomial. Define

\[
\boxed{
T_C=
\frac{\displaystyle\prod_{e\in C\setminus\{e_0\}}f_0(e')}
{\displaystyle\prod_{v\in C\setminus\{v_*,v_s\}}d_0(v-q)}.
}
\tag{14}
\]

All factors are positive. The last numerator factor belongs to the residual row (8); it has no pivot denominator. The initial vertex has no denominator either, because its coefficient is the initial variable rather than the output of a stationary equation.

For every intermediate edge of the translated path, retaining one nonnegative term of (7) gives

\[
x(\operatorname{target}e')\ge
\frac{f_0(e')}{d_0(\operatorname{target}e')}
\,\operatorname{coefficient}(e')\,
x(\operatorname{source}e').
\tag{15}
\]

The last edge instead uses one term of (8). Starting from (13), induction along the path proves

\[
\boxed{\Gamma_C T_C\le nk\delta.}
\tag{16}
\]

Zero polynomial coefficients cause no problem: the corresponding cycle weight is zero, and (16) is trivial. No division by a polynomial coefficient is used.

## Optical cycle ratio

For \(0\le\theta\le1/2\), the optical diagonal is

\[
d_\theta(v)=
\begin{cases}
(v+\theta)(n-v-\theta-k\delta),&v<n,\\
(l-v-\theta)(v-n+\theta-n\delta),&v>n.
\end{cases}
\tag{17}
\]

The positive edge weight without its polynomial coefficient is

\[
f_\theta(e)=
\begin{cases}
-\bigl[(i+j+\theta)(i+j+\theta-l)
 +\lambda(k(i+\theta)-nj)\bigr],
 &e:i\to i+j,\\
-\bigl[(i+j+\theta)(i+j+\theta-l)
 +\lambda(ki-n(j+\theta))\bigr],
 &e:n+j\to i+j.
\end{cases}
\tag{18}
\]

Column normalization of the optical block gives \(\mathcal M_\theta D_\theta^{-1}=I-N_\theta\), with \(N_\theta\ge0\). The product around the cycle is

\[
w_C(\theta)=
\Gamma_C\frac{\displaystyle\prod_{e\in C}f_\theta(e)}
{\displaystyle\prod_{v\in C}d_\theta(v)}.
\tag{19}
\]

Combining (16) and (19) yields the coefficient-independent bound

\[
\boxed{
w_C(\theta)\le nk\delta\,R_C(\theta),
\qquad
R_C(\theta)=
\frac{\displaystyle\prod_{e\in C}f_\theta(e)}
{\displaystyle\prod_{v\in C}d_\theta(v)}
\frac{\displaystyle\prod_{v\in C\setminus\{v_*,v_s\}}d_0(v-q)}
{\displaystyle\prod_{e\in C\setminus\{e_0\}}f_0(e')}.
}
\tag{20}
\]

Every factor in \(R_C\) is an explicit quadratic expression in integer vertex coordinates, \(n,k,\delta,\theta\). The polynomial coefficients have disappeared. This exact ratio is valid for every simple optical cycle, every actual positive stationary cell satisfying (1)–(2), and the whole displayed frequency interval.

## A finite cycle-sum criterion

Count each simple directed cycle once, up to cyclic choice of its initial vertex. For any finite nonnegative matrix \(N\), the condition

\[
\sum_C w_C<1
\tag{21}
\]

implies \(\rho(N)<1\). Here cycles of length one, when present, have their usual diagonal weights; the optical matrix has zero diagonal.

For completeness, the determinant expansion of \(I-zN\) is a sum over collections of vertex-disjoint directed cycles, with one minus sign per cycle. If a finite family of cycles has total activity \(S<1\), its compatible-collection polynomial lies between \(1-S\) and one. Induct on the family size: deleting one cycle of activity \(w\) writes the polynomial as the polynomial without that cycle minus \(w\) times the polynomial of cycles compatible with it. Both smaller families satisfy the induction bounds. This proves the claimed interval. Apply this to activities \(z^{|C|}w_C\), \(0\le z\le1\), to obtain

\[
\det(I-zN)\ge1-\sum_C z^{|C|}w_C>0.
\tag{22}
\]

If \(\rho(N)\ge1\), Perron's theorem contradicts (22) at \(z=1/\rho(N)\). This proves (21) without estimating arbitrary long closed walks.

Consequently the rooting ratio gives the explicit sufficient condition

\[
\boxed{
nk\delta\sum_C R_C(\theta)<1
\quad\Longrightarrow\quad
\mathcal M_\theta\text{ is a nonsingular M-matrix}.
}
\tag{23}
\]

The sum is finite and involves only the allowed optical vertex sequences and the quadratic weights in (20). It can include cycles whose polynomial coefficient vanishes, since doing so only enlarges its right-hand bound. No bound on its growth with \(n,k\) is proved here; thus (23) does not yet establish positivity at the required growing-catalog scale. The criterion does not regard distinct rooted stationary paths as disjoint.

## Example and remaining sum

When the cycle has one downward edge of size \(n\), the translated path begins at \(a_0\). Its upward steps form an ordered composition of \(n\), and (20) specializes to the [stationary path bound](finite-beta-stationary-path-optical-cycle-bound-46.md). That note proves an \(O(t/k)\) bound for this class when \(n\) is fixed and \(\delta=t/l^2\), including the particular four-edge cycle that invalidated a budget-only argument.

The separate [two-cycle aggregate theorem](finite-beta-optical-two-cycle-sum-46.md) resolves this counting issue for all cycles of length two: grouping by the shared residual monomial gives a total weight at most \(112tH_{n-1}/l\), uniformly over \(0\le\theta\le1/2\), when \(\delta=t/l^2\) and \(k\delta\le1/4\). That total tends to zero uniformly over the growing catalog for bounded \(t\).

For longer cycles, (20) still requires a useful estimate of the quadratic ratio and an aggregate bound. In particular, distinct cycles, or different translations of related cycles, can root in the same monomial of (8) and can reuse intermediate equations. Equation (16) applies separately to each path; it does not assert that their left sides sum to at most \(nk\delta\).

A bound on a sum of cycle weights, or a positive supersolution for \(N_{1/2}\), would still be needed to obtain the endpoint M-matrix theorem. The current result identifies a general stationary comparison for each cycle and leaves that multiplicity problem explicit. No full-frequency optical stability, final Schur sign, or actual complex-path clearance is inferred here.
