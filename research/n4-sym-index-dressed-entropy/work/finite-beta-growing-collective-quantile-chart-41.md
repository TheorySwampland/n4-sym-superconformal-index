# A growing collective chart at the triangular quantiles

Date: 2026-10-25. The finite-rank collective construction extends to both reflection parities, with fixed branch masses, fixed endpoints, and exact finite-rank trace. Its dimension may grow explicitly as (4\lfloor N^{1/32}\rfloor-2). On this chart the Hessian of the complete physical pair action converges, relative to its smallest singular value, to the constrained folded-density Hessian.

The construction concerns derivatives of an actual holomorphic map into the eigenvalue configuration space. It does not locate a critical configuration, control its remaining particle directions, or assign an integration-cycle coefficient. In particular, an invertible Hessian of a nonlinear pullback at these approximate configurations is not an invertible full particle Hessian. The new deduction awaits separate independent review.

## Density and constraint

Keep all the physical coefficients and the original regulator (\delta_N=\beta/N^2) of [the complete folded action](finite-beta-complex-folded-action-27.md). For a cutoff (M\ge2), put

\[
\begin{aligned}
f(x)&=\sum_{m=1}^M\bigl(A_m\cos(2\pi mx)+B_m\sin(2\pi mx)\bigr),\\
\nu(x)&=\sum_{m=1}^M\bigl(C_m\cos(2\pi mx)+D_m\sin(2\pi mx)\bigr).
\end{aligned}
\tag{1}
\]

The (C_m) in (1) are density coordinates, not the complete modular source coefficients. The latter are denoted (C_m^{\rm src}) below. Impose the two real-linear constraints, complexified for the holomorphic chart,

\[
\sum_{m=1}^M\frac{B_m}{m}=0,
\qquad
\sum_{m=1}^M C_m=0.
\tag{2}
\]

Use any real orthonormal coordinate system (\theta\in\mathbb C^{d_M}) on this subspace, where (d_M=4M-2). Its Euclidean norm is the norm of the original coefficient vector. Define the density on the two real half intervals by

\[
\begin{aligned}
\mu_\theta(x)&=(1-x)(1+f(x))+\nu(x),&&0<x<1,\\
\mu_\theta(x-1)&=x(1+f(x))-\nu(x),&&0<x<1.
\end{aligned}
\tag{3}
\]

The first constraint fixes each branch mass to (1/2): the only nonzero contribution to (\int_0^1x f(x)\,dx) is (-\sum_m B_m/(2\pi m)). The second constraint makes (\nu(0)=\nu(1)=0), so both outer densities vanish linearly. The two values at the central seam agree. Total mass and the continuum first moment are exactly one and zero, respectively; the latter follows from (\int_0^1\nu=0).

On each half interval one can write

\[
\mu_\theta(s)=T(s)(1+h_\theta(s)),
\qquad T(s)=1-|s|.
\tag{4}
\]

Endpoint division in (\nu(x)/(1-x)) or (\nu(x)/x) is removable. On complex neighborhoods of the respective closed half intervals of width (c/M), trigonometric differentiation and Cauchy--Schwarz give, for (0\le j\le2),

\[
\|h_\theta^{(j)}\|_\infty
\le C_j M^{j+2}\|\theta\|_2.
\tag{5}
\]

For example, after using the zero endpoint value, the divided sine/cosine sum is the integral of its derivative along the segment to that endpoint. Its (j)-th derivative costs one more frequency power. The sharper power is (M^{j+3/2}); (5) deliberately uses an integer upper bound. The exponential factor in the complex strip is bounded independently of (M).

## Quantitative transport

Let (F_\theta(s)=\int_{-1}^s\mu_\theta), with the two analytic half-interval definitions. There are absolute constants (c,C>0), independent of (M), such that for

\[
\|\theta\|_2<cM^{-3}
\tag{6}
\]

the equation

\[
F_\theta(S_\theta(s))=F_0(s)
\tag{7}
\]

has a branch, holomorphic in (\theta), satisfying

\[
\begin{gathered}
S_\theta(-1)=-1,\qquad S_\theta(0)=0,\qquad S_\theta(1)=1,\\
\|S_\theta-\operatorname{id}\|_{C^1}
+\|S_\theta''\|_{L^\infty((-1,0)\cup(0,1))}
\le C M^4\|\theta\|_2.
\end{gathered}
\tag{8}
\]

