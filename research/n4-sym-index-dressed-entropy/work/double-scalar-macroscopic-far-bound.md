# Dense far bound with a macroscopic original population

Date: 2026-10-22. At a fixed admissible exterior scalar radius, the actual far block of the root-only bounded correction has a direct quadratic-rank gap whenever both its far population and its original-root population are macroscopic. The estimate uses the full physical source, the full rational kernel, the actual completed paths, and the original real trace section. Its explicit radius threshold includes the balanced physical radial cost and the quadratic-rank rational cost.

The geometric action available without a signed-core calculation is proportional to \(rf\), where \(r\) is the original-root population and \(f\) is the actual far population. It must not be replaced by \(Nf\) when \(r/N\) can tend to zero. The whole positive primitive nevertheless has an exact capacity \(2r\), giving a useful large-common-circle reduction in that regime.

For the outgoing packet of [four-level completion](double-scalar-outgoing-four-level-completion.md), the packet capacities instead force \(r\ge N/6\). Its actual far-sector representative therefore gives an all-large-deficit corollary. The complete sector current and its guards, rather than the undecomposed circular annuli, are the geometric input to that corollary.

The source inequality is [two-scalar exterior](double-scalar-exterior.md), equation (11). The bounded geometry and exact far coefficient are [active common band](double-scalar-active-common-band.md) and [fixed far analytic block](double-scalar-fixed-far-analytic-block.md). The balanced radial allowance is [fixed-radius angular complement](double-scalar-fixed-radius-angular-complement.md), equations (9)–(16). These deductions await independent review.

## Actual population and contour

Put \(N=r+D\), with \(r\ge1\), and retain the original real root coordinates

$$
v_i=e^{2\pi i\xi_i},\qquad |\xi_i|\le L_0,
\qquad 1\le i\le r.
\tag{1}
$$

The original affine trace, any original root-chart faces, original scalar Cartan normalization, original \(1/r!\), and the full \(N\)-slot source remain present. For an absolute estimate, impose the original real trace section before taking an absolute value. No absolute integral of its auxiliary Fourier representation is used.

At \(|t|=|u|=e^\delta\), use the exact bounded base

$$
b=C_{-\delta/2},\qquad B=C_{9\delta/8},\qquad
\rho=\partial D_\rho,\qquad
\left|\log|z|-\delta\right|<\frac{\delta}{32}
\quad(z\in D_\rho).
\tag{2}
$$

The primitive is rooted only at the original forward locations \(tv_i,uv_i\). Its angular sector contains these locations and stays in a fixed small neighborhood of phase \(1/3\). Keep its entire boundary.

Choose completed central paths \(\gamma_b,\gamma_B\) with the common reference height \(5\delta/16\) and common endpoints at angles \(\pm W\). Write

$$
F_b=b-\gamma_b,\qquad F_B=B-\gamma_B.
\tag{3}
$$

The negatives of the endpoint connectors belong to \(F_i\). Choose the angular margins so that every actual far point, including a connector and every point of \(\rho\), has

$$
d_{\mathbb T}(\theta_{\rm far},\xi_i)\ge w_*>0
\quad\text{for all original roots }i.
\tag{4}
$$

Here \(w_*\) is fixed as \(\beta\) varies. For example, choose a sufficiently small fixed spare angular margin \(\tau_0>0\), take
\(W_\rho=L_0+E+\tau_0\), \(W=L_0+2E+3\tau_0\), and reserve separation of the three phase neighborhoods. The common-band proof works with this choice: all its radial bands are unchanged, and its angular clearance \(2\tau_0\) is stronger than the required \(c\delta\) when \(\delta<c\beta\) and \(\beta\) is small.

If an alternative contour prescription has only a shrinking margin \(w_*=O(\beta)\), the bound below still contains its actual \(w_*^2\). The high-temperature absorption statement is not asserted with a temperature-independent gap in that case.

The exact fixed-far coefficient is

$$
\mathcal R_{N,D,f}
=\frac1{f!(D-f)!}
\left\langle
F_B^f\gamma_B^{D-f}
-(F_b+\rho)^f\gamma_b^{D-f},
\Omega_N
\right\rangle_{\rm orig}.
\tag{5}
$$

This definition precedes pole clearing. It sums every subsequent central-defect insertion automatically. The two branch colors never occur together in one product. The full physical density contains

