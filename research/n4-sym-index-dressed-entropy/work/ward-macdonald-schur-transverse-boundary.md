# Schur-line transverse boundary bound

The complete native density has a first transverse parameter derivative that is bounded uniformly in Fock degree on the Schur line $h=u=s$. The proof retains the spectral difference before estimating the basis connection. Every length-preserving transition cancels; the remaining ribbon path crosses the finite-rank boundary and has a degree-independent row and column count.

After the full grand sum, the joint operator coefficient norm is bounded by one background of the form $\exp(C/(1-S))$, times a fixed strict-radius prefactor. This result concerns the first derivative only. It does not control a higher jet or a finite displacement away from $h=u$.

## Density and norm

Use the ordinary Macdonald scalar product

$$
\langle p_\nu,p_\mu\rangle_{h,u}
=\delta_{\nu\mu}z_\nu
\prod_{m\in\nu}\frac{1-h^m}{1-u^m}.
$$

The zero-extended native density from [ward-macdonald-density-conjugation.md](ward-macdonald-density-conjugation.md) is

$$
D_N(h,u)P_\lambda(h,u)=
\begin{cases}
\displaystyle
\prod_{i=1}^{\ell(\lambda)}
\frac{(u^{N-i+1};h)_{\lambda_i}}
{(hu^{N-i};h)_{\lambda_i}}\,
P_\lambda(h,u),&\ell(\lambda)\leq N,\\[6pt]
0,&\ell(\lambda)>N.
\end{cases}
\tag{1}
$$

Let $\Pi_N$ be the ordinary Hall orthogonal projection onto the span of $s_\lambda$ with $\ell(\lambda)\leq N$. On the Schur line,

$$
P_\lambda(s,s)=s_\lambda,
\qquad
D_N(s,s)=\Pi_N.
\tag{2}
$$

In particular, $D_0$ is the vacuum projection and is independent of both native parameters.

All operator norms below use the fixed ordinary Hall Hilbert space, in which the Schur functions are orthonormal. A degree-preserving operator series
$F(\xi,q,s)=\sum_{a,b,c}F_{a,b,c}\xi^aq^bs^c$
has the coefficient norm

$$
\|F\|_{\rho,Q,S;\mathrm{op}}
=\sum_{a,b,c}\rho^aQ^bS^c
\sup_{d\geq0}\|F_{a,b,c}|_{\Lambda_d}\|_{\mathrm{Hall}}.
\tag{3}
$$

The analogous one-variable notation is $\|\cdot\|_{S;\mathrm{op}}$.
The derivative in this note is $\partial_h$ with $u$ held fixed, followed by the substitution $h=u=s$. It is not the total derivative along the Schur line.

Define

$$
\mathfrak a(S)=
\sum_{m\geq1}\frac{mS^{m-1}}{1-S^m},
\qquad
\mathfrak b(S)=
\sum_{m\geq1}\frac{m^2S^{m-1}}{1-S^m}.
$$

For $\delta_s=1-S$,

$$
\mathfrak a(S)\leq\delta_s^{-3},
\qquad
\mathfrak b(S)\leq(1+S)\delta_s^{-4}
\leq2\delta_s^{-4}.
\tag{4}
$$

The finite-rank first-derivative estimate is

$$
\boxed{
\left\|
\left.\partial_hD_N(h,u)\right|_{h=u=s}
\right\|_{S;\mathrm{op}}
\leq
(N+1)\mathfrak a(S)+\mathfrak b(S),
\qquad N\geq1.
}
\tag{5}
$$

For $N=0$ the derivative is exactly zero. The right side of (5) is independent of the Fock degree.

## Triangular basis connection

Let $M_m$ denote multiplication by $p_m$, with ordinary Hall adjoint $p_m^\perp=m\partial_{p_m}$. The derivative of the native Gram operator at $h=u=s$, expressed relative to the Hall scalar product, is

$$
\left.\partial_h\mathsf H(h,u)\right|_{h=u=s}
=-\mathsf A(s),
\qquad
\mathsf A(s)=
\sum_{m\geq1}\frac{s^{m-1}}{1-s^m}M_mp_m^\perp.
\tag{6}
$$

Indeed, on $p_\nu$ its logarithmic derivative is
$-\sum_m m_m(\nu)m s^{m-1}/(1-s^m)$.

Write the differentiated Macdonald basis as

$$
\left.\partial_hP_\lambda(h,u)\right|_{h=u=s}
=\sum_{\mu<\lambda}\mathsf C_{\mu\lambda}(s)s_\mu,
\tag{7}
$$

