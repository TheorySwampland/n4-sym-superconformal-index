# Finite-rank collective Hessian at the triangular quantiles

Date: 2026-10-23. Every fixed finite set of reflected folded-density and lift modes has a genuine finite-rank quantile realization. With tilt $N^{-1/6}$ and the original regulator, the normalized physical pair action has a collective complex Hessian converging to the nondegenerate Fourier Hessian of the complete boundary action. The convergence includes the outermost particles and internal vector zeros.

The theorem is restricted to any fixed number of collective modes. It does not bound the full $(N-1)$-dimensional eigenvalue Hessian, locate an exact stationary point, or identify a contributing physical contour. No Gaussian prefactor is inserted into the index.

## Density family with fixed endpoint

Use the notation of [the complete complex action](finite-beta-complex-folded-action-27.md), and fix $M\ge1$ independently of rank. For complex amplitudes

$$
\theta=(A_1,D_1,\ldots,A_M,D_M),
$$

set

$$
\rho_\theta(x)=1+\sum_{m=1}^M A_m\cos(2\pi mx),
\qquad
\nu_\theta(x)=\sum_{m=1}^M D_m\sin(2\pi mx).
\tag{1}
$$

On the positive branch, the actual density is

$$
\mu_\theta(s)
=(1-s)\rho_\theta(s)+\nu_\theta(s),
\qquad 0\le s\le1,
\tag{2}
$$

and define $\mu_\theta(-s)=\mu_\theta(s)$ on the negative branch. Formula (2) is exactly the two-branch reconstruction $\mu_\theta(x-1)=x\rho_\theta(x)-\nu_\theta(x)$ because the cosine is even and the sine is odd under $x\mapsto1-x$.

For every $m\ge1$,

$$
\int_0^1(1-s)\cos(2\pi ms)\,ds
=\int_0^1\sin(2\pi ms)\,ds=0.
\tag{3}
$$

Thus each branch has mass $1/2$, the total mass is one, and the first moment vanishes exactly. The density is continuous at zero and vanishes linearly at both outer endpoints. Moreover $\sin(2\pi ms)/(1-s)$ extends analytically to $s=1$. Consequently, on each half interval,

$$
\mu_\theta(s)=T(s)[1+O_M(\|\theta\|)],
\qquad T(s)=1-|s|,
\tag{4}
$$

with uniform analytic bounds near the corresponding closed half interval. For real amplitudes in a sufficiently small fixed ball, this is a positive density with the same support and branch mass.

## Holomorphic quantile transport

Let $F_\theta(s)=\int_{-1}^s\mu_\theta(t)\,dt$, using the two analytic half-interval formulas, and let $F_0$ be the triangular cumulative distribution. There is a fixed complex neighborhood of $\theta=0$ and a family $S_\theta$ satisfying

$$
F_\theta(S_\theta(s))=F_0(s),\qquad
S_\theta(-1)=-1,\quad S_\theta(0)=0,\quad S_\theta(1)=1.
\tag{5}
$$

For each real $s$, it is holomorphic in $\theta$. The transport is odd, piecewise analytic in $s$, and obeys

$$
\|S_\theta-\operatorname{id}\|_{C^1}
\|S_\theta''\|_{L^\infty((-1,0)\cup(0,1))}
\le C_M\|\theta\|.
\tag{6}
$$

The second derivative in (6) is interpreted on the two half intervals; bounded one-sided derivatives suffice below.

Here is a direct endpoint justification. Near $s=-1$, the analytic extension in (4) gives
$F_\theta(s)=(s+1)^2G_\theta(s)/2$ with $G_\theta$ holomorphic and close to one. Taking the branch of $\sqrt{G_\theta}$ close to one converts (5) into an ordinary analytic inverse problem with a nonzero derivative. The same argument at $s=1$ uses $1-F_\theta$. On compact subsets away from the endpoints, the ordinary implicit-function theorem applies directly. These neighborhoods overlap by uniqueness and yield uniform bounds on the two compact half intervals. Their common value and first derivative at zero agree, while (3) fixes the value zero. Reflection gives oddness. This proves (5)–(6), without a rank-independent lower bound on the triangular density itself.