$$
Q(z)=
\frac{(1-z)(1-z^{-1})(1-tu z)(1-tu/z)}
{(1-tz)(1-uz)(1-t/z)(1-u/z)}
\tag{6}
$$

for every physical pair, together with the exact regular source and any specified collective insertion.

## Pair action

Let \(Z^0\) be the unit-modulus alphabet with the angles of the actual \(N\) physical slots in a product of (5). The ordered original-root/far pairs alone give

$$
\boxed{
\sum_{a,b=1}^N
d_{\mathbb T}(\theta_a,\theta_b)^2
\ge 2w_*^2 rf.
}
\tag{7}
$$

No separation between two far slots or between a far slot and a central auxiliary is required. In particular, central auxiliary slots may approach the common cut endpoints. Equation (7) holds on all product faces of the completed current.

Use the original independent physical coordinates

$$
(t,u,w,p)=(x_1,x_2,x_3,y),\qquad q=tuw/p,
\tag{8}
$$

with the original \(w,p\) extraction radii fixed. The remaining nome decays are uniformly comparable to \(\beta\). Let

$$
\mathcal M_N(t,u,w,p)
=\exp[(N^2-1)\mathcal F],\qquad
\mathcal F=-\frac{\pi i\Delta_1\Delta_2\Delta_3}{\sigma\tau}
\tag{9}
$$

be the exact local formal reference at the actual exterior parameters.

At the scalar face, the regular-source clumping inequality and the \(O(\beta^{-1})\) difference between the leading real Bernoulli expression and the full local formal pressure give

$$
\Re R_N(Z^0;0)
\le N^2\Re\mathcal F(0)
-\frac{c}{\beta^2}
\sum_{a,b}d_{\mathbb T}(\theta_a,\theta_b)^2
+\frac{CN^2}{\beta}.
\tag{10}
$$

The balanced scalar radial path changes \(q\). Its exact coefficient estimate is

$$
\sum_{m\ge1}\frac{|g_m(\delta)-g_m(0)|}{m}
\le\frac{C\delta}{\beta^3}.
\tag{11}
$$

The rational formal expression also gives
\(\left|\mathcal F(\delta)-\mathcal F(0)\right|
\le C\delta/\beta^3\) on the fixed physical chemical box. The physical gauge paths have total radial span \(13\delta/8\), so their additional regular-source change is at most \(C\delta N^2/\beta^2\). Combining these facts with (7) gives

$$
\boxed{
\Re R_N(Z;\delta)
\le N^2\Re\mathcal F(\delta)
-\frac{c_*rf}{\beta^2}
+CN^2\left(
\frac1\beta+\frac{\delta}{\beta^3}
+\frac{\delta}{\beta^2}\right),
}
\tag{12}
$$

where \(c_*>0\) contains the fixed angular separation. This conservative form keeps the balanced radial cost explicitly. It does not treat \(p,q\) as independent fixed extraction coordinates.

## Full absolute allowance

The common-band guards hold on every factor in (5):

$$
|1-tz_a/z_b|,\ |1-uz_a/z_b|,\
|1-tz_b/z_a|,\ |1-uz_b/z_a|
\ge c\delta.
\tag{13}
$$

All numerator factors are bounded. Hence the complete physical pair product, including original-root pairs, has logarithmic modulus at most

$$
4\binom N2\log(C/\delta)
\le 2N^2\log(C/\delta).
\tag{14}
$$

This estimate is deliberately at fixed positive \(\delta\). It is not uniform as \(\delta\downarrow0\) at fixed \(\beta\).

The completed paths have a fixed number of pieces and bounded lengths. Expanding \((F_b+\rho)^f\) costs at most \(2^f\); expanding the complete paths costs at most \(C^D\). The factorials in (5) and the original \(1/r!\) are retained. The original real trace coarea, root-chart multiplicity, scalar Cartan factors, and all remaining rank normalizations contribute at most
\(O_{\beta,\delta}(N\log(N+1))\) in this absolute upper bound. The single original abelian removal contributes \(O_{\beta,\delta}(1)\), rather than one factor per auxiliary.

For the original collective insertion \(C_L(Q_N)\) or \(D_L(Q_N)\), with \(L=\lceil\Lambda N^2/\beta^2\rceil\), retain the original full-\(N\) statistic and use

