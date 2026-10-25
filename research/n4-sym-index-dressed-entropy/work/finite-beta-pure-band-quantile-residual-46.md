# Pure-band quantile placement and weighted force residual

Date: 2026-10-25. The complete positive pure-band contour admits an explicit quantile array at every sufficiently large integer rank, including odd rank. A rank-dependent common mass-grid phase keeps every particle a fixed number of label units away from every logarithmic seam. The grid remains exactly uniform in global mass, so its parameter cotangent sum cancels exactly.

For this array the complete normalized force is uniformly bounded, with an inverse-label bound near each seam. Its logarithmically weighted square-sum residual satisfies

\[
 \boxed{Y_N(f_N(r_N^0))\le\frac{C_M}{1+\log N}\longrightarrow0.}
\tag{1}
\]

No optical cell catalog or preliminary junction correction is used. The alternating signs of the endpoint logarithms only change the local complex tangent. The quadrature argument needs a common nonzero logarithmic coefficient on the two sides of each individual seam; it even permits unequal bounded finite parts.

The input is the [complete positive pure-band contour](finite-beta-pure-band-positive-contour-45.md), with the [complete filling solution](finite-beta-fast-mixture-complete-source-filling-45.md). The result supplies the residual for a discrete inverse/Newton argument. It does not itself prove that inverse or infer original-cycle incidence.

## Fixed-stage geometric input

Fix a sufficiently large stage \(M\), put \(h=M^{-1}\), and retain the original regulator \(\delta_N=\beta/N^2\). Let

\[
 \Phi_N:[0,1]\longrightarrow\mathbb C,
 \qquad \Phi_N(t+1)=\Phi_N(t)+1
\tag{2}
\]

be the positive cumulative parametrization of the folded contour. Let \(q_N(t)\in\{0,1\}\) be its pure lift color. Its physical position is

\[
 R_N(t)=\Phi_N(t)-q_N(t).
\tag{3}
\]

The continuum trace is zero. The true logarithmic interfaces have mass coordinates \(T_{j,N}\), \(1\le j\le J_M\), and positions \(z_{j,N}=\Phi_N(T_{j,N})\). The pinned wrap point is regular. Band masses are positive and comparable to their real reference widths; in particular their minimum is at least \(cM^{-2}\). The number \(J_M\) is fixed when rank varies.

The contour is simple modulo integer translation, lies in the protected complete-source strip, and is analytic on every open band. Its local density germs at a true seam obey

\[
 \rho_\pm(z_{j,N}+w)
 =C_{j,N}\Log_\pm w+D_{j,N}^{\pm}
  +O_M(w\Log w),
 \qquad c_M\le|C_{j,N}|\le C_M.
\tag{4}
\]

The leading coefficient is the same on the two adjacent germs. It is a small complete-source perturbation of \(-ic_j/\pi\), with \(c_j=+1\) or \(-1\). Bounds for the analytic coefficients and their needed derivatives are uniform in the original regulator family at fixed stage. The proof below allows bounded differences between \(D^+\) and \(D^-\), without requiring reflection about the seam.

The complete individual-color continuum force is zero on every open band:

\[
 \operatorname{PV}\int_0^1
 F_{\delta_N}(R_N(t)-R_N(s))\,ds=0,
\tag{5}
\]

\[
 F_\delta(u)=2\pi\cot\pi u+2\pi i u+S_\delta(u).
\tag{6}
\]

All modes of the analytic source \(S_\delta\) are retained. Pure color is used in (5): the averaged continuum equation is already the actual color equation at that target.

## One global phase at every rank

Form the finite set of circular phases

\[
 \mathcal P_N=\{0\}\cup
 \{NT_{j,N}\pmod1:1\le j\le J_M\}.
\tag{7}
\]

Choose \(\alpha_N\) to be the midpoint of a largest complementary circular gap. If \(K_M=J_M+1\), that gap has length at least \(1/K_M\), even when some phase points coincide. Hence

\[
 \operatorname{dist}_{\mathbb R/\mathbb Z}(\alpha_N,NT_{j,N})
 \ge\frac1{2K_M}=:\varepsilon_M.
\tag{8}
\]

Use the exact global uniform grid

