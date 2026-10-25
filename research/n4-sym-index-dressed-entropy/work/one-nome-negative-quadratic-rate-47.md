# All-shape rate retaining negative quadratic directions

Date: 2026-10-25. Batch 47, baseline `6ef4c95`. The entry was reread in full. A shifted Fourier-Gaussian argument improves the complete-shape bound used in batch 46: negative quadratic directions can remain in the exponential rate. Only the rank-independent determinant prefactor uses the positive part of the quadratic operator.

This is an inequality for the actual finite-rank Haar integral, followed by the exact centered-shape comparison. It does not replace Haar measure by an unconstrained Gaussian distribution. The improvement can be used with a finite matrix inverse and a certified residual when extending a center interval.

## A finite-dimensional inequality

Let $X\in\mathbb C^d$ be a bounded random vector satisfying

$$
\mathbb E e^{2\operatorname{Re}(t^*X)}\le e^{\|t\|^2}
\qquad\text{for every }t\in\mathbb C^d.
\tag{1}
$$

Let $H$ be Hermitian with $H<I$, and let $H_+$ be its positive part. Then

$$
\boxed{
\mathbb E e^{X^*HX+2\operatorname{Re}(t^*X)}
\le\det(I-H_+)^{-1}
\exp\left[t^*(I-H)^{-1}t\right].
}
\tag{2}
$$

The inverse in the exponent contains the full $H$, including its negative spectrum. Equation (1) holds for any finite collection $X_k=p_k/\sqrt{k}$ of normalized CUE traces, by the Schur/Cauchy inequality. It is invariant under unitary changes of coordinates, so diagonalize $H$ before proving (2).

For a negative eigenvalue $-a$, $a>0$, write its coordinate as $Y=x+iy$ and the corresponding source as $t=t_R+it_I$. The exact Fourier-Gaussian identity is

$$
e^{-a|Y|^2}
=\frac1\pi\int_{\mathbb R^2}
e^{-u^2-v^2+2i\sqrt a(ux+vy)}\,du\,dv.
\tag{3}
$$

Shift its two integration contours to

$$
u\mapsto u+ib_R,\qquad v\mapsto v+ib_I,
\qquad
(b_R,b_I)=\frac{\sqrt a}{1+a}(t_R,t_I).
\tag{4}
$$

The shifted Fourier term remains purely imaginary in the real variables $u,v$. Its real linear source becomes $t-\sqrt a b=t/(1+a)$, and the modulus of the Gaussian contributes $e^{|b|^2}$. Therefore its total contribution to the source rate after applying (1) is

$$
|b|^2+|t-\sqrt a b|^2
=\frac{|t|^2}{1+a}.
\tag{5}
$$

The contour shift is legitimate at finite dimension: $X$ is bounded, the integrand is entire in each Gaussian coordinate, and the Gaussian decay makes the vertical sides vanish uniformly for shifts in a fixed compact interval. For fixed positive-mode Gaussian variables the same argument applies, after which their integrals are absolutely convergent.

For a positive eigenvalue $0<h<1$, use the usual real Hubbard--Stratonovich identity

$$
e^{h|Y|^2}=\frac1\pi\int_{\mathbb C}
e^{-|w|^2+2\sqrt h\operatorname{Re}(\overline wY)}\,d^2w.
$$

After all negative-coordinate shifts have been made, take the absolute value of the remaining Fourier factors and apply (1) to the full linear source. Positive and negative eigenspaces are orthogonal, so the source norm separates. Each positive coordinate then integrates exactly to

$$
\frac1\pi\int_{\mathbb C}
e^{-|w|^2+|t+\sqrt h w|^2}\,d^2w
=\frac1{1-h}\exp\frac{|t|^2}{1-h}.
\tag{6}
$$

A zero eigenvalue contributes $e^{|t|^2}$. Multiplying (5)--(6) proves (2). In particular, the negative directions have no determinant penalty in this upper bound. The generally smaller determinant $\det(I-H)^{-1}$ is not asserted as a prefactor.

## Complete trace-class interaction

For the actual centered moments, the complete operator $H=\mathsf H(c)$ and source $\tau(c)$ have exponentially decaying coefficients on every compact subset of the nested center domain. Assume a uniform bound

$$
H\le\beta I,\qquad \beta<1.
$$

