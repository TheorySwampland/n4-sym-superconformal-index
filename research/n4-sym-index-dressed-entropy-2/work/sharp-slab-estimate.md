# Sharp slab estimate

Date: 2026-10-28. Status: the proposed sharp original coefficient ceiling is **not obtained**. The new central-corner estimate rules out the stated uniform normalized degree-block route: its optimized canonical cost stays above the actual fixed gravitational entropy. This is a quantitative obstruction for that estimator, not a lower bound for the complete signed thermal sum or the original index. The new derivations await independent review.

## Target and exact comparison

The new target was an original four-charge bound
\[
s_+(2,3,\delta,3)
\leq\pi\sqrt{2\delta}
+O\!\left(\delta\log(1/\delta)\right),
\tag{1}
\]
uniform for sufficiently small fixed \(\delta>0\). Here \(s_+\) retains every integer rank, the rank limit before the shrinking-window limit, and the absolute value of each already-signed coefficient. The previous \(O(\delta\log(1/\delta))\) target and its polynomial-insertion upgrade are not reopened.

The [new gravity witness](../tmp/sharp-slab-gravity.md) gives a strict comparison margin. Set
\[
r=\frac{61}{50},\qquad s=\frac{99\delta}{200},
\qquad B=2r+\frac12=\frac{147}{50},
\]
and take
\[
q_1=q_2=r,\qquad q_3=j_2=s,\qquad
j_1=\frac{2\{r^2B+s(B+s)(B-1)\}}{B+2s}.
\]
The exact sheet invariants satisfy
\[
A=\frac{2sr^2+s^2(B-1)}{B+2s},\qquad
P=(B+s)A.
\]
For \(0<\delta\leq1/20\), the dressing vector
\[
(2-r-s,\ 3-r-s,\ \delta-2s,\ 3-j_1+s,\ 0)
\]
has its first four components strictly positive and projects the core to
\(\alpha_\delta=(2,3,\delta,3)\). Thus \(\alpha_\delta\in\mathscr D\). The same note proves
\[
\boxed{
\pi\sqrt{2+\frac1{300}}\,\sqrt\delta
<
\widehat s_{\rm dress}(\alpha_\delta)
\leq2\pi\sqrt{\frac{5\delta}{7}}
<2\pi\sqrt\delta,
\qquad 0<\delta\leq\frac1{20}.}
\tag{2}
\]
The upper bound applies to the entire gravitational supremum. The [global maximizing-core theorem](geometry-structure.md#global-maximizing-core) states that at every \(\alpha\in\mathscr D\) the fixed supremum is attained with positive entropy, and its equation (10) proves that every such global maximizer has \(q_i>0\) and \(j_1,j_2\geq A/H>0\). The independently established membership \(\alpha_\delta\in\mathscr D\) therefore supplies that theorem's hypothesis. The upper calculation applies to an actual global maximizer, rather than restricting the feasible set by assumption. The lower bound uses the displayed exact core; its sharper limiting coefficient is
\[
\frac{A}{\delta}\longrightarrow
\frac{122793}{245000}>\frac12.
\]
Consequently (1), if proved, would yield a counterexample at one sufficiently small fixed \(\delta\). The choice of \(\delta\) would precede both original limits.

## Complete transfer criterion

The [transfer estimate](../tmp/sharp-slab-transfer.md) specifies a sufficient complete operator hypothesis. Write
\[
C_m^{(d)}(t,v)_{\kappa\nu}
=[P_\kappa](p_mP_\nu)
\sqrt{\frac{b_\nu(t,v)}{b_\kappa(t,v)}},
\]
where \(|\nu|=d\), \(|\kappa|=d+m\), and both finite-rank cutoffs remain. The hook square roots are the holomorphic branches equal to one at the origin. The precise proposed bound is
\[
\boxed{
\sup_{\substack{|t|=T\\|v|=V}}
\|C_m^{(d)}(t,v)\|_{2\to2}
\leq K(T,V)^m\sqrt{d+m+1}
}
\tag{3}
\]
for all modes \(m\geq1\), degrees \(d\geq0\), and integer ranks \(N\). The phases in the supremum are independent, and each matrix contains the complete exact multiplication coefficient, with every internal path already summed.

Let
\[
Q=K^2,\qquad L=\frac{TU}{V},\qquad
\eta_m(R)=
\frac{R^m(1+T^m)(1+U^m)(1+L^m)}
{(1-V^m)(1-(LR)^m)},\qquad
A(R)=\sum_{m\geq1}Q^m\eta_m(R).
\]
The transfer retains the full finite-rank factors \(H_N,R_{N,\kappa}\), every Adams mode, all source multiplicities, and the SU subtraction. It proves
\[
A(R)<1-U
\quad\Longrightarrow\quad
\sup_{N,\ {\rm all\ four\ phases}}|I_N|<\infty
\tag{4}
\]
at fixed admissible radii. The right-hand bound may depend on those radii but not on rank.

Direct four-variable Cauchy extraction then gives
\[
s_+(\alpha_\delta)
\leq-2\log T-3\log U-\delta\log R-3\log V.
\tag{5}
\]
No torus-to-Wiener conversion is needed. If desired, the operator-valued Wiener conversion in the transfer note adds only logarithmic cost under a small radius enlargement, without changing a leading \(1/\beta\) coefficient.

For \(T=e^{-\beta}\), \(U=V=e^{-\delta}\), a bound
\[
\log Q\leq\frac{\gamma}{\beta}
+O\!\left(\log\frac1{\beta\delta}\right)
\]
would give
\[
s_+(\alpha_\delta)
\leq2\sqrt{2\gamma\delta}
+O\!\left(\delta\log(1/\delta)\right).
\tag{6}
\]
The target (1) therefore requires \(\gamma\leq\pi^2/4\) in this route. A one-box upper estimate alone would not establish (3); the lower witness below can nevertheless disprove (3) at that constant.

## Central normalized corner

The [exact normalized-corner calculation](../tmp/sharp-slab-norm-floor.md) uses
\[
\nu=(2L,2L-1,\ldots,1),\qquad
j=L+1,\qquad \kappa=\nu+e_j.
\]
Let \(a=[P_\kappa](p_1P_\nu)\) and \(\chi_1=(1-v)/(1-t)\). The complete row and column hook changes cancel against the exact Pieri coefficient before taking modulus, giving
\[
\boxed{
a^2\frac{b_\nu}{b_\kappa}
=\chi_1
\prod_{d=1}^{L}
\frac{(1-v^{d-1}t^{d+1})(1-v^{d+1}t^{d-1})}
{(1-(tv)^d)^2}.}
\tag{7}
\]
This central addable corner differs from the bottom-row witness in the previous batch. Both changed hook directions contribute to (7).

Take arbitrary \(\beta,\eta>0\), and put
\[
t=i e^{-\beta},\qquad v=-i e^{-\eta},\qquad
h=\beta+\eta,\qquad \xi=\beta-\eta,\qquad
L=\lceil h^{-2}\rceil.
\]
Every product factor in (7) is positive real and equals
\[
\frac{(1+e^{-hd-\xi})(1+e^{-hd+\xi})}
{(1-e^{-hd})^2}.
\]
Since \(|\xi|\leq h\), comparison with \(\coth^2(hd/2)\) has a bounded total logarithmic error. A monotone Riemann sum gives the aspect-ratio-uniform estimate
\[
\boxed{
\log\left|a^2\frac{b_\nu}{b_\kappa}\right|
=\frac{\pi^2}{2h}
+O\!\left(\log\frac1h\right),
\qquad h\downarrow0.}
\tag{8}
\]
Here
\[
\int_0^\infty2\log\coth(x/2)\,dx=\frac{\pi^2}{2}.
\]
The finite-rank normalization does not remove the witness: pad the same partitions to any rank with \(\beta(N-2L)\to\infty\) sufficiently rapidly. The exact finite product \(R_{N,\kappa}\) then satisfies \(\log|R_{N,\kappa}|=o(h^{-1})\). For example, \(N=\lceil h^{-3}/\beta\rceil\) is sufficient. This diagnostic rank choice tests a bound required uniformly at every rank; it does not alter the original entropy limits.

The source degree is
\[
D=|\nu|=L(2L+1)=O(h^{-4}).
\]
An operator norm dominates every matrix entry. Applying (3) at \(m=1,d=D\) would therefore require
\[
K^2(D+2)
\geq\left|a^2\frac{b_\nu}{b_\kappa}\right|.
\]
Thus every \(K\) satisfying the complete hypothesis (3) obeys
\[
\boxed{
\log Q(e^{-\beta},e^{-\eta})
\geq\frac{\pi^2}{2(\beta+\eta)}
-O\!\left(\log\frac1{\beta+\eta}\right).}
\tag{9}
\]
In particular, when \(\eta=o(\beta)\), the necessary leading constant is at least \(\pi^2/2\), twice the value required in (6).

## Optimized estimator floor

The obstruction is not removed by changing the ratio of the first and fourth fugacity radii. In (4), \(\eta_1(R)\geq R\), so \(A(R)<1-U\) requires \(QR<1\). Every canonical cost supplied by (5) through this criterion is consequently at least
\[
2\beta+3\eta+\delta\log Q
\geq
2h+\frac{\pi^2\delta}{2h}
-O\!\left(\delta\log\frac1h\right).
\]
Optimizing for small fixed \(\delta\) gives
\[
\boxed{
\inf\{\text{canonical cost supplied by (3)--(5)}\}
\geq
2\pi\sqrt\delta
-O\!\left(\delta\log(1/\delta)\right).}
\tag{10}
\]
Radii with \(h\) bounded away from zero have a positive fixed canonical cost and cannot lower this asymptotic infimum. The positive leading gap between (10) and the upper bound in (2) proves that this estimator class cannot cross the actual fixed gravitational entropy for sufficiently small fixed \(\delta\).

For comparison, the old connected-edge majorant is already sharp at its own larger constant. In its required anisotropic regime \(T=e^{-\beta}\), \(V=e^{-\eta}\), \(\eta=o(\beta)\),
\[
\beta H(T,V)\longrightarrow
\int_0^\infty2\log\coth(x/2)\,dx
=\frac{\pi^2}{2}.
\]
Its activity formula has \(\log C\geq H\), and the existing choice attains this leading value. Its effective \(Q\) therefore retains \(\beta\log Q\to\pi^2\). Adjusting that tree parameter or applying the global hook prefactor afterward cannot produce the proposed \(\pi^2/4\).

## Scope and stopping decision

The complete transfer in (3)--(6) has no hidden loss from the four-charge extraction, finite-rank normalization, or the torus/Wiener distinction. Its required sharp operator constant is contradicted by (7)--(9), and its optimized cost lies above actual gravity by (2) and (10). This newly named sharp-constant route is stopped.

Equation (10) is a lower bound on the output of this upper-bound procedure. It is not a lower bound on \(s_+\), a bound on the complete signed thermal sum, or a statement that every possible Macdonald estimate has the same loss. A prefactor paid once for a complete correlated insertion could behave differently from one paid separately at every mode; the latter contributes to the source radius and cannot be discarded.

No improved original coefficient ceiling, original lower rate, or fixed-interior counterexample has been obtained. Further work would need an estimate that preserves additional complete signed correlations before a norm; this note does not start another representation of that unestimated sum.
