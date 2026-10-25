# Actual seam transfer into the primitive channel

Date: 2026-10-25. The exterior force created by an exact supported seam correction admits a signed primitive estimate, an actual cell projection bound, and a small weighted square-sum bound. The uniform Dirichlet transfer maps the inner primitive norm to the exterior absolute sum with a loss of only \(\log^3(2R)\). A cut estimate transfers this statement to the actual complex array. It is stronger than applying the existing absolute-sum perturbation estimate to the entire inner force.

The construction retains the actual phase catalog, every exterior interaction, the original regulator, and the complete smooth source. The result concerns the backreaction of the supported solve. It does not provide the missing assembled global inverse. The deductions await separate independent review.

The inputs are the [actual inner inverse](finite-beta-inner-seam-primitive-inverse-41.md), the [cumulative nonlinear force identity](finite-beta-discrete-primitive-newton-norm-41.md), and the [optical-only residual estimate](finite-beta-discrete-seam-optical-defect-41.md), equations (39)–(42).

## A bounded harmonic function has controlled variation

On the uniform lattice, let
\[
(Av)_i=2\sum_{j\ne i}\frac{v_i-v_j}{(i-j)^2},
\qquad I=\{1,\ldots,n\},\qquad n\le C R.
\tag{1}
\]
Write \(A_{II}\) for its Dirichlet restriction, retaining the complete exterior diagonal. The full-line potential and its first difference satisfy
\[
AG=-\delta_0,
\qquad D_j=G_{j+1}-G_j,
\qquad |D_j|\le\frac C{1+|j|}.
\tag{2}
\]
These are the potential identities used in the [inner primitive inverse](finite-beta-inner-primitive-nonlinear-inverse-41.md).

Suppose \(h\) is bounded on \(\mathbb Z\), \(Ah=0\) on \(I\), and \(\|h\|_\infty\le1\). For an interior edge \(i,i+1\), let \(d\ge1\) be its distance to the exterior, up to an absolute additive constant. Then
\[
\boxed{
|h_{i+1}-h_i|
\le C\frac{\log^2(2+d)}d.
}
\tag{3}
\]
For bounded \(d\), increase \(C\) and use \(|h_{i+1}-h_i|\le2\). Otherwise choose a smooth sampled cutoff \(\eta\), equal to one at both sites and in a fixed fraction of the radius-\(d\) neighborhood, supported inside \(I\), with \(|\eta_j-\eta_k|\le C\min(1,|j-k|/d)\). Put \(v=\eta h\). Since \(\eta Ah=0\),
\[
(Av)_j=2\sum_{k\ne j}
\frac{(\eta_j-\eta_k)h_k}{(j-k)^2}.
\tag{4}
\]
In a neighborhood of radius \(C d\) about \(i\), the absolute sum in (4) is at most \(C\log(2+d)/d\). Outside that neighborhood it is at most \(Cd/(1+|j-i|)^2\). The compact support of \(v\) gives the exact inverse-gradient identity
\[
v_{i+1}-v_i=-\sum_jD_{i-j}(Av)_j.
\tag{5}
\]
The convolution is absolutely convergent; \(Av\in\ell^1\) and \(\sum Av=0\). Alternatively, (5) follows directly from \(AD=-\Delta\delta_0\) and the finite support of \(v\). The near part costs \(C\log^2(2+d)/d\), and the far part costs \(C/d\). This proves (3).

Summing over distances to the two endpoints yields
\[
\boxed{
|h_1|+|h_n|+\sum_{i=1}^{n-1}|h_{i+1}-h_i|
\le C\log^3(2+R).
}
\tag{6}
\]
No monotonicity of a lattice harmonic measure, continuum Poisson formula, or total positivity of the Green matrix is assumed.

## Primitive input and absolute exterior output

For arbitrary complex inner data, define
\[
\mathcal P_I(g)=\sup_{J\subset I\ {m interval}}
\left|\sum_{i\in J}g_i\right|,
\qquad S=\|g\|_1.
\tag{7}
\]
This definition includes the total inner force. It does not require that total to vanish. Let
\[
T_0=-A_{EI}A_{II}^{-1},\qquad E=\mathbb Z\setminus I.
\tag{8}
\]
The entries of \(T_0\) are nonnegative and each column sums to one. Consequently \(\|T_0g\|_1\le S\).

