# Joint Gaussian and gauge contour

Date: 2026-10-28. Eighth analytic batch. Status: exact joint-cycle reduction, an evaluated low-moment joint-sector exclusion, and a physical obstruction to taking gauge moduli after complete Gaussian resummation. The complete signed macroscopic-field pressure remains unresolved. The unit entry and current report were reread in full. The derivations await independent review.

Gaussian saddle centering is legal for the complete original source, but does not improve a fixed gauge contour's modulus estimate. In fact it attains the smallest possible absolute integral among all homologous Gaussian fibers over that gauge contour, and that minimum is exactly the original gauge-integrand modulus. Any improvement from a genuinely joint deformation must therefore retain further signed integration or change the effective gauge cycle.

This statement applies to the physical source and its \(SU(N)\) normalization, including all Gaussian tails. It is not an obstruction to arbitrary joint cycles, scalar-pole crossings with their completed contact currents, or signed sums of gauge contours.

## Original joint form

Retain the original independent fugacities \((x,u,v,p)\), \(q=xuv/p\), and

\[
f_m=x^m+g_m,\qquad
g_m=(1-x^m)h_m,\qquad
G=\sum_{m\ge1}\frac{g_m}{m}.
\tag{1}
\]

The complete Gaussian convention is the one in [fermion-cluster-pressure.md](fermion-cluster-pressure.md) and [gaussian-phase-remainder.md](gaussian-phase-remainder.md). Write \(P_{\pm m}(U)=\operatorname{Tr}U^{\pm m}\). Initially keep \(m\le M\), and define the holomorphic gauge functions

\[
\alpha_m(U)=(1-x^m)\sqrt{\frac{h_m}{m}}P_m(U),
\qquad
\beta_m(U)=\sqrt{\frac{h_m}{m}}P_{-m}(U).
\tag{2}
\]

Their product is exactly

\[
\alpha_m\beta_m=\frac{g_m}{m}P_mP_{-m}.
\tag{3}
\]

Complexify each Gaussian pair to independent variables \(z_m,w_m\), with its original real cycle \(w_m=\overline{z_m}\). On that cycle the normalized form
\(e^{-z_mw_m}dz_m\wedge dw_m/(-2\pi i)\) is the standard complex Gaussian probability measure.

Let \(\omega_N^{\rm sc}(U)\) be the scalar Cauchy–Haar form, including the external factor \((1-x)e^{-G_M}\), where \(G_M=\sum_{m\le M}g_m/m\). The joint form is

\[
\Omega_{N,M}
=\omega_N^{\rm sc}(U)
\prod_{m=1}^M
\left[
e^{-z_mw_m+\alpha_m(U)z_m+\beta_m(U)w_m}
\frac{dz_m\wedge dw_m}{-2\pi i}
\right].
\tag{4}
\]

Its integral over the original gauge torus and Gaussian cycle is exactly the finite-mode original \(SU(N)\) index. The scalar form may be continued meromorphically in the gauge eigenvalues; its scalar poles are retained.

## Global completion of the Gaussian square

Use the gauge-dependent holomorphic translation

\[
z_m=\zeta_m+\beta_m(U),\qquad
w_m=\eta_m+\alpha_m(U).
\tag{5}
\]

There is no Gaussian denominator or branch singularity in this translation. It gives the exact action identity

\[
-z_mw_m+\alpha_mz_m+\beta_mw_m
=-\zeta_m\eta_m+\alpha_m\beta_m.
\tag{6}
\]

The full holomorphic Jacobian is triangular with determinant one. Equivalently, in the top form (4), terms containing a gauge differential from (5) vanish when wedged with the gauge top form. Hence

\[
\boxed{
\Phi^*\Omega_{N,M}
=\omega_{N,M}^{\rm full}(U)
\prod_{m=1}^M
e^{-\zeta_m\eta_m}
\frac{d\zeta_m\wedge d\eta_m}{-2\pi i},
}
\tag{7}
\]
\[
\omega_{N,M}^{\rm full}
=\omega_N^{\rm sc}
\exp\left(\sum_{m\le M}\frac{g_m}{m}P_mP_{-m}\right).
\]

The factor on the right is exactly the original gauge-integrand form, with the retained regular modes and the same singlet subtraction.

For any fixed compact gauge cycle avoiding the scalar poles, deform the Gaussian fiber by
\[
z_m=\zeta_m+s\beta_m(U),\qquad
w_m=\overline{\zeta_m}+s\alpha_m(U),\qquad 0\le s\le1.
\]

The exponent along this homotopy is \(-|\zeta_m|^2\) plus a bounded linear function of \(\zeta_m,\overline{\zeta_m}\) and a bounded constant. The Gaussian ends therefore remain decaying, uniformly over the compact gauge cycle. The source fields are entire, so no finite Gaussian singularity is crossed. The gauge coordinates are unchanged, and no scalar pole is crossed.