$$
\log|C_L(Q_N(Z))|,\ \log|D_L(Q_N(Z))|
\le C\Lambda\delta\,\frac{N^2}{\beta^2}+O(\delta).
\tag{15}
$$

For insertion one, set \(\Lambda=0\). This is the actual annular estimate; no auxiliary population is removed from the statistic.

Equations (12)–(15) prove, uniformly for all \(0\le f\le D\le N-1\),

$$
\boxed{
\begin{aligned}
\log\frac{|\mathcal R_{N,D,f}|}{|\mathcal M_N|}
\le {}&
-\frac{c_*rf}{\beta^2}
+\frac{N^2}{\beta^2}\mathcal L_\beta(\delta)
+O_{\beta,\delta}(N\log(N+1)),\\
\mathcal L_\beta(\delta)
:={}&C_1\beta+C_2\frac{\delta}{\beta}
+C_3(1+\Lambda)\delta
+C_4\beta^2\log(C_5/\delta).
\end{aligned}
}
\tag{16}
$$

The constants depend on the fixed chemical compact set and angular margins. They do not depend on \(r,D,f,N\).

## Dense far theorem

Fix \(\eta,\kappa>0\). Suppose

$$
r\ge\eta N,\qquad f\ge\kappa N,\qquad
0<\delta<c_{\rm src}\beta,
\qquad
\mathcal L_\beta(\delta)<\frac{c_*\eta\kappa}{2}.
\tag{17}
$$

Then

$$
\boxed{
|\mathcal R_{N,D,f}|
\le|\mathcal M_N|
\exp\!\left[
-\frac{c_*\eta\kappa}{2\beta^2}N^2
+o_{\beta,\delta}(N^2)
\right].
}
\tag{18}
$$

The sum over every allowed \(D,f\) has the same bound after changing the \(o(N^2)\) term, because there are at most \(N^2\) such pairs. This proves an actual dense-far current estimate, without interpreting the total deficit \(D\) as its far population.

The threshold is nonempty. For example, first fix \(\eta,\kappa,\Lambda\) and the angular margins, then choose \(\beta\) sufficiently small and \(\delta=c\beta^2\) with fixed sufficiently small \(c>0\). All four terms of \(\mathcal L_\beta(\delta)\) tend to zero. More restrictive radius requirements from a scalar-filter argument may be imposed simultaneously whenever they leave this threshold nonempty.

## Root-only capacity and migrated population

There is an exact structural statement even when \(r/N\to0\). With all other auxiliary slots on \(b\), the filled positive band contains precisely the \(2r\) original forward locations \(tv_i,uv_i\), counted at generic distinct parameters. A \(b\)-slot has forward radial height \(\delta/2\), below the positive band; its other scalar image is also outside. A positive slot has scalar images near radial heights \(0\) and \(2\delta\), outside the same band. Thus no auxiliary slot supplies a pole inside the positive filling.

Evaluate a product of positive boundaries by successive residues. Every captured coordinate is assigned to one of the same \(2r\) original locations. Assigning two coordinates to the same generic location gives zero because their pair kernel has a double vector zero at coincidence. The regular source and collective insertion are holomorphic there. Consequently

$$
\boxed{
\left\langle b^{D-m}\rho^m,\Omega_N\right\rangle_{\rm orig}=0
\qquad(m>2r).
}
\tag{19}
$$

The identity extends through provider collisions by the whole fixed-boundary period, so coincident colors do not invalidate it. This uses the complete primitive, not selected individual residue jets.

Therefore the whole bounded correction has the exact reduction

$$
\boxed{
\mathcal R_{N,D}
=\frac{\langle B^D,\Omega_N\rangle_{\rm orig}}{D!}
-\sum_{m=0}^{\min(D,2r)}
\frac{\langle b^{D-m}\rho^m,\Omega_N\rangle_{\rm orig}}
{(D-m)!\,m!}.
}
\tag{20}
$$

Each branch in (20) has a common-circle auxiliary population of size

$$
n\ge N-3r
\tag{21}
$$

and at most \(3r\) external physical slots. This is useful when \(r=o(N)\).

The direct pair geometry is insufficient for a uniform \(N^2\) gap in that regime. With one original root near zero and \(N-1\) auxiliary angles in a narrow clump at one fixed far angle, the pair-distance sum is only \(O(N)\). This remains true for distinct auxiliary angles in a clump of width \(O(N^{-1/2})\). The full-\(N\) clumping statistic is then \(O(1/N)\); a central collective filter does not itself exclude this configuration.

