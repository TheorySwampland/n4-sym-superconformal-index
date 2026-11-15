# A positive fractional local-purity range

The massive one-dimensional Dirichlet thermal collar admits a nonzero fractional range estimate for its actual boundary covariance correction. The estimate includes both quadrature blocks and the complete Matsubara sum. It resolves the raw fractional-range question left open in [local-purity-boundary-range.md](local-purity-boundary-range.md). Combined with the [fractional-power trace theorem](fractional-power-trace.md), it proves a finite, cutoff-independent sandwiched Rényi comparison at some fixed order above one for the actual massive one-dimensional pair, with additive independent-species cost.

The construction approximates a boundary profile by finite Dirichlet eigenmode sums on a strictly interior interval. Each approximant has an exact finite-cost source in the thermofield purification. The approximation error decays exponentially in degree and the source cost grows exponentially. Interpolation gives the fractional range. This does not place the exact profile in a positive global Dirichlet heat range or in the half-power local-gap range; those stronger statements remain excluded by the existing obstruction.

The derivation below is new exploration and remains subject to independent mathematical review.

## Statement

Use the fixed geometry and states of [continuum-region-collar.md](continuum-region-collar.md):

\[
I=(-R,R)\Subset J=(-L,L),\qquad m,\beta>0,
\qquad h=\sqrt{-\partial_x^2+m^2}_D.
\]

Write the reference covariances and their restrictions as

\[
X=\frac1{2h}\coth\frac{\beta h}{2},\qquad
P=\frac h2\coth\frac{\beta h}{2},\qquad X_A,P_A.
\]

Let $d$ be the self-adjoint reference symplectic polarizer, $G=I-d^2=G_\phi\oplus G_\pi$, and let

\[
\mathcal R=V_\sigma^{-1/2}(V_\rho-V_\sigma)V_\sigma^{-1/2}
\]

be the signed relative covariance correction. Define

\[
\boxed{
\theta_*=
\frac{\log\csc\!\left(\frac{\pi R}{2L}\right)}
{\log\csc\!\left(\frac{\pi R}{2L}\right)+\frac{\beta\pi}{4L}}>0.
}
\tag{1}
\]

For every $0<\theta<\theta_*$ there is a self-adjoint trace-class operator $S_\theta$ such that

\[
\boxed{
\mathcal R=G^{\theta/2}S_\theta G^{\theta/2},
\qquad \|S_\theta\|_1<\infty.
}
\tag{2}
\]

The bound depends on $m,\beta,R,L,\theta$, but not on the number of measured inner modes or an exterior volume. It is additive for independent species. The corresponding factorization on every actual finite symplectic restriction has trace norm no larger than $\|S_\theta\|_1$.

The exponent in (1) is a sufficient, deliberately conservative one. No optimality is asserted. The inverse gap exponent on an individual profile is $\theta/2$, so (1) is consistent with the failure of the half-power profile range.

## A finite Dirichlet approximation

Choose auxiliary radii

\[
R<R_1<R_2<L,
\qquad r_j=\sin\frac{\pi R_j}{2L},\qquad 0<r_1<r_2<1.
\tag{3}
\]

For either $f_\kappa(x)=\cosh(\kappa x)$ or $f_\kappa(x)=\sinh(\kappa x)$, with any $\kappa\geq m$, put

\[
F_\kappa(u)=
\frac{f_\kappa\!\left(\frac{2L}{\pi}\arcsin u\right)}{\sqrt{1-u^2}},
\qquad |u|<1,
\tag{4}
\]

using the branches analytic at zero. The Taylor series of $\arcsin u$ has nonnegative coefficients. Consequently, on $|u|=r_2$,

\[
|\arcsin u|\leq\arcsin r_2,
\qquad
|F_\kappa(u)|\leq M_\kappa:=
\frac{e^{\kappa R_2}}{\sqrt{1-r_2^2}}.
\tag{5}
\]

Write $F_\kappa(u)=\sum_{j\geq0}c_j u^j$ and take its degree-$N$ Taylor polynomial $p_N$. Cauchy's estimate gives $|c_j|\leq M_\kappa r_2^{-j}$. Define on the whole Dirichlet interval