For any exterior datum \(\varphi\) with \(|\varphi_a|\le1\), its harmonic extension is
\[
h_b=\sum_{a\in E}(T_0)_{ab}\varphi_a,
\qquad b\in I,
\qquad h_a=\varphi_a\quad(a\in E).
\]
It satisfies \(Ah=0\) on \(I\) and \(|h|\le1\), also for complex data. Summation by parts against the partial sums of \(g\), followed by (6), gives
\[
\left|\sum_{a\in E}\varphi_a(T_0g)_a\right|
=\left|\sum_{b\in I}h_bg_b\right|
\le C\log^3(2+R)\mathcal P_I(g).
\]
Taking the \(\ell^1\) dual supremum proves
\[
\boxed{
\|T_0g\|_1
\le\min\{S,\ C\log^3(2+R)\mathcal P_I(g)\}.
}
\tag{9}
\]
In particular, this controls every exterior interval primitive. The absolute exterior sum in (9) results from cancellation in the inner data; taking its absolute value before harmonic extension would retain only \(S\).

## Transfer to the actual array

Use an actual guarded optical joined array, before any supported exact correction. Put
\[
L=1+\log N,
\qquad R=o\!\left(\frac{L^2}{(\log L)^3}\right),
\qquad H=L^3,
\qquad \ell_R=\log(2+R).
\tag{10}
\]
Let \(I_N\) be the union of the fixed-stage seam intervals of radius \(R\). With the common complex spacing \(s_N\asymp_M(NL)^{-1}\), set \(\kappa_N=(Ns_N^2)^{-1}\). The actual normalized complete block is
\[
A_N=-\kappa_N^{-1}J_N,
\qquad A_{N,II}=A_{0,II}+E_{II}.
\tag{11}
\]
Here \(A_{0,II}\) is the direct sum of the infinite uniform Dirichlet blocks. The established actual geometry gives a near-edge weight error \(C_M\eta_N/|a-b|^2\), where \(\eta_N\le C_M\log L/L\), on the \(H\)-neighborhood of each seam. Far normalized row and column tails are \(O_M(H^{-1}+(NL^2)^{-1})\). These are the hypotheses already verified for the actual inner theorem.

For \(v=A_{0,II}^{-1}k\), extended by zero, its uniform Green estimate gives
\[
|v_a-v_b|\le C_M\|k\|_1\log(2+|a-b|),
\qquad \|v\|_\infty\le C_M\ell_R\|k\|_1.
\tag{12}
\]
Define
\[
e_N=C_M\left[
\eta_N\ell_R^2+
\frac{R\ell_R}H+
\frac{R\ell_R}{NL^2}
\right].
\tag{13}
\]
The error has the two useful bounds
\[
\boxed{
\mathcal P_I(E_{II}v)\le e_N\|k\|_1,
\qquad
\|E_Ev\|_1\le e_N\|k\|_1.
}
\tag{14}
\]
In the second expression the reference exterior output is retained in the \(H\)-neighborhoods; omitted reference tails are included in the far error. The fixed number of seam catalogs changes only \(C_M\).

To prove (14), sum the near pair-force error over an inner interval. Every internal edge cancels. For an edge length \(m\le 2R\), at most \(C_Mm\) affected edges cross its boundary. Equations (11)–(12) therefore give
\[
C_M\eta_N\|k\|_1
\sum_{m\le2R}\frac{\log(2+m)}m
\le C_M\eta_N\ell_R^2\|k\|_1.
\tag{15}
\]
For \(m>2R\), at most \(C_MR\) affected edges occur, and the amplitude bound in (12) gives a smaller \(O_M(\eta_N\ell_R\|k\|_1)\) sum. For the exterior absolute sum, all surviving near edges cross the fixed boundary of \(I_N\), so the identical argument applies. The far and complete smooth-source terms are bounded in absolute sum by their column tails times \(\|v\|_1\le C_MR\ell_R\|k\|_1\). This proves (14), including the actual complex phases. Pair symmetry, rather than positivity of the actual weights, supplies the cancellation.

The existing force-side perturbation theorem gives \(\|A_{0,II}A_{N,II}^{-1}g\|_1\le2S\). Write
\[
v=A_{N,II}^{-1}g=A_{0,II}^{-1}k,
\qquad k=g-E_{II}v.
\]
Then \(\mathcal P_I(k)\le\mathcal P_I(g)+2e_NS\). Apply (9) and the exterior part of (14). For the actual transfer
\(T_N=-A_{N,EI}A_{N,II}^{-1}=-J_{EI}J_{II}^{-1}\), this proves
\[
\boxed{
\|T_Ng\|_1
\le C_M\ell_R^3\bigl[\mathcal P_I(g)+e_NS\bigr].
}
\tag{16}
\]
One may always take the minimum with the existing \((1+o_M(1))S\) bound. The new error is a cut error, not the larger absolute-sum perturbation bound on all inner rows.