where $<$ is strict dominance. Macdonald triangularity gives the displayed support and zero diagonal. Differentiating orthogonality, using (6), gives

$$
\mathsf C_{\mu\lambda}(s)=\mathsf A_{\mu\lambda}(s),
\qquad \mu<\lambda.
\tag{8}
$$

Thus $\mathsf C$ is the strict dominance triangle of $\mathsf A$. One may use any total order refining dominance. Entries between incomparable shapes vanish in the complete Gram derivative by differentiated orthogonality; no estimate requires retaining such entries.

If $\mu\leq\lambda$ in dominance, then $\ell(\mu)\geq\ell(\lambda)$. Equivalently, the specialization kernel spanned by shapes of length greater than $N$ is a fixed ideal, independent of the native parameters. Therefore

$$
[\mathsf C,\Pi_N]
=(I-\Pi_N)\mathsf C\Pi_N.
\tag{9}
$$

There is only the valid-to-invalid cross block. In particular, all transitions that preserve membership in the finite-rank subspace cancel.

Differentiating the complete operator (1), rather than separate projector masses, gives

$$
\left.\partial_hD_N\right|_{h=u=s}
=[\mathsf C,\Pi_N]+\mathsf E_N(s),
\tag{10}
$$

where $\mathsf E_N$ is diagonal in the Schur basis and is estimated below.
The connection itself need not be a bounded operator on the full Hall Hilbert space; only the grouped cross block in (9) is bounded here.

## Ribbon boundary count

For each $m\geq1$, the Murnaghan–Nakayama rule expresses
$M_mp_m^\perp$ as the signed sum of paths

$$
\mu\ \longrightarrow\ \kappa\ \longrightarrow\ \lambda,
$$

where the first step removes an $m$-ribbon and the second adds an $m$-ribbon. Each path has coefficient of absolute value one.

A partition of length at most $N$ has at most $N$ removable $m$-ribbons, and at most $N+m$ addable $m$-ribbons. Of those additions, at most $m$ can increase the length past $N$.

These counts follow directly from beta numbers. If the partition is $\alpha$, its occupied positions are $\beta_i=\alpha_i-i$, with $\beta_i=-i$ beyond its length. Adding an $m$-ribbon moves one occupied position upward by $m$ to an empty position. Only the first $\ell(\alpha)+m$ particles can make such a move. An addition creating a row beyond $N$ must move one of the tail particles indexed by $N+1,\ldots,N+m$, so there are at most $m$ choices. Removal moves a particle downward by $m$; only the first $\ell(\alpha)$ particles can move.

A removal that decreases the length has at most one choice. If the initial length is $L>0$, the lowest empty beta position is $-L$. A length-decreasing move must fill this position, so the moved particle, if it exists, must be at $-L+m$. This also shows directly that the number of removals crossing a prescribed length boundary is at most $m$.

Consider the block with input $\ell(\mu)\leq N$ and output $\ell(\lambda)>N$. For fixed input $\mu$, there are at most $N$ removal choices and then at most $m$ boundary-crossing additions. Hence its absolute column sum is at most $Nm$. For fixed output $\lambda$, a contributing removal from $\lambda$ must cross the boundary; using the coarser bound $m$ on those removals, there are at most $m(N+m)$ choices after the subsequent addition back to an input of length at most $N$. Thus both absolute row and column sums are at most $m(N+m)$.

Taking a dominance triangle only deletes matrix entries from this positive path majorant. The Schur test therefore gives, uniformly in degree,

$$
\left\|
\text{strict dominance part of }
(I-\Pi_N)M_mp_m^\perp\Pi_N
\right\|_{\mathrm{Hall}}
\leq m(N+m).
\tag{11}
$$

For $N=0$ the block is zero: the only valid state is the vacuum, and no positive-size ribbon can be removed from it.

The scalar series $s^{m-1}/(1-s^m)$ in (6) has nonnegative Taylor coefficients. Therefore (11) also gives the operator coefficient norm

$$
\boxed{
\|[\mathsf C,\Pi_N]\|_{S;\mathrm{op}}
\leq
\sum_{m\geq1}\frac{S^{m-1}m(N+m)}{1-S^m}
=N\mathfrak a(S)+\mathfrak b(S),
\qquad N\geq1.
}
\tag{12}
$$

This is where the length spectral difference is used. Estimating the unrestricted basis connection would retain the many interior corner-to-corner paths and would not give the same degree-independent bound.

## Diagonal derivative

For $\ell(\lambda)\leq N$, differentiating the eigenvalue in (1) at $h=u=s$ gives

