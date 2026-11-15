# Complete free-current thermal Ward source

The complete free \(\mathcal N=4\) current multiplet supplies an exact test of a possible supersymmetric simplification of the arc source. The difference between the current trace and three times the Laplacian of the scalar-bottom correlator is nonzero. Its spatially integrated retarded response can nevertheless be summed exactly and is holomorphic throughout the right half-plane. Subtracting its protected stress contribution leaves a nonzero Konishi-tensor term and an infinite higher-order remainder.

This is a complete free-theory calculation in the selected current normalization, not an arbitrary coefficient model. It tests which cancellations the component algebra and arc integration can provide. It does not establish a sign or norm bound at finite coupling, and the free point is outside the strong-tail target.

## Definition and exact thermal propagator

Use \(j_\mu=J^T_\mu/\sqrt{C_J}\) and \(\ell=L^T/\sqrt{C_J}\), with

\[
C_J=\frac{3d_A}{8\pi^4},\qquad
L^T=\sum_{a,i}t_iZ_i^{a\dagger}Z_i^a,
\qquad(t_1,t_2,t_3)=(1/2,-1/2,0).
\]

Let \(x=(\tau,\mathbf x)\), \(r=|\mathbf x|\), \(T=1/\beta\), and define the bosonic and antiperiodic scalar image kernels

\[
D_B(x)=\frac1{4\pi^2}\sum_{n\in\mathbb Z}
\frac1{(\tau+n\beta)^2+r^2},
\qquad
D_F(x)=\frac1{4\pi^2}\sum_{n\in\mathbb Z}
\frac{(-1)^n}{(\tau+n\beta)^2+r^2}.
\tag{1}
\]

The Weyl propagator is the corresponding spinor derivative of \(D_F\); \(D_F\) itself is only a convenient scalar kernel. Summing the images gives

\[
D_B=\frac{T}{4\pi r}
\frac{\sinh(2\pi Tr)}{\cosh(2\pi Tr)-\cos(2\pi T\tau)},
\]

\[
D_F=\frac{T}{2\pi r}
\frac{\sinh(\pi Tr)\cos(\pi T\tau)}
{\cosh(2\pi Tr)-\cos(2\pi T\tau)}.
\tag{2}
\]

Away from thermal image coincidences, both kernels are harmonic in four Euclidean dimensions.

Define the separated thermal difference

\[
\mathcal D_E(x)
:=g_{\rm tr}(x)-3\partial_E^2G_\ell(x),
\qquad
G_\ell(x)=\langle\ell(x)\ell(0)\rangle_\beta.
\tag{3}
\]

It vanishes in a supersymmetric Lorentz-invariant vacuum, but the ordinary thermal state does not impose that Ward identity. The calculation below evaluates (3) directly, without setting any thermal supervariation to zero. Contact terms are excluded from the separated formulas and retained separately when taking transforms.

## Complete Wick calculation

For one canonical complex scalar and one Weyl fermion, the Euclidean current tensors are respectively

\[
G^S_{\mu\nu}
=2(\partial_\mu D_B\partial_\nu D_B
-D_B\partial_\mu\partial_\nu D_B),
\]

\[
G^F_{\mu\nu}
=2\left[\delta_{\mu\nu}(\partial D_F)^2
-2\partial_\mu D_F\partial_\nu D_F\right].
\tag{4}
\]

Their vacuum limits give \(C_J^S=1/(4\pi^4)\) and \(C_J^F=1/(2\pi^4)\), fixing the signs. Both charge-square sums for the chosen R-generator equal \(d_A/2\). Consequently,

\[
G_\ell=\frac{4\pi^4}{3}D_B^2,
\qquad
g_{\rm tr}=\frac{8\pi^4}{3}
\left[(\partial D_B)^2+2(\partial D_F)^2\right].
\tag{5}
\]

Using harmonicity in (5) proves the exact result

\[
\boxed{
\mathcal D_E
=\frac{16\pi^4}{3}
\left[(\partial D_F)^2-(\partial D_B)^2\right]
=\frac{8\pi^4}{3}\partial_E^2(D_F^2-D_B^2).}
\tag{6}
\]

