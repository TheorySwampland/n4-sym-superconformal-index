# Convergence threshold at a double facet

Continuation: [the fixed-radius positive-pressure criterion](corner-positive-pressure-criterion.md) weakens the analytic hypothesis below. A sufficiently small positive pressure at one fixed admissible radius tuple already gives a fixed interior counterexample. The required actual signed coefficient estimate remains open.

This note turns a possible fixed-radius estimate from [ward-bound.md](ward-bound.md) into a precise test of the universal proposition. The geometric calculation is unconditional. The coefficient implication is conditional on a stated zero-pressure bound for the exact index; that bound is not proved here. The resulting threshold depends on both angular radii, and includes negative spin difference.

## Joint facet asymptotic

Fix \(a,b>0\) and \(k>-1\), and put

\[
\alpha_\epsilon=(a,b,\epsilon,k\epsilon).
\]

For all sufficiently small \(\epsilon>0\), this point belongs to the interior domain. The global sheet identity in [facet-entropy.md](facet-entropy.md) gives

\[
\widehat s_{\rm dress}(\alpha_\epsilon)
\leq 2\pi\epsilon\sqrt{1+k}.
\tag{1}
\]

This leading bound is attained asymptotically by a core with no third electric charge. Set

\[
q_1=q_2=q,\qquad q_3=0,\qquad
j_1=(1+k)\epsilon,\qquad j_2=\epsilon,
\qquad c=\frac{k+2}{2}>0,
\tag{2}
\]

and choose \(q>\sqrt{c\epsilon}\) to solve

\[
(q^2-c\epsilon)(1+4q)=(1+k)\epsilon^2.
\tag{3}
\]

The left side increases strictly from zero to infinity on this interval, so the solution exists and is unique. Equation (3) is exactly the specified sheet equation, with

\[
A=\frac{(1+k)\epsilon^2}{1+4q}>0,\qquad
P=\frac{1+k}{2}\epsilon^2>0,\qquad
q_1+q_2+q_3+\frac12=2q+\frac12>0.
\]

All pairwise charge inequalities are strict. Moreover,

\[
0<q-\sqrt{c\epsilon}
=\frac{(1+k)\epsilon^2}
{(1+4q)(q+\sqrt{c\epsilon})}
\leq \frac{1+k}{2\sqrt c}\epsilon^{3/2}.
\tag{4}
\]

Its projected charge is \((q+\epsilon,q+\epsilon,\epsilon,k\epsilon)\). For small enough \(\epsilon\), the first two entries are less than \(a,b\), so nonnegative dressing in \(Q_1,Q_2\) gives \(\alpha_\epsilon\). Consequently

\[
\frac{2\pi\epsilon\sqrt{1+k}}{\sqrt{1+4q(\epsilon)}}
\leq\widehat s_{\rm dress}(\alpha_\epsilon)
\leq2\pi\epsilon\sqrt{1+k}.
\tag{5}
\]

In particular,

\[
\boxed{\quad
\widehat s_{\rm dress}(a,b,\epsilon,k\epsilon)
=2\pi\epsilon\sqrt{1+k}+O_{a,b,k}(\epsilon^{3/2}).
\quad}
\tag{6}
\]

The correction relative to the displayed leading term is nonpositive. All estimates can be made uniform when \(a,b\) range over compact subsets of \((0,\infty)\) and \(k\) over compact subsets of \((-1,\infty)\). No index asymptotic is used.

## Precise zero-pressure hypothesis

Use \(t=x_1,\ u=x_2,\ z=x_3,\ v=y\), with radii \(T,U,R,V\). The second angular fugacity has radius \(TUR/V\). Fix

\[
0<R<V<1,\qquad
\beta=-\log R,\qquad \theta=-\log V.
\tag{7}
\]

Thus \(\beta>\theta>0\). For the exact signed coefficients, define the absolute coefficient norm

\[
Z_N(T,U,R,V)
=\sum_{\mathbf a}|c_N(\mathbf a)|
T^{a_1}U^{a_2}R^{a_3}V^{a_4}.
\tag{8}
\]

Suppose that there are radii \(T,U\) arbitrarily close to one from below, at the same fixed \(R,V\), such that

\[
\limsup_{N\to\infty}\frac1{N^2}\log Z_N(T,U,R,V)=0.
\tag{9}
\]

This is the only coefficient hypothesis. It does not require a bound uniform in \(T,U\) on the norm itself. For example, a bound

\[
Z_N(T,U,R,V)\leq M(T,U,R,V)e^{C(T,U,R,V)N}
\tag{10}
\]

with finite constants at each fixed pair \(T,U\) suffices even if those constants diverge as \(T,U\uparrow1\). The common transverse radii are essential. The order of limits is the large-rank limit first, just as in the question.

