# One marked Ward trace

The complete first perturbation away from the scalar activity $h^D$ can be reduced to diagonal Macdonald eigenvalues, at every grand-rank order. A Pieri commutator identity supplies the cancellation needed for this reduction. The resulting trace has a joint coefficient bound at fixed strict tangential radii and a grand-fugacity radius depending only on $|h|$. This is a one-mark theorem; it does not sum arbitrary transverse orders.

## Operator

Use the modified Macdonald convention of [ward-gaussian.md](ward-gaussian.md). Put

$$
a=qu,\qquad M=(1-q)(1-u),\qquad
\mathsf R_\xi\widetilde H_\lambda
=R_\lambda\widetilde H_\lambda,
\qquad
R_\lambda=\prod_{(i,j)\in\lambda}
\frac{1-\xi q^{j-1}u^{i-1}}{1-\xi q^ju^i}.
$$

Let $p$ denote multiplication by $p_1$, let $\partial=\partial_{p_1}$, and use the unsigned nabla operator

$$
\nabla\widetilde H_\lambda
=\left(\prod_{(i,j)\in\lambda}q^{j-1}u^{i-1}\right)
\widetilde H_\lambda.
$$

Define

$$
E_k=\nabla^kp\nabla^{-k},\qquad
C_k=[\partial,E_k],\qquad k\geq0.
$$

An $E_k$ Pieri edge that adds a cell of weight $\chi=q^{j-1}u^{i-1}$ is the ordinary $p_1$ edge multiplied by $\chi^k$. In particular, $E_0=p$ and $C_0=1$.

