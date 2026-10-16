# Ward particle current

This note develops a finite-particle representation of the dual $s=0$ Macdonald kernel. It gives exact creation and annihilation currents, a local Markov generator with an $\exp(O(N))$ coefficient bound, and an all-order bound for one thermally contracted pair of currents. The latter estimate follows an exact occupation sum; it does not take absolute values of individual forward and return histories. These results do not yet identify or bound the full modewise Gaussian contraction in [ward-kernel.md](ward-kernel.md). In particular, they do not establish a fixed transverse radius for the physical index at positive $s$.

The subsequent [ward-transfer.md](ward-transfer.md) gives the signed multi-current transfer, a uniform many-current bound, and the all-mode stationary identity suggested by the finite-order formulas below. It retains repeated returns. The full Gaussian contraction on independent parameter disks and the positive-$s$ extension remain open.

## Particle convention

Use dual Macdonald parameters $(q,s)$ and set $s=0$. Write

$$
\phi_n=(q;q)_n,
\qquad
r_N(\lambda)=\frac{\phi_N}{\phi_{N-\lambda_1}}
\mathbf1_{\{\lambda_1\le N\}}.
$$

The operator with eigenvalues $r_N(\lambda)$ in the $P_\lambda(X;q,0)$ basis is denoted $B_N$. This is the operator called $\mathsf P_N^\vee$ elsewhere. For a partition of width at most $N$, introduce occupations

$$
g_0=N-\lambda_1,
\qquad
g_i=\lambda_i-\lambda_{i+1}\quad(i\ge1).
$$

Then $\sum_{i\ge0}g_i=N$ and $|\lambda|=\sum_{i\ge1}ig_i$. There are $N$ indistinguishable column particles, including the particles at height zero. Put

$$
b_i|g\rangle=(1-q^{g_i})|g-e_i\rangle,
\qquad
b_i^\dagger|g\rangle=|g+e_i\rangle.
$$

An annihilation from an empty site is zero. Operators at distinct sites commute, and

$$
b_i b_i^\dagger-q b_i^\dagger b_i=1-q,
\qquad
b_i^\dagger b_i=1-q^{g_i}.
$$

All current identities below hold algebraically over $\mathbb Q(q)$. Their displayed particle coefficients are polynomials, so they also give regular identities at $q=1$ after cancellation.

The kernel normalization is

$$
r_N(\lambda)b_\lambda(q,0)
=\frac{\phi_N}{\prod_{i\ge0}\phi_{g_i}}
=\begin{bmatrix}N\\g_0,g_1,\ldots\end{bmatrix}_q.
$$

Thus the kernel is a sum over exactly $N$ particles with Gaussian multinomial weights. This cancellation is also recorded in [ward-kernel.md](ward-kernel.md); it is essential to retain it before introducing a norm.

## Creation current

Multiplication by $e_r$ adds a vertical strip. Divide its selected rows into maximal consecutive blocks $i+1,\ldots,j$. At $s=0$, the elementary Pieri coefficient of such a block is $1-q^{g_i}$ when $i\ge1$ and is $1$ when $i=0$. The ratio of the finite-rank weights supplies $1-q^{g_0}$ for a block beginning at row one. Consequently

$$
B_N M_{e_r}=A_{N,e_r}B_N,
$$

where, on the width-$N$ quotient,

$$
\boxed{\quad
A_{N,e_r}
=\sum_{\substack{i_a<j_a<i_{a+1}\\
\sum_a(j_a-i_a)=r}}
\prod_a b_{i_a}b_{j_a}^\dagger.
\quad}
$$

The summation is over finite collections of disjoint intervals. Each interval transports one particle from its starting height to its ending height. Empty starts automatically contribute zero. This description does not require assigning labels to particles or ordering individual box moves.

The full current has the local auxiliary-matrix representation

$$
A_N(x)=\sum_{r\ge0}x^r A_{N,e_r}
=\left[\prod_{i\ge0}
\begin{pmatrix}1&x b_i\\ b_i^\dagger&x\end{pmatrix}
\right]_{00}.
$$

Read the product with increasing site index. An auxiliary path starts an interval with $x b_i$, propagates with $x$, and ends it with $b_j^\dagger$. The auxiliary state is zero before and after the path. Each coefficient acts on finitely many sites, so this is a formal identity without a choice of an infinite operator product topology.

For coefficient norms at $|q|\le1$, every nonempty start contributes at most $2$. From a fixed configuration there are at most $N$ occupied starting sites. Ignoring interval exclusion and allowing arbitrary nonnegative travel distances only enlarges the sum. The same argument applied backwards uses the occupied ending sites. Hence both absolute row and column sums obey

