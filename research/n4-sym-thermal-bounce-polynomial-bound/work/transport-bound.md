# Transport of opposite-sign OPE weight

This note supplies a concrete way to formulate the cancellation estimate suggested by the [Riesz bound](riesz-bound.md). It is an exact sufficient criterion for the [specified continuation](../input/117-finite-n-thermal-bounce-polynomial-bound.md), not an estimate already obtained in SYM. The missing input is a rank-uniform bound on the cost of pairing positive and negative dimension weights.

## Finite spectral measure

Fix $r_b<r_0<1$, set $\epsilon=\log(r_0/r_b)$ and $w=\epsilon-i\theta_b$ with $\theta_b=3\pi/4$, and write $b_{\delta,N}=a_{\delta,N}r_0^\delta$. For a finite cutoff $T$, define the signed measure

\[
\mu_{N,T}=\sum_{0<\delta\leq T}b_{\delta,N}\,\delta_\delta.
\]

Here $\delta_x$ denotes a unit point mass at dimension $x$. Equal dimensions are grouped before forming this measure, as required in the problem. For every $T$, suppose one has an exact decomposition

\[
\mu_{N,T}=\nu_{N,T}+\pi_{N,T}^{(1)}-\pi_{N,T}^{(2)},
\tag{1}
\]

where $\nu$ is a signed residual measure, $\pi$ is a nonnegative measure on pairs of positive dimensions $(x,y)$, and $\pi^{(1)},\pi^{(2)}$ are its first and second marginals. The natural choice pairs positive weight at $x$ with negative weight at $y$ and leaves unpaired mass in $\nu$; no such optimal choice is required for the estimates.

For any bounded test function $f$, the finite identity is

\[
\int f\,d\mu_{N,T}
=\int f\,d\nu_{N,T}
+\int[f(x)-f(y)]\,d\pi_{N,T}(x,y).
\tag{2}
\]

Thus large individual coefficients are harmless if their unmatched mass and the change of the relevant test function across matched pairs are controlled.

## Direct endpoint criterion

For $f_w(x)=e^{-wx}$, define

\[
d_w(x,y)=|e^{-wx}-e^{-wy}|.
\]

Since $|f_w|\leq1$ on positive dimensions, (2) gives

\[
\left|\sum_{0<\delta\leq T}b_{\delta,N}e^{-w\delta}\right|
\leq\|\nu_{N,T}\|_{\mathrm{TV}}+
\int d_w(x,y)\,d\pi_{N,T}(x,y).
\tag{3}
\]

Suppose that for each rank there is a sequence $T_j\to\infty$ with decompositions (1), and that the right side of (3) is bounded by $K_N$, uniformly in $j$. The adopted finite-rank Abel continuation theorem identifies the limit of the dimension-ordered sum, so

\[
|H_N^\gamma(z_b)-1|\leq K_N.
\tag{4}
\]

Consequently $K_N=O(c_N^p)$ proves the requested proposition. No additional power of $N$ is lost in this direct criterion. The radius and transport plan may depend on rank, but the cost bound must have constants independent of rank.

A convenient upper bound, obtained by integrating $f_w'$ along the interval between $x$ and $y$, is

\[
d_w(x,y)
\leq |w|\,|x-y|e^{-\epsilon\min(x,y)}.
\tag{5}
\]

One may also use the bound $d_w(x,y)\leq e^{-\epsilon x}+e^{-\epsilon y}$. Thus a polynomial bound on residual mass plus the exponentially damped first transport moment is sufficient. Unlike taking absolute values of all coefficients, this estimate remembers small dimension splittings. It is still only a sufficient condition: cancellations between different matched pairs may make the endpoint much smaller.

## Uniform Riesz criterion

For $L>0$ let $f_L(x)=(1-x/L)_+$. Then

\[
R_{1,N}(L;r_0)=\int f_L\,d\mu_{N,T}
\qquad(T\geq L).
\]

An elementary calculation gives

\[
\sup_{L>0}|f_L(x)-f_L(y)|
=\frac{|x-y|}{\max(x,y)}=:d_{\mathrm{rel}}(x,y).
\tag{6}
\]

For example, if $x\leq y$, the difference is zero for $L<x$, increases to $(y-x)/y$ as $L$ reaches $y$, and decreases as $(y-x)/L$ for $L>y$. Applying (2), with $|f_L|\leq1$, proves

\[
\mathcal M_{1,N}(r_0)
\leq\sup_j\left[
\|\nu_{N,T_j}\|_{\mathrm{TV}}+
\int d_{\mathrm{rel}}(x,y)\,d\pi_{N,T_j}(x,y)
\right].
\tag{7}
\]

Indeed, for any fixed $L$, take any $T_j\geq L$; terms above $L$ contribute zero to the left side. A polynomial bound on the right of (7) therefore supplies the first-order Riesz hypothesis. At $r_{0,N}=r_be^{1/N}$ it gives the endpoint exponent $q+1$ if that cost is $O(c_N^q)$.

The cofinal cutoffs $T_j$ matter. Requiring a bounded residual at **every** sharp cutoff would reintroduce the defect one is trying to avoid: a cutoff between a nearly canceling pair sees only one large coefficient. A cofinal sequence can include complete finite groups, while (7) still controls every Riesz cutoff $L$. This is not a rearrangement of the OPE: every truncated measure still contains all exact dimensions below its cutoff, and the supplied continuation already converges in that order.

## Resonance example

For the two-term model $b_d=\eta^{-1}$, $b_{d+\eta}=-\eta^{-1}$, take

\[
\nu=0,\qquad \pi=\eta^{-1}\delta_{(d,d+\eta)}.
\]

The residual vanishes, the sharp variation is $2/\eta$, but the relative transport cost is

\[
\int d_{\mathrm{rel}}\,d\pi=\frac1{d+\eta}.
\]

The direct cost is at most $|w|e^{-\epsilon d}$. These recover the collision-stable bounds in the Riesz note even when $\eta$ is exponentially small in rank. A long spectrum containing many such groups would require a bound on the **sum** of their costs, as well as on unmatched weight. Exhibiting one well-behaved group does not control the full thermal OPE.

For the dimension-three problem, this suggests studying the products of thermal coefficient size and anomalous dimension splitting in resonant stress/double-trace groups. An estimate on either factor alone is potentially misleading. The actual eigenvalues, overlaps, possible higher-order clusters, and sum over all groups are unknown here. No transport decomposition with polynomial total cost has been proved for the specified SU(N) theories.

## Research priority

The direct cost in (3) is tailored to one point and may be substantially weaker than an all-angle norm. The Riesz cost in (7) is easier to state without phases and is stable under near-degeneracy. Both give precise targets for a future estimate of coarse-grained thermal data. The [positive spectral model](spectral-obstruction.md) rules out obtaining a universal polynomial cost from strip positivity and convergence alone. A successful construction must use additional properties of the actual SYM OPE.
