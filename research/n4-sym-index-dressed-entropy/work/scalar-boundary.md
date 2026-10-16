# Scalar-fugacity boundary

The results below concern the exact index on a scalar-fugacity boundary. They are consequences of its integral representation, independent of a gravitational saddle conjecture. They do not establish the interior coefficient-envelope proposition.

The elementary radial estimate here is retained as the first step. [gaussian-fredholm.md](gaussian-fredholm.md) improves its sufficient uniform-convergence condition to \(N(1-t)\to0\) on compact transverse analytic chambers, and [hl-bound.md](hl-bound.md) gives the full \(N(1-t)\to c\) crossover under a stated trace-class majorant. The scalar-root residue statements below remain separate from these real-radial refinements.

Fix $x_2=z$, $x_3=w$, $y=p$, with

$$
|z|<1,\quad |w|<1,\quad 0<|p|<1,\quad |zw/p|<1,
$$

and put $x_1=t$, $q(t)=tzw/p$. This varies the original $x_1$ coefficient direction while keeping the other quotient fugacities fixed. The chamber assumptions are strict and may be restricted to a compact subset.

## Separation of the scalar

The single-letter function at the $m$-th powers decomposes exactly as

$$
f_m(t)=t^m+(1-t^m)h_m(t),\qquad
h_m(t)=1-\frac{(1-z^m)(1-w^m)}{(1-p^m)(1-(tzw/p)^m)}.
$$

There exist $C<\infty$ and $0<\rho<1$, uniform in a neighborhood of the closed unit circle in $t$, for which $|h_m(t)|\le C\rho^m$. The zero constant term is important: the two unit terms in the definition of $h_m$ cancel.

For $SU(N)$, let $\chi_N(U^m)=|\operatorname{Tr}U^m|^2-1$. Separate the exact integrand into a pure-scalar factor and

$$
R_N(t,U)=\sum_{m\ge1}\frac{(1-t^m)h_m(t)}m\chi_N(U^m).
$$

The pure-scalar integral is

$$
H_N(t)=\int_{SU(N)}dU\,\operatorname{PE}[t\chi_N(U)]
=\prod_{j=2}^N\frac1{1-t^j}.
$$

The last identity follows from the invariant polynomials of one traceless matrix: the independent elementary symmetric polynomials have degrees $2,\ldots,N$.

## Positive radial limit at one

For real $0<t<1$, the pure-scalar integrand times Haar measure is nonnegative. After division by $H_N(t)$ it defines a probability measure. Since $|\chi_N|\le N^2-1$ and $0\le1-t^m\le m(1-t)$,

$$
|R_N(t,U)|\le C_0(N^2-1)(1-t)
$$

uniformly in $U$, with $C_0$ independent of $N$. Therefore

$$
\left|\frac{\mathcal I_{SU(N)}(t,z,w,p)}{H_N(t)}-1\right|
\le \exp\!\left[C_0(N^2-1)(1-t)\right]-1.
$$

This proves the fixed-rank limit

$$
\lim_{t\uparrow1}(1-t)^{N-1}\mathcal I_{SU(N)}(t,z,w,p)=\frac1{N!}.
$$

It also proves the uniform statement $\mathcal I_{SU(N)}/H_N\to1$ when $N\to\infty$ and $1-t=o(N^{-2})$. The uniform relative conclusion is asserted only in that regime. The scalar factor itself has subextensive coefficient growth at charge $O(N^2)$: its coefficients are bounded by the ordinary partition numbers, whose logarithms are $O(N)$ at that grading.

The leading pole has no dependence on $z,w,p$. Thus taking just this residue cannot leave a black-hole core with nonzero values of the other charges. This does not exclude nontrivial phases on the rest of $|t|=1$, contributions from lower Laurent coefficients, or nonuniform limits. In particular a zero derivative of a real entropy with respect to scalar charge fixes a fugacity modulus, not its phase.

## Meromorphic structure and nontrivial root of unity

The following calculation supplies both the fixed-rank meromorphic justification for the pole above and an exact leading coefficient at every other scalar root of unity.

It is simpler to start with $U(N)$ and to put $\mathcal I_{U(0)}=1$. The corresponding remainder has $|\operatorname{Tr}U^m|^2$ in place of $\chi_N$. In eigenvalues $u_i$, the Cauchy determinant identity gives

$$
\frac{\prod_{i\ne j}(1-u_i/u_j)}{\prod_{i,j}(1-tu_i/u_j)}
=t^{-N(N-1)/2}\det_{1\le i,j\le N}\!\left[\frac1{1-tu_i/u_j}\right].
$$

Consequently,

