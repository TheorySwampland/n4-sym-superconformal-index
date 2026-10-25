# Collective contour transport through a real-coercivity crossing

Date: 2026-10-25. Batch 38. A common holomorphic particle flow, evaluated at a collective time of order \(N^{-1}\), lifts the Gaussian Schur shear to an actual finite-rank contour. On an analytic fluctuation region of radius \(R\), its complete transformed action equals an accretive analytic pair model up to

\[
\boxed{\quad O\!\left(\frac{(1+R)^3}{N}\right).\quad}
\tag{1}
\]

The ordinary flow Jacobian cancels exactly against the diagonal of the transformed Vandermonde kernel at Dyson parameter two; the remaining collective determinant is explicit. Taking \(R=N^a\), \(0<a<1/3\), yields a signed nonzero local core. A radius-averaged coarea estimate controls its new fluctuation boundary, while the existing Ward estimate controls its ordinary endpoint face. Both currents are \(o(N^2)\) relative to the signed core. This is sufficient for local-core pressure transport across a simple real-Hessian crossing under the exact-family hypotheses stated below.

The result is an analytic construction, not another floating-point crossing diagnostic. It applies unconditionally to suitable collective deformations of the [certified batch-36 core](finite-beta-regular-core-corollary-36.md). Applying it across the observed batch-37 crossing still requires an exact regular equilibrium family reaching that crossing and verified operator margins there. The complementary full-cycle integral, the outer equation \(g=c_1\mu_1\), and coefficient extraction remain unresolved.

## Exact transported model

Let \(\lambda\) vary in a compact parameter interval and let \(\delta\) vary in a small fixed compact collar containing zero. Let

\[
d\mu(x)=\frac2\pi\sqrt{1-x^2}\,\mathbf1_{[-1,1]}(x)\,dx.
\tag{2}
\]

Assume that the complete physical conditional model has an exact holomorphic injective transport \(\chi_{\lambda,\delta}\), defined on a common neighborhood of \(I=[-A,A]\), \(A>1\). Its derivative is uniformly separated from zero. Require the complete pair product, after extracting its ordinary coincidence square, to have no zero or pole on a common neighborhood of the transported core square. Retain only a fixed finite Gaussian head outside the pair kernel.

The complete pullback can then be written

\[
\omega_N(X)=\Delta(X)^2
\exp\!\left[N\sum_i V(x_i)+\frac12\sum_{i,j}K(x_i,x_j)+Nr\right]d^NX,
\tag{3}
\]

with analytic symmetric \(K\). Here \(r\) is constant for the physical difference kernel. Indeed, its original regular diagonal is constant, and the Jacobian of \(\chi\) cancels the diagonal of its divided-difference logarithm. This is the same exact \(\beta=2\) normalization used in [batch 34](finite-beta-quadratic-gaussian-continuation-34.md). Fugacity-only, Haar, and finite-head diagonal constants may be included in a deterministic prefactor throughout.

The exact equilibrium identity is

\[
V(x)+\int K(x,y)\,d\mu(y)=c-2x^2.
\tag{4}
\]

It holds on the whole common regular neighborhood by analytic continuation. For

\[
\nu_X=\sum_i\delta_{x_i}-N\mu,
\qquad
\mathcal D_N=\exp\!\left[N^2\left(c-\frac12\mu^{\otimes2}[K]\right)+Nr\right],
\]

equation (3) consequently has the exact centered form

\[
\boxed{\quad
\omega_N(X)=\mathcal D_N\Delta(X)^2
\exp\!\left[-2N\sum_i x_i^2+\frac12\nu_X^{\otimes2}[K]\right]d^NX.
\quad}
\tag{5}
\]

Neither a force residual nor a formal saddle suffices for (4)--(5). These are exact-family hypotheses.

Use the normalized statistics and the complex fluctuation operator

