# Quadratic Gaussian continuation on a transported core

Date: 2026-10-23. This note removes the small-imaginary-phase restriction from the conditional complex-core argument. The replacement is a Gaussian quadratic-form limit. Its characteristic function is nonzero for every bounded real self-adjoint quadratic form, regardless of its norm. The conclusion is uniform on compact regular families.

The proof below establishes the infinite-dimensional passage and its tail estimate. Its application to the [continued branch](finite-beta-one-cut-continuation-33.md) remains conditional on a holomorphic transport over an entire core interval and on uniform regularity and coercivity of the pulled-back positive real gas. The existing numerical continuation does not establish those assumptions. No new numerical calculation is used here.

## Exact phase reduction

After an affine normalization, let the integration interval be \(I=[-1,1]\). Let \(\lambda\) range over a compact parameter set. Consider

\[
 Z_{N,\lambda}=\int_{I^N}\Delta(x)^2
 \exp\left\{N\sum_i V_\lambda(x_i)
 +\frac12\sum_{i,j}K_\lambda(x_i,x_j)
 +\sum_i r_\lambda(x_i)\right\}\,d^Nx,
\tag{1}
\]

where \(K_\lambda\) is symmetric and all three functions are analytic on fixed complex neighborhoods of their real domains. A nonzero deterministic prefactor can be restored without changing the conclusion. Define \(Z^R_{N,\lambda}\) and the probability measure \(\mathbb P_{N,\lambda}\) by taking the real part of the exponent in (1). In particular, the diagonal of \(K\) is included in this definition.

Let \(\mu_\lambda\) be the leading equilibrium measure of this real model, and put

\[
 \nu_{N,\lambda}=\sum_i\delta_{x_i}-N\mu_\lambda,
 \qquad B_\lambda=\Im K_\lambda,
 \qquad b_\lambda=\Im r_\lambda.
\tag{2}
\]

Here and below the imaginary part of an analytic function on the real interval means its holomorphic Schwarz-reflection extension. Thus \(B\) is analytic and real symmetric on \(I^2\).

Assume the imaginary Euler–Lagrange identity

\[
 \Im V_\lambda(x)+\int B_\lambda(x,y)\,d\mu_\lambda(y)
 =c_\lambda\qquad (x\in I).
\tag{3}
\]

For an exact equilibrium transport, the identity first holds on the interior of the support. The left side is analytic, so it extends to the connected neighborhood of \(I\). Approximate numerical stationarity is not sufficient for (3): its error would be multiplied by \(N\).

Expanding the empirical measure gives the exact identity

\[
 \frac{Z_{N,\lambda}}{Z^R_{N,\lambda}}
 =e^{i\Theta_{N,\lambda}}
 \mathbb E_{N,\lambda}\exp(i\Phi_{N,\lambda}),
 \qquad
 \Phi_{N,\lambda}
 =\frac12\nu_{N,\lambda}^{\otimes2}[B_\lambda]
 +\nu_{N,\lambda}[b_\lambda],
\tag{4}
\]

with real deterministic phase

\[
 \Theta_{N,\lambda}
 =N^2\left(\mu_\lambda[\Im V_\lambda]
 +\frac12\mu_\lambda^{\otimes2}[B_\lambda]\right)
 +N\mu_\lambda[b_\lambda].
\tag{5}
\]

No smallness assumption has entered (4).

## Real input

Write \(E_s\) for the Bernstein ellipse with parameter \(s>1\), including its interior. Fix

\[
 1<\rho<\tau<R
\tag{6}
\]

such that the analytic functions in (1) and their reflected versions are defined beyond \(E_R\), and the kernels are defined beyond \(E_R^2\). The following two real-model conclusions are the exact probabilistic input needed below.

* **Resolvent bound.** For some \(M_0<\infty\), uniformly in \(\lambda\), all sufficiently large \(N\), and \(z\in\partial E_\rho\),

    \[
    \mathbb E_{N,\lambda}
    \left|\nu_{N,\lambda}\left[(z-x)^{-1}\right]\right|^2
    \le M_0.
    \tag{7}
    \]

* **Finite-dimensional limit.** For every fixed finite list of real analytic test functions, their centered linear statistics converge jointly to a real Gaussian vector, uniformly over the compact family. Their limiting means and covariances are continuous in \(\lambda\). Equivalently for the proof, this can be required only for each fixed finite list of Chebyshev polynomials.

