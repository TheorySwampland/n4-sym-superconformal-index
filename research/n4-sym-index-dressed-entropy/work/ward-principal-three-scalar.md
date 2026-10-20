# Principal source and the three-scalar correction

Date: 2026-10-20. The negative infinite principal alphabet converts the full two-parameter Ward trace into an auxiliary three-scalar Haar integral. Its first coefficient in the third scalar can be computed exactly at every rank. It differs from the symmetric-power construction from rank one at every rank at least two. Thus the complete Hall-axis principal cancellation does not extend unchanged to two nonzero tangential parameters. This is an exact source identity and a limitation of that proposed simplification, not an index entropy counterexample. The deductions below await independent review.

## Complete source

Use the full Ward ratio and its complete source from [ward-gaussian.md](ward-gaussian.md) and [ward-hook-resummation.md](ward-hook-resummation.md):

$$
\mathcal F_{q,u}(A)=\operatorname{Tr}_{\Lambda}(\Psi_A\mathsf R_\xi(q,u)),
\qquad
R_\infty=(\xi;q)_\infty(\xi u;u)_\infty,
\qquad G=R_\infty^{-1}.
\tag{1}
$$

Here \(\Psi_Ap_m=A_mp_m\). The normal-ordering formula is

$$
\mathcal F_{q,u}(A)=Z_A R_\infty\sum_{N\ge0}\xi^NI_N(A),
\quad
Z_A=\prod_{m\ge1}(1-A_m)^{-1},
\quad
I_N(A)=\int_{U(N)}\exp\left[\sum_{m\ge1}\frac{1-(1-q^m)(1-u^m)/(1-A_m)}m|p_m(U)|^2\right]dU.
\tag{2}
$$

For the virtual alphabet \(A=-v/(1-v)\), one has \(A_m=-v^m/(1-v^m)\), and hence

$$
\boxed{
\mathcal F_{q,u}\!\left[-\frac v{1-v}\right]
=(v;v)_\infty R_\infty\sum_{N\ge0}\xi^N J_N(q,u,v),
}
\tag{3}
$$

where \(J_0=1\) and

$$
J_N(q,u,v)=\int_{U(N)}\exp\left[\sum_{m\ge1}\frac{f_m(q,u,v)}m|p_m(U)|^2\right]dU,
\qquad
f_m=1-(1-q^m)(1-u^m)(1-v^m).
\tag{4}
$$

The letters are three bosonic adjoints of weights \(q,u,v\), three fermionic adjoints of weights \(qu,qv,uv\), and one bosonic adjoint of weight \(quv\). All statements initially hold as formal series. The original Haar integral also converges for strict \(|q|,|u|,|v|<1\) at each fixed rank.

The model has a useful established interpretation. The minimal differential graded resolution of the polynomial algebra in three variables has three generators in degree zero, three commutator generators in degree one, and a Jacobi generator in degree two. Its invariant Euler series is (4). The derived diagonal comparison already fails in three variables; see Berest et al., [*Representation homology, Lie algebra cohomology and the derived Harish-Chandra homomorphism*](https://ems.press/content/serial-article-files/32237), Sections 4.4.3 and 5.2.1, especially Proposition 5.6. The calculation below quantifies this failure directly for the Ward source with two arbitrary tangential variables.

## Exact first coefficient

Since \(A_1=-v+O(v^2)\) and \(A_m=O(v^m)\), only the degree-one symmetric-function space contributes to \([v]\mathcal F\). Its Ward eigenvalue is

$$
R_{(1)}=\frac{1-\xi}{1-\xi qu}.
$$

Consequently

$$
[v]\mathcal F_{q,u}\!\left[-\frac v{1-v}\right]
=-\frac{1-\xi}{1-\xi qu}.
\tag{5}
$$

At \(v=0\), (3) gives \(\sum_N\xi^NJ_N(q,u,0)=G\). Since \((v;v)_\infty=1-v+O(v^2)\), comparison in (3) yields

$$
\boxed{
\sum_{N\ge0}\xi^N[v]J_N(q,u,v)
=G(\xi;q,u)\frac{\xi(1-qu)}{1-\xi qu}.
}
\tag{6}
$$

In particular, putting \(G_n=[\xi^n]G\),

$$
[v]J_N=(1-qu)\sum_{k=0}^{N-1}(qu)^kG_{N-1-k}
\qquad(N\ge1).
\tag{7}
$$

This formula retains both nonzero tangential variables. It is not obtained by extracting individual characters from the collective Hall specialization.

## Symmetric-power comparison

The rank-one integral is exactly

$$
J_1(q,u,v)=\frac{(1-qu)(1-qv)(1-uv)}{(1-q)(1-u)(1-v)(1-quv)},
\qquad [v]J_1=1-qu.
\tag{8}
$$

Define the diagonal symmetric-power candidate by

$$
\mathcal S(\xi;q,u,v)
=\exp\left[\sum_{m\ge1}\frac{\xi^m}mJ_1(q^m,u^m,v^m)\right].
\tag{9}
$$

Its zero-order term is \(G\). Only \(m=1\) contributes to its first \(v\) coefficient, so

$$
[v]\mathcal S=G\xi(1-qu).
$$

Subtracting this from (6) gives the explicit defect

$$
\boxed{
[v]\left(\sum_{N\ge0}\xi^NJ_N-\mathcal S\right)
=G\frac{\xi^2qu(1-qu)}{1-\xi qu}.
}
\tag{10}
$$

For example,

$$
[quv]\left(\sum_{N\ge0}\xi^NJ_N-\mathcal S\right)
=\frac{\xi^2}{1-\xi}.
\tag{11}
$$

Thus the defect is one in multidegree \((1,1,1)\) at every \(N\ge2\). The actual \([quv]J_N\) is \(-1\) at \(N=1\), zero at \(N=2\), and one at \(N\ge3\); the diagonal candidate gives \(-1,-1,0\), respectively. These agree with the Euler-characteristic comparison in the cited source, while (10) supplies its full first-\(v\) dependence.

## Stable first coefficient and scope

Let \(\mathsf P(q)=(q;q)_\infty^{-1}\). For any fixed strict tangential coefficient radii \(Q,U<1\), choose \(R>1\) with \(RQ<1\) and \(RU<1\). In (6), the pole at \(\xi=1\) has coefficient

$$
\lim_{\xi\to1}(1-\xi)G\frac{\xi(1-qu)}{1-\xi qu}
=\mathsf P(q)\mathsf P(u).
$$

After subtracting \(\mathsf P(q)\mathsf P(u)/(1-\xi)\), the remainder is analytic for \(|\xi|\le R\). On slightly smaller tangential radii its joint Taylor norm is finite, by the explicit convergent products and the removable factor at \(\xi=1\). Choosing a spare tangential radius before choosing \(R\) therefore proves

$$
\|[v]J_N-\mathsf P(q)\mathsf P(u)\|_{Q,U}
\le C_{Q,U,R}R^{-N}.
\tag{12}
$$

At \(q=0\), the complete identity in [ward-hall-negative-principal.md](ward-hall-negative-principal.md) is stronger: the whole Ward source is \((v;v)_\infty/(\xi v;v)_\infty\), independent of \(u\). Equation (10) shows exactly why the analogous diagonal simplification fails once \(qu\ne0\). It does not exclude a different exact representation or a useful bound on the completed two-parameter source.

Finally, (4) is an auxiliary Ward model with three independent scalar weights and no angular denominator. It is not a physical specialization of the balanced index at arbitrary nonzero \(q,u,v\). Neither its finite-degree defect nor (12) gives a quadratic-charge window rate for the original problem.
