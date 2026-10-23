# Uniform complex core near a fixed real source

This note proves a local finite-rank noncancellation bound on an open complex neighborhood of one sufficiently large fixed real source. The neighborhood includes leading \(N\phi\) perturbations and a complete analytic pair interaction at order \(N^2\). A uniformly bounded analytic one-body remainder may vary with \(N\). The contour is defined over the entire original fixed core interval, including its endpoints.

The [transport construction](finite-beta-core-transport-constant-32.md) supplies explicit fixed-neighborhood constants. The [access argument](finite-beta-complex-core-access-32.md) separately compares this contour with the original unitary cycle. The present note establishes the local input to that argument; it does not perform the physical Gaussian source average.

## Definition

Let \(\alpha=2\pi/5\), \(\zeta=e^{i\alpha}\), and fix \(0<a\le\alpha/8\), small enough that \(D_{2a}\) lies in the available analytic domain of the leading source and pair interaction. Set \(I=[-a,a]\). Write

\[
 A_q(v)=
 \frac{4\sin^2(v/2)}{v^2}
 \frac{(1-q)^2}{(1-qe^{iv})(1-qe^{-iv})},
 \qquad
 W_q(\theta,\omega)=\log A_q(\theta-\omega),
 \qquad W_q(\theta,\theta)=0.
\tag{1}
\]

The branch is continued from the positive \(A_\zeta\) on \(I-I\). All the factors in (1) are retained. The explicit pole bounds in the transport note give a fixed disk about \(\zeta\) on which this branch is holomorphic on the required spatial neighborhoods.

Fix a real \(g_*>0\), and put

\[
 \phi_*(\theta)=2g_*\cos\theta,\qquad
 \phi=\phi_*+F,\qquad W=W_q+B,
\tag{2}
\]

where \(B\) is symmetric. The perturbation size is

\[
 \delta=\max\left\{
 \|F\|_{D_{2a}},
 \|W-W_\zeta\|_{D_{2a}^2}
 \right\}.
\tag{3}
\]

Both terms in (3) are leading interactions. In particular, \(F\) is multiplied by \(N\), and \(B\) is summed over all pairs.

Let \(\eta_N\) be holomorphic on a fixed neighborhood of \(I\), with a common bound \(H\). It need not converge. For a parametrized core curve \(\Gamma\), define

\[
 Z_N^{\mathrm{reg}}(\Gamma)=
 \int_{\Gamma^N}\Delta(\theta)^2
 \exp\left\{
 N\sum_i\phi(\theta_i)
 +\sum_{i<j}W(\theta_i,\theta_j)
 +\sum_i\eta_N(\theta_i)
 \right\}\prod_i\frac{d\theta_i}{2\pi}.
\tag{4}
\]

The determinant core used in the canonical formula is

\[
 \mathcal J_N(\Gamma)=
 \frac{q^{N(N-1)/2}}{N!(1-q)^{N^2}}\,
 Z_N^{\mathrm{reg}}(\Gamma).
\tag{5}
\]

Multiplication by the nonzero factor in (5) does not affect the signed-to-absolute comparison. For pressure normalization, however, this factor must be retained.

## Fixed transport and margin

Choose \(g_*\) to satisfy the explicit large-source inequalities (39) of the transport note. The real reference equilibrium \(\mu_*\) is even, has two regular soft edges, and has support strictly inside \(I\). Its density factor is nonzero on a fixed complex neighborhood of the whole interval.

The transport note defines positive, \(N\)-independent constants

\[
 \varepsilon_{\mathrm{tr}},\qquad C_\chi,\qquad C_{\chi'},
\tag{6}
\]

from norms of the exact kernel and the fixed \(g_*,a\). For \(\delta<\varepsilon_{\mathrm{tr}}\), it constructs a holomorphic parameter-dependent map \(\chi\) with

\[
 \chi_*\mu_*=\mu_{\phi,W},\qquad
 \|\chi-\mathrm{id}\|\le C_\chi\delta,\qquad
 \|\chi'-1\|\le C_{\chi'}\delta\le\frac12
\tag{7}
\]

on the tube of radius \(a/32\) about the entire \(I\). Its endpoint and density equations, followed by the endpoint-regular cumulative-density inversion, establish (7); no growing-core limit is used.

Choose a fixed \(s>0\) with \(8s<a/32\), small enough that the \(8s\)-tube also lies in the analytic domain of every \(\eta_N\). Reduce the perturbation radius so that \(\chi\) maps the \(4s\)-tube into that domain. Let \(U_j\) be the tube of radius \(js\) about \(I\). Let \(C=\partial U_2\), and set

\[
 d=\operatorname{dist}(C,I)=2s,\qquad
 \Lambda=\frac{\operatorname{length}(C)}{2\pi}
 =\frac{2a}{\pi}+2s.
\tag{8}
\]

