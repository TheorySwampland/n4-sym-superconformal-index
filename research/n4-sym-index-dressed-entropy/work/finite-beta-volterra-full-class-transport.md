# Volterra transport of the complete physical source class

Date: 2026-10-22. The full physical gamma source has an explicit infinitesimal transport law under the pole velocity of the Volterra equation. The canonical Jacobian, the logarithmic target unit, the determinant of the target lift, and the physical period homotopy all enter that law. The relevant scalar is not the logarithmic derivative of the gamma product alone.

This note gives the exact comparison on an ordinary finite-target chart, its compatibility with hard partial residue, and the actual cancellation at a pair square quotient. It also records why a regular Volterra trajectory starting at a cyclic packet stays in that packet fixed locus. No source conservation, compact continuation of an arbitrary soft group, or global norm bound is inferred from the integrable identification. These deductions await independent review.

## Actual pole velocity

Use the original additive coordinate, the fixed modulus \(\tau\), and the actual flavor
\[
\eta=-\frac25+\frac{i\delta_N}{4\pi}.
\tag{1}
\]
All odd theta functions below have nome \(\tau\). Put
\[
\kappa=\frac{\theta_1(2\eta)}{\theta_1'(0)},\qquad
\phi(z)=
\frac{\theta_1(z+2\eta)\theta_1(z-\eta)}
{\theta_1(z+\eta)\theta_1(z)},
\qquad
R(z)=\frac{\phi(z)}{\phi(-z)}.
\tag{2}
\]
The exponential factors between odd additive and multiplicative theta conventions cancel in \(R\). Thus it is the actual physical Bethe pair multiplier.

The two pole velocities associated with the same elliptic coefficient are
\[
v_i^+=\kappa\prod_{j\ne i}\phi(u_i-u_j),\qquad
v_i^-=\kappa\prod_{j\ne i}\phi(u_j-u_i).
\tag{3}
\]
Their equality is exactly the equation
\[
\mathcal A_i:=\prod_{j\ne i}R(u_i-u_j)=1.
\tag{4}
\]
These are the two forms of equation (6.5) in [Zabrodin, Section 6](https://arxiv.org/html/math/9910097#S6). The accompanying Volterra equation acts on
\[
c_Q(z)=\frac{Q(z+\eta)Q(z-2\eta)}
{Q(z)Q(z-\eta)},\qquad
Q(z)=\prod_i\theta_1(z-u_i).
\tag{5}
\]
Equations (3)--(5) identify the actual parameters; they do not extend a component-dimension statement to arbitrary \(N\).

On the ordinary configuration domain, \(v^+\) is a specified meromorphic vector field, holomorphic away from its displayed divisors. A genuine trajectory on the Bethe locus uses \(v^+=v^-\). Common translation is removed by subtracting any common velocity, for example \(N^{-1}\sum_i v_i^+\). This does not change a difference or any formula below for a translation-invariant source.

## Gamma derivative and canonical Jacobian

Let \(W\) be the full physical pair factor (3) of [the positive-mode source theorem](finite-beta-physical-source-positive-mode.md). Write
\[
\Psi(z)=\partial_z\log W(e^{2\pi iz}),\qquad
F_\phi(z)=\partial_z\log\phi(z),\qquad
D(z)=\partial_z\log R(z).
\tag{6}
\]
The first function is odd. Direct differentiation gives
\[
D(z)=F_\phi(z)+F_\phi(-z).
\tag{7}
\]
For the complete gamma product
\(\mathcal W_N=\prod_{i<j}W(e^{2\pi i(u_i-u_j)})\),
\[
V\log\mathcal W_N
=\sum_{i<j}(v_i-v_j)\Psi(u_i-u_j),
\tag{8}
\]
where \(V=\sum_i v_i^+\partial_{u_i}\). The full divergence is
\[
\operatorname{div}V
=\sum_{i\ne j}v_iF_\phi(u_i-u_j).
\tag{9}
\]
It equals the divergence on the translation quotient. For example, in the gauge \(u_N=0\), the relative velocities are \(v_i-v_N\); translation invariance changes the missing derivative into \(\partial_{u_N}v_N\).

Consequently the exact canonical gamma-density coefficient is
\[
\boxed{
\Lambda_\Gamma
=V\log\mathcal W_N+\operatorname{div}V
=\sum_{i\ne j}v_i[\Psi(u_i-u_j)+F_\phi(u_i-u_j)].
}
\tag{10}
\]
The ordinary flow Jacobian \(J_t\) satisfies
\(\partial_t\log J_t=(\operatorname{div}V)\circ\varphi_t\). Thus (10) includes the canonical differential, rather than only the scalar product.

## Physical target unit

Choose \(n=N-1\) independent local logarithmic targets \(\ell_i=\log\mathcal A_i\), vanishing at the finite target. In these coordinates the physical source is
\[
\Omega_\ell=U_\ell(z)\,dz_1\wedge\cdots\wedge dz_n,\qquad
U_\ell=J_{\rm frame}\,
\mathcal W_N\prod_{i=1}^n\frac{\ell_i}{1-e^{\ell_i}}.
\tag{11}
\]
Every coordinate and target-frame determinant is included in \(J_{\rm frame}\). A constant original additive frame has no additional derivative here.

Define the holomorphic function at zero
\[
b(t)=\frac1t-\frac{e^t}{e^t-1},\qquad b(0)=-\frac12.
\tag{12}
\]
The exact canonical Lie coefficient of (11) is
\[
\Lambda_\ell
=\Lambda_\Gamma+V\log J_{\rm frame}
+\sum_i b(\ell_i)V\ell_i,
\tag{13}
\]
with the coordinate divergence interpreted in that same frame. For the complete unreduced logarithms,
\[
\boxed{
V\ell_i
=\sum_{j\ne i}D(u_i-u_j)(v_i-v_j).
}
\tag{14}
\]

On a tangent Bethe trajectory the expression in (14) vanishes on the target. This does not authorize dropping the last term of (13) from its normal jets.

## Complete target compensation

Let \(\varphi_t\) be a local flow on a finite-target chart. Suppose it preserves the complete local target ideal with a holomorphic invertible lift
\[
\varphi_t^*\ell=T_t\ell,\qquad T_0=I,\qquad
\dot T_0=A.
\tag{15}
\]
Equivalently \(V\ell=A\ell\) infinitesimally. On an ordinary smooth packet component, tangency and its established regular local ideal give such a local lift. For a new merged or nonreduced soft group, ideal preservation and a suitable lift are extra assertions to prove; preservation of its reduced set alone does not imply (15).

Write the complete logarithmic cocycle as
\[
\alpha_\ell(\Omega,\rho)
=\Omega e^{-\rho^T\ell}
\exp\!\left[-\sum_i(\bar\partial\rho_i)e_i\right].
\tag{16}
\]
The exact complementary Koszul map gives
\[
\boxed{
\mathcal C_{T_t}^{-1}\varphi_t^*
\alpha_\ell(\Omega_\ell,\rho)
=\alpha_\ell\!\left(
(\det T_t)^{-1}\varphi_t^*\Omega_\ell,\,
T_t^T\varphi_t^*\rho
\right).
}
\tag{17}
\]
This identity holds in every exterior degree. In particular, the transformed period coordinate is not simply the pullback of \(\rho\).

The infinitesimal scalar and period displacement are
\[
\boxed{\Lambda_{\rm rel}=\Lambda_\ell-\operatorname{tr}A,}
\qquad
\dot\rho_{\rm rel}=V\rho+A^T\rho.
\tag{18}
\]
Differentiating (17) yields the complete class formula
\[
\boxed{
\frac d{dt}\bigg|_{t=0}
\mathcal C_{T_t}^{-1}\varphi_t^*\alpha_\ell
=\Lambda_{\rm rel}\alpha_\ell
+D_\ell\!\left[
-(\dot\rho_{\rm rel}\cdot e)\alpha_\ell
\right].
}
\tag{19}
\]

Thus a source-conservation claim would need control of \(\Lambda_{\rm rel}\), or a specified Koszul primitive for its class. Vanishing of \(V\log\mathcal W_N\), even if it were true, would be insufficient.

At finite time the relative scalar is
\[
\frac{(\det T_t)^{-1}\varphi_t^*\Omega_\ell}{\Omega_\ell}
=\exp\left[\int_0^t
\Lambda_{\rm rel}(\varphi_s(z))\,ds\right],
\tag{20}
\]
with the corresponding transported period coordinate in (17). Formula (20) is a concrete norm budget along a valid continuation. No subquadratic estimate for its integral is presently supplied by isospectrality alone.

If the flow also preserves a complete proper or relative support, change of variables and target transformation imply that the trace of the derivative in (19) vanishes. This is the usual trace-level transport identity, not pointwise conservation of the physical source. Without such a support, it does not assert that a local chart defines a numerical trace.

## Exact period defect

The physical gamma shift relation gives
\[
\Psi(z+\tau)-\Psi(z)=D(z).
\tag{21}
\]
The functions \(\phi\), \(v_i\), and the divergence (9) are elliptic in each particle position. Shifting \(u_i\) by \(\tau\) changes the bare physical source by \(\mathcal A_i\). Consequently
\[
\boxed{
\Lambda_\Gamma(u_i+\tau)-\Lambda_\Gamma(u_i)
=V\log\mathcal A_i=V\ell_i.
}
\tag{22}
\]

On a proved tangent Bethe trajectory, (22) vanishes on the target. Off it, (15) writes the defect as a combination of the actual targets. The exact identity
\[
e^{\ell_i}-1=\ell_i\int_0^1e^{t\ell_i}\,dt
\tag{23}
\]
and the period displacement in (18) supply its Koszul homotopy. This retains the source seam, its normal derivatives, and its lower Dolbeault components. No new scalar period trivialization is chosen.

## Compatibility with hard partial residue

Use the genuine local hard graph from [hard partial-source control](finite-beta-cyclic-hard-partial-source.md). Write the targets as \((G_h,G_r)\), the coordinates as \((x,y)\), and
\[
G_h(X(y),y)=0,\qquad f(y)=G_r(X(y),y).
\tag{24}
\]
There are \(3h\) hard coordinates and \(q=2+3d\) retained coordinates. Suppose the target lift in (15) is written in the same block frame:
\[
V\binom{G_h}{G_r}
=
\begin{pmatrix}A_{hh}&A_{hr}\\A_{rh}&A_{rr}\end{pmatrix}
\binom{G_h}{G_r}.
\tag{25}
\]

The original vector field need not preserve the hard graph away from the full Bethe target. Its explicit tangent correction is
\[
\widetilde V
=V-\left((\partial_xG_h)^{-1}A_{hr}f,\,0\right)
\quad\hbox{on }x=X(y).
\tag{26}
\]
It satisfies \(\widetilde VG_h=0\). The induced retained vector field \(v\) therefore obeys
\[
vf=Bf,\qquad
\boxed{
B=A_{rr}-(\partial_xG_r)(\partial_xG_h)^{-1}A_{hr},
}
\tag{27}
\]
with all coefficients evaluated on the graph.

The correction in (26) is proportional to the retained targets. In the straightened hard coordinates \(z=G_h\), the comparison with \(z=0\) uses the exact Taylor identity \(H(z,y)-H(0,y)=\sum_a z_a\int_0^1\partial_{z_a}H(tz,y)\,dt\). Substituting the target-proportional displacement gives its Koszul primitive, without an inverse of a retained equation. Regular-factor residue transports this homotopy. The reduced relative scalar is consequently
\[
\boxed{
\Lambda_{\rm retained}
=v\log\Sigma+\operatorname{div}_y v-\operatorname{tr}B,
}
\tag{28}
\]
where \(\Sigma=U_\ell/\det(\partial_xG_h)\) on the actual graph, with its inherited frames. Its period displacement is \(v\rho_{\rm retained}+B^T\rho_{\rm retained}\).

Equations (26)--(28) invert only the hard Jacobian. They do not divide a soft coefficient or replace the graph by its value at the packet. They also identify the missing term if one attempts to transport only the restricted scalar \(B_{\mathscr H}F^{d+1}\).

## Physical pair compensation

The local collision computation in [the physical-density note](finite-beta-volterra-physical-density.md) illustrates why the full transformation matters. Let \(x=\chi^2\), suppose the relative velocity is
\[
\dot\chi=\mathfrak a(x)/\chi,
\tag{29}
\]
and write a raw one-normal source form as
\(\chi^2u(x)\,d\chi\), with \(u(0)\ne0\). Its canonical Lie coefficient is
\[
\frac{\mathfrak a}{x}
+2\mathfrak a'
+2\mathfrak a\,u'/u.
\tag{30}
\]

The actual odd physical equation is \(\chi L\). Its complementary target map replaces that source by \(\chi u(x)\,d\chi\), subtracting precisely \(\mathfrak a/x\) from (30). The finite square trace then gives \(u(x)\,dx\), with \(\dot x=2\mathfrak a(x)\). Its remaining coefficient is
\[
\boxed{2\,\frac{(\mathfrak a u)'}{u}.}
\tag{31}
\]

Any further normal-target lift contributes the additional term prescribed by (18) or (28). Thus the pole of the raw density variation is not an obstruction to the complete physical quotient. Conversely, its cancellation does not prove that the finite remainder in (31) vanishes. At a weighted chiral base, one must similarly use the actual finite-target source and its canonical Jacobian; regularity or completeness of the Volterra flow there is not automatic.

## Cyclic fixed locus and continuation

The vector field (3) is equivariant under common translations and particle relabelings. A cyclic packet is fixed by their combined action: translation by the subgroup generator accompanied by its packet-label permutation. Whenever the ordinary flow is holomorphic, uniqueness of its differential equation therefore preserves that fixed locus.

Consequently a regular Volterra trajectory starting at an exact three-packet configuration stays in the three-packet locus, up to the removed common translation. This is compatible with [the spin-two Lamé component identification](finite-beta-cyclic-lame-component.md). It does not construct a branch that breaks the original cyclic stabilizer. Such a branch needs its own initial point, a global isospectral-fiber argument, or a continuation through a singular point with the physical class resolved.

For source norms outside the local hard tube, a different established mechanism is available: [the actual positive-mode theorem](finite-beta-physical-source-positive-mode.md) combines with the whole-pencil moment bound to give a subquadratic heat-smoothed source energy uniformly along a two-character projective theta pencil. That result does not require source conservation. Passing from it to a finite-target contact or a complete nearby proper group remains separate.

The remaining flow question is therefore precise. One needs a complete target-ideal lift and proper support for the proposed soft continuation, together with control of the compensated scalar (18), or a direct resolved source bound at every contact. The exact gamma derivative, target determinant, hard Schur correction, and physical period homotopy are given above; none may be replaced solely by the assertion that the auxiliary operator is isospectral.
