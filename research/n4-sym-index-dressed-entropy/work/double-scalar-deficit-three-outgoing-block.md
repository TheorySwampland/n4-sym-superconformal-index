# Deficit-three outgoing block

Date: 2026-10-20. A complete polar block of the actual deficit-three positive primitive has a signed-core bound. The block has two positive root captures and the entire negative-phase outgoing capture of the remaining auxiliary. It includes the shared-parent square and all two-parent contributions with their common coefficient. An exact product-contour representation keeps these residues together and has explicit scalar-scale clearance from all three mixed walls. The existing physical signed-core reduction then gives exponential suppression at the prescribed \(N^{-2}\) exterior radius.

This closes this particular fixed-deficit outgoing block, including its inherited angular sides. It is not a regulator-uniform bound as the radius tends independently to zero, a bound for every deficit-three component, or a growing-deficit estimate for the whole outgoing family. The new deduction awaits independent review.

The primitive coefficient and unchanged-source convention are [marked inner return](double-scalar-marked-inner-return.md). The nonzero shared-parent square is [simultaneous inverse transport](double-scalar-simultaneous-inverse-transport.md). The signed-core input is [mixed signed core source](double-scalar-mixed-core-source.md), with the external estimates of [mixed mean projector and contact budget](double-scalar-sparse-mixed-projector.md). The argument below uses their algebraic core reduction on its explicitly specified auxiliary contours; it does not identify this block with a different mean-sector cycle.

## Actual primitive coefficient

Let \(D=3\), \(r=N-3\), and retain the original roots

$$
V=(v_1,\ldots,v_r),\qquad
v_i=e^{2\pi i\xi_i},\qquad
\xi\in T_0^{(r)}
=\left\{\xi\in[-L_0,L_0]^r:\sum_i\xi_i=0\right\}.
\tag{1}
$$

Write \(A_j=C_j-b\), and let \(\rho\) be the complete positive root-capture current before attachment assignments are evaluated. The actual positive-primitive expansion contains

$$
\frac{P_3(A-\rho)}{3!}
=\frac{P_3(A)}{3!}
-\frac{\rho P_2(A)}{2!}
+\frac{\rho^2P_1(A)}{2!}
-\frac{\rho^3}{3!}.
\tag{2}
$$

Since \(P_1(A)=A_1=C_1-b\), the term considered here is exactly

$$
\frac{\rho^2}{2!}(C_1-b).
\tag{3}
$$

The two positive labels are symmetric. The third label is the specified residual annular coordinate. Thus its coefficient is \(1/(2!1!)\), already obtained from the original \(1/3!\). There is no extra choice of a distinguished auxiliary after (3).

We take the complete negative-phase polar component of the last factor in (3). Other phase components of \(C_1-b\) remain outside this block.

## Physical domain and all mixed guards

Use logarithmic polar coordinates \(z=e^{\varrho+2\pi i\theta}\), and take

$$
|t|=|u|=e^\delta,\qquad
\frac{\arg s}{2\pi}=\frac13+\epsilon_s,\qquad
|\epsilon_s|\le E,\quad s=t,u.
\tag{4}
$$

Here \(\delta>0\) will later satisfy \(\delta\asymp N^{-2}\). Choose a fixed angular margin \(\tau\asymp\beta\), with \(E=O(\beta)\), and sufficiently small \(L_0,E,\tau\) that the three phase patches remain disjoint. All domains below fit inside the original physical source annulus. Small scalar radial perturbations of size \(c\delta\) preserve the guards, so equal modulus is not a singular contour requirement.

Define the positive rectangle

$$
D_+
=\left\{
\left|\theta-\frac13\right|<L_0+E+\tau,\quad
\frac{3\delta}{4}<\varrho<\frac{5\delta}{4}
\right\},
\qquad
\Gamma_+=\partial D_+.
\tag{5}
$$

