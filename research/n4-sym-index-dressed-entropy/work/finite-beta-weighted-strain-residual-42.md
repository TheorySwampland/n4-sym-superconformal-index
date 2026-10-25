# Weighted strain and the actual optical residual

Date: 2026-10-25. A square-summable relative-strain norm gives an alternative to assembling a scalar Dini force with a separate microscopic primitive norm. The complete nonlinear force has a rank-uniform quadratic bound in the corresponding weighted square-sum force norm. Moreover, the optical-only arrays on the exact coarse contour have a residual tending to zero in that norm, including every integer remainder pattern. No preliminary exact inner solve is needed for these two statements.

The companion [actual weighted inverse](finite-beta-actual-weighted-strain-inverse-42.md) now supplies the Jacobian estimate needed by the Newton consequence below, under the exact-path full Bloch hypothesis. Together they give the [conditional all-rank critical-array theorem](finite-beta-conditional-all-rank-critical-array-42.md). A fixed cell-parameter detour has a nonvanishing optical force floor and does not satisfy the small-residual hypothesis. The new deductions await separate independent review.

## Norm and geometry

Fix a coarse stage, the original regulator, and a guarded optical-only array from [the growing optical match](finite-beta-growing-seam-optical-matching-36.md), using the finite nondivisor phase catalog. Let \(j_i\) denote a particle's distance in mass labels from a seam. In fixed disjoint endpoint neighborhoods put

\[
 b_i=\left[1+\log\frac{N}{1+j_i}\right]^{-1};
\]

on the remaining compact part put \(b_i=1\). A fixed smooth transition, or any uniformly comparable choice, gives equivalent norms. Fixed-stage constants absorb the density coefficient and the bounded cell conditioning. For consecutive folded coordinates, choose the short lifted difference \(g_i\), including the wrapped edge, so that

\[
 |g_i|\asymp_M \frac{b_i}{N}.
\tag{1}
\]

For a periodic displacement \(w\), modulo common translation, and a force vector \(f\), define the unnormalized norms

\[
 \boxed{
 X_N(w)=\left(\sum_i\left|\frac{N(w_{i+1}-w_i)}{b_i}\right|^2\right)^{1/2},
 \qquad
 Y_N(f)=\left(\sum_i b_i^2|f_i|^2\right)^{1/2}.
 }
\tag{2}
\]

The norm \(X_N\) is equivalent to the unnormalized square sum of actual adjacent relative strains. No division by \(N\) is implicit in either norm.

Write \(m=m_{ij}\le N/2\) for circular mass-label distance and use a shortest label path from \(i\) to \(j\). The [local pair guard](finite-beta-discrete-primitive-newton-norm-41.md) gives a weight \(\Lambda_{ij}\ge1\) with

\[
 |d_{ij}|\ge \frac{c_Mm}{N\Lambda_{ij}},
 \qquad
 \sum_{k\in[i,j)}|g_k|\le\frac{C_Mm}{N\Lambda_{ij}},
 \qquad
 b_i b_k\Lambda_{ij}^2\le C_M
 \quad(k\in[i,j)).
\tag{3}
\]

Here \(d_{ij}\) is the nearest translated folded chord. If the path lies in one endpoint neighborhood, use
\(\Lambda_{ij}=1+\log[N/(1+\max(j_i,j_j,m))]\). Every label on that path has logarithmic weight at least a fixed multiple of \(\Lambda_{ij}\), proving the second and third estimates. On the remaining compact or separated pairs the same estimates hold with \(\Lambda_{ij}=1\), after changing the fixed-stage constant. Boundedly many neighboring cell offsets use the cell clearance directly. Thus (3) does not require each individual compact-bulk chord to lie in a common real cone.

Equations (1)–(3) imply

\[
 \sup_{i\ne j}\frac{|w_i-w_j|}{|d_{ij}|}\le C_M X_N(w),
 \qquad
 \|w\|_\infty\le\frac{C_M}{\sqrt N}X_N(w)
\tag{4}
\]

after trace centering. The first assertion uses the maximum adjacent strain and the path-length bound; the second uses Cauchy–Schwarz and \(\sum_i b_i^2\le C_MN\). Thus a fixed small \(X_N\)-ball preserves every divisor and the full source tube, uniformly in rank.

