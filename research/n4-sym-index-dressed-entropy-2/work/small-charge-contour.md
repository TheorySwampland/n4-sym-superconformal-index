# Direct contour test at small dressed charge

Date: 2026-10-28. Status: completed signed angular-fiber asymptotics and precise obstructions to angular-only contour control and local radial descent. No bound for the full signed complementary coefficient array is established. The entry, sixth continuation, conjugate-electric tube, gravitational tolerance and angular-radius comparison were read. Two analytic specialists developed the fiber and radial results. No numerical scan or independent review was performed.

## Result

At each of the targets

\[
\alpha_{2/9}=\left(1,\frac{1035}{21296},\frac{1035}{21296},0\right),
\qquad
\alpha_{1/4}=\left(1,\frac{544}{3375},\frac{544}{3375},0\right),
\tag{1}
\]

there is an explicit smooth positive gauge density in the complement of the known conjugate-electric tube. Its transverse response matches the extracted charges exactly. More strongly, the entire signed angular constant term at that configuration has a unique nondegenerate saddle and an evaluated nonzero amplitude, with the full physical source retained.

If \(\mathcal P_N(U)\) denotes this complete \(p\)-fiber period, then for **every** scalar approach \(r_N\to1\),

\[
\boxed{
\liminf_N N^{-2}\log\int dU\,|\mathcal P_N(U)|
\ge
\begin{cases}
\displaystyle E_{2/9}=\frac{805}{17424},&t=2/9,\\[4pt]
\displaystyle E_{1/4}=\frac{5539985177}{39682890675},&t=1/4.
\end{cases}}
\tag{2}
\]

After the remaining electric Cauchy weight, both values exceed the corresponding gravitational entropy. Therefore changing the \(p\)-radius or using an arbitrary homologous \(p\)-only contour, even one depending on the gauge configuration, cannot close the complementary-phase estimate if a gauge modulus is taken afterward. Retaining residues of any crossed poles returns the same completed fiber and does not evade (2).

The same witnesses are strict local minima in all three transverse radial directions. Thus the established charge-response flow is stationary there, and small radial changes alone do not lower their coefficient action.

These are limitations of specified estimates, not coefficient lower bounds. A finite common-radius move to \(3/4\) lowers each fixed witness below gravity. Genuine signed gauge/electric cancellation and a complete contour using finite radial changes remain available; their global complement and transition regions are not controlled here.

The detailed proofs are [the radial calculation](../tmp/small-charge-radial-witness.md) and [the completed angular-fiber calculation](../tmp/small-charge-p-fiber.md).

## Direct scalar-radius freedom

A direct coefficient estimate may use any sequence \(0<r_N<1\) with \(r_N\to1\). At a fixed intensive scalar charge,

\[
\frac1{N^2}\log r_N^{-a_1}
=-\frac{a_1}{N^2}\log r_N\longrightarrow0.
\tag{3}
\]

Thus radii such as \(e^{-1/\sqrt N}\) or \(e^{-1/\log N}\) are legitimate candidates for a new direct Cauchy bound. This statement does not identify their all-phase pressure with the pressure at the earlier regulator. The result (2) deliberately allows this larger freedom.

At angular charge zero, a \(p\)-radius change has no Cauchy cost. The [convexity theorem](angular-radius-convexity.md) nevertheless compares only complete torus suprema. The argument below instead completes the signed \(p\) integral first and evaluates its actual period; it does not replace the direct coefficient problem by that supremum comparison.

## Exact physical angular fiber

For either radius \(t\), put

\[
c_t=\frac{1-it}{1+it},\qquad
x_*=c_t^2,\quad u=v=-it,\quad p_*=itc_t.
\tag{4}
\]

Then \(p_*^2=x_*uv\). The electric phase sum is \(-\pi\), so this point and a fixed open neighborhood lie outside the removed tube \(|\arg u+\arg v|\le1/50\).

For arbitrary \(r_N\to1\), use

\[
x_N=r_Nx_*,\qquad
p_N=\sqrt{r_N}\,p_*,\qquad
p=p_Ne^{i\chi},\quad q=p_Ne^{-i\chi}.
\tag{5}
\]

The physical relation \(q=x_Nuv/p\) is exact. This circle is homologous to the usual angular Cauchy circle inside \(|x_Nuv|<|p|<1\); the radial homotopy crosses no pole.

Set \(n=N^2\), \(\chi_m(U)=|\operatorname{Tr}U^m|^2-1\), and retain

\[
f_m=x_N^m+g_m,
\quad
S_N(U)=\sum_{m\ge1}\frac{x_N^m}{m}\chi_m(U),
\]
\[
\Phi_N(U,\chi)=\frac1n\sum_{m\ge1}
\frac{g_m(x_N,u,v,p_Ne^{i\chi})}{m}\chi_m(U).
\tag{6}
\]