A possible signed estimate of (20) would condition on the actual large auxiliary clump mean, use zero-sum deviations for that auxiliary population as a change of variables, and keep the original \(r\)-root trace entirely outside. The common radial height cancels in its internal pair ratios; the at most \(3r\) external slots retain the resulting complex mass shifts and the original \(\rho\) anchors. No trace constraint may be transferred from the original roots to these unmarked auxiliaries. A sharp signed core bound for this conditional integral is not proved here. Equations (19)–(21), rather than a claimed dense-far suppression for all \(r\), specify the remaining root-only population.

## Outgoing packet corollary

The separate four-level completion supplies the exact outgoing packet currents

$$
J_{p,q}
=\left\langle\frac{A_+^pA_-^q}{p!\,q!},\Omega_N
\right\rangle_{\rm orig},
\qquad
D=p+q,\quad N=r+D,
\tag{22}
$$

where the positive and negative packet annuli have logarithmic radial bands

$$
A_+:\ \delta\pm\frac{\delta}{32},
\qquad
A_-:\ 2\delta\pm\frac{\delta}{4}.
\tag{23}
$$

Use the completed local sector representatives of these packet currents: all \(D\) auxiliary coordinates lie in the separated phase neighborhoods near \(+1/3\) and \(-1/3\), respectively, and their complete boundaries obey the \(c\delta\) pair guards established by that construction. The full circular annuli by themselves have no such angular support, so this sector identity is essential.

More explicitly, the sector widths are \(W_+=L_0+E+\tau\) and \(W_-=L_0+2E+2\tau\). The images \(t\Gamma_+,u\Gamma_+\) fit strictly inside the negative sector with angular margin \(\tau\). The two radial half-widths are \(\eta_+=\delta/32\), \(\eta_-=\delta/4\). Cross-sector horizontal faces therefore have radial clearance at least \(\eta_--\eta_+=7\delta/32\); when a connector removes that radial argument, the enclosing angular side has margin at least \(\tau\). The original-root/positive-sector boundary has its own \(\eta_+\) or \(\tau\) guard. Thus the complete sector products have clearance \(c\min(\delta,\tau)\), which is \(c\delta\) in the stated radius range. Their separation from the original-root neighborhood stays fixed even if the spare margin \(\tau\) is proportional to \(\beta\), because the two sectors are centered at phases \(\pm1/3\).

The packet capacity identities are

$$
p\le2r,\qquad q\le\frac32p.
\tag{24}
$$

They imply

$$
D\le5r,\qquad r\ge\frac N6.
\tag{25}
$$

In particular, packet terms with \(D>5N/6\) vanish identically.

Every auxiliary is actually far in this representative. Thus (7) applies with \(f=D\), and the source radial span is now at most \(9\delta/4\). Replacing \(13\delta/8\) by \(9\delta/4\) only changes the constants in (12)–(16), provided \(\delta<c_{\rm src}'\beta\).

For \(D\ge\kappa N\), the same proof gives

$$
\boxed{
|J_{p,q}|
\le|\mathcal M_N|
\exp\!\left[
-\frac{c_{\rm pkt}\kappa}{\beta^2}N^2
+o_{\beta,\delta}(N^2)
\right],
}
\tag{26}
$$

whenever the packet version of
\(\mathcal L_\beta(\delta)<c_{\rm pkt}'\kappa\) holds. Both constants are positive and independent of \(p,q,r,N\). The complete fixed-\(D\) outgoing sum is

$$
\begin{aligned}
\mathcal O_D
&=\sum_{\substack{p\ge1\\p+q=D}}(-1)^{p+1}J_{p,q}\\
&=\left\langle
\frac{A_-^D-(A_--A_+)^D}{D!},\Omega_N
\right\rangle_{\rm orig}.
\end{aligned}
\tag{27}
$$

Its \(O(N)\) packet terms and the further sum over \(D\ge\kappa N\) preserve (26). The vanishing of \(A_-^D\) for \(D>0\), as supplied by the packet construction, is compatible with (27) but is not needed in the absolute upper bound.

Thus the packet capacities remove the small-original-population issue for this outgoing family. The root-only correction outside the macroscopic-\(r\) range still has only the exact reduction (20) here. Neither statement alone is a full continued-index decomposition or a nonzero joint polar-signal theorem.