## Complete nonlinear estimate

Let \(F_N\) be the complete normalized physical force, \(J_N=DF_N(r)\), and

\[
 Q_N(w)=F_N(r+w)-F_N(r)-J_Nw.
\tag{5}
\]

For a sufficiently small fixed \(X_N(w)\), the nearest rational pole has pair remainder bounded by

\[
 |q_{ij}(w)|\le\frac{C_M}{N}\frac{|w_i-w_j|^2}{|d_{ij}|^3}.
\tag{6}
\]

Put \(e_k=N(w_{k+1}-w_k)/b_k\). Weighted Cauchy–Schwarz along the path gives

\[
 |w_i-w_j|^2
 \le\frac1{N^2}\left(\sum_{k\in[i,j)}b_k\right)
                  \left(\sum_{k\in[i,j)}b_k|e_k|^2\right).
\tag{7}
\]

Using (3) in (6)–(7),

\[
 b_i|q_{ij}(w)|
 \le \frac{C_M}{m^2}
       \sum_{k\in[i,j)} b_i b_k\Lambda_{ij}^2|e_k|^2
 \le \frac{C_M}{m^2}\sum_{k\in[i,j)}|e_k|^2.
\tag{8}
\]

For a fixed edge \(k\) at circular distance \(d\) from \(i\), summing the coefficient \(m^{-2}\) over target labels whose shortest path contains that edge gives at most \(C/(1+d)\). Consequently

\[
 b_i|Q_{N,i}^{\rm pole}(w)|
 \le C_M\sum_k\frac{|e_k|^2}{1+\operatorname{dist}_{\rm circ}(i,k)}.
\tag{9}
\]

The periodic kernel on the right has a uniformly bounded unnormalized \(\ell^2\) norm. Young's \(\ell^1*\ell^2\to\ell^2\) inequality therefore yields

\[
 Y_N(Q_N^{\rm pole}(w))\le C_M\|e\|_2^2=C_M X_N(w)^2.
\tag{10}
\]

All nonnearest cotangent images have uniformly bounded analytic second derivatives on the protected tube, after the nearest pole is removed. The complete modular source has the same bound by normal convergence; the Gaussian has zero quadratic remainder. Their quadratic force is at most \(C_M\|w\|_\infty^2\) at each row. Equation (4) gives

\[
 Y_N(Q_N^{\rm analytic}(w))\le\frac{C_M}{\sqrt N}X_N(w)^2.
\tag{11}
\]

No source mode is omitted. Combining (10)–(11), and polarizing the rational remainder before applying (7), proves

\[
 \boxed{
 \begin{aligned}
 Y_N(Q_N(w))&\le C_M X_N(w)^2,\\
 Y_N(Q_N(w)-Q_N(v))
 &\le C_M[X_N(w)+X_N(v)]X_N(w-v).
 \end{aligned}}
\tag{12}
\]

These estimates hold on the actual variable-cell arrays, including their finite phase and leftover pattern. They do not require reflected placement or cancellations between opposite tails. The gain comes from the square-summable strain domain: the absolute kernel in (9) is square summable even though it is not absolutely summable.

## Sharper bulk optical comparison

The former bulk force estimate used separate local and remote comparisons and obtained \(N^{-1/3}\) times logarithms. For (2), compare the *optical force increment* directly with its frozen optical increment. This removes the coarse-curvature error before estimating it.

Let \(X_i=\Phi_N(u_i)\) be the actual quantile array and \(r_i=X_i+d_i\) the optical-only array. The growing optical construction gives

\[
 \|d\|_\infty\le C_M\frac{\log N}{N}
\tag{13}
\]

and agrees with the exact nonlinear bulk cells outside its transition. On \(d_M(u_i)\ge c(\log N)^{-6}\), all needed contour and cell derivatives are bounded by a fixed power of \(\log N\). Choose a local mass radius \(h_i\asymp_M d_M(u_i)\), decreased by a fixed constant if necessary to stay in the same stage interval. Thus \(h_i^{-1}\) is at most a power of \(\log N\).

Freeze the tangent and exact cell at the target. For a label offset \(m\), \(|m|\le Nh_i\), let \(D_m\) be the frozen quantile chord and \(V_m\) its frozen periodic optical increment. For all offsets beyond a fixed cell-dependent number, \(|D_m|\asymp_M |m|/N\), \(|V_m|\le C_M/N\). Taylor expansion gives