This proves legality at every fixed \(N,M\), not merely at a formal stationary point.

## Optimality over Gaussian fibers

Fix such a gauge point \(U\). Every convergent Gaussian fiber homologous to the original one has the same signed integral

\[
J_{M}(U)
=\exp\left(\sum_{m\le M}\alpha_m(U)\beta_m(U)\right).
\tag{8}
\]

Its absolute integral is therefore at least \(|J_M(U)|\). On the centered fiber
\[
z_m=\beta_m(U)+\zeta_m,\qquad
w_m=\alpha_m(U)+\overline{\zeta_m},
\]

equation (6) shows that the phase is constant and that the absolute integral is exactly \(|J_M(U)|\). Thus

\[
\boxed{
\inf_{\text{homologous Gaussian fibers at }U}
\int|\Omega_{\rm Gaussian}|
=
\exp\operatorname{Re}
\sum_{m\le M}\frac{g_m}{m}P_mP_{-m}.
}
\tag{9}
\]

For a fixed gauge cycle \(\Gamma\), the same pointwise lower bound and the centered family give

\[
\boxed{
\inf_{\text{Gaussian fiber deformations over }\Gamma}
\int_{\Gamma\times{\rm fiber}}|\Omega_{N,M}|
=\int_\Gamma|\omega_{N,M}^{\rm full}|.
}
\tag{10}
\]

The infimum is attained by (5). This includes gauge-dependent translations and more general homologous Gaussian fibers over the same base. Changing the Gaussian covariance presentation or optimizing each fiber before taking gauge moduli cannot make the left side smaller.

Equation (10) does not assert that every joint middle-dimensional cycle is a fibration over a fixed gauge contour. A non-fibered cycle, or a deformation that changes the gauge-cycle current with nontrivial boundary terms, is outside its scope.

## Complete source and original chamber

The physical modes obey a geometric bound \(|h_m|\le C_t t^m\) on every strict transverse torus. On a compact gauge strip \(|\log|z_i||\le a\) with \(t e^{2a}<1\), one has \(|P_{\pm m}|\le N e^{am}\). Therefore

\[
\sum_m(|\alpha_m|^2+|\beta_m|^2)<\infty,
\qquad
\sum_m|\alpha_m\beta_m|<\infty,
\tag{11}
\]

uniformly on that compact gauge set at fixed rank. Finite-mode truncation, the Gaussian exponential bounds, and then the summable limit justify (7)–(10) for the complete source. No grand-rank Gaussian average is interchanged with canonical extraction.

The physical scalar factor can be represented by its exact Cauchy product on the gauge strip, with meromorphic continuation where its Fourier logarithm is no longer convergent. Its poles remain part of the gauge contour problem. The Gaussian translation introduces no additional gauge poles and does not remove those existing poles.

The full \(SU(N)\) correction remains \((1-x)e^{-G}\). No extra \(U(1)\) index or unsigned state count is substituted.

## Joint stationary point

On a regular local chart, write the gauge form as an amplitude times an exponential \(e^{S_{\rm sc}(U)}\). The joint critical equations in the Gaussian directions are

\[
w_m=\alpha_m(U),\qquad z_m=\beta_m(U).
\tag{12}
\]

Substituting them into the gauge equation gives

\[
d_U S_{\rm sc}
+d_U\sum_m\alpha_m\beta_m
=d_U S_{\rm full}=0.
\tag{13}
\]

Thus every regular joint stationary point lies over a stationary point of the original full gauge action, with the same action value. In the completed coordinates (5), the Hessian is congruent to the gauge Hessian together with the independent nondegenerate Gaussian blocks
\[
\begin{pmatrix}0&-1\\-1&0\end{pmatrix}.
\]

This does not determine which stationary points contribute or their signed weights. It does show that merely imposing the Gaussian saddle equation cannot remove a physical gauge saddle or establish a small pressure bound.

## A physical floor after complete Gaussian resummation

There is a quantitative obstruction for the actual retained annulus, even if every Gaussian integral is completed with its signs before taking gauge moduli.

Fix \(t=1/4\) or \(t=2/9\), and put

\[
c_t=\frac{1-it}{1+it},\qquad
x=r_Nc_t^2,\qquad
u=v=-it,\qquad
p=itc_t,\qquad q=r_Np,
\qquad r_N\to1.
\tag{14}
\]

This is an original balanced-radius torus point at every rank. Its scalar phase is \(-4\arctan t\), and its flavor-phase sum is \(\pi\); at \(t=1/4\) it lies outside all three phase regions removed in [gaussian-phase-remainder.md](gaussian-phase-remainder.md).

At the boundary \(r_N\to1\), direct substitution gives