\[
f_{\kappa,N}(x)=
\cos\frac{\pi x}{2L}\;
 p_N\!\left(\sin\frac{\pi x}{2L}\right).
\tag{6}
\]

Every factor $\cos t\sin^j t$ is a linear combination of Dirichlet eigenfunctions on $t\in(-\pi/2,\pi/2)$ with frequencies at most $j+1$: odd cosine modes for even $j$, and even sine modes for odd $j$. Thus $f_{\kappa,N}$ belongs to the span of the first $N+1$ Dirichlet modes, and its largest one-particle energy is at most

\[
\Omega_N=\sqrt{m^2+\left(\frac{\pi(N+1)}{2L}\right)^2}
\leq m+\frac{\pi(N+1)}{2L}.
\tag{7}
\]

The Taylor tail and its first derivative yield

\[
\|f_\kappa-f_{\kappa,N}\|_{H^1(-R_1,R_1)}
\leq C_1e^{\kappa R_2}(N+1)e^{-aN},
\qquad a=\log(r_2/r_1)>0.
\tag{8}
\]

Here and below constants do not depend on $\kappa$ or $N$. For example, the derivative tail follows by summing $\sum_{j>N}j r_1^{j-1}r_2^{-j}$; differentiation of the trigonometric prefactor and coordinate adds only geometry-dependent constants. On the full outer interval, the same coefficient estimate gives

\[
\|f_{\kappa,N}\|_{L^2(J)}
\leq C_2e^{\kappa R_2}r_2^{-N}.
\tag{9}
\]

These bounds are compatible: approximation is needed only inside $R_1$, and the global approximants are allowed to grow exponentially in degree.

## Exact purification-source cost

Put $b_\beta=\beta/2$. The pure thermofield covariances are

\[
\mathbb X=\begin{pmatrix}X&Z\\Z&X\end{pmatrix},
\quad Z=\frac1{2h}\operatorname{csch}(b_\beta h),
\qquad
\mathbb P=\begin{pmatrix}P&W\\W&P\end{pmatrix},
\quad W=-\frac h2\operatorname{csch}(b_\beta h),
\tag{10}
\]

and $\mathbb P=\frac14\mathbb X^{-1}$. Retain $A=I$ in the first copy and let $\mathcal K$ be its full complement. The Schur identities used in [thermal-crossmap-range-obstruction.md](thermal-crossmap-range-obstruction.md) give

\[
G_\phi=\mathbb B_\phi\mathbb B_\phi^*,
\qquad
\mathbb B_\phi=X_A^{-1/2}\mathbb X_{A\mathcal K}
\mathbb X_{\mathcal K}^{-1/2},
\tag{11}
\]

and, with position and momentum interchanged,

\[
G_\pi=\mathbb B_\pi\mathbb B_\pi^*,
\qquad
\mathbb B_\pi=P_A^{-1/2}\mathbb P_{A\mathcal K}
\mathbb P_{\mathcal K}^{-1/2}.
\tag{12}
\]

All inverses have the closed-form meaning of the earlier note. Only finite Dirichlet mode sources are needed below, so their energy forms are finite.

For a finite eigenmode sum $F$, choose a top-only source $g_T=Z^{-1}F$ in the position purification. Its lower value is exactly $F$. The minimum-norm characterization of the range of $\mathbb B_\phi$ gives

\[
\left\|G_\phi^{-1/2}X_A^{-1/2}F|_I\right\|
\leq\|X^{1/2}Z^{-1}F\|.
\tag{13}
\]

The analogous momentum choice is $g_T=W^{-1}F$, giving

\[
\left\|G_\pi^{-1/2}P_A^{-1/2}F|_I\right\|
\leq\|P^{1/2}W^{-1}F\|.
\tag{14}
\]

The exact spectral multipliers satisfy

\[
(X^{1/2}Z^{-1})^*(X^{1/2}Z^{-1})
=h\sinh(\beta h),
\qquad
(P^{1/2}W^{-1})^*(P^{1/2}W^{-1})
=h^{-1}\sinh(\beta h).
\tag{15}
\]

