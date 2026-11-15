# Collective derivative of the fixed-length grafted rigging

The actual fixed-length hyperbolic grafting construction has a uniformly controlled infinitesimal rigging map, after retaining its puncture scale mode and quotienting only its phase. The relevant linearized interface problem is coercive with constants independent of the number of ends. The Hopf differential supplying its forcing is controlled by the complete WP norm through the already proved cotangent metric comparison.

The resulting bound is stronger than the separate [canonical cusp calculation](string-cusp-rigging.md): it applies directly to the flat cylinders attached by arclength to the geodesic boundaries of the hyperbolic vertex. No rigging homotopy from the canonical cusp section is needed for this derivative estimate. A fixed additional stub supplies positive oscillator-level slack. The estimate also controls a moving cutoff supported strictly inside the bordered core.

The proof below derives quantitative consequences of the nonconformal Scannell–Wolf linearization and its semi-infinite-end version. Those authors prove the grafting result; the valence-independent norm bounds and oscillator consequence here are additional deductions. A full string-vertex bound remains conditional on the invariant diffuse-hub finite-action and scalar-normalization estimate. Compatibility of that odd hub with the sewing operation remains separate from the even rigging estimate.

## Metric and tangent convention

Let \(S_{0,n}(L)\) be the elementary bordered hyperbolic surface, with every boundary of fixed length \(0<L\leq2\operatorname{arsinh}1\). Attach flat semi-infinite cylinders by arclength. Write

\[
g_T=\rho_T|dz|^2
\]

for the resulting Thurston metric and \(g_*\) for the complete punctured hyperbolic metric in its conformal class. In this note \(\rho_T\) denotes the coefficient of \(|dz|^2\), not its square root. Each end has coordinates

\[
z=x+iy,\qquad x\sim x+L,\qquad y\geq0,
\qquad g_T=|dz|^2.
\tag{1}
\]

The interface circle is \(C_i=\{y=0\}\). The core lies on the negative side of the normal coordinate, and \(\partial_\nu\) is its outward normal derivative.

For a holomorphic quadratic differential \(q\) with the usual simple-pole puncture order, set

\[
G_T(q)=\int_X{|q|^2\over\rho_T}\,dx\,dy,
\qquad
G_*(q)=\int_X{|q|^2\over\rho_*}\,dx\,dy.
\tag{2}
\]

The [grafted metric comparison and holomorphic tail estimate](grafted-metric-comparison.md) imply

\[
G_T(q)\leq G_*(q)\leq C_LG_T(q).
\tag{3}
\]

The first inequality follows from \(g_*\leq g_T\). For the second, use the uniform metric comparison on the hyperbolic core and the positive Fourier orders on the flat ends to bound the complete-metric end norm by the fixed inner collar norm. It is a comparison of cotangent quadratic forms, not an assertion that grafting preserves WP volume.

Start with a real-analytic bordered family \(\sigma_t\) with fixed boundary lengths, and set \(X_t=\operatorname{gr}_\infty(\sigma_t)\). Its image tangent in punctured Teichmüller space is denoted by \(\nu\). No bound on the derivative of this map or its inverse is assumed. The relevant harmonic map has the varying grafted surface as source and the reference grafted surface as target:

\[
F_t:(X_t,g_{T,t})\longrightarrow(X_0,g_{T,0}),\qquad F_0=\mathrm{id}.
\tag{3a}
\]

It is the identity-homotopy-class map with finite reduced energy and the fixed-circumference end normalization. Mondello constructs it by fixing isometric far-end behavior on successively longer truncations and taking the least-energy limit. Use \(F_t\) to identify the source differentiable surface with the reference target. In this harmonic-map marking, the map is the identity, while the source metric and complex structure vary.

Let \(\Phi_t\) be the Hopf differential of \(F_t\) on its source, and \(\mathcal H_t\) its holomorphic energy density. Harmonicity makes \(\Phi_t\) holomorphic; \(\Phi_0=0\), \(\mathcal H_0=1\). The antiholomorphic energy density is quadratic in \(\Phi_t\), so the pullback metric identity to first order is

\[
g_{T,0}=\mathcal H_tg_{T,t}
+\Phi_t\,dz_t^2+\overline{\Phi_t}\,d\bar z_t^2+O(t^2).
\tag{3b}
\]

Consequently, with \(h=\dot{\mathcal H}_0\) and \(\phi=\dot\Phi_0\), Scannell–Wolf equation (4.0.1) gives

\[
\dot g_T=-h g_T-2\operatorname{Re}(\phi\,dz^2).
\tag{4}
\]

