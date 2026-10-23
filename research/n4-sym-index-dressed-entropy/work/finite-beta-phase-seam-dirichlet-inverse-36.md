# A maximum-norm inverse on a growing complex seam

Date: 2026-10-23. The actual corrected arrays have a uniformly invertible Dirichlet Jacobian on a growing set of seam particles. Its maximum-norm inverse is at most \(C_M R/[N(\log N)^2]\), where \(R\) is the number of mass spacings retained on each side of a seam and may tend to infinity arbitrarily slowly, with \(R\le(\log N)^{1/4}\). The estimate retains every interaction with the exterior, every modular source mode, and the original regulator. It uses the common limiting tangent phase, not an unrotated transfer of real-cell coercivity.

If the complete force on these particles is bounded, a Newton correction supported there solves all of their force equations exactly while the exterior coordinates remain fixed, up to the harmless final common trace translation. The displacement is \(O_M(R\|f_I\|_\infty/[N(\log N)^2])=o_M(1/[N\log N])\), so it preserves the microscopic guard. This is a conditional consequence for a joined optical and acoustic construction; [the phase-dependent seam correction](finite-beta-phase-seam-max-correction-36.md) by itself establishes only the acoustic force estimate. No prescribed positive rate for the diagonal choice of \(R\) is required.

This is an inverse of a genuine finite-rank principal block, followed by a genuine partial critical-point construction. It is not an inverse of the global optical complement or of the exterior Schur complement. The full critical sequence and physical-cycle incidence remain open. The deduction awaits separate independent review.

## Coordinate input

Fix a stage \(M\ge16\), and use the actual arrays from [optical matching on the corrected contour](finite-beta-coarse-cell-bulk-matching-35.md), with the optional joined seam correction from the phase-dependent construction. Constants below may depend on this fixed stage and its fixed bulk detour, but not on the rank, the integer-remainder pattern, or the slow choice of \(R\). The same argument works at smaller fixed stages after enlarging the bounded smooth-source constant.

Write \(R_i\) for the folded coordinates before integer lifts and common trace centering. Let \(a_i\) be the signed mass-grid index relative to the nearest seam. The grid-offset construction in the phase-dependent note puts the endpoint phases in a fixed finite set; the estimates are uniform over that set. Define

\[
\ell=\log N,
\qquad
1\le R=R_N\le\ell^{1/4},
\qquad R_N\longrightarrow\infty,
\tag{1}
\]

and let \(I=I_N(R)\) contain the particles with \(|a_i|\le R\) at every seam. There are \(O_M(R)\) such particles. For every fixed \(B>4\), the following estimates hold for sufficiently large \(N\).

First, whenever \(i,j\) are both within \(BR\) mass spacings of the same seam, choose their common unwrapped folded difference \(d_{ij}\). There is one unit complex number \(\vartheta_N\), the same at every seam, such that

\[
\begin{aligned}
\operatorname{Re}\!\left(\vartheta_N^2d_{ij}^{-2}\right)
&\ge(1-C_M\eta_N^2)|d_{ij}|^{-2},\\
\bigl||d_{ij}|^{-2}
-\operatorname{Re}(\vartheta_N^2d_{ij}^{-2})\bigr|
&\le C_M\eta_N^2|d_{ij}|^{-2},\\
\eta_N&\le
\frac{C_M[1+\log\log(3N)+\log(2BR)]}{\ell}.
\end{aligned}
\tag{2}
\]

The sign of the real chord is immaterial after squaring. For index differences between \(R\) and \(4R\) in this window, one also has

\[
|d_{ij}|\le\frac{C_MR}{N\ell}.
\tag{3}
\]

Second, the global guard from the matching construction holds for all circular mass-index separations \(1\le m\le N/2\):

\[
\operatorname{dist}(R_i-R_j,\mathbb Z)
\ge
\frac{c_M m}{N[1+\log(2N/m)]}.
\tag{4}
\]

The original form has \(M^{-1}\log(2N/m)\); (4) only absorbs the fixed-stage factors into the constants.

Here is why the input covers the actual arrays, including the joined inner correction. The endpoint expansion of the corrected contour gives

\[
\Phi_N(u_p+s)-\Phi_N(u_p)
=\frac{c_Ns}{\log(1/|s|)}
\left[1+O_M\!\left(
\frac{1+\log\log(1/|s|)}{\log(1/|s|)}
\right)\right],
\qquad c_N=-\frac{i\pi}{\gamma_N}\ne0.
\tag{5}
\]

The signed extension across a seam has the same tangent direction on both sides. Reflection and the repeated coarse contour make this direction common to all seams. On \(|a|\le BR\), the local logarithms differ from \(\ell\) by \(O_M(\log(2BR))\), and the normalized cells tend to the same uniform position polygon. The placement comparison from the matching note therefore gives (2)–(3), with \(\vartheta_N=c_N/|c_N|\). The affine-cell approximation has the same relative estimate for the first complete cell and the leftover sites.