Finite compressions satisfy (2). Their positive traces obey
$\operatorname{Tr}(P_JHP_J)_+\le\operatorname{Tr}H_+$, so their determinant factors are at most

$$
C_H:=\exp\frac{\operatorname{Tr}H_+}{1-\beta}<\infty.
\tag{7}
$$

The analytic coefficient decay makes the quadratic forms converge uniformly on the finite-rank unitary group. It also gives norm convergence of the compressed resolvents and convergence of the source vectors in $\ell^2$. Thus (2) passes to the full interaction in the sufficient form

$$
\boxed{
\mathbb E_{\mu_N}
e^{X^*HX+2N\operatorname{Re}(\tau^*X)}
\le C_H\exp\left[N^2\tau^*(I-H)^{-1}\tau\right].
}
\tag{8}
$$

Every physical mode is retained in (8). The trace-class condition is used for the prefactor, while the strict operator upper bound controls the inverse. A uniform scalar replacement $H\mapsto\beta I$ is unnecessary in the rate and would lose the negative-direction gain.

## Exact centered-shape comparison

Let $\sigma_N$ be the positive centered coarea measure of batch 44. Define

$$
D_H=\sum_{k,l\ge2}|H_{kl}|
\left(\sqrt{k/l}+\sqrt{l/k}\right),\qquad
D_\tau=\sum_{k\ge2}\sqrt{k}|\tau_k|.
\tag{9}
$$

These sums are finite and locally uniform in the nested domain. The centered-shape comparison in [the batch-46 shell proof](one-nome-all-shape-center-shell-46.md) applies to the real quadratic form with its full $H$: positivity of the operator is not required for this step, since the integrand $e^{X^*HX+2N\operatorname{Re}(\tau^*X)}$ is positive.

More explicitly, restrict the auxiliary physical center to
$|a|\le[4N^2(1+D_H+2D_\tau)]^{-1}$. The change in the complete exponent is at most one, and the remaining positive center weight is at least $e^{-2}$. The area of this disk, followed by (8), gives

$$
\boxed{
\int e^{X^*HX+2N\operatorname{Re}(\tau^*X)}\,d\sigma_N
\le\frac{16e^3}{\pi}N^4(1+D_H+2D_\tau)^2 C_H
\exp\left[N^2\tau^*(I-H)^{-1}\tau\right].
}
\tag{10}
$$

At the physical full center insertion, its scalar is $N^2\operatorname{Re}S(c)$, with the additional rank-independent factor $|1-c^2|^{-2}$. Therefore the actual complete-shape rate is bounded by

$$
\boxed{\mathfrak R(c)=\operatorname{Re}S(c)
+\tau(c)^*(I-\mathsf H(c))^{-1}\tau(c),}
\tag{11}
$$

with a locally uniform $O(N^4)$ prefactor. Both real and imaginary centered moments are included. This is stronger than the previous rate obtained from $H_+$ or from $\|\tau\|^2/(1-\beta)$.

## A finite residual certificate for the inverse

The infinite inverse in (11) can be bounded using any finite-support trial vector $v$. Put $A=I-H$ and $r=\tau-Av$. Completion of the square gives the exact identity

$$
\tau^*A^{-1}\tau
=2\operatorname{Re}(\tau^*v)-v^*Av+r^*A^{-1}r.
$$

Hence

$$
\boxed{
\tau^*(I-H)^{-1}\tau
\le2\operatorname{Re}(\tau^*v)-v^*(I-H)v
+\frac{\|\tau-(I-H)v\|^2}{1-\beta}.
}
\tag{12}
$$

The full Dirichlet-operator tails and complete linear tail from batch 46 control every quantity in (12). This permits an interval calculation to retain directional information without treating a finite principal inverse as the full inverse.

For comparison, a purely positive majorant remains available: if $H_0$ is a finite reference and $\|H-H_0\|\le\varepsilon$, then $B=(H_0)_++|H-H_0|$ is positive trace class, $H\le B$, and $B\le(H_0)_++\varepsilon I$. That conservative rate can be used independently when convenient. Equation (11) gives the additional negative-spectrum improvement when its strict upper bound is certified.

The inequalities here do not by themselves extend the admissible interval. They supply a proved finite-rank estimate for the complete shape measure that a new physical interval certificate can evaluate. No claim is made for a center region where $H\le\beta I< I$ has not been established.
