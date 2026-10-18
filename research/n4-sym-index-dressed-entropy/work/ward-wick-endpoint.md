# Normalized Wick trace at the stationary endpoint

After the physical parameter exchange, the complete normalized Ward trace at spectral parameter $q=1$ is an explicit infinite product. Multiplying by its known thermal counterterm gives a joint coefficient bound uniform up to the thermal unit circle, at a grand-fugacity radius independent of the thermal gap. This uses the full physical activity with both denominator fugacities. It is an endpoint result: a neighborhood in the remaining spectral parameter is not established.

## Physical covariance

Use the exchanged trace of [ward-physical-trace.md](ward-physical-trace.md). Its spectral parameters are $(q,z)$, while its mode activity and normalized covariance are

$$
A'_m=\frac{s^m+h^m-(sh)^m-u^m}{1-u^m},
\qquad
C_m=\frac{A'_m}{1-A'_m}
=\frac{s^m+h^m-(sh)^m-u^m}{(1-s^m)(1-h^m)}.
$$

Write $\tau_C$ for the vacuum-normalized oscillator trace. On a finite normally ordered monomial it is

$$
\tau_C\left(\prod_m p_m^{a_m}\partial_{p_m}^{b_m}\right)
=\mathbf1_{\mathbf a=\mathbf b}\prod_m a_m!C_m^{a_m}.
$$

