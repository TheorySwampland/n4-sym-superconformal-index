# Contracted row and column projector

The spectral projectors onto a row and a column admit a character estimate with an exponential base independent of the closing Macdonald radii. The estimate applies to every character shape and keeps the complete Schur specialization before taking absolute values. It is a first bounded-Durfee projector result, not a bound for every Durfee-one shape or a sum over all spectral projectors. This is a new derivation awaiting review.

## Statement

Let $\Pi_\lambda(q,u)$ be the spectral projector onto the modified Macdonald polynomial $\widetilde H_\lambda$, at generic parameters, and put

$$
Y_{\mu,\lambda}(q,u)
=\operatorname{Tr}_{\Lambda_d}(\mathsf K_\mu\Pi_\lambda),
\qquad \mu,\lambda\vdash d,
\qquad b=d-\mu_1.
$$

Choose fixed radii $1/2\leq Q,U<1$ such that

$$
U\ne Q^j,\qquad Q\ne U^j
\quad(j=0,1,2,\ldots).
\tag{1}
$$

For example, the auxiliary radii with irrational logarithmic ratio used in the marked-current estimates satisfy (1). There is a finite constant $C(Q,U)$, independent of $d$ and $\mu$, such that on $|q|=Q$, $|u|=U$,

$$
\boxed{
|Y_{\mu,(d)}(q,u)|+|Y_{\mu,(1^d)}(q,u)|
\leq C(Q,U)\,3^b f^\mu.
}
\tag{2}
$$

Since $b\leq\kappa_*(\mu_2,\mu_3,\ldots)$, the base $3$ is also a universal base for the physical shape penalty. Only the prefactor depends on the chosen parameter radii.

The individual projectors are meromorphic in the parameters. Equation (2) is a bound on the indicated auxiliary torus; it is not a claim of holomorphy of an individual projector throughout its interior. Parameter coefficient extraction must still be applied to a recombined holomorphic Ward trace.

## Exact row contraction

Pass to ordinary Macdonald parameters $(q,t)$ with $t=u^{-1}$. The plethystic change from the ordinary to the modified realization is diagonal in the power-sum basis and therefore preserves every power-sum projector diagonal and every contracted trace $Y$.

Write

$$
A=\frac{1-t}{1-q},
\qquad
c_d=\frac{(q;q)_d}{(t;q)_d}.
$$

The row Cauchy specialization gives

$$
P_{(d)}=c_d g_d,
\qquad
g_d=\sum_{\nu\vdash d}\frac{p_\nu[A]}{z_\nu}p_\nu,
\qquad
\langle P_{(d)},P_{(d)}\rangle_{q,t}=c_d,
\tag{3}
$$

where $\langle p_\nu,p_\nu\rangle_{q,t}=z_\nu/p_\nu[A]$. Thus the power-sum diagonal of the row projector is

$$
[p_\nu]\Pi_{(d)}p_\nu
=c_d\frac{p_\nu[A]}{z_\nu}.
$$

The Frobenius character formula now gives the exact identity

$$
\boxed{
Y_{\mu,(d)}(q,u)
=\frac{(q;q)_d}{(u^{-1};q)_d}
s_\mu\!\left[\frac{1-u^{-1}}{1-q}\right].
}
\tag{4}
$$

For the trivial character, $s_{(d)}[A]=(t;q)_d/(q;q)_d$, so (4) gives $Y_{(d),(d)}=1$, as required by the trace of a rank-one projector.

## Schur estimate by the first row

The hook-content specialization is

$$
s_\mu\!\left[\frac{1-t}{1-q}\right]
=\frac{\displaystyle\prod_{(i,j)\in\mu}
(q^{i-1}-tq^{j-1})}
{\displaystyle\prod_{s\in\mu}(1-q^{h(s)})}.
\tag{5}
$$

Put $T=|t|=U^{-1}\leq2$. Retain the whole first row in the convergent product

$$
\prod_{j=1}^{\mu_1}|1-tq^{j-1}|
\leq\prod_{j\geq0}(1+TQ^j)=(-T;Q)_\infty.
$$

Each of the $b$ cells below that row has numerator modulus at most $1+T\leq3$. Consequently

$$
\left|\prod_{(i,j)\in\mu}(q^{i-1}-tq^{j-1})\right|
\leq(-T;Q)_\infty(1+T)^b.
\tag{6}
$$

The normalized fake-degree polynomial supplies a dimension bound for the remaining denominator. The major-index hook formula gives

$$
\frac{(Q;Q)_d}{\prod_{s\in\mu}(1-Q^{h(s)})}
=\sum_{\mathcal T\in\operatorname{SYT}(\mu)}
Q^{\operatorname{maj}(\mathcal T)-n(\mu)}
\leq f^\mu,
\tag{7}
$$

because every exponent is nonnegative. This is the fake-degree positivity used in [ward-hall-character-band.md](ward-hall-character-band.md), after removal of its lowest power. Hence

$$
\prod_{s\in\mu}|1-q^{h(s)}|^{-1}
\leq\frac{f^\mu}{(Q;Q)_\infty}.
\tag{8}
$$

Combining (5)–(8) proves

$$
\left|s_\mu\!\left[\frac{1-t}{1-q}\right]\right|
\leq\frac{(-T;Q)_\infty}{(Q;Q)_\infty}
(1+T)^b f^\mu.
\tag{9}
$$

The first-row product is the crucial distinction from an estimate that charges a parameter-dependent factor to every cell.

## Uniform row normalization

Define

$$
\delta(Q,U)
=\prod_{j\geq0}\min\!\left\{1,\left|1-\frac{Q^j}{U}\right|\right\}.
\tag{10}
$$

This number is positive under the first condition in (1): only finitely many factors can be far from one, none is zero, and the deviations of the tail factors are summable. For every $d$ and every phase on the torus,

$$
|(u^{-1};q)_d|
\geq\prod_{j=0}^{d-1}\left|1-\frac{Q^j}{U}\right|
\geq\delta(Q,U),
\qquad
|(q;q)_d|\leq(-Q;Q)_\infty.
$$

Equations (4) and (9) therefore give the explicit bound

$$
|Y_{\mu,(d)}|
\leq
\frac{(-Q;Q)_\infty(-U^{-1};Q)_\infty}
{\delta(Q,U)(Q;Q)_\infty}
\,3^b f^\mu.
\tag{11}
$$

The modified Macdonald parameter symmetry $\widetilde H_{\lambda'}(X;q,u)=\widetilde H_\lambda(X;u,q)$ identifies the column projector with the row projector after parameter exchange. Applying (11) with $Q,U$ exchanged proves (2), with $C(Q,U)$ the sum of the two displayed constants.

## Remaining step

This controls two spectral shapes uniformly over all character tails. It does not yet control general hook-shaped spectral partitions, which also have Durfee side one. Extending the argument to bounded Durfee would require a formula retaining a comparable character contraction before estimating its Macdonald transition factors. Summing such bounds over small Durfee and treating the complementary projectors remains a separate problem.
