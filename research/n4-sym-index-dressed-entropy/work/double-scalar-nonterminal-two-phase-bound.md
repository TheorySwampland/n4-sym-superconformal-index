# Nonterminal two-phase signed bound

Date: 2026-10-20. The root-only two-layer current admits a regulator-uniform signed estimate when every remaining inner-circle slot is assigned to the central or positive phase. Central inner arcs move outward, positive inner arcs move inward, and their endpoint connectors remain in the current. The enlarged positive and central capture contours then have temperature-scale clearance from every provider of these remaining slots.

The negative phase is excluded from this theorem. It has a different cyclic provider incidence, described in [nonterminal joint contour](double-scalar-nonterminal-joint-contour.md). No terminal theorem is applied while ignoring an additional provider.

The exact two-layer identity and capacity are [base central inverse](double-scalar-base-central-inverse.md). The signed-core inputs and physical normalization are [terminal inverse signed bound](double-scalar-terminal-inverse-signed-bound.md), [cleared contour core](double-scalar-cleared-contour-core.md), and [the analytic numerator theorem](squashed-geronimus.md). This is a new nonterminal sector estimate, not a bound for the complete remaining-circle sum. The deduction awaits independent review.

## Actual phase component

Let \(m\ge1\) positive primitive labels, \(j\ge1\) central inverse labels, and \(l=l_0+l_+\ge1\) remaining inner labels occur in the exact base reduction. Set
\[
D=m+j+l_0+l_+,\qquad r=N-D,\qquad q=m+l_+.
\tag{1}
\]
The original root coordinates are
\[
v_i=e^{2\pi i\xi_i},\qquad
\xi\in T_0^{(r)}
=\{\xi\in[-L_0,L_0]^r:\ \textstyle\sum_i\xi_i=0\}.
\tag{2}
\]
Only these \(r\) coordinates carry original Fourier marks.

Keep the equal-modulus slice used by the base identity:
\[
t=e^{\delta+2\pi i(1/3+\alpha_t)},\qquad
u=e^{\delta+2\pi i(1/3+\alpha_u)},\qquad
|\alpha_t|,|\alpha_u|\le E=C_E\beta.
\tag{3}
\]
Choose \(0<\epsilon<\delta/2\), and let \(p=C_{\delta-\epsilon}\). No condition \(\alpha_t,\alpha_u=O(\delta)\) is imposed.

Take fixed \(h=c_h\beta\), \(\tau=c_\tau\beta\), and sufficiently small \(\delta/h\). In logarithmic coordinates \(z=e^{\varrho+2\pi i\theta}\), define
\[
\begin{aligned}
W_0&=L_0+5E+5\tau,\\
W_+&=L_0+7E+8\tau,\\
p_0&=\{\,\varrho=\delta-\epsilon,\ -W_0\le\theta\le W_0\,\},\\
p_+&=\{\,\varrho=\delta-\epsilon,\
1/3-W_+\le\theta\le1/3+W_+\,\}.
\end{aligned}
\tag{4}
\]
Both arcs are oriented by increasing \(\theta\). All displayed widths are small enough that these phase intervals are disjoint. They are fixed cuts, independent of the auxiliary variables.

Let \(\rho_X^m\) be the whole positive primitive, and let \(I_X(Y)^j\) be its complete inverse pool. With the full symmetric physical density denoted by \(\Omega_D\), the phase component is
\[
\boxed{
\frac{(-1)^j}{m!\,j!\,l_0!\,l_+!}
\left\langle
\rho_X^m I_X(Y)^j p_0(Z)^ {l_0}p_+(W)^{l_+},
\Omega_D(X,Y,Z,W;V)
\right\rangle.
}
\tag{5}
\]
The two remaining-label factorials are the actual binomial expansion of \(p^l/l!\). Every pair interaction between the four groups remains in \(\Omega_D\).

Initially use the thin fixed central annulus from the base identity, with radial halfwidth \(a<\epsilon/4\), and positive primitive loops of radial thickness less than \(a/4\). The actual root-only capacity still gives
\[
j\le m.
\tag{6}
\]
The proof of that capacity permits the unevaluated \(p\)-variables as source parameters on their original contours. Restricting those variables to fixed arcs does not add a positive or central pole.

## Joint contour with endpoint connector

Replace \(p_0\) by the chain \(\widetilde p_0\) consisting of its outward translate to radial level \(+6h\), together with the two radial segments connecting the translated endpoints to the original endpoints. Give these segments the unique orientations for which
\[
\partial\widetilde p_0=\partial p_0.
\tag{7}
\]
Similarly, replace \(p_+\) by the chain \(\widetilde p_+\) at radial level \(-6h\), with both endpoint connectors and the same boundary as \(p_+\). These are open relative chains. They have not been closed by an unrecorded cap.

There is a direct deformation from (5) to these two chains while \(X,Y\) remain on their initial thin contours.

