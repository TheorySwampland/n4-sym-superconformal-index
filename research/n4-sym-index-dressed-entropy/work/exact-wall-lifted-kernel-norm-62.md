# Exact-wall lifted-kernel norm

Batch 62. Baseline: `8d73475`.

Every actual lifted kernel polynomial in the full signed wall recursion has ordinary coefficient norm at most \((16n)^n\), where \(n=N-1\). The proof uses its contraction forest, not a termwise estimate of the Newton primitive. The inherited period shifts and the kernel jets needed by an anchor-free neutral residue add only \(\exp[O(N\log N)]\).

This removes the kernel-polynomial size as an independent quadratic-pressure obstruction in that sector. The full marked homogeneous rational residue functional is still unbounded. The result also supplies the missing kernel estimate for the neutral-block matching norm in [the companion note](exact-wall-neutral-block-matching-62.md).

## Lifted polynomial

Use [the complete signed recursion](exact-wall-signed-period-recursion-60.md), including its actual annular representatives and all Cartan factors. Set \(n=N-1\). Before evaluating any contracted kernel, keep one formal variable \(X_i\) for the kernel belonging to each original integrated label. When a surviving root \(r\) has a contracted component \(A\), its period shift translates every kernel in that component:

\[
 T_A:X_i\longmapsto X_i-1\quad(i\in A),
 \qquad \Delta_A=T_A-1.
 \tag{1}
\]

The lifted primitive acting on a polynomial \(P\) is

\[
 \mathfrak B_{A,r}P
 =\sum_{j\ge0}\binom{X_r}{j+1}\Delta_A^jP.
 \tag{2}
\]

The sum terminates. This is the same primitive as in the full recurrence: lifting a root shift to its entire contracted component leaves every physical pair invariant. Thus all differences act only on the kernel polynomial. No physical residue coefficient has been bounded or removed in (2).

For each geometric residue path \(\gamma\), its lifted polynomial \(Q_\gamma\) starts from 1 and is obtained by exactly \(n\) such primitives. Earlier residue operations remain outside it in the lifted iterated residue. A moving contraction joins two components; a fixed-site or anchor contraction finishes a component. Consequently the components appearing in (2) form a laminar family: two are disjoint or one contains the other. A later component contains each earlier component that has joined it.

Each primitive raises total degree by at most one, because every difference lowers it by at least one. Therefore

\[
 \deg Q_\gamma\le n.
 \tag{3}
\]

The same statement applies to paths with anchor residues. Local kernel poles affect the subsequent residue evaluation, not the polynomial construction or the bound below.

## Exact finite-sum interpretation

The primitive satisfies

\[
 (1-T_A)\mathfrak B_{A,r}P=P,
 \qquad
 (\mathfrak B_{A,r}P)|_{X_r=0}=0.
 \tag{4}
\]

At an integer input \(X\), write \(M=X_r\) and let \(\mathbf1_A\) be the indicator vector of the component. Telescoping (4) gives

\[
 (\mathfrak B_{A,r}P)(X)=
 \begin{cases}
 \displaystyle\sum_{h=0}^{M-1}P(X-h\mathbf1_A),&M>0,\\[4pt]
 0,&M=0,\\[4pt]
 \displaystyle-\sum_{h=1}^{-M}P(X+h\mathbf1_A),&M<0.
 \end{cases}
 \tag{5}
\]

There are exactly \(|M|\) terms. The root coordinate in each term lies between zero and its former value. Formula (5) is an identity of the original polynomial primitive on the integer lattice; it is not a replacement of the complex physical nome or kernel.

Suppose the initial integer coordinates obey \(|X_i|\le A\). Unwind the nested primitives from the last one to the first. By laminarity, the components already unwound along any current component form an ancestor chain. They have given all its coordinates one common accumulated shift \(S\). Its root value is \(M=X_r+S\).

After one term of (5) is selected, the new common shift lies between \(S\) and \(-X_r\). Starting from \(S=0\), induction therefore gives

\[
 |S|\le A,\qquad |M|\le2A.
 \tag{6}
\]

Disjoint components do not change one another's shifts. Every level of the unwound sum has at most \(2A\) choices, and every terminal summand is \(1\) or \(-1\). Thus

\[
 \boxed{|Q_\gamma(X)|\le(2A)^n\qquad
 (X\in\mathbb Z^n,\ |X_i|\le A).}
 \tag{7}
\]

The forest geometry in (6) is essential. Bounding each finite-difference operator separately would lose the common-shift constraint and produce a much larger estimate.

## Coefficient norm

Expand a polynomial of total degree at most \(n\) in the multivariate Newton basis:

\[
 Q_\gamma(X)=
 \sum_{|\alpha|\le n}c_\alpha
 \prod_{i=1}^n\binom{X_i}{\alpha_i},
 \qquad
 c_\alpha=(\Delta_+^\alpha Q_\gamma)(0).
 \tag{8}
\]

Here \(\Delta_+\) is the ordinary forward coordinate difference, used only for interpolation. Every value entering \(c_\alpha\) lies on the integer grid \(0\le X_i\le n\). Equation (7) with \(A=n\) gives

\[
 |c_\alpha|\le2^{|\alpha|}(2n)^n.
 \tag{9}
\]