Equivalently, it is $\operatorname{Tr}(\Psi_{A'}\,\cdot)/\operatorname{Tr}\Psi_{A'}$ in a convergent trace chamber, followed by the formal continuation provided by normal ordering.

Put

$$
\mathcal D_m=(1-s^m)(1-h^m).
$$

The exact covariance decomposition is

$$
\boxed{\quad
C_m=-u^m+(1-u^m)(\mathcal D_m^{-1}-1).
\quad}
$$

The correction to $-u^m$ is summable in $m$ at fixed strict $s,h$ radii, uniformly for $|u|\le1$. In particular, the covariance remains bounded as $|u|\uparrow1$.

Define the normalized complete ratio and its thermal counterterm by

$$
\mathcal W(\xi;q,z;s,h,u)=\tau_C\bigl(\mathsf R_\xi(q,z)\bigr),
\qquad
\widehat{\mathcal W}
=(\xi u;u)_\infty\mathcal W.
$$

## Exact baseline

The parameter permutation of [ward-physical-trace.md](ward-physical-trace.md) implies

$$
\boxed{\quad
\mathcal W(\xi;q,0;0,0,u)
=\frac1{(\xi u;u)_\infty},
\qquad
\widehat{\mathcal W}(\xi;q,0;0,0,u)=1.
\quad}
$$

Indeed, before exchanging $u$ and $z$, setting $s=h=z=0$ makes every activity zero. The complete trace is then its vacuum entry $1$, and the grand-rank function is $G(\xi;q,u)$. After exchange it is $G(\xi;q,0)\mathcal W$; the ratio of these two scalar products is exactly $(\xi u;u)_\infty^{-1}$. This identity holds for arbitrary spectral $q$ in the original formal chamber.

## Complete stationary product

The stationary diagonal formula, using the symmetry between the two modified Macdonald parameters, is

$$
[p_\nu]\mathsf R_\xi(1,z)p_\nu
=\prod_{m\in\nu}\kappa_m,
\qquad
\kappa_m=\frac{1-\xi}{1-\xi z^m}.
$$

Consequently the oscillator traces sum exactly:

$$
\mathcal W(\xi;1,z;s,h,u)
=\prod_{m\ge1}\frac{1-A'_m}{1-A'_m\kappa_m}
=\prod_{m\ge1}\frac1{1+C_m(1-\kappa_m)}.
$$

Define

$$
\begin{aligned}
J_m
&=z^m-(1-z^m)C_m\\
&=\frac{u^m+z^m-(uz)^m-s^m-h^m+(sh)^m}
{(1-s^m)(1-h^m)}.
\end{aligned}
$$

Then

$$
\boxed{\quad
\mathcal W(\xi;1,z;s,h,u)
=\prod_{m\ge1}\frac{1-\xi z^m}{1-\xi J_m}.
\quad}
$$

This is a formal identity in the independent fugacities $u,z,s,h$, with coefficients rational or formal in $\xi$. Every nonconstant term in its $m$th factor has fugacity degree at least $m$, so the product is coefficientwise well defined. It also supplies an analytic continuation of the normalized trace whenever the product converges.

For fixed strict radii $U,Z,S,H<1$, the sequence $\|J_m\|_{U,Z,S,H}$ is summable. Its supremum admits a bound independent of $U\le1$:

$$
\|J_m\|_{U,Z,S,H}
\le\frac{U^m+Z^m+(UZ)^m+S^m+H^m+(SH)^m}
{(1-S^m)(1-H^m)}
\le\frac{1+2Z+S+H+SH}{(1-S)(1-H)}.
$$

Thus even the unrenormalized product has a fixed positive grand-fugacity radius independent of $U\uparrow1$, with a prefactor that may diverge. Retaining the thermal counterterm gives the stronger bound below.

## Counterterm cancellation

Set

$$
V_m=\frac{z^m-s^m-h^m+(sh)^m}{(1-s^m)(1-h^m)}.
$$

A direct identity is

$$
J_m=u^m+(1-u^m)V_m.
$$

The counterterm therefore combines with each denominator before any norm is taken:

$$
\boxed{\quad
\widehat{\mathcal W}(\xi;1,z;s,h,u)
=\prod_{m\ge1}(1-\xi z^m)
\left(1-\frac{\xi(1-u^m)}{1-\xi u^m}V_m\right)^{-1}.
\quad}
$$

The correction $V_m$ decays geometrically at strict $Z,S,H$, uniformly in $u$. The factor containing the thermal parameter has the exact joint Wiener norm

$$
\left\|\frac{\xi(1-u^m)}{1-\xi u^m}\right\|_{\rho,U}
=\frac{\rho(1+U^m)}{1-\rho U^m}
\le\frac{2\rho}{1-\rho},
\qquad U\le1.
$$

To see the equality, expand it as

$$
\sum_{r\ge0}\xi^{r+1}\bigl(u^{mr}-u^{m(r+1)}\bigr).
$$

For each fixed grand degree, its two fugacity monomials are distinct; summing their absolute coefficients gives the displayed geometric series.

## Uniform joint coefficient bound

Fix $0\le Z,S,H<1$ and define

$$
V_*=
\frac{Z+S+H+SH}{(1-S)(1-H)},
$$

$$
L_V=
\frac1{(1-S)(1-H)}
\left(
\frac Z{1-Z}+\frac S{1-S}+\frac H{1-H}+\frac{SH}{1-SH}
\right).
$$

These satisfy

$$
\sup_{m\ge1}\|V_m\|_{Z,S,H}\le V_*,
\qquad
\sum_{m\ge1}\|V_m\|_{Z,S,H}\le L_V.
$$

For $0\le\rho<1$, put

$$
a_\rho=\frac{2\rho}{1-\rho},
\qquad \eta=a_\rho V_*.
$$

If $\eta<1$, the counterterm product converges in the joint Wiener algebra even at $U=1$. Using $-\log(1-x)\le x/(1-\eta)$ for $0\le x\le\eta$, one obtains

$$
\boxed{\quad
\|\widehat{\mathcal W}(\xi;1,z;s,h,u)\|_{\rho,1,Z,S,H}
\le
\exp\left(
\frac{\rho Z}{1-Z}
+\frac{a_\rho L_V}{1-\eta}
\right).
\quad}
$$

In particular, the explicit sufficient grand-fugacity radius is

$$
\boxed{\qquad
0\le\rho<\frac1{1+2V_*}.
\qquad}
$$

It depends only on the fixed strict radii $S,H,Z$, not on the thermal gap. This is a joint absolute coefficient estimate in $\xi,u,z,s,h$, not merely a pointwise bound at positive real fugacities. At $z=s=h=0$, $V_*=0$ and the counterterm expression is exactly $1$ for every $\rho<1$.

The vacuum-normalized trace before the exchange, denoted by $\mathcal T$ in [ward-physical-trace.md](ward-physical-trace.md), is $\widehat{\mathcal W}/(\xi z;z)_\infty$. Its numerator factors cancel exactly, giving the simpler formula and bound

$$
\boxed{\quad
\mathcal T(\xi;1,u;s,h,z)
=\prod_{m\ge1}
\left(1-\frac{\xi(1-u^m)}{1-\xi u^m}V_m\right)^{-1},
\qquad
\|\mathcal T(\xi;1,u;s,h,z)\|_{\rho,1,Z,S,H}
\le\exp\left(\frac{a_\rho L_V}{1-\eta}\right).
\quad}
$$

Because the convergent expression can be evaluated at $u=1$, it also gives

$$
\widehat{\mathcal W}(\xi;1,z;s,h,1)
=(\xi z;z)_\infty.
$$

This endpoint equality concerns the combined normalized expression. Its two original thermal factors need not have separate finite limits.

## Wick reflection

There is an exact finite-mode algebraic reason to expand around covariance $-1$. Let the Fourier automorphism of the oscillator algebra be

$$
\mathscr J(p_m)=m\partial_{p_m},
\qquad
\mathscr J(\partial_{p_m})=-p_m/m.
$$

For a normally ordered exponential, commuting the transformed derivative and multiplication exponentials gives

$$
\tau_C(A)=\tau_{-1-C}(\mathscr J(A)).
$$

In particular $\tau_{-1}(A)$ is the vacuum expectation of $\mathscr J(A)$. For the physical covariance,

$$
-1-C_m=-\frac{1-u^m}{(1-s^m)(1-h^m)}.
$$

This identity is exact for finite oscillator polynomials and finite normally ordered products. Applying it to the complete infinite Ward series still requires a convergence or cancellation argument. It does not by itself construct the thermal counterterm or bound the transformed complete operator.

## Why an external-degree bound does not sum the trace

The boundary normal form from [ward-boundary-operator.md](ward-boundary-operator.md) gives the exact scalar contraction

$$
\tau_C(E_t(q,z))
=\sum_{n\ge0}\sum_{\mu\vdash n}
c_{\ell(\mu)}(t;z)
\sum_{\beta\vdash n}\pi_{\mu\beta}(z)
\prod_{m\in\beta}(q^m-1)C_m.
$$

The complete Hall–Littlewood projector is retained inside each $\mu,\beta$ term. Nevertheless, a bound $\sum_\mu|\pi_{\mu\beta}|\le C_0^n$ and a uniform bound on $|C_m|$ would give an exponential majorant in the unbounded external degree $n$. The grand-fugacity coefficient $c_{\ell(\mu)}$ suppresses the row count, not the size $n$; one-row partitions already have arbitrarily large $n$. Such a majorant need not be summable at any positive fixed $t$ radius.

The stationary product above succeeds because it sums the complete occupation trace before estimating it, and combines the thermal counterterm before approaching $U=1$. A proof away from $q=1$ needs an analogous complete resummation or a connected estimate preserving both cancellations. The covariance bound and the fixed-degree boundary norm alone do not provide that extension.
