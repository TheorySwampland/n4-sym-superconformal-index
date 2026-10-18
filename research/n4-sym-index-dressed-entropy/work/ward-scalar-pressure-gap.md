# Scalar Ward pressure gap

The scalar thermal trace has a positive normalization by $R_\infty$. Its deviation from the partition generating function is bounded by its first grand-fugacity coefficient, with a thermal pressure strictly below $\pi^2/6$ at every fixed strict pair of tangential radii. The exact native Macdonald expansion is positive after its scalar mass and finite norm are combined.

## Boundary cancellation

Write

$$
R_\lambda(\xi;q,u)=\prod_{(i,j)\in\lambda}
\frac{1-\xi q^{j-1}u^{i-1}}{1-\xi q^ju^i},\qquad
R_\infty=(\xi;q)_\infty(\xi u;u)_\infty,
\qquad F_\lambda=\frac{R_\lambda}{R_\infty}.
$$

For nonempty $\lambda$, let $L=\lambda_1$, $\ell=\ell(\lambda)$, and use the zero-based cell set
$D_\lambda=\{(j-1,i-1):(i,j)\in\lambda\}$.
Every numerator cell with both coordinates positive cancels a denominator cell: $D_\lambda$ is an order ideal, so $(a,b)\in D_\lambda$ with $a,b\geq1$ implies $(a-1,b-1)\in D_\lambda$. The uncancelled numerator is $(\xi;q)_L(\xi u;u)_{\ell-1}$. Therefore

$$
\boxed{
F_\lambda
=\prod_{(a,b)\in E_\lambda}(1-\xi q^au^b)^{-1},\qquad
E_\lambda=
\bigl((D_\lambda+(1,1))\setminus D_\lambda\bigr)
\cup\{(a,0):a\geq L\}
\cup\{(0,b):b\geq\ell\}.
}
\tag{1}
$$

The three sets are disjoint. For the empty partition, use
$E_\varnothing=\{(a,0):a\geq0\}\cup\{(0,b):b\geq1\}$, giving $F_\varnothing=R_\infty^{-1}$.
In particular, every $F_\lambda$ has nonnegative joint coefficients in $\xi,q,u$ and constant term one in $\xi$.

Fix $0<\rho,Q,U<1$ and set

$$
G(\rho,Q,U)=\prod_{a,b\geq0}(1-\rho Q^aU^b)^{-1}<\infty.
$$

Finiteness follows, for example, from
$\log G\leq\rho/((1-\rho)(1-Q)(1-U))$.
Since $1-\prod_j(1-t_j)\leq\sum_jt_j$ for $0\leq t_j<1$, (1) gives

$$
\boxed{
F_\lambda(\rho;Q,U)-1
\leq \rho G(\rho,Q,U)\,[\xi]F_\lambda(\xi;Q,U).
}
\tag{2}
$$

This holds uniformly over all partitions, including the empty partition.

## Native grand expansion

Let $\mathcal T(h)=\operatorname{Tr}(h^L\mathsf R_\xi)=\sum_\lambda h^{|\lambda|}R_\lambda$ and $\mathcal Z(h)=(h;h)_\infty^{-1}$. The scalar specialization of the exact [Gaussian Ward identity](ward-gaussian.md) is

$$
\frac{\mathcal T(h)}{R_\infty}
=\mathcal Z(h)\sum_{N\geq0}\xi^N
\mathbb E_{U(N)}\Omega[fZZ^{-1}],\qquad
f_m=1-\frac{(1-q^m)(1-u^m)}{1-h^m}.
\tag{3}
$$

Split $f_m=(u^m-h^m)/(1-h^m)+q^m(1-u^m)/(1-h^m)$. The first summand supplies the native Macdonald measure with parameters $(h,u)$ and scalar mass $(h;h)_\infty W_N$, where

$$
W_N=\frac1{(u;u)_N(u^Nh;h)_\infty},\qquad
D_{N,\kappa}=\prod_{i=1}^{\ell(\kappa)}
\frac{(u^{N-i+1};h)_{\kappa_i}}
{(hu^{N-i};h)_{\kappa_i}}.
$$

The second summand has native Cauchy expansion
$\sum_{\ell(\kappa)\leq N}q^{|\kappa|}P_\kappa(Z;h,u)Q_\kappa(Z^{-1};h,u)$.
Normalized orthogonality gives $\langle P_\kappa,Q_\kappa\rangle_{N;h,u}=D_{N,\kappa}$. Hence