The ordinary coefficient \(\ell^1\)-norm of \(\binom Xk\) is exactly one for every \(k\ge0\). For \(k\ge1\), its alternating coefficients have absolute sum \(|\binom{-1}{k}|=1\). The tensor products in (8) also have norm one. There are \(\binom{2n}{n}\le4^n\) multi-indices of total degree at most \(n\), so

\[
 \boxed{
 \|Q_\gamma\|_{\mathrm{coef},1}
 \le4^n2^n(2n)^n=(16n)^n.
 }
 \tag{10}
\]

For \(N=1\), use \(Q=1\) separately. No constant in (10) depends on the pole orders, torsion labels, neutral occupation, or physical nome. The coefficients need not be positive.

## Representative shift and local kernel jet

At a terminal assignment the actual argument of an original kernel may be \(R^{k_i}g_i/b\). Hence

\[
 X_i=\Phi_R(g_i/b)-k_i,
 \qquad
 B_\gamma=\max_i|k_i|.
 \tag{11}
\]

The inherited geometric path has at most \(n\) edges. Each edge has one of the representatives specified in the full recurrence, so its number of period reductions is bounded by a fixed constant. Thus \(B_\gamma=O(N)\) uniformly in paths. This is the actual carried representative shift; no root is moved to a different integration circle.

Translation in the formal variables obeys

\[
 \|Q_\gamma(X-k)\|_{\mathrm{coef},1}
 \le(1+B_\gamma)^n(16n)^n.
 \tag{12}
\]

Choose a fixed generic off-orbit anchor \(b\notin G\), as in [the two-coset anchor analysis](exact-wall-off-orbit-anchor-62.md). At a seedless \(G\)-assignment, the finite set of values \(\Phi_R(g/b)\) and \(D\Phi_R(g/b)\) is bounded. Put

\[
 A_\gamma=\max\!\left(1,\max_i|\Phi_R(g_i/b)-k_i|\right),
 \qquad D_b=\max_{g\in G}|D\Phi_R(g/b)|.
 \tag{13}
\]

Then \(A_\gamma=O(N)\), \(D_b<\infty\), and the constant and linear local kernel jets satisfy

\[
 |Q_\gamma(X)|\le(16n)^nA_\gamma^n,
 \tag{14}
\]

\[
 \boxed{
 \sum_i\left|
 \partial_{t_i}Q_\gamma
 \bigl(\Phi_R(g_je^{t_j}/b)-k_j\bigr)\big|_{t=0}
 \right|
 \le D_b\,n(16n)^nA_\gamma^{n-1}
 =\exp[O(N\log N)].
 }
 \tag{15}
\]

For (15), the sum of the ordinary coefficient norms of all first derivatives is at most \(n\|Q_\gamma\|_{\mathrm{coef},1}\). This includes all actual Bernoulli and representative terms in the linear mark.

More generally, derivatives in \(s\) distinct original offsets are bounded by

\[
 D_*^s n^s(16n)^n A_*^n,
 \tag{16}
\]

whenever the relevant kernel values and first logarithmic derivatives are bounded by \(A_*\ge1\) and \(D_*\). Only a first derivative of each kernel is needed because the offsets are distinct. This is the situation in the neutral-block matching formula: each unmatched block supplies one offset derivative. If \(A_*\) and \(D_*\) are bounded by fixed powers of \(N\), (16) is still \(\exp[O(N\log N)]\), uniformly for \(s\le N\).

## Neutral-sector consequence

For a complete neutral seedless occupation, the physical regular linear jet is zero. A lifted branch therefore has the exact form

\[
 \operatorname{Res}_{\gamma}
 [F_NQ_\gamma\,dt]
 =a(n)\sum_{i<N}k_{\gamma,i}
 \operatorname{Res}_{\gamma}[H_n(t)t_i\,dt],
 \qquad
 \sum_i|k_{\gamma,i}|=\exp[O(N\log N)]
 \tag{17}
\]

by (15). The exact physical scalar calculation in [the neutral occupation compression](exact-wall-neutral-occupation-compression-61.md) gives

\[
 \frac{|C|^{N-1}|a(n)|}{N!}
 =\frac{e^{\alpha N^2}}{|C|N!},
 \qquad
 \alpha=\frac{\log|p^{-19652}|}{400}
 =1.8703503430183346\ldots.
 \tag{18}
\]

Let \(R_N\) be the maximum absolute marked homogeneous rational residue in (17), over the actual neutral seedless paths and labels, with \(R_N=0\) when there are none. The geometric path count is \(\exp[O(N\log N)]\); the off-orbit anchor adds only a fixed number of site classes per step. Therefore the complete sum of these neutral seedless paths obeys the conditional but explicit estimate

\[
 \boxed{
 |\mathcal I_N^{\mathrm{neutral},G}|
 \le e^{\alpha N^2+O(N\log N)}R_N.
 }
 \tag{19}
\]

Equation (19) isolates one remaining quadratic-scale quantity: the complete marked homogeneous rational residue norm. There is no additional unbounded kernel-polynomial norm hidden in it. It is an upper estimate for this specified sector, not a positivity assertion or an estimate for the full index. The \(bG\)-seeded sector, nonneutral residual occupation, and cancellations between sectors remain in the exact original period.

The matching identity gives further control when the inherited flags admit bounded-size neutral internal blocks. Its covariance and kernel factors then have only subquadratic cost on separated center contours. This does not prove that every neutral flag admits that block factorization, and it does not permit erasing center-collision or anchor terms.