\[
 t_i=\frac{i+\alpha_N}{N}\pmod1,
 \qquad i=0,\ldots,N-1.
\tag{9}
\]

Every seam phase belongs to the compact interval
\([\varepsilon_M,1-\varepsilon_M]\). The band masses may be irrational and may depend on \(N\); neither fact affects the construction. There is no divisibility or parity restriction.

Let \(n_j\) be the number of nodes in a band of mass \(m_{j,N}\). Uniform interval counting gives

\[
 |n_j-Nm_{j,N}|\le1.
\tag{10}
\]

For \(N\ge C_M\), every band is populated; the minimum band mass only contributes to this fixed-stage threshold. No per-band change in mass spacing is introduced.

Define the raw and centered particle arrays by

\[
 \widehat r_{N,i}=R_N(t_i),
 \qquad
 r_{N,i}^0=\widehat r_{N,i}
       -\frac1N\sum_k\widehat r_{N,k}.
\tag{11}
\]

The physical curve \(R_N\) has bounded total variation at fixed stage: the folded curve has finite length, and the color has finitely many unit jumps. Therefore bounded-variation quadrature and the continuum trace give

\[
 \left|\frac1N\sum_k\widehat r_{N,k}\right|
 \le C_M/N.
\tag{12}
\]

The centered array has exact trace zero. Common translation changes no pair force, no pair divisor distance, and no folded adjacent gap. Counts need not be reflection-paired, so (11) applies directly to odd ranks. The empirical measure differs from the fixed-stage continuum law by \(O_M(N^{-1})\) in transport distance, including the centering in (12).

## Two-sided logarithmic inverse estimate

Fix one seam, translate its mass and position to zero, and write
\(Z(s)=\Phi_N(T_{j,N}+s)-z_{j,N}\). For \(s\ne0\) set