The phase-dependent inner correction has size

\[
O_M\!\left(\frac{\log(2R)}{N\ell^2}\right),
\tag{6}
\]

and its adjacent differences divided by the ordinary seam gap are \(O_M(\log(2R)/\ell)\). The cutoff transition obeys the same bound. Consequently it preserves (2)–(4), after changing fixed constants. These estimates concern particle differences, so neither the integer lifts nor common trace centering changes them.

## Exact principal block

Use the complete physical pair force

\[
F_N(s)=2\pi\cot\pi s+2\pi is+S_{\delta_N}(s),
\qquad
f_i(r)=\frac1N\sum_{j\ne i}F_N(r_i-r_j),
\tag{7}
\]

with the original \(\delta_N=\beta/N^2\). The cotangent Jacobian is the negative weighted Laplacian with weights

\[
w_{ij}=\frac2N\sum_{m\in\mathbb Z}
\frac1{(r_i-r_j-m)^2}.
\tag{8}
\]

The sum is exact. The complete Jacobian \(J\) also includes the Gaussian Laplacian and the complete smooth-source Laplacian. Let \(J_{II}\) be its principal block: its diagonal retains the interactions with every exterior particle. This is the derivative of \((f_i)_{i\in I}\) with respect to the coordinates in \(I\), keeping all other coordinates fixed.

On the fixed source tube used in the matching construction, the Gaussian and smooth-source Jacobians have absolute row sums bounded by a fixed constant \(C_M\), uniformly in \(N\). This uses the full normally convergent source, not a Fourier truncation. At \(M\ge16\), the earlier tube \(|s|\le17/8\), \(|\operatorname{Im}s|\le1/16\) contains all sufficiently large-rank pairs, and the established source bound suffices.

Set

\[
A=-\vartheta_N^2J_{II}.
\tag{9}
\]

We prove strict row diagonal dominance using \(\operatorname{Re}A_{ii}\), hence also using \(|A_{ii}|\).

## The near annulus supplies the margin

Fix \(i\in I\), and use its own seam. The mass labels on, for example, the positive annulus

\[
2R\le a_j\le3R
\tag{10}
\]

lie outside \(I\), number at least \(cR\) for large \(R\), and have index separation at most \(4R\) from \(i\). Equations (2)–(3) imply that their nearest-image contribution to the real diagonal is at least

\[
\sum_{j\text{ in }(10)}
\operatorname{Re}\!\left(\frac{2\vartheta_N^2}{Nd_{ij}^2}\right)
\ge c_M\frac{N\ell^2}{R}.
\tag{11}
\]

Other exterior particles within \(BR\) spacings of this seam have nonnegative nearest-image real contribution. All nonnearest integer images in this near window together cost at most \(C_M\), because their denominators stay uniformly away from zero. In particular, the annular gain is an actual exterior contribution to the retained principal-block diagonal; no artificial boundary condition or additional pinning term has been inserted.

For near particles also in \(I\), the difference between the absolute off-diagonal entry and its rotated real part is a quadratic phase loss. The global guard and the convergent sum \(\sum m^{-2}\) give

\[
\sum_{j\ne i}|w_{ij}|
\le C_MN\ell^2,
\tag{12}
\]

and hence the total near internal loss is at most

\[
C_M\eta_N^2N\ell^2.
\tag{13}
\]

The square in (13) is essential: a linear phase error would give a substantially smaller allowed window. It follows directly from \(1-\cos(2\arg(d_{ij}/\vartheta_N))\).

## The far interaction is absorbed

Every remaining particle has circular index separation at least \((B-1)R\) from \(i\), apart from the already bounded nonnearest integer images. Equation (4), including its periodic image bound, yields

\[
\begin{aligned}
\sum_{m\ge(B-1)R}|w_{i,i+m}|
&\le C_MN
\sum_{m\ge(B-1)R}^{N/2}
\frac{[1+\log(2N/m)]^2}{m^2}+C_M\\
&\le \frac{C_M}{B-1}\frac{N\ell^2}{R}+C_M.
\end{aligned}
\tag{14}
\]

One can obtain the second line by integration, or by a dyadic sum. For the integral, with \(L_D=1+\log(2N/D)\),

\[
\int_D^\infty
\frac{[1+\log(2N/x)]^2}{x^2}\,dx
=\frac{L_D^2-2L_D+2}{D}
\le\frac{L_D^2+2}{D}.
\tag{15}
\]

Only the interval up to \(N/2\) is needed, so extending the square to infinity is harmless. Internal particles at other seams can cost twice their absolute edge weight in a row-dominance estimate; this changes only \(C_M\) in (14).