The same hypothesis may be established for the \(U(N)\) index: its abelian factor and its inverse have finite coefficient norm at each of these fixed interior radii, so multiplying by either changes (9) by zero. This is the canonical norm transfer proved in [literature.md](literature.md), not a local coefficient transfer.

For any fixed interior \(\alpha\), the elementary weighted coefficient bound gives

\[
s_+(\alpha)
\leq -(\log T)\alpha_1-(\log U)\alpha_2
+\beta\alpha_3+\theta\alpha_4,
\tag{11}
\]

where \(s_+\) is the prescribed upper local rate. Indeed a window of width \(\delta\) costs at most the right side plus \(\delta(|\log T|+|\log U|+\beta+\theta)\); then take the large-rank upper limit and \(\delta\downarrow0\). Letting the radii in (9) approach one gives

\[
\boxed{\quad
s_+(a,b,\epsilon,k\epsilon)
\leq\epsilon(\beta+k\theta).
\quad}
\tag{12}
\]

This reasoning applies also for \(-1<k<0\). The support cone and \(R<V\) keep the relevant weights admissible.

## Counterexample criterion

For \(\theta>0\),

\[
\sup_{k>-1}
\left(2\pi\sqrt{1+k}-k\theta\right)
=\theta+\frac{\pi^2}{\theta},
\qquad
k_*=\frac{\pi^2}{\theta^2}-1.
\tag{13}
\]

If the exact-index hypothesis (9) holds and

\[
\boxed{\quad
\beta<\theta+\frac{\pi^2}{\theta},
\quad}
\tag{14}
\]

choose \(k=k_*\). The gap between the geometric leading coefficient in (6) and the index upper bound (12) is

\[
\Delta=\theta+\frac{\pi^2}{\theta}-\beta>0.
\]

For every sufficiently small but fixed \(\epsilon>0\), (5) therefore gives

\[
\widehat s_{\rm dress}(\alpha_\epsilon)
-s_+(\alpha_\epsilon)\geq\frac{\Delta}{2}\epsilon>0.
\tag{15}
\]

This would refute the universal proposition at a fixed interior point. The last choice of \(\epsilon\) is independent of \(N\); no interchange between \(\epsilon\) and rank has occurred. It can be made explicitly from (4), the feasibility inequality \(q+\epsilon<\min(a,b)\), and \(4\pi\sqrt{1+k_*}\,q<\Delta/2\).

In terms of the radii, the sufficient condition is

\[
\boxed{\quad
R>R_{\rm crit}(V)
:=V\exp\!\left[-\frac{\pi^2}{\log(1/V)}\right].
\quad}
\tag{16}
\]

The largest value of this critical curve is \(e^{-2\pi}\), attained at \(V=e^{-\pi}\). At that point \(k_*=0\), recovering the equal-spin test. At other \(V\), requiring \(R>e^{-2\pi}\) is unnecessarily strong; the correctly chosen spin difference uses (16).

Equivalently, at \(T,U\to1\) put

\[
\beta_p=-\log V=\theta,\qquad
\beta_q=-\log(R/V)=\beta-\theta.
\]

Then the test is simply

\[
\boxed{\quad \beta_p\beta_q<\pi^2.\quad}
\tag{17}
\]

Under the proposed universal equality, an exact zero-pressure region of the form (9) cannot enter (17). This is a necessary consequence of the conjecture, not an independently proved phase boundary for the index.

## Consequence for the next estimate

A fixed positive transverse radius from an all-order Ward bound would already improve the known boundary upper law to a linear one. It need not refute the proposition. To obtain a counterexample by this route, the bound must reach a pair \(R,V\) satisfying (16), or equivalently (17). Conversely, neither failure of a particular norm estimate nor a convergence radius lying below this curve proves the conjecture.

The all-order coefficient hypothesis remains the missing part. The exact resummation and the first-order estimates in [ward-bound.md](ward-bound.md) do not establish (9). This note identifies the quantitative target and preserves the two successive limits in the original question.

One useful coordinate choice near the other Macdonald facet is \(R=Vw\), with \(0<w<1\). At the level of fugacities, put \(z=vw\). Then

\[
f(t,u,vw,v)
=1-\frac{(1-t)(1-u)(1-vw)}{(1-v)(1-tuw)}
\longrightarrow
1-\frac{(1-t)(1-u)}{1-tuw}
\qquad(v\to0).
\]

The limit is a Macdonald specialization, whose existing fixed-radius estimates do not establish a uniform extension in positive \(V\) with \(w\uparrow1\). The counterexample test becomes

\[
\log(1/V)\log(1/w)<\pi^2.
\]

Thus a small-\(V\) approach would have to retain \(w>\exp[-\pi^2/\log(1/V)]\). An extension at a fixed \(w<1\) does not meet the test once \(V\) is sufficiently small. This explains why sharp constants, or an estimate coupling the two approaching facets, matter even after one has proved some nonempty convergence region.