Equations (7), (9), and (15) imply, for either normalized block vector

\[
v_{\kappa,N}^{\phi}=X_A^{-1/2}f_{\kappa,N}|_I,
\qquad
v_{\kappa,N}^{\pi}=P_A^{-1/2}f_{\kappa,N}|_I,
\]

that

\[
\boxed{
\|G_\chi^{-1/2}v_{\kappa,N}^{\chi}\|
\leq C_3e^{\kappa R_2}(N+1)^{1/2}e^{bN},
\qquad
b=\log(1/r_2)+\frac{\beta\pi}{4L},
\quad\chi\in\{\phi,\pi\}.
}
\tag{16}
\]

The square-root degree factor is only needed for position; it is retained as a common upper bound.

To translate (8) to the normalized target vectors, multiply the error by a fixed smooth cutoff that equals one on $I$ and is supported in $(-R_1,R_1)$. The compression inverse inequality and $X^{-1}=2h\tanh(\beta h/2)\leq2h$ give

\[
\|X_A^{-1/2}u|_I\|^2
\leq\langle\chi u,2h\chi u\rangle
\leq C\|u\|_{H^1(-R_1,R_1)}^2.
\tag{17}
\]

For momentum, $P_A\geq mI/2$ gives the corresponding bound directly from the $L^2$ error. Hence, for $v_\kappa^\phi=X_A^{-1/2}f_\kappa$ and $v_\kappa^\pi=P_A^{-1/2}f_\kappa$,

\[
\boxed{
\|v_\kappa^\chi-v_{\kappa,N}^\chi\|
\leq C_4e^{\kappa R_2}(N+1)e^{-aN}.
}
\tag{18}
\]

## Interpolation and the complete boundary sum

Apply the telescoping interpolation argument of [fractional-gap-trace-transfer.md](fractional-gap-trace-transfer.md). For successive differences, spectral Hölder gives

\[
\|G_\chi^{-\theta/2}(v_{N+1}-v_N)\|
\leq\|v_{N+1}-v_N\|^{1-\theta}
\|G_\chi^{-1/2}(v_{N+1}-v_N)\|^\theta.
\]

By (16) and (18), the resulting series is bounded by a constant times

\[
e^{\kappa R_2}\sum_{N\geq0}(N+2)^{1-\theta/2}
 e^{-[a(1-\theta)-b\theta]N}.
\tag{19}
\]

Therefore

\[
\boxed{
\|G_\chi^{-\theta/2}v_\kappa^\chi\|
\leq C_\theta e^{\kappa R_2},
\qquad
0<\theta<\frac{a}{a+b}
=\frac{\log(r_2/r_1)}{\log(1/r_1)+\beta\pi/(4L)}.
}
\tag{20}
\]

Taking $R_1$ close to $R$ and $R_2$ close to $L$ proves the claimed interval $0<\theta<\theta_*$, while keeping $R_2<L$ strictly for each fixed $\theta$.

The actual correction has the exact boundary-profile sum, with $\nu_n=2\pi n/\beta$ and $\kappa_n=\sqrt{m^2+\nu_n^2}$,

\[
\begin{aligned}
\mathcal R_\phi&=\frac1\beta\sum_{n\in\mathbb Z}\sum_{j=e,o}
c_{n,j}|v_{n,j}^\phi\rangle\langle v_{n,j}^\phi|,\\
\mathcal R_\pi&=-\frac1\beta\sum_{n\in\mathbb Z}\sum_{j=e,o}
\nu_n^2c_{n,j}|v_{n,j}^\pi\rangle\langle v_{n,j}^\pi|,
\end{aligned}
\tag{21}
\]

where

\[
c_{n,e}=\frac1{\kappa_n(e^{2\kappa_nL}+1)},
\qquad
c_{n,o}=\frac1{\kappa_n(e^{2\kappa_nL}-1)}.
\]

Replace every $v$ in (21) by $G_\chi^{-\theta/2}v$. The resulting positive and negative block sums define $S_\theta$ in trace norm. Indeed, with $d_L=1-e^{-2mL}>0$, (20) gives the explicit finite budget

