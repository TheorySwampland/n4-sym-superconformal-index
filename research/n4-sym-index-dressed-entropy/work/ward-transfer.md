# Ward transfer and stationary identity

This note extends [ward-particle.md](ward-particle.md) in two directions. Finite alphabets of creation and signed translation currents have an exact finite auxiliary transfer formula and a coefficient bound of order $\exp(O(N))$, with an alphabet radius independent of the two tangential radii. Separately, parameter exchange proves an exact all-mode formula for the normalized stationary Ward correction. The latter promotes the first-mode finite-order observations in the earlier note to an all-order identity. Neither result yet controls the full Gaussian contraction on the independent complex parameter disks, or its extension to a positive second Macdonald parameter. These new derivations await independent review.

## Convention

Use $q$-Whittaker polynomials $P_\lambda(X;q,0)$, put $\phi_N=(q;q)_N$, and let

$$
B_NP_\lambda=\frac{\phi_N}{\phi_{N-\lambda_1}}
\mathbf1_{\{\lambda_1\le N\}}P_\lambda.
$$

For a width-$N$ partition, the column occupations are

$$
g_0=N-\lambda_1,\qquad g_i=\lambda_i-\lambda_{i+1}\ (i\ge1),
\qquad \sum_{i\ge0}g_i=N.
$$

The local particle operators are $b_i|g\rangle=(1-q^{g_i})|g-e_i\rangle$ and $b_i^\dagger|g\rangle=|g+e_i\rangle$. To avoid confusion with these operators, bold letters denote finite alphabets. Set

$$
T_D(a)=\exp\left(\sum_{m\ge1}a^m\partial_{p_m}\right),
\qquad E(b)=\sum_{r\ge0}b^r M_{e_r}.
$$

For $\mathbf a=(a_1,\ldots,a_J)$ and $\mathbf b=(b_1,\ldots,b_K)$ define

$$
\begin{aligned}
T_D((1-u)\mathbf a)&=\prod_{j=1}^J T_D(a_j)T_D(ua_j)^{-1},\\
E(\mathbf b)&=\prod_{\beta=1}^K E(b_\beta),\\
F_N(\mathbf a,\mathbf b)&=
\operatorname{Tr}\left[u^D T_D((1-u)\mathbf a)B_NE(\mathbf b)\right].
\end{aligned}
$$

The virtual alphabet is exact: its $m$th power sum is $(1-u^m)p_m(\mathbf a)$. Norms below are joint absolute coefficient norms, with $|q|=T<1$, $|u|=U<1$, and the displayed nonnegative alphabet radii. Thus none of the estimates uses positivity after setting $q,u$ to positive real numbers.

## Inverse translation

Let $X_i=b_i b_{i-1}^\dagger$ and

$$
G_i(a)=\sum_{h\ge0}\frac{a^hX_i^h}{(q;q)_h}.
$$

Positive translation applies these factors from low to high: $T_D(a)=\cdots G_2(a)G_1(a)$. Finite $q$-binomial inversion gives

$$
G_i(a)^{-1}
=\sum_{h\ge0}\frac{(-a)^h q^{\binom h2}X_i^h}{(q;q)_h},
$$

and the inverse translation applies these factors from high to low. At a site initially containing $n$ particles, let $r$ leave downward and $s$ arrive from above. The respective local coefficients are

$$
D_+(n;r,s;a)=a^r\begin{bmatrix}n\\r\end{bmatrix}_q,
\qquad
D_-(n;r,s;a)=(-a)^r q^{\binom r2}
\begin{bmatrix}n+s\\r\end{bmatrix}_q.
$$

Both leave occupation $n-r+s$. In the positive vertex departures are chosen before arrivals, and in the inverse vertex they are chosen afterward. Illegal occupations contribute zero.

