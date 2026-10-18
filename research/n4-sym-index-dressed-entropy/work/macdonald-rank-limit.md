# Stable rank limit on the scalar Macdonald slice

The exact scalar Ward trace gives more than zero rank pressure. At every fixed strict triple of fugacity radii, the full scalar Macdonald index converges exponentially in rank to its multigraviton product, in the joint absolute coefficient norm. This excludes a macroscopic saddle on that entire slice in the order of limits relevant here. It does not establish continuity of rank pressure under a nonzero physical elliptic deformation. This is a new derivation from the established Ward identity and awaits independent review.

## Exact scalar trace

Set $s=z=0$ in the independent-fugacity identity of [ward-physical-trace.md](ward-physical-trace.md), retaining $q,u,h$ independent. The Haar letter and grand-rank identity are

$$
f_m=1-\frac{(1-q^m)(1-u^m)}{1-h^m},
\qquad
\sum_{N\ge0}\xi^N I_N^U(q,u;h)
=(h;h)_\infty G(\xi;q,u)T(\xi;q,u;h),
\tag{1}
$$

$$
G=\frac1{(\xi;q)_\infty(\xi u;u)_\infty},
\qquad
T=\sum_\lambda h^{|\lambda|}R_\lambda,
\qquad
R_\lambda=\prod_{(i,j)\in\lambda}
\frac{1-\xi q^{j-1}u^{i-1}}{1-\xi q^ju^i}.
\tag{2}
$$

Here $(a;b)_\infty=\prod_{k\ge0}(1-ab^k)$. Equation (1) is first an identity of formal series. The bounds below justify its analytic continuation in the rank fugacity beyond the unit disk after a single simple pole is removed.

Fix $0<Q,U,H<1$ and choose

$$
1<r<\frac1{\max(Q,U)}.
\tag{3}
$$

Write $\|\cdot\|_{r,Q,U,H}$ for the absolute coefficient norm in $(\xi,q,u,h)$ at these radii. The factor $1-\xi$ occurs in every nonempty $R_\lambda$. Define

$$
\widetilde R_\lambda=\frac{R_\lambda}{1-\xi}
\quad(\lambda\ne\varnothing),
\qquad
B=\sum_{\lambda\ne\varnothing}h^{|\lambda|}\widetilde R_\lambda.
\tag{4}
$$

Condition (3) implies $rQU<1$. Therefore

$$
\|\widetilde R_\lambda\|_{r,Q,U}
\le P_r(Q,U)
:=
\frac{\displaystyle\prod_{\substack{i,j\ge0\\(i,j)\ne(0,0)}}(1+rQ^jU^i)}
{\displaystyle\prod_{i,j\ge1}(1-rQ^jU^i)}
<\infty,
\tag{5}
$$

uniformly in the nonempty partition. The numerator and denominator products have summable nonconstant terms, and each finite cell set is a subset of the displayed grids. With

$$
\mathcal Z(H)=\prod_{m\ge1}(1-H^m)^{-1},
$$

it follows that

$$
\|B\|_{r,Q,U,H}
\le P_r(Q,U)(\mathcal Z(H)-1),
\qquad
T=1+(1-\xi)B.
\tag{6}
$$

In particular, $T(1;q,u;h)=1$ for every strict triple. This statement evaluates the complete scalar trace, so it retains all of its cancellations.

## Pole removal and exponential convergence

Put

$$
g(\xi;q,u)=(1-\xi)G(\xi;q,u)
=\frac1{(\xi q;q)_\infty(\xi u;u)_\infty},
\qquad
g_1=g(1;q,u).
\tag{7}
$$

Both $g$ and $B$ have finite coefficient norm at the radius $r$ in (3). Substituting (6) into (1) gives

$$
\sum_{N\ge0}\xi^N I_N^U
=\frac{I_\infty^U}{1-\xi}
+(h;h)_\infty
\left[
\frac{g(\xi)-g_1}{1-\xi}+g(\xi)B(\xi)
\right],
\tag{8}
$$

