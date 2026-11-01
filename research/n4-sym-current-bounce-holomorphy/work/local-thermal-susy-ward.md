# Local thermal supersymmetry Ward identity

## Result

Localizing a supercharge avoids inserting the full extensive Hamiltonian, but introduces two explicit costs. The ordinary thermal trace has a nonzero graded Ward defect, and a spatially localized sharp-time supercharge has a positive ultraviolet vacuum norm proportional to

\[
C_S\epsilon^{-2}\int d^3x\,|\nabla f|^2.
\]

The latter is present even when the renormalized vacuum energy is zero. It prevents replacing the localized supercharge anticommutator by only a smeared, vacuum-subtracted energy density. Temporal smearing makes the vacuum norm finite and, with a finite causal buffer, preserves the exact supersymmetry action on real-time local insertions. The thermal graded defect and localization flux still remain. These results limit a positive-norm estimate; they do not exclude a supersymmetric argument that retains spectral resolvents and contact cancellations.

## Exact thermal identity

First work at a regulator where traces and operator products are defined. Let

\[
\rho=Z^{-1}e^{-\beta H},\qquad
Q_f=\int d^3x\,f(\mathbf x)S^0(0,\mathbf x),
\]

where \(f\) is smooth and compactly supported. Suppress the chosen supercharge spinor index. For an odd operator \(X\), ordinary trace cyclicity gives

\[
\begin{aligned}
\langle\{Q_f,X\}\rangle_\beta
&=2\langle XQ_f\rangle_\beta
+\operatorname{Tr}\bigl(X[\rho,Q_f]\bigr).
\end{aligned}
\tag{1}
\]

There is no fermionic minus sign in ordinary trace cyclicity. The Duhamel identity is

\[
[\rho,Q_f]
=-\rho\int_0^\beta ds\,[H,Q_f](s),
\qquad Y(s)=e^{sH}Ye^{-sH}.
\]

Hence

\[
\boxed{
\langle\{Q_f,X\}\rangle_\beta
=2\langle XQ_f\rangle_\beta
-\int_0^\beta ds\,
\langle[H,Q_f](s)X\rangle_\beta.}
\tag{2}
\]

