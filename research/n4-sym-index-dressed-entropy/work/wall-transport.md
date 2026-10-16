# Mass transport for a semilinear wall insertion

Date: 2026-10-17. The linear-times-periodic remainder can be controlled without removing the light hyperbolic gamma factor. A trace-preserving integration-by-parts identity transfers its nonperiodic part to a common mass derivative. Its all-orders evolution has a finite-dimensional realization on the signed virtual alphabet of [wall-symbol.md](wall-symbol.md): the \(N\) roots of the rank polynomial have weight \(+1\), and one additional letter has weight \(-1\). This gives an \(\exp[O(N\epsilon)]\) upper bound for the specified completed wall core at fixed sufficiently small Fourier norm \(\epsilon\). No positive measure, separated roots, or lower bound is used.

The argument takes the periodic insertion identity and magnetic contour estimate in [wall-insertion.md](wall-insertion.md) and [wall-symbol.md](wall-symbol.md), and the convergent completed electric contour in [wall-contour.md](wall-contour.md), as inputs. It does not estimate the difference between that completion and the compact core.

## Analytic setup

Put \(n=N-1\), \(K=N-3/2\), and \(\Gamma_h(z)=\Gamma_h(z;i,i)\). The unnormalized trace functional is

\[
\mathcal I_\mu[F]=\frac1{n!}\int_{\Gamma_{n,a,b}}
e^{-\pi iK\sum_i x_i^2}D_n(x)^2
\prod_i\Gamma_h(x_i+\mu)^3 F(x)\,d_{H_n}x,
\qquad \sum_i x_i=0.
\tag{1}
\]

The induced-measure normalization can be replaced consistently by the delta-function normalization of the cited duality. Only ratios of (1) occur below. Set \(z_i=e^{2\pi x_i}\), \(p_m=\sum_i z_i^m\), and always keep \(p_0=n\) separate from the nonzero modes.

The admissible semilinear insertion is

\[
R_B(x)=\sum_i x_iB_i(z;\mu),\qquad
B_i=b(z_i;p,\mu)-\frac1n\sum_j b(z_j;p,\mu),
\tag{2}
\]

where the initial covariant kernel has the form

\[
\begin{aligned}
b(z;p,\mu)=\sum_{m\ge1}\bigl[
&b_m^+(\mu)z^m+b_m^-(\mu)z^{-m}\\
&+c_m^+(\mu)z^m p_{-m}
+c_m^-(\mu)z^{-m}p_m\bigr].
\end{aligned}
\tag{3}
\]

The coefficients may depend on \(N\). They must be holomorphic on a fixed, slightly enlarged complex mass neighborhood and have a uniformly small weighted Fourier norm there. More precisely, choose sufficiently separated fixed annular radii containing the magnetic root annulus and the mass parameters used below. It suffices that, for the largest required radius \(R\),

\[
\sum_{m\ge1}(1+m)^4R^m
\bigl(|b_m^+|+|b_m^-|+|c_m^+|+|c_m^-|\bigr)
\le\epsilon.
\tag{4}
\]

The precise radius is inessential: increasing it by a fixed factor absorbs all the finite numbers of Fourier derivatives and nested annuli in the proof. Independently, the same series must converge on the larger electric strip in (1), and its electric bound must satisfy the strict slope margin in [wall-contour.md, equation (25)](wall-contour.md). For the physical modular remainder these are two compatible uses of its spare Fourier strip. The pair kernel is \(c_m^+=-c_m^-\), up to the stated factor of \(i\); the external light and heavy corrections supply the two one-body terms. Projection to zero sum in (2) changes no insertion on the trace hyperplane.

The periodic test expression \(F(p,\mu)\) is holomorphic and bounded on a slightly enlarged independent-power-sum ball

\[
|p_m|\le M D^{|m|}\quad(m\ne0),\qquad p_0=n,
\tag{5}
\]