$$
\mathcal I_{U(N)}(t)=\frac{t^{-N(N-1)/2}}{N!}
\int_{\mathbb T^N}\prod_i\frac{du_i}{2\pi i u_i}\,
\det\!\left[\frac1{1-tu_i/u_j}\right]e^{R_N^U(t,u)}.
$$

The factor $e^{R_N^U}$ is analytic in an annulus around each gauge circle and in $t$ around the unit circle, at fixed $N$. The determinant expansion reduces the scalar kernel to permutation cycles. A cycle of length $\ell$ has at most a simple pole at $t^\ell=1$. To see this without an assumption about contours, expand an analytic test function in its absolutely convergent Laurent series and each kernel in its geometric series for $|t|<1$. For a fixed Fourier monomial, the cycle integrations impose differences among the nonnegative geometric indices. The one remaining common index sums to a factor $(1-t^\ell)^{-1}$. Its numerator is analytic near the unit circle. The Laurent-series convergence allows this calculation term by term in a sufficiently small neighborhood at fixed rank. Thus the whole integral is meromorphic there, with possible poles only at roots of unity of order at most $N$.

Let $\zeta$ be a primitive $d$-th root, $d>1$, and write $N=kd+r$, $0\le r<d$. A permutation can have at most $k$ cycles with length divisible by $d$. To attain pole order $k$, it must contain precisely $k$ cycles of length $d$, leaving $r$ labels.

The residue distribution of a $d$-cycle sets its eigenvalues to

$$
u,\zeta u,\ldots,\zeta^{d-1}u
$$

and integrates over $u$. This follows from the same geometric-index calculation. These eigenvalues contribute zero to $\operatorname{Tr}U^m$ unless $d\mid m$. But when $d\mid m$, the prefactor $1-\zeta^m$ in $R_N^U$ is zero. The entire remainder therefore decouples from each complete $d$-cycle and becomes exactly the remainder of the $r$ leftover eigenvalues. This cancellation includes interactions between complete cycles and leftovers.

Counting the disjoint cycles yields $N!/(r!d^kk!)$. The signs of the cycles cancel the Cauchy-determinant phase at $t=\zeta$:

$$
(-1)^{k(d-1)}\zeta^{-[N(N-1)-r(r-1)]/2}=1.
$$

The resulting exact identity is

$$
\boxed{\displaystyle
\lim_{t\to\zeta}(1-t^d)^k\mathcal I_{U(N)}(t,z,w,p)
=\frac{\mathcal I_{U(r)}(\zeta,z,w,p)}{k!d^k}.}
$$

Here the limit is initially radial from the convergence chamber and equals the meromorphic leading coefficient. The residual rank satisfies $r<d$, so its index is regular at this root. The pole order is at most $k$ and is exactly $k$ for generic remaining fugacities; a zero of the residual index can reduce it at special fugacities. The formula at $d=1$ has $r=0$ and gives $\lim_{t\to1}(1-t)^N\mathcal I_{U(N)}=1/N!$, agreeing with the preceding direct bound.

## Interacting factor

Let $F=\operatorname{PE}[f]=\mathcal I_{U(1)}$. The scalar decomposition gives

$$
F(t)=\frac1{1-t}\exp\left[\sum_{m\ge1}\frac{(1-t^m)h_m(t)}m\right].
$$

For $d>1$, $F$ is analytic and nonzero at $\zeta$. Division by this exact abelian factor yields

$$
\lim_{t\to\zeta}(1-t^d)^k\mathcal I_{SU(N)}(t)
=\frac1{k!d^k}
\begin{cases}
\mathcal I_{SU(r)}(\zeta),&r\ge1,\\
F(\zeta)^{-1},&r=0,
\end{cases}
$$

with $\mathcal I_{SU(1)}=1$ as a convention for the trivial interacting sector. At $d=1$, the simple pole of $F$ reduces the $U(N)$ order from $N$ to $N-1$ and gives the coefficient $1/N!$ established above.

For fixed root order $d$, the leading residue retains only bounded rank $r<d$. It therefore does not supply an extensive large-rank core. For $d$ growing with $N$, the residual rank can be macroscopic, and this statement no longer rules out extensive coefficient growth. Moreover lower Laurent coefficients at fixed $d$ have not been evaluated here. The formula is a concrete starting point for a simultaneous analysis of root order, pole order, and coefficient charge; it does not justify summing these contributions or infer their microcanonical dominance.

## Relation to residue literature

[Van Leuven–Mathieson–Roy, 2511.10732v4](https://arxiv.org/html/2511.10732v4) give convergent gauge-eigenvalue residue expansions after fixing Weyl symmetry, with full-index results at rank one and a higher-rank Macdonald example. They stress the need to treat non-isolated essential singularities and convergence. Their gauge-eigenvalue residue problem is different from the scalar-fugacity pole considered here. No claim of a uniform large-rank dressed-entropy result is imported from that work.