Differentiating source holomorphicity gives \(\bar\partial\phi=0\) on \(X_0\), since the term involving the varying Dolbeault operator multiplies \(\Phi_0=0\). The fixed-circumference reduced-energy end condition excludes the constant Fourier term, so \(\phi\) belongs to the simple-pole cotangent space in (2). One can see the required integrability before any uniform estimate: choose the initial bordered marking to be isometric on all flat ends. Its competing map has energy excess of order \(t^2\), supported in the compact core, so the reduced-energy minimizer has finite infinitesimal antiholomorphic energy. A nonzero constant Hopf coefficient on a semi-infinite flat cylinder would give infinite infinitesimal energy and is excluded. This argument establishes the domain; the uniform bound is obtained from the pairing below. The trace term \(-hg_T\) in (4) does not change complex structure. Comparing the remaining tensor with the first-order expansion of \(\rho_T|dz+t\mu\,d\bar z|^2\) shows that the corresponding Beltrami representative is

\[
\nu_T=-{\overline\phi\over\rho_T}.
\tag{5}
\]

This is a representative of the image tangent \(\nu\), because the marking was changed by the identity-homotopic map \(F_t\). In particular, for every cotangent quadratic differential \(q\), its Teichmüller pairing is

\[
\ell_\nu(q)=\int_X\nu_Tq\,dx\,dy
=-\int_X{q\overline\phi\over\rho_T}\,dx\,dy
=-\langle q,\phi\rangle_T.
\tag{5a}
\]

Thus \(-\phi\) is the Riesz representative of this same tangent functional for \(G_T\); this assertion follows from the harmonic-map tensor identity, not from metric comparison. Taking the dual norm of the functional and then using (3) gives

\[
\boxed{\|\phi\|_T^2=G_T(\phi)
\leq C_L\|\nu\|_{\rm WP,*}^2.}
\tag{6}
\]

Explicitly, \(\sup_q|\ell_\nu(q)|/\sqrt{G_T(q)}\leq\sqrt{C_L}\sup_q|\ell_\nu(q)|/\sqrt{G_*(q)}\). This proves (6) for the image tangent of every fixed-length bordered variation. Mondello's real-analytic local invertibility then permits using \(\nu\) as the independent tangent. The quantitative inverse/rigging estimate is derived below rather than assumed in that use of local invertibility. Treating \(\phi\) as an arbitrary uncontrolled parameter, or using pointwise metric comparison without (3b)–(5a), would not yield the result.