First move every central remaining arc outward. Its original-root scalar poles have phases near \(\pm1/3\). Its inverse providers from positive \(X\) lie at radial level zero, below the incoming arc at \(\delta-\epsilon\). A remaining positive arc supplies a possible central inverse provider at radial level \(-\epsilon\), also below the incoming arc. Central-to-central factors have no scalar pole in this phase neighborhood. Consequently the simultaneous outward motion crosses no scalar divisor.

Next move every positive remaining arc inward. Original-root forward nodes lie at radial level \(\delta\), above its incoming level \(\delta-\epsilon\). The forward nodes from the thin central inverse contour lie at levels \(\delta\pm a>\delta-\epsilon\). Forward nodes from the already moved central remaining chain are also above the incoming arc; its endpoint connectors never descend below \(\delta-\epsilon\). Positive-to-positive factors have no scalar pole in their common phase neighborhood.

Throughout the two motions, the radial difference between a positive remaining point and a central remaining point is nonpositive. A scalar pole for a ratio with phase near \(+1/3\) requires positive radial difference \(+\delta\). Thus the mutual factors of the two remaining groups create no crossing. This is a simultaneous deformation of the full product current, not a sequence that omits free-pair tubes.

Now set
\[
\begin{aligned}
D_+&=\{|\theta-1/3|<L_0+E+\tau,\ |\varrho|<h\},\\
D_0&=\{|\theta|<L_0+3E+2\tau,\ |\varrho|<3h\},\\
\Gamma_+&=\partial D_+,\qquad \Gamma_0=\partial D_0.
\end{aligned}
\tag{8}
\]
As in the terminal construction,
\[
t^{-1}\overline D_+,\quad
u^{-1}\overline D_+,\quad
tu\,\overline D_+
\Subset D_0.
\tag{9}
\]
The new remaining chains satisfy the additional provider guards:

* The forward images \(t\widetilde p_0,u\widetilde p_0\) stay outside \(\overline D_+\). On the translated arc this follows from radial level \(6h+\delta\); on its connectors it follows from the angular margin in \(W_0\).
* The inverse images \(\widetilde p_+/t,\widetilde p_+/u\) stay outside \(\overline D_0\). On the translated arc their radial level is \(-6h-\delta\); on its connectors their angle lies outside the central domain by the margin in \(W_+\).
* The corresponding wheel images also have a fixed margin. They are retained as guards even though the wheel is a zero of the full physical pair.

All these margins are at least \(c\min(h,\tau)\). The endpoint inequalities in (4) also give clearance between a positive connector and every central remaining point. A central connector can have a scalar-compatible angle with a positive translated arc, but their radial separation is at least \(6h\).

It follows that the positive and central captures may now be enlarged to \(\Gamma_+,\Gamma_0\), with their full four-sided boundaries. There is no remaining inner provider inside an enlarged capture contour except the intended pool. In particular,
\[
\boxed{
\rho_X^m I_X(Y)^j p_0(Z)^{l_0}p_+(W)^{l_+}
\ \sim\
\Gamma_+^m\Gamma_0^j
\widetilde p_0^{\,l_0}\widetilde p_+^{\,l_+}
}
\tag{10}
\]
as periods of the complete density. The symbol \(\sim\) includes every endpoint connector specified above. It does not assert equality after deleting the connectors.

## Physical period and source

For all \(D\) auxiliary coordinates \(A=(X,Y,Z,W)\), retain
\[
K_{D\mid r}(A;V)=
\prod_{a<b}Q(a_a/a_b)\prod_{a,i}Q(a_a/v_i),
\qquad
Q(z)=
\frac{(1-z)(1-z^{-1})(1-tu z)(1-tu/z)}
{(1-tz)(1-t/z)(1-uz)(1-u/z)}.
\tag{11}
\]
The physical component is exactly
\[
\begin{aligned}
\mathcal U_{m,j,l_0,l_+}
={}&
\frac{(-1)^j\sqrt r\,c^N}
{r!\,m!\,j!\,l_0!\,l_+!\,\mathcal A_{\rm ab}}
\int_{T_0^{(r)}}\mathscr Q_r(V)\\
&\quad\times
\int_{\Gamma_+^m\Gamma_0^j
\widetilde p_0^{\,l_0}\widetilde p_+^{\,l_+}}
K_{D\mid r}(A;V)F_N(V,A)\,d\mu(A)\,
dH_{r-1}(\xi).
\end{aligned}
\tag{12}
\]
Here \(d\mu(z)=dz/(2\pi iz)\), \(F_N=e^{R_N}B_N\), and \(B_N\) is either one or the original collective filter. This uses the original full-\(N\) source, original abelian divisor, coarea, and Weyl normalization.