Let $s_i=Q_T((i-\tfrac12)/N)$ be the triangular midpoint quantiles. Define actual additive eigenvalue coordinates by

$$
r_i(\theta)=e^{i\eta}S_\theta(s_i),
\qquad z_i(\theta)=p^{r_i(\theta)}.
\tag{7}
$$

They depend holomorphically on $\theta$, and

$$
\sum_i r_i(\theta)=0,\qquad \prod_i z_i(\theta)=1
\tag{8}
$$

exactly for every rank, including odd rank.

## Uniform analytic quadrature

Fix a sufficiently small positive tilt $\eta$. There is $c_M>0$ such that for
$\|\theta\|_\infty<c_M\eta$ the following hold simultaneously.

* Distinct particles in (7) stay distinct.
* Their nonzero integer pair divisors remain separated by at least a fixed multiple of $\eta$ in additive coordinates.
* All pair arguments remain in the common physical chiral strip.
* The even logarithm continued from the positive tilt has a single holomorphic branch in $\theta$ after its fixed diagonal logarithm is removed.

To see the divisor separation, (6) gives

$$
S_\theta(s)-S_\theta(t)
=(s-t)[1+O_M(\|\theta\|)].
\tag{9}
$$

The positive-tilt imaginary separation of a difference near a nonzero integer is comparable to $\eta$; the perturbation in (9) is at most $C_M\|\theta\|$. Choosing $c_M$ small retains that separation. Near the diagonal, the quotient in (9) lies in a fixed disk about one and has a holomorphic logarithm.

Let $K_{\delta,\eta}(s)$ be the full even logarithm of $W_\delta(p^{e^{i\eta}s})$ on this branch, and set

$$
\begin{aligned}
\mathcal A_{N,\eta}(\theta)
&=\frac1{N^2}\sum_{i<j}
K_{\delta_N,\eta}\bigl(S_\theta(s_i)-S_\theta(s_j)\bigr),\\
\mathcal B_{\delta,\eta}(\theta)
&=\frac12\iint_{[-1,1]^2}
K_{\delta,\eta}(s-t)\mu_\theta(s)\mu_\theta(t)\,ds\,dt.
\end{aligned}
\tag{10}
$$

For real $\theta$, changing variables by $S_\theta$ identifies the second expression with the corresponding transported continuum action. Both expressions are holomorphic in the complex amplitude ball, so this identity extends to that ball. One can first remove the fixed logarithm of the diagonal difference; the remaining integrals are locally uniformly convergent there.