After extracting $(-a)^{\text{degree}}$, every inverse coefficient is a polynomial in $q$ with nonnegative coefficients. At $q=1$, each of the $N$ labeled column particles can choose a downward travel distance, bounded by its starting height. Dropping those height restrictions bounds the outgoing coefficient sum by a weak-composition count:

$$
\left\|[a^d]T_D(a)^{-1}\right\|_{\rm column}
\le\binom{N+d-1}{d},
\qquad
\|T_D(a)^{-1}\|_{\rm column}\le(1-|a|)^{-N}.
$$

This estimate is uniform for $|q|\le1$. It complements the positive-current estimate $\|T_D(a)\|_{\rm column}\le(1+|a|)^N$ from the earlier note.

## Uniform current bound

The inverse estimate gives a direct bound stronger than the transfer-norm estimate below. Write

$$
A=\sum_j|a_j|,\qquad B=\sum_\beta|b_\beta|,
\qquad p=AB<\frac12,\qquad r=\sqrt{2p}<1.
$$

The creation-current intertwining from [ward-particle.md](ward-particle.md) gives $B_NE(\mathbf b)=A_E(\mathbf b)B_N$. Every factor now acts on the width-$N$ sector. Creation preserves the $N$ column particles, including those at height zero; both positive and inverse translations move particles downward. The rightmost $B_N$ kills every input outside this sector. Therefore the diagonal trace coefficients are bounded by the product of outgoing current norms:

$$
\prod_j(1+|a_j|)^N(1-U|a_j|)^{-N}
\prod_\beta(1-2|b_\beta|)^{-N}.
$$

Only terms of equal total creation and annihilation degree contribute to the trace. Its coefficient norm is consequently unchanged by $a_j\mapsto ca_j$, $b_\beta\mapsto b_\beta/c$, with $c>0$. Choose $cA=2B/c=r$. The elementary product inequalities $\prod_j(1+x_j)\le e^{\sum_jx_j}$ and $\prod_j(1-x_j)\ge1-\sum_jx_j$ yield

$$
\|\text{current product}\|_{\rm column}
\le\left[\frac{e^r}{(1-Ur)(1-r)}\right]^N
\le\exp\left(N[r-2\log(1-r)]\right).
$$

The diagonal eigenvalues of $B_N$ have norm at most $\Phi_+(T)=\prod_{j\ge1}(1+T^j)$, uniformly in $N$. Summing the thermal diagonal weights over width-$N$ partitions costs at most $Z(U)=\prod_{j\ge1}(1-U^j)^{-1}$. Hence

$$
\boxed{
\|F_N(\mathbf a,\mathbf b)\|
\le\Phi_+(T)Z(U)
\exp\left(N[r-2\log(1-r)]\right),
\qquad
\left(\sum_j|a_j|\right)\left(\sum_\beta|b_\beta|\right)<\frac12.
}
$$

This is uniform in both alphabet lengths, with an admissible product radius independent of $T,U<1$. In particular, countably infinite alphabets with summable absolute values are covered by norm convergence of the finite truncations. The separate bound below on the thermally normalized transfer has a narrower radius, but describes how occupation summation preserves the signed current locally.

## Fused local vertex

Stack $T_D(a)$ and $T_D(ua)^{-1}$. The combined vertex depends on the incoming split only through its total $s$. Summing the outgoing split yields

$$
\boxed{
\mathcal D_a(n;r,s)
=a^r\sum_{\ell=0}^{r}(-u)^\ell q^{\binom\ell2}
\begin{bmatrix}n\\r-\ell\end{bmatrix}_q
\begin{bmatrix}n-r+\ell+s\\\ell\end{bmatrix}_q.
}
$$

This is a polynomial identity, with no denominator $1-q$ left over. It retains the signed virtual alphabet before estimating coefficients.

The auxiliary state for all currents is

$$
\omega=(\epsilon,\mathbf r),\qquad
\epsilon\in\{0,1\}^{K},\quad
\mathbf r\in\mathbb Z_{\ge0}^{J},\quad
|\epsilon|=|\mathbf r|.
$$