It contains every node \(tv_i,uv_i\). Define the negative annular sector

$$
A_-
=\left\{
\left|\theta-\frac23\right|<L_0+2E+2\tau,\quad
-\frac{\delta}{2}<\varrho<3\delta
\right\},
\qquad
\Gamma_-^{\mathrm{out}}=\partial A_-.
\tag{6}
$$

The negative lift \(2/3\) is equivalent to \(-1/3\). All boundaries carry their positive complex orientation.

The crucial inclusions and exclusions are

$$
t\overline D_+\,,\ u\overline D_+
\Subset A_-,
\qquad
\{v_i/t,v_i/u\}_i\cap\overline A_-=\varnothing,
\qquad
(tu)^{-1}\overline D_+\cap\overline A_-=\varnothing.
\tag{7}
$$

Their radial margins are explicit:

$$
\begin{array}{c|c}
\text{physical node set}&\text{logarithmic radial range}\\ \hline
tD_+,uD_+ &[7\delta/4,\,9\delta/4]\\
\{v_i/t,v_i/u\}_i&\{-\delta\}\\
(tu)^{-1}D_+&[-5\delta/4,\,-3\delta/4].
\end{array}
\tag{8}
$$

The first range is strictly inside (6); the other two lie below its inner side. The angular margins in (5)–(6) give clearance at least \(\tau\) where a vertical side is used.

Consequently, on \(\Gamma_+\times\Gamma_-^{\mathrm{out}}\), all three mixed walls are separated:

$$
\boxed{
\operatorname{dist}_{\log}
\left(\frac{x}{q},\{t^{-1},u^{-1},tu\}\right)
\ge c\min(\delta,\tau).
}
\tag{9}
$$

The product wall \(x/q=tu\) is a zero of the full rational pair kernel, but becomes a pole in a separate multiplier of the signed-core reduction. The last exclusion in (7) therefore remains necessary. It is not inferred from the two outgoing pole guards.

Every original-root scalar node is at distance at least \(c\delta\) from its relevant auxiliary boundary. The positive-positive ratios remain near phase zero, away from scalar pole phases. No coincident positive node or color requires a separate inverse Vandermonde estimate.

For the annular prescription one may choose the initial inner radius \(b=e^{-\delta/2}\) and the first outer radius \(C_1=e^{3\delta}\); the later outer levels in (2) can be chosen farther out with their prescribed strict nesting. At fixed deficit three all these levels lie in the source tube for large \(N\). If an admissible initial outer level is farther out, its negative-phase segment can be moved to the outer side in (6) without crossing another negative-phase divisor. This retains the connecting angular sides.

## Exact whole outgoing current

Let \(F_N=e^{R_N}B_N\) be the unchanged physical source, where \(B_N=1\) or the established central collective filter. Put

$$
K_{3\mid r}(x_1,x_2,q;V)
=Q(x_1/x_2)Q(x_1/q)Q(x_2/q)
\prod_{i=1}^r Q(x_1/v_i)Q(x_2/v_i)Q(q/v_i).
\tag{10}
$$

With \(d\mu(z)=dz/(2\pi iz)\), the block is

$$
\boxed{
\begin{aligned}
\mathcal O_{3}
={}&
\frac{\sqrt r\,c^N}
{r!\,2!\,\mathcal A_{\mathrm{ab}}}
\int_{T_0^{(r)}}\mathscr Q_r(V)
\int_{\Gamma_+^2\times\Gamma_-^{\mathrm{out}}}
K_{3\mid r}(x_1,x_2,q;V)\\
&\hspace{35mm}\times
F_N(V,x_1,x_2,q)\,
d\mu(x_1)d\mu(x_2)d\mu(q)\,
dH_{r-1}(\xi).
\end{aligned}
}
\tag{11}
$$

The abelian divisor \(\mathcal A_{\mathrm{ab}}\) and the full-rank normalization are the original ones. Every physical slot remains in \(F_N\), including in its collective statistic with denominator \(N^2\).