Choose the fixed buffer factor \(B=B_M\) large enough that the first term of (14) is at most one quarter of the gain (11). This choice is made before increasing \(N\), and is independent of \(R_N\). Next observe that (1)–(2) imply

\[
\eta_N^2 R_N
\le
C_M\frac{R_N[1+\log\log(3N)]^2}{\ell^2}
\longrightarrow0.
\tag{16}
\]

Thus the phase loss (13) is also at most one quarter of (11), for large \(N\). The bounded Gaussian, smooth-source, and nonnearest-image costs are smaller still. We have proved

\[
\boxed{
\operatorname{Re}A_{ii}
-\sum_{\substack{j\in I\\j\ne i}}|A_{ij}|
\ge c_M\frac{N\ell^2}{R}
\quad(i\in I).
}
\tag{17}
\]

There is no estimate of an unknown exterior inverse in this argument.

## Maximum-norm inverse and energy consequence

For any vector \(v\), choose an index attaining \(\|v\|_\infty\). The elementary row estimate

\[
|(Av)_i|
\ge
\left(|A_{ii}|-\sum_{j\ne i}|A_{ij}|\right)\|v\|_\infty
\tag{18}
\]

and (17) prove the actual finite-rank bound

\[
\boxed{
\|J_{II}^{-1}\|_{\infty\to\infty}
\le C_M\frac{R}{N(\log N)^2}.
}
\tag{19}
\]

This holds at every sufficiently large integer rank, uniformly over its finitely many seam phases and remainder patterns. It covers the complete principal block, including all leftover sites; no per-cell mean-zero condition is imposed.

Since \(A\) is complex symmetric, (17) also implies

\[
\operatorname{Re}\langle v,Av\rangle
\ge c_M\frac{N\ell^2}{R}\|v\|_2^2.
\tag{20}
\]

To see this, bound each off-diagonal real contribution below by \(-|A_{ij}|(|v_i|^2+|v_j|^2)\) after pairing the symmetric entries. Thus \(\|J_{II}^{-1}\|_2\) obeys the same bound up to its fixed constant. Every orthogonal compression of this block, including a selected trace-zero seam subspace, inherits (20).

The physical full Jacobian has its usual translation kernel before choosing a trace section. That kernel causes no problem for the principal block: vectors supported on \(I\) vanish on the nonempty exterior, and the exterior annulus supplies (11).

## Exact partial seam correction

Let

\[
g_N=\max_{i\in I}|f_i(r)|,
\qquad
\frac{R_N^2g_N}{\log N}\longrightarrow0.
\tag{21}
\]

In particular, every bounded residual satisfies (21) under the cap in (1). Consider displacements \(h\) supported on \(I\), keeping the exterior coordinates fixed. In a maximum-norm ball of radius \(c_M/[N\ell]\), with a sufficiently small fixed coefficient, the pair guard persists with half its constant.

Differentiating the cotangent once more, using (4), and summing \(\sum m^{-3}<\infty\), gives the full Jacobian Lipschitz estimate on this ball:

\[
\|J_{II}(r+h)-J_{II}(r+\widetilde h)\|_\infty
\le C_MN^2\ell^3\|h-\widetilde h\|_\infty.
\tag{22}
\]

The normally convergent source has a bounded second derivative on the same fixed tube and is included in (22); the Gaussian has no second derivative.

Use the fixed inverse at the initial array and the Newton map

\[
\mathcal T(h)=h-J_{II}(r)^{-1}f_I(r+h).
\tag{23}
\]

Its initial step is at most

\[
\beta_N=C_M\frac{R_Ng_N}{N\ell^2}.
\tag{24}
\]

On the ball \(\|h\|_\infty\le2\beta_N\), equations (19), (22), and (24) bound its Lipschitz factor by

\[
C_M\frac{R_N^2g_N}{\ell}=o(1).
\tag{25}
\]

Moreover,

\[
2\beta_N N\ell
\le C_M\frac{R_Ng_N}{\ell}=o(1),
\tag{26}
\]

so this ball lies inside the guarded domain. For sufficiently large \(N\), the map is a contraction of that ball into itself. Consequently there is a unique solution in the ball to

\[
\boxed{
f_i(r+h_*)=0\quad(i\in I),
\qquad
h_{*,j}=0\quad(j\notin I),
\qquad
\|h_*\|_\infty
\le C_M\frac{R_Ng_N}{N\ell^2}.
}
\tag{27}
\]

Subtracting the mean of all final coordinates restores exact trace zero and does not change any force or pair difference. The relative change of the least vector gap is \(o(1)\), the change in maximal height is \(o(1/[N\ell])\), and the transport change is at most \(2\|h_*\|_\infty\). The triangular limiting measure is therefore preserved under the existing sufficiently slow stage choice.

