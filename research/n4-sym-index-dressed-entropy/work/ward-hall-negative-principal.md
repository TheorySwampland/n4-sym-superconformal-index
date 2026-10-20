# Complete Hall source on a negative principal alphabet

For every integer $k\ge2$, the collective Hall source on the virtual alphabet $-(v+\cdots+v^{k-1})$ has the same distinct-part partition bound as the complete column. The proof extends the native pairing in [the column note](ward-hall-column-macdonald.md) to parameters $(v^k,v)$ and cancels the scalar and finite-norm factors by a residue count. The bound is uniform in $k$. It concerns the combined source, which mixes representation degrees and characters of width at most $k-1$; it is not an estimate for each such character. These are new derivations awaiting review.

## Source and native pairing

Let

$$
\mathcal G_{k,u}(v;\xi)
=\mathcal F_u[-(v+\cdots+v^{k-1})],
\qquad
\mathcal F_u(A)=\operatorname{Tr}(\Psi_A\mathsf R_\xi(0,u)).
\tag{1}
$$

Its mode source is $A_m=-\sum_{j=1}^{k-1}v^{jm}$. The complete Haar activity splits as

$$
\begin{aligned}
a_m
&=1-\frac{(1-u^m)(1-v^m)}{1-v^{km}}\\
&=\frac{v^m-v^{km}}{1-v^{km}}
+u^m\frac{1-v^m}{1-v^{km}}.
\end{aligned}
\tag{2}
$$

The first term is the finite Macdonald density with $(q_{\mathrm M},t_{\mathrm M})=(v^k,v)$, and the second is its Cauchy kernel at homogeneous parameter $u$. The complete scalar source and the base Haar mass are

$$
Z_A=\frac{(v;v)_\infty}{(v^k;v^k)_\infty},
\qquad
J_N(v)=
\frac{(v^k;v^k)_\infty}
{(v;v)_N(v^{N+k};v^k)_\infty}.
\tag{3}
$$

The mass is [the thermal source constant term](ward-hall-thermal-source.md), equation (5), at $h=v^k$, $u=v$. The formula includes $N=0$, where $J_0=1$. Macdonald Cauchy and normalized finite orthogonality give the exact complete source

$$
\boxed{
\mathcal G_{k,u}(v;\xi)
=(\xi;u)_\infty
\sum_{N\ge0}\xi^N
\sum_{\ell(\lambda)\le N}u^{|\lambda|}
E^{(k)}_{N,\lambda}(v),
}
\tag{4}
$$

where

$$
\begin{aligned}
E^{(k)}_{N,\lambda}(v)
&=S_N^{(k)}(v)D_{N,\lambda}^{(k)}(v),\\
S_N^{(k)}(v)
&=Z_AJ_N(v)
=\prod_{j=N+1}^{N+k-1}(v^j;v^k)_\infty,\\
D_{N,\lambda}^{(k)}(v)
&=\prod_{r=1}^N
\frac{(v^r;v^k)_{a_r}}
{(v^{r+k-1};v^k)_{a_r}},
\qquad a_r=\lambda_{N-r+1}.
\end{aligned}
\tag{5}
$$

As in the column proof, the Cauchy factor includes its diagonal mass, and its stable $Q/P$ normalization cancels the inverse stable norm. The factor $(\xi;u)_\infty$ in (4) is the entire Ward grand prefactor.

## Residue cancellation

Set $b_r=r+ka_r$. Since $a_r$ is nondecreasing, $b_r$ is strictly increasing and $b_r\equiv r\pmod k$. For every positive integer $m$, put

$$
t_m=\#\{r:b_r\le m\},
\qquad R_m=\min(m,N).
$$

The active row indices for the exponent of $1-v^m$ in $D_{N,\lambda}^{(k)}$ form the interval $t_m<r\le R_m$. Numerator factors use the residue $r\equiv m\pmod k$, and denominator factors use $r\equiv m+1\pmod k$. For the denominator, this residue condition already implies $r\le m-k+1$ whenever $r\le m$, so it enforces its actual starting exponent $r+k-1$.

The finite-norm exponent therefore telescopes:

$$
\begin{aligned}
e_m(D)
&=\sum_{r=t_m+1}^{R_m}
\left(\mathbf1_{r\equiv m\ (k)}
-\mathbf1_{r-1\equiv m\ (k)}\right)\\
&=\mathbf1_{R_m\equiv m\ (k)}
-\mathbf1_{t_m\equiv m\ (k)}.
\end{aligned}
\tag{6}
$$