\[
\boxed{
\|S_\theta\|_1
\leq\frac{2C_\theta^2}{\beta d_L}
\sum_{n\in\mathbb Z}
\frac{1+\nu_n^2}{\kappa_n}
 e^{-2\kappa_n(L-R_2)}<\infty.
}
\tag{22}
\]

Different constants for the two quadratures can be retained if desired. Their common maximum gives (22). This proves (2), with the full frequency dependence preserved rather than inferred from a finite Matsubara truncation.

## Uniformity under actual finite restriction

Let $E$ be the isometric embedding of an actual finite symplectic subspace into the reference covariance Hilbert space. Then

\[
d_F=E^*dE,\qquad \mathcal R_F=E^*\mathcal R E,
\qquad G_F=I-d_F^2\geq E^*GE.
\tag{23}
\]

For $0<\theta<1$, operator monotonicity and the compression inequality for the concave function $t^\theta$ give

\[
G_F^\theta\geq(E^*GE)^\theta\geq E^*G^\theta E.
\tag{24}
\]

Thus $C_F=G_F^{-\theta/2}E^*G^{\theta/2}$ is a contraction. Equation (2) restricts to

\[
\mathcal R_F=G_F^{\theta/2}S_{\theta,F}G_F^{\theta/2},
\qquad
S_{\theta,F}=C_FS_\theta C_F^*,
\qquad
\|S_{\theta,F}\|_1\leq\|S_\theta\|_1.
\tag{25}
\]

This proves uniformity for the actual finite CCR restrictions used in the continuum Rényi criterion. It does not assert a separate uniform theorem for an arbitrary spatial discretization. Such a lattice theorem is unnecessary for applying a continuum estimate through actual finite restrictions.

## A fixed-order spectral margin

The raw factorization also closes the domain part of the quantum determinant criterion at a sufficiently small order. Fix $\theta\in(0,\theta_*)$ and define

\[
k_\theta=
\inf_{y\geq0}
\frac{\sinh((1-\theta)y)\cosh^{2\theta-1}y}{\sinh(\theta y)}>0,
\tag{26}
\]

where the value at zero is $(1-\theta)/\theta$. Positivity follows from continuity, positivity at finite $y$, and the positive limit $2^{1-2\theta}$ as $y\to\infty$. For $0<\epsilon\leq\theta$, convexity of $\sinh$ gives $\sinh(\epsilon y)\leq(\epsilon/\theta)\sinh(\theta y)$. The exact identity

\[
f_\epsilon(\tanh y)-1
=\frac{\sinh((1-\epsilon)y)}{\cosh y\sinh(\epsilon y)}
\]

therefore proves the uniform scalar bound

\[
\boxed{
f_\epsilon(d)-I\geq
\frac{\theta k_\theta}{\epsilon}G^\theta.
}
\tag{27}
\]

On every actual finite restriction, (25) implies

\[
\mathcal R_F\leq\|S_\theta\|G_F^\theta
\leq\frac{\epsilon\|S_\theta\|}{\theta k_\theta}
 [f_\epsilon(d_F)-I].
\tag{28}
\]

Choose, for example,

\[
0<\epsilon<\min\left\{\theta,
\frac{\theta k_\theta}{2(1+\|S_\theta\|_1)}\right\}.
\tag{29}
\]

The sufficient domain theorem in [signed-gaussian-renyi.md](signed-gaussian-renyi.md), equations (18)–(20), now yields, for $q=1+\epsilon$,

\[
\boxed{
T_{q,F}\leq\frac{1+\epsilon^2}{2}I<I
\quad\text{uniformly over actual finite restrictions.}
}
\tag{30}
\]

Independent species do not shrink the order interval: the factorization is a direct sum, its operator norm is unchanged, and one can use the one-species norm in (28)–(29). Only its trace budget grows with the number of species.

## Full quantum comparison