\[
 P(s)=\frac1{Z'(s)},\qquad
 \psi(s)=\frac{s}{Z(s)},\qquad e(s)=P(s)-\psi(s).
\tag{13}
\]

Integrating (4) on either germ gives

\[
 s=CZ(s)\Log_\pm Z(s)+(D_\pm-C)Z(s)
   +O_M(Z(s)^2\Log Z(s)).
\tag{14}
\]

Consequently \(e(s)=C+O_M(Z(s)\Log Z(s))\). On a sufficiently small fixed collar,

\[
 \begin{gathered}
 |e(s)|\le C_M,\qquad
 |P(s)|+|\psi(s)|\asymp_M1+\log(1/|s|),\\
 |s\psi'(s)|\le C_M,\qquad
 |\psi(s)-\psi(t)|
 \le C_M[1+|\log(|s|/|t|)|].
 \end{gathered}
\tag{15}
\]

The last estimate permits either sign. On one side it follows by integrating \(s\psi'=\psi e/P\). Between opposite sides, inversion of (14) at equal \(|s|\) gives a bounded difference of the two \(\psi\)'s: both have the common terms \(C\log|s|-C\log\log(1/|s|)\), while the possibly different finite parts contribute only bounded constants. This is the replacement for exact local odd reflection.

Differentiating the inverse equation also gives

\[
 |Z'(s)|\asymp_M[1+\log(1/|s|)]^{-1},\quad
 |Z''(s)|\le\frac{C_M}{|s|[1+\log(1/|s|)]^2},
\]

\[
 |Z'''(s)|\le\frac{C_M}{s^2[1+\log(1/|s|)]^2}.
\tag{16}
\]

On both sides of this seam the oriented derivatives lie in a common acute cone after a fixed rotation, since their leading phase is that of \(1/(C\log|s|)\). Alternating signs of \(C\) at other seams require different local rotations but do not alter any absolute estimate here.

These local bounds, ordinary compact-band regularity, and simplicity modulo translation give the global mass-to-chord estimate

\[
 \operatorname{dist}(\Phi_N(t)-\Phi_N(s),\mathbb Z)
 \ge\frac{c_M\,d_{\rm circ}(t,s)}
 {1+\log(1/d_{\rm circ}(t,s))}.
\tag{17}
\]

For nearby pairs this follows by integrating the derivative in its local cone; pairs a fixed mass distance apart are controlled by compactness and the established absence of integer chords. The constants are uniform in the original regulator family at fixed stage.

## Pole subtraction on the actual contour

For a nonseam target \(t\), define

\[
 \mathcal R_t(s)=
 2\pi\cot\pi(\Phi_N(t)-\Phi_N(s))
 -\frac{2\pi}{\Phi_N'(t)}\cot\pi(t-s).
\tag{18}
\]

Its self value is removable and equals

\[
 \mathcal R_t(t)=\frac{\Phi_N''(t)}{\Phi_N'(t)^2}.
\tag{19}
\]

Let \(d_T(t)\) be circular mass distance to the nearest true seam. Then

\[
 \boxed{
 |\mathcal R_t(t)|+\operatorname{TV}(\mathcal R_t)
 \le\frac{C_M}{d_T(t)}.
 }
\tag{20}
\]

The total variation is over the full mass circle. Here is the extension of the [uniform seam quadrature argument](finite-beta-uniform-seam-quadrature-36.md) needed for the new alternating contour.

Near the target seam replace cotangent by its rational pole. Its differentiated subtraction is

\[
 2\left[
 \frac{Z'(s)}{(Z(t)-Z(s))^2}
 -\frac{P(t)}{(t-s)^2}
 \right].
\tag{21}
\]

Take \(t>0\); the other side is identical. On \(t/2\le s\le2t\), Taylor expansion and (16) bound (21) by \(C_M/t^2\), after its cancellation is retained. On the opposite comparable interval the denominators are sums rather than differences. Estimate (15) still cancels the common logarithmic size and gives the same bound.

For \(0<|s|<t/2\), use \(Z(s)=s/\psi(s)\) and \(P(s)=\psi(s)+e(s)\) in (21). Its absolute value is at most

\[
 \frac{C_M}{t^2}[1+\log(t/|s|)].
\tag{22}
\]

For \(|s|>2t\) inside the collar, the bound is

\[
 \frac{C_M}{s^2}[1+\log(|s|/t)].
\tag{23}
\]

Both estimates use precisely the cross-side bound in (15); an unequal finite part contributes the displayed constant one. The cone comparisons keep all denominators separated. Integrating (22)–(23) costs \(O_M(t^{-1})\). The analytic cotangent remainder and portions away from this target seam cost at most \(C_M[1+|P(t)|]\), also bounded by \(C_M/t\). Other seams are harmless in those distant portions because \(\Phi_N'\) is bounded and integrable there. Formula (19) has the same \(1/t\) bound by (16). Compact targets have an ordinary bounded total-variation estimate. This proves (20).

No reflection relation \(Z(-s)=-Z(s)\) is assumed in this proof. Nor is the kernel separately bounded by its two singular summands before their subtraction.

## Complete particle force

For the exact global grid (9),

\[
 \frac1N\sum_{k\ne i}2\pi\cot\pi(t_i-t_k)=0,
 \qquad
 \operatorname{PV}\int_0^1 2\pi\cot\pi(t_i-s)ds=0.
\tag{24}
\]

Thus the cotangent quadrature defect is exactly

\[
 \Delta_{N,i}^{\cot}
 =\left[\frac1N\sum_k\mathcal R_{t_i}(t_k)
             -\int_0^1\mathcal R_{t_i}(s)ds\right]
  -\frac1N\mathcal R_{t_i}(t_i).
\tag{25}
\]

Bounded-variation quadrature and (20) give

\[
 |\Delta_{N,i}^{\cot}|\le\frac{C_M}{N d_T(t_i)}.
\tag{26}
\]

The omitted self value in (25) is essential and has not been absorbed into a nonexistent cancellation.

For fixed target \(R_N(t_i)\), the remaining kernel

\[
 s\longmapsto
 2\pi i[R_N(t_i)-R_N(s)]
 +S_{\delta_N}(R_N(t_i)-R_N(s))
\tag{27}
\]

has total variation at most \(C_M\), uniformly in \(i,N\). On open bands this follows from the complete source derivative bound and finite contour length. Its finitely many color jumps also have bounded total variation. The self value is zero by oddness. Hence the complete regular-force quadrature error is \(O_M(N^{-1})\).

Combining this with the exact continuum equation (5), and using translation invariance of (11), proves

\[
 \boxed{
 |f_{N,i}(r_N^0)|
 \le\frac{C_M}{N d_T(t_i)}+\frac{C_M}{N},
 \qquad
 f_{N,i}(r)=\frac1N\sum_{k\ne i}F_{\delta_N}(r_i-r_k).
 }
\tag{28}
\]

Near seam \(j\), use signed labels
\(a=N(t_i-T_{j,N})\in\mathbb Z+\nu_{j,N}\). Equation (8) keeps \(\nu_{j,N}\) in a fixed compact subset of \((0,1)\), so (28) is equivalently

\[
 |f_{N,i}(r_N^0)|\le\frac{C_M}{1+|a|}+\frac{C_M}{N}.
\tag{29}
\]

In particular the global maximum force is bounded independently of rank. It need not tend to zero at the first few labels. There is no uncanceled order-one optical term away from a seam: each band already has pure color and satisfies its individual continuum equation.

## Weighted square-sum estimate

Choose fixed disjoint seam collars. Within them set

\[
 b_i\asymp_M
 \left[1+\log\frac{N}{1+N d_T(t_i)}\right]^{-1},
\tag{30}
\]

using a positive-part logarithm if necessary; take \(b_i=1\) outside slightly larger collars and a comparable fixed transition between them. The adjacent folded gaps of (11), including the wrapped edge, satisfy

\[
 |g_i|\asymp_M\frac{b_i}{N}.
\tag{31}
\]

This follows from (15)–(16), the local cone, and compact phase clearance. Thus the norms

\[
 X_N(u)=\left\|\frac{N(u_{i+1}-u_i)}{b_i}\right\|_2,
 \qquad Y_N(f)=\|b_if_i\|_2
\tag{32}
\]

are equivalent to the actual adjacent relative-strain and actual-gap-weighted force norms used in the discrete inverse. The sums are unnormalized.

There are at most a fixed-stage number of nodes at each integer distance in labels from the nearest seam. Equations (29)–(30) therefore give

\[
 Y_N(f_N(r_N^0))^2
 \le C_M\sum_{n=0}^{N-1}
 \frac1{(1+n)^2[1+\log_+(N/(1+n))]^2}
 +\frac{C_M}{N}.
\tag{33}
\]

For \(n\le\sqrt N\), the logarithmic factor is bounded below by a fixed multiple of \(1+\log N\). For larger \(n\), the remaining inverse-square tail is \(O(N^{-1/2})\), which is bounded by \(C/(1+\log N)^2\) for all \(N\ge2\). Hence

\[
 \boxed{Y_N(f_N(r_N^0))\le\frac{C_M}{1+\log N}.}
\tag{34}
\]

This estimate includes both signs of logarithmic seam coefficient, all compact grid phases selected by (7)–(9), every rounding discrepancy in (10), and the complete source at its original regulator. A universal junction correction may improve a maximum-force statement, but it is unnecessary for (34).

## Newton interface and scope

The pair guard (17), actual gap comparison (31), and protected source tube are the geometric hypotheses of the [weighted nonlinear estimate](finite-beta-weighted-strain-residual-42.md). Thus its rank-uniform quadratic and polarized remainder bounds apply to the pure-band quantile array as well. Pair antisymmetry gives exact zero total force, and (11) supplies the trace-zero section.

If the actual pure-band Jacobian has a fixed-stage inverse

\[
 X_N(J_N^{-1}f)\le C_MY_N(f)
\tag{35}
\]

on zero-sum forces, then (34) and the same contraction argument give an exact correction with

\[
 X_N(w_N)\le\frac{C_M}{1+\log N},\qquad
 \|w_N\|_\infty\le\frac{C_M}{\sqrt N(1+\log N)},
 \qquad f_N(r_N^0+w_N)=0.
\tag{36}
\]

The [actual pure-band inverse](finite-beta-pure-band-particle-inverse-46.md) proves (35) conditional on the exact complex period determinant identified by [the native kernel reduction](finite-beta-pure-contour-period-kernel-46.md). It uses scalar bulk localization and the actual logarithmic mesh, without importing the former optical cell catalog. The present result removes the raw residual and arithmetic-phase obstacles to that application. It uses no auxiliary change in the contour masses, no deleted source mode, no parity subsequence, and no hypothesis that the unweighted maximum force vanishes.