The first derivative agrees at the central seam. No uniform second derivative across that seam is required.

Here is a quantitative inverse construction. On the positive half interval, write the density perturbation as ((1-s)h_\theta(s)). Its primitive, taken from the fixed right endpoint, is (-(1-s)^2 H_\theta(s)), with (\|H_\theta^{(j)}\|\le C_jM^{j+2}\|\theta\|_2). The same primitive vanishes at the central endpoint because the branch mass is fixed. Continue from (F_0) to (F_{t\theta}), (0\le t\le1), by

\[
\frac{d}{dt}S_{t\theta}(s)
=-\frac{(F_\theta-F_0)(S_{t\theta}(s))}
{\mu_{t\theta}(S_{t\theta}(s))}.
\tag{9}
\]

The endpoint factors cancel, making this a holomorphic vector field vanishing at both endpoints of the half interval. Its displacement is (O(M^2\|\theta\|_2)), and its first two spatial derivatives are bounded using (5), with the second at most (CM^4\|\theta\|_2). Condition (6) retains a narrower complex strip of width (c'/M) and keeps (1+t h_\theta) away from zero. Standard integration of this explicit vector field and its differentiated equations proves (7)--(8). The negative half interval is identical. The common central density gives the matching first derivative. This proof also supplies holomorphic dependence for complex coordinates; positivity is used only to identify the transport for real coordinates.

Fix a sufficiently small positive tilt (\eta), and reduce the coordinate ball to

\[
\|\theta\|_2<R_{M,\eta},
\qquad R_{M,\eta}=c\eta M^{-4}.
\tag{10}
\]

Then the (C^1) perturbation is at most a small constant times (\eta). All nonzero integer pair divisors remain separated by a constant times (\eta), the diagonal quotient stays near one, and all complete chiral factors retain the same strip as [the fixed-mode construction](finite-beta-quantile-collective-hessian-27.md).

## Actual finite-rank map

Let (s_i=Q_T((i-\tfrac12)/N)) be the original triangular midpoint quantiles. Define

\[
\begin{aligned}
\overline S_N(\theta)&=\frac1N\sum_{i=1}^N S_\theta(s_i),\\
r_i(\theta)&=e^{i\eta}\bigl(S_\theta(s_i)-\overline S_N(\theta)\bigr),
\qquad z_i(\theta)=p^{r_i(\theta)}.
\end{aligned}
\tag{11}
\]

This map has (\sum_i r_i=0) and (\prod_i z_i=1) at every integer rank. In contrast to the reflected construction, the uncentered discrete mean need not vanish. The common centering in (11) changes no pair difference and hence changes neither the pair action nor its derivatives. Odd rank causes no ambiguity: (S_\theta(0)=0) is fixed by the two branch masses.

The map is an immersion at zero whenever (M^{10}/N\to0). To see this quantitatively, let (\dot\mu) be a density tangent and (v=\dot S). Then

\[
\dot\mu=-(Tv)',\qquad
\int_{-1}^1Tv=0.
\tag{12}
\]

The second identity follows by integrating the zero first-moment variation. The reconstruction (3) and orthogonality give

\[
c\|\theta\|_2\le\|\dot\mu\|_2\le C\|\theta\|_2,
\qquad \|\dot\mu'\|_2\le CM\|\theta\|_2.
\tag{13}
\]

The derivative is understood on the two half intervals. The density tangent is continuous at zero and vanishes at the two outer endpoints, so integration by parts has no seam or endpoint term. Consequently

\[
\|\dot\mu\|_2^2
\le\|\dot\mu'\|_2\|Tv\|_2,
\qquad
\int_{-1}^1T|v|^2\ge cM^{-2}\|\theta\|_2^2.
\tag{14}
\]

The tangent bound from (8) gives (\|v\|_{C^1}\le CM^4\|\theta\|_2). Triangular midpoint sampling has Wasserstein distance (O(N^{-1})) from (T(s)\,ds): couple each midpoint to its probability cell and sum cell width divided by (N). Hence its error on the tangent Gram matrix is at most (CM^8/N), while its mean error is at most (CM^4/N). After the discrete centering in (11), (14) therefore gives

\[
\frac1N\sum_i
\left|v(s_i)-\frac1N\sum_jv(s_j)\right|^2
\ge c' M^{-2}\|\theta\|_2^2
\tag{15}
\]

as soon as (M^{10}/N) is sufficiently small. This proves immersion, rather than inferring it from a pullback Hessian at a nonstationary point.

## Uniform action comparison

Let (K_{\delta,\eta}(s)) be the complete logarithm at (p^{e^{i\eta}s}), continued from the same positive-tilt sheet. Set

\[
\begin{aligned}
\mathcal A_{N,M,\eta}(\theta)
&=\frac1{N^2}\sum_{i<j}K_{\delta_N,\eta}
\bigl(S_\theta(s_i)-S_\theta(s_j)\bigr),\\
\mathcal B_{\delta,M,\eta}(\theta)
&=\frac12\iint K_{\delta,\eta}(s-t)
\mu_\theta(s)\mu_\theta(t)\,ds\,dt.
\end{aligned}
\tag{16}
\]

The second expression is exactly quadratic in the coordinates. For real coordinates, transport identifies it with the corresponding continuum eigenvalue action. Holomorphic continuation extends that identity to (10). Uniformly throughout that ball,

\[
\sup_{\|\theta\|<R_{M,\eta}}
|\mathcal A_{N,M,\eta}-\mathcal B_{\delta_N,M,\eta}|
\le C Q_{N,\eta},
\quad
Q_{N,\eta}=N^{-1/2}+\frac{\log(N+1)}N+\frac1{N\eta}.
\tag{17}
\]

The constant is now independent of the cutoff. Indeed, on (10), (8) bounds the transported map and its piecewise second derivative uniformly. After removing the fixed diagonal logarithm, the pair kernel has Lipschitz bound (C/\eta); the nonzero integer factors supply the only inverse-tilt loss. Its midpoint quadrature therefore costs (C/(N\eta)). The remaining fixed diagonal logarithm has the (O(N^{-1/2}+N^{-1}\log(N+1))) estimate already proved in the fixed-mode construction. Its diagonal regular part is bounded uniformly. These are precisely the estimates used there, with their cutoff dependence absorbed into (10).

The boundary Hessian (H_M(\delta)) is the constrained Hessian of

\[
\sum_{m=1}^M
\left[\frac{E_m}{4}(A_m^2+B_m^2)
+\frac{i\ell_m}{2}(A_mD_m-B_mC_m)\right],
\quad
\ell_m=C_m^{\rm src}-\frac1m,
\quad E_m=V_m^{\rm src}-\frac1m-\frac{i}{2\pi m^2}.
\tag{18}
\]

[The constrained Hessian theorem](finite-beta-fixed-population-folded-hessian-41.md) proves

\[
\sigma_{\min}(H_M(\delta))\ge c/M,
\qquad \|H_M(\delta)\|\le C,
\tag{19}
\]

uniformly over the original regulator interval.

The boundary passage has an operator estimate independent of (M). The logarithmic kernel difference on ([-2,2]) has (L^1) norm at most (C\eta(1+|\log\eta|)). The map from the orthonormal coefficient vector to the two-branch density has bounded (L^2) norm by (3). Young's convolution inequality therefore bounds the Hessian difference by the same quantity. This avoids estimating the supremum of each individual trigonometric mode and then summing over modes. The complete-source regulator correction is (O(N^{-2})) in the same operator norm.

Finally, Cauchy differentiation on the Euclidean ball (10), followed by polarization, bounds the second derivative of the difference in (17) by (CQ_{N,\eta}/R_{M,\eta}^2). No dimension factor is needed. Thus, writing (H_{N,M,\eta}=D^2\mathcal A_{N,M,\eta}(0)),

\[
\boxed{
\|H_{N,M,\eta}-H_M(0)\|
\le C\left[
\eta(1+|\log\eta|)+M^8\eta^{-2}Q_{N,\eta}+N^{-2}
\right].
}
\tag{20}
\]

The same reasoning gives

\[
\|D\mathcal A_{N,M,\eta}(0)\|
\le C\left[
\eta(1+|\log\eta|)+M^4\eta^{-1}Q_{N,\eta}
\right],
\tag{21}
\]

because the limiting triangular density has zero first variation on this constrained space.

For a fixed cutoff, the first tilt derivative can be identified more precisely. Let (a) replace (e^{i\eta}) in (16), and differentiate from (\operatorname{Im}a>0) at (a=1). Dilation of the triangular measure has density tangent

\[
\dot\mu_{\rm dil}(s)=-(sT(s))'=2|s|-1,
\qquad -1<s<1.
\tag{21a}
\]

Its folded mass variation is zero and its lift variation is (2x-1), with sine coefficients (-2/(\pi m)). This tangent preserves branch mass and trace, but its outer endpoint values do not vanish; it is not a tangent of the fixed-endpoint chart. The boundary kernel and its first dilation derivative act on the compactly supported pair test functions as the usual logarithmic boundary distributions. Integration by parts is legitimate because (T) vanishes at the outer endpoints; it retains the internal contact term. Equivalently, truncate the finitely many logarithmic contacts before integration by parts and take their positive-tilt distributional limits. The convolution of a triangular density and a fixed chart tangent has the required continuous first derivative.

The mixed derivative of the action is the boundary Hessian pairing of (21a) with the chart tangent. The additional first variation produced by dilating the chart tangent is zero: its total mass and first moment vanish, and the triangular first variation is constant on the mass/trace-preserving space. Using (18) therefore gives the exact fixed-cutoff formula

\[
\left.\partial_a D_\theta\mathcal B_{\delta,M,a}(0)\right|_{a=1}
[\dot\theta]
=-\frac{i}{\pi}\sum_{m=1}^M\frac{\ell_m}{m}\dot A_m.
\tag{21b}
\]

In particular the first tilt gradient is supported only on the reflected folded-mass coordinates, with components (\ell_m/(\pi m)). The formal first-order correction inside a fixed Fourier section has

\[
A_m=B_m=C_m=0,
\qquad D_m=\frac{2i\eta}{\pi m}+o_M(\eta).
\tag{21c}
\]

This is the truncated inverse dilation: in the interior its lift variation approaches (-i\eta(2x-1)), while every finite section still vanishes at the endpoints. Formula (21c) identifies the endpoint layer that a uniform nonlinear continuation must retain. It does not bound its remainder as (M\to\infty), preserve a common divisor neighborhood for the correction, or improve (21) in the growing-cutoff theorem.

## Explicit growing section

Choose

\[
M_N=\lfloor N^{1/32}\rfloor,
\qquad \eta_N=N^{-1/16}.
\tag{22}
\]

For all sufficiently large integer ranks, the chart is an immersion of dimension (4M_N-2\le N-1). Equations (19)--(20) imply

\[
\begin{aligned}
\|H_{N,M_N,\eta_N}-H_{M_N}(0)\|
&=O(N^{-1/16}\log N),\\
\|H_{M_N}(0)^{-1}(H_{N,M_N,\eta_N}-H_{M_N}(0))\|
&=O(N^{-1/32}\log N)\longrightarrow0,\\
\sigma_{\min}(H_{N,M_N,\eta_N})&\ge c' N^{-1/32}.
\end{aligned}
\tag{23}
\]

Thus a power-growing collection of both parity sectors has a nondegenerate physical pullback Hessian, with every modular mode and the original regulator retained. On the logarithm branch obtained from the relative matrix near the identity, the determinant also satisfies

\[
\left|\log\frac{\det H_{N,M_N,\eta_N}}{\det H_{M_N}(0)}\right|
\le C M_N^2N^{-1/16}\log N=O(\log N).
\tag{24}
\]

For example, this follows from the convergent trace-log series and its bound by dimension times the relative operator error. Equation (24) controls the quadratic determinant of this coordinate section. It is not a determinant formula for all particle fluctuations or for their induced integration measure.

The gradient bound is only (O(N^{-1/16}\log N)), whereas the available coordinate radius in (10) is of order (N^{-3/16}). Together with the inverse cost (M_N), these bounds do not place a Newton correction inside that radius. No critical-point existence statement follows. The same missing ingredient remains for the full physical integral: one needs a critical configuration, a compatible cycle with its measure, and signed control of the complementary directions and regions.