\[
f_k=\frac{2T_k}{\sqrt k},\quad \xi_k=\nu_X[f_k],\qquad
D_{kl}=\frac{\sqrt{kl}}4K_{kl},\qquad H=I-D,
\tag{6}
\]

where \(K_{kl}\) are the positive-index double Chebyshev coefficients. The operator \(D\) is complex symmetric and trace class by analyticity. At finite rank \(\xi\) need not belong to unweighted \(\ell^2\); no expression \(\xi^TH\xi\) is used as a finite-rank energy. The forms involving \(D\), and the analytic linear functionals below, converge through their coefficient decay.

## A shear with analytic velocity

Choose a real unit vector \(v\) with finite support. Let \(P=I-vv^T\), and write

\[
H=\begin{pmatrix}a&h^T\\ h&C\end{pmatrix}
\quad\text{on }\mathbb Rv\oplus v^\perp.
\]

Suppose, uniformly on the chosen parameter family,

\[
\operatorname{Re}C\ge\kappa I,\qquad
\operatorname{Re}\sigma\ge\kappa_0>0,
\qquad \sigma=a-h^TC^{-1}h.
\tag{7}
\]

Set

\[
u=-C^{-1}h\in v^\perp,\qquad S=I+uv^T.
\tag{8}
\]

Then \(S^THS=\operatorname{diag}(\sigma,C)\), \(\det S=1\), and its real part is strictly positive. This is the exact Schur algebra from [batch 37](finite-beta-outer-coercivity-barrier-37.md).

The required particle velocity is analytic, rather than merely an \(\ell^2\) object. Suppose \(\|K\|_{E_B^2}\le M_K\), \(B>1\). Then

\[
|D_{kl}|\le M_K\sqrt{kl}\,B^{-k-l}.
\tag{9}
\]

The equations for \(u\) imply

\[
u=PD(u+v).
\tag{10}
\]

Above the finite support of \(v\), Cauchy--Schwarz therefore gives

\[
|u_k|\le M_K\sqrt{k}\,B^{-k}
\left(\sum_{l\ge1}lB^{-2l}\right)^{1/2}(1+\|u\|),
\qquad \|u\|\le\frac{\|D\|}{\kappa}.
\tag{11}
\]

Thus, on every smaller ellipse, the functions

\[
f_v=\sum_kv_kf_k,\qquad
q_u(x)=\sum_{k\ge1}\frac{u_k}{2\sqrt{k}}U_{k-1}(x)
\tag{12}
\]

and their required derivatives are bounded holomorphic functions. Orthogonality for the semicircle gives the exact response

\[
\mu[f_k'q_u]=u_k,\qquad \mu[f_v'q_u]=v^Tu=0.
\tag{13}
\]

The inverse in (8) is constructive. For example, a bound \(\|C\|\le B_C\) and (7) permit

\[
C^{-1}=\alpha\sum_{n\ge0}(I-\alpha C)^n,
\quad \alpha=\kappa/B_C^2,
\quad \|I-\alpha C\|\le\sqrt{1-\kappa^2/B_C^2}<1.
\tag{14}
\]

Analytic coefficient tails from (9) can be combined with this convergent operator approximation. No ordinary all-mode Hubbard--Stratonovich displacement is introduced.

## Finite-rank map and full product geometry

Let \(\phi_t\) solve \(\partial_t\phi_t=q_u\circ\phi_t\), \(\phi_0(x)=x\), and define

\[
z(X)=\nu_X[f_v],\qquad t(X)=z(X)/N,
\qquad \Psi_N(X)_i=\phi_{t(X)}(x_i).
\tag{15}
\]

The [collective-flow lemma](finite-beta-collective-flow-jacobian-38.md) proves that this is a holomorphic injective map on each sufficiently small moderate-fluctuation region. Its inverse is given by a scalar contraction, and its exact determinant is