with fixed \(M,D\), chosen to contain the magnetic virtual alphabet with room to spare. We use a chosen normally convergent power-sum expression, as in [wall-symbol.md](wall-symbol.md). A representative need not have a pointwise interpretation as \(n\) positive letters after the virtual substitution. For its actual electric integral, this expression must separately define a holomorphic periodic function on the enlarged electric annulus, with the same polynomial approximants converging there. The bound uses only its norm on (5), denoted by \(\|F\|_{\mathrm{ps}}\). The physical periodic exponential satisfies both requirements.

Under these hypotheses, for sufficiently small \(\epsilon\) and all sufficiently large \(N\),

\[
\boxed{
\left|\frac{\mathcal I_\mu[e^{R_B}F]}{\mathcal I_\mu[1]}\right|
\le C\,e^{C N\epsilon}\|F\|_{\mathrm{ps}}.
}
\tag{6}
\]

Constants may depend on the fixed mass neighborhood, annular margins, and completed contour, but not on \(N\). Initially (6) is proved in an open strict positive-real-mass subdomain. The continuation to the wall \(\operatorname{Re}\mu=0\) is explained below; it does not assume a rank-uniform electric contour for negative \(\operatorname{Re}\mu\).

## Exact divided-difference identity

From the logarithmic derivative in [wall-duality.md](wall-duality.md),

\[
\partial_x\log\Gamma_h(x+\mu)
=-i\pi(x+\mu-i)\coth\pi(x+\mu).
\tag{7}
\]

Write

\[
a_\mu=e^{-2\pi\mu},\qquad
z_c=a_\mu(1-3/N),\qquad
C_0=-2\pi iK,
\]
\[
H_i=-3\pi i\frac{z_i+a_\mu}{z_i-a_\mu},\qquad
C_i=C_0+H_i
=-2\pi iN\frac{z_i-z_c}{z_i-a_\mu}.
\tag{8}
\]

The point \(z_c\) is the critical point of the one-body Bethe multiplier. Direct division by \(C_i\) would introduce a pole approaching the gamma divisor at distance \(O(N^{-1})\). Instead define

\[
\begin{aligned}
B_*&=b(z_c;p,\mu)-\frac1n\sum_jb(z_j;p,\mu),\\
d(z;p,\mu)&=-\frac{z-a_\mu}{2\pi iN}
\frac{b(z;p,\mu)-b(z_c;p,\mu)}{z-z_c},\\
d_i&=d(z_i;p,\mu),\qquad
u=\frac1n\sum_i d_i,\qquad v_i=d_i-u,\\
\lambda&=B_*+C_0u.
\end{aligned}
\tag{9}
\]

The divided difference is holomorphic at \(z=z_c\). It is holomorphic on a fixed annulus, with no shrinking excluded disk. Moreover \(d(a_\mu)=0\), \(\sum_i v_i=0\), and the exact coefficient identity is

\[
\boxed{B_i=C_i v_i+uH_i+\lambda.}
\tag{10}
\]

Thus the common mass derivative supplies precisely the additional direction needed to make division regular while preserving the trace. The common \(\lambda\) disappears after multiplication by \(x_i\) and summation.

Let \(V_i=\partial_{x_i}\log D_n^2\). Define the periodic scalar

\[
S_b=\operatorname{div}_{H_n}v+\partial_\mu u
-n(\mu-i)\lambda+\sum_i v_iV_i.
\tag{11}
\]

Although \(V_i\) has apparent collision poles, their contraction in (11) is holomorphic: equivariance makes \(v_i-v_j\) divisible by \(z_i-z_j\). No gamma denominator remains in (11). Indeed,

\[
\sum_i d_iH_i=\sum_i(B_i-B_*-C_0d_i)=-n\lambda.
\tag{12}
\]

Integration by parts on the pole-safe trace contour now gives, for a periodic test expression \(F\),

\[
\boxed{
\mathcal I_\mu[R_BF]
=\partial_\mu\mathcal I_\mu[uF]
+\mathcal I_\mu[-v\cdot\nabla_xF-u\partial_\mu F-S_bF].
}
\tag{13}
\]

