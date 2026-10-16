# Ward semigroup and joint occupation estimate

This note continues [ward-bound.md](ward-bound.md), without changing its all-mode derivative theorem or first-commutator estimate. It proves a bound for the complete second-order mode sum, strengthens the composition finite-difference estimate, and evaluates the occupation majorant that would give a fixed-radius bound if actual closed histories admitted the required assignment. The assignment remains unproved. No fixed positive transverse radius with zero $N^2$ pressure is claimed.

The new results are full derivations awaiting independent review. As before, all coefficient bounds use independent Wiener norms rather than positive real evaluations.

## Exact semigroup and invariant support

Let $\mathsf M_m$ multiply by $p_m$ in the dual Macdonald basis, with parameters $(q,s)=(t,v)$. Let $\mathsf P_N^\vee$ be diagonal with eigenvalue $r_N(\nu')$ and cutoff $\nu_1\leq N$. Define

\[
\mathfrak c_m(B)=[B,\mathsf M_m],\qquad
\mathfrak d_m(B)=\partial_{p_m}B,
\]

where $\partial_{p_m}B$ means left operator composition. The correction in the exact Ward resummation is

\[
\sum_{\boldsymbol k}
\prod_m\frac{b_m^{k_m}}{k_m!}
\operatorname{Tr}\!\left[
u^D\prod_m\mathfrak d_m^{k_m}\mathfrak c_m^{k_m}
(\mathsf P_N^\vee)
\right],
\]

with

\[
b_m=\frac{z^m(1-L^m)}{1-z^m},\qquad L=tu/v.
\]

Because $\mathfrak c_m\mathfrak d_n=\mathfrak d_n\mathfrak c_m+\delta_{mn}\mathrm{Id}$,

\[
\prod_m\sum_{k\geq0}\frac{b_m^k}{k!}
\mathfrak d_m^k\mathfrak c_m^k
=
\exp\!\left[
\sum_m\log(1+b_m)\mathfrak d_m\mathfrak c_m
\right].
\]

All generators commute. This is a formal identity; neither side has been given a sufficiently strong analytic norm here.

There is an invariant support condition. If $B$ vanishes on input partitions of width greater than $N$, then so do $[B,\mathsf M_m]$ and $\partial_{p_m}B$. Multiplication only adds boxes, so it cannot move an excluded input back into the allowed width. Thus every correction has input support in width at most $N$. Its output width need not stay at most $N$, and this distinction prevents direct use of a norm on the width-$N$ space for the entire semigroup.

The mode activities must also retain their special relation. They are power sums of a virtual alphabet:

\[
b_m=p_m(\mathcal Z-L\mathcal Z),\qquad
\mathcal Z=\{z,z^2,z^3,\ldots\},
\]

and

\[
\log(1+b_m)
=\log(1-(Lz)^m)-\log(1-z^m).
\]

In particular, the normal-ordered sum is a plethystic Cauchy kernel with $D_m=m\partial_{p_m}$ and commutator variables $\mathfrak c_m$. Replacing these related mode activities by unrelated independent activities can discard further cancellation. The elementary comparison is

\[
\exp\!\left(\sum_{m\geq1}z^m\partial_{p_m}\right)f[X]
=f[X+z],
\]

whose horizontal-strip branching removes at most one box per column. Separate bounds on its individual derivatives do not retain that support restriction.

## Exact boundary value and exponential prefactor

The finite-rank diagonal operator has a stronger exact property at a root of unity. Let $q=\zeta$ be a primitive $d$-th root and write $N=ad+r$, $0\leq r<d$. All dual Macdonald basis coefficients are regular there for $|s|<1$, by the integral-form argument in [ward-bound.md](ward-bound.md). The row-factor product gives

\[
\boxed{\quad
\mathsf P_N^\vee(\zeta,s)=\mathsf P_r^\vee(\zeta,s).
\quad}
\]

Indeed, if $\nu_1\geq r+1$, the first row factor contains $1-q^{N-r}=0$. If $\nu_1\leq r$, every numerator and denominator depends on $N$ only modulo $d$, and equals the rank-$r$ factor. The basis is the same stable basis on both sides, so equality of all eigenvalues proves the operator identity.

At $q=1$, the remainder rank is zero and the operator is the vacuum projector $\mathsf P_0$. Its exact corrections are

\[
\mathcal T_{N,\boldsymbol k}^\vee\big|_{q=1}
=\prod_m(-1)^{k_m}k_m!.
\]

For one mode, $\mathsf P_0M_m=0$, so the only surviving term of $\mathfrak c_m^k(\mathsf P_0)$ is $(-1)^kM_m^k\mathsf P_0$; applying $\partial_{p_m}^k$ gives the displayed factorial. Different modes factor. Thus the correction sum equals $\prod_m(1+b_m)^{-1}$ and cancels the stable factor $\prod_m(1-a_m)^{-1}$. The normalized index $\mathcal I_N^U/H_N$ is exactly $1$ at $q=1$, coefficientwise in the remaining formal variables. More generally its root-of-unity value has the same normalized trace as rank $r$.

This does not imply a uniform nearby estimate. Already the one-box eigenvalue is

\[
r_N((1))=\frac{1-q^N}{1-sq^{N-1}},
\]

which tends to one as $N\to\infty$ at fixed $|q|<1$, but vanishes at $q=1$ for each finite $N$.

There is nevertheless a useful boundary coefficient norm. At $q$ radius one, keep the finite rank in the product rather than replacing it by an infinite product in that direction. The composition extension satisfies

\[
\boxed{\quad
\|r_N^*\|_{1,V}\leq A(V)^N,\qquad
A(V)=\prod_{j\geq1}\frac{1+V^{j-1}}{1-V^j}<\infty.
\quad}
\]

Every row factor uses at most $N$ factors, each with norm at most $(1+V^{j-1})/(1-V^j)$. Multiplying over rows proves the bound. The distinct-row finite-difference estimates below also hold at $q$ radius one with this $A(V)^N$ in place of $\mathcal R_*(T,V)$. Such exponential rank growth is acceptable for a zero-$N^2$-pressure estimate. It controls the diagonal boundary data, not the full semigroup orbit.

## Complete second-order estimate

Write

\[
\mathcal T_{N,\boldsymbol k}^\vee
=\operatorname{Tr}\!\left[
u^D\left(\prod_m\partial_{p_m}^{k_m}\right)
\left(\prod_m\mathfrak c_m^{k_m}\right)(\mathsf P_N^\vee)
\right].
\]

There are $C(V)<\infty$ and $M(T,U,V)<\infty$, independent of rank and mode numbers, such that

\[
\boxed{\quad
\|\mathcal T_{N,\mathbf e_m+\mathbf e_n}^\vee\|_{T,U,V}
\leq M(T,U,V)(N+m+n)^2C(V)^{m+n}.
\quad}
\]

The radius constant $C(V)$ is independent of $T,U<1$. The prefactor may diverge as either of those radii tends to one.

First, a single multiplication entry has a bound independent of width and degree:

\[
|[P_\kappa](p_mP_\nu)|_{\mathrm W}\leq m C_M(V)^m.
\]

To see this from the existing heap theorem, fix both endpoints. At most $m$ rows are shifted. The minimal active root must be in this fixed set, so the prescribed-row root bound replaces a sum over all corners by a sum over at most $m$ rows. The same dual Pieri constants as in [ward-bound.md](ward-bound.md) are uniform for $|q|\leq1$, $|s|=V$.

For fixed endpoints separated by $h=m+n$ boxes, there are at most $\binom{h}{m}\leq2^h$ possible intermediate diagrams. Each of the four terms in

\[
[[\mathsf P_N^\vee,\mathsf M_m],\mathsf M_n]
=\mathsf P_N^\vee\mathsf M_m\mathsf M_n
-\mathsf M_m\mathsf P_N^\vee\mathsf M_n
-\mathsf M_n\mathsf P_N^\vee\mathsf M_m
+\mathsf M_n\mathsf M_m\mathsf P_N^\vee
\]

contains only one diagonal factor. Hence every entry is bounded by

\[
4\mathcal R_*(T,V)\,mn\,(2C_M(V))^h.
\]

A nonzero entry has source width at most $N$ and target width at most $N+h$. The derivative theorem gives

\[
\|\partial_{p_m}\partial_{p_n}\|_{\mathrm{row},\,\mathrm{width}\leq N+h}
\leq
\frac{(N+h)^2 C_D(V)^h}{m^2n^2}.
\]

Pair this row sum with the entry bound of the double commutator, then sum the source partitions with weight $U^{|\nu|}$. The thermal sum is at most $Z(U)$, proving the boxed estimate after enlarging $C(V)$.

It follows that the entire second-order contribution

\[
\sum_{|\boldsymbol k|=2}
\left(\prod_m\frac{b_m^{k_m}}{k_m!}\right)
\mathcal T_{N,\boldsymbol k}^\vee
\]

converges and is $O_{T,U,V,R}((N+1)^2)$ whenever $C(V)\max(R,R\,TU/V)<1$. This includes repeated modes with their physical factor $1/2!$. The statement is about the coefficient of total commutator order two, not a bound for the full sum.

The same argument makes the all-order loss explicit. Let $k=\sum_mk_m$ and $h=\sum_mmk_m$. Assigning each of the $h$ added boxes to one of $k$ successive multiplication steps bounds the number of intermediate chains by $k^h$. There are at most $2^k$ terms in the nested commutator. Thus, for $k\geq1$,

\[
\boxed{\quad
\|\mathcal T_{N,\boldsymbol k}^\vee\|
\leq
M(T,U,V)(N+h)^k
[C(V)k]^h
\prod_m m^{-k_m}.
\quad}
\]

This proves polynomial rank growth at every fixed order, but its admissible transverse radius decreases with $k$. It does not imply fixed-radius convergence after summing the order.

## Distinct-row finite difference

The composition extension from [ward-bound.md](ward-bound.md) factorizes:

\[
r_N^*(\boldsymbol n)=\prod_{j\geq1}F_{N,j}(n_j).
\]

For $0\leq n\leq N$,

\[
F_{N,j}(n)=
\prod_{i=1}^n
\frac{1-t^{N-i+1}v^{j-1}}{1-t^{N-i}v^j}.
\]

The first factor is set to zero above $N$; the factors with $j>1$ are frozen at $N$; all factors are set to one below zero. This agrees with the original eigenvalue on all partitions.

Define the individual factor majorant

\[
B_j(T,V)=
\prod_{a\geq0}\frac{1+T^{a+1}V^{j-1}}
{1-T^aV^j}.
\]

Then $\|F_{N,j}\|_\infty\leq B_j$ and

\[
\|\Delta_jF_{N,j}\|_\infty
\leq B_jD(V)V^{j-1},
\qquad
D(V)=\max\!\left(1,\frac2{1-V}\right).
\]

The norms include the independent parameter norm and the supremum over the integer coordinate. Repeated differences in the same coordinate cost at most another factor two each. Since $\prod_jB_j=\mathcal R_*(T,V)$, a set $J$ of distinct marked rows with multiplicities $n_j\geq1$ and $k=\sum_{j\in J}n_j$ satisfies

\[
\boxed{\quad
\left\|\prod_{j\in J}\Delta_j^{n_j}r_N^*\right\|_\infty
\leq
\mathcal R_*(T,V)\,
2^{k-|J|}D(V)^{|J|}
\prod_{j\in J}V^{j-1}.
\quad}
\]

This retains a decay factor for every distinct marked row, while still using only one global $\mathcal R_*$. It strengthens the earlier estimate based on the largest marked row.

## Exact occupation summation

The following summation statement is complete, although its hypothesis has not been established for the actual Pieri histories.

Let $g_j\geq0$ be integer gap occupations with $\sum_jg_j\leq N$. Suppose a closed-history contribution of row multiplicity $\boldsymbol n$ admits the bound

\[
\left\|\prod_j\Delta_j^{n_j}r_N^*\right\|_\infty
\prod_j(g_j+1)_{n_j},
\]

and its remaining combinatorial denominator is exactly $\prod_jn_j!$. Here $(a)_n=a(a+1)\cdots(a+n-1)$ is the rising factorial. Then for $0\leq x<1/2$,

\[
\begin{aligned}
&\sum_{\boldsymbol n}
\left(\prod_j\frac{x^{n_j}(g_j+1)_{n_j}}{n_j!}\right)
\left\|\prod_j\Delta_j^{n_j}r_N^*\right\|_\infty\\
&\qquad\leq
\mathcal R_*(T,V)
\prod_{j\geq1}
\left[
1+\frac{D(V)}2V^{j-1}
\left((1-2x)^{-g_j-1}-1\right)
\right]\\
&\qquad\leq
\mathcal R_*(T,V)K(x,V)(1-2x)^{-N}.
\end{aligned}
\]

The first inequality follows by summing each nonzero row multiplicity separately with the distinct-row difference estimate. For the second, put $A=(1-2x)^{-1}$ and $w_j=D(V)V^{j-1}/2$. The elementary bound

\[
1+w_j(A^{g_j+1}-1)
\leq A^{g_j}(1+w_jA)
\]

holds for all $g_j\geq0$ and $w_j\geq0$. Thus one may take the finite constant

\[
K(x,V)=\prod_{j\geq1}(1+w_jA).
\]

This majorant has precisely the desired exponential rank cost and a radius independent of the two closing tangential gaps. The physical use remains conditional because forward and return histories have not yet been assigned to these row multiplicities with only the stated factorial denominator.

The condition on the factorial is substantive. Expanding a global multiplication mode into row moves and expanding its derivative independently can introduce separate ordering factors for the two histories. The physical $1/k!$ does not cancel two independent permutation counts. The proved all-mode derivative bound is already summed over those returns and cannot simply be inserted into the displayed product estimate.

## First overlap in the q-Whittaker limit

There is an exact cancellation in the simplest nontrivial overlapping history. This is a special-parameter calculation, not an extension of the full index to fixed positive transverse radius.

Set the dual parameter $s=0$, retain $q$, and consider only $m=1$. For a partition $\nu$, write $g_i=\nu_i-\nu_{i+1}$. The multiplication and derivative rules become

\[
\mathsf M_1:\quad
a_1=1,\qquad a_i=1-q^{g_{i-1}}\quad(i>1),
\]

\[
\partial_{p_1}P_\nu
=\sum_i[g_i]_q P_{\nu-\mathbf1_i}.
\]

The diagonal eigenvalue depends only on the width $n=\nu_1$:

\[
f(n)=\frac{(q;q)_N}{(q;q)_{N-n}}\quad(0\leq n\leq N),
\qquad f(n)=0\quad(n>N).
\]

Only row $1$ changes this eigenvalue. The first commutator is therefore the row-$1$ shift with coefficient $\Delta f(n)$. The second commutator has only two possible endpoints: $\nu+2\mathbf1_1$ and $\nu+\mathbf1_1+\mathbf1_2$. The second endpoint has coefficient

\[
-(1-q)q^{g_1}\Delta f(n).
\]

Its derivative-return coefficient is

\[
[g_2+1]_q\big([g_1]_q+[g_1+1]_q\big).
\]

Multiplication before taking norms cancels a potentially extra occupation factor:

\[
(1-q)\big([g_1]_q+[g_1+1]_q\big)
=2-q^{g_1}-q^{g_1+1}.
\]

The exact diagonal return is

\[
\begin{aligned}
[\partial_{p_1}^2\mathfrak c_1^2(f)]_{\nu\nu}
={}&\Delta^2f(n)[g_1+2]_q[g_1+1]_q\\
&-\Delta f(n)q^{g_1}[g_2+1]_q
(2-q^{g_1}-q^{g_1+1}).
\end{aligned}
\]

Using $g_1,g_2\leq N$ and the single-factor difference bounds yields

\[
\boxed{\quad
\|\mathcal T_{N,2\mathbf e_1}^\vee\|_{T,U,0}
\leq2\mathcal R_*(T,0)Z(U)(N+1)(N+4).
\quad}
\]

The occupation degree is two, as required for an exponential-in-rank generating function. An unrelated product bound on the overlap coefficient and return coefficient would have retained an unnecessary third gap factor.

## Remaining particle assignment

The relevant conserved quantity is width, interpreted as the number of column particles:

\[
\sum_jg_j=\nu_1.
\]

Adding a box in row $j>1$ transfers a particle from gap $g_{j-1}$ to gap $g_j$. Only a row-$1$ addition injects a new particle. A return derivative moves particles back or removes an injection. Thus row moves cannot be treated as independent oscillators.

A sufficient all-order construction would assign each matched return to one of the original $N$ particles or to an earlier injection. If every new event had cost at most $C(V)$ times the number of currently available particles and earlier events, the resulting bound would have rising-factorial growth such as $C(V)^h(N+c)_k$, rather than an additional independent $k!$ times $N^k$. Division by the physical factorial would then permit a fixed-radius exponential bound.

The distinct-row summation lemma proves the final resummation once such an assignment exists. The explicit q-Whittaker overlap shows how a commutator can provide the factor $1-q$ that removes an extra return occupation. The general heap/Pieri expansion contains longer overlapping supports and all modes; a proof that their q-differences always supply the required reduction has not been found here.

The semigroup formulation leaves a second precise option: construct an invariant operator norm in which $B\mapsto\partial_{p_m}[B,\mathsf M_m]$ has only linear rank cost on the orbit of $\mathsf P_N^\vee$. The existing input-width support is invariant, but separate multiplication and derivative norms give quadratic rank cost and are insufficient.

For the entropy application, a fixed positive radius with any $o(N^2)$ bound would suffice; the coefficient of an $O(N)$ estimate and its prefactor may diverge as $T,U\uparrow1$, because the $N$ limit is taken first. Only the admissible transverse radius must remain fixed. Even such a radius would give only a linear upper bound unless it crosses the quantitative comparison threshold recorded in [corner-threshold.md](corner-threshold.md). The present results do not establish a fixed radius and do not settle the interior proposition.