The real mean-field result of Borot–Guionnet–Kozlowski supplies fixed-order correlator expansions for analytic, regular one-cut models with the required uniqueness and strict convexity hypotheses. Proposition 6.1 and Lemma 6.3 give \(W_1-NW_{\rm eq}=O(1)\) and \(W_2=O(1)\) on fixed exterior contours; (7) follows by using \(W_2(z,\bar z)\) and the squared bias. Section 8.2 gives Gaussian linear statistics in the one-cut case. The source is a theorem about the positive real model, not a theorem for a leading complex potential. [Primary source, Sections 3, 5, 6 and 8.2](https://arxiv.org/html/1312.6664).

The normalization matching that source is the real two-body potential

\[
 T_{N,\lambda}(x,y)
 =\Re V_\lambda(x)+\Re V_\lambda(y)+\Re K_\lambda(x,y)
 +\frac{\Re r_\lambda(x)+\Re r_\lambda(y)}{N},
 \qquad \beta=2.
\tag{8}
\]

Indeed, \(\frac12\sum_{i,j}T_{N,\lambda}(x_i,x_j)\) is exactly the real exponent in (1). There is no omitted diagonal correction or change of ensemble.

For a uniform application, the fixed-order estimates must have common constants. Sufficient inputs to the real proof are a common analytic domain and bounds, a support consisting of one regular cut strictly inside \(I\), a uniform positive density factor, uniform exterior effective-potential gaps away from the cut, uniform coercivity of the energy quadratic form, and a common bound for the inverse master operator on the chosen nested analytic spaces. These margins, including the inverse bound, are application hypotheses here. A finite collocation condition number alone is not such a bound.

With these margins the fixed-order proof uses only a finite number of contour restrictions and bounded operator inversions. Its estimates therefore hold uniformly on the family. The leading mean and covariance vary continuously by the same equations. Higher connected cumulants of each fixed polynomial statistic tend to zero, which also proves the stated joint Gaussian limit by the moment method. No estimate uniform in the order of a cumulant or in the degree of a test polynomial is needed: both are fixed before taking \(N\to\infty\).

In particular, an \(O(N^{-1})\) improvement of the one-point bias is unnecessary. The Gaussian mean may be nonzero and is retained in the formula below.

## Analytic fluctuation space

Let \(T_k\) be the usual Chebyshev polynomial, and define a random vector in the real Hilbert space \(H=\ell^2(\mathbb N)\) by

\[
 X_{N,\lambda,k}=\tau^{-k}\nu_{N,\lambda}[T_k],
 \qquad k\ge1.
\tag{9}
\]

The constant mode is absent because \(\nu_{N,\lambda}[1]=0\). For each finite \(N\), the vector belongs to \(H\), since \(|T_k|\le1\) on \(I\).

Set

\[
 L_\rho=\frac{\operatorname{length}(\partial E_\rho)}{2\pi},
 \quad D=M_0L_\rho^2,
 \quad q=\left(\frac\rho\tau\right)^2<1.
\tag{10}
\]

Cauchy's formula and Minkowski's inequality in \(L^2(\mathbb P_{N,\lambda})\) give

\[
 \begin{aligned}
 \nu_{N,\lambda}[T_k]
 &=\frac1{2\pi i}\oint_{\partial E_\rho}
 T_k(z)\nu_{N,\lambda}[(z-x)^{-1}]\,dz,\\
 \mathbb E|X_{N,\lambda,k}|^2&\le Dq^k,
 \end{aligned}
\tag{11}
\]

because \(\sup_{\partial E_\rho}|T_k|\le\rho^k\). Thus, with \(P_J\) denoting projection onto the first \(J\) coordinates,

\[
 \sup_{N,\lambda}\mathbb E\|X_{N,\lambda}\|^2
 \le M:=\frac{Dq}{1-q},
 \qquad
 \sup_{N,\lambda}\mathbb E\|(1-P_J)X_{N,\lambda}\|^2
 \le t_J:=\frac{Dq^{J+1}}{1-q}.
\tag{12}
\]

The second estimate gives uniform approximation by finite-dimensional random vectors in probability. Combined with the first estimate on each finite-dimensional projection, it proves tightness in \(H\). Explicitly, one can choose an increasing sequence \(J_j\) so that the probabilities of \(\|(1-P_{J_j})X_N\|>2^{-j}\) have summable bounds, and impose one common norm bound; the resulting closed set is compact in \(\ell^2\).

The finite-dimensional limit identifies every subsequential limit as the same real Gaussian random element

\[
 X_\lambda=m_\lambda+Y_\lambda,
 \qquad \mathbb E Y_\lambda=0,
 \qquad \operatorname{Cov}(Y_\lambda)=C_\lambda.
\tag{13}
\]

Consequently \(X_{N,\lambda}\Rightarrow X_\lambda\) in \(H\). The covariance is positive and trace class, and Fatou's inequality yields

\[
 \|m_\lambda\|^2+\operatorname{tr}C_\lambda\le M,
 \qquad
 \mathbb E\|(1-P_J)X_\lambda\|^2\le t_J.
\tag{14}
\]

These conclusions also hold uniformly in the following useful sense: for any convergent sequence of parameters, the random vectors have the corresponding Hilbert-space Gaussian limit. This follows by the same tightness argument and the uniform finite-dimensional input.

## Quadratic tail

Expand the analytic phase data as

\[
 B_\lambda(x,y)=\sum_{k,l\ge0}a_{kl}(\lambda)T_k(x)T_l(y),
 \qquad
 b_\lambda(x)=\sum_{k\ge0}d_k(\lambda)T_k(x).
\tag{15}
\]

Suppose their common analytic bounds on the stated ellipses are \(M_B\) and \(M_b\). The elementary Laurent-series representation under \(x=(w+w^{-1})/2\) gives, for positive indices,

\[
 |a_{kl}|\le4M_BR^{-k-l},
 \qquad |d_k|\le2M_bR^{-k}.
\tag{16}
\]

Define the real symmetric operator and vector

\[
 (\mathsf B_\lambda)_{kl}=a_{kl}(\lambda)\tau^{k+l},
 \qquad (\ell_\lambda)_k=d_k(\lambda)\tau^k,
 \qquad k,l\ge1.
\tag{17}
\]

Writing \(u=(\tau/R)^2<1\), we have the uniform bounds

\[
 \|\mathsf B_\lambda\|\le\|\mathsf B_\lambda\|_{\rm HS}
 \le B_*:=\frac{4M_Bu}{1-u},
 \qquad
 \|\ell_\lambda\|\le\ell_*:=2M_b\sqrt{\frac{u}{1-u}}.
\tag{18}
\]

Uniform convergence of (15) and zero total mass of \(\nu_N\) now give, exactly,

\[
 \Phi_{N,\lambda}
 =Q_\lambda(X_{N,\lambda}),
 \quad
 Q_\lambda(X)=\frac12\langle X,\mathsf B_\lambda X\rangle
 +\langle\ell_\lambda,X\rangle.
\tag{19}
\]

For either the finite-rank field or its Gaussian limit, (12)–(14) imply

\[
 \mathbb E|Q_\lambda(X)-Q_\lambda(P_JX)|
 \le B_*\sqrt{Mt_J}+\ell_*\sqrt{t_J}.
\tag{20}
\]

To see this, subtract the two quadratic forms and bound the difference by \(\|\mathsf B\|\|X\|\|(1-P_J)X\|\); then use Cauchy–Schwarz. The linear difference is bounded in the same way. Since the phases are real,

\[
 \left|\mathbb Ee^{iQ_\lambda(X)}
 -\mathbb Ee^{iQ_\lambda(P_JX)}\right|
 \le(B_*\sqrt M+\ell_*)\sqrt{t_J}.
\tag{21}
\]

This is the required quadratic tail estimate. It uses only second moments, not fourth moments or exponential integrability.

For fixed \(J\), the finite-dimensional central limit theorem applies to the bounded continuous function \(\exp(iQ_\lambda(P_JX))\). Then let \(J\to\infty\) in (21). We obtain

\[
 \sup_\lambda\left|
 \mathbb E_{N,\lambda}e^{i\Phi_{N,\lambda}}
 -G_\lambda\right|\longrightarrow0,
 \quad
 G_\lambda=\mathbb E e^{iQ_\lambda(X_\lambda)}.
\tag{22}
\]

For completeness, uniformity follows by contradiction: from a violating sequence choose a convergent parameter subsequence, use the uniform finite-dimensional convergence at fixed \(J\), and then apply the common tail bound (21). Analytic boundedness on a larger ellipse ensures compactness on every smaller ellipse, so the same argument covers a bounded analytic family after taking its closure in a smaller-domain topology.

## Gaussian determinant

Suppress \(\lambda\) temporarily, and set

\[
 A=C^{1/2}\mathsf BC^{1/2},
 \qquad h=C^{1/2}(\mathsf Bm+\ell),
 \qquad q_0=\frac12\langle m,\mathsf Bm\rangle+\langle\ell,m\rangle.
\tag{23}
\]

The operator \(A\) is real self-adjoint and trace class, even if \(C\) has a kernel. Gaussian integration gives

\[
 \boxed{
 G=e^{iq_0}\det(I-iA)^{-1/2}
 \exp\left[-\frac12\langle h,(I-iA)^{-1}h\rangle\right].}
\tag{24}
\]

The inner product in the exponential is extended bilinearly from the real Hilbert space. The square root is defined by continuation from \(A=0\), equivalently by summing \(\Log(1-ia_j)\) for the real eigenvalues \(a_j\) of \(A\).

A direct proof does not require an infinite-dimensional Gaussian density. Realize \(Y\) using an isonormal Gaussian family and diagonalize the trace-class operator \(A\). The quadratic term is the \(L^1\) limit of \(\sum_j a_j\xi_j^2\), since \(\sum_j|a_j|<\infty\); the linear term is the \(L^2\) limit of the corresponding square-summable Gaussian series. In each finite dimension complete the Gaussian square. The finite products and exponents converge because \(A\) is trace class and \(h\in H\). Boundedness of the complex exponential of a real phase justifies the limit of expectations. This proves (24).

Taking the modulus gives the particularly useful formula

\[
 \boxed{
 |G|=\det(I+A^2)^{-1/4}
 \exp\left[-\frac12\langle h,(I+A^2)^{-1}h\rangle\right]>0.}
\tag{25}
\]

There is no excluded finite value of \(\|\mathsf B\|\). Since \(\log(1+a^2)\le a^2\),

\[
 |G|\ge\exp\left[-\frac14\|A\|_{\rm HS}^2-\frac12\|h\|^2\right].
\tag{26}
\]

Using (14) and (18), a single explicit positive bound for the whole family is

\[
 \boxed{
 |G_\lambda|\ge c_G:=
 \exp\left[-\frac14B_*^2M^2
 -\frac12M(B_*\sqrt M+\ell_*)^2\right]>0.}
\tag{27}
\]

This constant can be very small. Its role is to remain positive and independent of \(N\), not to provide a sharp numerical estimate.

Combining (4), (22), and (27) proves the conditional continuation theorem:

\[
 \boxed{
 |Z_{N,\lambda}|\ge\frac{c_G}{2}Z^R_{N,\lambda}>0
 \quad\text{for all }N\ge N_0,
 \text{ uniformly in }\lambda.}
\tag{28}
\]

The existence of \(N_0\) follows from uniform convergence. A numerical value of \(N_0\) would additionally require quantitative constants in the finite-dimensional central limit estimate. Equation (28) removes the phase-smallness inequalities of the [local core proof](finite-beta-uniform-complex-core-32.md), while retaining the exact transport and real-model hypotheses.

## Bounded remainder and moving parameter

The argument does not require a sequence of bounded analytic remainders \(r_N\) to converge. Treat \(r\) as an additional parameter in a uniformly bounded analytic ball on a larger fixed domain. Restriction to a smaller domain is relatively compact, and the real estimates above must be uniform for this family of \(N^{-1}\) perturbations in (8). Each convergent subsequence has its own Gaussian mean and linear phase vector; the common lower bound (27) applies to every such limit. Hence (28) holds for arbitrary choices \(r=r_N\) from that family.

Likewise, a regulator or source sequence \(\lambda_N\) may move with \(N\) inside the compact regular family. In particular, a collar parameter can be included as a leading-model parameter rather than discarded. What is essential is exact centering at its corresponding equilibrium measure and common analytic and coercivity margins. An unquantified approximate equilibrium cannot be substituted into (3).

The same conclusion implies

\[
 \frac1{N^2}\log\frac{|Z_{N,\lambda}|}{Z^R_{N,\lambda}}
 \longrightarrow0
\tag{29}
\]

uniformly. It does not by itself choose a global logarithm around a non-simply-connected parameter loop, control endpoint connectors, or compare the core with the original unitary integration cycle.

## Coercivity certificate

Here is a sufficient condition for the real energy hypothesis that can be tested without assuming the imaginary kernel is small. Write

\[
 K_R(x,y)=\Re K(x,y)=\sum_{k,l\ge0}k_{kl}T_k(x)T_l(y).
\tag{30}
\]

For any real zero-mass signed measure of finite logarithmic energy, put \(t_k=\nu[T_k]\). The Chebyshev expansion of the logarithm gives

\[
 Q_{\log}[\nu]:=-2\iint\log|x-y|\,d\nu(x)d\nu(y)
 =4\sum_{k\ge1}\frac{t_k^2}{k}.
\tag{31}
\]

Set \(y_k=2t_k/\sqrt k\) and define the compact self-adjoint matrix

\[
 D_{kl}=\frac{\sqrt{kl}}4k_{kl},\qquad k,l\ge1.
\tag{32}
\]

The real second variation is exactly

\[
 Q_R[\nu]
 =Q_{\log}[\nu]-\nu^{\otimes2}[K_R]
 =\langle y,(I-D)y\rangle.
\tag{33}
\]

Thus \(I-D\ge\kappa I\), with \(\kappa>0\), proves uniform coercivity against logarithmic energy. A large norm of the imaginary kernel has no effect on this test.

Suppose \(\|K_R\|_{E_R^2}\le M_K\). By the same coefficient bound used in (16),

\[
 |D_{kl}|\le M_K\sqrt{kl}\,R^{-k-l}.
\tag{34}
\]

Define

\[
 S_\infty=\sum_{k\ge1}kR^{-2k}
 =\frac{R^{-2}}{(1-R^{-2})^2},
 \quad S_J=\sum_{k=1}^{J}kR^{-2k},
 \quad \epsilon_J=M_K\sqrt{S_\infty^2-S_J^2}.
\tag{35}
\]

Then

\[
 \|D-P_JDP_J\|\le\|D-P_JDP_J\|_{\rm HS}\le\epsilon_J.
\tag{36}
\]

Consequently a rigorously enclosed finite block satisfying

\[
 \min\{1,\lambda_{\min}(I_J-D_J)\}-\epsilon_J\ge\kappa>0
\tag{37}
\]

certifies the infinite-dimensional real coercivity. Errors in the finite coefficients are charged to the left side through their operator norm. A tighter bound for the omitted coefficients can replace the conservative common bound \(M_K\).

For the quadratic energy in (1), this coercivity plus the real Euler–Lagrange inequality also proves global uniqueness of the equilibrium measure inside the core. Indeed, if \(F_\mu=V_R+2\log|\cdot-\cdot|*\mu+K_R*\mu\) equals \(c\) on the support and is at most \(c\) on \(I\), then for every probability measure \(\sigma\),

\[
 \mathcal E[\sigma]-\mathcal E[\mu]
 =c-\sigma[F_\mu]+\frac12Q_R[\sigma-\mu]\ge0,
\tag{38}
\]

with equality only for \(\sigma=\mu\). Strict exterior inequalities and regular edge behavior remain relevant to the uniform real asymptotic estimates.

## Semicircle transport reduction

Several of the preceding application hypotheses become consequences of exact semicircle transport. In this paragraph use the coordinate \(u\) before normalizing the whole integration interval: the reference measure is

\[
 d\mu_{\rm sc}(u)=\frac2\pi\sqrt{1-u^2}\,\mathbf1_{[-1,1]}(u)\,du,
\tag{39}
\]

and the integration interval will be \(I_\varepsilon=[-1-\varepsilon,1+\varepsilon]\). Suppose an exact complex one-cut equilibrium is the pushforward of (39) by a holomorphic injective map \(\chi\), with nonzero derivative on a neighborhood of \([-1,1]\). Let \(V\) and \(K\) denote the exact pulled-back regular source and kernel, including the Vandermonde divided difference.

On the support, the pulled-back complex Euler–Lagrange equation and the semicircle identity imply

\[
 V(u)+\int K(u,v)\,d\mu_{\rm sc}(v)=c-2u^2.
\tag{40}
\]

Both sides are regular analytic functions. Therefore (40) extends to every sufficiently small common neighborhood on which the transport and kernel are defined. Its imaginary part gives the exact phase cancellation, and its real part fixes the exterior effective-potential deficit. For real \(|u|>1\), that deficit is exactly

\[
 \Delta_{\rm sc}(u)
 =2\left(|u|\sqrt{u^2-1}-\operatorname{arcosh}|u|\right)>0.
\tag{41}
\]

This follows by integrating \(\Delta_{\rm sc}'(u)=4\sqrt{u^2-1}\) for \(u>1\), with zero value at the endpoint; reflection treats the left endpoint. Hence there is no separate exterior-sign problem inside such a transported interval. The density factor and its regular soft edges are also fixed by (39).

Now assume a strictly positive coercivity gap has been proved for signed measures supported on \([-1,1]\), using the operator \(D\) in (32). Pull measures on \(I_\varepsilon\) back by \(u=(1+\varepsilon)x\). The additive constant in the logarithm drops out for zero-mass measures, and the new regular kernel is

\[
 K_{R,\varepsilon}(x,y)
 =K_R((1+\varepsilon)x,(1+\varepsilon)y).
\tag{42}
\]

Analytic extension beyond the original support gives a common ellipse for all sufficiently small \(\varepsilon\). Its coefficient decay shows \(D_\varepsilon\to D_0\) in Hilbert–Schmidt norm and therefore in operator norm. Thus any strict support coercivity gap persists after a sufficiently small enlargement. Equations (38), (40), and (41) then identify the semicircle as the unique real equilibrium on this larger interval, with its support strictly inside the integration domain.

The real Fredholm master operator has trivial kernel by coercivity, as in the real inversion argument of BGK. On fixed analytic spaces its inverse is consequently bounded. For a compact family with a common analytic neighborhood and a positive coercivity margin, continuity of the compact operator and the resolvent identity give a common inverse bound. One may therefore deduce that bound in this setting, rather than certify an unrelated complex collocation inverse. The use of slightly nested contours is unchanged.

Regular endpoint density is also the relevant local condition for extending the cumulative-mass transport: near an endpoint each cumulative mass has the form \(z^{3/2}\) times a nonvanishing analytic factor. Taking the corresponding \(2/3\) power reduces mass matching to an analytic implicit equation with nonzero derivative. Interior nonvanishing of the density gives the ordinary implicit-function argument. If the resulting map is injective on the real support and has nonzero derivative, compactness and local injectivity provide a smaller complex neighborhood on which it remains injective. These are statements about an exact regular equilibrium; they do not turn a numerical density approximation into an existence proof.

Thus, for an exact compact family of regular semicircle transports, analytic extension of the full kernel and a strictly positive support coercivity certificate are enough to obtain the larger core and the real inputs used above. The [endpoint Ward argument](finite-beta-core-endpoint-ward-34.md) then uses the resulting noncancellation bound and the same analytic moment estimates.

## Application to the continued branch

The result supplies a new conditional continuation mechanism along any compact portion of the batch-33 one-cut branch satisfying the following requirements.

1. Construct the exact positive-mass transport \(\chi_\lambda\), holomorphic and injective on a common neighborhood of an entire integration interval. The equilibrium support must remain strictly inside that interval. Require a common lower bound for \(|\chi_\lambda'|\). The currently represented mass contour on the support is useful input, but by itself does not supply this extension.

2. Continue the complete pair product and its logarithm on the product of those neighborhoods. Both poles and zeros must remain separated, since a zero is also a singularity of the logarithmic kernel. Include the divided-difference term from the Vandermonde and the exact diagonal/Jacobian correction, as in the transported action of batch 32. Bound the resulting analytic functions; their imaginary parts need not be small.

3. Establish the exact complex equilibrium equation. This gives (3) after pullback. For an exact semicircle transport, (40)–(41) supply the real exterior inequality, fixed regular density, and soft edges on a slightly larger interval. Support-only numerical force residuals do not establish the analytic identity.

4. Prove real coercivity, for example by (37). In the semicircle setting, a strict support gap persists on a slightly enlarged interval and the Fredholm argument above supplies the real master inverse on fixed analytic spaces. This reasoning is distinct from invertibility of the complex endpoint solve. The real BGK input then supplies (7) and the Gaussian limit.

5. Apply (28) uniformly, including the original regulator collar. Endpoint and exterior comparison with the original integration cycle remain separate steps; the present result supplies the noncancellation denominator required there.

The resolved target in batch 33 is a candidate for such a compact family, not a verified example of this theorem. The [new support-coercivity diagnostic](finite-beta-pulledback-coercivity-34.md) tests the real operator at that target. At a vector-zero collision the analytic margin required in step 2 can vanish. At a real instability the coercivity constant in step 4 can vanish. The determinant formula does not remove either obstruction. In a multi-cut model, fluctuating filling fractions can also produce a non-Gaussian discrete component, so the one-cut Gaussian argument cannot be imported unchanged.

The established advance is therefore precise: once exact transport and uniform real one-cut control hold, an arbitrarily sized bounded analytic quadratic phase cannot produce asymptotic cancellation of the transported core. The remaining certification concerns transport, real stability, and cycle access rather than smallness of that phase.