For a conserved flat-space supercharge, \([H,Q]=0\), but the first term on the right remains. In a supertrace it would cancel differently; the canonical Gibbs state in this problem is an ordinary trace. The thermal boundary contribution from antiperiodic fermions is also central to [Marchetto–Miscioscia–Pomoni, Broken (super) conformal Ward identities at finite temperature](https://arxiv.org/abs/2306.12417). Equation (2) is derived directly here and fixes the signs without invoking a convention for Grassmann transformation parameters.

The conserved charge in this discussion is a flat-space Poincaré supercharge. On finite \(S^3_R\), supersymmetry uses the appropriate Killing-spinor charges and curvature-dependent time evolution; commutation with the sphere Hamiltonian must not be assumed for the flat-space charge. Equation (2) remains valid for any regulated odd operator, whereas the conserved-charge and causal-buffer construction below applies to the flat local theory after the prescribed thermodynamic limit. It does not require a finite-norm global supercharge in the infinite-volume thermal representation.

Supercurrent conservation and Lorentzian Heisenberg evolution imply

\[
i[H,Q_f]=\frac{dQ_f}{dt}
=\int d^3x\,(\partial_i f)S^i
\equiv\mathcal F_f.
\tag{3}
\]

Thus localization adds an imaginary-time integral of a supercurrent supported where \(f\) varies. The supercurrent is gauge invariant, so this is not removed merely by imposing the Gauss constraint. Any regulator contact terms must be retained when implementing conservation.

For a projected current descendant \(A=\{Q_f,\chi_A\}\), with \(f=1\) on a neighborhood of its support, and an even operator \(B\), the graded Leibniz rule gives

\[
AB=\{Q_f,\chi_A B\}+\chi_A[Q_f,B].
\]

Consequently

\[
\boxed{
\begin{aligned}
\langle AB\rangle_\beta
={}&\langle\chi_A[Q_f,B]\rangle_\beta
+2\langle\chi_A BQ_f\rangle_\beta\\
&-\int_0^\beta ds\,
\langle[H,Q_f](s)\chi_A B\rangle_\beta.
\end{aligned}}
\tag{4}
\]

The actual current-multiplet component and the derivative term removed by a transverse projection are specified in [current-susy-descendant.md](current-susy-descendant.md). Equation (4) does not discard either the thermal graded defect or the localization flux. For separated-time products, the equal-time operation is applied at the first insertion; the other operator in (4) may have arbitrary time dependence.

## Positive vacuum localization cost

The cost can be calculated from the protected conformal supercurrent two-point function, without relying on a finite-temperature approximation. Use signature \((+---)\), let \(p=(\omega,\mathbf k)\), and define

\[
\Pi_{\mu\nu}=\eta_{\mu\nu}-\frac{p_\mu p_\nu}{p^2},
\qquad
\Gamma_\mu=\Pi_{\mu\nu}\gamma^\nu,
\qquad
P^{3/2}_{\mu\nu}=\Pi_{\mu\nu}-\frac13\Gamma_\mu\Gamma_\nu.
\tag{5}
\]

This is the transverse, gamma-traceless projector described in Section 2.2 of [Policastro, Supersymmetric hydrodynamics from the AdS/CFT correspondence](https://arxiv.org/html/0812.0992). Only its vacuum tensor structure is used here, not the paper's infinite-coupling thermal calculation.

Define the positive spectral normalization \(c_S\) by the Dirac-spinor convention

\[
W_{\mu\nu}(p)
=-c_S\,\theta(\omega)\theta(p^2)
p^2\not p\,P^{3/2}_{\mu\nu},
\qquad c_S>0,
\tag{6}
\]

with Fourier transform \(W(p)=\int d^4x\,e^{ip\cdot x}\langle S(x)\bar S(0)\rangle\). The current has scaling dimension \(7/2\); Lorentz covariance, conservation, gamma-tracelessness and conformal scaling fix the displayed momentum dependence. The choice of a Dirac trace fixes the factors below; a Weyl convention changes the definition of \(c_S\) correspondingly.

Since \(\Gamma_0^2=\Pi_{00}\mathbf1\),

\[
P^{3/2}_{00}=-\frac{2|\mathbf k|^2}{3p^2},
\qquad
\operatorname{tr}_{\mathrm{spin}}[W_{00}(p)\gamma^0]
=\frac{8c_S}{3}|\mathbf k|^2\omega\,
\theta(\omega-|\mathbf k|).
\tag{7}
\]

This is a nonnegative vacuum spectral density. Define the time-point-split norm

\[
\mathcal N_f(\epsilon)
=\sum_\alpha\left\|
e^{-\epsilon H/2}Q_{f,\alpha}^{\dagger}|0\rangle
\right\|^2,
\qquad\epsilon>0.
\]

Equations (6)–(7) give exactly

\[
\begin{aligned}
\mathcal N_f(\epsilon)
&=\frac{4c_S}{3\pi}
\int\frac{d^3k}{(2\pi)^3}
|\widehat f(\mathbf k)|^2|\mathbf k|^2
\int_{|\mathbf k|}^\infty d\omega\,\omega e^{-\epsilon\omega}\\
&=\frac{4c_S}{3\pi}
\int\frac{d^3k}{(2\pi)^3}
|\widehat f(\mathbf k)|^2|\mathbf k|^2e^{-\epsilon|\mathbf k|}
\left(\epsilon^{-2}+|\mathbf k|\epsilon^{-1}\right).
\end{aligned}
\tag{8}
\]

For smooth compactly supported \(f\), Parseval's identity yields

\[
\boxed{
\mathcal N_f(\epsilon)
=\frac{4c_S}{3\pi\epsilon^2}
\int d^3x\,|\nabla f|^2+O(1).}
\tag{9}
\]

The absence of a \(1/\epsilon\) term follows from \(e^{-a}(1+a)=1-a^2/2+O(a^3)\). A global constant smearing has only zero momentum and removes this contribution, consistently with the vacuum being annihilated by the global supercharge. Every nonzero compact smearing has a nonzero gradient norm.

In \(\mathcal N=4\) SYM the supercurrent belongs to the protected stress-tensor multiplet, so \(c_S\) has the same \(N^2-1\) color scaling as \(C_J\). The protected multiplet normalization is discussed in [the current–stress OPE calculation](current-stress-ope.md). Dividing by \(C_J\) removes this color factor, but not the \(\epsilon^{-2}\) localization divergence. Since the renormalized vacuum energy is zero, a localized positive-norm estimate using only \(\int f^2T_{00}^{\mathrm{ren}}\) cannot reproduce (9).

Standard improvements of the form \(\Delta S_\mu=c\gamma_{\mu\nu}\partial^\nu\Upsilon\), with \(\Upsilon\) of dimension \(5/2\), change the smeared charge by

\[
\Delta Q_f=-c\int d^3x\,(\partial_i f)\gamma^{0i}\Upsilon.
\]

The improvement has no spin-\(3/2\) projection because \(P^{3/2}\gamma=P^{3/2}p=0\). It cannot remove the positive conformal spin-\(3/2\) contribution above. It instead makes a boundary fermionic composite explicit. No choice of the stress tensor's vacuum-energy subtraction removes this positive vacuum norm.

## Temporal smearing

Let \(h_\delta(t)=\delta^{-1}h(t/\delta)\), where \(h\) is smooth, supported in \((-1,1)\), and has unit integral. For

\[
Q_{f,h_\delta}=\int dt\,h_\delta(t)\int d^3x\,f(\mathbf x)S^0(t,\mathbf x),
\]

the vacuum norm is finite and is obtained from (8) by replacing \(e^{-\epsilon\omega}\) with \(|\widehat h(\delta\omega)|^2\). Its leading small-\(\delta\) behavior is

\[
\mathcal N_{f,h_\delta}
\sim\frac{4c_S}{3\pi\delta^2}
\left(\int_0^\infty du\,u|\widehat h(u)|^2\right)
\int d^3x\,|\nabla f|^2.
\tag{10}
\]

Temporal smearing can preserve the local transformation exactly. Choose \(f=1\) on a spatial neighborhood of all the real-time insertions, with a buffer large enough that every point where \(1-f\neq0\), at every time in \(\operatorname{supp}h_\delta\), is spacelike separated from those insertions. For an insertion at time zero, a buffer wider than \(\delta\) suffices. Graded microcausality then gives

\[
\{Q-Q_f(t),\chi_A(0)\}=0,
\qquad
[Q-Q_f(t),B(0)]=0
\quad(t\in\operatorname{supp}h_\delta).
\]

Using conservation of the flat-space global charge and \(\int h_\delta=1\), one obtains

\[
\boxed{
\{Q_{f,h_\delta},\chi_A(0)\}=\{Q,\chi_A(0)\},
\qquad
[Q_{f,h_\delta},B(0)]=[Q,B(0)].}
\tag{10a}
\]

These are local charge-action identities, obtained before removing the large-volume charge regulator. Real-time insertions at different times require a buffer containing the corresponding causal envelopes. Thus a finite \(\delta\) gives a finite vacuum norm with the known \(\delta^{-2}\int|\nabla f|^2\) scale while retaining the desired local supersymmetry action.

The thermal trace manipulation is still (2), now with \(Q_f\) replaced by \(Q_{f,h_\delta}\). In particular,

\[
[H,Q_{f,h_\delta}]
=-i\int dt\,h_\delta(t)\mathcal F_f(t),
\]

so its Duhamel flux term cannot be discarded merely because the real-time local action agrees with that of \(Q\). The graded thermal defect also remains. The causal-buffer argument applies to real spacetime separation; using it along a complex-time continuation contour requires separate analytic control. Nonstatic frequency projection does not remove the high-frequency contribution in (7).

## Covariance and color loss

For odd operators, the positive thermal form \((U,V)_F=\langle\{U^\dagger,V\}\rangle_\beta\) gives

\[
|\langle\{Q_f,X\}\rangle_\beta|^2
\leq\langle\{Q_f,Q_f^\dagger\}\rangle_\beta
\langle\{X^\dagger,X\}\rangle_\beta.
\tag{11}
\]

Using \(X=\chi_A B\) in (4) introduces

\[
\{X^\dagger,X\}
=B^\dagger\chi_A^\dagger\chi_A B
+\chi_A BB^\dagger\chi_A^\dagger.
\tag{12}
\]

This is not determined by the one-point expectation of \(\{\chi_A^\dagger,\chi_A\}\). The canonical descendant CAR closes on a positive scalar quadratic form, rather than a constant fixed by \(C_J\); see [current-susy-descendant.md](current-susy-descendant.md). Even when separated supports allow commuting the even operator through \(\chi_A\), the result is a scalar-weighted current covariance, not a product of known expectations.

Bounding the localized supercharge norm by an extensive local energy factor of order \(N^2-1\), and separately bounding the descendant scalar norm by another factor of that order, therefore does not establish the desired connected \(O(N^2-1)\) current bound. Such a use of Cauchy–Schwarz loses the color correlations that would be needed to improve the estimate.

The positive three-momentum quantity in [the transverse screening difference](transverse-screening-difference.md) cancels affine contact polynomials in an exact signed combination. Those cancellations might survive in a carefully regulated supersymmetric resolvent identity. Separate positive localized-charge norm bounds discard them. Equations (2), (9) and (12) identify the terms such an identity would have to retain; they do not constitute a no-go theorem for all supersymmetric approaches to the finite-coupling response.
