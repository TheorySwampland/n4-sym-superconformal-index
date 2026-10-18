# Signed core with either mass-normal sign

Date: 2026-10-18. The compact theorem of [squashed-geronimus.md](squashed-geronimus.md) extends to light masses on either side of the first pole line, provided their distance from every physical pole layer is fixed. Consequently, a common radial translation of free auxiliary variables gives a signed compact core with fixed pole gaps while preserving their complete mutual scalar kernel. This note supplies the local core estimate and its holomorphy domain. It does not identify the translated block with the original auxiliary current after root captures.

## Fixed-gap extension

Keep the parameter order, compact interval, affine trace, source width, and notation of Geronimus (1)–(8). Thus $\mathcal S=\zeta[-R_-,R_+]$, $\zeta=e^{-i\theta}$, $T\in\zeta\mathbb R$, $n\asymp M$, and

$$
W(x)=\prod_{e=1}^{f}\Psi_b(\mu_e+\varepsilon_ex),\qquad
\mu_e=m_e^0-\varepsilon_e\zeta a_e,\qquad
\varepsilon_e\in\{1,-1\},\quad a_e\in\mathbb R.
\tag{1}
$$

Replace its mass condition (3) by the following condition. The $m_e^0$ belong to a fixed compact set, the two period normals have a fixed positive lower bound, and for some fixed $\eta>0$,

$$
\inf_{e,r,s\ge0}
\left|\ell_\theta\!\left(m_e^0+i(rb+s/b)\right)\right|
\ge\eta,
\qquad
\ell_\theta(y)=\operatorname{Im}(e^{i\theta}y).
\tag{2}
$$

The infimum is uniform over the chosen period disk and the permitted mass parameters. The real shifts $a_e$ do not enter (2). No separation from zero layers is required. Then Geronimus (8), (22), and (27), including their additional analytic numerator statements, hold with constants depending additionally on this compact mass set and $\eta$.

Here is the complete change in their proof. If a pole $\mu_e+\varepsilon_ex=-i(rb+s/b)$ lies in the fixed enlarged saddle box, the bounded mass normal and positive period normals still bound $r+s$ by a fixed constant. Increasing the fixed clearing length $L_0$ therefore makes the same polynomial-cleared weight $H=P_+P_-W$ holomorphic on that box. The clearing polynomials still have constant term one and degree $L_0f$, so the triangular identity and its $O(f)$ boundary rank are unchanged.

Condition (2) gives a fixed pole-free tube around the entire physical line. Choose the narrow endpoint rectangles and the high-FI displacement smaller than a fixed fraction of $\eta$. The unshifted $W$ is holomorphic on those rectangles and their connecting strips. Uniform hyperbolic-gamma bounds on this compact normal range give precisely Geronimus (12)–(13), with a changed constant. One can also obtain these bounds by finitely shifting each compact normal region to a positive strip, keeping its removable factors grouped. The enlarged saddle deformation uses only the cleared $H$; the high-FI deformation uses only the pole-free tube of $W$. No other step uses the sign of the mass normal, and no zero is inverted.

For example, let $\nu_0>0$ be a common lower bound for $\ell_\theta(ib)$ and $\ell_\theta(i/b)$. Both normal intervals

$$
[\eta_0,2\eta_0]\quad\hbox{and}\quad[-2\eta_0,-\eta_0],
\qquad 0<4\eta_0<\nu_0,
\tag{3}
$$

satisfy (2) with a fixed margin. Every bounded positive normal interval with a fixed positive lower endpoint also satisfies (2), including intervals beyond a zero line.

In particular, after the original quadratic modular source is decoupled, the signed estimate remains

$$
\log\left|
\frac{J^T_{n,M,\mathcal S}[W e^{\mathcal R_n}V]}
{Z^\infty_{SU,M,b}}
\right|
\le CM\sum_e(1+a_e^2)+C\delta_b M|M-n|+C|M-n|
+C(1+f^2\epsilon)+nB_V.
\tag{4}
$$

Here $V$ is the admissible analytic one-body numerator with logarithmic bound $B_V$, and $\epsilon$ is the weighted coefficient norm of the original quadratic source. The source is decoupled before estimating the core; its linear-field cost remains $Cf(F+G)$ and its Gaussian cost remains $C(1+f^2\epsilon)$. There is no new $N(F+G)$ cost.

## Common radial auxiliary translation

Write $s=\sqrt{\sigma\tau}=i|s|e^{i\theta}$, with $|s|\asymp\beta$, and let $t=e^{2\pi i\Delta_t}$ and $u=e^{2\pi i\Delta_u}$ have exterior radial logs $\delta_t,\delta_u=O(N^{-2})$. Keep the actual physical core mean $c$ real. A free auxiliary displacement is