To check every term, the logarithmic derivatives of the electric density obey

\[
v\cdot\nabla_x\log W+u\partial_\mu\log W
=R_B+(\mu-i)\sum_i d_iH_i+\sum_i v_iV_i.
\]

Integrating the first derivative and taking the second derivative outside the integral proves (13). Since \(v\) is tangent to the trace hyperplane, its ambient divergence equals its trace divergence. Exponential tail decay kills the boundary term. This is holomorphic integration by parts; the vector field need not be tangent to the chosen real parametrization of the cycle.

## Symbol bound and closure

For a Laurent kernel \(f(z;p)=\sum_k f_k(p)z^k\), introduce the contraction

\[
\mathcal E_n[f]=n f_0+\sum_{k\ne0}f_kp_k.
\tag{14}
\]

For an actual \(n\)-letter alphabet this is \(\sum_i f(z_i;p)\). The formula also specifies the polynomial expression used on a virtual alphabet. Equations (9) are therefore \(u=\mathcal E_n[d]/n\) and \(B_*=b(z_c)-\mathcal E_n[b]/n\).

The divided-difference operation is bounded on the same closed Laurent annulus when \(z_c\) stays a fixed distance from its two boundary circles. After removing the singularity at \(z_c\), the maximum principle bounds its supremum by \(2\|b\|/\operatorname{dist}(z_c,\partial\mathcal A)\). A fixed inner annulus gives the corresponding Laurent coefficient bound. Equivalently, expand \((z^k-z_c^k)/(z-z_c)\) as a finite geometric sum for positive and negative \(k\). Thus its repeated use does not cause an iterated strip loss. On the power-sum ball (5), the following estimates are uniform in rank:

\[
\|d\|+|u|\le C\|b\|/N,\qquad
|B_*|+|\lambda|\le C\|b\|,
\qquad |S_b|\le CN\|b\|.
\tag{15}
\]

Here \(\|b\|\) is the analytic kernel norm on a slightly enlarged ball and annulus; for (3) it is \(O(\epsilon)\). Cauchy estimates on fixed enlarged domains control the derivatives in (11). The only large constant contraction is \(p_0=n\), which is compensated by the factor \(1/N\) in \(d\), except for the explicitly allowed term \(n\lambda\).

For completeness, the two differential terms have explicit power-sum expressions. The power-sum velocity is

\[
\mathcal V_m(b)=2\pi m\bigl(\mathcal E_n[z^m d]-up_m\bigr),
\qquad v\cdot\nabla_xF=\sum_{m\ne0}\mathcal V_m(b)\partial_{p_m}F.
\tag{16}
\]

The divergence is

\[
\operatorname{div}v
=2\pi\mathcal E_n[z\partial_zd]
+2\pi\sum_{m\ne0}m\mathcal E_n[z^m\partial_{p_m}d]
-2\pi\sum_{m\ne0}mp_m\partial_{p_m}u.
\tag{17}
\]

If \(d=\sum_kd_kz^k\), the Vandermonde term is

\[
\sum_i v_iV_i
=2\pi\sum_{k\ne0}\operatorname{sgn}(k)d_k
\left[(n-|k|)p_k+
\sum_{j=1}^{|k|-1}p_{\operatorname{sgn}(k)j}
p_{k-\operatorname{sgn}(k)j}\right].
\tag{18}
\]

This follows by summing \((z_i^k-z_j^k)(z_i+z_j)/(z_i-z_j)\) over unordered pairs. Equations (14)–(18) remain analytic at collisions and give the bounds in (15) on a slightly smaller power-sum ball. They also show that all operations remain in the algebra of analytic covariant kernels \(b(z;p,\mu)\), followed by subtraction of their mean.

## All-orders evolution