\[
f_1-1\longrightarrow
\frac{8t^2}{(1-t^2)^2}
-i\frac{4t}{1-t^2}.
\tag{15}
\]

Let \(\mathcal J_N(U)\) be the complete original \(SU(N)\) integrand with respect to normalized Haar measure, and set

\[
\mathfrak M_N^{\rm full}
=\int_{U(N)}|\mathcal J_N(U)|\,dU.
\]

A product-density Jensen bound evaluates a lower rate without selecting an index saddle. Use the smooth positive eigenangle density
\[
\rho(\phi)=\frac{1+(2/3)\cos\phi}{2\pi}.
\]

Its only nonzero positive Fourier moment is \(\rho_1=1/3\). For \(N\) independent samples,
\[
\mathbb E|P_m|^2=N+N(N-1)|\rho_m|^2,
\]
and the expected logarithm of the squared Vandermonde is \(-N(N-1)/9\). Rewriting Weyl integration using this product probability measure and applying Jensen therefore gives

\[
\log\mathfrak M_N^{\rm full}
\ge
\frac{N(N-1)}9\operatorname{Re}(f_1-1)
+(N-1)\operatorname{Re}\sum_{m\ge1}\frac{f_m}{m}
-N D_\rho-\log N!,
\tag{16}
\]

where \(D_\rho=\int_0^{2\pi}\rho(\phi)\log(2\pi\rho(\phi))\,d\phi\) is finite. All sums converge at each strict radius. Moreover
\[
\sum_m f_m/m=-\log(1-x)+\sum_mg_m/m
\]
is uniformly bounded at (14), since the fixed scalar phase is nonzero and the regular source decays geometrically. Thus

\[
\boxed{
\liminf_N N^{-2}\log\mathfrak M_N^{\rm full}
\ge E_t:=\frac{8t^2}{9(1-t^2)^2}.
}
\tag{17}
\]

The exact values are

\[
E_{1/4}=\frac{128}{2025}>0.027,\qquad
E_{2/9}=\frac{288}{5929}>0.003056.
\tag{18}
\]

The full source, its \(SU(N)\) subtraction, and all integer ranks are present in this lower bound for an upper estimator.

Now use the original Gaussian realization and split its conditional gauge integrand into
\(\mathcal J_N^{\rm in}(U)+\mathcal J_N^{\rm ann}(U)+\mathcal J_N^{\rm far}(U)\), with \(W_0\le N/200\), \(N/200<W_0<10N\), and \(W_0\ge10N\). In each piece the Gaussian variables are integrated with their signs at fixed \(U\).

The proof of [the annulus estimate](gaussian-connected-resummation.md) bounds the stronger absolute joint integrals as well:

\[
\limsup_N N^{-2}\log
\int|\mathcal J_N^{\rm in}(U)|\,dU\le\frac3{200},
\]
\[
\limsup_N N^{-2}\log
\int|\mathcal J_N^{\rm far}(U)|\,dU\le-\frac{15}{2}.
\tag{19}
\]

Indeed its scalar-reference and Gaussian estimates take absolute values before integrating either variable. Consequently the reverse triangle inequality gives

\[
\int|\mathcal J_N^{\rm ann}|\,dU
\ge
\mathfrak M_N^{\rm full}
-\int|\mathcal J_N^{\rm in}|\,dU
-\int|\mathcal J_N^{\rm far}|\,dU.
\]

Since both constants in (18) exceed \(3/200\),

\[
\boxed{
\liminf_N N^{-2}
\log\int|\mathcal J_N^{\rm ann}(U)|\,dU
\ge E_t.
}
\tag{20}
\]

Thus the actual retained field annulus has the same obstruction at these physical phases after arbitrary exact Gaussian resummation followed by the original gauge modulus. This is not a lower bound for its signed gauge integral. The nonzero imaginary part in (15) remains available for a method that controls gauge cancellation.

## Evaluated low-moment joint sector

The [complete joint Ward calculation](joint-field-ward.md) does evaluate a further part of the remaining integral. Its exact Gaussian-angle integration is compatible with the hard annulus because the field mask depends only on Gaussian radii. At fixed unitary gauge \(U\), it gives the complete Bessel product

\[
\prod_{m\ge1}
I_0\!\left(
2|Z_m|\sqrt{\frac{g_m}{m}}\,|P_m(U)|
\right).
\tag{21}
\]

The estimate \(|I_0(z)|\le I_0(\operatorname{Re}z)\) retains the directional activity
\(\kappa(g_m)=(|g_m|+\operatorname{Re}g_m)/2\). The resulting conditional Gaussian tilt proves, in particular, the following conservative all-mode statement. Define

\[
V_h(U)=
\sum_{m\ge1}\frac{|h_m|}{m}
\left|\frac{P_m(U)}N\right|^2.
\tag{22}
\]

