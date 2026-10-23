# Uniform outer optical force near a seam

Date: 2026-10-23. The bulk estimate for the corrected optical array extends uniformly to particles only a growing number of lattice sites from a seam. At fixed stage, a particle whose mass label is \(j\) spacings from the nearest seam has complete force bounded by its coarse detour tolerance plus \(C_M\log(2+j)/j\), up to an error tending to zero uniformly in the rank. This supplies the overlap estimate needed to join the fixed-index inner correction to the outer array.

The result retains the original regulator and all modular modes. It is a force estimate, not an inverse theorem. Its constants depend on the stage and the selected cell paths. The deduction awaits separate independent review.

The starting configuration and notation are from [the all-integer-rank bulk construction](finite-beta-coarse-cell-bulk-matching-35.md). The endpoint logarithmic geometry is from [the seam theorem](finite-beta-seam-clearance-optical-scale-35.md), and the cell paths from [the continuation theorem](finite-beta-varying-coupling-cell-continuation-35.md).

## Statement and mass offset

Fix \(M\ge8\), a contour detour with conditional averaged force at most \(\zeta\), and its closed regular cell families. To handle all integer ranks without a particle exactly at a seam, use

\[
u_i=\frac{i+\alpha_M}{N},\qquad
\alpha_M=\frac1{2M},\qquad0\le i<N.
\tag{1}
\]

Relative to the midpoint grid, this is an \(O(N^{-1})\) shift, so the earlier transport and trace estimates remain valid. At the seam \(p/M\), the signed local index lies in

\[
\mathbb Z+\nu_{p,N},\qquad
\nu_{p,N}=\left(\frac1{2M}-\frac{Np}M\right)\bmod1.
\tag{2}
\]

These phases are odd multiples of \(1/(2M)\). They form a finite set at fixed stage and are at distance at least \(1/(2M)\) from an integer. No uniformity over continuously varying phases is required.

Construct complete cells and the finitely many leftover quantile sites exactly as in the bulk note, with the shifted grid (1). Let

\[
d_i=\operatorname{dist}(u_i,M^{-1}\mathbb Z),
\qquad j_i=Nd_i.
\tag{3}
\]

There are constants \(J_M,C_M\) and a sequence \(e_{M,N}\to0\), independent of the selected particle, such that

\[
\boxed{
|f_{N,i}|
\le\zeta+C_M\frac{\log(2+j_i)}{j_i}+e_{M,N},
\qquad j_i\ge J_M.
}
\tag{4}
\]

The finitely many leftover sites lie inside \(j_i<J_M\). Thus, for \(R\ge J_M\),

\[
\boxed{
\limsup_{N\to\infty}\;
\max_{j_i\ge R}|f_{N,i}|
\le\zeta+C_M\frac{\log(2+R)}R.
}
\tag{5}
\]

This estimate is useful with \(R\) tending to infinity arbitrarily slowly. It removes the need to leave a seam layer containing a fixed power of \(N\), or a fixed inverse power of \(\log N\), outside the maximum-force estimate.

## Endpoint derivative bound