$$
(\mathsf E_N)_{\lambda\lambda}
=
\sum_{\substack{1\leq i\leq\ell(\lambda)\\1\leq j\leq\lambda_i}}
\frac{s^{N-i+j-1}}{1-s^{N-i+j}}.
\tag{13}
$$

For $\ell(\lambda)>N$ it is zero. The exponent $N-i+j$ is always positive.
For a fixed $t=N-i+j\geq1$, there are at most $t$ cells in this sum. Every summand has nonnegative Taylor coefficients, so coefficientwise

$$
|(\mathsf E_N)_{\lambda\lambda}|
\preceq
\sum_{t\geq1}\frac{t s^{t-1}}{1-s^t}.
$$

Consequently

$$
\|\mathsf E_N\|_{S;\mathrm{op}}\leq\mathfrak a(S).
\tag{14}
$$

Combining (10), (12), and (14) proves (5). For $N=0$, both terms in (10) vanish.

## Complete grand derivative

Retain the complete normalization

$$
G_\xi(h,u;q)
=R_\infty(\xi;q,u)
\sum_{N\geq0}\xi^NW_N(h,u)D_N(h,u),
$$

$$
R_\infty=(\xi;q)_\infty(\xi u;u)_\infty,
\qquad
W_N=\frac1{(u;u)_N(u^Nh;h)_\infty}.
\tag{15}
$$

On $h=u=s$, one has $W_N=\mathcal Z(s)$ for every $N$, and

$$
G_\xi(s,s;q)
=\mathcal Z(s)(\xi q;q)_\infty(\xi s;s)_\infty
\,\xi^{\ell},
\qquad
\xi^\ell s_\lambda=\xi^{\ell(\lambda)}s_\lambda.
\tag{16}
$$

The derivative $\partial_h$ does not act on $R_\infty$. The scalar mass derivative is

$$
\left.\partial_hW_N(h,u)\right|_{h=u=s}
=\mathcal Z(s)\,\mathfrak a_N(s),
\qquad
\mathfrak a_N(s)=
\sum_{j\geq1}\frac{j s^{N+j-1}}{1-s^{N+j}}.
\tag{17}
$$

It has nonnegative Taylor coefficients, and

$$
\mathfrak a_N(S)\leq S^N\mathfrak a(S).
\tag{18}
$$

This includes $N=0$, for which the entire rank-zero derivative comes from $W_0=\mathcal Z(h)$.

For fixed strict radii $0\leq\rho,Q,S<1$, put

$$
\mathcal R(\rho,Q,S)
=(-\rho;Q)_\infty(-\rho S;S)_\infty.
$$

Equations (5), (17), and (18), followed by the convergent geometric rank sum, prove

$$
\boxed{
\begin{aligned}
&
\left\|
\left.\partial_hG_\xi(h,u;q)\right|_{h=u=s}
\right\|_{\rho,Q,S;\mathrm{op}}
\\
&\quad\leq
\mathcal R(\rho,Q,S)\mathcal Z(S)
\left[
\left(
\frac1{1-\rho S}
+\frac{\rho}{1-\rho}
+\frac{\rho}{(1-\rho)^2}
\right)\mathfrak a(S)
+\frac{\rho}{1-\rho}\mathfrak b(S)
\right].
\end{aligned}
}
\tag{19}
$$

All ranks, the full scalar mass, and the complete grand factor are present in (19). The sum over $N\geq1$ of the basis derivative uses
$\sum N\rho^N=\rho/(1-\rho)^2$ and
$\sum\rho^N=\rho/(1-\rho)$; the scalar derivative, including $N=0$, uses $\sum(\rho S)^N=(1-\rho S)^{-1}$.

In particular, (4) yields a bound

$$
\left\|
\left.\partial_hG_\xi\right|_{h=u=s}
\right\|_{\rho,Q,S;\mathrm{op}}
\leq
C_\rho\,\mathcal R(\rho,Q,S)\mathcal Z(S)\,
(1-S)^{-4},
\tag{20}
$$

uniformly in Fock degree. Since

$$
\mathcal Z(S)\leq
\exp\!\left(\frac{\pi^2}{6(1-S)}\right),
\qquad
(-\rho S;S)_\infty
\leq\exp\!\left(\frac{\rho S}{1-S}\right),
$$

the right side is one allowed thermal background
$A(\rho,Q)\exp(C_\rho/(1-S))$.

The estimate is for the grouped first derivative of the complete density. It does not estimate individual Macdonald spectral projectors, differentiate a parameter-dependent Hilbert metric, or supply a convergent all-order expansion away from the Schur line. Higher derivatives can involve new boundary and connection interactions; no bound for those interactions is asserted here.