The curve used in (4) is the common curve \(\Gamma=\chi(I)\). Its two endpoints move by at most \(C_\chi\delta\). Straight endpoint connectors therefore remain in a fixed local analytic neighborhood.

## Transported action

Pull (4) back to \(I^N\). Define

\[
 \begin{aligned}
 \widetilde\phi(x)&=\phi(\chi(x)),\\
 K(x,y)&=
 2\log\frac{\chi(x)-\chi(y)}{x-y}
 +W(\chi(x),\chi(y)),\\
 r_N(x)&=
 \eta_N(\chi(x))-\frac12W(\chi(x),\chi(x)).
 \end{aligned}
\tag{9}
\]

The Jacobian cancels the diagonal subtraction of the first term in \(K\). Thus the exponent, including the real Vandermonde, is exactly

\[
 2\sum_{i<j}\log|x_i-x_j|
 +N\sum_i\widetilde\phi(x_i)
 +\frac12\sum_{i,j}K(x_i,x_j)
 +\sum_i r_N(x_i).
\tag{10}
\]

The transport construction gives the identity

\[
 \widetilde\phi(x)+\int K(x,y)\,d\mu_*(y)
 =
 \phi_*(x)+\int W_\zeta(x,y)\,d\mu_*(y)
 +c_{\phi,W}.
\tag{11}
\]

Initially this follows on the support by differentiating the equilibrium equation. Both regular sides are analytic on the whole interval neighborhood, so the identity theorem extends it there. Consequently, the real part of (10) has the same leading equilibrium \(\mu_*\), and the same exterior effective-potential difference, as the reference model. Its imaginary first variation is constant on all of \(I\).

Here are fixed constants that make the required smallness explicit. Let \(M_1\) bound each first derivative of \(W_\zeta\) on \(D_{2a}^2\), let \(M_2\) bound \(|w_\zeta''|\) on \(I-I\), and take \(\Phi_1=2g_*e^{2a}\). Put

