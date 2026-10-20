# Signed scalar contribution from a short eigenvalue arc

Date: 2026-10-20. For a positive real linear field, the scalar conditional integral has a short-arc contribution whose phase stays in an interval of width less than $\pi$ along the balanced fifth-root approach. This gives a signed lower bound for that contribution. An elementary Gaussian comparison also determines its strong-field leading action up to $O(1/c)$. Neither result is a lower bound for the complete scalar integral: cancellation against its complement remains uncontrolled. The physical field has nonzero argument, and the real-field result does not continue to that ray automatically.

The derivation below is new and has not received independent review. It uses the conventions of [finite-beta-conditional-gap.md](finite-beta-conditional-gap.md), with no physical higher-mode source.

## Integral and phase

Set

$$
\alpha=\frac{2\pi}{5},\qquad
\zeta=e^{i\alpha},\qquad
\beta=\frac\pi{\sqrt{15}},\qquad
t_N=\zeta e^{-\delta_N},\qquad
\delta_N=\frac\beta{N^2}.
\tag{1}
$$

For the present proved statements, $c>0$ is real. The scalar function with $a=b=Nc$ is

$$
\mathcal H_N^0(N^2c^2;t)
=\frac{(1-t)^{-N}}{N!(2\pi)^N}
\int_{[-\pi,\pi]^N}
e^{2Nc\sum_i\cos\theta_i}
\prod_{i<j}
\frac{2-2\cos(\theta_i-\theta_j)}
{1-2t\cos(\theta_i-\theta_j)+t^2}\,d\boldsymbol\theta.
\tag{2}
$$

Let $\mathcal C_N(c;a)$ denote the same integral restricted to $[-a,a]^N$, where $0<a<\alpha/2$. This is a fixed arc around the maximum of the real external field; no normalization by $(t;t)_N$ is included.

Write $r=e^{-\delta}$ and $d=\theta_i-\theta_j$. Then the pair denominator is exactly

$$
1-2t\cos d+t^2
=-2r\zeta\,[A_\delta(d)+iB_\delta],
\quad
A_\delta(d)=\cos d-\cos\alpha\cosh\delta,
\quad
B_\delta=\sin\alpha\sinh\delta.
\tag{3}
$$

For all sufficiently large $N$, $A_{\delta_N}(d)>0$ throughout $|d|\le2a$. Apart from one configuration-independent phase, each pair therefore has argument

$$
-\arctan\frac{B_{\delta_N}}{A_{\delta_N}(d)}.
$$

Every value of the whole integrand lies in a sector of angular width at most

$$
W_N(a)=\binom N2\left[
\arctan\frac{B_{\delta_N}}{A_{\delta_N}(2a)}
-\arctan\frac{B_{\delta_N}}{A_{\delta_N}(0)}
\right].
\tag{4}
$$

The field factor is positive real and the scalar self-factor $(1-t_N)^{-N}$ has a fixed phase, so neither increases this width. Moreover,

$$
W_N(a)\longrightarrow W(a)
=\frac{\beta\sin\alpha}{2}
\left[
\frac1{\cos(2a)-\cos\alpha}
-\frac1{1-\cos\alpha}
\right].
\tag{5}
$$

Let $\mathcal A_N(c;a)$ be the integral of the absolute value of the integrand in (2) over $[-a,a]^N$, including the absolute prefactor. If $W(a)<\pi$, rotating the sector midpoint to the positive real axis gives the exact finite-rank comparison, for all sufficiently large $N$,

$$
\boxed{
\cos\frac{W_N(a)}2\,\mathcal A_N(c;a)
\le |\mathcal C_N(c;a)|\le\mathcal A_N(c;a).}
\tag{6}
$$

This is a noncancellation estimate for an actual signed restricted integral. It does not replace the full scalar integral by its absolute value.

## Gaussian lower bound

For $|d|\le2a$, the numerator obeys

$$
2-2\cos d\ge d^2\left(\frac{\sin a}{a}\right)^2.
\tag{7}
$$

The modulus squared of the denominator in (3) is $4r^2(A_\delta(d)^2+B_\delta^2)$. Since $A_\delta(d)>0$ and decreases with $|d|$ on this arc, its maximum is attained at zero. Consequently

$$
|1-2t_N\cos d+t_N^2|\le |1-t_N|^2.
\tag{8}
$$

Finally, $\cos\theta\ge1-\theta^2/2$ for real $\theta$. Combining these bounds gives

$$
\mathcal A_N(c;a)
\ge
|1-t_N|^{-N^2}e^{2cN^2}
\left(\frac{\sin a}{a}\right)^{N(N-1)}
Q_N(c)\,p_N(c;a),
\tag{9}
$$

where

$$
Q_N(c)=\frac1{N!(2\pi)^N}
\int_{\mathbb R^N}\Delta(\boldsymbol\theta)^2
e^{-Nc\sum_i\theta_i^2}\,d\boldsymbol\theta
=\frac{\prod_{j=1}^{N-1}j!}
{(2\pi)^{N/2}(2Nc)^{N^2/2}},
\tag{10}
$$