The primary linearization is [Scannell–Wolf, *The grafting map of Teichmüller space*, sections 4.0–4.4](https://math.rice.edu/~mwolf/graftJAMS.pdf). The semi-infinite fixed-boundary setting, regularity across the seam, and decay/integrability condition are established in [Mondello, *Riemann surfaces with boundary and natural triangulations of the Teichmüller space*, section 5.6](https://arxiv.org/abs/0804.0605). We use the fixed-circumference end normalization throughout.

## The forced interface equation

The nonconformal linearized Bochner equation is unchanged:

\[
(\Delta-2)h=0\quad\hbox{on the hyperbolic core},\qquad
\Delta h=0\quad\hbox{on each flat end}.
\tag{7}
\]

Let \(V\) be the normal component of the harmonic coordinate compensator on an end. The seam relation and flat-end relation are

\[
V={1\over2}\bigl(\partial_\nu h-(\partial_yh)_+\bigr),
\qquad
\partial_yV={h\over2}-\operatorname{Re}\phi.
\tag{8}
\]

The Hopf terms cancel in the geodesic jump equation, which is why its first formula agrees with the conformal kernel calculation. The second formula is the forced version of that calculation: it retains the \(-\operatorname{Re}\phi\) term in Scannell–Wolf equation (4.4.1).

The end modes of \(\phi\) have no constant term. Fixed circumference, periodic tangential displacement, and the finite reduced-energy end normalization exclude affine stretching. Thus \(h\) has zero circle mean and decays, whereas \(V\) may tend to a real constant \(v_i\). This constant is a puncture scale variation and must not be set to zero. In terms of

\[
\Lambda_i=|D_x|,
\qquad \operatorname{spec}(\Lambda_i|_{\rm mean\ zero})
=\left\{{2\pi |k|\over L}:k\ne0\right\},
\tag{9}
\]

the decaying end solutions obey

\[
(\partial_yh)_+=-\Lambda_i h_i,
\qquad
V_i=v_i-\tfrac12\Lambda_i^{-1}h_i
+\Lambda_i^{-1}g_i,
\qquad g_i=\operatorname{Re}\phi|_{C_i}.
\tag{10}
\]

Substitution into (8) gives the exact Robin condition

\[
\boxed{
\bigl(\partial_\nu+\Lambda_i+\Lambda_i^{-1}\bigr)h_i
=2\Lambda_i^{-1}g_i+2v_i.}
\tag{11}
\]

The constants \(v_i\) are Lagrange multipliers for the zero-mean trace condition. They disappear from the energy identity because \(\int_{C_i}h_i=0\), but they are recovered and bounded below.

## Uniform coercivity and the scale mode

On the core \(H^1\) space whose boundary traces have zero mean, define

\[
a(h,f)=\int_{\rm core}
(\nabla h\cdot\nabla\overline f+2h\overline f)\,dA_T
+\sum_i\langle(\Lambda_i+\Lambda_i^{-1})h_i,f_i\rangle_{C_i}.
\tag{12}
\]

Equations (7) and (11) imply

\[
a(h,f)=2\sum_i\langle\Lambda_i^{-1}g_i,f_i\rangle.
\tag{13}
\]

The mass term bounds the full core \(H^1\) norm, and the \(\Lambda_i\) term bounds the direct sum of the \(H^{1/2}\) boundary norms. The constants depend on \(L\), with no dependence on the number or arrangement of ends. Cauchy–Schwarz in the boundary Fourier basis gives the more precise estimate

\[
a(h,h)^{1/2}
\leq2\left[
\sum_{i,k\ne0}
{|g_{ik}|^2\over\lambda_k(\lambda_k^2+1)}
\right]^{1/2},
\qquad \lambda_k={2\pi|k|\over L},
\tag{14}
\]

with an inessential fixed factor if unnormalized rather than orthonormal circle Fourier coefficients are used. Holomorphic Fourier Parseval on the ends already controls the weaker weight \(\lambda_k^{-1}\); a fixed core collar also supplies all fixed-order trace norms of \(\phi\). Combining with (6),

\[
\boxed{
\|h\|_{H^1({\rm core})}^2
+\sum_i\|h_i\|_{H^{1/2}(C_i)}^2
\leq C_L\|\nu\|_{\rm WP,*}^2.}
\tag{15}
\]

Taking the zero Fourier coefficient of (11) gives

\[
2v_i={1\over L}\int_{C_i}\partial_\nu h\,dx.
\tag{16}
\]

To control these constants collectively, choose smooth core test functions \(\rho_i\) equal to one on \(C_i\) and supported in disjoint fixed-width boundary collars. Green's formula for (7) yields

\[
2Lv_i=\int_{\rm core}
(\nabla h\cdot\nabla\rho_i+2h\rho_i)\,dA_T.
\tag{17}
\]

For arbitrary coefficients \(c_i\), the disjoint supports give
\(\|\sum_i c_i\rho_i\|_{H^1}^2\leq C_L\sum_i L|c_i|^2\).
Duality in (17) therefore proves

\[
\boxed{\sum_i L|v_i|^2\leq C_L\|\nu\|_{\rm WP,*}^2.}
\tag{18}
\]

No scalar low-eigenvalue assumption is needed: the operator has the mass term \(2\). The nonzero Fourier gap in (9) is fixed by the boundary circumference, and the scale constants are controlled by flux rather than discarded as phase freedom.

## Reconstruction of the actual grafted coordinate

Write \(\kappa=2\pi/L\), \(\xi=e^{i\kappa z}\), and expand on end \(i\)

\[
h_i(z)=\sum_{k\geq1}
\left(h_{ik}\xi^k+\overline{h_{ik}}\bar\xi^k\right),
\qquad
\phi_i(z)=\sum_{k\geq1}\phi_{ik}\xi^k.
\tag{19}
\]

The harmonic compensator \(W_i=U_i+iV_i\) which restores the fixed flat target coordinate satisfies

\[
h=2\operatorname{Re}\partial_zW,
\qquad
\phi=\overline{\partial_{\bar z}W}.
\tag{20}
\]

Its exact solution is

\[
\boxed{
W_i=W_{i,\infty}
+\sum_{k\geq1}{h_{ik}\over i\kappa k}\xi^k
+\overline{\sum_{k\geq1}{\phi_{ik}\over i\kappa k}\xi^k},
\quad W_{i,\infty}=u_i+iv_i.}
\tag{21}
\]

Its imaginary part reproduces (10), while

\[
\partial_xU_i={h_i+2\operatorname{Re}\phi_i\over2}.
\tag{22}
\]

Equation (22) is the arclength condition. It is what distinguishes this reconstruction from a freely chosen holomorphic coordinate perturbation. The real constant \(u_i\) is the undetermined arclength origin and corresponds to phase. The imaginary constant \(v_i\) is fixed by (16).

In the harmonic-map marking (4), the source grafted coordinate varies as \(z_t=z-tW_i+O(t^2)\). Subtract the explicit antiholomorphic \(\phi\)-primitive using a cutoff on a fixed end annulus, retaining its \(\bar\partial\)-cutoff term in the bulk Beltrami representative. The remaining holomorphic coordinate variation is

\[
\delta\log{\xi_t\over\xi}
=-i\kappa W_{i,\infty}
-\sum_{k\geq1}{h_{ik}\over k}\xi^k.
\tag{23}
\]

This is the actual grafted rigging residual. Its linear coefficient contains the real scale \(\kappa v_i\) and the phase \(-i\kappa u_i\). The latter is removed only through the usual phase quotient and semi-relative state conditions. The former contributes the corresponding zero-mode \(b\)-insertion and is bounded by (18).

Take a fixed additional end length \(a>0\) and normalize the puncture disk at \(y=a\). For every fixed \(j\geq0\) and \(0<t<a\), the residual coefficients obey

\[
\boxed{
\sum_i|\kappa v_i|^2
+\sum_{i,k\geq1}(1+k)^{2j}e^{2t\kappa k}
\left|{h_{ik}\over k}e^{-a\kappa k}\right|^2
\leq C_{L,a,t,j}\|\nu\|_{\rm WP,*}^2.}
\tag{24}
\]

The proof is (15), (18), and the finite supremum of any fixed power of \(k\) times \(e^{-2(a-t)\kappa k}\). The same estimate controls the cutoff primitive of \(\phi\) on nested end annuli. Thus the actual even \(b\)-ghost rigging insertion has a bounded direct-sum coefficient map with positive level slack, including its scale mode.

The extra stub is a fixed norm margin. Adding stubs to a string-field presentation also changes its propagator/vertex organization; this estimate does not identify the unstubbed sewing operation with one that has been altered by a stub. The bound applies directly when the chosen presentation already includes that fixed margin, or to norms which allocate it consistently.

## Restoring harmonic WP marking

The tangent (5) is harmonic for the grafted cotangent pairing, not the complete hyperbolic one. This does not require an uncontrolled change of coordinates. Let \(\mu_*\) be the WP harmonic representative of the same tangent. Since \(g_*\leq g_T\),

\[
\|\nu_T\|_{L^2(g_*)}\leq\|\nu_T\|_{L^2(g_T)}
=\|\phi\|_T\leq C_L\|\nu\|_{\rm WP,*}.
\tag{25}
\]

The difference \(\nu_T-\mu_*\) pairs to zero with every holomorphic quadratic differential. It is therefore in the range of the closed \(c\)-ghost Dolbeault operator on the punctured surface. The negative-weight inverse gives

\[
X=G_c(\nu_T-\mu_*),\qquad
\bar\partial X=\nu_T-\mu_*,\qquad
\|X\|_{H^1(g_*)}\leq C_L\|\nu\|_{\rm WP,*}.
\tag{26}
\]

To see its effect on the boundary norm, use disjoint nested annuli. On each, subtract a cutoff Cauchy primitive of \(\nu_T-\mu_*\). The remaining vector is holomorphic, with a bounded direct-sum annular \(L^2\) norm. For a cylindrical holomorphic vector

\[
f_i(w)=\sum_{m\in\mathbb Z}f_{im}e^{mw},
\qquad w=s+i\theta,\quad |s|<d,
\]

Parseval gives

\[
\|f_i\|^2
=4\pi d|f_{i0}|^2+
2\pi\sum_{m\ne0}|f_{im}|^2{\sinh(2md)\over m}.
\tag{27}
\]

For \(0<t<d\), this controls \(\sum_{i,m}e^{2t|m|}|f_{im}|^2\) by \(C_{L,d,t}\|\nu\|_{\rm WP,*}^2\), with fixed polynomial weights available after reducing \(t\). The local metric factors are uniformly comparable on these finite annuli. This bounds the holomorphic boundary correction to (24). All primitive cutoff terms remain in the bulk insertion. Thus (24) is valid as a bound on the rigged tangent over the harmonic WP base, not just in the intermediate harmonic-map marking.

## A moving cutoff inside the actual core

The cutoff for the odd hub can be chosen inside the bordered hyperbolic core, avoiding the external coordinate disks. Let \(r\leq0\) be signed proper distance to a geodesic boundary in a fixed-width Fermi collar. Take \(\chi=\chi(r)\) equal to zero near the seam and equal to one beyond a fixed inner buffer. The collars are disjoint.

If \(k=\dot g_T\) in the harmonic-map marking and the seam moves normally by \(V_i\), differentiation of the eikonal equation gives

\[
\dot r(x,0)=-V_i(x),\qquad
\partial_r\dot r={1\over2}k_{rr},
\qquad
\dot\chi=\chi'(r)\dot r.
\tag{28}
\]

The sign of \(r\) can be reversed consistently; the norm conclusion is unchanged. The required point evaluations in the fixed transition collar are bounded linear functionals of the WP tangent. Here is the regularity content behind that statement. The trace forcing \(\phi_i\) has every fixed Sobolev order controlled by (6), since it is holomorphic on a fixed conformal annulus crossing the seam. The collar equation for \(h\) has the explicit coefficients

\[
\partial_r^2h+\tanh r\,\partial_rh
+\cosh^{-2}r\,\partial_x^2h-2h=0.
\tag{29}
\]

Together with (11), its boundary principal symbol is the sum of the core Dirichlet-to-Neumann symbol and \(|D_x|\), hence \(2|D_x|\). Fourier localization in the fixed collar gives, at each fixed Sobolev order, a bound by the energy (15) and the corresponding trace norm of \(\phi\). Summing these local estimates is harmless because the collars and inner buffers are disjoint. Equations (10), (18), (28), and these fixed-order estimates bound the evaluation of \(\dot r\) and its required spatial jets by \(C_L\|\nu\|_{\rm WP,*}\). The marking correction (26) has the same local regularity on buffered collars, by its inhomogeneous Dolbeault equation and the holomorphic input norms.

For a WP orthonormal tangent basis, the squared norm of an evaluation functional is its basis square sum. Therefore

\[
\sup_x\sum_a|\dot\chi_a(x)|^2\leq C_L,
\tag{30}
\]

with fixed-order spatial-jet versions. This includes the seam and arclength motion; it is not a frozen-cutoff estimate.

Let \(Q\) be the beta-zero-mode inclusion and \(H=Q^\dagger\chi Q\geq c_LI\), using the established core observability. Differentiating \(F_\chi=\chi QH^{-1}\), and combining (30) with the collective \(\dot Q\) estimates in [the frame-bridge note](string-frame-bridge.md), gives

\[
\sum_a\dot F_a^\dagger\dot F_a\leq C_LI,
\qquad
\sum_a\dot F_a\dot F_a^\dagger\leq C_LI,
\qquad
\sum_a\|\dot F_a\|_{\rm HS}^2\leq C_Ln.
\tag{31}
\]

The algebra is exactly the differentiated right-inverse formula in [the cusp-rigging calculation](string-cusp-rigging.md#the-actual-moving-core-cutoff); (28)–(30) supply the actual grafted-cutoff variation required here.

## Global consequence and remaining odd sewing

Equations (24), (26)–(27), and (31) are valence-independent operator estimates for the actual global grafted section modulo puncture phases. They require no chart enumeration. The even insertion map from a \(d=2n-6\) dimensional WP tangent space has bounded operator norm, so its exterior-algebra pullback costs at most \(C_L^d\). The mixed even/odd \(\beta\)-source correction uses the collective matrix bound (31), hence the existing exterior/Bargmann determinant estimate costs another \(A_L^n\).

Consequently, if the complete invariant finite density of the diffuse hub \(F_\chi\), including its smeared source slots and scalar/puncture normalization, has coefficient bound \(A_0^n\) in the same norm, then the actual grafted body-section pullback satisfies

\[
\|s_{\rm graft,F_\chi}^*\Omega_n\|
\leq A_L^n\,dV_{\rm WP,*},
\qquad
\int_{\mathcal U_{0,n}(L)}
\|s_{\rm graft,F_\chi}^*\Omega_n\|
\leq n!B_L^n.
\tag{32}
\]

Existing external momentum factors multiply this estimate unchanged. The integral uses the punctured image of the elementary domain and the total punctured WP volume, so no derivative of the grafting volume Jacobian is needed.

This conditional statement removes the even-rigging derivative obstacle to a global body-section estimate. It does not prove that the intrinsic odd hub on a sewn surface equals the product of the component odd slices, or bound any correction required by that mismatch. On a Ramond face, the restricted sewing kernel, \(\beta_0\) delta, odd gluing variable and scalar factor of [the Ramond calculation](ramond-sewing-kernel.md) remain part of the density. The finite-action estimate and odd sewing compatibility therefore remain explicit conditions; neither is supplied by the positive interface operator.

The unconditional advance is the controlled actual grafted-coordinate map, including its scale coefficient, with the collective cutoff derivative (31). The planar-current bounce-neighborhood proposition remains undecided.