\[
 \begin{aligned}
 C_K&=1+2M_1C_\chi+4C_{\chi'},\\
 C_\phi&=1+\Phi_1C_\chi,\\
 C_{\mathrm{Hess}}&=(2C_\phi+4C_K)/s^2,\\
 \kappa_0&=2g_*\cos a-2M_2,\qquad
 \kappa=\kappa_0/4.
 \end{aligned}
\tag{12}
\]

After a harmless reduction of the spatial neighborhoods, (7), divided differences, and Cauchy's estimate give

\[
 \|K-W_\zeta\|_{U_4^2}\le C_K\delta,\qquad
 \|\widetilde\phi-\phi_*\|_{U_4}\le C_\phi\delta.
\tag{13}
\]

For \(\delta\le\kappa_0/(2C_{\mathrm{Hess}})\), the Hessian of the negative leading real log density is at least \(N\kappa_0/2\) on each ordered chamber. The logarithmic repulsion contributes a positive Hessian. The pair perturbation is bounded by its row sums, which gives the constant in (12).

There are fixed \(H_0,H_1,H_2<\infty\) such that

\[
 \sup_N\|r_N\|_{U_3}\le H_0,\qquad
 \sup_{N,x\in I}|r_N^{(j)}(x)|\le H_j,\quad j=1,2.
\tag{14}
\]

For example, Cauchy estimates after shrinking the radius in (7) give conservative choices \(H_0=H+1\), \(H_1=4(H+1)/s\), and \(H_2=16(H+1)/s^2\). These choices include the diagonal of \(B\). Require in addition

\[
 \kappa\ge1024(1+H_1)^2.
\tag{15}
\]

This is another fixed lower bound on \(g_*\), compatible with the transport bounds.

## Uniform real correlation estimate

Let \(\mathbb P_N^0\) be the positive measure from the real part of the leading action in (10), with \(r_N\) omitted. Let \(\mathbb P_N\) include \(\Re r_N\). For \(N\ge4H_2/\kappa_0\), every interpolating real tilt \(t\Re r_N\), \(0\le t\le1\), has Hessian at least \(N\kappa\).

The real models meet the analytic, regular one-cut and strict-convexity hypotheses of Borot–Guionnet–Kozlowski. Strict convexity of the equilibrium energy can be made uniform as follows. At the reference point its quadratic form is a logarithmic form plus a smooth compact perturbation. Its fifth-root Fourier expression is nonnegative; a zero vector would have only neutral Fourier modes and hence be invariant under rotation by \(2\pi/5\), impossible for a nonzero distribution supported on \(I\). Compactness therefore gives a positive relative lower bound \(c_*\) against the logarithmic form.

For a concrete perturbation bound, take \(R=1+s/(2a)>1\), whose Bernstein ellipse for \(I\) lies in \(U_2\), and put

\[
 Q_R=\frac{R^{-2}}{(1-R^{-2})^2}.
\tag{16}
\]

The Chebyshev coefficients of an analytic kernel give
\[
 |\nu^{\otimes2}[\Delta K]|
 \le Q_R\|\Delta K\|_{U_2^2}\,Q_{\log}[\nu]
\]
for a real zero-mass signed distribution of finite logarithmic energy, with \(Q_{\log}[\nu]=-2\nu^{\otimes2}[\log|x-y|]\). Thus \(\delta<c_*/(2Q_RC_K)\) preserves uniform equilibrium coercivity. The endpoints, density and exterior gap are already fixed by (11).

Proposition 6.1 and Lemma 6.3 of the real mean-field expansion then yield a constant \(B_0<\infty\) such that

\[
 \sup_{z\in C}
 \left|
 \mathbb E_N^0\sum_i\frac1{z-x_i}
 -N\int\frac{d\mu_*(x)}{z-x}
 \right|
 \le\frac{B_0}{N}.
\tag{17}
\]

The improvement from \(O(1)\) to \(O(N^{-1})\) uses \(\beta=2\). For the full double-sum leading action in (10), integration by parts cancels the Vandermonde diagonal against the test-function derivative. The loop equation has no order-\(N\) forcing. Its \(N^0\) one-point coefficient is therefore in the kernel of the invertible linearized equilibrium operator and is zero. The next remainder in Lemma 6.3 is \(O(N^{-1})\). This argument is made before the bounded tilt \(r_N\). [Primary paper, Sections 5–6](https://arxiv.org/html/1312.6664#S6).

The constant \(B_0\) is uniform on the chosen closed smaller analytic ball. Indeed, restriction from the outer analytic domains to the domains used in the loop equation is compact; all coercivity, inverse-operator, endpoint and analytic-margin bounds stay separated from zero. The fixed-order proof therefore gives one common bound. This is a fixed real-model estimate, not an assumed complex partition theorem.

Set \(\nu_N=\sum_i\delta_{x_i}-N\mu_*\). Brascamp–Lieb and interpolation of the real tilt give, for analytic \(f\),

\[
 \begin{aligned}
 \operatorname{Var}_N\sum_i f(x_i)
 &\le\|f'\|_I^2/\kappa,\\
 \left|
 \mathbb E_N\nu_N[f]-\mathbb E_N^0\nu_N[f]
 \right|
 &\le\|f'\|_I H_1/\kappa .
 \end{aligned}
\tag{18}
\]

For the resolvent on \(C\), (17)–(18) imply

\[
 \mathbb E_N|\nu_N[(z-x)^{-1}]|^2
 \le
 \frac{d^{-4}}{\kappa}
 +\left(\frac{B_0}{N}+\frac{d^{-2}H_1}{\kappa}\right)^2
 \le\frac{5d^{-4}}{\kappa},
\tag{19}
\]

once \(N\ge B_0d^2\sqrt\kappa\). Cauchy's formula also bounds the untilted bias of \(r_N\) by \(\Lambda H_0B_0/N\). No convergence assumption on \(r_N\) has been used.

## Noncancellation radius

Use the holomorphic Schwarz-reflection extensions of

\[
 B_I(x,y)=\Im K(x,y),\qquad b_I(x)=\Im r_N(x).
\tag{20}
\]

Equation (11) cancels the full linear empirical fluctuation in the imaginary leading action. After subtracting a deterministic phase, the remaining real phase is exactly

\[
 \Phi_N=\frac12\nu_N^{\otimes2}[B_I]+\nu_N[b_I].
\tag{21}
\]

Because \(W_\zeta\) is real on \(I^2\), (13) gives \(\|B_I\|_{C^2}\le C_K\delta\). Double Cauchy integration and (19) bound the first term; (17)–(18) bound the second:

\[
 \mathbb E_N|\Phi_N|
 \le
 \frac{5\Lambda^2C_K\delta}{2\kappa d^4}
 +\frac{H_1}{\sqrt\kappa}
 +\frac{H_1^2}{\kappa}
 +\frac{\Lambda H_0B_0}{N}.
\tag{22}
\]

Define the positive, \(N\)-independent radius

\[
 \boxed{
 \varepsilon_{\mathrm{core}}=
 \min\left\{
 \varepsilon_{\mathrm{tr}},
 \frac{s}{4C_\chi},
 \frac1{4C_{\chi'}},
 \frac{\kappa_0}{2C_{\mathrm{Hess}}},
 \frac{c_*}{2Q_RC_K},
 \frac{\kappa d^4}{40\Lambda^2C_K},
 1
 \right\}.}
\tag{23}
\]

Take \(N_0\) larger than the fixed-order threshold for (17) and

\[
 \frac{4H_2}{\kappa_0},\qquad
 B_0d^2\sqrt\kappa,\qquad
 32\Lambda H_0B_0.
\tag{24}
\]

For every \(\delta<\varepsilon_{\mathrm{core}}\) and \(N\ge N_0\), (15) and (22) give \(\mathbb E_N|\Phi_N|<1/4\). Since \(\Phi_N\) is real,

\[
 \left|\mathbb E_Ne^{i\Phi_N}-1\right|
 \le\mathbb E_N|\Phi_N|<\frac14.
\tag{25}
\]

Therefore the concrete local conclusion is

\[
 \boxed{
 |Z_N^{\mathrm{reg}}(\Gamma)|
 \ge\frac34 Z_N^{\mathrm{reg,abs}}(\Gamma)>0,
 \qquad N\ge N_0.}
\tag{26}
\]

The identical signed-to-absolute bound holds for \(\mathcal J_N(\Gamma)\) in (5). It is uniform for all leading source and full pair perturbations in this open complex ball, and for all bounded analytic remainders satisfying the stated common bound.

## Pressure and derivative

Define the finite-rank normalization before the canonical vacuum factor by

\[
 \mathcal Z_N=q^{-N(N-1)/2}\mathcal J_N(\Gamma)
 =\frac{Z_N^{\mathrm{reg}}(\Gamma)}
 {N!(1-q)^{N^2}}.
\tag{27}
\]

Its limiting pressure is

\[
 \begin{aligned}
 P(\phi,W,q)
 ={}&-\Log(1-q)
 +\int\phi(\chi(x))\,d\mu_*(x)\\
 &+\iint\log|x-y|\,d\mu_*(x)d\mu_*(y)
 +\frac12\iint K(x,y)\,d\mu_*(x)d\mu_*(y).
 \end{aligned}
\tag{28}
\]

This expression is holomorphic in the leading source and pair parameters. The singular logarithmic part is a fixed real constant; every parameter-dependent factor in the remaining integrals is holomorphic. The compatible logarithm supplied by (25), together with the uniform real partition expansion, proves locally uniformly

\[
 N^{-2}\log\mathcal Z_N
 =
 P(\phi,W,q)+O\!\left(\frac{\log N}{N}\right).
\tag{29}
\]

The bounded \(\eta_N\) contributes only \(O(N^{-1})\) to this equation and need not converge. When derivatives of the finite-rank functions are discussed, \(\eta_N\) is fixed with respect to the leading parameters, or is itself a locally uniformly bounded holomorphic family.

For a source direction \(f\) and symmetric pair direction \(J\), stationarity gives

\[
 D_\phi P[f]=\mu_{\phi,W}[f],\qquad
 D_WP[J]=\frac12\mu_{\phi,W}^{\otimes2}[J].
\tag{30}
\]

Uniform convergence in (29) and Cauchy's formula give convergence of every fixed parameter derivative on a smaller complex ball. For example, if its distance from the boundary is \(r>0\), the first derivative error is at most \(C\log N/(Nr)\), and mixed second derivative errors are at most \(4C\log N/(Nr^2)\). This establishes the derivative input for an outer Gaussian saddle equation; it does not establish that an outer saddle belongs to this domain.

For the physical collar \(q_N=\zeta e^{-\beta/N^2}\), the fixed pole disk contains \(q_N\) for all sufficiently large \(N\), and the total perturbation in (3) includes the exact \(W_{q_N}-W_\zeta\). The bounds above are uniform there. Replacing \(q_N\) by \(\zeta\) in (28) changes the pressure and its fixed source derivatives by \(O(N^{-2})\). More generally, any \(q_N\to\zeta\) remaining in the fixed local disk has the same local limiting pressure.

The canonical factor is \((q_N;q_N)_N\). On the polynomial collars used in the global argument, its logarithm is \(O(N\log N)\), so it does not alter (28) or source derivative limits. It is nonzero for the physical \(q_N\) inside the unit disk. It has zeros at roots of unity, so no zero-free finite-rank canonical function on a full \(q\)-disk through \(\zeta\) is asserted.

## Interface with the exterior argument

The local result supplies a common injective curve over all of \(I\), endpoint displacement bounded by \(C_\chi\delta\), and the factor \(3/4\) in (26). The leading real source and connector gaps at \(F=B=0\), \(q=\zeta\), persist after reducing this fixed parameter ball. Those are the geometric inputs of the access note.

The weighted Fourier ball in the [leading-source note](finite-beta-leading-source-domain-32.md) maps into (23). It includes independent complex higher Gaussian modes and complete exponentially decaying pair tails. If the available strip has width \(\rho\), choose \(0<a\le\alpha/8\) with \(2a<\rho\), so that \(D_{2a}\) lies inside the strip with positive margin. The transport specialization allows this choice of \(a\). This restriction concerns a fixed analytic neighborhood, not a truncation of the interactions.
