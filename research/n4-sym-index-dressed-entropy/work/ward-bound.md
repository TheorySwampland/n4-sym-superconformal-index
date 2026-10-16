# Ward resummation and boundary estimate

This note continues [macdonald-ward.md](macdonald-ward.md). It proves a uniform bound for one finite-rank commutator, an all-mode bare-derivative bound proportional to partition width, and an all-mode first-order trace bound proportional to rank. The derivative constant remains uniform as one Macdonald radius tends to one. An exact second resummation cancels both the thermal denominator and the Macdonald adjoint factor before taking norms. A bounded composition extension controls all coordinate finite differences with one global prefactor. The all-order trace estimate needed for a fixed transverse radius remains unproved. Consequently the existing zero-spin-difference upper bound is still $2\epsilon\log(1/\epsilon)+O(\epsilon)$, rather than $C\epsilon$. These are new derivations awaiting independent review.

Throughout, the coefficient norm is the independent Wiener norm in the indicated parameter variables. Absolute values at positive real parameters do not replace this norm.

## Exact thermal resummation

Use the notation of [macdonald-ward.md](macdonald-ward.md):

\[
\chi_m=\frac{1-v^m}{1-t^m},\qquad
M_m=p_m,\qquad A_m=M_m^\dagger=m\chi_m\partial_{p_m},
\]

and let $\mathsf P_N$ be diagonal in the stable Macdonald basis, with eigenvalues $r_N(\nu)$. Define the right commutator

\[
\mathfrak c_m(B)=[B,M_m].
\]

The operators $\mathfrak c_m$ commute with one another. Write $\delta_m$ for the transverse single-letter perturbation and set

\[
a_m=\frac{\chi_m\delta_m}{1-u^m},\qquad
b_m=\frac{a_m}{1-a_m}.
\]

For finitely supported occupation vectors $\boldsymbol k=(k_1,k_2,\ldots)$, define

\[
\mathcal T_{N,\boldsymbol k}
=\operatorname{Tr}\!\left[
u^D\left(\prod_m\partial_{p_m}^{k_m}\right)
\left(\prod_m\mathfrak c_m^{k_m}\right)(\mathsf P_N)
\right].
\]

The derivatives in this formula act by operator composition on the output of the nested commutator. They are not derivatives of its matrix entries with respect to a parameter. The exact identity is

\[
\boxed{\quad
\mathcal I_N^U
=H_N\prod_{m\geq1}(1-a_m)^{-1}
\sum_{\boldsymbol k}
\left(\prod_m\frac{b_m^{k_m}}{k_m!}\right)
\mathcal T_{N,\boldsymbol k}.
\quad}
\]

Here and below the identity is formal in the transverse perturbation. An analytic use of the final sum requires an additional bound.

To prove the formula, fix one mode and abbreviate $A=A_m$, $M=M_m$, $c=m\chi_m$, and $q=u^m$. If $B$ has degree $(r-s)m$, cyclicity gives, for $s\geq1$,

\[
(1-q)\operatorname{Tr}(u^D A^r B M^s)
=rc\operatorname{Tr}(u^D A^{r-1}BM^{s-1})
+\operatorname{Tr}(u^D A^r[B,M]M^{s-1}).
\]

Indeed, move the rightmost $M$ to the left, use $Mu^D=q^{-1}u^DM$, and then $MA^r=A^rM-rcA^{r-1}$. Repeating this identity $r$ times with a degree-zero $P$ gives

\[
\operatorname{Tr}(u^D A^r P M^r)
=\frac1{(1-q)^r}
\sum_{k=0}^r
\binom rk\frac{r!}{k!}c^{r-k}
\operatorname{Tr}(u^D A^k\mathfrak c_m^k(P)).
\]

Multiplication by $\delta_m^r/(m^rr!)$, followed by $A^k=c^k\partial_{p_m}^k$, cancels every $c$ and $1-q$ outside $a_m^r$. Finally,

\[
\sum_{r\geq k}\binom rk a_m^r
=\frac{a_m^k}{(1-a_m)^{k+1}}.
\]

The same calculation can be applied successively to each mode: distinct modes have zero creation-annihilation commutator, so the displayed product formula follows.

For the index under study, put $L=tu/v$. The transformed activities simplify to

\[
a_m=\frac{z^m(1-L^m)}{1-(Lz)^m},\qquad
1-a_m=\frac{1-z^m}{1-(Lz)^m},\qquad
\boxed{\quad b_m=\frac{z^m(1-L^m)}{1-z^m}.\quad}
\]

