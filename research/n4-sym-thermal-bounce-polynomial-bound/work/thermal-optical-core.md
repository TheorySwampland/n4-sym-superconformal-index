# Fixed-temperature optical matching near the bounce core

The known eight-derivative black-brane metric has a particularly simple thermal-unit tortoise correction. Holding the physical temperature fixed cancels its horizon-pole contribution exactly, leaving a rational primitive with a ninth-order singularity at the classical interior endpoint. This determines an outer matching datum but prevents obtaining a first-order bounce-time shift by integrating the metric correction all the way to the singularity.

The calculation concerns the metric part of the correction in [kk-scalar-background.md](kk-scalar-background.md). The direct lower-derivative KK couplings are omitted from this background-only calculation. Their completed contribution in [kk-radial-normal-form.md](kk-radial-normal-form.md) changes $55/3$ below to $79/3$ for the reduced probe coordinate. Neither calculation predicts an exact peak location.

## Temperature and radial convention

Let $r_h$ be the horizon coordinate and put $\rho=r_{\rm phys}/r_h$. The uncorrected radial lapse in these dimensionless variables is

\[
F(\rho)=\rho^2-\rho^{-2},\qquad w=\rho^{-4}.
\tag{1}
\]

The GKT Einstein metric correction has relative temporal and radial coefficients

\[
A_t=-75w-75w^2+45w^3,\qquad
A_r=75w+75w^2-285w^3,
\]

\[
R(w)=\frac{A_t-A_r}{2}=-75w-75w^2+165w^3.
\tag{2}
\]

The physical temperature is $T=r_h(1+15\gamma)/\pi+O(\gamma^2)$. For the optical coordinate $r_*$, defined by the radial null metric, this gives

\[
dr_*=\frac{d\rho}{r_hF(\rho)}[1-\gamma R(w)]+O(\gamma^2),
\qquad
\beta=\frac\pi{r_h}(1-15\gamma)+O(\gamma^2).
\tag{3}
\]

The error in (3) is a fixed-radius formal effective-order remainder; no uniform estimate as $\rho\to0$ is assumed. Define $u_*=r_*/\beta$, anchored at $u_*(\infty)=0$. At the displayed order,

\[
\frac{du_*}{d\rho}
=\frac1\pi\left[\frac1F+\gamma\frac{15-R(w)}F\right].
\tag{4}
\]

Keeping $r_h$ fixed while omitting the change of $\beta$ would miss the numerator $15$ and give a different dimensionless observable.

## Rational identity

The complete fixed-temperature correction in (4) obeys the exact identity

\[
\boxed{
\frac{15-R(\rho^{-4})}{F(\rho)}
=\frac{165}{\rho^{10}}+\frac{90}{\rho^6}+\frac{15}{\rho^2}.}
\tag{5}
\]

The numerator vanishes wherever $\rho^4=1$. Hence the correction has no pole or residue at any of the four unperturbed horizon roots. Its boundary-anchored primitive is

\[
\boxed{
u_*(\rho)=u_{*,0}(\rho)
-\frac\gamma\pi\left[
\frac{55}{3\rho^9}+\frac{18}{\rho^5}+\frac{15}{\rho}\right]
+O(\gamma^2),
\qquad
u_{*,0}(\rho)=\frac1\pi\int_\infty^\rho\frac{d\sigma}{F(\sigma)}.
}
\tag{6}
\]

The branch of $u_{*,0}$ is inherited from the chosen radial contour. The first-order difference in (6) is meromorphic on $\mathbb C\setminus\{0\}$ and introduces no logarithmic horizon monodromy. This does not mean the complete optical coordinate has no branch dependence; its baseline still does.

Multiplying (5) by $F$ verifies the identity polynomially. Differentiating the rational bracket in (6) verifies the primitive and its zero boundary constant. These identities were also checked exactly with SymPy using the displayed formulas.

## Nonuniform interior limit

The classical interior expansion has

\[
u_{*,0}(\rho)-u_{*,0}(0)
=-\frac{\rho^3}{3\pi}+O(\rho^7).
\tag{7}
\]

By contrast, the leading correction is $-55\gamma/(3\pi\rho^9)$. Its ratio to the leading variation in (7) is $55\gamma/\rho^{12}$. Therefore the formal outer correction becomes comparable to the classical endpoint variation at

\[
\rho\asymp\gamma^{1/12},
\qquad
|u_*-u_{*,0}(0)|\asymp\gamma^{1/4}.
\tag{8}
\]

The divergent expression in (6) cannot be evaluated at $\rho=0$ to define an order-$\gamma$ displacement of the bounce. The missing interior solution contributes at the same order as the outer tail precisely at (8). A cutoff-dependent number obtained by stopping the integral there would not determine that solution or its Stokes multiplier.

At tree level $\gamma=\zeta(3)/(8\lambda^{3/2})$, these matching powers are $\rho\sim\lambda^{-1/8}$ and a thermal-time scale $\lambda^{-3/8}$. Their inverse frequency is the candidate $\lambda^{3/8}$ scale already found from the scalar wave and correlated string oscillator. Equation (6) supplies a calculated background coefficient for that matching; it does not turn the scale into a smoothing theorem.

## Outer data in the inner variable

For positive $\gamma$ set $\rho=\gamma^{1/12}y$. Combining (6)–(7), the terms determined by the displayed metric order give

\[
\begin{aligned}
u_*(\rho)-u_{*,0}(0)
={}&-\frac{\gamma^{1/4}}{3\pi}
\left(y^3+55y^{-9}\right)\\
&-\frac{18}{\pi}\gamma^{7/12}y^{-5}
-\frac{15}{\pi}\gamma^{11/12}y^{-1}
+O(\gamma^{7/12}y^7)
+\text{undetermined higher effective orders}.
\end{aligned}
\tag{9}
\]

At $y=O(1)$, the last category need not be smaller than the first line. Thus the first line is an outer expansion to match at $y\gg1$, not a solved inner profile. On a matching radius $\rho_m=\gamma^{1/12}Y$ with $Y\gg1$ and a frequency $\beta\omega_{\rm phys}=O(\gamma^{-1/4})$, the calculated first-order optical phase has leading size $O(Y^{-9})$. This quantifies the known outer boundary datum while leaving the inner response unspecified.

The same construction can be followed on a fixed complex radial ray, with powers and the baseline contour transported consistently. The rational term's phase then depends on that ray. Its real sign on positive $\rho$ is not an amplification or damping sign on the prescribed boundary continuation.

## Relation to the actual probe

The complete principal KK term found in [kk-principal-vertex.md](kk-principal-vertex.md) vanishes on a purely radial null ray. That does not make (6) the full order-$\gamma$ probe eikonal: the completed two-derivative radial functions change its temporal/radial kinetic ratio, and its lower-order potential matters in the reflection region. At nonzero spatial momentum the known quartic term contributes separately as evaluated in [kk-principal-bounce-scaling.md](kk-principal-bounce-scaling.md).

The exact finite-rank correlator, the location of any resolved peak, and a bound at the original $z_b$ remain outside this calculation. The result is an explicit fixed-temperature optical primitive and its nonuniform-core matching scale, with no all-order continuation estimate assumed.