For \(q\) on the boundary (6), the possible positive-coordinate mixed nodes \(q/t,q/u\) lie outside \(\overline D_+\). Its other mixed nodes have the wrong phase. Thus either positive contour captures precisely the original-root pool \(\{tv_i,uv_i\}_i\), and the positive-positive interaction creates no additional pole in \(D_+\). The two positive periods in (11) are therefore exactly \(\rho^2/2!\) in (3), at the level of the full coupled integrand.

Conversely, for \(x_1,x_2\in\Gamma_+\), the only \(q\)-poles inside (6) are

$$
q=tx_1,\ ux_1,\ tx_2,\ ux_2.
\tag{12}
$$

All inverse-root providers \(q=v_i/t,v_i/u\) are excluded by (7). Thus (11) is the complete outgoing \(q\)-pool of the specified primitive term, not an estimate for its regular positive-period part.

The two integration orders are legitimate at finite positive \(\delta\), because their product boundaries are clear. At colliding nodes the right side of (12) means the grouped period (11). In particular, after the positive fork \(x_1=tv_i,\ x_2=uv_i\), the two providers \(ux_1\) and \(tx_2\) coincide at \(q=tu\,v_i\). Their two poles meet one wheel zero and produce the nonzero square coefficient

$$
\mathcal A_\square^+
=R_t^2R_u^2Q(t/u)\,(tu)Q'(tu),
\tag{13}
$$

with source \(F_N(V,tv_i,uv_i,tu\,v_i)\). The two positive label orders have already canceled the \(1/2!\). For distinct positive parents, (12) also retains every surviving axis extension and its interaction with the other positive capture. None of these terms is bounded separately.

## Inherited face

The boundary in (6) consists of four actual pieces:

* The outer arc at \(\varrho=3\delta\), with increasing angle.
* The inner arc at \(\varrho=-\delta/2\), with decreasing angle.
* The two radial sides at the displayed angular endpoints, joining those arcs with the positive boundary orientation.

These are precisely the closed-sector completion of the negative-phase part of \(C_1-b\). They are all included in (11). The positive boundary (5) likewise retains its four sides for each positive label. Therefore (11) includes every product face and corner required by these closed auxiliary factors.

No original root is moved. Its hard domain remains (1), and no root endpoint is discarded or replaced by an auxiliary endpoint. In a real-Fourier implementation the phase remains

$$
\exp\!\left(2\pi i\lambda\sum_{i=1}^r\xi_i\right),
\tag{14}
$$

with exactly the original \(r\) marks. Taking a residue in (12) changes only the physical source and pair factors, not this trace.

When several angular sectors are used to describe the same annular deformation, their common radial sides cancel with opposite orientations for the entire coupled form. Equation (11) keeps the sides of this selected sector until that adjacent-sector sum is formed. Its estimate includes them, so it needs no cancellation with an omitted sector.

## Signed-core estimate

Apply the existing mixed two-determinant reduction to (11), before evaluating (12). Here the orientation counts are \(p=2,q=1,D=3\). For overlap \(j\in\{0,1,2,3\}\), put

$$
d=3-j,\qquad k=6-j,\qquad m=N-9+j.
\tag{15}
$$

The retained rank is \(m\ge N-9\). Relative to the usual \(1/3!\) auxiliary normalization, (11) has the factor \(\binom32=3\). The exact overlap coefficient is therefore

$$
\frac{(-1)^d}{2!\,j!\,d!^2\,m!}.
\tag{16}
$$

The two raw \(3\times3\) Cauchy determinants, their polynomial complementary minors, and the full mixed external multiplier remain outside the signed analytic core. The original real coarea and trace are still

$$
\frac r{\sqrt m}\,d^k\xi_{\mathrm{raw}}\,dH_{m-1}(\xi_{\mathrm{core}}),
\qquad
\sum_{\mathrm{core}}\xi_i
=-\sum_{\mathrm{raw}}\xi_i.
\tag{17}
$$