where

$$
\boxed{\qquad
I_\infty^U(q,u;h)
=\frac{(h;h)_\infty}{(q;q)_\infty(u;u)_\infty}.
\qquad}
\tag{9}
$$

The apparent pole in the first term inside brackets in (8) is removable. To retain the joint coefficient norm, write $g(\xi)=\sum_{n\ge0}a_n(q,u)\xi^n$. Every $a_n$ has nonnegative coefficients, so

$$
\left\|\frac{g(\xi)-g_1}{1-\xi}\right\|_{r,Q,U}
=\frac{g(r;Q,U)-g(1;Q,U)}{r-1}.
\tag{10}
$$

Indeed, $(\xi^n-1)/(1-\xi)=-(1+\xi+\cdots+\xi^{n-1})$, with a common sign in every coefficient. Define

$$
E(H)=\prod_{m\ge1}(1+H^m),
$$

$$
C_r=E(H)\left[
\frac{g(r;Q,U)-g(1;Q,U)}{r-1}
+g(r;Q,U)P_r(Q,U)(\mathcal Z(H)-1)
\right].
\tag{11}
$$

Extracting $\xi^N$ in (8) proves the explicit estimate

$$
\boxed{\qquad
\|I_N^U-I_\infty^U\|_{Q,U,H}
\le C_r r^{-N}.
\qquad}
\tag{12}
$$

Every constant is finite at the fixed strict radii. No restriction on the phases of $q,u,h$ has been imposed. The rate and constant may deteriorate as the tangential radii close; the assertion is not uniform at $Q=U=1$.

The rank-independent abelian factor is

$$
I_1^U=\frac{(qu;h)_\infty(h;h)_\infty}
{(q;h)_\infty(u;h)_\infty}.
\tag{13}
$$

It and its inverse have finite joint coefficient norm at every strict triple. Consequently (12) transfers to $SU(N)$, with stable value

$$
I_\infty^{SU}
=\frac{(q;h)_\infty(u;h)_\infty}
{(qu;h)_\infty(q;q)_\infty(u;u)_\infty}.
\tag{14}
$$

The products in (9) and (14) are nonzero in the strict polydisc. Thus the scalar logarithmic rank pressure is exactly zero, including at complex phases; possible finite-rank zeros disappear for all sufficiently large ranks at each fixed parameter point.

## Consequence for a corner saddle

This computation sharpens the distinction between a local gauge-integrand saddle and the complete signed index. The scalar slice can have modes with $\operatorname{Re}(1-f_m)<0$, but (12) still holds. Such an integrand instability therefore cannot by itself imply positive full-index pressure.

The Macdonald calculation in [Choi–Kim–Kim–Nahmgoong, section 3, equations (3.3)–(3.4)](https://arxiv.org/html/1810.12067v3#S3) starts from this same letter and assumes a maximally deconfining gauge saddle in a small-angular-potential limit. That saddle expression is not a fixed-fugacity, large-rank theorem for the complete index. Equation (12) prevents using it as evidence of positive scalar pressure in the present order of limits. No claim about a boundary-first scaling regime follows from (12).

For the desired physical perturbation, one instead takes $z=sh/(qu)$ with $s\ne0$. The activity is no longer scalar on homogeneous symmetric functions, so the factorization of the trace into the uniformly bounded eigenvalue products in (5) is unavailable. A counterexample to the uniform physical Ward neighborhood must therefore establish a new full-index effect at nonzero $s,z$, or demonstrate loss of a rank-fugacity neighborhood in the coupled tangential limit. Neither an inherited Macdonald clump action nor a negative real Fourier coefficient establishes that effect.

The complementary [corner-phase-slice.md](corner-phase-slice.md) gives further exact full-index phase specializations with a stable rank limit at nonzero physical $s,z$. These exclude several simple root-phase candidates without deciding the required joint coefficient norm.
