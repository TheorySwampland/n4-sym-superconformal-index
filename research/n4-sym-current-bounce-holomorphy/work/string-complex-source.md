# Complex current momentum in an arbitrary-valence matter vertex

The free-matter estimate in [the background valence calculation](string-background-valence.md) extends to complex momenta on two distinguished current legs. On a thick genus-zero hyperbolic vertex with \(n\) punctures, the logarithmic energy of their opposite imaginary charges is at most \(C_Ln\). An exact closed-string Gaussian calculation then preserves all real Euclidean momentum damping and bounds the additional factor by \(\exp(C_{L,t}n\alpha'|\eta|^2)\), where the two imaginary momenta are \(\pm\eta\).

The linear dependence on valence is necessary in this pointwise positive matter norm: a chain of thick hyperbolic pairs of pants gives a matching lower bound, already in the zero-oscillator coefficient. Consequently the matter/WP background radius survives a logarithmic complex-frequency slice, but this absolute Taylor-series criterion supplies only a finite frequency window at each fixed coupling. It is not an all-frequency continuation theorem. The full ghost/PCO measure and the curved-background source map remain separate.

## Setup

Use the genus-zero hyperbolic vertex of boundary length

\[
0<L\leq2\operatorname{arsinh}1,
\]

with every essential closed geodesic of length at least \(L\). These are the geometric hypotheses of [Costello–Zwiebach, sections 3.2 and 4.1](https://arxiv.org/html/1909.00033). The surface has \(n\) geodesic boundary components and area \(2\pi(n-2)\). The letter \(n\) in this note denotes valence, not a Matsubara index.

Its disjoint boundary collars have width

\[
\rho_c=\operatorname{arsinh}\frac1{\sinh(L/2)}.
\]

As in the preceding note, enlarge every local-coordinate disk through collar depth \(\rho_0=\rho_c/2\). The original local map is the enlarged map followed by the fixed contraction

\[
q=q_L=e^{-s_L},\qquad
s_L=\frac{2\pi}{L}\int_0^{\rho_0}\operatorname{sech}\rho\,d\rho.
\tag{1}
\]

This is the intrinsic margin of the geometric vertex, not an independently inserted change of string-field coordinates. Choose an oscillator weight \(0<t<s_L\), and set \(u=qe^t<1\).

All target momenta are incoming and neutral. Write

\[
p_i=x_i+iy_i,\qquad
\sum_i x_i=\sum_i y_i=0,
\]

\[
y_1=\eta,\qquad y_2=-\eta,
\qquad y_i=0\quad(i\geq3),
\qquad S_X=\sum_i|x_i|^2.
\tag{2}
\]

The real background momenta may be nonzero. No smallness of those real momenta is required by the matter bound.

## A linear bound for the prescribed charge energy

Let \(\mu_i\) be the unit uniform angular measure on the boundary of the \(i\)-th enlarged coordinate disk, pushed to the punctured sphere. Define

\[
\mathcal R_{ij}=E(\mu_i-\mu_j),
\qquad
E(\mu)=-\iint\log|z-w|\,d\mu(z)d\mu(w).
\tag{3}
\]

Neutrality makes this the conformally invariant Dirichlet energy of the Coulomb potential. The charges are the prescribed uniform coordinate-circle measures. They are not optimized electrode charge densities.

There is a constant depending only on \(L\) such that

\[
\boxed{\mathcal R_{ij}\leq C_L n.}
\tag{4}
\]

Here is an explicit geometric proof. Choose another fixed collar depth \(\rho_1\in(\rho_0,\rho_c)\), and remove collars of depth \(\rho_1\) from the original hyperbolic surface. The remaining core is connected. Choose

\[
0<\delta\ll\min\{L,\rho_1-\rho_0,\rho_c-\rho_1\}.
\]

A maximal \(\delta\)-separated net in the core has at most \(C_Ln\) points. Indeed, its radius-\(\delta/2\) hyperbolic balls are disjoint, embedded, and contained in the original surface; their fixed positive area is bounded against \(2\pi(n-2)\). The embedded-ball property follows by extending the geodesic boundaries to funnels: the resulting complete hyperbolic surface has systole at least \(L\). Balls used below remain a fixed distance from the original boundaries.

Connect net points when their distance is less than \(3\delta\). The graph is connected, by following any path in the core and the covering by net balls. A simple graph path between two chosen collar ports has at most \(C_Ln\) edges. Attach to every net point a smooth unit-integral bump supported in its radius-\(\delta/4\) ball.

For an edge \(v\to w\), solve a Neumann Poisson equation in the embedded radius-\(4\delta\) ball about \(v\), with source equal to the difference of the two unit bumps and zero normal flux. Its gradient transports one unit of charge between the bumps. The Poincaré estimate on this fixed hyperbolic ball gives an \(L^2\) flow energy bounded by a constant depending only on \(L\). Extending the flow by zero causes no boundary divergence because its normal trace is zero.

The balls along a simple graph path have bounded overlap: their centers are distinct points of a separated net. Summing the edge flows therefore costs at most \(C_Ln\), rather than the square of the path length. Their divergences telescope to the two endpoint bumps.

Finally, a fixed collar annulus transports the prescribed uniform circle charge to its endpoint bump. In collar coordinates \(d\rho^2+L^2\cosh^2\rho\,d\theta^2\), a unit uniform radial flux has energy

\[
\int\frac{d\rho}{L\cosh\rho}.
\tag{5}
\]

Localizing its outer endpoint to a bump is a Neumann problem on a fixed collar-plus-ball domain and has another bounded energy cost. No geometry-dependent electrode redistribution is being assumed. The resulting global flow \(V\), extended by zero inside the coordinate disks and unused regions, obeys \(\operatorname{div}V=\mu_i-\mu_j\) and \(\|V\|_2^2\leq C_Ln\).

For the normalization (3), \(\Delta U=-2\pi\mu\) and \(E(\mu)=(2\pi)^{-1}\|\nabla U\|_2^2\). Integration by parts and Cauchy–Schwarz give the Thomson bound

\[
E(\mu)\leq2\pi\|V\|_2^2.
\tag{6}
\]

The two-dimensional flow energy is conformally invariant, so the construction in the hyperbolic core and collars proves (4) for the sphere logarithmic energy. All constants are independent of moduli, the selected ports, and valence.

## Exact complex Gaussian calculation

For one chiral free scalar, use the charged Bargmann block from the preceding note,

\[
F_Q(z)=\exp\left(c_Q+b_Q^Tz+\tfrac12z^TNz\right),
\tag{7}
\]

where \(c_Q\) is quadratic and \(b_Q\) is linear in the neutral charge vector \(Q\). The multipuncture Grunsky estimate gives \(\|N\|\leq1\). For real charges \(Q\), the electrostatic identity is

\[
E_Q+\|z\|^2-2\operatorname{Re}(b_Q^Tz)
-\operatorname{Re}(z^TNz)\geq0,
\qquad E_Q=-2\operatorname{Re}c_Q\geq0.
\tag{8}
\]

We do not continue this inequality to complex charges. Instead, compute the complex Gaussian norm and use (8) only for its real charge components.

At a finite oscillator cutoff write \(z=x+iy\), \(\xi=(x,y)\), and define the real symmetric matrix \(A_u\) by

\[
\xi^TA_u\xi=\|z\|^2-\operatorname{Re}(z^TN_uz),
\qquad N_u=D_uND_u,
\]

where \(D_ue_{im}=u^me_{im}\). Let \(\ell_Q\cdot\xi=\operatorname{Re}(b_{Q,u}^Tz)\), with \(b_{Q,u}=D_ub_Q\). Then

\[
A_u\geq(1-u^2)I.
\tag{9}
\]

For a closed string the antiholomorphic geometric coefficients are conjugates of the holomorphic ones, with the same complex target charges in both sectors. With consistent conjugate logarithm branches, the antiholomorphic norm at \(Q\) equals the holomorphic norm at \(\bar Q\). If \(Q=X+iY\), exact Gaussian integration therefore gives

\[
\begin{aligned}
\|V_{X+iY,q}\|
={}&D_u\,q^{\|X\|^2-\|Y\|^2}\\
&\times\exp\left[
-E_X+\ell_X^TA_u^{-1}\ell_X
+E_Y+\ell_{iY}^TA_u^{-1}\ell_{iY}\right],
\end{aligned}
\tag{10}
\]

where \(D_u=(\det A_u)^{-1/2}\) is the uncharged closed-scalar oscillator norm. The mixed \(XY\) terms cancel between \(Q\) and \(\bar Q\). The zero-mode stub factor uses \(q\), while the oscillator arguments use \(u\); these factors must not be identified.

Apply (8) to \(X\) with oscillator argument \(D_uz\), and add \(\|z\|^2-\|D_uz\|^2\geq0\). Minimizing the resulting real quadratic form gives

\[
\ell_X^TA_u^{-1}\ell_X\leq E_X.
\tag{11}
\]

The same real-charge inequality for \(Y\), evaluated at \(z=\overline{b_Y}/2\), gives \(\|b_Y\|^2\leq2E_Y\), since \(\|N\|\leq1\). Consequently

\[
\ell_{iY}^TA_u^{-1}\ell_{iY}
\leq\frac{u^2}{1-u^2}\|b_Y\|^2
\leq\frac{2u^2}{1-u^2}E_Y.
\tag{12}
\]

Finally \(D_u\leq P(u)^n\), where \(P(u)=\prod_{m\geq1}(1-u^{2m})^{-1}\), by the uncharged Bargmann bound already proved. All these estimates are uniform in the oscillator cutoff. Monotone limits of the squared coefficient sums give

\[
\boxed{
\|V_{X+iY,q}\|
\leq P(u)^n q^{\|X\|^2-\|Y\|^2}
\exp(\kappa_uE_Y),
\qquad \kappa_u=\frac{1+u^2}{1-u^2}.}
\tag{13}
\]

Thus the real-charge damping is retained exactly. Its proof uses Gaussian completion and the two conjugate worldsheet sectors, not an absolute-value analytic continuation of real-momentum positivity.

## The current-source matter estimate

For each of ten target coordinates take \(Q_i^\mu=\sqrt{\alpha'/2}\,p_i^\mu\). Under (2),

\[
\sum_\mu E_{Y^\mu}
=\frac{\alpha'}2|\eta|^2\mathcal R_{12},
\qquad
\sum_{i,\mu}|Y_i^\mu|^2=\alpha'|\eta|^2.
\tag{14}
\]

Combining (4), (13), and the unchanged NS/R positive-matter estimate gives

\[
\boxed{
\begin{aligned}
\|e^{tN_{\rm matter}}V_{{\rm matter}}(p_i)\|
\leq{}&[P(u)^{15}\vartheta_0(u)^5]^n
\exp\left[-\frac{\alpha'}2\log(1/q)S_X\right]\\
&\times\exp\left[
\alpha'\log(1/q)|\eta|^2
+\frac{\kappa_u C_L}2n\alpha'|\eta|^2\right],
\end{aligned}}
\tag{15}
\]

where \(\vartheta_0(u)=\sum_{k\in\mathbb Z}u^{k^2}\). Finite Ramond ground-weight conventions cost at most another fixed factor per leg. In particular, there are constants \(A_{L,t},a_L,b_{L,t}>0\) such that

\[
\boxed{
\|e^{tN_{\rm matter}}V_{{\rm matter}}(p_i)\|
\leq A_{L,t}^n
e^{-a_L\alpha'S_X+b_{L,t}n\alpha'|\eta|^2}.}
\tag{16}
\]

The constants are uniform over the full hyperbolic elementary vertex, including its systolic boundary. The restriction to two nonzero imaginary momenta is substantial. Applying (4) to many independent imaginary charges by pairwise transport would introduce additional charge-sum factors; (16) has not been asserted for a valence-growing complex background profile.

## Why the linear valence cost is necessary

Glue \(n-2\) hyperbolic pairs of pants in a chain, with all cuffs of length \(L\). Its \(n-3\) internal cuffs are separating. A geodesic intersecting any such cuff has length at least the collar lower bound \(2\rho_c\geq L\); a geodesic disjoint from all cuffs is boundary-parallel in a pair of pants. Thus this chain belongs to the allowed systolic vertex boundary. In fact a closed curve crosses a separating cuff at least twice, leaving a strict length margin for every additional geodesic. Slightly increasing the internal cuff lengths therefore gives nearby positive-volume regions with the same estimates, after decreasing the fixed collar width if needed.

Put the positive and negative circle charges on opposite end pants. Every internal cuff separates their total charges, including the filled coordinate disks. A divergence-one transport flow must carry unit net flux through every parallel curve in each internal collar. Zero-charge external disks cannot bypass a separating cuff.

Choose a fixed collar half-width \(\rho_*\in(0,\rho_c)\). Cauchy–Schwarz on a parallel curve of length \(L\cosh\rho\) implies

\[
\int_{\text{curve}}|V|^2ds\geq\frac1{L\cosh\rho}.
\]

The collars are disjoint. Minimizing over all flows therefore gives

\[
\boxed{
\mathcal R_{12}
\geq\frac{4\pi}{L}\arctan(\sinh\rho_*)\,(n-3).}
\tag{17}
\]

The linear order of (4) cannot be replaced by a valence-independent bound.

This lower bound is visible directly in the string coefficient. For purely imaginary momenta \(\pm i\eta\) and zero background momenta, the absolute value of the zero-bosonic-oscillator coefficient is

\[
\exp\left[
\alpha'\log(1/q)|\eta|^2
+\frac{\alpha'}2|\eta|^2\mathcal R_{12}\right].
\tag{18}
\]

Every positive auxiliary bosonic tensor norm is at least this coefficient. Equations (17)–(18) force growth \(e^{c_Ln\alpha'|\eta|^2}\) on the chain. This is an actual free-boson obstruction to a momentum-independent exponential-in-valence majorant. It does not prove divergence of the integrated physical vertex: ghost factors, signed moduli integration, and contractions with specified background states are not bounded below by this bosonic coefficient.

## Background radius and its frequency limit

The WP volume estimate from the preceding note multiplies (16) by at most \(n!C_L^n\). Thus free matter times WP volume has a bound

\[
n!A^n\exp(bn\alpha'|\eta|^2),
\tag{19}
\]

after dropping the beneficial real damping. The actual string top-form is still not identified with this measure times a bounded ghost factor.

If a complete vertex admitted this same type of estimate in a compatible background norm, its two-current action derivative would be absolutely controlled whenever

\[
\boxed{A\|B\|\,e^{b\alpha'|\eta|^2}<1.}
\tag{20}
\]

Indeed, the \(k\)-background term contains \((k+2)!/k!\), and its series is a quadratic polynomial in \(k\) times the geometric factor in (20). There is no extra identical-background factorial.

Let \(R_{\rm AdS}\) be the spacetime curvature radius, distinguish it from the worldsheet length \(L\), and put \(\alpha'=hR_{\rm AdS}^2\). On

\[
R_{\rm AdS}|\eta|\leq A_0\log(1/h),
\]

the new per-leg factor is \(e^{O(h\log^2(1/h))}=1+o(1)\). Hence any strict zero-momentum background-radius margin survives this logarithmic slice.

At fixed \(h>0\), (20) supplies only

\[
R_{\rm AdS}|\eta|
<\left[\frac{\log(1/(A\|B\|))}{bh}\right]^{1/2}.
\tag{21}
\]

For a hypothetical compatible background norm \(\|B_h\|\asymp h^{1/2}\), its sufficient window is of order \(h^{-1/2}\sqrt{\log(1/h)}\). It is not an all-frequency bound. The pants-chain lower bound shows that removing the \(n\alpha'|\eta|^2\) cost from this uniform positive matter norm is impossible. It does not show that (21) is the exact radius of the fully contracted physical background series.

## Consequence for the research target

The previously missing complex-current-momentum estimate is now available for the arbitrary-valence free matter sector on the actual hyperbolic geometry. It retains the real damping and the factorial cancellation needed for a logarithmic-window EFT argument. It also identifies the scale at which this absolute background-series majorant loses its guarantee.

The result still needs the full ghost/PCO measure, the curved RR background module and physical current map described in [the curved-background analysis](curved-background-source.md), and control beyond the finite window if it is to address off-strip continuation. The long-chain growth is a limitation of a positive auxiliary norm strategy, not a physical time singularity or a refutation of the common bounce-neighborhood proposition.