$$
X_j=r_j-\frac{i\rho_j}{2\pi},\qquad
a_j=\frac{iX_j}{s},\qquad
\lambda_v=\frac{i\Delta_v}{s},\quad v=t,u.
\tag{5}
$$

For an auxiliary near the positive or negative light orientation, the outgoing arguments are respectively $\lambda_v+x-a_j$ and $\lambda_v+a_j-x$. On the physical core line their exact normals are

$$
\ell_\theta(\lambda_v+x-a_j)
=\frac{\rho_j-\delta_v}{2\pi|s|},\qquad
\ell_\theta(\lambda_v+a_j-x)
=-\frac{\rho_j+\delta_v}{2\pi|s|}.
\tag{6}
$$

Take one common center $\rho=2\pi\eta_*|s|$, where $\eta_*>0$ is fixed and smaller than the first nonzero nome-normal gap, and allow independent perturbations $|\rho_j-\rho|\le a_*\beta$ with a sufficiently small fixed $a_*>0$. For fixed temperature and sufficiently large $N$, (6) lies in fixed positive and negative intervals of the form (3). The other retained light masses have a bounded normal range and remain separated from their pole layers after reducing $\eta_*$ and $a_*$ if necessary. The third flavor may cross a zero line; this is allowed by (2).

Thus (4) applies directly to the original outgoing light factors. No external Vandermonde is consumed, and no Cauchy–Vandermonde expansion or extra raw core variable is needed. For $f\le3h$, $|M-n|\le Ch$, and tangential mass displacement at most $C(1+\Gamma/\beta)$, its light-specific cost is

$$
CNh\left(1+\frac{\Gamma^2}{\beta^2}\right)
+C\delta_b Nh+C(1+h^2\epsilon)+nB_V.
\tag{7}
$$

This is a signed core bound, before estimating or integrating any mutual auxiliary interaction.

If the original free-auxiliary scalar factor is the full product of

$$
Q(z)=\frac{(1-z)(1-z^{-1})(1-tu z)(1-tu/z)}
{(1-tz)(1-uz)(1-t/z)(1-u/z)},
\tag{8}
$$

then translating all its variables by $z_j\mapsto e^\rho z_j$ preserves every ratio and hence that complete factor exactly. Its diagonal scalar prefactor is also unchanged. In particular, this operation creates no free-auxiliary pair crossing. Independent variations in the small surrounding polyannulus are used only for the analytic-source norm, with the mutual $Q$ factor kept outside that source.

## Analytic source and measure

Fix the physical core fiber while varying the auxiliary parameters. The radial gap in (6), together with the smaller-than-nome choice of $\rho$, separates every core–auxiliary scalar pole from that fiber throughout a polyannulus of width $a_*\beta$ about the translated auxiliary torus. The regular elliptic source is holomorphic there after further reducing the fixed constants. Therefore the exact compact core integral is a holomorphic function of those free auxiliaries on that polyannulus. Differentiation under the compact integral is justified by the uniform separation. This statement concerns the source after factoring out the complete mutual auxiliary scalar kernel; it does not extend a hard angular indicator or a moving core integration boundary holomorphically.

The core coordinates and their mean have not moved. Their real affine trace remains the original one, and the Fourier projection remains Geronimus (25) on its original line. In the $U(N)$ physical disintegration the induced measure is still $\sqrt n\,dc\,dH_{n-1}$ before the original Weyl normalization. Complex auxiliary coordinates do not enter that mean or trace. Keep the inherited auxiliary coefficient as supplied by its current; no new $1/h!$ is inserted. If the assembled ratio-dependent $U(N)$ expression is converted to $SU(N)$, retain its original abelian divisor exactly once, as in [double-scalar-annular-one-direction.md](double-scalar-annular-one-direction.md).

On the period source circle, hold $s$, $\Delta_t$, $\Delta_u$, and the auxiliary paths fixed while varying $b$; obtain $\Delta_3$ from balance. This keeps the scalar radial gaps fixed. The original quadratic source correlations and diagonal terms are retained before applying (4). Keep the original modular contact and affine scalar once; the fixed-gap extension adds no new gamma shift or contact.

## Current interface

Equations (4)–(7) concern the translated free block. Moving the original auxiliary current to that block crosses genuine core–auxiliary divisors and requires their exact residue or Leray-tube current. This note supplies no bound for those captured strata. In particular, a captured physical root cannot simply be translated with its cluster: that additional homotopy may recruit more roots and is not covered by the original auxiliary-count bound.

The local result leaves the free mutual $Q_h$ intact and gives a holomorphic core source on a fixed $\beta$-scale polyannulus. Applying the signed functional of [double-scalar-functional.md](double-scalar-functional.md) additionally requires the appropriate whole closed auxiliary cycle and its retained capture current. Neither a sector restriction nor a collapsed root cloud is automatically such a cycle.