The \(q=m+l_+\) positive-phase slots supply the outgoing light flavors against the signed original core. Their number is \(O(q)\). On translated horizontal arcs the mass normals have fixed nonzero sign and size. On a connector a mass normal may cross zero, but its tangential mass lies outside the actual original-root interval by the margins above. Therefore the actual-path version of pole clearing applies; it does not require a normal gap at an endpoint that already has tangential clearance.

The \(j+l_0\) central slots supply the vector numerator. In the two moment alphabets their exact vector factors have degree \(j+l_0\), with the corresponding half-monomials and analytic heavy factors retained. Their weighted coefficient allowance is
\[
B_{\rm cen}\le C(j+l_0)(1+L_1/\beta),
\tag{13}
\]
where \(L_1\) bounds all small phase deviations and can be chosen proportional to the largest width in (4). The analytic numerator theorem charges this on the original signed core without dividing by a central Vandermonde.

The finite light clearing degree and boundary-row count are \(O(q)\). The original quadratic source is decoupled before that row operation. The \(D\) physical auxiliary source values and the \(O(q)\) exposed rows give field coefficient \(O(D)\), so the Gaussian source cost remains \(C(1+D^2\epsilon_\beta)\). A rank-\(r\) source is not substituted for \(F_N\).

The original real Fourier character is still
\[
\exp\!\left(2\pi i\lambda\sum_{i=1}^r\xi_i\right).
\tag{14}
\]
No auxiliary coordinate is added to that trace. Thus the signed-core low-Fourier estimate and its high-Fourier damping with original-root endpoint curtains apply in their original order. The auxiliary endpoint connectors in (10) are additional explicit integration chains, not changes to the original Fourier line.

## Signed estimate

Each of the \(q\) positive-phase slots stays in a fixed small neighborhood of \(1/3\), including its radial connectors. It supplies the far-slot heavy action. The central slots contribute the small-phase allowance and (13). Continuing any normal coordinate by \(O(\beta)\) changes the heavy polynomial by \(O(ND/\beta)\).

All mutual auxiliary factors on (10) have temperature-scale clearance from their true scalar poles. The wheel guards ensure the same property for the separated core factors used by the signed estimate. Consequently the remaining auxiliary product costs at most \(\exp(CD^2/\beta^2)\), including the full physical analytic remainder. The finite connector decomposition contributes only an exponential in \(D\); the factorials in (12) remain unchanged.

The resulting bound, relative to the same full-rank physical reference, is
\[
\boxed{
\begin{aligned}
\log\left|\frac{\mathcal U_{m,j,l_0,l_+}}{\mathcal M_N}\right|
\le{}&
-\frac{cNq}{\beta^2}
+\frac{CNDL_1^2}{\beta^2}
+\frac{CND}{\beta}
+CND\\
&+\frac{CD^2}{\beta^2}
+CD\log(N/\beta),
\qquad q=m+l_+.
\end{aligned}
}
\tag{15}
\]
There is no inverse power of \(\delta\), \(\epsilon\), or \(t-u\). The complete period is uniform through color confluence. The fixed phase cuts and all their connector faces are part of this statement.

For any fixed \(A<\infty\), suppose
\[
l_0\le A(m+l_+).
\tag{16}
\]
By the actual capacity \(j\le m\),
\[
D=m+j+l_++l_0\le(A+2)q.
\tag{17}
\]
Choose the fixed phase width sufficiently small, then \(D/N\le\kappa_A\) sufficiently small, and finally the temperature sufficiently small. Equation (15) gives
\[
\boxed{
|\mathcal U_{m,j,l_0,l_+}/\mathcal M_N|
\le e^{-c_A ND/\beta^2},
\qquad D\le\kappa_A N.
}
\tag{18}
\]
The collective-filter estimate remains the original full-\(N\) estimate: the far-slot fraction is \(O(D/N)\), and all central coordinates lie in its accepted small polydisk. Its plateau and removal-difference factors are therefore unchanged.

Without (16), equation (15) is still the established bound. It does not supply a negative action proportional to \(Nl_0\). Central remaining slots have no far-phase action, so replacing \(q\) by \(D\) in its negative term is not justified by this proof.

## Remaining phase

The theorem handles a genuine nonterminal current with all original provider interactions retained. It does not exhaust the common \(p\)-circle. In particular, a remaining slot near phase \(-1/3\) can supply a forward provider to the central capture region while also lying below an outgoing positive-slot pole. These are competing sides of a cubic return before the complete physical numerator is used. A displacement of that phase must first account for the actual surviving inverse or outgoing pool and its completed faces. Some providers can cancel after the full positive and central captures; the geometric inventory alone is not an obstruction theorem.

Additional already-captured seed pools can also change the capacities and contour inventory. Neither those pools nor the unrestricted negative-phase component are included in (10). The present result identifies a regulator-uniform nonterminal sector and the explicit positive-fraction condition under which its growing-deficit suppression follows.