$$
\boxed{
\frac{\mathcal T(h)}{R_\infty}
=\sum_{N\geq0}\xi^N W_N
\sum_{\ell(\kappa)\leq N}q^{|\kappa|}D_{N,\kappa}.
}
\tag{4}
$$

There is no additional $(q;q)_N$ denominator. At $N=0$ only $\kappa=\varnothing$ occurs and $W_0=\mathcal Z(h)$. At $N=1,h=0$, the coefficient is
$W_1\sum_{k\geq0}q^kD_{1,(k)}=(1-u)^{-1}+q/(1-q)=(1-qu)/((1-q)(1-u))$, as required by $[h^0]\mathcal T=1$.

The individual $D_{N,\kappa}$ need not have positive coefficients. Positivity of (4) follows by combining them with $W_N$. For nonempty $\kappa$ of length $s\leq N$, the cancellation proved in [ward-hall-thermal-source.md](ward-hall-thermal-source.md) gives

$$
W_ND_{N,\kappa}
=\frac1{(u;u)_{N-s}}
\frac1{(u^Nh^{\kappa_1};h)_\infty}
\prod_{i=1}^{s-1}\frac1{(u^{N-i}h^{\kappa_{i+1}};h)_{\kappa_i-\kappa_{i+1}+1}}
\frac1{(u^{N-s}h;h)_{\kappa_s}}.
\tag{5}
$$

Every factor is reciprocal with nonnegative coefficients; the empty case is $W_N$ itself.

## First coefficient and thermal bound

Taking $N=1$ in (4), and using $W_1=(u;h)_\infty^{-1}$, gives

$$
\begin{aligned}
[\xi]\frac{\mathcal T(h)}{R_\infty}
&=\sum_{k\geq0}\frac{q^k}{(h;h)_k(u h^k;h)_\infty}\\
&=\frac{(qu;h)_\infty}{(q;h)_\infty(u;h)_\infty}
=\mathcal Z(h)I_1^U(q,u;h).
\end{aligned}
\tag{6}
$$

The product equality is the $h$-binomial identity after factoring $(u;h)_\infty^{-1}$. The displayed sum also proves positivity of the product ratio, including its joint $q,u,h$ coefficients.

Because $\mathcal T/R_\infty-\mathcal Z=\sum_\lambda h^{|\lambda|}(F_\lambda-1)$ is coefficientwise nonnegative, summing (2) proves the joint coefficient-norm estimate

$$
\boxed{
\left\|\frac{\mathcal T(h)}{R_\infty}-\mathcal Z(h)\right\|_{\rho,Q,U,H}
\leq \rho G(\rho,Q,U)
\frac{(QU;H)_\infty}{(Q;H)_\infty(U;H)_\infty},
\qquad 0<\rho,Q,U,H<1.
}
\tag{7}
$$

Set $H=e^{-\varepsilon}$ and

$$
A_{Q,U}=\operatorname{Li}_2(Q)+\operatorname{Li}_2(U)-\operatorname{Li}_2(QU),\qquad A_0=\frac{\pi^2}{6}.
$$

Using $(1-e^{-x})^{-1}\leq1+x^{-1}$ gives the explicit thermal estimate

$$
\boxed{
\frac{(QU;H)_\infty}{(Q;H)_\infty(U;H)_\infty}
\leq\frac{1-QU}{(1-Q)(1-U)}
\exp\!\left(\frac{A_{Q,U}}\varepsilon\right),\qquad
A_0-A_{Q,U}=\sum_{m\geq1}\frac{(1-Q^m)(1-U^m)}{m^2}>0.
}
\tag{8}
$$

Thus the normalized scalar remainder has a strict pressure gap. The statement is at fixed strict radii; the gap tends to zero when either tangential radius tends to one.

## Bath-degree loss

The positive expansion (4) permits absorption of a fixed polynomial loss in $|\kappa|$ by enlarging the $q$ radius. For $Q<Q_+<1$ and any integer $m\geq0$,

$$
(|\kappa|+1)^m Q^{|\kappa|}
\leq B_m(Q,Q_+)Q_+^{|\kappa|},\qquad
B_m(Q,Q_+)=\sup_{k\geq0}(k+1)^m(Q/Q_+)^k<\infty.
\tag{9}
$$

For the remainder one keeps $N\geq1$ in (4), then applies (7) at $Q_+$. Its pressure $A_{Q_+,U}$ is still strictly below $A_0$. A fixed polynomial in $N$ is absorbed in the same way by enlarging $\rho$ within the unit disk. This argument uses the completed positive weight $W_ND_{N,\kappa}$ throughout.