[Garsia–Haglund–Xin–Zabrocki, Theorem 2.2 and Theorem I.1](https://arxiv.org/pdf/1407.7916) identify these commutators with their operators $Q_{k,0}$ and give, for $k\geq1$,

$$
\boxed{
C_k\widetilde H_\lambda
=c_k(\lambda)\widetilde H_\lambda,
\qquad
c_k(\lambda)
=\frac{a}{a-1}
h_k\left[(M\mathsf B_\lambda-1)(a^{-1}-1)\right].
}
$$

Their conventions are $Q_{k,1}=-E_k$ and $Q_{0,-1}=-M\partial$, so their commutator normalization gives precisely the displayed $C_k$. The complete generating function is

$$
\mathscr C_\lambda(t)
:=\sum_{k\geq0}c_k(\lambda)t^k
=\frac{1-P_\lambda(t)}{1-a},
\qquad
P_\lambda(t)
=a\operatorname{Exp}\left[t(M\mathsf B_\lambda-1)(a^{-1}-1)\right].
\tag{1}
$$

Here $c_0=1$. These are diagonal commutators, not separately estimated transition probabilities.

## Corner cancellation

Let $\mathcal A_\lambda$ and $\mathcal R_\lambda$ be the addable and removable cell weights. The elementary boundary identity is

$$
M\mathsf B_\lambda-1
=a\sum_{\chi\in\mathcal R_\lambda}\chi
-\sum_{\chi\in\mathcal A_\lambda}\chi.
$$

Thus (1) becomes the rational product

$$
P_\lambda(t)
=a\,
\frac{
\displaystyle\prod_{\chi\in\mathcal A_\lambda}(1-t\chi/a)
\prod_{\chi\in\mathcal R_\lambda}(1-at\chi)
}{
\displaystyle\prod_{\chi\in\mathcal A_\lambda}(1-t\chi)
\prod_{\chi\in\mathcal R_\lambda}(1-t\chi)
}.
\tag{2}
$$

All its poles in $t$ lie outside $|t|<1$ when $|q|,|u|\leq1$. For nonempty $\lambda$ of width $L$ and height $J$, the only negative $q,u$ powers in the numerator occur at the two axis addable cells. They cancel explicitly:

$$
a(1-tq^{L-1}/u)(1-tu^{J-1}/q)
=qu-t(q^L+u^J)+t^2q^{L-1}u^{J-1}.
\tag{3}
$$

Every other factor in (2) has nonnegative $q,u$ powers.

Write $\|\cdot\|_{Q,U,r}$ for the absolute coefficient norm at $|q|=Q<1$, $|u|=U<1$, and $|t|=r<1$. Each corner set has distinct horizontal coordinates and distinct vertical coordinates. Its weighted-content sum is consequently at most

$$
\sigma=\frac1{1-\min(Q,U)}.
$$

The same bound applies to the interior addable contents after dividing by $qu$. From (2)–(3), a positive majorant is

$$
P^+(r)=(Q+r)(U+r)
\exp\left[r\sigma(1+QU)+\frac{2r\sigma}{1-r}\right].
$$

Its constant term is $QU$, so $\|P_\lambda-a\|\leq P^+(r)-QU$. Define

$$
\mathscr J_\lambda(t)
=\sum_{k\geq1}c_k(\lambda)t^{k-1}.
$$

Equation (1) then gives the uniform bound

$$
\boxed{
\|\mathscr J_\lambda\|_{Q,U,r}\leq
B(Q,U,r):=
\max\left\{
\frac1{1-r},
\frac{P^+(r)-QU}{r(1-QU)}
\right\}.
}
\tag{4}
$$

The first entry includes the empty partition, for which $\mathscr C_\varnothing(t)=1/(1-t)$. At fixed $r$, this bound remains bounded as $Q\uparrow1$ with $U<1$ fixed. When both radii close, its logarithm has at most reciprocal-gap growth, plus a logarithm from $1-QU$.

## Thermal recurrence

Put

$$
T_0(h)=\operatorname{Tr}(h^D\mathsf R_\xi),\qquad
S_k(h)=\operatorname{Tr}(h^D E_k\partial\mathsf R_\xi),
\qquad
F_k(h)=\operatorname{Tr}(h^D C_k\mathsf R_\xi).
$$

Initially these identities are formal in $h,\xi$ over $\mathbb Q(q,u)$. On each fixed homogeneous degree, the relevant sums are finite. Reindex the addable-cell contribution to $F_k$ by the larger partition. Removing a cell of weight $\chi$ changes the eigenvalue by

$$
\frac{R_{\lambda\setminus\square}}{R_\lambda}
=\frac{1-a\xi\chi}{1-\xi\chi}.
$$

The resulting exact recurrence is

$$
\boxed{
hF_k=(1-h)S_k+(1-a)\sum_{j\geq1}\xi^jS_{k+j}.
}
\tag{5}
$$

This argument keeps both Pieri directions paired. In particular, it does not bound their two coefficients independently.

Set

$$
t_*=-\frac{\xi(h-a)}{1-h}.
$$

Inverting the scalar multiplier in (5), or equivalently expanding

$$
\frac{1-\xi\chi}{(1-h)+(h-a)\xi\chi}
=\frac1{1-h}
\left[1-\frac{(1-a)\xi}{1-h}
\sum_{k\geq1}t_*^{k-1}\chi^k\right],
$$

gives the all-grand-rank identity

$$
\boxed{
\operatorname{Tr}(h^D p_1\partial_{p_1}\mathsf R_\xi)
=\frac{h}{1-h}T_0(h)
-\frac{h(1-a)\xi}{(1-h)^2}
\sum_\lambda h^{|\lambda|}R_\lambda
\mathscr J_\lambda(t_*).
}
\tag{6}
$$

The right side contains only diagonal spectral data with the explicit corner product (2).

## Physical first derivative

Use the complete physical activity from [ward-physical-trace.md](ward-physical-trace.md):

$$
A_m(s,h,z)=
\frac{s^m+h^m-(sh)^m-z^m}{1-z^m}
=h^m+(1-h^m)\frac{s^m-z^m}{1-z^m},
\qquad
T(s,h,z)=\operatorname{Tr}(\Psi_A\mathsf R_\xi).
$$

The expansion here keeps $s,h,z$ independent; physical balancing is imposed afterwards. Only mode one contributes at total $(s,z)$ degree one. Therefore

$$
[s]T=-[z]T
=\frac{1-h}{h}\operatorname{Tr}(h^D p_1\partial_{p_1}\mathsf R_\xi).
$$

Substitution of (6) removes the apparent $h^{-1}$ and yields

$$
\boxed{
[s]T=-[z]T
=T_0(h)-\frac{(1-a)\xi}{1-h}
\sum_\lambda h^{|\lambda|}R_\lambda
\mathscr J_\lambda(t_*).
}
\tag{7}
$$

At $\xi=0$ this gives the derivative of the exact vacuum factor $(z;z)_\infty/[(s;s)_\infty(h;h)_\infty]$.

## Coefficient estimate

A bound uniform in the partition for the scalar eigenvalue follows by telescoping its logarithm along rows and columns. The identity

$$
(1-a^m)\mathsf B_\lambda(q^m,u^m)
=(1-q^m)\mathsf B_\lambda(q^m,u^m)
+q^m(1-u^m)\mathsf B_\lambda(q^m,u^m)
$$

gives

$$
\|R_\lambda\|_{\rho,Q,U}\leq L(\rho,Q,U):=
\exp\left[
2\sum_{m\geq1}\frac{\rho^m}{m}
\left(\frac1{1-U^m}+\frac{Q^m}{1-Q^m}\right)
\right],
\tag{8}
$$

independently of $\lambda$, for every fixed $\rho,Q,U<1$. The constant may diverge as the tangential radii close; this is permitted for the rank-pressure application. Consequently $\|T_0\|\leq Z(H)L$, where $H<1$ is the $h$ radius and $Z(H)=\prod_{m\geq1}(1-H^m)^{-1}$.

Choose $r<1$ so that

$$
\frac{\rho(H+QU)}{1-H}\leq r.
\tag{9}
$$

Then the substitution $t=t_*$ is bounded in the joint coefficient norm, and (4), (7), (8) imply

$$
\boxed{
\|[s]T\|_{\rho,Q,U,H}
=\|[z]T\|_{\rho,Q,U,H}
\leq Z(H)L(\rho,Q,U)
\left[1+\frac{(1+QU)\rho}{1-H}B(Q,U,r)\right].
}
\tag{10}
$$

For example, $r=1/2$ and $\rho\leq(1-H)/4$ work for all $Q,U<1$. Thus the grand-fugacity radius in this one-mark estimate need not shrink as both tangential radii approach one.

The restriction (9) belongs to this Cartan expansion. The exact formal identity does not establish convergence of its separately majorized terms beyond that region. More importantly, higher transverse orders involve several marked currents and their commutators. The single-current product (2) does not bound those correlations by a convergent all-order series. No fixed positive physical transverse neighborhood, and no crossing of the threshold $\beta_p\beta_q<\pi^2$, is proved here.
