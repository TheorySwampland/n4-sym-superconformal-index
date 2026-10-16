# Standard Bethe expression and exact canonical pressure

Date: 2026-10-16. The window-entropy proposition remains unresolved. This investigation establishes an obstruction to a proposed lower-bound route: the exact expression associated with a standard Bethe root is exponentially large on an open fugacity region where the complete index has zero canonical pressure. A lower bound from this root therefore requires control of both its contour weight and the complementary sum. In a decomposition retaining the conventional nonzero root term, exponential cancellation is necessary; without a contour-participation theorem, exclusion or a different weight is another possibility. The obstruction is not a counterexample to the specified microcanonical equality.

## Source scope

* [Benini–Milan, 1812.09613v3, §4.3, Eq. (4.40)](https://arxiv.org/html/1812.09613v3#S4.SS3) assumes that solutions outside the selected transformed family are subleading when stating its full-index maximum formula. Its exact-root asymptotics must be distinguished from this additional assumption.
* [González Lezcano–Hong–Liu–Pando Zayas, 2101.12233, §4](https://arxiv.org/html/2101.12233#S4) shows already at rank three that the standard solutions do not reconstruct the exact index.
* [Mamroud, 2212.11925v4, §3, Eq. (3.9)](https://arxiv.org/html/2212.11925v4#S3) computes the standard-root contribution at fixed fugacity, including its order-one prefactor and exponentially small rank correction. Equations (1.2) and (1.4) retain the other contributions explicitly.
* [Cabo-Bizet–Li, 2411.12018v2, §2.4 and §5.2](https://arxiv.org/html/2411.12018v2#S2.SS4) gives a residue treatment of continuous solutions and demonstrates cancellation of low-temperature singular terms at rank three. It supplies no estimate uniform in rank that establishes positive canonical pressure.

No full-index lower-pressure theorem at fixed fugacity in an open black-hole chamber was located in this targeted source search. The concrete result below is stronger than that literature limitation: a blanket lower bound by every standard-root action is false.

## Exact standard expression

Set

\[
p=q=e^{2\pi i\tau},\qquad x_a=e^{2\pi i\Delta_a},\qquad
\Delta_1+\Delta_2+\Delta_3=2\tau-1.
\]

Work in the first bracket chamber

\[
0<\operatorname{Im}(\Delta_a/\tau)<-\operatorname{Im}(1/\tau),
\qquad
0<\operatorname{Im}((\Delta_1+\Delta_2)/\tau)<-\operatorname{Im}(1/\tau).
\tag{1}
\]

For the standard root \(\{1,N,0\}\), the cited fixed-fugacity result reads

\[
B_N=N A(\tau,\Delta)e^{N^2S(\tau,\Delta)}(1+O(e^{-cN})),
\qquad
S=-\pi i\frac{\Delta_1\Delta_2\Delta_3}{\tau^2},
\tag{2}
\]

with

\[
A=\frac{e^{\pi i/12}}{\tau\mathcal I_{U(1)}}
\prod_{k\geq1}\left[
\frac{1-\widetilde q^k}
{(1-\widetilde x_1^k)(1-\widetilde x_2^k)(1-\widetilde x_3^k)}
\right]^2,
\qquad
\widetilde q=e^{-2\pi i/\tau},\quad
\widetilde x_a=e^{2\pi i\Delta_a/\tau}.
\tag{3}
\]

Here \(c>0\) on a compact subchamber of (1); the error can include the corresponding powers of \(\widetilde q/\widetilde x_a\). Every displayed transformed fugacity has modulus below one. The product converges to a nonzero value. The abelian factor is an exponential of an absolutely convergent letter sum in the original convergence chamber, so it is nonzero there as well. This is an asymptotic for the evaluated standard-root expression, rather than only a stationary value of an action. Its contour coefficient is a separate issue discussed below.

## Root-pressure separation in an open region

Take the explicit point

\[
\tau=i,\qquad \Delta_1=\Delta_2=\Delta_3=\frac{-1+2i}{3}.
\tag{4}
\]

It lies strictly inside (1): the three individual ratios have imaginary part \(1/3\), their indicated pair has imaginary part \(2/3\), and \(-\operatorname{Im}(1/\tau)=1\). Also

\[
|\widetilde q|=e^{-2\pi},\qquad |\widetilde x_a|=e^{-2\pi/3},
\qquad
S=\frac{\pi}{27}(2+11i).
\]

Thus (2) gives

\[
\lim_{N\to\infty}\frac1{N^2}\log|B_N|=\frac{2\pi}{27}>0.
\tag{5}
\]

The exact index on the entire fugacity torus through (4) has a different rate. Put \(r=e^{-2\pi/3}\). Its four radii are

\[
(|x_1|,|x_2|,|x_3|,|y|)=(r^2,r^2,r^2,r^3),
\]

and consequently \(|p|=|q|=r^3\), even when their phases differ. For every point on this four-dimensional torus,

\[
|f_m|\leq b_m:=
\frac{3r^{2m}+3r^{4m}+2r^{3m}+2r^{6m}}{(1-r^{3m})^2}.
\tag{6}
\]

Since \(r<1/7\),

\[
b_m\leq\frac{10r^{2m}}{(1-r^3)^2}<11\,7^{-2m}<1.
\]

Apply the rank-uniform character bound already used in the coefficient investigation:

\[
|\mathcal I_{SU(N)}|
\leq
\exp\left(\sum_{m\geq1}\frac{b_m}{m}\right)
\prod_{m\geq1}(1-b_m)^{-1}=:C<\infty.
\tag{7}
\]

For clarity, the exact ingredient in this application is
\(\int_{U(N)}|p_\lambda(U)|^2dU\leq z_\lambda\). Expanding the positive majorant exponential and summing the multiplicities of each part gives the product in (7). The integrand made from \(|\operatorname{Tr}U^m|^2\) is invariant under a common eigenvalue rotation, so its \(SU(N)\) and \(U(N)\) integrals coincide. The exponential prefactor in (7) accounts for the subtraction of one in the adjoint character. No assumption on the phase of the actual gauge integrand enters.

If \(M_N\) is the maximum modulus on this torus, its constant Fourier coefficient is the vacuum coefficient one. Hence

\[
1\leq M_N\leq C,\qquad
\boxed{\lim_{N\to\infty}N^{-2}\log M_N=0
<\lim_{N\to\infty}N^{-2}\log|B_N|=2\pi/27.}
\tag{8}
\]

This is an actual-index obstruction to the inequality “canonical maximum pressure is at least the real action of a standard Bethe root.” The separation holds beyond isolated fugacity values or a Stokes wall.

Indeed the inequalities \(b_1<1\), (1), and \(\operatorname{Re}S>0\) are strict. They persist under small independent complex perturbations of \((\tau,\Delta_1,\Delta_2)\), with \(\Delta_3=2\tau-1-\Delta_1-\Delta_2\). The torus estimate also persists under small independent perturbations of all four radii. Thus there is a relative open complex region in \(p=q\) on which the evaluated standard-root expression grows exponentially while the full index remains bounded in rank.

Define the full complementary contribution simply by \(R_N=\mathcal I_N-B_N\), without making an assumption about how the other Bethe solutions are resolved. Equations (2) and (7) force

\[
\frac{R_N}{B_N}=-1+O(e^{-c_0N^2})
\tag{9}
\]

on a sufficiently small compact neighborhood, for some \(c_0>0\). As written this is an algebraic statement about the defined remainder. It becomes a statement about cancellation among actual residue contributions only after the chosen contour is shown to retain \(B_N\) with its conventional nonzero coefficient.

The comparison uses the explicit standard-root expression in the normalization of (2). Generalized residue representations can assign contour-dependent integer multiplicities to isolated residues; Cabo-Bizet–Li discuss this in §2.2.2–§2.2.3, especially Eq. (28). They identify Hong–Liu roots with the irreducible topological roots and use the conventional \(\kappa I/H\) expression in Eq. (197), but the checked complete residue example there is rank three. Their general discussion explains that determining the contour integers geometrically is difficult and that the unit choice in Eq. (28) was implicit in the earlier formula. No all-rank contour-intersection theorem at (4) was extracted in this investigation.

Accordingly, the unconditional result is the strict pressure separation (8). In the conventional decomposition retaining \(B_N\), the complementary contribution must cancel it to exponential precision; in another contour accounting, nonparticipation or a different weight remains possible. Neither possibility permits a lower bound from the value of \(B_N\) alone. The present argument does not identify a cancellation mechanism or prove that this root participates in every complete representation.

The same construction works along \(\tau=it\), \(\Delta_a=(2it-1)/3\), for every \(t\geq1\). The root rate is

\[
\operatorname{Re}S=\pi\left(\frac{8t}{27}-\frac{2}{9t}\right)>0,
\]

and the small-fugacity majorant only improves as \(t\) grows.

## A sufficient phase-separation certificate

The preceding example does not rule out a lower bound in a suitably controlled deconfined chamber. It rules out obtaining one from the selected root alone. Here is a precise local certificate for a complete expansion.

Let \(n=N^2\), and suppose along a real fugacity-phase direction through \(z_0\) the exact function has a decomposition

\[
F_n(z)=\sum_{j=1}^{m}a_{j,n}(z)e^{nS_j(z)},
\tag{10}
\]

with fixed finite \(m\), fixed holomorphic \(S_j\), and holomorphic, zero-free amplitudes satisfying \(\log|a_{j,n}|=o(n)\) locally uniformly. If the slopes \(s_j=S'_j(z_0)\) are distinct, then for every fixed \(\rho>0\),

\[
\sup_{|t|\leq\rho}|F_n(z_0+t/n)|
\geq c_\rho\max_j|a_{j,n}(z_0)e^{nS_j(z_0)}|
\tag{11}
\]

for all sufficiently large \(n\), with \(c_\rho>0\) independent of \(n\).

To prove this, a local analytic logarithm of each amplitude has derivative \(o(n)\), by the gradient estimate for its harmonic real part. Consequently its ratio at \(z_0+t/n\) and \(z_0\) tends uniformly to one. Taylor expansion then turns (10) into

\[
\sum_j b_{j,n}e^{s_jt}+o(\max_j|b_{j,n}|),
\qquad b_{j,n}=a_{j,n}(z_0)e^{nS_j(z_0)}.
\]

The fixed exponentials \(e^{s_jt}\) are linearly independent. Their supremum norm on \([-\rho,\rho]\) has a strictly positive minimum on the compact coefficient unit sphere \(\max_j|b_j|=1\), proving (11). A remainder is allowed if its norm in this scaled neighborhood is \(o(\max_j|b_{j,n}|)\). In several phase variables one can use a direction separating the finitely many gradients when such a direction exists.

For a growing family, a useful replacement is a quantitative matrix certificate. At selected phase points \(z_{\ell,n}\), form the evaluation matrix

\[
V_{\ell j,n}=
\frac{a_{j,n}(z_{\ell,n})e^{nS_{j,n}(z_{\ell,n})}}
{a_{j,n}(z_0)e^{nS_{j,n}(z_0)}}.
\]

If the complete finite expansion is valid there, and a square such matrix has
\(\|V_n^{-1}\|_{\infty\to\infty}=e^{o(n)}\), then

\[
\max_\ell|F_n(z_{\ell,n})|
\geq e^{-o(n)}\max_j|a_{j,n}(z_0)e^{nS_{j,n}(z_0)}|.
\tag{12}
\]

This follows directly by applying \(V_n^{-1}\) to the vector of exact function values. If a remainder is present, its transformed norm must be smaller than the coefficient vector norm. All points must remain on the same fugacity torus if the desired conclusion concerns that exact canonical pressure.

Polynomially many distinct phases and polynomial separation of their gradients do not suffice in place of (12). For example, let \(m_n=\lfloor n/\log n\rfloor\) and

\[
F_n(z)=e^{ns}(1-e^{z/n})^{m_n}
=\sum_{k=0}^{m_n}(-1)^k\binom{m_n}{k}
e^{n(s+kz/n^2)}.
\tag{13}
\]

The weights are \(e^{o(n)}\), the number of terms is polynomial, and adjacent phase slopes differ by \(n^{-2}\). Nevertheless on any fixed bounded interval of positive length,

\[
\lim_{n\to\infty}\frac1n\log\sup|F_n|=\operatorname{Re}s-1.
\]

Indeed \(\sup|1-e^{z/n}|\) is between positive constants times \(1/n\), and \(m_n\log n/n\to1\). The selected \(k=0\) term has rate \(\operatorname{Re}s\). Equation (13) explains why counting roots or checking pairwise action differences cannot replace a bound on the complete sum.

## Finite-fugacity action and the fixed geometry

Equation (2) gives \(\log B_N=N^2S+\log N+\log A+o(1)\) at fixed fugacity. Thus the finite-fugacity product in (3) does not introduce a new order-\(N^2\) correction that could disagree with the fixed gravitational entropy. It remains essential to evaluate the complete index.

There is also an exact algebraic match on the physical stationary branch, including finite chemical potential. Use the grading radii

\[
\beta_{\rm vec}=\beta(2,2,2,3),\qquad
\tau=u+it,\quad t=\frac{3\beta}{2\pi},\qquad
\Delta_a=\frac{2\tau-1}{3}.
\]

Directly from the cubic action,

\[
\operatorname{Re}S=\frac{\pi t}{27}
\left[8-\frac6{u^2+t^2}+\frac{2u}{(u^2+t^2)^2}\right].
\tag{14}
\]

The already established geometric grading bound in [entropy-bound.md](entropy-bound.md) parameterizes the equal-index ray by

\[
a(z)=\frac{z^2(z-1)}2,\quad
h(z)=6a(z)=3z^2(z-1),\quad
S_{\rm eq}(z)=\frac\pi2(z-1)^{3/2}\sqrt{3z+1},\quad z>1.
\]

Its derivative with respect to grading is

\[
\beta(z)=\frac{dS_{\rm eq}}{dh}
=\frac{\pi\sqrt{z-1}}{(3z-2)\sqrt{3z+1}}.
\]

Set

\[
u(z)=\frac1{2(3z-2)},\qquad
t(z)=\frac{3\sqrt{z-1}}{2(3z-2)\sqrt{3z+1}}.
\]

Substitution gives both phase stationarity and the exact identity

\[
\partial_u\operatorname{Re}S=0,\qquad
\operatorname{Re}S=S_{\rm eq}(z)-\beta(z)h(z)
=\frac{\pi(z-1)^{3/2}(3z^2-3z-2)}
{2(3z-2)\sqrt{3z+1}}.
\tag{15}
\]

These statements follow by elementary differentiation and substitution; no saddle dominance is used. The stationary point is a local maximum along this phase direction when \(z>(2+\sqrt3)/3\), and its value becomes positive when \(z>(3+\sqrt{33})/6\). In particular, the finite-potential standard action agrees exactly with the geometric canonical expression on this branch. The obstruction (8) concerns the unselected analytic continuation of that root and does not alter this algebraic identity.

## Four-charge extraction requirement

Even a full canonical result restricted to \(p=q\) would not directly yield the required four-charge local window. Locally on that submanifold,

\[
y=(x_1x_2x_3)^{1/2},\qquad
x_1^{a_1}x_2^{a_2}x_3^{a_3}y^{a_4}
=\prod_{i=1}^{3}x_i^{a_i+a_4/2}.
\]

It therefore sums the signed coefficients over fibers of \(a\mapsto(2a_1+a_4,2a_2+a_4,2a_3+a_4)\). It does not select \(a_4=0\). Positivity of an absolute norm does not undo this earlier aggregation.

The exposed-point theorem in [envelope.md](envelope.md) supplies a concrete completion criterion for an ordinary black-hole window: prove convergence of the full four-variable canonical pressure on a neighborhood, identify its differentiable gradient, and match its value and gradient to the geometric saddle. An equal-angular computation supplies only a three-dimensional slice of those data. A sufficiently sharp upper estimate for the missing angular tilt could supplement it; that estimate is not provided by (2).

The genuinely dressed plateau still needs a different localization mechanism, because strictly positive canonical costs do not expose it. The new obstruction recommends focusing Bethe analysis on a specific deconfined chamber together with an explicit remainder estimate or evaluation-matrix bound, rather than attempting to infer positive pressure from root existence and generic phases.