Complex auxiliary locations do not enter (17). The original Gaussian source is decoupled before exposing rows, so the surviving linear source-field coefficient is \(O(3)\), not \(O(N)\). The physical full-source and collective-filter theorem therefore applies directly; no new assumed holomorphic test source is introduced here.

There are exactly six raw Cauchy factors per double Leibniz term. Their actual contour guards give

$$
\prod_{\mathrm{raw}}|\text{Cauchy factor}|
\le
e^{C(1+L_1/\beta)}
\left(\frac{C\beta}{\delta}\right)^6.
\tag{18}
$$

There are two positive-negative pairs. For each, retain all three first-layer factors of the mixed multiplier. Equation (9) bounds their product by at most three scalar-gap powers. All other external factors have the fixed-temperature allowance. Hence

$$
|\text{complete external multiplier}|
\le
e^{C/\beta^2}
\left(\frac{C\beta}{\delta}\right)^6.
\tag{19}
$$

Both estimates are uniform through \(t=u\), because the determinant and ordinary-period grouping precede the bounds. Their combined scalar-gap exponent is at most twelve. The number of determinant terms is fixed, their exact factorials are (16), and all normalized contour lengths are bounded independently of \(N,\delta\).

The source estimate is the actual signed-core allowance at deficit three. Relative to the same physical Cardy reference \(\mathcal M_N\), (18)–(19) give

$$
\boxed{
\begin{aligned}
\log\left|\frac{\mathcal O_3}{\mathcal M_N}\right|
\le{}&
-\frac{3cN}{\beta^2}
+\frac{3CNL_1^2}{\beta^2}
+\frac{3CN}{\beta}+3CN
+\frac C{\beta^2}
\\
&+C\log(N/\beta)
+12\log\left(\frac{C\beta}{\delta}\right).
\end{aligned}
}
\tag{20}
$$

This is a bound for the complete physical pairing (11), not a pointwise bound on a collapsed square coefficient. It retains the signed rank-\(m\) core and the unchanged affine disintegration throughout.

Take

$$
c_0N^{-2}\le\delta\le C_0N^{-2}.
\tag{21}
$$

Choose the fixed phase margins and \(L_1\) small, then a sufficiently small fixed temperature, and finally large \(N\). The logarithmic terms in (20) are \(O(\log(N/\beta))\), so

$$
\boxed{
\left|\frac{\mathcal O_3}{\mathcal M_N}\right|
\le e^{-c'N/\beta^2}.
}
\tag{22}
$$

The central filter contributes its already established factor at most
\(1+144e^{-c_0K/2}\); the filter-removal difference has the additional factor
\(144e^{-c_0K/2}\). At most \(D+k\le9\) exceptional physical slots are exposed in the reduction, and all remain in its original \(N\)-slot statistic.

## Closed block and remaining limit

The closed object is the entire negative outgoing pole family of the \(m=2\) term (3). Its square, the different-parent axis extensions, their shared-node limits, the full physical source, and the auxiliary angular sides are one exact current. The estimate uses a clear representation of that polar current and the actual signed core, rather than assigning an independent norm to an isolated residue.

The \(m=0,1,3\) primitive terms and the other phase components of (3) are not included. If original roots are subsequently transported, the guards in (7) must be rechecked and any new root-crossing tubes retained; (22) concerns the original real-root representation. A different transported representation has the same collective bound only after its exact complete incidence identity with (11) has been supplied.

Finally, the explicit loss in (20) depends on the scalar radius. It is harmless at fixed deficit three under (21). Repeating this argument with a growing number of mixed pairs can again produce a \(D^2\log N\) cost. Thus the result supplies a complete polar small block, including a genuine square branch, while leaving the dense outgoing and full postwall-projector problem open.