Here \((\partial D)^2=(\partial_\tau D)^2+(\partial_rD)^2\). The entire color factor cancels. Equation (6) includes every free thermal image and every term in the separated free current response.

The scalar Ward relation for a superprimary Wilson coefficient in [current arc continuation](current-arc-continuation.md) remains valid: the Konishi bottom does not appear in (6) as a defect of that relation. The nonzero thermal difference instead contains superdescendant data. It cannot be dropped merely because the bottom-superprimary coefficient obeys a vacuum supersymmetry relation.

## Sign and source behavior

At zero spatial separation,

\[
D_B(\tau,0)=\frac{T^2}{4\sin^2(\pi T\tau)},
\qquad
D_F(\tau,0)=\frac{T^2\cos(\pi T\tau)}{4\sin^2(\pi T\tau)}.
\]

Their spatial derivatives vanish there. Substitution into (6) simplifies to

\[
\boxed{
\mathcal D_E(\tau,0)
=\frac{\pi^6T^6}{3\sin^2(\pi T\tau)}.}
\tag{7}
\]

The vacuum sixth-order singularity has canceled, but an ordinary thermal double pole remains. At large real spatial separation, the bosonic zero Matsubara mode instead dominates:

\[
D_B\sim\frac{T}{4\pi r},\qquad
D_F=O(e^{-\pi Tr}/r),
\]

\[
\boxed{\mathcal D_E(\tau,r)
\sim-\frac{\pi^2T^2}{3r^4}.}
\tag{8}
\]

Thus this separated Euclidean function changes sign in space. It is not a pointwise positive replacement for the current trace. The sign change by itself is not a test of reflection positivity of an arbitrary Fourier component; the spectral statement below is more specific.

The bottom correlator alone has a \(1/r^2\) static tail and need not have a finite spatial Wightman integral. Equation (3), its temporal derivatives, and the retarded commutator remove that static issue. No finite undifferentiated zero-momentum \(G_\ell\) is assumed.

## Protected stress subtraction

The leading dimension-four term of (7) is \(\pi^4T^4/(3\tau^2)\). To identify its protected part, keep the full sector stress tensors \(T_S,T_F,T_V\). Expanding (6) at temporal separation gives the unnormalized linear functional of their energy densities

\[
\mathcal D_{E,\rm unnorm}^{(4)}(\tau,0)
=\frac1{\pi^2\tau^2}
\left(\frac13\epsilon_S+\frac14\epsilon_F\right).
\tag{9}
\]

For example, \(D_B=1/(4\pi^2\tau^2)+T^2/12+\pi^2T^4\tau^2/60+\cdots\), while the quadratic term of \(D_F\) is \(-7\pi^2T^4\tau^2/480\). These expansions yield (9).

With \(T=T_S+T_F+T_V\) and the actual Konishi tensor \(\Sigma=T_S+\tfrac12T_F-T_V\), equation (9) is

\[
\mathcal D_{E,\rm unnorm}^{(4)}(\tau,0)
=\frac{\epsilon_T+\epsilon_\Sigma}{6\pi^2\tau^2}.
\tag{10}
\]

The two operators are vacuum-orthogonal, with norms proportional to \(10d_A\) and \(7d_A\). Their free thermal means are \(\epsilon_T=\pi^2d_AT^4/2\) and \(\epsilon_\Sigma=\pi^2d_AT^4/4\), as established in [the selected Konishi projection](konishi-current-projection.md). After division by \(C_J\), the protected and Konishi terms are respectively

\[
\mathcal D_E^{T}(\tau,0)
=\frac{2\pi^4T^4}{9\tau^2},
\qquad
\mathcal D_E^{\Sigma}(\tau,0)
=\frac{\pi^4T^4}{9\tau^2}.
\tag{11}
\]