Keep the original kernel \(b\) fixed. For another covariant kernel \(c\), let \(u_c,v_c,S_c\) be the constructions (9)–(11) made from \(c\). Define \(\mathscr L_b c\) to be the zero-sum covariant field

\[
(\mathscr L_b c)_i
=v_c\cdot\nabla_x B_i+u_c\partial_\mu B_i.
\tag{19}
\]

A kernel representative for (19), before subtracting its mean, is

\[
2\pi z\bigl(d_c(z)-u_c\bigr)\partial_zb
+\sum_{m\ne0}\mathcal V_m(c)\partial_{p_m}b
+u_c\partial_\mu b.
\tag{20}
\]

The derivatives in (20) act on the fixed source \(b\), not on \(c\). To make its operator bound explicit, take the kernel annulus radius \(R_z\) larger than the power-sum radius \(D\). Cauchy coefficients and (14) give

\[
|\mathcal V_m(c)|\le C|m|\|c\|
\left[R_z^{-|m|}+\frac{D^{|m|}}N\right].
\]

The first term is the exceptional contraction with \(p_0=n\). Contracting this estimate with the fixed Fourier coefficients in \(\partial_{p_m}b\), whose norm is controlled at a radius larger than \(R_zD\), gives a convergent sum. The other terms in (20) are bounded in the same fixed kernel space. The Fourier margin in (4), the divided-difference bound, and the linear power-sum dependence of the source therefore imply

\[
\|\mathscr L_b c\|\le C\epsilon\|c\|.
\tag{21}
\]

The same operator acts on general analytic kernel representatives generated by its iteration. The bound is on a fixed power-sum ball with a fixed larger analytic domain available for the source; it does not incur a new domain loss for each Neumann iterate. Only after constructing the resolvent do we shrink the mass and power-sum domains once to estimate the derivatives of \(c_t\) in \(S_{c_t}\). For the infinite derivative sums in (17), a larger power-sum radius before this final shrink supplies a summable geometric factor. Consequently, for \(C\epsilon<1/4\),

\[
c_t=(I+t\mathscr L_b)^{-1}b,
\qquad \|c_t\|\le2C\epsilon,
\tag{22}
\]

is holomorphic for \(t\) in a neighborhood of \([0,1]\). The covariant interpretation of (22) is \(C_t+t\mathscr L_b C_t=B\); a constant kernel representative is immaterial.

Define \(J_t(F)=\mathcal I_\mu[e^{tR_B}F]\). Initially work coefficientwise in \(t\), or on a sufficiently small fixed-rank neighborhood of \(t=0\), and apply (13), with kernel \(c_t\), to \(e^{tR_B}F\). Differentiating the exponential creates

\[
v_{c_t}\cdot\nabla_xR_B+u_{c_t}\partial_\mu R_B
=\sum_i v_{c_t,i}B_i+\sum_i x_i(\mathscr L_b c_t)_i.
\]

Equation (22) therefore gives the exact closed evolution

\[
\boxed{
\partial_tJ_t(F)=\partial_\mu J_t(u_tF)
+J_t[-v_t\cdot\nabla_xF-u_t\partial_\mu F-G_tF],
}
\tag{23}
\]
\[
u_t=u_{c_t},\quad v_t=v_{c_t},\qquad
G_t=S_{c_t}+t\mathcal E_n[(d_{c_t}-u_{c_t})B].
\tag{24}
\]

The last contraction is independent of the representative used for the zero-sum \(B\). On the power-sum domain,

\[
|u_t|\le C\epsilon/N,\qquad
|d_{c_t}|\le C\epsilon/N,\qquad
|G_t|\le CN\epsilon.
\tag{25}
\]

This is an exact formal evolution of signed functionals, and an analytic evolution on the bounded symbol domain. The original electric contour has power sums of size \(O(N)\); no claim is made that the resolvent (22) converges there for every \(t\in[0,1]\). At each fixed rank it does converge on an initial neighborhood of zero, which is enough for the equality argument below. Analytic continuation in \(t\), applied to the original integral and the constructed magnetic candidate, replaces any unproved global electric transport. At no stage is the electric density replaced by its modulus.