The actual angular constant term is

\[
\mathcal P_N(U)
=e^{S_N(U)}\frac1{2\pi}\int_{-\pi}^{\pi}
e^{n\Phi_N(U,\chi)}\,d\chi.
\tag{7}
\]

Every mode uses the complete physical letter. The original SU subtraction remains in \(\chi_m\). Exact \(p\leftrightarrow q\) symmetry implies

\[
\Phi_N(U,-\chi)=\Phi_N(U,\chi),\qquad
\partial_\chi\Phi_N(U,0)=0
\tag{8}
\]

at every rank and gauge configuration. The finite-rank saddle is therefore exactly at the paired angular point; no displacement of an approximate stationary point is assumed.

## Charge-matched density

Write \(B\) for either target's second and third charge. At \(t=2/9\), choose

\[
w_1=\frac{39445}{373248}<\frac19,
\qquad
d\rho=\left(1+2\sqrt{w_1}\cos\varphi\right)
\frac{d\varphi}{2\pi}.
\tag{9}
\]

Its only nonzero positive Fourier moment is \(z_1=\sqrt{w_1}\). At \(t=1/4\), choose

\[
\sigma^2=\frac{6730007481}{11287577792}<\frac35,
\qquad
d\rho=\left(1-\sigma+\sigma\frac{|1+e^{i\varphi}|^4}{6}\right)
\frac{d\varphi}{2\pi}.
\tag{10}
\]

Its positive moments are \(z_1=2\sigma/3\), \(z_2=\sigma/6\), and zero thereafter. Both densities are smooth and bounded above and below by positive constants.

With \(D=(u\partial_u,v\partial_v,p\partial_p)\), and with \(q=xuv/p\) imposed before differentiating, direct rational evaluation gives

\[
\operatorname{Re}\sum_{m\ge1}\frac{Dg_m}{m}|z_m|^2
=(B,B,0).
\tag{11}
\]

Their complete scalar/Haar energies are exactly the two numbers in (2). Finite Fourier support here is a property of the probability density; the source itself is never truncated.

## Entire angular saddle

At the boundary phase (4), write

\[
p_*=A+iB_p,
\quad A=\frac{2t^2}{1+t^2},
\quad B_p=\frac{t(1-t^2)}{1+t^2}.
\]

Since \((1-x_*)(1+it)^2=4it\), the full first-mode expression is

\[
f_1(\chi)-1=-\frac{4it}{1-2p_*\cos\chi+p_*^2}.
\]

For \(c=\cos\chi\), \(y=c-A\), its real part is

\[
\operatorname{Re}(f_1(\chi)-1)
=\frac{8tB_p y}
{(1-t^2)^2-4A(1-t^2)y+4t^2y^2}.
\tag{12}
\]

The derivative in \(c\) is positive for every \(-1\le c\le1\) when \(t\le1/4\), because its sign is that of
\((1-t^2)^2-4t^2y^2>0\). Hence the first-mode real part has a unique global maximum at \(\chi=0\), where

\[
\operatorname{Re}f_1''(0)
=-\frac{8t^2(1+t^2)}{(1-t^2)^3}<0.
\tag{13}
\]

This proves the global saddle statement for (9). For (10), the second mode remains small enough to retain it. The helper proves, uniformly in \(\chi\),

\[
\operatorname{Re}(f_1(0)-f_1(\chi))
>\frac1{12}(1-\cos\chi),
\]
\[
\frac1{32}|f_2(\chi)-f_2(0)|
\le\frac{2312}{50625}(1-\cos\chi)
<\frac1{20}(1-\cos\chi).
\]

Since \(z_2^2=z_1^2/16\), the full limiting action satisfies

\[
\operatorname{Re}[\Phi(0)-\Phi(\chi)]
>\frac{z_1^2}{30}(1-\cos\chi)
\quad(0<|\chi|\le\pi).
\tag{14}
\]

Thus both targets have a strictly dominant, nondegenerate complex saddle on the entire original angular circle.

Choose well-spaced quantile eigenangles for either density and a box of width \(N^{-5}\) around them. Strict transverse analyticity gives uniform convergence of \(\Phi_N\) and every fixed number of its \(\chi\)-derivatives, retaining the entire regular source. Equation (8) keeps the finite-rank saddle at zero. A uniform complex Laplace expansion therefore gives the **signed full period**

\[
\boxed{
\mathcal P_N(U)
=\frac{
\exp\left[\sum_{m\ge1}
f_m(x_N,u,v,p_N)\chi_m(U)/m\right]
}{\sqrt{2\pi N^2\mathfrak d_N(U)}}
\left[1+O(N^{-2})\right],
\qquad
\mathfrak d_N=-\partial_\chi^2\Phi_N(U,0).}
\tag{15}
\]