For $q=1+\epsilon$ with $0<\epsilon<\theta<\theta_*$, the linear powered-covariance term in [fractional-gap-trace-transfer.md](fractional-gap-trace-transfer.md) has a proved, finite, mode-independent weighted trace bound, by inserting (2) and (22) into that note's equation (15). The [fractional-power trace theorem](fractional-power-trace.md) now controls the entire positive nonlinear remainder as well. Its external input is [Aleksandrov and Peller, arXiv:0908.3623v1, Theorem 11.7](https://arxiv.org/pdf/0908.3623v1), a Schatten Hölder bound for operator quasicommutators. The companion note states the hypotheses and provides the intervening integrated-resolvent and dyadic-shell derivation.

Choose one fixed order satisfying

\[
\boxed{
0<\epsilon<\min\left\{
\frac{\theta}{2-\theta},
\frac{\theta k_\theta}{2(1+\|S_\theta\|_1)}
\right\},\qquad q=1+\epsilon.
}
\tag{31}
\]

The first restriction implies $\epsilon<\theta$ and closes the nonlinear trace estimate. The second gives the spectral margin (30). Thus there is a finite one-species constant $L_q$, explicitly bounded by equation (4) of [fractional-power-trace.md](fractional-power-trace.md), such that every actual finite symplectic restriction obeys

\[
\operatorname{Tr}(T_{q,F})_+\leq L_q,
\qquad
\lambda_{\max}(T_{q,F})\leq\frac{1+\epsilon^2}{2}<1.
\tag{32}
\]

The existing covariance theorem supplies $B\geq bI>0$ and $K_0\geq\|\mathcal R\|_1$, with finite constants fixed by $m,\beta,R,L$. The two states are locally quasiequivalent and hence form an actual normal local comparison. Applying the normalized Gaussian determinant on each finite restriction, then the increasing-algebra sandwiched Rényi limit in [signed-gaussian-renyi.md](signed-gaussian-renyi.md), gives

\[
\boxed{
\widetilde D_q(\rho_I\Vert\sigma_I)
\leq\frac1\epsilon\left[
\frac{qK_0}{4\min\{1,b\}}+
\frac{L_q}{1-\epsilon^2}
\right]<\infty.
}
\tag{33}
\]

This is a comparison of the full field-and-momentum algebra on the fixed inner interval. The reference is the normalized thermal state on the larger finite Dirichlet interval, and the target is the infinite-line thermal state. No mode-count factor or spectator-volume partition function appears. An infinite target line can be replaced by a larger finite Dirichlet interval with the same upper budgets: its positive resolvent boundary correction is bounded by the infinite-line one, and the same profile construction and factorization apply.

For $M$ independent identical species, retain the one-species order from (31) and add the trace budgets. Both $K_0$ and $L_q$ scale linearly in $M$, so the right side of (33) is $M$ times the one-species bound. The order interval does not shrink. This avoids replacing the Schatten-$q$ budget by a superlinear power of the total species trace norm.

The sufficient order can be close to one. For the prior diagnostic geometry $R=1$, $L=1.25$, $\beta=4$, equation (1) gives $\theta_*=0.0195758349777642\ldots$, and (31) may be substantially smaller. The theorem therefore does not certify the numerically tested order $q=1.25$ or identify an optimal collar exponent.

## Scope and next step

Equations (1)–(33), together with the companion trace proof and previously established covariance bounds, close the massive one-dimensional free Gaussian collar comparison. The half-power range obstruction is unchanged and compatible with the much smaller positive fractional exponent used here. The result is new and remains subject to separate mathematical review.

The massless three-dimensional case and interacting SYM remain open. A concrete next free-field direction is a separable outer Dirichlet cube: its one-particle Hamiltonian has a positive Dirichlet gap even at zero mass, and tensor products of the trigonometric approximants preserve exponential approximation/source-cost control. The unresolved work there is the boundary-mode decomposition with its transverse multiplicities and the zero-Matsubara infrared bound; the one-dimensional mass-dependent estimate cannot simply be sent to zero. Even a completed free massless extension would not provide the full interacting SYM energy coefficient, local comparison, or branch-sensitive thermal-overlap bound required by problem 117.