## Virtual-alphabet characteristic

The initial functional is, by the exact inserted trace duality,

\[
J_0(F;\mu)=\mathcal C_N(\mu)
\int_{\Gamma_m}M_{N,\mu}(y)
F(p^{(0)}(\mu,y),\mu)\,dy,
\tag{26}
\]

where \(\mathcal C_N\) is the explicit contact factor, \(M\) is the magnetic density in [wall-symbol.md](wall-symbol.md), and

\[
p_m^{(0)}=\sum_{\ell=1}^N\zeta_\ell^m-v^m,
\quad v=e^{2\pi y},\qquad
\zeta_\ell\text{ are all roots of }
z^{N-3}(z-a_\mu)^3-(-1)^{N+1}v.
\tag{27}
\]

The extra letter \(v\) is independent of those roots. Give the roots weight \(+1\) and the extra letter weight \(-1\), so the total weight is \(n\). Evolve these \(N+1\) letters and the common mass by

\[
\dot\mu_t=-u_t(\mu_t,p(t)),\qquad
\dot z_{\ell,t}=-2\pi z_{\ell,t}
\bigl[d_{c_t}(z_{\ell,t};p(t),\mu_t)-u_t\bigr],
\tag{28}
\]
\[
p_m(t)=\sum_{\ell=1}^{N}z_{\ell,t}^m-z_{0,t}^m,
\qquad z_{0,0}=v.
\]

The moment equation from (28) is exactly \(\dot p_m=-\mathcal V_m(c_t)\), because the weighted sum of a Laurent kernel is (14). Thus (28), with scalar weight \(\exp[-\int_0^tG_sds]\), is the characteristic form of (23), including its common-mass derivative. The signed product of the initial letters is one, since the product of the \(N\) roots in (27) is \(v\); it remains one under the flow because the signed sum of \(d-u\) is zero.

This representation supplies a simple uniform existence estimate. The initial letters lie in a fixed annulus. The low-mode identities and the high-mode bound of [wall-symbol.md](wall-symbol.md) put \(p^{(0)}\) in a fixed independent-power-sum ball: enlarging its radius from \(C\) to \(2C\) absorbs the factor \(N+1\) in modes \(m\ge N-3\). By (25), each letter moves only \(O(\epsilon/N)\) in its logarithmic coordinate. As long as the moments stay in the larger ball,

\[
|p_{\pm m}(t)-p_{\pm m}(0)|
\le C\epsilon m C_1^m,
\tag{29}
\]

for a fixed slightly larger letter annulus \(C_1\). Choose a further moment radius \(D>C_1\); then \(\sup_m m(C_1/D)^m<\infty\). For sufficiently small \(\epsilon\), (29) closes the bootstrap inside the chosen ball. This avoids a mode-dependent time of existence or a loss proportional to the number of letters. It uses their signs in the initial moment bound, but does not require positive weights.

The flow and its symmetric functions depend holomorphically on \(\mu\) and \(v\), including at collisions of the roots in (27). One can first label simple roots locally; permutation symmetry and uniqueness of the identical letter equations extend their symmetric functions across collisions. Equivalently, their symmetric holomorphic dependence follows from contour-integral expressions for sums of holomorphic functions of the initial roots. No inverse root separation appears.

Fix a target mass \(\mu\). The map from initial mass \(\mu_0\) to \(\mu_t(\mu_0,y)\) obeys

\[
\mu_t=\mu_0+O(\epsilon/N),\qquad
\partial_{\mu_0}\mu_t=1+O(\epsilon/N).
\tag{30}
\]

The derivative estimate follows from Cauchy estimates on fixed enlarged mass and moment domains, or from the variational equations of (28). The initial symmetric moments have uniform mass derivatives on these domains. Hence \(\mu_0=\mu_0(t,\mu,y)\) is uniquely defined near \(\mu\), uniformly on the bounded magnetic annulus. The characteristic solution at fixed final mass is