The quantile argument in [the finite-rank construction](finite-beta-triangular-quantile-configuration.md#discrete-action-convergence) extends uniformly to this complex ball and gives

$$
\boxed{
\sup_{\|\theta\|_\infty<c_M\eta}
|\mathcal A_{N,\eta}(\theta)
-\mathcal B_{\delta_N,\eta}(\theta)|
\le C_M\left[
N^{-1/2}+\frac{\log(N+1)}N+\frac1{N\eta}
\right].
}
\tag{11}
$$

For clarity, this extension does not use positivity of the complex density. In the original real triangular variables $s,t$, subtract $2\log|s-t|$ from the transported kernel, with its fixed coherent branch constant. The difference between the transported diagonal logarithm and this logarithm is the logarithm of the quotient in (9); its first derivatives are bounded by (6). The remaining nonzero integer factors have first derivatives $O_M(\eta^{-1})$ throughout the amplitude ball. The holomorphic source has uniform bounded derivatives. Therefore the resulting two-variable remainder has Lipschitz bound $C_M/\eta$ on the original real square. Coupling the triangular midpoint quantiles to their probability cells gives error $C_M/(N\eta)$. The diagonal logarithm remains exactly the one already bounded by
$O(N^{-1/2}+N^{-1}\log(N+1))$ in the cited proof. Its removed-diagonal remainder is uniformly bounded. These facts prove (11) with the stated uniformity.

## Transfer of the collective Hessian

The continuum functional $\mathcal B_{\delta,\eta}(\theta)$ is exactly quadratic in $\theta$, because the density (2) is affine in those amplitudes. Each coefficient converges to the corresponding positive-boundary coefficient with error
$O_M(\eta\log(1/\eta))$, uniformly in the physical regulator interval.

Indeed, its coefficients are integrals of the same logarithmic kernel against fixed bounded density products. Separate the finitely many integer logarithms from the uniformly holomorphic source. The integrated difference between a tilted logarithm and its specified boundary value is $O(\eta\log(1/\eta))$; the diagonal tilt contributes only a bounded constant times $\eta$. This gives the stated bound for every coefficient, including the linear coefficient.

At the boundary, [the complex folded action](finite-beta-complex-folded-action-27.md#nondegenerate-complex-fourier-block) gives

$$
\mathcal B_{\delta,+}(\theta)
=S_\delta+\sum_{m=1}^M
\left(\frac{E_m(\delta)}4 A_m^2
+\frac{i\ell_m(\delta)}2 A_mD_m\right).
\tag{12}
$$

Its linear coefficient vanishes, and its $2\times2$ blocks are

$$
\mathsf H_m^{\rm ref}(\delta)
=\frac12
\begin{pmatrix}
E_m(\delta)&i\ell_m(\delta)\\
i\ell_m(\delta)&0
\end{pmatrix},
\qquad
\det\mathsf H_m^{\rm ref}=\frac{\ell_m(\delta)^2}{4}.
\tag{13}
$$

Cauchy differentiation of (11), on the smaller amplitude ball of radius $c_M\eta/2$, now yields at zero

$$
\begin{aligned}
\|\nabla_\theta\mathcal A_{N,\eta}(0)\|
&\le C_M\left[
\eta\log(1/\eta)+\eta^{-1}
\left(N^{-1/2}+\frac{\log(N+1)}N+\frac1{N\eta}\right)
\right],\\
\left\|\nabla_\theta^2\mathcal A_{N,\eta}(0)
-\bigoplus_{m=1}^M\mathsf H_m^{\rm ref}(\delta_N)\right\|
&\le C_M\left[
\eta\log(1/\eta)+\eta^{-2}
\left(N^{-1/2}+\frac{\log(N+1)}N+\frac1{N\eta}\right)
\right].
\end{aligned}
\tag{14}
$$

Take

$$
\eta_N=N^{-1/6}.
\tag{15}
$$

Normal convergence of the physical modular coefficients also gives an
$O_M(N^{-2})$ difference between the boundary Hessians at $\delta_N$ and zero. Therefore

$$
\boxed{
\begin{aligned}
\nabla_\theta\mathcal A_{N,\eta_N}(0)
&=O_M(N^{-1/6}\log N),\\
\nabla_\theta^2\mathcal A_{N,\eta_N}(0)
&=\bigoplus_{m=1}^M\mathsf H_m^{\rm ref}(0)
+O_M(N^{-1/6}\log N).
\end{aligned}
}
\tag{16}
$$

Every block in (13) is nondegenerate. Hence the actual collective Hessian in (16) is invertible for all sufficiently large integer ranks, with an inverse norm bounded by a constant depending only on the fixed mode cutoff. This is a statement about derivatives of the full physical pair action along the explicit finite-rank holomorphic map (7), rather than about a separate model source.

## Limit of the result

The original Cartan and Weyl factors have no dependence on the eigenvalue amplitudes in (7), so they do not change the derivative theorem. A measure Jacobian associated with using these collective amplitudes as part of a larger eigenvalue coordinate system has not been estimated.

The constants in this argument depend on fixed $M$; it does not prove a bound when the number of modes grows proportionally to rank. The collective Hessian is also the Hessian of a nonlinear pullback at an approximate, rather than exact, stationary point. It must not be identified with a principal minor of the full eigenvalue Hessian without including the pullback's force term.

Finally, the first estimate in (16) does not by itself give a Newton solution within the available analytic ball. That ball has radius proportional to $\eta_N$, while the available force estimate has an additional logarithm. The nonconstant collective modes therefore have a controlled finite-rank realization, but a full stationary construction, endpoint motion, contour incidence, and cancellation with the complementary current remain necessary.