## Exact nonlinear backreaction

Let \(g=f_I(r)\), \(S=\|g\|_1\), and assume \(S\ell_R/L\to0\). The exact supported solution from the inner theorem has
\[
f_I(r+u_*)=0,\qquad u_{*,E}=0,
\qquad
|u_{*,a}-u_{*,b}|
\le\frac{C_MS\log(2+|a-b|)}{NL^2}
\tag{17}
\]
inside a seam catalog, including its zero exterior. Its full nonlinear remainder is denoted by \(Q(u_*)\).

The cut estimate gains the physical endpoint factor:
\[
\boxed{
\mathcal P_I(Q_I(u_*))+\|Q_E(u_*)\|_1
\le C_M\frac{S^2}L.
}
\tag{18}
\]
For near pairs, the exact reciprocal remainder and (17) give an edge bound
\(C_MS^2\log^2(2+m)/(Lm^3)\). At most \(C_Mm\) edges of length \(m\) cross any cut. The resulting series \(\sum_m\log^2(2+m)/m^2\) converges. The exterior absolute sum crosses only the fixed inner boundary and satisfies the same estimate. Far pairs are bounded by the amplitude in (17), the global divisor guard, and \(\sum_{m\ge H}m^{-3}\); complete analytic source terms are smaller. The Gaussian has no quadratic remainder. The already proved absolute inner estimate is
\[
\|Q_I(u_*)\|_1\le C_M\frac{S^2\ell_R}L.
\tag{19}
\]

The actual exterior increment is exactly
\[
B_E=f_E(r+u_*)-f_E(r)
=T_Ng+Q_E(u_*)+T_NQ_I(u_*).
\tag{20}
\]
Applying (16), (18), and (19) gives
\[
\boxed{
\|B_E\|_1
\le C_M\ell_R^3\left[
\mathcal P_I(g)+e_NS
+\frac{S^2}L(1+e_N\ell_R)
\right].
}
\tag{21}
\]
Again the earlier \((1+o_M(1))S\) bound remains available. Formula (21) is useful when the inner residual has substantially more cancellation than its absolute sum records.

The total force is retained: \(\sum_E B_E=\sum_I g\). Thus \(B_E\), extended by zero on the inner block, need not itself be a zero-total microscopic force. The paired transfer atom \(-\mathbf1_Ig+\mathbf1_EB_E\) has zero total. After adding the original exterior residual, the exactly solved array has zero total force and zero inner force. Dropping this total-force channel would invalidate a global primitive decomposition.

For \(R=L^{3/2}\), the verified optical-only estimate on the exact coarse contour is
\[
S\le C_M\left[\ell_R+\frac{R(\log L)^2}L+\frac{RL^8}N\right].
\tag{22}
\]
Here \(e_N=O_M((\log L)^3/L)\), so even \(\ell_R^3e_NS\to0\). The nonlinear term in (21) need not tend to zero in an unweighted absolute sum. Its ratio to the original \(S\) is nevertheless small under \(S\ell_R^3/L\to0\), which (22) satisfies. No bounded primitive for the complete optical residual is inferred from (22) alone.

## Actual exterior profile and cell projection

For an inner site \(b\), let \(t_b\) be its distance to the fixed exterior. Applying (17) to a nearest exterior site gives
\[
|u_{*,b}|\le\frac{C_MS\log(2+t_b)}{NL^2}.
\tag{23}
\]
Consider an exterior site in the same seam neighborhood, at label distance \(d\ge1\) from \(I_N\). In the polylogarithmic region \(d\le H/2\), the exact nonlinear cotangent increment obeys
\[
\begin{aligned}
|B_a|&\le C_MS\sum_{t=1}^{2R}
\frac{\log(2+t)}{(d+t)^2}+\rho_N,\\
|B_{a+1}-B_a|&\le C_MS\sum_{t=1}^{2R}
\frac{\log(2+t)}{(d+t)^3}+\rho_N,
\qquad
\rho_N=\frac{C_MSR\ell_R}{N^2L^2}.
\end{aligned}
\tag{24}
\]
The second inequality follows by differentiating the target coordinate of the exact force increment; exterior adjacent gaps are \(O_M((NL)^{-1})\). The target segment is separated from the displaced inner particles by the same endpoint cone and strain guard. Other seams and the complete smooth source give the displayed smaller term. Hence
\[
\begin{array}{c|cc}
&1\le d\le R& R\le d\le H/2\\ \hline
|B_a|-\rho_N
&\displaystyle C_MS\frac{\log(2+d)}d
&\displaystyle C_MSR\frac{\ell_R}{d^2}\\[5pt]
|B_{a+1}-B_a|-\rho_N
&\displaystyle C_MS\frac{\log(2+d)}{d^2}
&\displaystyle C_MSR\frac{\ell_R}{d^3}.
\end{array}
\tag{25}
\]
Each table entry denotes an upper bound, not an equality.

