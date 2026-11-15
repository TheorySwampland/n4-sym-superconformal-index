# Local modular score of the SYM vacuum residual

The protected vacuum-vector estimate from [thermal-scale-marginal-dressing.md](thermal-scale-marginal-dressing.md) can be upgraded to the full local BKM tangent norm. The upgrade uses the variational definition of the tangent metric, not an upper bound on a finite-state sandwiched Rényi divergence. It therefore does not discard the relative-modular supremum identified in [local-modular-renyi.md](local-modular-renyi.md).

There are two actual interacting SYM results. The heat-damped vacuum residual has an all-coupling local BKM score bound of order $c_N$. The spatially separated connection response also has a finite BKM score with exponential distance decay; for this second result, the exact geometric modular generator differentiates the protected spacetime source. The near-boundary source and the thermal escort-weighted response remain open.

The derivation below is new and remains subject to separate review.

## Variational local tangent norm

Let $\mathcal M=\mathcal A(B_R)$, let $\Omega$ be its cyclic separating vacuum vector, and write $\sigma(A)=\langle\Omega,A\Omega\rangle$. Let $\Delta$ be its full vacuum modular operator. For a Hermitian normal tangent functional $\delta$ with $\delta(1)=0$, define the BKM quadratic norm by

\[
\mathcal I_\sigma(\delta)
=\sup_{A=A^*}
\left\{2\delta(A)-\mathcal C_\sigma(A,A)\right\},
\tag{1}
\]

where $A$ can be taken centered and modular-analytic, and

\[
\mathcal C_\sigma(A,A)
=\int_0^1\langle A\Omega,\Delta^tA\Omega\rangle\,dt
=\langle A\Omega,\ell(\Delta)A\Omega\rangle,
\qquad \ell(x)=\frac{x-1}{\log x}.
\tag{2}
\]

Constants in $A$ drop out. The form is closed by completion. In finite matrices (1) is exactly $\operatorname{Tr}\delta\sigma\,\Omega_\sigma^{-1}(\delta\sigma)$, with the Kubo–Mori map used in the earlier transport note. Equation (2) follows directly in a Schmidt basis: $A\Omega$ has entries $A_{ij}\sqrt{\sigma_j}$ and the integral produces the logarithmic mean of $\sigma_i,\sigma_j$. The modular spectral expression defines the same covariance form on the local algebra without a density matrix.

Suppose

\[
\delta_r(A)=2\operatorname{Re}\langle r,A\Omega\rangle,
\qquad \operatorname{Re}\langle r,\Omega\rangle=0.
\tag{3}
\]

Allowing all vectors in the quadratic variational problem, rather than only $A\Omega$, proves

\[
\boxed{
\mathcal I_\sigma(\delta_r)
\leq4\langle r,f(\Delta)r\rangle,
\qquad f(x)=\ell(x)^{-1}=\frac{\log x}{x-1}.
}
\tag{4}
\]

Explicitly, the expression in (1) is at most
$4\operatorname{Re}\langle f(\Delta)^{1/2}r,\ell(\Delta)^{1/2}A\Omega\rangle-\|\ell(\Delta)^{1/2}A\Omega\|^2$, whose supremum is the right side of (4). A finite bound constructs the tangent as a continuous functional on the entire local BKM completion. It is not just a test on one local observable.

This argument works directly with the full local modular operator. It does not identify the modular operator of an arbitrary finite subalgebra with a compression of $\Delta$. Restriction of a BKM tangent cannot increase its metric, by monotonicity; equivalently the local covariance and its variational norm have their usual quantum-channel contraction. The finite-subalgebra bound thus follows from the full-algebra statement, not from a false modular compression formula.

## A protected heat-vector estimate

Use the actual real logarithmic-coupling marginal primary $M_s$, $s=\log\lambda$, with

\[
\langle M_s(x)M_s(0)\rangle_0=\frac{C_M}{|x|^8},
\qquad C_M=\frac{12c_N}{\pi^4}.
\tag{5}
\]

The representative/contact convention and exact normalization are fixed in [small-ball-marginal-response.md](small-ball-marginal-response.md). For real $w\in C_c^\infty(\mathbb R^3)$, let $V(w)=\int w(x)M_s(0,x)d^3x$ and take the residual vector

\[
r_\beta(w)=-\frac\beta2\operatorname{csch}(\beta H/2)QV(w)\Omega,
\qquad Q=1-|\Omega\rangle\langle\Omega|.
\tag{6}
\]

For $0\leq b<\beta/2$, the positive heat expansion gives

\[
\begin{aligned}
\|e^{bH}r_\beta(w)\|^2
&=\beta^2\sum_{n\geq1}n\,
\langle V(w;n\beta-2b)V(w;0)\rangle_0\\
&\leq\frac{\pi^2C_M}{8\beta^3}\|w\|_2^2
\sum_{n\geq1}\frac{n}{(n-2b/\beta)^5}.
\end{aligned}
\tag{7}
\]

