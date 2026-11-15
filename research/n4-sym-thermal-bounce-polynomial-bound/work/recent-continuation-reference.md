# Recent continuation reference and resonant normalization

This is a bounded usage pass over Owner's two continuation references, not a review of their full proofs. Both concern classical holographic wave equations. Neither supplies a finite-rank remainder for problem 117.

## Core connection input

[Jia–Rangamani, arXiv:2611.13261v1, §§14.2–14.3 and 15.3.1](https://arxiv.org/html/2611.13261v1#S14.SS2) supplies the scalar core multiplier and its normalization. Its four-dimensional core equation is

\[
\psi_{qq}+\frac14\left(q+\frac{\widehat\zeta^2}{q}+\frac1{q^2}\right)\psi=0.
\tag{1}
\]

Solutions have unit leading WKB coefficient and no added constant in their asymptotic phase primitive. The source's first-variation prescription, equation (14.30), is

\[
\delta\mathfrak R_0
=-\frac12\operatorname{FP}
\int_{\infty_0}^{\infty_1}
\delta Q(q)\,\psi_0^+(q)\psi_1^+(q)\,dq.
\tag{2}
\]

The finite part uses that same phase normalization. Equations (15.15)–(15.18) give a small-momentum multiplier, beginning with $-2$; frequency corrections occur in powers of $\mathfrak w^{-4/3}$.

The precise translation to the existing [bounce-contour equation](bounce-contour.md) is an elementary change of variables. There,

\[
\phi_{\zeta\zeta}+\zeta^{-1}\phi_\zeta
+(\zeta^4+\kappa^2)\phi=0,
\qquad r=\omega^{-1/3}\zeta,
\qquad k=\kappa\omega^{1/3}.
\]

Setting $q=\zeta^2$ and $\psi=\sqrt q\,\phi$ gives (1) with $\widehat\zeta=\kappa$ in horizon units. In particular, the source supplies momentum-dependent connection data for exactly this existing core problem, not merely for fixed $k/\omega$.

In these conventions its first coefficient becomes

\[
\mathfrak R_0(\kappa)
=-2-r_1e^{-i\pi/3}\kappa^2+O(\kappa^4),
\qquad
r_1=\frac{3\Gamma(1/3)^3}{6^{4/3}\Gamma(2/3)^2}
=2.885104304902897\ldots.
\tag{3}
\]

The gamma-function simplification follows by inserting $a_d=2/3$ in the source's equations (15.16)–(15.17). The displayed decimal was evaluated with Python's gamma function through `uv run --no-project python`; no source calculation was rerun.

Equation (3) uses the source's adjacent-ray label $0$. For another ray pair its equation (14.25) gives $\mathfrak R_j(\kappa)=\mathfrak R_0(e^{-i\pi j/3}\kappa)$. The inherited contour fixes label $j=0$ for the present classical scalar connection, as derived next; agreement at $\kappa=0$ alone would not choose that label.

For a future corrected scalar calculation, (2) gives a definite normalization to use alongside the boundary-anchored [fixed-temperature optical primitive](thermal-optical-core.md). The corrected outer phase should be matched at a finite overlap radius before defining the core multiplier. Extending the truncated singular metric correction to the origin would not be justified by (2). This scalar connection also does not change the separate quadratic string-oscillator result.

## Inherited ray label

Keep $\omega>0$ and the positive real choice of $\omega^{1/3}$. The saved [bounce contour](bounce-contour.md) takes the scalar core from the negative imaginary $\zeta$ ray to the positive real ray, counterclockwise through the fourth quadrant. Its lift in $q=\zeta^2$ is

\[
\arg\zeta:-\frac\pi2\longrightarrow0,
\qquad
\arg q:-\pi\longrightarrow0.
\tag{3a}
\]

The continuously tracked argument, not the principal value of $q^{3/2}$, is used. In the source's notation,

\[
\Gamma_j:\arg q=-\frac{2\pi j}{3},
\qquad
D_1=(-\pi,-\pi/3),
\qquad D_0=(-\pi/3,\pi/3).
\tag{3b}
\]

The starting ray is approached into $D_1$ from $\arg q=-\pi+0$. There $q^{3/2}/3$ starts on the positive imaginary axis, so the decaying solution is the continuation of $\psi^+|_{\Gamma_1}$. The path then crosses the single boundary between $D_1$ and $D_0$ at $\arg q=-\pi/3$, reaching $\Gamma_0$. It has no extra turn around $q=0$. Ordinary turning points are not singularities of the exact scalar core equation, so their motion at fixed finite $\kappa$ does not require changing this exact continuation path.

The ordered connection is consequently the source's equation (15.12),

\[
\boxed{
\psi_{\rm dec}
=\left.\psi^+\right|_{\Gamma_1}
=\left.\psi^+\right|_{\Gamma_0}
-i\mathfrak R_0(\kappa)
\left.\psi^-\right|_{\Gamma_0},
\qquad j=0.
}
\tag{3c}
\]

An overall multiplier from boundary-to-core transport is separate and does not change this relative coefficient. At zero momentum the canonical basis is

\[
\left.\psi^\pm\right|_{\Gamma_0}
=\sqrt{\frac\pi3}\,e^{\pm i\pi/4}
\sqrt q\,H_0^{(1,2)}(q^{3/2}/3).
\tag{3d}
\]

Using $\mathfrak R_0(0)=-2$ in (3c), then dividing by $\sqrt q$, yields a constant times $H_0^{(1)}+2H_0^{(2)}$. This is precisely the lifted Bessel connection already obtained in the bounce-contour note. The check fixes both the direction of the triangular connection and the relative phase: its normalized coefficient is $-i\mathfrak R_0$, equal to $2i$ at zero momentum, while its raw Hankel coefficient there is $2$.

Thus (3), with its displayed $e^{-i\pi/3}$ momentum phase, belongs to the inherited classical scalar crossing. Lateral continuation of $\omega$ must transport the cube-root, core rays and momentum together; resetting any of them to principal branches changes the convention. This identification supplies no permission to extend a truncated corrected potential into its strong-curvature core, and it does not identify a full string integration cycle.

## Boundary transport and integer dimension

[Grassi–Jia, arXiv:2610.37554v1, §IV and supplementary §III](https://arxiv.org/html/2610.37554v1#S4) gives the planar reconstruction wedge $\pi/4<\arg\omega<3\pi/4$ in four dimensions and the transport factor

\[
\frac{G_R}{G_R^{\rm vac}}
=e^{\mathcal S H}Q_\nu,
\qquad
Q_\nu=
\frac{K_{11}-ie^{i\pi\nu}K_{21}}
{K_{11}-ie^{-i\pi\nu}K_{21}},
\qquad \nu=\Delta-2.
\tag{4}
\]

Here $K$ is the ordered Stokes transport matrix. The simple-turning-point jump formula, equation (39), is stated away from the spectral-curve discriminant; the paper explicitly requires separate treatment at zero momentum. Thus its direct use should not replace the core connection above.

For the target $\Delta=3$, $\nu=1$. Substitution in (4) gives $Q_1=1$ but does not remove transport from the renormalized resonant answer. The following derivative, derived directly from (4), is the useful target-specific datum:

\[
\boxed{
\left.\partial_\nu Q_\nu\right|_{\nu=1}
=-\frac{2\pi K_{21}}{K_{11}+iK_{21}}.
}
\tag{5}
\]

Assume $K$ is analytic in $\nu$ near one and the denominator is nonzero. Derivatives of $K_{11}$ and $K_{21}$ cancel between numerator and denominator at $\nu=1$, so (5) includes their possible dimension dependence.

To make the resonant use explicit, suppose a common analytic boundary regularization gives

\[
A_\nu:=G_R^{\rm vac}e^{\mathcal S H}
=\frac{R}{\nu-1}+A_0+O(\nu-1).
\]

Then purely algebraically,

\[
\boxed{
\operatorname{FP}_{\nu=1}(A_\nu Q_\nu)
=A_0-2\pi R\frac{K_{21}}{K_{11}+iK_{21}}.
}
\tag{6}
\]

The residue $R$ and the subtraction defining $A_0$ must be fixed in the same holographic renormalization scheme; they have not been computed here. Formula (6) explains exactly why setting the generic transport ratio to one before removing the resonant pole can lose a finite branch-dependent term.

An equivalent diagnostic follows from the source's equation (39). With $X=e^{-\mathcal V_*}$, the derivative of its jump ratio at $\nu=1$ is $2\pi iX/(1-X)$, including any analytic $\nu$ dependence of $X$. This is again a resonant normalization datum, not a finite-rank continuation estimate.

## Next use

The immediate calculation is to express the complete corrected KK scalar equation in the normalization of (1)–(2), retain the finite-temperature outer phase, and extract the resonant boundary coefficient through (6). The presently missing lower-derivative KK terms and corrected interior dynamics still enter that calculation. No uniform momentum integral, strong-curvature remainder, or rank-polynomial bound follows from this reference pass.