The protected \(JJT\) and \(LLT\) coefficients are fixed by the stress-multiplet three-point function. Accordingly the coefficient of \(\epsilon_T\) in (10), with the exact current normalization, persists at interacting coupling; the energy density and unprotected tensor data do not remain at their free values. Subtracting the protected block therefore leaves an actual nonzero free Konishi-tensor source. The full interacting remainder cannot be set to zero by the protected Ward identity.

## Nonzero integrated retarded response

For positive frequency, the exact free scalar-bottom spectral density is

\[
\rho_\ell(\omega)
=\frac{\pi^3}{6}\left[1+2n_B(\omega/2)\right].
\tag{12}
\]

The scalar and fermion current densities in [current stress OPE](current-stress-ope.md), divided by \(C_J\), give

\[
\rho_J(\omega)
=\frac{\pi^3\omega^2}{18}[1+2n_B(\omega/2)]
+\frac{\pi^3\omega^2}{9}[1-2n_F(\omega/2)].
\tag{13}
\]

For the spatial integral of one third of (3), the separated retarded response is \(R_{\mathcal D}=R_J+\partial_t^2R_\ell\), with its time-zero contact completion kept separate. Its nonzero-frequency density is

\[
\begin{aligned}
\rho_{\mathcal D}(\omega)
&=\rho_J(\omega)-\omega^2\rho_\ell(\omega)\\
&=-\frac{2\pi^3}{9}\omega^2
\left[n_B(\omega/2)+n_F(\omega/2)\right]\\
&=\boxed{-\frac{2\pi^3}{9}\omega^2
\operatorname{csch}(\beta\omega/2).}
\end{aligned}
\tag{14}
\]

It is strictly negative for \(\omega>0\). This sign is special to the complete free expression; it has not been established for the interacting Ward remainder. Static free transport terms and static bottom fluctuations are not determined by (14) and do not affect the positive-time retarded statement.

With \(R=-i\theta(t)\langle[j(t),j(0)]\rangle\),

\[
R_{\mathcal D}(t)
=-\frac1\pi\int_0^\infty\rho_{\mathcal D}(\omega)\sin(\omega t)\,d\omega.
\]

The elementary identity

\[
\int_0^\infty\frac{\sin(\omega t)}{\sinh(\beta\omega/2)}d\omega
=\frac\pi\beta\tanh(\pi t/\beta)
\]

follows by expanding \(\operatorname{csch}\) into its positive exponential series. Differentiating twice yields

\[
\boxed{
R_{\mathcal D}(t)
=\frac{4\pi^5T^3}{9}
\operatorname{sech}^2(\pi Tt)\tanh(\pi Tt).}
\tag{15}
\]

Its poles lie on the imaginary axis at \(t=i\beta(n+1/2)\); it is holomorphic in \(\operatorname{Re}t>0\), including the translated bounce corridor. This is a summed response result, not a proof of the absolute finite-\(N\) arc-source majorant.

Near positive time zero,

\[
R_{\mathcal D}(t)=\frac{4\pi^6T^4}{9}t+O(t^3).
\]

The protected stress block contributes \(8\pi^6T^4t/27\); subtracting it leaves the Konishi-tensor coefficient \(4\pi^6T^4t/27\) and the full higher-order function. In particular, the finite-angle reconstruction cannot annihilate the complete thermal difference: it reproduces the nonzero function (15). Near the free Konishi shortening point, a vanishing angular multiplier is compensated by the outer lightcone endpoint, in agreement with the distributional twist-two limit.

## Implication for the source estimate

Vacuum component Ward identities remove scalar-superprimary mismatches, and the free calculation exhibits a cancellation before absolute values that makes the complete retarded difference elementary. The remaining thermal source is nevertheless nonzero, changes Euclidean spatial sign, and survives protected subtraction. At finite coupling it contains the independent superdescendant means already identified by the local Ward analysis.

Equation (15) is an actual rank-independent free benchmark for performing the complete sum before a bound. It does not imply an interacting positive spectral representation, nor a uniform bound on its transported arc source. The missing finite-coupling input remains the complete source norm or another exact summation mechanism; thermal supersymmetry cannot replace it.