\[
\boxed{
J_t(F;\mu)=
\int_{\Gamma_m}
\frac{\mathcal C_N(\mu_0)M_{N,\mu_0}(y)}
{\partial_{\mu_0}\mu_t}
\exp\left[-\int_0^tG_s(\mu_s,p(s))\,ds\right]
F(p(t),\mu)\,dy.
}
\tag{31}
\]

The Jacobian in (31) comes only from the common mass coordinate. The moment coordinates carry point-evaluation functionals, whose pushforward introduces no further Jacobian. Formula (31) keeps the complex contact factor, the light gamma determinant, and the scalar weight with their phases.

## Equality and bound

Here is a way to establish (31) without assuming the desired bounded functional norm in advance. Begin with a finite Fourier source (3) and polynomial \(F\), in an open mass domain with strictly positive real part. The completed electric integral is holomorphic in \(t\) on a neighborhood of the segment \([0,1]\), by the strict tail slope margin. At each fixed Taylor order in \(t\), (22)–(24) express the coefficient through finitely many periodic Laurent insertions and common-mass derivatives of lower-order coefficients. The initial coefficient is exactly (26). Thus the Ward identity determines the Taylor coefficients uniquely, and the characteristic expression has those same coefficients. The identity theorem gives (31) throughout the segment.

For a normally convergent source, pass from its finite Fourier approximations at fixed rank. The strict electric slope margin gives a common integrable majorant; the analytic kernel bounds and the flow estimates give uniform convergence on the magnetic side. Periodic analytic test expressions follow by polynomial approximation on enlarged domains. This order of operations does not use a truncation error as a relative lower bound.

To bound (31), the scalar characteristic weight costs at most \(e^{CN\epsilon}\), and its mass Jacobian is bounded. The explicit contact factor has logarithmic mass derivative \(O(N)\). Choose the common magnetic contour to avoid both poles and zeros of its gamma factor on the enlarged mass neighborhood. This is possible explicitly: take its vertical tails at real parts \(\pm A_0\), with \(A_0>\sup|\operatorname{Re}\mu|\), and choose the central ray angle \(\theta>0\) sufficiently small that \(|\operatorname{Re}\mu|\tan\theta<1-\operatorname{Im}\mu\) throughout that neighborhood. Poles \(y=i-\mu+im\) lie above the positive central ray and to the left of its upper tail. Zeros \(y=-\mu-i(1+m)\) lie below the negative central ray and to the right of its lower tail. Strict margins persist under the displacement (30).

On this contour the light gamma logarithmic derivative is \(O(1+|y|)\); its denominator is separated from zero on each fundamental strip of either tail, and the central portion is compact and pole- and zero-free. Consequently (30) gives

\[
\left|
\frac{\mathcal C_N(\mu_0)M_{N,\mu_0}(y)}
{\mathcal C_N(\mu)M_{N,\mu}(y)}\right|
\le \exp\left[C\epsilon+C\epsilon|y|/N\right].
\tag{32}
\]

The possible imaginary-periodic continuation of the gamma is already included in this logarithmic-derivative estimate. The magnetic Gaussian controls the extra tail weight in (32). The absolute magnetic integral is \(O(N^{-1/2})\), while its uninserted signed integral is bounded below by \(cN^{-1/2}\), uniformly on the chosen mass neighborhood. These are the initial rank-one estimates, not a positivity assertion about the deformed integral. Inserting (25), (30), and (32) into (31) proves (6).

The fixed complex mass neighborhood used on the magnetic side can include a neighborhood of \(\mu=ir\), \(r_0\le r\le r_1<1\). The magnetic poles \(y=i-\mu+im\) remain on the same side of the chosen central ray and vertical tail for a sufficiently small fixed neighborhood, and \(\Gamma_h(i-\mu)\) stays nonzero. Hence the candidate (31) and its bound extend uniformly to that neighborhood.

