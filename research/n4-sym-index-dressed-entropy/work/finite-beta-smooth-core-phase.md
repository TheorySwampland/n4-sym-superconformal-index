# Signed phase of a smooth full-source core

Date: 2026-10-20. A positive, regular complex critical measure converts the complete phase of a smooth pair-interaction core into a bounded quadratic fluctuation. Under the corresponding real log-gas fluctuation theorem, its signed-to-absolute partition ratio has a nonzero limit. The imaginary interaction need not be small. The balanced regulator changes this ratio by a deterministic phase and does not require a new critical-curve solve at every rank.

This is a conditional theorem with explicit equilibrium and regularity hypotheses, not a proof of the physical pressure. In particular, the collinear triangular black-hole candidate has internal vector zeros and does not satisfy the smooth-pair hypothesis. The new deductions below await independent review.

## Core and hypothesis

Let \(I\) be a compact real interval and let \(Z:I\to\mathbb C^\times\) be an analytic injective arc with \(Z'\ne0\). After removing a configuration-independent nonzero scalar, write the pulled-back core as

$$
\mathcal Z_N
=\frac1{N!}\int_{I^N}
\Delta(\mathbf x)^2
\exp\left[
N\sum_{j=1}^N V(x_j)
+\sum_{i<j}L(x_i,x_j)
+\sum_{j=1}^N j(x_j)
\right]d\mathbf x.
\tag{1}
$$

Here \(L(x,y)=L(y,x)\), and \(V,L,j\) are complex analytic on fixed complex neighborhoods of their real domains. The symbol \(j(x)\) denotes the one-body logarithmic Jacobian, not a rank index. A smooth choice of logarithm is part of the hypothesis.

For the full conditional integral, the scalar pair and the complete regular source in [finite-beta-coupled-regular-source.md](finite-beta-coupled-regular-source.md) give

$$
\mathcal W_\delta(u)
=\frac{(1-u)(1-u^{-1})}
{(1-t u)(1-t/u)}
K_\delta^{>1}(u)K_\delta^{>1}(u^{-1}),
\qquad
K_\delta^{>1}(u)=e^{-g_1u}K_\delta(u).
\tag{2}
$$

Up to the same configuration-independent scalar, the functions in (1) are

$$
V_\delta(x)=c_\delta\bigl(Z(x)+Z(x)^{-1}\bigr),
\qquad
L_\delta(x,y)
=\log\frac{\mathcal W_\delta(Z(x)/Z(y))}{(x-y)^2},
\qquad
j(x)=\log\frac{Z'(x)}{2\pi iZ(x)}.
\tag{3}
$$

The removable diagonal in \(L_\delta\) is filled by analytic continuation. Formula (3) requires the quotient to be nonzero and finite on a fixed complex neighborhood of \(I^2\). Pole avoidance alone is insufficient. All regular Fourier modes, their meromorphic continuation, and their diagonal constants are retained in this representation; constants independent of \(\mathbf x\) can be restored afterward.

Let \(\mathcal Q_N\) be the integral obtained from (1) by replacing its exponential by its absolute value, and let \(\mathbb P_N\) be the resulting probability law. Write

$$
v=\operatorname{Im}V,\qquad
\ell=\operatorname{Im}L,\qquad
b(x)=\operatorname{Im}j(x)-\frac12\ell(x,x).
\tag{4}
$$

Assume that a probability measure \(\mu\), supported on one interval inside \(I\), obeys

$$
v(x)+\int_I\ell(x,y)\,d\mu(y)=a,
\qquad x\in I,
\tag{5}
$$

for a real constant \(a\). This is precisely the imaginary part of the complex Euler equation after the real logarithmic singularity has been extracted. If it first holds on a nondegenerate support interval, real analyticity extends it throughout the connected interval \(I\).

The second hypothesis concerns the real probability law. Its centered counting measure

$$
M_N=\sum_{j=1}^N\delta_{x_j}-N\mu
\tag{6}
$$

must converge in a real Hilbert space of distributions to a Gaussian field \(G=m+X\), where \(X\) is centered and has trace-class covariance \(C\). The test function \(b\) must define a continuous linear functional on that space, and the smooth kernel \(\ell\) must define a bounded self-adjoint quadratic form \(A\). Thus

$$
M_N(b)=\langle b,M_N\rangle,
\qquad
(M_N\otimes M_N)(\ell)=\langle M_N,A M_N\rangle
\tag{7}
$$

are continuous functions of the Hilbert-space variable. One may equivalently assume finite-dimensional Gaussian convergence together with a uniform second-moment tail bound that makes both expressions in (7) limits of finite smooth expansions.

The distribution space is an analytical device, not an assumption that a Gaussian field is a finite signed measure. For example, a sufficiently negative Sobolev space on a larger interval can be used once the requisite smooth-test moment bounds are available.

## Exact cancellation of the linear phase

Expanding the sum over unordered pairs gives

$$
\begin{aligned}
\arg(\text{integrand})
&=
N\sum_i v(x_i)
+\frac12\sum_{i,j}\ell(x_i,x_j)
+\sum_i b(x_i)\\
&=\Theta_N
+N M_N\left(v+\int\ell(\,\cdot\,,y)\,d\mu(y)\right)
+\frac12(M_N\otimes M_N)(\ell)+M_N(b),
\end{aligned}
\tag{8}
$$

where

$$
\Theta_N
=N^2\left[
\mu(v)+\frac12(\mu\otimes\mu)(\ell)
\right]+N\mu(b).
\tag{9}
$$

Because \(M_N(1)=0\), equation (5) kills the entire order-\(N\) fluctuating term. Consequently

$$
\boxed{
e^{-i\Theta_N}\frac{\mathcal Z_N}{\mathcal Q_N}
=\mathbb E_N\exp\left[
\frac i2(M_N\otimes M_N)(\ell)+iM_N(b)
\right].}
\tag{10}
$$

This identity is exact at each rank. It applies to a general analytic pair interaction and includes the nontrivial diagonal subtraction in (4). Replacing the full critical measure by a scalar critical measure generally invalidates (5), leaving the order-\(N\) linear fluctuation in (8).

By the assumed Gaussian convergence and the boundedness of the complex exponential, the right side of (10) converges to

$$
\mathfrak G
=\mathbb E\exp\left[
\frac i2\langle G,AG\rangle+i\langle b,G\rangle
\right].
\tag{11}
$$

No exponential-moment bound for the phase is required for this passage: the integrand in (11) has modulus one.

## Nonzero Gaussian determinant

Put

$$
B=C^{1/2}AC^{1/2},
\qquad
d=C^{1/2}(Am+b).
\tag{12}
$$

The operator \(B\) is self-adjoint and trace class. Finite-dimensional Gaussian integration followed by trace-class approximation gives

$$
\mathfrak G
=
e^{\frac i2\langle m,Am\rangle+i\langle b,m\rangle}
\det(1-iB)^{-1/2}
\exp\left[
-\frac12\langle d,(1-iB)^{-1}d\rangle
\right].
\tag{13}
$$

The square root is continued from \(B=0\) along the real segment \(sB\), \(0\le s\le1\). If \(\lambda_k\) are the real eigenvalues of \(B\), then

$$
|\mathfrak G|
=
\prod_k(1+\lambda_k^2)^{-1/4}
\exp\left[
-\frac12\langle d,(1+B^2)^{-1}d\rangle
\right]
>0.
\tag{14}
$$

In particular,

$$
|\mathfrak G|
\ge
\exp\left[
-\frac14\|B\|_{\mathrm{HS}}^2-\frac12\|d\|^2
\right].
\tag{15}
$$

There is no restriction \(\|B\|<1\). Large imaginary curvature can decrease the finite constant but cannot create a zero in this Gaussian limit. Equations (10)--(15) prove

$$
\frac{|\mathcal Z_N|}{\mathcal Q_N}\longrightarrow|\mathfrak G|>0,
\qquad
\lim_{N\to\infty}\frac1{N^2}
\bigl(\log|\mathcal Z_N|-\log\mathcal Q_N\bigr)=0.
\tag{16}
$$

The same argument is uniform on a compact parameter set if the fluctuation convergence and the bounds in (12) are uniform there.

## Real many-body hypothesis

There is a precise real-probability framework for supplying the fluctuation assumption. The modulus of (1) is a Dyson-index-two ensemble with analytic two-body potential

$$
T_N(x,y)
=\operatorname{Re}L(x,y)
+\operatorname{Re}V(x)+\operatorname{Re}V(y)
+\frac1N\bigl(b_R(x)+b_R(y)\bigr),
\quad
b_R(x)=\operatorname{Re}j(x)-\frac12\operatorname{Re}L(x,x).
\tag{17}
$$

Indeed, \(\frac12\sum_{i,j}T_N(x_i,x_j)\) is the real part of the exponent in (1). This identifies the model exactly, including the order-\(N\) Jacobian correction.

Borot--Guionnet--Kozlowski prove analytic many-body log-gas expansions and a one-cut Gaussian fluctuation result under equilibrium uniqueness, regular support, and local strict convexity. Their resolvent estimates are the relevant source of the uniform smooth-test bounds needed above. Their result concerns a real probability measure; the extension to the signed integral is the separate elementary argument (8)--(16). See [*Large-N asymptotic expansion for mean field models with Coulomb gas interaction*, Sections 3, 5--8](https://arxiv.org/abs/1312.6664).

The required leading energy is

$$
\mathcal E(\nu)
=-\int \operatorname{Re}V\,d\nu
-\iint\log|x-y|\,d\nu(x)d\nu(y)
-\frac12\iint\operatorname{Re}L(x,y)\,d\nu(x)d\nu(y).
\tag{18}
$$

One must verify that \(\mu\) is its unique equilibrium measure, with regular one-cut density and strict off-support Euler inequality. A critical equation by itself does not establish those properties.

For a signed measure \(\nu\) of total mass zero, the real Hessian is

$$
\mathscr Q(\nu)
=-2\iint\log|x-y|\,d\nu(x)d\nu(y)
-\iint\operatorname{Re}L(x,y)\,d\nu(x)d\nu(y).
\tag{19}
$$

A concrete sufficient test is available after an affine rescaling of \(I\) to \([-1,1]\). Expand

$$
\operatorname{Re}L(x,y)=\sum_{m,n\ge0}l_{mn}T_m(x)T_n(y),
\qquad l_{mn}=l_{nm}\in\mathbb R,
\tag{20}
$$

where \(T_m\) denotes the Chebyshev polynomial. For finite-logarithmic-energy \(\nu\), the standard cosine expansion of the logarithm gives

$$
\mathscr Q(\nu)
=4\sum_{m\ge1}\frac{\nu(T_m)^2}{m}
-\sum_{m,n\ge1}l_{mn}\nu(T_m)\nu(T_n).
\tag{21}
$$

Set

$$
\mathsf K_{mn}=\frac{\sqrt{mn}}4\,l_{mn},
\qquad m,n\ge1.
\tag{22}
$$

Analyticity makes \(\mathsf K\) trace class. The checkable inequality

$$
\|\mathsf K\|_{\mathrm{op}}<1
\tag{23}
$$

implies strict positivity of (19) for every nonzero zero-mass measure of finite energy. Measures of infinite logarithmic energy have \(\mathscr Q=+\infty\), since the analytic term is bounded. All Chebyshev moments of a zero-mass finite measure can vanish only when the measure is zero. Thus (23) also gives uniqueness for the quadratic energy (18), once an equilibrium measure exists. Exponential coefficient tails allow a finite matrix norm estimate plus a certified remainder.

For comparison, Guionnet--Kozlowski--Little use the cancellation of the linear phase and a Gaussian Fredholm determinant to prove a signed-to-absolute lower bound on regular complex one-cut contours. Their published model has ordinary Vandermonde interaction and a polynomial one-body potential. Equations (8)--(16) isolate the part of that mechanism which extends to an analytic pair interaction, with the real fluctuation theorem stated explicitly as a hypothesis. See [*Asymptotic expansion of the partition function for beta-ensembles with complex potentials*, Section 5](https://arxiv.org/abs/2411.10610).

## Balanced regulator

The theorem does not require solving a different equilibrium problem at \(\delta_N=\beta/N^2\). Suppose the same fixed arc obeys the nonzero analytic quotient condition for \(|\delta|\le\delta_0\), and

$$
V_\delta=V_0+\delta\dot V_0+O(\delta^2),
\qquad
L_\delta=L_0+\delta\dot L_0+O(\delta^2),
\qquad
j_\delta=j_0+O(\delta),
\tag{24}
$$

uniformly on the compact domains. These expansions include the physical variation of \(g_m\) and of \(c_\delta=\sqrt{g_1(\delta)y}\), with a fixed square-root branch.

Under the root modulus probability law, convergence of the empirical measure to \(\mu\) implies that the logarithm of the ratio of the two integrands tends in probability to

$$
\beta\mathcal A_1,\qquad
\mathcal A_1
=\int\dot V_0\,d\mu
+\frac12\iint\dot L_0\,d\mu\,d\mu.
\tag{25}
$$

The same logarithmic ratio is uniformly bounded: the pair term is \(O(N^2\delta_N)\), the field term is \(O(N^2\delta_N)\), and the Jacobian term is \(O(N\delta_N)\). Hence bounded convergence in probability gives

$$
\frac{\mathcal Q_{N,\delta_N}}{\mathcal Q_{N,0}}
\longrightarrow e^{\beta\operatorname{Re}\mathcal A_1}.
\tag{26}
$$

Multiplying the exact phase factor of (10) by the integrand ratio and using its \(L^1\) convergence to a constant yields

$$
e^{-i\Theta_N}\frac{\mathcal Z_{N,\delta_N}}{\mathcal Q_{N,0}}
\longrightarrow e^{\beta\mathcal A_1}\mathfrak G.
\tag{27}
$$

Since \(\mathfrak G\ne0\), this also proves

$$
\boxed{
\frac{\mathcal Z_{N,\delta_N}}{\mathcal Z_{N,0}}
\longrightarrow e^{\beta\mathcal A_1},
\qquad
\frac{|\mathcal Z_{N,\delta_N}|}{\mathcal Q_{N,\delta_N}}
\longrightarrow|\mathfrak G|>0.}
\tag{28}
$$

Configuration-independent scalars removed before (1) must be multiplied back explicitly. A root-vanishing vacuum normalization cannot be inserted into (28) without this separate treatment.

## Consequence for a separated cloud

The mixed five-string theorem in [finite-beta-mixed-five-string-cloud.md](finite-beta-mixed-five-string-cloud.md) has a pointwise relative fiber error \(O(N^{-1})\) on a fixed nonzero primitive collar. Its refinement [finite-beta-shrinking-cloud-collar.md](finite-beta-shrinking-cloud-collar.md) gives \(O((N\eta_N)^{-1})\) under quantitative divisor separation when \(N\eta_N\to\infty\). After core integration, either error is bounded by the absolute core integral. Without (16), that estimate need not be small relative to the signed core.

Under the present hypotheses, however, \(\mathcal Q_N/|\mathcal Z_N|\) stays bounded. Therefore the same fiber theorem becomes a signed relative factorization after integration, with error \(O(N^{-1})\). More generally, any uniform fiber error \(\varepsilon_N\to0\) gives a signed relative integrated error \(O(\varepsilon_N)\). This closes the condition-number step for a smooth critical core. It does not supply the required collar or settle contact crossings.

## Physical limitation

For the regulated benchmark, a scalar critical arc alone does not verify (5), (18), or (23) after the complete higher-mode source is restored. Those are concrete checks on a full-source critical curve.

There is a more specific obstruction at the collinear triangular black-hole candidate. Its endpoint in the angular variable is \(b=\pi/5-i\beta\), its radial span is \(2\beta\), and ratios of points on its support reach \(p\) and \(p^{-1}\). The full vector factor has zeros there. They are not the coincident-point zero divided out in (3). Consequently \(L\) is not analytic on the support product.

Moreover, the exact elliptic shift identity creates an infinite-dimensional isotropic space of support-preserving period transfers. The subspace can be chosen inversion symmetric and with zero first moments, so the conditional first-mode subtraction does not remove the degeneracy at fixed \(c\). The strict positivity required in (19) therefore also fails at this candidate. These are separate, concrete failures of the present hypotheses; an isotropic space is not by itself a proof that the full Hessian annihilates every such vector. See [finite-beta-triangular-core-obstruction.md](finite-beta-triangular-core-obstruction.md) for the exact benchmark mapping, shift identity, and scope.

Finally, (16) is a theorem about one specified core integral. It does not determine its coefficient in the complete integration cycle, compare it with dense contact currents, or preclude cancellation against another core of the same exponential size. None of those global assertions follows from a nonzero local Gaussian determinant.