The first line and the separated protected correlator also establish the spectral domain in (6). There is no inverse finite-volume gap estimate. Choose $b=\beta/4$ and define

\[
S_5=\sum_{n\geq1}\frac{n}{(n-1/2)^5}
=15\zeta(4)+\frac{31}{2}\zeta(5).
\tag{8}
\]

Then

\[
\boxed{
\|e^{\beta H/4}r_\beta(w)\|^2
\leq\frac{3c_NS_5}{2\pi^2\beta^3}\|w\|_2^2.
}
\tag{9}
\]

This is an exact protected-vacuum estimate at every coupling, including the prescribed increasing-coupling sequence.

## Full local BKM bound for the damped residual

For any $0<a<1/2$,

\[
f(x)\leq C_a x^{-2a},\qquad
C_a=\sup_{x>0}x^{2a}\frac{\log x}{x-1}<\infty.
\tag{10}
\]

One explicit estimate is

\[
C_a\leq1+\frac1{e\min\{2a,1-2a\}}.
\tag{11}
\]

To obtain it, set $x=e^{\pm y}$ and use $y/(1-e^{-y})\leq1+y$. The two tails are controlled by $e^{-2ay}$ and $e^{-(1-2a)y}$.

The conformal-ball positive-energy contraction established in [local-modular-renyi.md](local-modular-renyi.md) gives

\[
\|\Delta^{-a}e^{-bH}\|\leq1
\quad\text{when}\quad b\geq R\tan(\pi a),\quad0<a<1/2.
\tag{12}
\]

Take

\[
a=\min\left\{\frac14,
\frac1\pi\arctan\frac{\beta}{4R}\right\}>0,
\qquad b=\beta/4.
\tag{13}
\]

Combining (4), (9)–(13) proves

\[
\boxed{
\mathcal I_\sigma(\delta_{r_\beta(w)})
\leq\frac{6C_aS_5}{\pi^2}\,
\frac{c_N}{\beta^3}\|w\|_2^2.
}
\tag{14}
\]

At fixed $R/\beta$ the coefficient is rank and coupling independent. The displayed bound has $C_a=O(1+R/\beta)$ for large balls. The estimate concerns the entire local vacuum residual tangent in (24) of the thermal-scale dressing note, for the stated compact source. Its local logarithmic score is therefore a well-defined vector of the BKM completion with polynomial norm.

Equation (14) does not upper-bound the relative entropy of a finite displaced state. In particular, it does not replace the supremum over relative modular operators in a finite-state Rényi formula. It controls the differential score at the reference vacuum state, where the single modular operator in (2) is the correct covariance kernel.

## A modular-generator bound for smooth connection sources

The separated connection uses a smooth but generally nonanalytic real-time kernel. A positive global heat moment is not needed to bound its BKM score. The elementary inequality

\[
f(x)\leq1+|\log x|
\tag{15}
\]

and $K_B=-\log\Delta$ give, for $r\in\operatorname{Dom}K_B$,

\[
\boxed{
\mathcal I_\sigma(\delta_r)
\leq4\left(\|r\|^2+\|r\|\,\|K_Br\|\right).
}
\tag{16}
\]

This follows from spectral Cauchy–Schwarz, $\langle r,|K_B|r\rangle\leq\|r\|\|K_Br\|$. It is stronger than an ordinary vector-norm estimate but much weaker than a modular exponential moment.

For a conformal primary of dimension four in four spacetime dimensions, the full geometric ball generator acts on the smeared marginal density by a particularly simple source derivative. Put

\[
\zeta_B=\frac\pi R
\left[(R^2-t^2-|x|^2)\partial_t-2t\,x\cdot\nabla_x\right].
\tag{17}
\]

The primary scaling term is $(\Delta/4)\operatorname{div}\zeta_B$. Since $\Delta=4$, integrating by parts cancels the volume divergence, leaving

\[
i[K_B,M(F)]=-M(\zeta_B\cdot\partial F),
\qquad K_B\Omega=0,
\tag{18}
\]

up to the harmless overall sign chosen for modular flow. Thus the norm of $K_BM(F)\Omega$ equals the norm of the differentiated protected source. This is the full modular generator, not a one-sided energy integral. Smooth sources and their differentiated sources have the explicit finite norms below; the identity extends from the common Wightman domain by closure.

For real $F(t,x)=f(t)w(x)$, the protected spectral estimate from [separated-marginal-connection.md](separated-marginal-connection.md) reads

\[
\|M(f,w)\Omega\|
\leq\sqrt{\frac{c_N}{16\pi}}\,\|w\|_2\|f''\|_2.
\tag{19}
\]

Define

\[
B_0=\|w\|_2\|f''\|_2,
\]