Consequently its dimension is finite:

$$
\sum_{r=0}^{K}\binom Kr\binom{J+r-1}{r}.
$$

For a transition $(\epsilon,\mathbf r)\to(\eta,\mathbf s)$ at initial physical occupation $g$, apply the creation lines in order. Before line $\beta$ the occupation is

$$
g_\beta=g+\sum_{\gamma<\beta}(\epsilon_\gamma-\eta_\gamma).
$$

The creation coefficient is

$$
\mathcal A_{\epsilon,\eta}(g;\mathbf b)
=\prod_{\beta=1}^{K}b_\beta^{\eta_\beta}
(1-q^{g_\beta})^{(1-\epsilon_\beta)\eta_\beta}.
$$

An illegal intermediate occupation makes it zero. After the creation lines, put $n_0=g+|\mathbf r|-|\mathbf s|$. Before translation pair $j$ put $n_{j-1}=n_0-\sum_{\ell<j}r_\ell+\sum_{\ell<j}s_\ell$. Then the exact local matrix is

$$
\boxed{
V_g\bigl((\epsilon,\mathbf r),(\eta,\mathbf s)\bigr)
=\mathcal A_{\epsilon,\eta}(g;\mathbf b)
\prod_{j=1}^{J}\mathcal D_{a_j}(n_{j-1};r_j,s_j).
}
$$

The final physical occupation is again $g$. Before fusion, the two incoming counts of each signed pair have several possible splits. Their local columns coincide when their totals agree; the boundary row has the same property. Summing the outgoing splits therefore preserves the matrix product and gives precisely this reduced auxiliary space.

## Exact thermal product

Define the grand-rank trace and its value at zero currents by

$$
\mathscr F(\xi)=\sum_{N\ge0}\frac{\xi^N}{\phi_N}F_N,
\qquad
G(\xi;q,u)=\frac1{(\xi;q)_\infty(\xi u;u)_\infty}.
$$

After division by $G$, site zero has normalized $q$-geometric weight $(\xi;q)_\infty\xi^{g_0}/\phi_{g_0}$, and positive site $i$ has normalized geometric weight $(1-y_i)y_i^{g_i}$ with $y_i=\xi u^i$. Define

$$
W(y)=(1-y)\sum_{g\ge0}y^gV_g.
$$

The initial boundary row and final vacuum column are

$$
v_0(\epsilon,\mathbf r)
=\xi^{|\epsilon|}\prod_{\beta=1}^{K}b_\beta^{\epsilon_\beta},
\qquad e_0=e_{(0,0)}.
$$

Indeed $s$ starts at site zero contribute $\phi_{g_0}/\phi_{g_0-s}$, whose normalized $q$-geometric average is $\xi^s$. All outgoing translation counts are zero there. The complete identity is

$$
\boxed{
\frac{\mathscr F(\xi)}{G(\xi;q,u)}
=v_0\left[\prod_{i\ge1}W(\xi u^i)\right]e_0.
}
$$

The product is ordered by increasing height. At a fixed coefficient it is the finite particle contraction; the bounds below justify its convergent matrix element.

## Transfer norm

Put $A_j=|a_j|$, $B_\beta=|b_\beta|$, $A=\sum_jA_j$, $B=\sum_\beta B_\beta$, and $p=AB$. Use the auxiliary weight

$$
w(\epsilon,\mathbf r)=4^r r!\prod_j\frac{A_j^{r_j}}{r_j!},
\qquad r=|\epsilon|=|\mathbf r|,
$$