In particular, neither $1-u^m$ nor $1-t^m$ occurs in the denominator of $b_m$. At radii $T,U,V,R$,

\[
\|b_m\|\leq
\frac{R^m\{1+(TU/V)^m\}}{1-R^m}.
\]

This bound permits a nonzero transverse radius as $T,U\uparrow1$, with $V<1$ fixed. It is the trace coefficients $\mathcal T_{N,\boldsymbol k}$, rather than the explicit scalar activities, that remain uncontrolled at all orders.

Replacing $\mathsf P_N$ by the identity annihilates every nonzero nested commutator. The formula then becomes $H_\infty Z(u)\prod_m(1-a_m)^{-1}$, the stable index. Thus every term beyond $\boldsymbol k=0$ is a finite-rank correction.

There is also an exact superoperator form. Let $\mathfrak d_m(B)=\partial_{p_m}B$, with derivative again denoting left operator composition. The relation $[\partial_{p_m},M_n]=\delta_{mn}$ gives

\[
\mathfrak c_m\mathfrak d_n
=\mathfrak d_n\mathfrak c_m+\delta_{mn}\,\mathrm{Id}.
\]

Consequently

\[
\sum_{k\geq0}\frac{b_m^k}{k!}
\mathfrak d_m^k\mathfrak c_m^k
=\exp\!\left[
\log(1+b_m)\,\mathfrak d_m\mathfrak c_m
\right].
\]

The generators for distinct modes commute. The all-order correction is therefore a commuting superoperator semigroup acting on $\mathsf P_N$, whose generator is $B\mapsto\partial_{p_m}[B,M_m]$. This identity alone supplies no analytic operator norm; it records an alternative target for a bound with linear rank cost.

## Uniform first commutator

Transpose the partition labels and use dual Macdonald parameters $(q,s)=(t,v)$. Write