Partition the exterior into consecutive physical cells of bounded fixed-stage size, treating the finite boundary fragments as separate cells. Let \(\Pi\) replace a force by its arithmetic mean on each cell. For the interval primitive norm, directly summing complete cells and the two possible incomplete boundary cells gives
\[
\|\Pi B\|_{\mathcal P}\le3\|B\|_{\mathcal P},
\qquad
\|(1-\Pi)B\|_{\mathcal P}\le4\|B\|_{\mathcal P}.
\tag{26}
\]
The optical part also has the pointwise bound given by a fixed-stage multiple of the second row of (25), provided the cell is wholly exterior. The finite inner-boundary fragments remain in the inner transfer channel. Thus the actual backreaction can be projected into acoustic cell means and optical cell remainders without losing its primitive control or discarding its phase-dependent boundary rows.

There is a corresponding far acoustic estimate. The exterior force increment is a finite sum of analytic target-coordinate differences, denoted by \(B(z)\). At physical distance \(r\) from this seam, with \(r\ge C_MR/(NL)\),
\[
|B(z)|+r|B'(z)|
\le \frac{C_MSR\ell_R}{N^2L^2r^2}+\rho_N.
\tag{27}
\]
Cutting this target function off smoothly inside physical radius \(r_H\asymp_M H/(NL)\) therefore gives a native acoustic two-point \(Y_2\) bound
\[
\boxed{
\|B^{\rm far}\|_{Y_2}
\le C_M\frac{SR\ell_R L^2}{H^2}+C_M\rho_N L^2.
}
\tag{28}
\]
Indeed the annular Hölder seminorm is bounded by the scaled derivative in (27), including the cutoff annulus, and the largest logarithmic weight there is \(O_M(L^2)\). The near region is still an inner primitive component. Equation (28) is a norm of the analytic target force on the coarse contour; passing between its coarse sampling and actual cell sampling uses (24)–(27). It is not a scalar \(Y_2\) estimate of the first exterior mesh rows. For (22), \(R=L^{3/2}\), and \(H=L^3\), its right side tends to zero.

## Compatibility with the weighted square-sum route

Let \(a_i=N|r_{i+1}-r_i-n_i|\) denote the local physical spacing magnitude, where \(n_i\in\mathbb Z\) is the protected integer image in the mass-order lift. Thus integer color shifts are removed before measuring a local gap. Use the established comparable endpoint scale. The exact exterior increment satisfies
\[
\boxed{
\left(\sum_{i\in E_N}a_i^2|B_i|^2\right)^{1/2}
\le C_M\frac S L.
}
\tag{29}
\]
On the polylogarithmic region, \(a_i\le C_M/L\), and the first row of (25) is square summable in \(d\) with bound \(C_MS\). Farther into the endpoint region, a target at seam label \(a\ge H/2\) has \(a_i\asymp_M L_a^{-1}\), where \(L_a=1+\log(N/(1+a))\). Its chord from the inner support has size \(\gtrsim_M a/(NL_a)\), so (23) gives
\[
a_i|B_i|
\le C_M\frac{SR\ell_R L_a}{L^2a^2}
+C_M\rho_N.
\tag{30}
\]
The square-sum of this tail is at most \(C_MSR\ell_R/(LH^{3/2})\), smaller than \(S/L\). The compact bulk and other smooth contributions are bounded by \(C_M\sqrt N\rho_N\), also smaller. This proves (29).

Under (22), the right side of (29) is \(O_M(L^{-1/2}(\log L)^2)\to0\). Thus the verified exact inner correction preserves smallness in the proposed weighted square-sum force norm. This is an actual backreaction bound for the constructed residual; it does not claim a uniform Dirichlet-transfer operator bound in that square-sum norm for arbitrary data. A global inverse can therefore either retain the exact inner solve with this estimate or use the weighted residual directly, provided its own full acoustic and optical inverse is established.