Here \(\operatorname{Re}\mathfrak d_N\) is bounded below by a positive constant, and the square root is the continuous branch with positive real part. The error is relative and uniform on the boxes. The rest of the angular circle is exponentially smaller. This proves eventual nonvanishing of the completed fiber, rather than only locating a saddle action.

## Full gauge estimate after angular integration

The Haar energy of the quantile configurations converges to that of \(\rho\), with normalized diagonal error \(O(\log N/N)\). For the pure scalar factor, no rate restriction on \(r_N\to1\) is needed for the lower estimate. The shifted inverse logarithm

\[
-\log|1-r_Ne^{id}|
\]

is bounded below by \(-\log2\). Truncate it above, take the uniform empirical limit on the boxes, and then remove the truncation. This retains possible scalar contacts and proves the required lower scalar energy. All regular pair terms converge uniformly. The SU scalar factor, Weyl normalization and box volume have only subquadratic logarithmic cost at the fixed nontrivial scalar phase.

Applying (15) on those boxes proves (2) through every integer rank. The source and scalar factors remain the original ones. Central-phase invariance only permits the usual U eigenvalue coordinates for the normalized SU integral; it does not add a U(1) theory.

The strict saddle and energy gaps persist in an open neighborhood of the scalar and electric phases in (4). Consequently the same obstruction applies when a modulus is subsequently integrated over the remaining Cauchy phases, rather than only to a pointwise phase supremum.

At the corresponding targets, the coefficient estimator has rate at least

\[
2B(-\log t)+E_t.
\tag{16}
\]

The radial helper proves the explicit comparisons

\[
2B\log(9/2)+E_{2/9}-S_{2/9}
>\frac{269B}{567}>0,
\]
\[
2B\log4+E_{1/4}-S_{1/4}
>\frac{34B}{105}>0.
\tag{17}
\]

These compare with the actual gravitational entropies
\(S_{2/9}=\pi\sqrt{2115}/968\) and
\(S_{1/4}=8\pi\sqrt2/75\), not only with sufficient pressure ceilings. They do not lower-bound either original signed coefficient array.

## Local radial minimum and finite escape

Use three independent logarithmic radial displacements

\[
u\mapsto ue^{-a-b},\quad v\mapsto ve^{-a+b},\quad
p\mapsto pe^{-a-c_r},\quad q\mapsto qe^{-a+c_r}.
\tag{18}
\]

For the finite-moment coefficient action including its Cauchy weight, (11) makes the gradient zero. Its exact Hessian at the first target is

\[
\operatorname{diag}\left(2B,\frac{77B}{81},\frac{85B}{81}\right)>0.
\tag{19}
\]

At the second target the Hessian divided by \(B\) is

\[
\operatorname{diag}\left(
\frac{125119123148}{62258046259},
\frac{638201055}{705473612},
\frac{274188819377}{249032185036}\right)
>\operatorname{diag}\left(2,\frac9{10},\frac{11}{10}\right).
\tag{20}
\]

Thus the squared charge-residual penalty vanishes, its exact radial gradient flow is stationary, and sufficiently small nonzero transverse radial displacements raise the pointwise coefficient action. Nearby phase points have nearby strict radial minima by the implicit-function theorem. This is a statement about the established contour upper functional; it is not gauge stationarity.

The obstruction is genuinely local in radius. Keeping these phases and densities but changing the common transverse radius to \(r=3/4\) gives

\[
E_{2/9}(r)/B<21/10,\qquad E_{1/4}(r)/B<19/10.
\]

Since \(-2\log(3/4)<2/3\), both resulting endpoint coefficient actions are below the actual gravitational entropy. The complete inner transverse coefficient permits this common-radius change without a pole crossing. It does not bound the other phases, other gauge measures, or an adaptive contour's transition regions. A finite radial construction may therefore evade the local minima, but its full complement still has to be estimated.

## Remaining complement

The result excludes angular-only contour deformation followed by gauge modulus at the two stated electric radii, even after the angular integral's cancellations are completed. It also excludes local charge-response descent at the explicit matched configurations. The obstruction survives every scalar radius approach allowed by the direct coefficient problem.

It does not exclude a coupled gauge/electric contour, cancellation in the signed gauge integral after (15), electric-phase cancellation, or a finite phase-dependent radial construction. No complete complementary coefficient or Gaussian upper bound below gravity has been obtained. The two helpers preserve the evaluated conditional period, the precise estimator limitation, and the finite radial escape so that none is mistaken for a statement about the original entropy itself.