Write \(\Phi_N\) for the physical folded contour as a function of mass coordinate, and \(a_N=\Phi_N'\). The contour detour is supported away from every seam. Translate a seam to zero and restrict to a sufficiently small fixed neighborhood \(|x|<\delta_M\). Reflection gives

\[
\Phi_N(-x)-\Phi_N(0)
=-[\Phi_N(x)-\Phi_N(0)],
\qquad a_N(-x)=a_N(x).
\tag{6}
\]

The logarithmic density representation, the inverse cumulative equation, and differentiation give constants uniform for sufficiently large \(N\) such that, with
\(\ell(x)=1+\log(\delta_M/|x|)\),

\[
\begin{gathered}
\frac{c_M}{\ell(x)}\le |a_N(x)|\le\frac{C_M}{\ell(x)},\\
|a_N'(x)|\le\frac{C_M}{|x|\ell(x)^2},\qquad
|a_N''(x)|\le\frac{C_M}{|x|^2\ell(x)^2}.
\end{gathered}
\tag{7}
\]

The tangents in this neighborhood lie in an acute cone about their common limiting direction. In particular, for two positive arguments, or for two arguments on opposite sides of zero,

\[
\left|\frac{\Phi_N(x)-\Phi_N(y)}{x-y}\right|
\asymp_M\frac1{\ell(\max(|x|,|y|))}.
\tag{8}
\]

The same estimates hold in fixed small relative complex neighborhoods of either open half-interval. They are consequences of the analytic logarithmic endpoint form; no analytic extension of the compactly supported interior detour is used.

Two integrated forms will be useful. For \(0<s<t<\delta_M\),

\[
\begin{aligned}
|a_N(s)-a_N(t)|
&\le\frac{C_M\log(t/s)}{\ell(s)\ell(t)},\\
|a_N(s)^{-1}-a_N(t)^{-1}|
&\le C_M\log(t/s).
\end{aligned}
\tag{9}
\]

They follow by integrating (7), using the lower bound for \(|a_N|\) in the second line.

## Cotangent remainder

For a real evaluation parameter \(x\) away from a seam, define

\[
K_x(y)
=\cot\pi(\Phi_N(x)-\Phi_N(y))
-\frac1{a_N(x)}\cot\pi(x-y).
\tag{10}
\]

The diagonal singularity is removable. Its value is

\[
K_x(x)=\frac{a_N'(x)}{2\pi a_N(x)^2}.
\tag{11}
\]

If \(x\) lies in an endpoint neighborhood and \(d=|x|\) is its distance to that seam, then

\[
\boxed{
|K_x(x)|+\operatorname{TV}_y K_x
\le\frac{C_M}{d}.
}
\tag{12}
\]

Here total variation is taken around the whole mass circle, including the other seams. There is no extra factor \(\log(1/d)\) in (12).

To prove this, differentiate the singular rational parts of (10). With

\[
A(x,y)=\frac{\Phi_N(x)-\Phi_N(y)}{x-y},
\]

the derivative to estimate is, up to its fixed factor \(1/\pi\),

\[
\frac1{(x-y)^2}
\left[\frac{a_N(y)}{A(x,y)^2}-\frac1{a_N(x)}\right].
\tag{13}
\]

On \(|y-x|<d/2\), Taylor expansion and (7) bound (13) by \(C_M/d^2\). Its integral over that region is \(O_M(d^{-1})\).

For \(0<y<x/2\), use (8)–(9) and

\[
|A(x,y)-a_N(x)|\le C_M\ell(x)^{-2}
\]

to bound (13) by
\(C_M[1+\log(x/y)]/(x-y)^2\). This bound is integrable at zero, with integral \(O_M(x^{-1})\). For \(y>3x/2\), instead compare the average derivative with \(a_N(y)\); the result is
\(C_M[1+\log(y/x)]/(y-x)^2\), again with integral \(O_M(x^{-1})\). Reflection proves the same estimates across the seam, with \(x+|y|\) in the denominator. The regular differences between cotangent and its rational singular part are harmless. Outside the endpoint neighborhood, ordinary differentiation costs at most \(C_M[1+\ell(x)]\), which is bounded by \(C_M/x\). Formula (11) is controlled by (7). This proves (12).

The same estimates hold when the evaluation point and sampled points are moved by a sufficiently small fixed fraction of their distance to the seam. This follows by the complex versions of (7)–(9); it will only be used in the analytic endpoint region.

## Uniform quantile quadrature

For the uniform grid (1), both the discrete cotangent sum at a grid point and its continuous principal value are zero. Subtracting them with coefficient \(a_N(u_i)^{-1}\) therefore gives the exact identity

\[
\begin{aligned}
&\frac{2\pi}{N}\sum_{j\ne i}
\cot\pi(\Phi_N(u_i)-\Phi_N(u_j))\\
&\quad-2\pi\operatorname{PV}\int_0^1
\cot\pi(\Phi_N(u_i)-\Phi_N(v))\,dv\\
&=\frac{2\pi}{N}\sum_j K_{u_i}(u_j)
-2\pi\int_0^1K_{u_i}(v)\,dv
-\frac{2\pi}{N}K_{u_i}(u_i).
\end{aligned}
\tag{14}
\]

The error of a uniform shifted Riemann sum for a periodic function of bounded variation is at most its variation divided by \(N\). Equations (12)–(14) prove

\[
\boxed{
|\Delta_{N,i}^{\rm quantile}|
\le\frac{C_M}{Nd_i}
=\frac{C_M}{j_i}.
}
\tag{15}
\]

This estimate is uniform in the integer rank and the finite collection of phases (2). It controls the fixed-stage endpoint anomaly by its distance from the seam, without treating its nonzero first-particle limit as an error that vanishes with \(N\).

## Optical reference coordinate

For a complete cell with center \(u_c\), introduce the local complex reference positions

\[
X_{c,s}=u_c+\frac{q_{p,s,N}(t_c)}N,
\qquad t_c=Mu_c-p.
\tag{16}
\]

Their corresponding mass labels are
\(u_{c,s}=u_c+q_s^0/N\). Write the microscopic reference displacement as

\[
b_{p,s}(t)=q_{p,s,N}(t)-q_s^0.
\]

In each fixed endpoint neighborhood, analyticity of the cell branch at zero coupling and \(\lambda=F a_N\) imply

\[
|b_{p,s}(t)|\le C_M|a_N(u)|,
\qquad
\frac{|\partial_u b_{p,s}|}{|a_N(u)|}
\le\frac{C_M}{d(u)}.
\tag{17}
\]

The bound is uniform over the finite set of neighboring color words. Outside that neighborhood the reference displacements and their derivatives are bounded. Choose \(J_M\) larger than the bounded cell-coordinate and remainder sizes. If \(j_i\ge J_M\), the reference points needed in the local comparison stay in their respective analytic half-neighborhoods and have the frozen-cell pair guard.

Freeze the cell parameter at the selected particle and compare the reference cotangent sum with the infinite frozen rational cell. The uniform grid contribution is zero. For label offsets \(|m|<j_i/2\), the cell parameter variation, the inverse-square kernel, and (17) give an error, after division by \(|a_N(u_i)|\), at most

\[
\frac{C_M}{j_i}\sum_{1\le |m|<j_i/2}\frac1{|m|}
\le C_M\frac{\log(2+j_i)}{j_i}.
\tag{18}
\]

All labels in this inner comparison belong to the same stage word; the fixed remainder size has been absorbed in \(J_M\).

For more distant labels, use the absolute inverse-square difference bound. The endpoint smallness in (17) is essential: it prevents an artificial factor \(|a_N(u_i)|^{-1}\). If a distant point is still in an endpoint neighborhood and its distance index is comparable to \(|m|\), (7) gives

\[
\frac{|a_N(u_m)|}{|a_N(u_i)|}
\le C_M\left[1+\log\frac{2|m|}{j_i}\right],
\qquad |m|\ge j_i/2.
\tag{19}
\]

If it is closer to its seam than the selected particle, the ratio is bounded instead. Hence the tail is bounded by

\[
C_M\sum_{|m|\ge j_i/2}
\frac{1+\log(2|m|/j_i)}{m^2}
\le\frac{C_M}{j_i}.
\tag{20}
\]

Contributions outside every endpoint neighborhood cost at most
\(C_M\ell(d_i)/N\), which is also bounded by \(C_M/j_i\). These estimates permit different periodic words on the two sides of the seam. They also absorb the finitely many leftover sites. Replacing cotangent by the rational kernel in the frozen comparison adds only the same harmless far error.

The frozen reference force is exactly \(-2\pi i\lambda(t_c)(x_p-\epsilon_s)\). After multiplication by \(a_N(u_c)^{-1}\), it cancels the full smooth color force because
\(\lambda=(1+\omega/(2\pi i))a_N\).

## Return to physical coordinates

Within an endpoint neighborhood, first compare with the exact pullback positions \(\Phi_N(X_{c,s})\). Only reference points in an analytic endpoint neighborhood are evaluated this way; particles in the compact detour region are compared directly in their physical coordinates, where their interaction with the selected endpoint particle is smooth. Thus no holomorphic extension of the detour is assumed. The remainder kernel (10) has the variation bound (12), also on the small complex endpoint shifts (16). Sampling it at these shifted positions instead of the real mass grid costs at most \(C_M/(Nd_i)\): the shifts are \(O_M(N^{-1})\), and the summed first-derivative bound is the discrete version of (12). The other particles contribute only a smooth far-field quadrature error.

Changing its evaluation point from the mass label to \(X_{c,s}\) does not introduce a singular integral error. The two Cauchy jumps in (10) cancel. Its integral is therefore analytic across the local contour. By the pointwise coarse force identity, this integral equals an analytic smooth-force expression in the unchanged endpoint region, plus the analytic contribution from the compactly supported contour detour. Its change under the \(O_M(N^{-1})\) shift is bounded by \(O_M(N^{-1})\). The removable diagonal and the discrete quadrature cost are already included in (12).

The actual array uses the linear placement

\[
R_{c,s}=\Phi_N(u_c)+a_N(u_c)q_{p,s,N}(t_c)/N.
\]

Its difference from the exact pullback is bounded by

\[
|R_{c,s}-\Phi_N(X_{c,s})|
\le\frac{C_M}{N^2d_c\ell(d_c)^2}.
\tag{21}
\]

For nearby labels, the physical inverse-square kernel and (21) contribute at most \(C_M/j_i\). For farther endpoint labels, summing
\(1/[j\ell(j/N)^2]\) against the inverse-square distance gives the same bound; the other stages are uniformly separated. Thus replacing the exact pullback by the actual placement costs at most \(C_M/j_i\) in the selected force. Its trace correction is \(O_M(N^{-1})\).

The complete modular source is smooth on the common tube. The transport and color-discrepancy estimates give an \(O_M(N^{-1})\) empirical error, with no mode omitted. Combining this fact, (18)–(21), and the coarse detour tolerance proves (4) in every endpoint neighborhood. On their compact complement, the earlier bulk proof gives a uniform error tending to zero. This proves (4)–(5) on the whole array.

## Exact endpoint placement

For inner matching it is convenient to retain the exact analytic pullback near each seam. Choose a fixed smooth cutoff supported in an analytic endpoint neighborhood and equal to one on a smaller such neighborhood. Replace a complete cell's folded coordinate by

\[
\widehat R_{c,s}
=R_{c,s}+\chi_M(u_c)
\bigl[\Phi_N(X_{c,s})-R_{c,s}\bigr].
\tag{22}
\]

Leave quantile remainder sites unchanged and recenter the trace. The cutoff region is disjoint from the compact contour detour. This definition therefore requires no analytic continuation of that detour.

The estimate just proved applies equally to (22), with changed constants. Its pair clearance, transport, and height also retain their previous orders. At a fixed number of sites from a seam, both versions are relative \(O_M(1/\log N)\) perturbations of the same quantile grid. On the compact transition region their difference and first discrete strain are \(O_M(N^{-2})\); ordinary frozen-cell clearance applies there. The same local comparison covers the interval between those regions.

For a fixed signed seam label \(a\), the exact endpoint placement has the expansion

\[
\widehat R_a
=\Phi_N(u_a)+s_{N,M}\lambda_{N,M}U(a)
+o_M\!\left(\frac1{N\log^2N}\right),
\tag{23}
\]

where \(s_{N,M}\) is the endpoint physical spacing scale, \(\lambda_{N,M}\) its weak coupling, and \(U\) is the derivative at zero coupling of the corresponding periodic color cell. On leftover sites take \(U=0\). At fixed stage the possible leftover patterns form a finite set. Formula (23) follows by expanding \(q_s(\lambda)\) at zero coupling and using the logarithmic endpoint asymptotic; all fixed signed labels have the same leading \(s\) and \(\lambda\).

The exact placement avoids an additional cell-center Taylor curvature term in the inner expansion. This is only a choice of the approximate configuration; it does not change the physical force or its regulator.

## Consequence for matching

The outer estimate can be paired with inner optical and acoustic profiles on a finite seam window. At fixed matching radius \(R\), every such window contains only finitely many signed labels and finitely many phases (2). Its fixed-label asymptotic can therefore be made uniform there by taking the rank sufficiently large. The remaining requirements are a cutoff estimate for the difference between the inner optical profile and the outer weak-coupling periodic cell, and its effect on particles outside the window.

If that cutoff cost is bounded by \(C_M\log(2+R)/R\), equations (4)–(5) allow a slow diagonal choice \(R=R(N)\to\infty\) giving a maximum-force bound \(\zeta+o(1)\) at each fixed stage. Any further upper restriction such as \(R(N)\le(\log N)^{1/4}\) can be imposed during the same diagonal choice. This is the compatibility needed by a growing seam-block inverse; it does not provide the inverse of the bulk complement.

The [complete assembly theorem](finite-beta-all-rank-max-force-matching-36.md) performs this combination using the subsequently proved optical cutoff and the general-phase acoustic profile. Its weaker \(O_M(\log^2R/R)\) total cutoff cost is sufficient for the same diagonal choice.