\[
 \begin{aligned}
 |(X_i-X_{i+m})-D_m|
 &\le C_M(\log N)^{A_M}\frac{m^2+|m|}{N^2},\\
 |(d_i-d_{i+m})-V_m|
 &\le C_M(\log N)^{A_M}\frac{|m|+1}{N^2}.
 \end{aligned}
\tag{14}
\]

For targets in the optical transition use the already proved endpoint estimate below; (14) is only needed where the array has become its exact bulk-cell placement. The finite small offsets in (14) are covered by the actual and frozen cell guards.

For \(K(D,V)=2[(D+V)^{-1}-D^{-1}]\), the protected denominators give

\[
 |\partial_D K|\le C_M\frac{|V|}{|D|^3},
 \qquad
 |\partial_V K|\le C_M|D|^{-2}.
\tag{15}
\]

On large local offsets, (14)–(15), including the force factor \(1/N\), cost at most
\(C_M(\log N)^{A_M}/(N|m|)\). The finitely many small offsets cost \(C_M(\log N)^{A_M}/N\). Summation gives a bulk optical comparison error \(C_M(\log N)^{A_M+1}/N\).

Outside the local window, (13), the chord guard, and the bounded frozen displacement give an error at most \(C_M(\log N)^{A_M}/N\), after increasing \(A_M\). One may use the coarser bound \(C_M\|d\|_\infty h_i^{-2}\); it still has this size. The analytic cotangent remainder and the complete smooth-source increment have the same bound. This comparison subtracts the quantile force first, so the \(O(h_i)\) coarse curvature term in the older frozen-force comparison never appears.

The infinite frozen optical increment exactly cancels the complete conditional color force on the exact matching path. The physical quantile defect is \(O_M((Nd_M(u_i))^{-1})\), by [uniform quadrature](finite-beta-uniform-seam-quadrature-36.md). The source quadrature is \(O_M(N^{-1})\). Hence, on the exact coarse contour,

\[
 \boxed{
 |F_{N,i}(r^{\rm opt})|
 \le \frac{C_M(\log N)^{A_M}}{N}
 \quad\text{outside the growing optical transition.}
 }
\tag{16}
\]

The constant and exponent may depend on the selected fixed-stage cell path. This is a quantitative improvement of the actual bulk estimate, not a statement uniform as the cell path approaches a degeneracy.

## Weighted residual through the seam

Write \(L=1+\log N\), use overlap exponent \(B=6\), and let \(J\asymp_M N/L^6\). The proof of the growing optical theorem gives more information than its final global maximum: on the exact coarse contour,

\[
 |F_{N,a}(r^{\rm opt})|
 \le\frac{C_M}{1+|a|}+
 \begin{cases}
 C_M(\log L)^2/L,&|a|\le L^2,\\
 C_M\log^2(2+|a|)/|a|,&L^2\le|a|\le2J,
 \end{cases}
 +\frac{C_M L^{A_M}}N.
\tag{17}
\]

The first term is the physical quantile defect. The first error is the central frozen-join comparison; the second is the local exact-cell comparison, including the cutoff and centering error. The final term includes every analytic distant interaction, the complete smooth source, and the optical displacement bound (13). All estimates retain the actual regulator and the finite nondivisor phase catalog.

On \(|a|\le L^2\), \(b_a\le C_M/L\), and there are \(O_M(L^2)\) sites. The central weighted square sum is therefore bounded by

\[
 C_M\left[\frac1L+\frac{(\log L)^2}{L}\right]
 +\frac{C_ML^{A_M}}{\sqrt N}.
\tag{18}
\]

On the outer range use \(b_a\le C_M\) and

\[
 \sum_{a\ge L^2}\frac{\log^4(2+a)}{a^2}
 \le C\frac{(\log L)^4}{L^2}.
\tag{19}
\]

Thus the same bound holds there. Equation (16) controls the rest of the circle. Taking a finite maximum over seams proves

\[
 \boxed{
 Y_N(F_N(r^{\rm opt}))
 \le C_M\frac{(\log\log N)^2}{\log N}
       +\frac{C_M(\log N)^{A_M}}{\sqrt N}
 \longrightarrow0.
 }
\tag{20}
\]