$$
\|A_{N,e_r}\|\le 2^r\binom{N+r-1}{r},
\qquad
\boxed{\quad
\sum_{r\ge0}x^r\|A_{N,e_r}\|
\le(1-2x)^{-N}\quad(0\le x<1/2).
\quad}
$$

This is an all-order finite-particle estimate. It concerns the elementary current, not independent powers of a one-box bound.

## Annihilation current

The translation operator

$$
T_D(x)=\exp\left(\sum_{m\ge1}x^m\partial_{p_m}\right)
$$

implements $F[X]\mapsto F[X+x]$. The one-variable $q$-Whittaker branching rule therefore gives an explicit particle action. Choose $0\le h_i\le g_i$ for each $i\ge1$ and move $h_i$ particles from height $i$ to height $i-1$. The coefficient is

$$
x^{\sum_i h_i}\prod_{i\ge1}
\begin{bmatrix}g_i\\h_i\end{bmatrix}_q.
$$

The Gaussian binomial has nonnegative coefficients in $q$, and its coefficient sum is $\binom{g_i}{h_i}$. Thus the outgoing coefficient norm satisfies

$$
\boxed{\quad
\|T_D(x)|g\rangle\|_1
\le\prod_{i\ge1}(1+x)^{g_i}
\le(1+x)^N.
\quad}
$$

This translation moves every particle by at most one site in parallel. It is not the exponential of a bound obtained by separately estimating every $\partial_{p_m}$.

For the first mode, define

$$
A_N=\sum_{i\ge0}b_i b_{i+1}^\dagger,
\qquad
B_N^{\rm hop}=\sum_{i\ge1}b_i b_{i-1}^\dagger.
$$

Then

$$
B_NM_{p_1}=A_NB_N,
\qquad
\partial_{p_1}=\frac{B_N^{\rm hop}}{1-q}.
$$

The derivative coefficient is the polynomial $[g_i]_q=(1-q^{g_i})/(1-q)$. The same-bond commutators telescope; other cross terms commute. This gives the exact boundary relation

$$
\boxed{\quad
[B_N^{\rm hop},A_N]=(1-q)(1-q^{g_0}),
\qquad
[\partial_{p_1},A_N]=1-q^{g_0}.
\quad}
$$

The finite-particle current is therefore not an ordinary Heisenberg oscillator with a scalar commutator.

## Local generator

There is a genuine nearest-neighbor zero-range generator on the same $N$-particle sector:

$$
\mathcal L_{q,u}
=\frac{uA_N+B_N^{\rm hop}}{1-q}
-\operatorname{diag}\left(
u\sum_{i\ge0}[g_i]_q+\sum_{i\ge1}[g_i]_q
\right).
$$

For $0\le q,u<1$, its jump rates are $u[g_i]_q$ to the right and $[g_i]_q$ to the left. It is reversible with respect to

$$
\mu_N(g)
=\begin{bmatrix}N\\g_0,g_1,\ldots\end{bmatrix}_q
u^{\sum_i i g_i}.
$$

Indeed, for $g'=g-e_i+e_{i+1}$,