\[
\mathsf P_N^\vee P_\nu(q,s)
=r_N(\nu')P_\nu(q,s),\qquad
\mathsf M_m^\vee P_\nu=p_mP_\nu.
\]

Let $\mathcal R(T,V)$ be a uniform Wiener-norm bound for $r_N(\mu)$ over all $N,\mu$, available from [slab.md](slab.md). Put

\[
D(V)=\max\!\left(1,\frac2{1-V}\right).
\]

The connected Pieri expansion in [normalized-pieri.md](normalized-pieri.md) supplies constants $c>0$ and $z_0=C(V,T)^{-1}>0$ for which the total rooted-polymer weight at each prescribed row is at most $c/2$. These constants can be chosen uniformly over $T<1$ when $V<1$ is fixed. With $\|\cdot\|_{\mathrm B}$ the maximum of row and column coefficient-norm sums,

\[
\boxed{\quad
\|[\mathsf P_N^\vee,\mathsf M_m^\vee]\|_{\mathrm B}
\leq
\frac{\mathcal R(T,V)D(V)c}{2(1-V)}
\,m C(V,T)^m.
\quad}
\]

The bound is independent of the rank and of the source or target degree. The prefactor $\mathcal R(T,V)$ may diverge as $T\uparrow1$; its independence of $m$ is essential to the distinction between a prefactor and a transverse convergence radius.

For the proof, a dual box in row $j$ is an original box added in a row whose old length is $j-1$. The exact norm-ratio difference in [macdonald-ward.md](macdonald-ward.md) therefore gives

\[
\|r_N(\kappa')-r_N(\nu')\|_{T,V}
\leq \mathcal R(T,V)D(V)
\sum_jh_jV^{j-1}
\]

whenever $\kappa/\nu$ is a skew diagram with $h_j$ boxes in its $j$-th dual row. Join the endpoints by a valid sequence of boxes. Inside the cutoff, a single step has norm at most

\[
\mathcal R(T,V)\frac{T+V}{1-V}V^{j-1}.
\]

A first crossing of the original length cutoff occurs in dual row $1$ and costs at most $\mathcal R(T,V)$; all later eigenvalues are zero. Summing the steps proves the assertion. No value of $r_N$ on a nonpartition is needed.

It remains to insert the row mark into the already convergent heap bound. For a pyramid $H$, let $a_{\min}(H)$ be the number of active rows in its unique minimal polymer and $h_j(H)$ the total number of increments in row $j$. Introduce scalar row markers $x_j$ in every polymer activity, with exponent $1$ when $j$ is active. If $Z$ is the scalar clique polynomial, the positive pyramid expansions of the derivatives of $-\log Z$ give

\[
z\partial_z(-\log Z)=\sum_Ha_{\min}(H)w(H),\qquad
x_j\partial_{x_j}(-\log Z)
=\sum_H\mathbf1_{\{j\in A_{\min}(H)\}}w(H).
\]

The two scalar derivatives commute. At total degree $m$,

\[
\sum_{\deg H=m}a_{\min}(H)h_j(H)w(H)
=m\sum_{\deg H=m}
\mathbf1_{\{j\in A_{\min}(H)\}}w(H).
\]

The right side is at most $mc/(2z_0^m)$ by the prescribed-row root estimate. Summing $V^{j-1}$ gives the boxed bound. Only this positive scalar identity uses a logarithm; the noncommutative multiplication expansion still uses the logarithmic derivative, as in [macdonald-cycle.md](macdonald-cycle.md).

This proof does not iterate directly: a second commutator also acts on the local Pieri coefficients. The following extension resolves the separate issue of evaluating diagonal differences away from the partition chamber.

## Bounded composition extension

In dual row coordinates, the eigenvalue factorizes:

\[
r_N(\nu')=\prod_{j\geq1}F_{N,j}(\nu_j),
\qquad
F_{N,j}(n)=\prod_{i=1}^n
\frac{1-t^{N-i+1}v^{j-1}}{1-t^{N-i}v^j}
\quad(0\leq n\leq N).
\]

Extend $F_{N,j}$ to every integer by setting it equal to $1$ below zero, setting $F_{N,1}(n)=0$ for $n>N$, and setting $F_{N,j}(n)=F_{N,j}(N)$ for $n>N$ when $j>1$. For an integer composition $\boldsymbol n$ with finitely many nonzero entries, define

\[
r_N^*(\boldsymbol n)=\prod_{j\geq1}F_{N,j}(n_j).
\]

On partitions inside the cutoff this is the original eigenvalue. On partitions outside it, $\nu_1>N$ forces the first factor to vanish, again giving the original value.

The extension has a coefficient-norm bound independent of rank and composition:

\[
\boxed{\quad
\|r_N^*(\boldsymbol n)\|_{T,V}
\leq\mathcal R_*(T,V)
:=\prod_{a,b\geq0}
\frac{1+T^{a+1}V^b}{1-T^aV^{b+1}}
<\infty.
\quad}
\]

Every numerator or denominator used in the extension belongs to this product at most once. Its logarithm converges because $T,V<1$.

Let $\Delta_jf(\boldsymbol n)=f(\boldsymbol n+\mathbf1_j)-f(\boldsymbol n)$. The single-step estimate holds globally:

\[
\|\Delta_jr_N^*(\boldsymbol n)\|_{T,V}
\leq \mathcal R_*(T,V)D(V)V^{j-1}.
\]

For $0\leq n_j<N$ this follows from the same exact ratio as before. Frozen steps have zero difference. The only nonzero cutoff step is $j=1,n_1=N$, where the bound is $\mathcal R_*$. Thus no negative powers of $t$ or additional cutoff surfaces occur.

The coordinate differences commute. Apply one chosen difference first and bound each remaining difference by twice the supremum norm. Choosing the largest row index among the marks yields

\[
\boxed{\quad
\|\Delta_{j_1}\cdots\Delta_{j_k}r_N^*\|_\infty
\leq
2^{k-1}\mathcal R_*(T,V)D(V)
V^{\max(j_1,\ldots,j_k)-1}.
\quad}
\]

Here the supremum ranges over integer compositions, and each entry is measured in the independent parameter norm. In particular,

\[
\sum_{j_1,\ldots,j_k\geq1}
\|\Delta_{j_1}\cdots\Delta_{j_k}r_N^*\|_\infty
\leq
\frac{2^{k-1}\mathcal R_*(T,V)D(V)k!}{(1-V)^k}.
\]

To see the last bound, group tuples by their largest entry and use

\[
\sum_{J\geq1}\big(J^k-(J-1)^k\big)V^{J-1}
\leq\frac{k!}{(1-V)^k}.
\]

This estimate contains only one global factor $\mathcal R_*$. It controls all coordinate finite differences, but it is not yet an estimate of all operator commutators: nonconstant Pieri coefficients create additional overlapping-support terms when commutators are iterated.

## Bare one-box derivative

There is an exact cancellation in the derivative operator that a norm of the adjoint followed by a norm of $\chi_1^{-1}$ misses. Fix dual parameters $(q,s)$, with radii $Q<1$, $S<1$. For a removable row $i$ of a partition $\lambda$, let

\[
g=\lambda_i-\lambda_{i+1}\geq1,\qquad
a_d=\lambda_i-1-\lambda_{i+d}\quad(d\geq1),
\]

and set

\[
b(a,d)=\frac{1-q^as^{d+1}}{1-q^{a+1}s^d}.
\]

The coefficient $D_i=[P_{\lambda-\mathbf1_i}]\partial_{p_1}P_\lambda$ is

\[
\boxed{\quad
D_i=
\frac{b(0,0)}{b(g-1,0)}
\prod_{d\geq1}\frac{b(a_d,d)}{b(a_{d+1},d)}.
\quad}
\]

The product is finite after cancellation of its constant tail. To obtain it, specialize the one-variable skew branching formula to one box. The derivative is the coefficient of the added variable. By the skew $P/Q$ conversion and the column formula for the branching coefficient, only the existing boxes in the removed row survive. Grouping those boxes by leg length telescopes their arm lengths into the displayed formula. The source identities are [Macdonald, equations (4.12) and (5.12)](https://www.mat.univie.ac.at/~slc/opapers/s20macdonald.pdf).

The first factor is

\[
\frac{b(0,0)}{b(g-1,0)}
=[g]_q\frac{1-s}{1-sq^{g-1}},\qquad
[g]_q=1+q+\cdots+q^{g-1}.
\]

Each later factor has coefficient norm at most

\[
\frac{(1+S^d)(1+S^{d+1})}
{(1-S^d)(1-S^{d+1})}.
\]

Consequently, with

\[
J(S)=\prod_{d\geq1}\left(\frac{1+S^d}{1-S^d}\right)^2<\infty,
\]

one has the uniform estimate

\[
\boxed{\quad
\|D_i\|_{Q,S}\leq J(S)[g]_Q\leq J(S)g.
\quad}
\]

This is independent of $Q<1$, rank, and the remaining row lengths. The outgoing column sum from $\lambda$ is at most $J(S)\lambda_1$. The incoming row sum at $\mu$ is at most $J(S)(\mu_1+c_+(\mu))$, where $c_+(\mu)$ counts addable rows. Thus the degree-block norm grows at most linearly in the degree.

Linear growth cannot be replaced by a uniform bound, or by the earlier square-root corner bound. Already

\[
\partial_{p_1}P_{(n)}
=\frac{1-s}{1-sq^{n-1}}[n]_qP_{(n-1)},
\]

whose coefficient tends to $n$ as $q\uparrow1$ at fixed $s<1$. This obstruction concerns the unnormalized bare derivative, not the normalized Macdonald multiplication operator. It explains why exact removal of the adjoint factor does not by itself establish a fixed transverse radius.

For a single-row partition, cancellation is also explicit for every mode:

\[
\partial_{p_m}P_{(n)}
=\frac{1-s^m}{m(1-q^m)}
\prod_{r=n-m+1}^n\frac{1-q^r}{1-sq^{r-1}}
\,P_{(n-m)}.
\]

One of the $m$ consecutive integers in the product is divisible by $m$. Cancelling that numerator against $1-q^m$ before taking norms gives, for $n\geq m$,

\[
\left\|[P_{(n-m)}]\partial_{p_m}P_{(n)}\right\|_{Q,S}
\leq\frac{n}{m^2}\left(\frac2{1-S}\right)^m.
\]

The next argument extends the width estimate to every partition and every mode.

## All-mode derivative bound by width

Fix $0<S<1$. Let $\|\cdot\|_{1,S}$ mean the joint coefficient norm

\[
\|f\|_{1,S}=\sum_{a,b\geq0}|[q^as^b]f|S^b.
\]

For partitions of width at most $N$, define

\[
D^P_{m;\nu\kappa}
=[P_\nu(q,s)]\partial_{p_m}P_\kappa(q,s).
\]

There is a constant $C(S)<\infty$, independent of rank, degree, and the $q$ radius, such that

\[
\boxed{\quad
\max\!\left(
\sup_{\kappa:\kappa_1\leq N}\sum_{\nu:\nu_1\leq N}
\|D^P_{m;\nu\kappa}\|_{1,S},
\sup_{\nu:\nu_1\leq N}\sum_{\kappa:\kappa_1\leq N}
\|D^P_{m;\nu\kappa}\|_{1,S}
\right)
\leq \frac{N C(S)^m}{m^2}.
\quad}
\]

The sums may first be restricted to partitions of length at most $L$; the proof is uniform in $L$, and monotone convergence removes that restriction. The norm at $q$ radius one is part of the conclusion, rather than a pointwise limit on the positive real axis.

### Elementary multiplication in the Q basis

Put $Q_\lambda=b_\lambda P_\lambda$. For a legal vertical strip $\kappa=\nu+\mathbf1_A$ in $L$ rows, ordinary Pieri multiplication and the hook ratio give

\[
[Q_\kappa](e_{|A|}Q_\nu)
=\prod_{i\in A}H_i(\nu_i)
\prod_{\substack{i<j\\ i\in A,\ j\notin A}}
F(\nu_i-\nu_j+1,j-i),
\]

where

\[
H_i(n)=\frac{1-q^{n+1}s^{L-i}}{1-q^ns^{L-i+1}},
\qquad
F(a,d)=
\frac{(1-q^as^{d-1})(1-q^{a-1}s^{d+1})}
{(1-q^as^d)(1-q^{a-1}s^d)}.
\]

For completeness, a hook-product factorization that verifies the cancellation is obtained from

\[
f(a,d)=\frac{(q^as^{d+1};q)_\infty}
{(q^{a+1}s^d;q)_\infty},
\qquad
b_\nu=
\prod_{i=1}^L\frac{f(0,0)}{f(\nu_i,L-i)}
\prod_{i<j}\frac{f(\nu_i-\nu_j,j-i)}
{f(\nu_i-\nu_j,j-i-1)}.
\]

In $b_\nu/b_\kappa$, an inactive upper row and active lower row contribute $F^{-1}$, cancelling the ordinary $P$-Pieri factor. An active upper row and inactive lower row leave $F(\nu_i-\nu_j+1,j-i)$. The one-row factors leave $H_i$. Although the auxiliary infinite products are initially interpreted for $|q|<1$, the resulting rational formula has the displayed regular denominators.

Extend the formula to integer compositions by setting a reverse pair factor to $1$ when its gap is negative and setting $H_i(n)=1$ for $n<0$. Additionally insert a wall factor equal to zero when $i\notin A$, $i+1\in A$, and $\nu_i-\nu_{i+1}\leq0$, and equal to one otherwise. Every illegal departure from the partition chamber is killed by an adjacent wall. The extension consists of local active-site factors and pair factors $1+g$; disjoint supports commute.

Let

\[
h=\frac2{1-S},\quad
B=\frac{(1+S)^2}{(1-S)^2},\quad
b_d=\max(\mathbf1_{\{d=1\}},BS^{d-1}),\quad
K=2\sum_{d\geq1}b_d.
\]

Uniformly over the extended lattice,

\[
\|H_i\|_{1,S}\leq h,\qquad
\|g_{ij}\|_{1,S}\leq b_{j-i}.
\]

Thus a connected polymer $\gamma$ has majorant $w_\gamma=h^{r_\gamma}\prod_{e\in\gamma}b_{|e|}$, where $r_\gamma$ is its number of active rows. The same logarithmic-derivative heap identity as in [macdonald-cycle.md](macdonald-cycle.md) expresses $p_m$ multiplication in the $Q$ basis as signed degree-$m$ pyramids weighted by $r_{\min}$.

One admissible radius is

\[
\delta=\frac1{4e(K+1)},\qquad
z_*=\frac{\delta}{h\exp(1+K+2eK)}.
\]

The active- and inactive-root tree bounds

\[
U=z_*h e^{1+K}e^{KV},\qquad V=e\,e^{KU}
\]

have $U\leq\delta$, $V\leq2e$, and site activity at most $U+V-e<1/2$. The existing rooted-pyramid estimate therefore applies at $z_*$, with root-polymer cost $z_*^{r_\gamma}w_\gamma e^{|\operatorname{supp}\gamma|}$. Here $V$ in the two tree equations is a tree majorant, not the original fugacity radius.

### Marking the q derivative

With $\alpha=(1+S)/(1-S)$, direct differentiation gives sufficient bounds

\[
\|q\partial_q g_{ij}\|_{1,S}
\leq\alpha(\delta_{ij}+1)b_{j-i},\qquad
\|q\partial_qH_i(n)\|_{1,S}
\leq h\alpha(n+1)S^{L-i}.
\]

The wall factors have zero derivative. For a degree-$m$ heap beginning at $\nu$, all intermediate coordinates are $\nu_i+k_i$ with $0\leq k_i\leq m$. A differentiated polymer product is consequently bounded by its undifferentiated majorant times the sum of the polymer marks

\[
\beta_\gamma=\alpha\left[
\sum_{i\in A_\gamma}(\nu_i+m+1)S^{L-i}
+\sum_{(i,j)\in E_\gamma}(\nu_i-\nu_j+m+1)
\right].
\]

The same bounds hold for a fixed target, using its gaps instead and the same allowance $m$ for intermediate shifts.

All active sites in a heap with partition endpoints lie in the endpoint corner set $\mathcal S_m$, whose size is at most $m(W+1)$ when the endpoint has width $W$; see [corner-insertion.md](corner-insertion.md). Restrict the polymer alphabet accordingly. For any additive polymer mark $\beta$, commuting the two scalar derivatives of the clique polynomial gives

\[
\sum_{\deg H=m}r_{\min}
\left(\sum_{\gamma\in H}\beta_\gamma\right)w_H
=m\sum_{\deg H=m}\beta_{\min}w_H.
\]

Thus a derivative mark can be placed on the unique minimal polymer before summing. This prevents an erroneous extra multiplication by the number of corners.

A forced edge retains its distance decay:

\[
\sum_{\gamma:e\in E_\gamma}
z_*^{r_\gamma}w_\gamma e^{|\operatorname{supp}\gamma|}
\leq b_{|e|}UV
\]

for a prescribed active endpoint. To prove this, every connected graph containing $e$ has a spanning tree containing $e$. Bound the unused edges by $\exp(K|A_\gamma|)$ and cut the forced edge in that tree. The two remaining components are bounded by the active-root and inactive-root tree sums $U,V$, while the edge itself keeps $b_{|e|}$. Dropping distinct-label restrictions only enlarges the nonnegative sum. Allowing both active orientations costs at most a factor two. The corresponding forced-active-site bound is $U$.

The marked sums now have only linear width cost. The one-body part is at most $\alpha U(W+m+1)/(1-S)$. For pair gap marks,

\[
\sum_{i<j}(\nu_i-\nu_j)b_{j-i}
\leq W\sum_{d\geq1}d\,b_d,
\]

because $\sum_i(\nu_i-\nu_{i+d})\leq dW$. For the constant part, the active endpoint is in $\mathcal S_m$, giving at most

\[
2(m+1)|\mathcal S_m|\sum_{d\geq1}b_d.
\]

The rooted marked activity is therefore at most

\[
C_1(S)\{W+m+1+m(m+1)(W+1)\}.
\]

After the extra factor $m$ from rooting the mark and the factor $z_*^{-m}$, polynomial factors in $m$ can be absorbed into an exponential constant. Both fixed-source and fixed-target $Q$-multiplication sums satisfy

\[
\sum\|q\partial_q a^Q_{m;\kappa\nu}\|_{1,S}
\leq (W+m+1)C_2(S)^m.
\]

This estimate has no length-cutoff cost. In particular, a long zero block permits active rows only in its first $m$ positions, while the one-body mark has the summable weight $S^{L-i}$.

### Division at roots of unity

Adjointness gives the exact relation

\[
a^Q_{m;\kappa\nu}
=m\,\frac{1-q^m}{1-s^m}\,D^P_{m;\nu\kappa}.
\]

Every derivative coefficient is regular at every $q$ root of unity for $|s|<1$. Indeed the integral form $J_\lambda=c_\lambda P_\lambda$ has polynomial coefficients, where

\[
c_\lambda=\prod_{\square\in\lambda}
(1-q^{a(\square)}s^{\ell(\square)+1})
\]

does not vanish on $|q|\leq1$, $|s|<1$. Finite-degree triangular inversion preserves regularity. Polynomiality follows, for example, from the integral-form monomial formula in [Haglund–Haiman–Loehr, §8](https://arxiv.org/abs/math/0409538).

The needed coefficient division has a simple bound. If $f$ vanishes at all $m$-th roots of unity and $\|q\partial_qf\|_{1,S}<\infty$, then

\[
\left\|\frac{f}{1-q^m}\right\|_{1,S}
\leq\frac1m\|q\partial_qf\|_{1,S}.
\]

For each coefficient of $s$ and each residue class $r$ modulo $m$, the coefficients $f_{r+jm}$ sum to zero. The quotient coefficient at $r+km$ is therefore the negative tail sum $\sum_{j>k}f_{r+jm}$. Summing the absolute tails costs at most $j\leq(r+jm)/m$, proving the inequality.

Apply it entrywise to the preceding $Q$-multiplication bound and use $\|1-s^m\|_S\leq2$. This yields

\[
\sum\|D^P_{m;\nu\kappa}\|_{1,S}
\leq\frac{2(W+m+1)C_2(S)^m}{m^2}.
\]

On width at most $N\geq1$, $W+m+1\leq N(m+2)$. Absorbing $2(m+2)$ into $C(S)^m$ proves the boxed theorem for both row and column sums.

## Linear rank cost at first order

The derivative estimate gives more when it is paired with the same transition that occurs in the commutator. Apply the thermal resummation in the dual basis; the scalar activities $a_m,b_m$ are unchanged because duality replaces $\chi_m$ by its inverse and $\delta_m$ by $\chi_m^2\delta_m$. Write

\[
\mathcal T_{N,1}^\vee
=\operatorname{Tr}\!\left(u^D\partial_{p_1}
[\mathsf P_N^\vee,\mathsf M_1^\vee]\right).
\]

There is a finite $A(V)$, independent of $T<1$, bounding each one-box multiplication coefficient in the dual basis. For example, the distance majorant of [normalized-pieri.md](normalized-pieri.md) gives

\[
A(V)=\exp\!\left(\sum_{d\geq1}\log(1+\overline b_d(V))\right),
\qquad
\overline b_d(V)=
\max\!\left(\mathbf1_{\{d=1\}},
\frac{(1+V)^2V^{d-1}}{(1-V^d)^2}\right).
\]

The resulting trace bound is

\[
\boxed{\quad
\|\mathcal T_{N,1}^\vee\|_{T,U,V}
\leq
\mathcal R(T,V)D(V)A(V)J(V)Z(U)
\left(N+\frac1{1-V}\right).
\quad}
\]

Indeed, the diagonal trace sums over a box added in row $j$ and then removed in the same row. Its three factors are the eigenvalue difference, the raising coefficient, and the bare derivative coefficient. Their norm is at most

\[
\mathcal R(T,V)D(V)V^{j-1}
\,A(V)J(V)(\nu_j-\nu_{j+1}+1).
\]

A nonzero raising commutator has source width $\nu_1\leq N$, because the dual cutoff is $\nu_1\leq N$, and adding boxes cannot return an excluded partition to it. Thus

\[
\sum_{j\geq1}V^{j-1}(\nu_j-\nu_{j+1}+1)
\leq N+\frac1{1-V}.
\]

Finally, the thermal sum over the allowed source partitions is bounded by $Z(U)$. This establishes the boxed inequality without replacing a trace by unrelated operator norms.

The all-mode derivative theorem upgrades this to every first-order mode. Define

\[
\mathcal T_{N,m}^\vee
=\operatorname{Tr}\!\left(u^D\partial_{p_m}
[\mathsf P_N^\vee,\mathsf M_m^\vee]\right).
\]

A nonzero raising commutator has source width at most $N$ and target width at most $N+m$. The derivative row norm on that block is at most $(N+m)C_D(V)^m/m^2$. Pair it with the column norm of the first commutator and sum the source partitions thermally. This gives, after enlarging the exponential constant,

\[
\boxed{\quad
\|\mathcal T_{N,m}^\vee\|_{T,U,V}
\leq M(T,U,V)(N+m)C_*(V)^m,
\quad}
\]

where $M$ is independent of $N,m$ and $C_*$ is independent of $T,U<1$. For example, $M$ may include $\mathcal R(T,V)Z(U)$ and the explicit first-commutator prefactor. The diagonal pairing is legitimate because, for a fixed source, the sum of products of two coefficient norms is bounded by the derivative row norm times the commutator column norm.

Consequently the sum of all first-order terms $\sum_m b_m\mathcal T_{N,m}^\vee$ converges with an $O(N)$ bound whenever

\[
C_*(V)\max(R,R\,TU/V)<1.
\]

This condition permits a fixed positive radius as $T,U\uparrow1$. Such a first-order cost is compatible with zero $N^2$ pressure. It does not control terms involving two or more commutators, or the logarithm of the full trace.

## Obstruction to simpler trace estimates

The occupation weights from [macdonald-ward.md](macdonald-ward.md) are

\[
w_m=u^m+\frac{z^m(1-u^m)(1-(tu/v)^m)}{1-(tuz/v)^m}.
\]

They do not remain in the unit disk on the full coefficient torus at a fixed positive transverse radius. Choose $t=T>0$, $v=V>0$, $u=-U$, $z=-R$, with $TUR/V<1$. Then

\[
w_1=-U-\frac{R(1+U)(1+TU/V)}{1-TUR/V}.
\]

For every fixed admissible $R>0$, its modulus exceeds one when $T,U$ are sufficiently close to one. Therefore a geometric majorant that treats the occupation diagonal $d_{N,\gamma}$ as a bounded coefficient cannot establish the desired corner domain. This does not prove divergence of the true finite-rank trace: its special diagonal coefficients can have much stronger occupation dependence.

A generic change-of-basis estimate also cannot supply a subexponential replacement. At real positive Macdonald parameters, write $G_n$ for the Gram matrix of the Macdonald scalar product in the degree-$n$ Schur basis. In the normalized power-sum basis its eigenvalues are $\chi_\lambda$, so

\[
\operatorname{cond}(G_n)
\geq \exp\{n|\log\chi_1|-O(1)\}.
\]

Let $S_n$ take Macdonald $P$ coordinates to Schur coordinates. Orthogonality gives

\[
S_n^{\mathsf T}G_nS_n
=\operatorname{diag}(b_\lambda^{-1}).
\]

The subexponential hook estimate in [subexponential-hook.md](subexponential-hook.md) bounds both this diagonal matrix and its inverse by $\exp(O(\sqrt n))$. Hence

\[
\operatorname{cond}(S_n)
\geq\exp\!\left\{\frac n2|\log\chi_1|-O(\sqrt n)\right\}.
\]

This is an obstruction whenever $\chi_1\ne1$, already on the positive real locus. It does not exclude cancellation in the particular diagonal entries of $S_n\operatorname{diag}(r_N)S_n^{-1}$.

## Remaining estimate

A sufficient next statement would control the diagonal closed walks in the thermal resummation, for example

\[
\|\mathcal T_{N,\boldsymbol k}\|_{T,U,V}
\leq M(T,U,V)\left(\prod_m k_m!\right)
K(V)^{\sum_mmk_m},
\]

with $M$ independent of $N,\boldsymbol k$ and $K(V)$ independent of $T,U\uparrow1$. The transformed activities would then yield a rank-independent coefficient norm at a fixed sufficiently small $R>0$. The fugacity cost at a zero-spin-difference boundary point would become $\epsilon\log(R^{-1})$ after the two tangential radii tend to one. To contradict the small-$\epsilon$ comparison entropy $2\pi\epsilon+o(\epsilon)$, the available radius would need to exceed $e^{-2\pi}$; an unspecified small fixed radius would prove a linear upper bound but would not suffice for that comparison.

The first-commutator bound has the needed independence of degree and rank, and its mode growth is uniform in this limit. The all-mode bare derivative estimate preserves the necessary adjoint cancellation and replaces degree growth by width growth, but a direct product estimate still accumulates powers of the width. An all-order argument must use the fact that a derivative returning a commutator transition to the same partition is constrained by that transition. Bounding the derivative and the commutator as unrelated operators discards this constraint. No such all-order estimate is claimed here, and the interior proposition remains unresolved.

Rank-independent convergence is stronger than the entropy problem requires. A bound $\|\mathcal I_N\|\leq M\exp(KN)$, with fixed radii, would also imply zero $N^2$ pressure. Even the elementary hard-cutoff occupation sum $\sum_{n=0}^Nw^n$ has this weaker property when $|w|>1$, although it is not bounded uniformly in rank. The proved first-order trace estimate supports seeking a connected expansion whose logarithm has an $O(N)$ cost. A proof must control its higher connected coefficients at a radius independent of the two closing tangential gaps; the first-order estimate alone does not do so.

The factorial issue is concrete. Summing all row marks in the mixed-difference estimate first costs $k!$. If the $k$ derivatives are then bounded independently by $N^k$, cancellation of the physical $1/k!$ leaves a geometric series in $NR$, which has no useful fixed radius. Joint row marking could instead retain the gap occupations $g_j=\nu_j-\nu_{j+1}$:

\[
\sum_{j_1,\ldots,j_k}
g_{j_1}\cdots g_{j_k}V^{\max(j_1,\ldots,j_k)-1}
\leq\left(\sum_jg_j\right)^k
\leq N^k.
\]

After division by $k!$, this last majorant would sum exponentially in $N$. Establishing that the actual derivative-return paths and all overlapping-support commutator terms admit this joint organization is the missing combinatorial statement. Neither the coordinate-difference bound nor the separate derivative bound establishes it.
