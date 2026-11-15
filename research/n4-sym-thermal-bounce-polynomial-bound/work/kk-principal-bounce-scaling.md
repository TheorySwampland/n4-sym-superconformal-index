# KK principal correction in the bounce scaling region

The previously missing lower-derivative functions are now computed in [kk-lower-kernel.md](kk-lower-kernel.md). Their complete core reduction in [kk-radial-normal-form.md](kk-radial-normal-form.md) confirms a nonzero zero-momentum correction at the same scale. The principal-only calculation below is retained as a separate contribution.

The computed four-derivative principal class for the actual dimension-three KK mode reproduces the candidate $\lambda^{3/8}$ wave scale with an explicit coefficient and spatial-momentum dependence. Its radial-null zero is compatible with the earlier flat radial Penrose limit, but does not remove the full core correction: the uncomputed lower-derivative terms can contribute at the same scale.

This is a matching statement for one known effective-action term on the uncorrected geometry, not a damping envelope, a resummed core equation, or a bound on the exact continued correlator. The source inputs are the [KK principal vertex](kk-principal-vertex.md), its [canonical radial kernel](kk-scalar-background.md), and the classical wave scaling in [bounce-scaling.md](bounce-scaling.md).

## Radial potential of the known term

Set the AdS and horizon radii to one. Write

\[
F(r)=r^2-r^{-2},\qquad w=r^{-4},
\qquad \frac{dr_*}{dr}=F^{-1}.
\tag{1}
\]

The frequency $\omega$ and boundary spatial momentum magnitude $k$ are in horizon units. Restoring temperature gives $\omega=\omega_{\rm phys}/(\pi T)$ and similarly for $k$.

For the canonically normalized dimension-three mode, the principal quadratic operator correction is

\[
\delta\mathcal K_{[8]}^{\rm prin}
=-48\gamma w^2Q^2,
\qquad Q=\sum_{i=1}^3p_{\hat i}^2=\frac{k^2}{r^2},
\qquad
\gamma=\frac{\mathfrak E_{3/2}(\tau)}{16(4\pi N)^{3/2}}.
\tag{2}
\]

The hat denotes a local orthonormal covector. Equation (2) is the complete highest-external-derivative class modulo the principal scalar equation. It includes the metric and five-form contributions; it is not the metric-only $C^4$ result. Its Euclidean quadratic action coefficient is $-24\gamma w^2Q^2\phi^2$, explaining the factor two in the operator.

After the usual $r^{-3/2}$ scalar conjugation, the leading radial equation is $-\partial_{r_*}^2\psi+V_0\psi=\omega^2\psi$. The spatial-only correction in (2) enters this equation as

\[
\delta V_{\rm prin}
=F(r)\,\delta\mathcal K_{[8]}^{\rm prin}
=-48\gamma F(r)k^4r^{-12}
=48\gamma k^4r^{-14}[1-r^4].
\tag{3}
\]

The displayed sign uses the Lorentzian radial equation convention of the wave-scaling note. It is not a positivity statement about the inherited complex continuation.

## Correlated wave region

Use the classical near-singularity variables

\[
r=\omega^{-1/3}y,\qquad
k=\kappa\omega^{1/3},\qquad
x=\omega(r_*-r_{*,0})\sim-y^3/3.
\tag{4}
\]

The uncorrected potential obeys

\[
\frac{V_0}{\omega^2}
=-\frac9{4y^6}-\frac{\kappa^2}{y^4}+o(1)
\tag{5}
\]

at fixed nonzero $y,\kappa$; the fixed scalar mass $-3$ is subleading in this leading two-derivative wave scaling. Equation (3) gives the explicit new term

\[
\boxed{
\frac{\delta V_{\rm prin}}{\omega^2}
=48\gamma\,\kappa^4\omega^4y^{-14}
\left[1-\omega^{-4/3}y^4\right].
}
\tag{6}
\]

At tree level $\gamma=\zeta(3)/(8\lambda^{3/2})$, so its leading coefficient is

\[
6\zeta(3)\kappa^4
\left(\frac{\omega}{\lambda^{3/8}}\right)^4y^{-14}.
\tag{7}
\]

Thus the known actual-probe term reaches order one at the same candidate wave scale identified previously by dimensional curvature and correlated string-oscillator estimates, for fixed nonzero $\kappa$ and $y$. This agreement does not extend the effective expansion beyond that scale.

At $\kappa=0$, the principal term vanishes identically. This is the local on-shell null statement $Q=0$, not a claim that the entire zero-spatial-momentum correction vanishes. The local boundary correlator also integrates all $k$, so retaining only this radial set would change the observable.

## Known coupling hierarchy at that order

At $\theta_{\rm YM}=0$, the constant terms and the entire instanton charge sum in the protected modular coefficient give, along $\lambda_N=\sqrt N$,

\[
\begin{aligned}
\gamma={}&\frac{\zeta(3)}8N^{-3/4}
+\frac1{384}N^{-7/4}\\
&+\frac1{16\sqrt\pi}N^{-3/2}e^{-8\pi^2\sqrt N}
\left[1+\frac3{64\pi^2\sqrt N}+O(N^{-1})\right].
\end{aligned}
\tag{8}
\]

The last line includes the higher-charge remainder in its stated error, using the uniform Bessel/divisor bound of [thermal-instanton-saturation.md](thermal-instanton-saturation.md). The perturbative terms are the two constant Fourier modes of this one protected interaction; the expression is not the complete string effective action.

For $\omega=\Omega N^{3/16}$, (8) gives

\[
\boxed{
48\gamma\omega^4
=\Omega^4\left[
6\zeta(3)+\frac1{8N}
+\frac3{\sqrt\pi}N^{-3/4}e^{-8\pi^2\sqrt N}
\left(1+O(N^{-1/2})\right)
\right].
}
\tag{9}
\]

This is an explicit hierarchy of coefficients in the computed KK principal term. It does not bound other string interactions or the exact amplitude in the core, where the tree derivative expansion itself loses control.

## Why the radial zero is insufficient

The lower-external-derivative functions $d_r,d_t,d_x,d_0$ in [kk-scalar-background.md](kk-scalar-background.md) have not been computed. A lower external derivative count does not make their core contribution smaller: their coefficients can contain extra background curvature or its derivatives.

For example, an allowed direct scalar term $\gamma c_0w^4\phi^2$ would contribute

\[
\frac{F\gamma c_0w^4}{\omega^2}
\sim-c_0\gamma\omega^4y^{-18}
\tag{10}
\]

in the same scaling region, even at $\kappa=0$. Equation (10) is an example of an allowed power count, not a calculation of $c_0$. Likewise, a two-derivative coefficient of order $\gamma w^3$ can be order $\gamma\omega^4$ after the same rescaling. Field redefinitions that remove principal equation-of-motion terms also generate precisely lower-derivative contributions that must be retained.

The complete fixed-order core correction therefore requires the missing functions, their same-frame background conversion, and the prescribed complex cycle. Even a complete order-$\gamma$ equation would not control all higher orders at $\omega\sim\lambda^{3/8}$. It would supply a perturbative input to a resummation, not the uniform fourth-moment envelope needed by the polynomial-bounce criterion.

The new result is the explicit actual-KK principal coefficient and its $\kappa^4$ dependence in the correlated wave variables, including the modular charge hierarchy at that effective order. No inference from its sign or onset to suppression of the exact continued tail is made.