Inside \(W_0\ge\epsilon N\), the actual joint contribution with
\[
V_h(U)\le\frac{\epsilon^2}{96}
\]
has raw upper rate at most \(-3\epsilon^2/16\), uniformly in all physical phases at \(t\le1/4\). At \(\epsilon=1/200\), this is

\[
\boxed{
V_h(U)\le\frac1{3\,840\,000},
\qquad
\text{raw upper rate}\le-\frac3{640\,000}.
}
\tag{23}
\]

The proof keeps every high source mode and its field integral. A finite-head version uses only
\[
V_h^{\le11}(U)
=\sum_{m=1}^{11}\frac{|h_m|}{m}
\left|\frac{P_m(U)}N\right|^2.
\]
The entire region \(V_h^{\le11}\le1/7\,680\,000\) is removable with the same cap, because the complete remaining tail of \(V_h\) is bounded explicitly in the companion.

Intersecting this pointwise joint-sector estimate with the already retained phases and Gaussian annulus is legitimate on the original cycle. The resulting remainder must satisfy

\[
\boxed{
V_h^{\le11}(U)>\frac1{7\,680\,000},
\quad\text{hence}\quad
\max_{1\le m\le11}\frac{|P_m(U)|}{N}
>\frac1{\sqrt{20\,480\,000}}.
}
\tag{24}
\]

Its discarded raw error still has cap \(12/625\), inherited from the earlier phase exclusion. Therefore the original coefficient and complete four-charge Gaussian gaps of [gaussian-phase-remainder.md](gaussian-phase-remainder.md) remain unchanged. No high source mode is deleted, and no Macdonald row cutoff is imposed.

## Application to a joint deformation

The [completed common eighth-batch remainder](joint-gaussian-remainder.md) also removes four new Schur phase bands and the evaluated quarter-root source region, using the actual radial-mask transport from the parallel canonical calculation. It additionally uses the final full-index quarter-root amplitude on the fixed boundary margin \(\operatorname{Re}g_{1,\omega}^{\rm b}\le99/100\), and the fixed-width transverse half-torus arcs with full-index cap \(1/30000\). Those complete-index cuts are taken before any Gaussian or gauge-moment subtraction. An exact disjoint decomposition combines all these bounds with (24), retaining the raw error cap \(12/625\) and all original coefficient and complete Gaussian gaps.

There is a further evaluated obstruction for a specified genuinely field-dependent contour class. The [joint graph theorem](joint-field-deformation.md) allows
\[
z_i=e^{i\phi_i-\delta_N v_N(\phi_i,Y)},
\qquad
Y=N^{-1}(\operatorname{Re}Z_1,\operatorname{Im}Z_1,\ldots,
\operatorname{Re}Z_K,\operatorname{Im}Z_K),
\]
with fixed Gaussian head dimension and fixed Fourier degree in \(\phi\). It assumes \(v_N\) is real on the original real cycle, holomorphic and uniformly bounded by \(1/4\) on \(|\operatorname{Im}Y_j|<4\). These hypotheses keep all scalar poles outside the graph even during the Gaussian completion. The complete conditional signed annulus on this graph still has final gauge-total-variation lower rate \(E_t\) from (17). Its proof evaluates the finite-dimensional perturbed Gaussian saddle and retains the original inner and far field pieces; it does not infer exponential signed stability from pointwise closeness alone.

That theorem concerns the full field annulus on the stated contour class. A gauge-moment cutoff is not transported through that graph without its own boundary calculation. A separate modulus-only extension permits unbounded Fourier support under a fixed analytic angular-strip bound, using the one-sided scalar-pole constraint and the algebraic nonresonance of the physical phase. Neither theorem covers arbitrary non-fibered cycles, increasing Gaussian complexity, or scalar-pole crossings with their completed contact currents.

The committed [common remainder](gaussian-phase-remainder.md) uses a hard field event
\(N/200<W_0<10N\), with \(W_0\) depending on the physical phases. That event is not a holomorphic cycle condition. Applying (5) only to the annulus would move its boundaries and requires retaining the resulting boundary currents.

A legal alternative is to deform the complete joint cycle at each retained external phase, estimate that completed integral, and then use
\[
I_N^{\rm ann}=I_N-I_N^{\rm in}-I_N^{\rm far}
\]
with the already proved inner and outer bounds. This keeps their original definitions and avoids an unproved transport of a Gaussian cutoff.

The sharp identity (10) and the physical annulus floor (20) explain why Gaussian-fiber optimization or field-only resummation followed by original gauge moduli cannot complete the small-pressure test. The evaluated sector (23) removes low gauge moments from the actual joint annulus. The remaining task is a signed estimate of its macroscopic-moment complement, or a quantitatively better gauge cycle with every crossed scalar contact retained. No full pressure below the small-charge gravitational allowance is established.