\[
\begin{aligned}
B_1=\frac\pi R\bigl[&
\|w\|_2\|[(R^2-t^2)f']''\|_2
+\||x|^2w\|_2\|f'''\|_2\\
&+2\|x\cdot\nabla w\|_2\|[tf]''\|_2\bigr].
\end{aligned}
\tag{20}
\]

Equations (17)–(20) imply

\[
\|M(f,w)\Omega\|\leq\sqrt{\frac{c_N}{16\pi}}B_0,
\qquad
\|K_BM(f,w)\Omega\|\leq\sqrt{\frac{c_N}{16\pi}}B_1.
\]

For the commutator tangent $\delta_F(A)=i\langle\Omega,[M(f,w),A]\Omega\rangle$, take $r=-iM(f,w)\Omega$. Then (16) proves the explicit all-coupling bound

\[
\boxed{
\mathcal I_\sigma(\delta_F)
\leq\frac{c_N}{4\pi}(B_0^2+B_0B_1).
}
\tag{21}
\]

It is finite for every compact smooth spatial source and the separated smooth thermal-time kernel used below.

## Separated exterior response

Suppose $\operatorname{dist}(\operatorname{supp}w,B_R)\geq d>0$. Use the same even smooth cutoff as [separated-marginal-connection.md](separated-marginal-connection.md):

\[
f_{\beta,d}(t)=k_\beta(t)\chi(t/d),
\qquad
k_\beta(t)=-\frac{\operatorname{sgn}t}{e^{2\pi|t|/\beta}+1},
\tag{22}
\]

with $\chi=0$ for $|t|\leq d/2$ and $\chi=1$ for $|t|\geq d$. Microcausality identifies its local commutator functional with that of the original regulated connection. The jump of $k_\beta$ is absent from (22).

Every time derivative and polynomial time moment entering (20) has an exponential tail. For $d\geq\beta$, derivatives of the fixed cutoff and the logistic kernel give

\[
\|t^k f_{\beta,d}^{(j)}\|_2
\leq C_{j,k,\chi}\beta^{1/2-j}(d+\beta)^k
 e^{-\pi d/\beta},
\tag{23}
\]

for the finitely many $j,k$ needed in (20). The product-rule terms have the same bound because $d^{-1}\leq\beta^{-1}$, and the support begins at $d/2$. Polynomial moments of the remaining exponential tail are bounded by $(d+\beta)^k$ times a fixed constant.

For a smooth annular partition of the exterior source, let the $j$th annulus have separation $d_j=d+j\beta$ and radius scale $s_j=R+d+(j+2)\beta$. One may choose the partition with

\[
\|w_j\|_2\leq C\sqrt\beta\,s_j,
\quad
\||x|^2w_j\|_2\leq Cs_j^2\|w_j\|_2,
\quad
\|x\cdot\nabla w_j\|_2\leq C(s_j/\beta)\|w_j\|_2.
\tag{24}
\]

Equations (20), (23), and (24) yield

\[
B_{0,j}\leq C\frac{s_j}{\beta}e^{-\pi d_j/\beta},
\qquad
B_{1,j}\leq C\frac{s_j^3}{R\beta^2}e^{-\pi d_j/\beta}.
\tag{25}
\]

The square root of the quadratic norm (1) satisfies the triangle inequality. Summing the annular tangents in that norm, with the convergent exponential-polynomial series in (25), gives

\[
\boxed{
\mathcal I_\sigma(\delta_{\mathrm{ext}})^{1/2}
\leq C_\chi\sqrt{c_N}
\left(1+\sqrt{\frac\beta R}\right)
\left(1+\frac{R+d}{\beta}\right)^2
 e^{-\pi d/\beta},\qquad d\geq\beta.
}
\tag{26}
\]

The limit agrees with the ordinary local vacuum functional previously constructed by the same annular partition: BKM covariance of a bounded test observable is at most its variance, so convergence in this tangent norm implies convergence on bounded tests. The result has no spectator-volume factor and upgrades that separated contribution from an ordinary predual estimate to a complete local BKM score bound.

## Remaining paired response

Equations (14) and (26) close two vacuum score estimates in the actual interacting theory. They do not control the part of the causal boundary source with $d\downarrow0$: the cutoff derivatives in (22) then diverge, and neither estimate proves the required paired thermal-vacuum cancellation there.

They also do not bound the other factors in the escort response of [marginal-renyi-transport.md](marginal-renyi-transport.md). A finite $I_\sigma$ multiplies a relative modular $\chi^2$-type separation if the paired derivative is split by Cauchy–Schwarz. That separation, the thermal midpoint conditional score, and the escort state at order above one remain unbounded. The residual vector $r_\beta$ additionally admits higher modular powers. The [above-one tangent theorem](vacuum-renyi-tangent.md) uses them to prove an $O(c_N)$ sandwiched Rényi Hessian bound uniformly on a fixed interval $1\leq q\leq q_0>1$ and every finite-dimensional ball restriction. That infinitesimal estimate must not be promoted to a finite-displacement Rényi theorem.

The new result is therefore a regulator-independent polynomial bound on the full local vacuum BKM scores of the damped marginal residual and separated connection source. It supplies a previously missing interacting leg while preserving the near-boundary and relative-state obstacles to the original polynomial thermal-bounce proposition.