The scalar exponent is

$$
e_m(S)=
\mathbf1_{m>N,\ m\not\equiv N\ (k)}
=1-\mathbf1_{R_m\equiv m\ (k)}.
$$

Consequently all denominator factors cancel, and no numerator factor is repeated:

$$
\boxed{
E^{(k)}_{N,\lambda}(v)
=\prod_{\substack{m\ge1\\m\not\equiv t_m\ (\mathrm{mod}\ k)}}
(1-v^m).
}
\tag{7}
$$

The formula also covers $N=0$, with $t_m=0$. At $k=2$ it is the alternating residue formula for the complete column.

## Collective bound

Write

$$
\mathcal Q(R)=\prod_{m\ge1}(1+R^m)
=\sum_{d\ge0}q(d)R^d,
\qquad
K(\rho,U)=\frac{(-\rho;U)_\infty}{(\rho;U)_\infty}.
$$

Equation (7) proves the coefficientwise estimate

$$
\sum_{d\ge0}|[v^d]E^{(k)}_{N,\lambda}(v)|R^d
\preceq\mathcal Q(R).
$$

Using $\sum_{\ell(\lambda)\le N}U^{|\lambda|}=(U;U)_N^{-1}$ and the ordinary $q$-binomial sum over $N$ in (4) gives

$$
\boxed{
\|\mathcal G_{k,u}(v;\xi)\|_{\rho,U,R}
\le K(\rho,U)\mathcal Q(R),
\qquad 0\le\rho,U,R<1,\quad k\ge2.
}
\tag{8}
$$

In particular, with $H_{k,d}(\xi,u)=[v^d]\mathcal G_{k,u}(v;\xi)$,

$$
\boxed{
\|H_{k,d}\|_{\rho,U}
\le K(\rho,U)q(d)\le K(\rho,U)p(d).
}
\tag{9}
$$

The nature of this coefficient is explicit from Schur specialization:

$$
\mathcal G_{k,u}(v;\xi)
=\sum_{\lambda:\lambda_1\le k-1}
(-1)^{|\lambda|}X_\lambda(\xi;0,u)
s_{\lambda'}[v,\ldots,v^{k-1}].
\tag{10}
$$

At a fixed $v$-degree $d$, the nonvacuum terms can have every representation degree $\lceil d/(k-1)\rceil\le|\lambda|\le d$. Thus (9) retains cancellations between different characters and degrees. It does not bound them individually. At $k=2$, only columns survive and $H_{2,d}=(-1)^dX_{(1^d)}$, recovering the column theorem.

## Infinite principal specialization

For each fixed $v$-degree, the source in (1) stabilizes as $k\to\infty$ to $-v/(1-v)$. The same uniform majorant justifies this limit throughout the strict radii in (8). If $\ell=\ell(\lambda)$, the residue formula gives

$$
\lim_{k\to\infty}E^{(k)}_{N,\lambda}(v)
=(v^{N-\ell+1};v)_\infty.
$$

Indeed, for fixed $m$ and sufficiently large $k$, one has $t_m=\min(m,N-\ell)$, so the surviving factors are exactly those with $m>N-\ell$. Summing by $\ell$ and $j=N-\ell$, and using $\sum_{\ell(\lambda)=\ell}u^{|\lambda|}=u^\ell/(u;u)_\ell$, yields two ordinary $q$-binomial sums:

$$
\begin{aligned}
\mathcal F_u\!\left[-\frac{v}{1-v}\right]
&=(\xi;u)_\infty
\left(\sum_{\ell\ge0}\frac{(\xi u)^\ell}{(u;u)_\ell}\right)
\left(\sum_{j\ge0}\xi^j(v^{j+1};v)_\infty\right)\\
&=\frac{(\xi;u)_\infty}{(\xi u;u)_\infty}
\frac{(v;v)_\infty}{(\xi;v)_\infty}\\
&=\boxed{\frac{(v;v)_\infty}{(\xi v;v)_\infty}}.
\end{aligned}
\tag{11}
$$

This collective specialization is independent of $u$. Equations (4)–(11) first hold coefficientwise; (8) supplies absolute convergence and the joint Taylor norm throughout $|\xi|,|u|,|v|<1$. Neither the finite specialization nor its limit is an individual-character estimate beyond the column case.