and $p_N(c;a)$ is the probability that every eigenvalue of this Gaussian ensemble belongs to $[-a,a]$. The Gaussian product integral follows by applying the monic Hermite polynomial norms and the determinant integration identity. Stirling summation gives

$$
\frac1{N^2}\log Q_N(c)
\longrightarrow-\frac12\log(2c)-\frac34.
\tag{11}
$$

The normalized GUE with density proportional to $e^{-N\operatorname{Tr}X^2/2}$ has spectral radius converging to $2$. Thus

$$
c>\frac2{a^2}\quad\Longrightarrow\quad
p_N(c;a)\longrightarrow1.
\tag{12}
$$

Only this elementary GUE edge fact is needed here. For a primary reference proving the relevant largest-eigenvalue result from explicit Gaussian moment formulae, see [Haagerup--Thorbjørnsen, *Random matrices with complex Gaussian entries*](https://www.sciencedirect.com/science/article/pii/S0723086903800361). The scaling in (12) is $X=\sqrt{2c}\,\theta$, so the limiting edge of $\theta$ is $\sqrt{2/c}$.

Define

$$
S_0(c)=2c-\frac12\log(2c)-\frac34-\log|1-\zeta|.
\tag{13}
$$

Equations (6)--(12) prove

$$
\boxed{
\liminf_{N\to\infty}\frac1{N^2}\log|\mathcal C_N(c;a)|
\ge S_0(c)+\log\frac{\sin a}{a},
\qquad
W(a)<\pi,\quad c>2/a^2.}
\tag{14}
$$

For the explicit choice $a=0.55$,

$$
W(0.55)=2.109703299\ldots<\pi,\qquad
2/a^2=6.611570247\ldots,\qquad
\log\frac{\sin a}{a}=-0.050935025\ldots.
\tag{15}
$$

Hence the limiting sector projection factor in (6) is $\cos(W/2)=0.493356774\ldots>0$. These decimal values are illustrative evaluations of the displayed elementary formulas; the formulas and their strict inequalities, rather than a floating-point certification claim, define the bound.

## Strong-field action with a controlled error

The previous lower bound can be paired with an elementary upper bound. Let $c\ge16$ and choose $a=2/\sqrt c\le1/2$. Then $W(a)\le W(1/2)=1.109525989\ldots<\pi$, and $c>2/a^2=c/2$.

On any fixed such arc, replacing $t_N$ by $\zeta$ in the absolute integrand changes its logarithm uniformly by $O(N^2\delta_N)=O(1)$; the denominators stay separated from zero. At the root, put $d_1=1-\cos\alpha$. For $|d|\le1$,

$$
\left|\frac{2-2\cos d}{1-2\zeta\cos d+\zeta^2}\right|
\le\frac{d^2}{|1-\zeta|^2}e^{3d^2}.
\tag{16}
$$

Indeed, after bounding the numerator by $d^2$, the extra factor is $[1-(1-\cos d)/d_1]^{-1}$. Here $d_1>0.69$, $1-\cos1<0.46$, and $-\log(1-u)\le u/(1-u_{\max})$ show that its logarithm is at most $3d^2$. Also

$$
\sum_{i<j}(\theta_i-\theta_j)^2
=N\sum_i\theta_i^2-\left(\sum_i\theta_i\right)^2
\le N\sum_i\theta_i^2,
$$

and

$$
2c\cos\theta\le2c-\left(c-\frac13\right)\theta^2
\qquad (|\theta|\le2/\sqrt c).
\tag{17}
$$

The absolute integral is consequently bounded above, at exponential order, by the full Gaussian integral with $c$ replaced by $c-10/3$. Together with (14), this proves

$$
\boxed{
S_0(c)+\log\frac{\sin(2/\sqrt c)}{2/\sqrt c}
\le\liminf_N\frac{\log|\mathcal C_N(c;2/\sqrt c)|}{N^2}
\le\limsup_N\frac{\log|\mathcal C_N(c;2/\sqrt c)|}{N^2}
\le S_0(c)+\frac12\log\frac{c}{c-10/3}.}
\tag{18}
$$

Both errors are $O(1/c)$ as $c\to+\infty$. This establishes the strong-field leading action for a signed chamber, with explicit error brackets. It neither establishes a limit at each fixed $c$ nor determines the $1/c$ coefficient.

## Root normalization and the global gap

The exact identity $F_N(w;\zeta)=F_{N\bmod5}(w;\zeta)$, where $F_N=(t;t)_N\mathcal H_N^0$, does not imply cancellation of the short-arc contribution inside the unnormalized $\mathcal H_N^0$. At fixed $N$, the short-arc integral is analytic in $t$ near $\zeta$. Multiplication by $(t;t)_N$ kills it at the root when $N\ge5$. Singular regions containing scalar pole strings can supply the divergent powers of $\delta^{-1}$ that survive this normalization.

Along $\delta_N=\beta/N^2$, however, $\log|(t_N;t_N)_N|=O(N\log N)$. The normalized and unnormalized short-arc contributions therefore have the same $N^2$ rate. The fixed-rank root collapse is compatible with (14) and (18); the order of limits matters.

For real $c$, the formal modulus energy on probability measures is

$$
E_c(\rho)=2c\int\cos\theta\,d\rho(\theta)
-\sum_{m\ge1}\frac{1-\cos(m\alpha)}m|\rho_m|^2.
\tag{19}
$$

This is a concave quadratic functional wherever the energy is well defined. Its flat signed directions are fivefold rotation-invariant measures. If a short-arc equilibrium and its global Euler inequality could be established, a nonzero flat perturbation could not stay supported on that arc. This suggests a route to uniqueness and global dominance at sufficiently large real $c$. It has not been carried out here, and the regulator-dependent resonance singularities still require control.

The scalar total-variation estimate used in this chamber argument suppresses a region with a fixed macroscopic deficit in $N^{-1}\sum_i\cos\theta_i$ when $c$ is sufficiently large. It does not relatively suppress a configuration with just one outlying eigenvalue. Thus this estimate alone cannot subtract the full complement from the chamber lower bound.

The subsequent [global equilibrium theorem](finite-beta-scalar-equilibrium.md) establishes the short-arc equilibrium and global Euler inequality described above. The [all-outlier determinant estimate](finite-beta-scalar-global-tail.md) then controls the complete complement, including a single outlier, for every fixed real $c\ge200$. It upgrades the chamber result to the [complete scalar pressure theorem](finite-beta-scalar-pressure.md). The physical complex-field problem below remains unresolved.

## Complex-field prospect

The physical ray is $c=\sqrt{g_1(0)}\,r$, with

$$
\sqrt{g_1(0)}=1.888527682\ldots+0.374701025\ldots i,
\qquad \arg c=0.195865354\ldots.
\tag{20}
$$

For this ray the source in (2) has a configuration-dependent phase of order $N^2$. Equation (6) no longer follows. Analyticity at each finite $N$ cannot continue a lower bound or exclude zeros uniformly in $N$.

After a local contour change $\theta=x/\sqrt{2c}$, the analytic interaction is a perturbation of the Gaussian matrix integral. For small difference $d$,

$$
\log\frac{2-2\cos d}{1-2t\cos d+t^2}
=2\log d-2\log(1-t)
+\left(-\frac1{12}-\frac{t}{(1-t)^2}\right)d^2+O(d^4).
\tag{21}
$$

Formal planar Gaussian perturbation then predicts

$$
S_{\mathrm{formal}}(c;t)
=2c-\frac12\log(2c)-\frac34-\log(1-t)
-\frac{t}{2c(1-t)^2}+O(c^{-2}).
\tag{22}
$$

The source quartic term and the Haar $d^2$ term cancel at order $1/c$. At $t=\zeta$, the remaining coefficient is $1/[8\sin^2(\pi/5)]=0.361803398\ldots$. Equation (22) is not a proved complex asymptotic.

Existing theorems identify concrete ingredients but do not directly supply the missing statement:

* [Guionnet--Maurel-Segala, *Second order asymptotics for matrix models*](https://arxiv.org/abs/math/0601040), treats convex small perturbations of Gaussian matrix models. The stated real-measure framework does not by itself give a lower bound for the complex two-trace integral produced by (21).
* [Borot--Guionnet--Kozlowski, *Large-N asymptotic expansion for mean field models with Coulomb gas interaction*](https://arxiv.org/abs/1312.6664), allows analytic many-body interactions under off-criticality and local strict convexity. Its introduction explicitly distinguishes the extension to complex interactions from the proved real-probability setting. The short-arc kernel is analytic after its Coulomb singularity is removed, so this is a useful local real-model framework once its equilibrium hypotheses are verified.
* [Guionnet--Kozlowski--Little, 2411.10610v2, Section 5](https://arxiv.org/html/2411.10610v2#S5), proves a constant lower bound for the ratio of a complex partition function to its modulus integral on an appropriate one-cut $S$-curve. The critical-measure condition removes the linear phase fluctuation; the remaining quadratic fluctuation converges to a nonzero Gaussian Fredholm determinant. Its theorem concerns polynomial one-body potentials and ordinary Vandermonde interaction, so application to (21) requires an extension to the analytic two-body term.
* [Krajewski--Rivasseau--Sazonov, 1910.13261](https://arxiv.org/abs/1910.13261), proves analyticity uniform in matrix size for stable Hermitian models with single-trace even interactions. The scalar kernel here generates a convergent local series of products of two traces and involves a cutoff or contour restriction. No direct reduction to that theorem has been supplied.

A promising next argument is therefore to construct the strong-field critical curve, establish the real-model concentration and fluctuation theorem for its analytic pair perturbation, and adapt the quadratic-phase argument of 2411.10610. One must also show that the deformed local integral represents the intended chamber contribution up to a controlled boundary term, and prove global outlier suppression before claiming an asymptotic for the complete scalar function. None of these complex or global steps is asserted as completed by the real-field chamber bound.