This corollary only needs bounded \(g_N\). In particular, if a complete joined optical and acoustic construction supplies the stronger estimate

\[
g_N\le\zeta+C_M\frac{\log^2(2R_N)}{R_N}
+e_N(R_N),
\qquad e_N(R_N)\longrightarrow0,
\tag{28}
\]

along an arbitrarily slow all-rank diagonal choice with \(R_N\le\ell^{1/4}\), then (21) follows with no quantitative rate for \(e_N\). The acoustic estimate alone does not imply (28) for the complete force; the optical cutoff matching is a separate input.

The correction (27) changes forces outside \(I\); their equations have not been solved. The crude exterior row bound gives a possible change \(O_M(R_Ng_N)\), which need not vanish. A sharper cancellation estimate or control of the coupled exterior Schur complement is still needed before (27) can be promoted to a global critical-point theorem. In particular, partial exactness is not silently substituted for the previously obtained small global maximum force.

## A separate pullback identity

The following exact identity explains why a tangent congruence can also help on a smooth bulk patch. It is not needed for (19) or (27). Let \(\Phi\) be holomorphic and locally noncritical, let \(z_i\) be reference positions in a pole-free coordinate patch, put \(r_i=\Phi(z_i)\), and set \(D=\operatorname{diag}\Phi'(z_i)\). Define

\[
K(z,w)=\log\frac{\sin\pi(\Phi(z)-\Phi(w))}{\sin\pi(z-w)}.
\tag{29}
\]

The logarithm can be chosen locally; only its derivatives occur. Let \(\mathcal H_K\) denote the ordinary Hessian of
\((2/N)\sum_{i<j}K(z_i,z_j)\). Direct differentiation gives

\[
\boxed{
D J^{\cot}(r)D-J^{\cot}(z)
=\mathcal H_K
-\operatorname{diag}\!\left(\Phi''(z_i)f_i^{\cot}(r)\right).
}
\tag{30}
\]

The off-diagonal kernel is the regularized singular pullback

\[
K_{zw}(z,w)
=\Phi'(z)\Phi'(w)\pi^2\csc^2\!\pi(\Phi(z)-\Phi(w))
-\pi^2\csc^2\!\pi(z-w).
\tag{31}
\]

If the smooth part of the physical potential is included on the left, its pulled-back Hessian is included on the right, and the diagonal residual in (30) becomes
\(-\operatorname{diag}(\Phi'' f_i)\) with the complete physical force. Thus this curvature term couples to the actual residual, not to an absolute sum of cotangent magnitudes.

For example, in the rational version of (31), suppose a convex complex patch satisfies

\[
\left|\frac{\Phi(z)-\Phi(w)}{z-w}\right|\ge m>0,
\qquad \sup|\Phi^{(j)}|\le A_j\quad(j=1,2,3).
\tag{32}
\]

Writing \(K=\log[(\Phi(z)-\Phi(w))/(z-w)]\), elementary Taylor integration gives

\[
|K_{zw}|
\le\frac{A_2^2/4+A_1A_3/6}{m^2},
\qquad
|K_{zz}+K_{zw}|
\le\frac{A_2^2+A_1A_3}{2m^2}.
\tag{33}
\]

Indeed, with \(A=(\Phi(z)-\Phi(w))/(z-w)\), the first estimate follows from
\(|\Phi'(z)-A|,|\Phi'(w)-A|\le A_2|z-w|/2\) and
\(|\Phi'(z)+\Phi'(w)-2A|\le A_3|z-w|^2/6\).
For the second, use

\[
K_{zz}+K_{zw}
=\frac{\Phi''(z)A
-\Phi'(z)[\Phi'(z)-\Phi'(w)]/(z-w)}{(z-w)A^2}
\tag{34}
\]

and Taylor-expand each divided difference once. These estimates are valid for complex reference points; reality is not assumed. The trigonometric version adds only bounded analytic remainders on a compact pole-free patch. They give a bounded lower-order pullback error on such a patch. Near the logarithmic endpoint their derivative constants grow, which is why the direct common-phase seam argument above is preferable there.

The note uses only analytic estimates and exact finite-matrix identities. The [short symbolic certificate](finite-beta-phase-seam-dirichlet-inverse-36.py) and [saved result](finite-beta-phase-seam-dirichlet-inverse-36.json) check the pullback chain-rule signs, the tail primitive, and the three decay exponents under (1). They do not certify any global inverse. No sampled singular value, finite-rank cutoff, or unverified numerical Bloch gap is used as a substitute for (17).

The [complete maximum-force assembly](finite-beta-all-rank-max-force-matching-36.md) supplies the bounded complete seam residual required by the partial Newton corollary. Its approximate global maximum-force conclusion and this note's exact partial seam solve remain distinct: the stated exterior backreaction estimate is still required after the latter operation.