The actual completed electric cycle need not admit the same uniform neighborhood. For each fixed rank it has a positive pole gap of order at least \(1/N\) at the wall and therefore a possibly rank-dependent holomorphic neighborhood, with the semilinear slope margin intact. Equality has already been proved on the connected positive-real-mass side. Fixed-rank analytic continuation through these neighborhoods identifies the candidate with the actual completed integral at the wall. The uniform bound is inherited from the magnetic candidate; it is not obtained by imposing a fixed-width electric deformation across the pole ladder.

## Consequence for the modular remainder

Let the periodic part have the power-sum form in [wall-symbol.md, equation (18)](wall-symbol.md), with retained scalar \(c_N\), and let \(\eta\) bound its nonconstant kernel on the enlarged ball used above. Then

\[
\|e^{A-c_N}\|_{\mathrm{ps}}\le e^{C\eta}.
\]

For the exact completed modular correction, (6) therefore gives

\[
\boxed{
\left|\frac{\mathcal I_\mu[e^{A+R_B}]}{\mathcal I_\mu[1]}\right|
\le C\exp\left[\operatorname{Re}c_N+CN\epsilon+C\eta\right].
}
\tag{33}
\]

The physical Fourier norms are exponentially small at fixed sufficiently small \(\beta\), while \(c_N=O(N\epsilon_\beta)\). Combining (33) with the completed pure-core \(\log|\mathcal I_\mu[1]|=O(N)\) estimate gives \(\log|\mathcal I_\mu[e^{A+R_B}]|\le O_\beta(N)\). It is an upper estimate for the specified completed core. The transported magnetic integrand may still cancel, so no nonvanishing or lower estimate is asserted.

The obstruction to a fixed-mass periodic coordinate change remains valid; see [wall-gamma-transport.md](wall-gamma-transport.md). The common mass derivative and its signed virtual-alphabet characteristic supply the additional direction that that restricted coordinate change lacks. The compact exterior, any wall residue contribution outside this completion, and the full-index entropy remain separate tasks.

## Conditional extension to a minor

The symbolic construction has a useful uniform extension. Keep the same bare level \(K=N-3/2\), but let the electric rank be \(m=N-h\), where \(1\le h\le\kappa N\) and \(\kappa<1\) is fixed. Replace \(n\) by \(m\) in the mean, divergence, and contraction formulas; keep \(N\), \(C_0\), and \(z_c\) unchanged. Suppose an inserted duality provides a virtual alphabet with \(N\) positive letters and \(h\) negative letters, with nonzero moments bounded by \(ChD^{|k|}\) on its magnetic domain. Then the source kernel has size \(O(h\epsilon)\), but the resolvent operator still satisfies

\[
\|\mathscr L_b c\|\le C_\kappa\epsilon\|c\|.
\tag{34}
\]

Indeed its explicit-coordinate term costs \((h\epsilon)\|c\|/N\), while the moment-derivative term uses the refined velocity estimate \(\|\mathcal V_k(c)\|\le C_\kappa |k|\|c\|[R_z^{-|k|}+(h/N)D^{|k|}]\) and differentiates the original kernel, which is only linear in the moments. It does not cost \(h\epsilon\|c\|\). Thus the same smallness threshold is independent of \(h\le\kappa N\).

On the resulting flow,

\[
|d|+|u|\le C_\kappa h\epsilon/N,\qquad
|\Delta p_k|\le C_\kappa h\epsilon |k|C_1^{|k|},
\qquad |G_t|\le C_\kappa Nh\epsilon.
\tag{35}
\]

The relative moment-ball change remains \(O(\epsilon)\). These are proved symbolic and characteristic estimates. A completed minor integral bound additionally requires the corresponding exact inserted duality and an absolute magnetic-contour estimate, stable under the common mass displacement \(O(h\epsilon/N)\). No estimate for that higher-rank magnetic contour is assumed here, so (34)–(35) alone are not stated as a minor-integral theorem.