$$
\frac{\mu_N(g')}{\mu_N(g)}
=u\frac{1-q^{g_i}}{1-q^{g_{i+1}+1}},
$$

which is the detailed-balance ratio. In the joint coefficient norm with $|q|\le1$ and $|u|=U$, the outgoing sum of the diagonal and jump terms is at most $2(1+U)N$, since $\|[g_i]_q\|=g_i$. Thus its semigroup on the corresponding one-sided $\ell^1$ space obeys

$$
\|e^{\tau\mathcal L_{q,u}}\|
\le \exp\bigl(2|\tau|(1+U)N\bigr).
$$

The stationary weight also has a finite coefficient sum:

$$
\sum_{\sum g_i=N}\|\mu_N(g)\|
\le\sum_{\sum g_i=N}\frac{N!}{\prod_i g_i!}
U^{\sum_i i g_i}
=(1-U)^{-N}.
$$

These are valid $\exp(O(N))$ bounds. The Ward contraction has not been shown to equal a semigroup or Feynman--Kac functional of $\mathcal L_{q,u}$. In particular, its thermal spectral trace has weight $u^{|\lambda|}r_N(\lambda)$, while the reversible particle weight contains the additional Gram factor $b_\lambda(q,0)$. Treating these weights as interchangeable would leave a gap.

## Thermally contracted current

One correlated pair of the full currents can be summed and bounded exactly. Define

$$
F_N(a,b)=\operatorname{Tr}\left[
u^D T_D(a)B_N E(b)\right],
\qquad
E(b)=\sum_{r\ge0}b^rM_{e_r}.
$$

Only equal degrees in $a,b$ survive the trace. Put $t=ab$, and introduce a rank variable $\xi$:

$$
\mathscr F(\xi,t)
=\sum_{N\ge0}\frac{\xi^N}{\phi_N}F_N(a,b).
$$

The unperturbed grand trace is

$$
G(\xi)=\mathscr F(\xi,0)
=\frac1{(\xi;q)_\infty(\xi u;u)_\infty}.
$$

This follows directly from the occupation sum. After dividing by $G$, site zero has the $q$-geometric weight proportional to $\xi^{g_0}/\phi_{g_0}$, and site $i\ge1$ has ordinary geometric weight proportional to $y_i^{g_i}$, where $y_i=\xi u^i$.

Use $B_NE(b)=A_N(b)B_N$. An interval $i\to j$ in the creation current returns to its initial configuration under $T_D(a)$ precisely by moving one particle down at every site $i+1,\ldots,j$. Its return coefficient is

$$
\prod_{i<\ell<j}[g_\ell]_q\,[g_j+1]_q.
$$

The forward coefficient is $1-q^{g_i}$. Disjoint creation intervals use disjoint sets of sites, so their occupation averages factor. Define

$$
\alpha_0=\xi,
\qquad
\alpha_i=\frac{(1-q)y_i}{1-qy_i},\quad
\beta_i=\frac{y_i}{1-qy_i},\quad
\gamma_i=\frac1{1-qy_i}\quad(i\ge1).
$$

These are exactly the geometric averages of $1-q^{g_i}$, $[g_i]_q$, and $[g_i+1]_q$. At site zero, the $q$-binomial identity gives $\mathbb E(q^{g_0})=1-\xi$, hence $\mathbb E(1-q^{g_0})=\xi$.

The complete thermal sum is therefore the one-dimensional hard-interval partition function

$$
\boxed{\quad
\frac{\mathscr F(\xi,t)}{G(\xi)}
=\sum_{\{[i_a,j_a]\}\ {\rm disjoint}}
\prod_a\left[
t^{j_a-i_a}\alpha_{i_a}\gamma_{j_a}
\prod_{i_a<\ell<j_a}\beta_\ell
\right].
\quad}
$$

Equivalently it is the closed auxiliary matrix element of the ordered product of matrices

$$
\begin{pmatrix}1&t\alpha_i\\\gamma_i&t\beta_i\end{pmatrix}
\quad(i\ge1),
$$

with initial row $(1,t\xi)$ at site zero. This formula includes the return pairing before taking a norm; it is not a product of separate forward and return bounds.

Fix $|\xi|=\rho<1$, $|u|=U<1$, and use the coefficient norm at $|q|=T<1$. For the local factors it is enough to use $T\le1$:

$$
\|\beta_i\|\le\frac{\rho U^i}{1-\rho},
\quad
\|\gamma_i\|\le\frac1{1-\rho},
\quad
\sum_{i\ge0}\|\alpha_i\|
\le \rho+\frac{2\rho U}{(1-\rho)(1-U)}=:A(\rho,U).
$$

If $t_0\rho/(1-\rho)<1$, the sum of the norms of all intervals is at most

$$
\mathcal R(\rho,U,t_0)
=\frac{t_0 A(\rho,U)}
{(1-\rho)\bigl(1-t_0\rho/(1-\rho)\bigr)}.
$$

Ignoring disjointness now only enlarges the positive majorant, so the interval sum is bounded by $\exp\mathcal R$. The base factor has norm

$$
\|G\|
=\frac1{(\rho;T)_\infty(\rho U;U)_\infty}.
$$

Coefficient extraction in $\xi$, followed by $\|\phi_N\|_T\le\prod_{j\ge1}(1+T^j)$, proves

$$
\boxed{\quad
\|F_N\|_{T,U,t_0}
\le M(T,U,\rho,t_0)\rho^{-N},
\qquad
t_0\rho<1-\rho.
\quad}
$$

The admissible radius is independent of $T,U<1$. The prefactor may diverge as $T$ or $U$ tends to one, which is harmless for the rank-pressure order of limits. For any prescribed finite $t_0$, one can choose $\rho<(1+t_0)^{-1}$. Thus this particular paired-current trace has an all-order $\exp(O(N))$ coefficient bound at every finite $t_0$.

There is a useful finite-capacity check: $F_N$ is a polynomial of degree at most $N$ in $t$. The return is a horizontal strip inside a width-$N$ partition, so it removes at most one box from each of the $N$ columns. In the interval formula, an interval of length $d$ requires its start particle and at least one particle at each of its $d-1$ interior sites. A disjoint interval collection of total length $d$ therefore requires at least $d$ particles. The unrestricted Gaussian contraction permits repeated returns through a column and does not have this truncation.

## First Ward layer after the rank sum

The same occupation representation gives a compact exact cancellation for the first physical Ward layer. Let

$$
S_N=\operatorname{Tr}(u^DB_N),
\qquad
T_{N,1}=\operatorname{Tr}\left(u^D\partial_{p_1}[B_N,M_{p_1}]\right).
$$

The one-box commutator is a boundary move with coefficient $-q^{g_0}r_N(\lambda)$. Its return derivative contributes $[g_1+1]_q$, so

$$
T_{N,1}
=-\sum_{\sum_i g_i=N}
u^{\sum_i ig_i}r_N(g)q^{g_0}[g_1+1]_q.
$$

The two relevant geometric sums are

$$
\sum_{g_0\ge0}\frac{(q\xi)^{g_0}}{\phi_{g_0}}
=\frac1{(q\xi;q)_\infty},
\qquad
\sum_{g\ge0}[g+1]_q(\xi u)^g
=\frac1{(1-\xi u)(1-q\xi u)}.
$$

Consequently

$$
\boxed{\quad
\sum_{N\ge0}\frac{\xi^N}{\phi_N}T_{N,1}
=-\frac{1-\xi}{1-q\xi u}\,G(\xi).
\quad}
$$

This formula retains the thermal sum before the coefficient norm. At fixed $|\xi|<1$, its rational multiplier has no pole as $|q|,|u|\uparrow1$.

The second layer can also be summed exactly. Write $a=\xi u$, $c=\xi u^2$, and

$$
T_{N,2}=\operatorname{Tr}\left(
u^D\partial_{p_1}^2\operatorname{ad}_{M_{p_1}}^2(B_N)
\right),
\qquad \operatorname{ad}_{M}(B)=[B,M].
$$

Then

$$
\begin{aligned}
\frac1{G(\xi)}\sum_{N\ge0}\frac{\xi^N}{\phi_N}T_{N,2}
={}&\frac{(1-\xi)^2(1+q)}{(1-qa)(1-q^2a)}\\
&+\frac{(1-\xi)(1-q)(1-a)(1+qa)}
{(1-qa)(1-q^2a)(1-qc)}.
\end{aligned}
$$

For example, this follows from the two possible two-box supports in [ward-semigroup.md](ward-semigroup.md) and the geometric averages

$$
\mathbb E_a\bigl([g+2]_q[g+1]_q\bigr)
=\frac{1+q}{(1-qa)(1-q^2a)},
$$

$$
\mathbb E_a\bigl(q^g(2-(1+q)q^g)\bigr)
=\frac{(1-q)(1-a)(1+qa)}{(1-qa)(1-q^2a)}.
$$

Again all denominators stay separated from zero at fixed $|\xi|<1$, uniformly in $|q|,|u|\le1$.

## Connected one-mode support

There is an all-order structural cancellation before the thermal average. The exact grand-rank operator identity is

$$
\sum_{N\ge0}\frac{\xi^N}{\phi_N}B_N
=\frac{\xi^{\mathsf W}}{(\xi;q)_\infty},
\qquad \mathsf WP_\nu=\nu_1P_\nu.
$$

It therefore suffices to examine $C_k=\operatorname{ad}_{M_{p_1}}^k(\xi^{\mathsf W})$. Set $x_i=q^{\nu_i-\nu_{i+1}}$ and write its action on the partition basis as

$$
C_k|\nu\rangle
=\xi^{\nu_1}\sum_{|h|=k}c_h(x;\xi)|\nu+h\rangle.
$$

Only valid partition endpoints are retained. The following polynomial recurrence can first be calculated on unrestricted compositions and then restricted. Let $a_1=1$, $a_j=1-x_{j-1}$ for $j>1$, and let $\sigma_j$ multiply $x_j$ by $q$ and, if $j>1$, multiply $x_{j-1}$ by $q^{-1}$. The contribution from $h$ to $h+e_j$ is

$$
a_j(x)\xi^{\mathbf1_{j=1}}c_h(\sigma_jx;\xi)
-c_h(x;\xi)a_j\bigl(q^{h_i-h_{i+1}}x_i\bigr).
$$

This proves the following statements inductively:

* A nonzero $h$ has positive initial support $h_1,\ldots,h_\ell>0$, followed by zeros. Thus the possible supports of total degree $k$ are the $2^{k-1}$ ordered compositions of $k$.
* The coefficient $c_h$ depends only on $x_1,\ldots,x_{\ell-1}$, with $\deg_{x_i}c_h\le h_{i+1}$.
* In the Laurent polynomial ring in $q$,

    $$
    \boxed{\quad (1-q)^{k-h_1}\ \text{divides}\ c_h.\quad}
    $$

For the first assertion, every increment $j>\ell+1$ vanishes: the coefficient is independent of the shifted variables and both affected components of $h$ are zero. An increment at $\ell+1$ extends the initial support by one site. For the divisibility assertion, a contribution with $j>1$ can be written as

$$
(1-x_{j-1})\bigl(c_h(\sigma_jx)-c_h(x)\bigr)
+x_{j-1}\bigl(q^{h_{j-1}-h_j}-1\bigr)c_h(x).
$$

Both differences contribute a factor $1-q$. A row-one increment preserves $k-h_1$; every other increment increases it by one. This proves the displayed divisibility without assuming a norm estimate.

Each return derivative $\partial_{p_1}$ nominally introduces $(1-q)^{-1}$. The forward connected coefficient thus cancels $k-h_1$ of the $k$ denominators before the thermal sum. Only the $h_1$ boundary factors remain. This is stronger than a general $2^k$ expansion of the commutator into independently ordered products.

There is a rigorous but insufficient factorial majorant. With $d_h=c_h/(1-q)^{k-h_1}$, use the formal Laurent coefficient norm at unit radii in $q,x_i$ and $|\xi|\le1$. A row-one increment costs at most $2$. For $j>1$, the finite-difference quotient and the degree bound give a cost at most $h_{j-1}+3h_j+2h_{j+1}$. Consequently

$$
\sum_{|h|=k}\|d_h\|\le6^k k!.
$$

Indeed the next-step cost is at most $2+6k\le6(k+1)$. This does not provide the composition-dependent factorial control needed to combine the derivative return with the physical $1/k!$ and prove a fixed radius.

At $u=1$, the normalized grand traces have a suggestive exact finite-order pattern. With

$$
\kappa=\frac{1-\xi}{1-q\xi},
$$

the first four coefficients obtained from the displayed local recurrence and geometric occupation sum are

$$
-\kappa,\qquad 2\kappa^2,\qquad-6\kappa^3,\qquad24\kappa^4.
$$

For a reproducible finite calculation, the return coefficient is $R_h=(1-q)^{-|h|}\widetilde R_h$, with

$$
\widetilde R_0=1,
\qquad
\widetilde R_h
=\sum_{j:h_j>0}
\bigl(1-x_jq^{h_j-h_{j+1}}\bigr)\widetilde R_{h-e_j}.
$$

The normalized coefficient is $\mathbb E_{\xi,u}\sum_{|h|=k}c_hR_h$, where the independent geometric occupations have parameters $a_i=\xi u^i$ and

$$
\mathbb E_{\xi,u}(x_i^r)=\frac{1-a_i}{1-a_iq^r}.
$$

The first two displayed stationary values follow from the explicit formulas above; the third and fourth were verified by exact rational simplification of these recursions, not by a numerical fit. An identity $(-1)^k k!\kappa^k$ for every $k$ has not been proved. Even such an identity at the single specialization $u=1$ would not by itself bound the independent coefficient norm as $|u|\uparrow1$.

## Remaining contraction

The exact Ward trace uses a modewise heat contraction, with correlated mode activities

$$
w_m=u^m+\frac{(z^m-h^m)(1-u^m)}{1-h^m}.
$$

The bounded trace $F_N(a,b)$ instead pairs a single translation alphabet with a single elementary current. Their expansions involve correlated collections of modes, and degree matching alone is weaker than the mode-by-mode matching in the Ward Gaussian. No identity reducing that Gaussian to a bounded product or integral of the displayed particle currents has been established here.

There are therefore two precise extensions to seek. The first is a paired multi-current transfer formula whose thermal occupation sum remains a one-dimensional interaction with summable activity. The second is a representation of the Ward contraction by the local generator with a potential whose coefficient norm is $O(N)$. Either extension must retain the covariance factors and the Gram normalization; an independent norm of the two current families does not establish it. A positive-base continuation from $s=0$ would still be required for the physical threshold comparison.