This statement applies to every sufficiently large integer \(N\). It does not use the unproved central acoustic maximum-rate upgrade or the prior phase-acoustic correction. The \(O(1)\) force at the first few optical-only rows becomes \(O(1/\log N)\) after multiplication by \(b_a\).

The verified exact inner correction is compatible with this norm as well. The [actual seam transfer](finite-beta-actual-seam-primitive-transfer-42.md), equation (29), bounds its complete exterior backreaction by \(C_MS_R/\log N\). For the verified radius \(R=(\log N)^{3/2}\) and the optical-only forcing estimate, this tends to zero. Thus retaining that supported solve also gives a small weighted residual; it is optional for (20).

## Cell detour floor

Keep the exact coarse contour but replace its microscopic coupling by \(\widetilde\lambda=\lambda+\Delta\), with a fixed nonzero smooth interior detour. The [cell-parameter calculation](finite-beta-cell-parameter-detour-39.md) gives the leading force

\[
 B_{c,s}=-\frac{2\pi i\Delta(t_c)}{a(t_c)}c_s,
 \qquad \sum_s c_s=0.
\tag{21}
\]

Equations (16)–(20) then control \(F_N-B\), rather than \(F_N\). Since \(b_i\asymp_M|a(t_c)|\) on the compact support,

\[
 Y_N(B)^2\asymp_M
 N\int |\Delta(t)|^2\left(\frac1l\sum_s|c_s|^2\right)dt.
\tag{22}
\]

For a nonzero fixed detour the integral is positive. In particular \(Y_N(B)\asymp_M\sqrt N\), with its detour amplitude retained in the constant. Zero cell mean does not make the weighted square norm small. Neither increasing rank nor enlarging an exact inner window removes (22).

A theorem using (20) may therefore assume a fully nonvanishing Bloch symbol on the exact physical coupling path. Alternatively, a rank-dependent detour must be analyzed together with its inverse constant and the explicit force in (21); taking its amplitude to zero does not by itself give a uniform Newton theorem.

## Conditional Newton consequence

Suppose the actual trace-zero Jacobian obeys

\[
 \boxed{
 X_N(J_N^{-1}f)\le C_M Y_N(f)
 \quad\text{for every force with }\sum_i f_i=0,
 }
\tag{23}
\]

with a rank-independent constant on the optical-only arrays. Pair antisymmetry gives the required zero total force for the residual and every nonlinear remainder. Equations (12), (20), and the usual contraction on
\(X_N(w)\le2C_MY_N(F_N(r^{\rm opt}))\) then give a unique small trace-zero correction with

\[
 F_N(r^{\rm opt}+w_N)=0,
 \qquad
 X_N(w_N)\longrightarrow0,
 \qquad
 \|w_N\|_\infty\le\frac{C_M}{\sqrt N}X_N(w_N).
\tag{24}
\]

The divisor guard survives by (4), and the corrected empirical law has the same fixed-stage coarse limit. Once (23) is proved at every stage, slow stage growth preserves the earlier triangular limiting law and gives exact critical arrays for every sufficiently large integer rank. This concerns algebraic critical arrays; original-cycle incidence is a separate question.

For a repeated frozen cell, (23) follows immediately from the full nonzero-Bloch hypothesis: the multiplier of \(N\Delta J_N^{-1}/a\) is \(a\Delta[J^{\rm fr}]^{-1}\), and its acoustic pole is canceled by \(\Delta\). Uniform finite-dimensional conditioning supplies the optical bound. The [actual varying-array theorem](finite-beta-actual-weighted-strain-inverse-42.md) now proves (23) by endpoint strain-kernel comparison, compact-bulk localization, and native weak injectivity. It is a separate proof from (12) and (20); a fixed cell detour cannot be silently used to supply its spectral hypothesis because of (22).

The matching continuum estimate is already supplied by the [native weighted inverse](finite-beta-native-weighted-strain-inverse-42.md): \(\|D_zu\|_{L^2(dt)}+\|u\|_{L^2(dt)}\le C_M\|f/\rho\|_{L^2(dt)}\). It keeps the physical finite-part seam conditions and permits arbitrary compatible weighted forcing. It supports a discrete localization argument without adding an analytic-continuation assumption on the force.