\[
\det D\Psi_N
=\prod_i\phi_t'(x_i)
\left[1+\frac1N\nu_X[f_v'q_u]\right].
\tag{16}
\]

All particles share the same scalar time. Consequently

\[
\phi_t(x_i)-\phi_t(x_j)
=(x_i-x_j)Q_t(x_i,x_j),\qquad Q_t\ne0,
\tag{17}
\]

where \(Q_t\) is analytic through the ordinary diagonal. The construction preserves collisions and does not require a lower spacing estimate.

Fix nested ellipses inside the common physical regularity domain, with

\[
1<\rho<r<B_1<B.
\]

Take \(I\) sufficiently small that it lies inside \(E_\rho\), and define the real analytic fluctuation size on \(I^N\) by

\[
\mathfrak L_N(X)^2=\sum_{k\ge1}r^{-2k}\nu_X[T_k]^2.
\tag{18}
\]

For every test function or kernel analytic on \(E_{B_1}\) or \(E_{B_1}^2\), coefficient estimates give

\[
|\nu_X[a]|\le C_a\mathfrak L_N,
\qquad |\nu_X^{\otimes2}[B]|\le C_B\mathfrak L_N^2.
\tag{19}
\]

On \(\mathfrak L_N\le R\), the time and all angular displacements in (15) are \(O(R/N)\). For \(R/N\) small enough, the common complete-product divisor clearance is preserved through the entire scalar-flow homotopy. In particular, the original regulator \(\delta_N=\beta/N^2\) is retained whenever the exact family has common regularity margins; no comparison between \(R/N\) and \(\delta_N\) is needed. Before vector contact the scalar and vector divisors have a fixed geometric clearance, rather than a clearance supplied by the regulator alone.

## Exact diagonal cancellation and action expansion

First hold the scalar time \(t\) fixed, and define

\[
V_t(x)=V(\phi_t(x)),
\quad
K_t(x,y)=K(\phi_t(x),\phi_t(y))
+2\log\frac{\phi_t(x)-\phi_t(y)}{x-y}.
\tag{20}
\]

The logarithm is fixed by continuation from \(t=0\). On the diagonal its new term is \(2\log\phi_t'(x)\). Thus the exact pullback of the Vandermonde and the product \(\prod_i\phi_t'(x_i)\) is represented by the full double sum of \(K_t-K\). The apparently order-\(R\) one-particle Jacobian in (16) is included here exactly, not estimated as small. Only the last scalar factor in (16) remains outside this fixed-time action.

Put

\[
\begin{aligned}
E(t)&=\mu[V_t-V]+\tfrac12\mu^{\otimes2}[K_t-K],\\
A_t(x)&=V_t(x)-V(x)+\int(K_t-K)(x,y)\,d\mu(y),\\
B_t&=K_t-K.
\end{aligned}
\]

The fixed-time logarithm of the density ratio is exactly

\[
N^2E(t)+N\nu_X[A_t]+\tfrac12\nu_X^{\otimes2}[B_t].
\tag{21}
\]

The equilibrium identity and (13) give

\[
E'(0)=0,
\qquad E''(0)=-u^THu,
\qquad \nu_X[A'_0]=-\xi^THu.
\tag{22}
\]

For the last identity, the variation of the equilibrium measure under the scalar flow is \(\eta_u=-\partial_x(q_u\mu)\), with \(\eta_u[f_k]=u_k\). The full logarithmic pair form pairs two such zero-mass variations as \(-\xi^THu\). Its Chebyshev representation proves the identity on the support, and analyticity extends the regular function \(A'_0\) to the chosen ellipse. Equivalently, direct differentiation of (20) cancels the term multiplying \(q_u(x)\) by the exact force equation, leaving this pair potential. The same second-variation identity proves \(E''(0)\). The vanishing semicircle edge density gives no first-order endpoint atom; the fixed-time expression (21) is analytic through \(t=0\).

These identities can also be checked without differentiating an edge density. For the Gaussian logarithmic part, differentiation of its analytic divided difference gives

\[
E_G''(0)=-4\mu[q_u^2]
-\mu^{\otimes2}\!\left[\left(\frac{q_u(x)-q_u(y)}{x-y}\right)^2\right]
=-\sum_ku_k^2.
\]

Indeed,

\[
\frac{U_n(x)-U_n(y)}{x-y}
=2\sum_{j=0}^{n-1}U_j(x)U_{n-1-j}(y),
\]

so orthogonality gives the last equality. The Gaussian contribution to \(A'_0\) is \(-\sum_ku_kf_k\), using the same identity and \(2xU_n=U_{n+1}+U_{n-1}\). Differentiating the centered regular quadratic term in (5) adds respectively \(u^TDu\) and \(\xi^TDu\), proving (22). Finite polynomial velocities establish the calculation first; the exponential coefficient bounds in (11) justify passage to the analytic velocity.

All third derivatives of \(E\), second derivatives of \(A_t\), and first derivatives of \(B_t\) are uniformly bounded on slightly smaller common analytic domains. Substitute \(t=z/N\) into (21), use (19), and add the logarithm of the last factor in (16). On \(\mathfrak L_N\le R\),

\[
\log\frac{\Psi_N^*\omega_N}{\omega_N}
=-z\,\xi^THu-\frac12z^2u^THu+\mathcal R_N(X),
\qquad
\boxed{|\mathcal R_N(X)|\le C\frac{(1+R)^3}{N}.}
\tag{23}
\]

The three Taylor errors have respective sizes \(N^2|t|^3\), \(N|t|^2\mathfrak L_N\), and \(|t|\mathfrak L_N^2\); the residual Jacobian costs \(O(R/N)\). This accounts for the complete action and its actual finite-rank Jacobian. Every analytic pairing in (23) converges by (11), even though the unweighted empirical vector \(\xi\) need not be square summable.

Define the analytic compact operator and kernel

\[
D_S=I-S^THS
=D-Huv^T-vu^TH-(u^THu)vv^T,
\qquad
(K_S)_{kl}=\frac4{\sqrt{kl}}(D_S)_{kl},\quad k,l\ge1.
\tag{24}
\]

Zero-index coefficients of \(K_S\) can be set to zero because \(\nu_X[1]=0\). Equations (11) and (24) give common analytic bounds on a smaller biellipse. Combining (5) and (23) yields the finite-rank normal form

\[
\boxed{\quad
\Psi_N^*\omega_N
=\mathcal D_N\Delta(X)^2
\exp\!\left[-2N\sum_i x_i^2+\tfrac12\nu_X^{\otimes2}[K_S]
+\mathcal R_N(X)\right]d^NX.
\quad}
\tag{25}
\]

The limiting Gaussian shear is therefore implemented by an actual injective many-particle contour, with a uniform quantitative finite-rank error.

## Positive reference and local noncancellation

The reference density in (25), without \(\mathcal R_N\), has complex fluctuation Hessian \(S^THS\). Its positive real part has gap at least \(\min(\kappa,\kappa_0)\) on the support. The kernel remains analytic, so the support gap persists after choosing \(A>1\) sufficiently close to one. Its real equilibrium is the same semicircle: expanding the centered quadratic expression gives the real potential

\[
V_S^R(x)=-2x^2-\int\operatorname{Re}K_S(x,y)\,d\mu(y).
\tag{26}
\]

The exterior gap is exactly the semicircle gap. Hence the real regularity and resolvent bounds used in [the quadratic Gaussian theorem](finite-beta-quadratic-gaussian-continuation-34.md) apply uniformly under the stated common analytic and gap assumptions. In particular, for the positive reference law \(\mathbb P_N^{S,R}\),

\[
\sup_{N,\lambda,\delta}\mathbb E^{S,R}\mathfrak L_N^2<\infty.
\tag{27}
\]

This follows from its resolvent estimate on \(\partial E_\rho\) and the convergent sum \(\sum(\rho/r)^{2k}\). Let \(Z_N^{S,R}\) denote the positive reference integral, with the same harmless factorial and differential normalization as the physical core.

For \(R_N\to\infty\), \(R_N^3/N\to0\), put

\[
\Omega_N(R_N)=\{X\in I^N:\mathfrak L_N(X)<R_N\},
\qquad
Z_N^{\mathrm{loc}}=\int_{\Psi_N(\Omega_N(R_N))}\omega_N.
\tag{28}
\]

The quadratic Gaussian theorem, (23), and (27) imply uniformly

\[
\boxed{\quad
\frac{Z_N^{\mathrm{loc}}}{\mathcal D_N Z_N^{S,R}}
=G_S+o(1),\qquad \inf_{\lambda,\delta}|G_S|>0.
\quad}
\tag{29}
\]

Indeed, on \(\Omega_N\), \(e^{\mathcal R_N}=1+o(1)\) uniformly. The reference phase has modulus one, so deleting its complement costs at most \(\mathbb P^{S,R}(\mathfrak L_N\ge R_N)=O(R_N^{-2})\). The remaining full-reference expectation is exactly the bounded analytic quadratic phase treated in batch 34. The nonzero Gaussian determinant follows from its positive real reference and does not require a small imaginary kernel.

This proves signed noncancellation of the deformed local chain, not only convergence of finitely many Gaussian moments. It also retains the complete physical product and the original moving regulator. The chain in (28) is a local contribution with an actual boundary; it is not silently identified with the entire original core.

## The new fluctuation boundary

The additional boundary in (28) can be controlled at the pressure scale, without a tail large-deviation theorem. Let the exact source, transport, and shear vary smoothly on a finite-length parameter path satisfying the preceding uniform assumptions. Pull the physical contour velocity back through the full coordinate map \(X\mapsto\chi(\Psi_N(X))\), and denote the resulting vector field by \(W_N(X)\).

On \(\mathfrak L_N\le2R\), equations (15)--(16), the scalar inverse, and the nonvanishing transport derivative give

\[
\max_i|(W_N)_i|\le C,
\qquad
|\nabla\mathfrak L_N\cdot W_N|\le CN.
\tag{30}
\]

For the second inequality, differentiate (18) and use Cauchy--Schwarz. Each sum \(\sum_iT_k'(x_i)(W_N)_i\) is at most \(CN\sup_I|T_k'|\), and \(\sum r^{-2k}\sup_I|T_k'|^2<\infty\). This estimate accommodates the order-one motion of the underlying one-particle transport; the collective part itself moves particles by only \(O(R/N)\).

Let \(J_N^{\mathrm{fl}}(r,\lambda)\) be the absolute side current on the fluctuation face \(\mathfrak L_N=r\). The modulus comparison in (25) and the coarea formula imply

\[
\begin{aligned}
\int_R^{2R}\int
\frac{J_N^{\mathrm{fl}}(r,\lambda)}{|\mathcal D_N|Z_N^{S,R}}\,d\lambda\,dr
&\le CN\sup_{\lambda,\delta}
\mathbb P_N^{S,R}(R\le\mathfrak L_N\le2R)\\
&\le \frac{CN}{R^2},
\end{aligned}
\tag{31}
\]

provided \(R^3/N\) remains bounded. The parameter interval length is absorbed into \(C\). Therefore, for every sufficiently large \(N\), there is a common regular radius \(r_N\in[R,2R]\) such that

\[
\boxed{\quad
\int\frac{J_N^{\mathrm{fl}}(r_N,\lambda)}{|Z_N^{\mathrm{loc}}(\lambda)|}\,d\lambda
\le\frac{CN}{R^3}.
\quad}
\tag{32}
\]

The radius is chosen once for the whole parameter path, by Fubini and averaging; it is not chosen separately at every parameter. Almost every radius is a valid coarea level. The uniform lower bound in (29) converts (31) to (32).

Although (32) need not tend to zero as an unnormalized current, it is \(o(N^2)\), which is precisely the scale needed for normalized pressure transport. No claim of exponentially small fluctuation-boundary current is made.

## Ordinary endpoint face and pressure transport

At the outer box faces \(x_i=\pm A\), equation (25) bounds the absolute pullback density by a fixed multiple of its positive reference density on \(\Omega_N(r_N)\). Equation (30) bounds the velocity factor. Removing the fluctuation restriction only increases the positive endpoint integral. The [exact dilation Ward identity](finite-beta-core-endpoint-ward-34.md), applied to the regular reference (26), therefore gives

\[
\int\frac{J_N^{\mathrm{end}}(\lambda)}{|Z_N^{\mathrm{loc}}(\lambda)|}\,d\lambda
\le CN.
\tag{33}
\]

There is no spacing boundary term: (17) preserves the ordinary collision square. Divisor clearance excludes any pole current. Together, (32)--(33) prove

\[
\boxed{\quad
\int\frac{J_N^{\mathrm{fl}}+J_N^{\mathrm{end}}}{N^2|Z_N^{\mathrm{loc}}|}\,d\lambda
\le \frac CN+\frac C{NR^3}\longrightarrow0.
\quad}
\tag{34}
\]

The signed core is nonzero by (29), so its logarithm can be followed along the parameter interval. On the fluctuation region, any fixed analytic physical statistic has empirical mean equal to its equilibrium mean up to \(O(R/N)\); the collective displacement gives the same order. The signed estimate follows by the modulus comparison and (29). The exact chain rule for a varying integrand and a moving contour, with all side currents retained, then transports \(N^{-2}\log Z_N^{\mathrm{loc}}\) by the equilibrium envelope, with integrated error

\[
O(R/N)+O(N^{-1})+O((NR^3)^{-1})=o(1).
\tag{35}
\]

For example, with fixed fugacities and first head \(2Ng\cos\theta\), the physical Gaussian penalty remains \(-g^2/c_1\), and

\[
\frac d{d\lambda}
\left[N^{-2}\log Z_N^{\mathrm{loc}}-\frac{g^2}{c_1}\right]
=2g'(\lambda)\left(\mu_1(\lambda)-\frac{g(\lambda)}{c_1}\right)
+o(1)
\tag{36}
\]

in the integrated sense above. Pair-bath or regulator changes add their exact equilibrium pair derivative in the same way. No first-mode stationary value has been substituted. Choosing \(R=N^{1/4}\) satisfies every stated restriction; the action remainder is \(O(N^{-1/4})\) and the pressure error in (35) is \(O(N^{-3/4})\), apart from the nonquantitative threshold in the uniform central-limit input.

## Activation at the certified core

The collective contour can be connected to the original stable local core without introducing a new real instability. At a point with \(H_R=\operatorname{Re}H>0\), consider the partial shear \(S_t=I+tuv^T\), \(0\le t\le1\). Put

\[
B=(\operatorname{Re}h)^T(\operatorname{Re}C)^{-1}(\operatorname{Re}h),
\quad A_0=\operatorname{Re}(h^TC^{-1}h),
\quad \alpha_0=\operatorname{Re}a-B,\quad \alpha_1=\operatorname{Re}\sigma.
\]

The real Schur complement of \(\operatorname{Re}(S_t^THS_t)\) is exactly

\[
\boxed{\quad
\alpha(t)=(1-t)^2\alpha_0+t(2-t)\alpha_1.
\quad}
\tag{37}
\]

Moreover \(A_0\le B\). To verify this, write \(C=C_R+iC_I\) and \(C^{-1}h=r+is\) with real \(r,s\). Direct expansion gives

\[
B-A_0=s^T(C_R+C_IC_R^{-1}C_I)s\ge0.
\tag{38}
\]

Thus \(\alpha_1\ge\alpha_0>0\), and the whole activation path stays accretive. Completing the real square gives a uniform gap on each compact activation path. Equations (15)--(35) apply with \(t\) as an additional path parameter.

At the exact batch-36 core, \(H_R\ge0.072I\). Taking, for example, \(v=e_2\), the complementary gap and the Schur real part are both positive by the preceding argument. Analyticity of \(u\) follows from (11), using the already certified complete-kernel neighborhood. The implicit-function family at that core and the original \(\delta_N\) collar give common smaller margins. Consequently this note constructs actual holomorphic collective deformations and signed local-core pressure transport at that established physical conditional source, for all sufficiently large integer ranks. No new numerical certificate is needed for this local instantiation.

At the start with \(S=I\), the omitted fluctuation region is \(O(R^{-2})\) relative to the positive certified core. Its signed integral is bounded by the same quantity, so the new local chain has the certified core's leading pressure. This supplies a concrete initial normalization for later local continuation.

## Sufficient condition at a simple real crossing

The Schur margin needed to cross a simple real instability is automatic when the soft mode couples to a stable mode through the imaginary Hessian. Suppose an exact regular family reaches a point with

\[
H_R\ge0,\qquad \ker H_R=\mathbb Rv,
\qquad C_R\ge\kappa I,
\qquad b=P H_Iv\ne0.
\tag{39}
\]

At this point \(\operatorname{Re}a=0\) and \(\operatorname{Re}h=0\), so \(h=ib\) and

\[
\operatorname{Re}\sigma
=\operatorname{Re}(b^TC^{-1}b)
= (C^{-1}b)^*C_R(C^{-1}b)
\ge\frac{\kappa\|b\|^2}{\|C\|^2}>0.
\tag{40}
\]

Continuity preserves the complementary and Schur gaps on a neighborhood on both sides of the real crossing. If \(v\) has infinitely many coefficients, the analyticity of its eigenvector follows from the smoothing estimate for \(D_R\); alternatively, a sufficiently close finite-support real vector preserves the two strict gaps. The finite-support construction above therefore applies.

Starting on the real-stable side, activate the shear by (37), then continue the exact regular family through the crossing with the full shear. Equations (25), (29), and (34) provide a genuine finite-rank local contour, its signed noncancellation, and its pressure transport across the barrier. The condition \(b\ne0\) matters: if the imaginary Hessian does not mix the soft direction with the complement, (40) gives no positive real Schur coefficient. A scalar complex rotation may then be needed, and is not supplied by this theorem.

## Reach and remaining gap

The new finite-rank construction fills the missing map, Jacobian, complete-action remainder, and local side-current step behind the batch-37 Gaussian shear. It shows that real-coercivity loss alone does not terminate the complex local saddle contribution. The exact-statistic fiber version in [the companion note](finite-beta-collective-flow-jacobian-38.md) offers an alternative if a constrained disintegration is preferable; the direct map already suffices for the theorem here.

For the benchmark's observed crossing, the complete exact equilibrium continuation and the operator bounds in (39) have not yet been certified. The batch-37 finite blocks suggest the required mixed imaginary coupling and positive Schur margin, but are not substituted for those hypotheses. The construction also needs a fixed noncoincidence-divisor margin, so it does not pass through the later triangular vector-zero wall.

Finally, local contour pressure transport is distinct from a signed asymptotic for the original full integral. At later source values the complement of \(\Omega_N(r_N)\) on the original product contour cannot be discarded by the initial positive-gas tail bound: that original comparison becomes unstable. The construction instead transports the specified local chain with all its own boundary current controlled. Identifying its coefficient in the physical cycle, estimating every complementary current, and reaching an outer stationary source remain separate obligations. No entropy equality or counterexample follows from this local crossing theorem.