and the weighted row norm $\|M\|_w=\sup_\omega w(\omega)^{-1}\sum_{\omega'}\|M_{\omega,\omega'}\|w(\omega')$. Zero alphabet radii are removed or handled by continuity.

There is a common particle count behind this choice of weight. After all creation lines there are $g+r-s$ particles, and $s$ more arrive from above. Label these $g+r$ particles. Each translation moves a particle downward, so a particle departs this site at most once. Unfold the signed pairs, replace each unsigned $q$-positive coefficient by its value at $q=1$, and assign departing particles to the $2J$ lines. Dropping routing restrictions and summing the two signs inside each pair gives

$$
\left\|\prod_j\mathcal D_{a_j}(n_{j-1};r_j,s_j)\right\|
\le\binom{g+r}{r}r!
\prod_j\frac{((1+U)A_j)^{r_j}}{r_j!}.
$$

Together with $\|\mathcal A_{\epsilon,\eta}\|\le2^s\prod_\beta B_\beta^{\eta_\beta}$ and the multinomial identity, this proves

$$
\|V_g\|_w\le
\sup_{r\ge0}2^{-r}\binom{g+r}{r}e^{8p}
\le2^{g+1}e^{8p}.
$$

At zero occupation, $s\le r$, so the vacuum is absorbing and

$$
V_0=\begin{pmatrix}1&0\\v&Q\end{pmatrix},
\qquad \|v\|_w\le\frac12,
\qquad \|Q\|_w\le\theta:=e^{4p}-1.
$$

For the last inequality, the nonvacuum outgoing sum is bounded by

$$
2^{-r}\sum_{s=1}^{r}(8A)^s e_s(\mathbf B)
\le\sum_{s=1}^{r}2^{-(r-s)}\frac{(4p)^s}{s!}
\le e^{4p}-1.
$$

Thus, if $p<\log(2)/4$, all powers of $V_0$ have norm at most $C_p=1+[2(1-\theta)]^{-1}$. Writing $W(y)=V_0+E(y)$ gives

$$
E(y)=\sum_{g\ge1}y^g(V_g-V_{g-1}),
\qquad
\|E(y)\|_w\le\frac{6e^{8p}|y|}{1-2|y|}.
$$

For $|\xi|=\rho<1/2$, the perturbations sum to at most

$$
D_{\rho,U,p}
=\frac{6e^{8p}\rho U}{(1-2\rho)(1-U)}.
$$

Expand the ordered product into perturbations separated by powers of $V_0$. Since $Q^n\to0$, this proves convergence of the matrix element and

$$
\left\|\frac{\mathscr F}{G}\right\|
\le e^{4\rho p}C_p\exp(C_pD_{\rho,U,p}).
$$

Here the boundary estimate is $\sum_\omega\|v_0(\omega)\|w(\omega)\le\prod_\beta(1+4\rho AB_\beta)\le e^{4\rho p}$. Finally, $\|\phi_N\|_T\le\Phi_+(T):=\prod_{j\ge1}(1+T^j)$, so rank extraction gives

$$
\boxed{
\|F_N(\mathbf a,\mathbf b)\|
\le
\frac{\Phi_+(T)e^{4\rho p}C_p\exp(C_pD_{\rho,U,p})}
{(\rho;T)_\infty(\rho U;U)_\infty}\rho^{-N}.
}
$$

The admissible alphabet-product radius is independent of both alphabet lengths and of $T,U<1$. The prefactor can diverge as $T,U\uparrow1$, which is compatible with taking the rank-pressure limit first.

## Single-pair improvement

For $J=K=1$, write $t=ab$. A diagonal auxiliary change of basis gives

$$
v_0=(1,t\xi),\qquad
W(y)=\begin{pmatrix}
1&t(1-q)y/(1-qy)\\
(1-u)/(1-qy)&t(y-u)/(1-qy)
\end{pmatrix}.
$$

The factor $1-u$ remains in the interval endpoint. Inverse translation changes interval propagation from $y/(1-qy)$ to $(y-u)/(1-qy)$ and allows arbitrarily long returns through a column.

Put

$$
M_0=\begin{pmatrix}1&0\\1-u&-ut\end{pmatrix}.
$$

For every $|t|=R<1$, its powers have joint coefficient norm at most $C_R=2+2/(1-R)$, uniformly in the height and $|u|\le1$. Moreover

$$
\|W(\xi u^i)-M_0\|
\le\frac{2(1+R)\rho U^i}{1-\rho}.
$$

The same expansion into summable perturbations proves a finite norm for $\mathscr F/G$ at every $R<1$. Consequently this single signed-current pair has $\|F_N\|\le M(T,U,\rho,R)\rho^{-N}$ for every $R<1$. This is stronger than the general small-$p$ estimate, while retaining only one creation line.

## Parameter exchange

He and Wheeler prove that the bounded periodic skew sum

$$
Z_P(N;X,Y;u,q)
=\sum_{\lambda,\mu:\lambda_1\le N}
\frac{u^{|\mu|}}{(q;q)_{N-\lambda_1}}
P_{\lambda/\mu}(X;q,0)Q_{\lambda/\mu}(Y;q,0)
$$

is invariant under exchanging $u$ and $q$. This is [Theorem 1.1 of their primary extended abstract](https://www.mat.univie.ac.at/~slc/wpapers/FPSAC2025/133.pdf). The statement is an identity of symmetric functions, so coefficientwise linear contractions in $X,Y$ preserve it. The same source's Remark 1.8 warns that straightforward extensions to two nonzero Macdonald parameters fail; no such extension is used here.

Let $a_m=b_m/(1+b_m)$, where the mode activities $b_m$ are independent formal variables. Contract $Z_P$ by the Gaussian differential operator

$$
\left.
\exp\left(\sum_{m\ge1}
m(1-q^m)(1-u^m)a_m
\partial_{p_m(X)}\partial_{p_m(Y)}\right)
\right|_{X=Y=0}.
$$

The covariance is symmetric in $q,u$. By the exact paired-kernel identity in [ward-kernel.md](ward-kernel.md), the contracted expression is

$$
\frac1{\phi_N}\operatorname{Tr}(\mathsf W B_N),
\qquad
\mathsf Wp_m=w_mp_m,
\qquad w_m=u^m+(1-u^m)a_m.
$$

Here $\mathsf W$ is extended multiplicatively to the symmetric-function algebra. Under parameter exchange its counterpart has base parameter $u$, thermal parameter $q$, and

$$
w'_m=q^m+(1-q^m)a_m.
$$

The grand-rank identity

$$
\sum_{N\ge0}\frac{\xi^N}{\phi_N}B_N
=\frac{\xi^{\mathrm{width}}}{(\xi;q)_\infty}
$$

holds diagonally in the $P(q,0)$ basis. Also $G(\xi;q,u)=G(\xi;u,q)$, since $(\xi;q)_\infty=(1-\xi)(\xi q;q)_\infty$.

## Stationary all-mode formula

Define the Ward correction and its normalized grand-rank version by

$$
\begin{aligned}
\mathcal C_N(\mathbf b;q,u)
&=\sum_{\mathbf k\ge0}\prod_m\frac{b_m^{k_m}}{k_m!}
\operatorname{Tr}\left[u^D
\left(\prod_m\partial_{p_m}^{k_m}\right)
\left(\prod_m\operatorname{ad}_{M_{p_m}}^{k_m}\right)B_N\right],\\
\overline{\mathcal C}(\xi;\mathbf b;q,u)
&=\frac1{G(\xi;q,u)}
\sum_{N\ge0}\frac{\xi^N}{\phi_N}\mathcal C_N(\mathbf b;q,u),
\end{aligned}
$$

where $\operatorname{ad}_{M}(B)=[B,M]$. The exact Ward resummation gives $\mathcal C_N=\prod_m(1+b_m)^{-1}\operatorname{Tr}(\mathsf W B_N)$.

After parameter exchange, specialize the new base parameter $u$ to one. At that value

$$
P_\lambda(X;1,0)=e_{\lambda'}(X).
$$

The number of elementary generators in $e_{\lambda'}$ is $\lambda_1$. The plethystic homomorphism $\mathsf W'$ satisfies

$$
\mathsf W'e_m=w'_m e_m+
\text{terms containing at least two elementary generators}.
$$

To see the linear coefficient, use $e_m=(-1)^{m-1}p_m/m$ modulo products of at least two positive-degree symmetric functions. Multiplication therefore makes $\mathsf W'$ triangular in elementary particle number, and its diagonal coefficient on $\prod_me_m^{g_m}$ is $\prod_m(w'_m)^{g_m}$. Hence

$$
\operatorname{Tr}_{P(1,0)}\left[\xi^{\mathrm{width}}\mathsf W'\right]
=\prod_{m\ge1}(1-\xi w'_m)^{-1}.
$$

Dividing by the unperturbed trace and restoring the Ward scalar yields the exact identity

$$
\boxed{
\left.\overline{\mathcal C}(\xi;\mathbf b;q,u)\right|_{u=1}
=\prod_{m\ge1}\frac1{1+\kappa_m b_m},
\qquad
\kappa_m=\frac{1-\xi}{1-\xi q^m}.
}
$$

Indeed the intermediate normal-ordered ratio is

$$
\prod_m\frac{1-\xi q^m}
{1-\xi q^m-\xi(1-q^m)a_m},
$$

and multiplication by $\prod_m(1+b_m)^{-1}$ gives the displayed product. The numerator of $\kappa_m$ is $1-\xi$, not $1-\xi^m$: the grand fugacity counts columns, regardless of their height.

This is a formal stationary identity. At fixed activity weighted degree and fixed $q$-degree, the exchanged trace has only finitely many contributing total degrees. The specialization to $P(1,0)$ is thus legitimate coefficientwise. In particular, for any finitely supported occupation vector $\mathbf k$, its normalized stationary trace coefficient is

$$
(-1)^{\sum_mk_m}\prod_m k_m!\,\kappa_m^{k_m}.
$$

The earlier first-mode identities $(-1)^k k![(1-\xi)/(1-\xi q)]^k$ follow for every $k$, and mixed modes factor exactly. This is a statement about the mode-diagonal Gaussian contraction; it does not assert that every coherent-current correlation is a Gaussian state.

At $|\xi|=\rho<1$, $|q|\le1$,

$$
\|\kappa_m\|\le\frac{1+\rho}{1-\rho}.
$$

The stationary product consequently has an absolute coefficient bound whenever $\sup_m\|b_m\|(1+\rho)/(1-\rho)<1$ and $\sum_m\|b_m\|<\infty$. This radius is uniform in the $q$ disk. It is an endpoint estimate after summing the thermal coefficients, not a bound on their separate absolute values before setting $u=1$.

## Remaining passage

Two precise limitations of this current estimate remain. A modewise Gaussian contraction cannot be justified merely by uniformity in the number of bounded current lines, and the exact value at $u=1$ does not control the joint Wiener norm as $U\uparrow1$: cancellations between distinct powers of $u$ can disappear in that norm. The later [ward-gaussian.md](ward-gaussian.md) proves the full Gaussian identity by a separate shuffle-operator argument and shows why a bounded alphabet-product representation cannot provide that contraction. It removes every parameter-resonance denominator, but the required exponential diagonal coefficient bound and the extension to positive second Macdonald parameter remain open. [ward-partial-trace.md](ward-partial-trace.md) and [ward-diagonal-bound.md](ward-diagonal-bound.md) give exact restricted norm results and explicit obstructions to stronger intermediate majorants.

Thus the results provide an all-order repeated-return transfer and an all-mode stationary Ward resummation, but not the fixed-radius full-index confinement estimate sought in [ward-semigroup.md](ward-semigroup.md). They do not establish a counterexample to the proposed interior entropy formula.
