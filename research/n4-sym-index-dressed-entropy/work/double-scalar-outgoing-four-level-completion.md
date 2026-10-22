# Four-level completion of the outgoing family

Date: 2026-10-22. The complete thirteen-packet outgoing family has an exact representation on four full gauge circles. Their radial levels are fixed multiples of the scalar regulator, independently of packet count or auxiliary degree. The same current has a completed local two-sector representation in which every auxiliary coordinate stays a fixed angular distance from the original roots. The root-capture capacities imply \(D\le5r\), hence original-root population \(r\ge N/6\).

The full circles give single-valued whole-current scalar continuation for every scalar phase. The local sectors give actual far support and scalar clearance on every roof, connector, and product face. The source, factorials, original marks, and physical trace remain unchanged. This is an exact family merge and geometry theorem; the deduction awaits independent review. Analytic bounds are supplied separately in [macroscopic far bound](double-scalar-macroscopic-far-bound.md) and [outgoing global filtered bound](double-scalar-outgoing-global-filtered-bound.md).

The initial current is [growing outgoing product](double-scalar-growing-outgoing-product.md), equations (5)–(10). Its packet expansion is [outgoing packet defect](double-scalar-outgoing-packet-defect.md), equation (7), and its capacities are [provider outgoing capacity](double-scalar-provider-outgoing-capacity.md). The upstream identity is [forward-wall subset current](double-scalar-growing-wall-subset.md).

## Actual outgoing family

Let \(V=(v_1,\ldots,v_r)\) be the original unit-modulus roots, \(p,q\ge0\), \(D=p+q\), and \(N=r+D\). Here \(p,q\) are auxiliary counts, not physical period fugacities. Put
$$
Q(z)=
\frac{(1-z)(1-z^{-1})(1-tu z)(1-tu/z)}
{(1-tz)(1-uz)(1-t/z)(1-u/z)},
\qquad d\mu(z)=\frac{dz}{2\pi iz}.
\tag{1}
$$
The full auxiliary density is
$$
\begin{aligned}
\Omega_D(X,Y;V)
={}&\prod_{a<c}Q(x_a/x_c)\prod_{b<d}Q(y_b/y_d)
\prod_{a,b}Q(y_b/x_a)\\
&\times\prod_{a,i}Q(x_a/v_i)\prod_{b,i}Q(y_b/v_i)
F_N(V,X,Y)\,d\mu(X)d\mu(Y).
\end{aligned}
\tag{2}
$$
The source \(F_N=e^{R_N}B_N\) retains the original collective insertion and all \(N\) physical slots. The original-root kernel, Weyl factor, scalar normalization, abelian removal, original-root chart, coarea, and Fourier character remain in their original outer operation.

The actual complete outgoing product is
$$
\boxed{
\mathcal J_{p,q}(V)
=\frac1{p!q!}\int_{\Gamma_+^p\times\Gamma_-^q}
\Omega_D(X,Y;V).
}
\tag{3}
$$
Its positive variables capture only \(tv_i,uv_i\). Its negative variables capture the full outgoing pool, including the shared \(tu\,v_i\) node of a positive fork. Taking these two residue operations gives exactly the packet types
$$
A\subset\{t,u\},\qquad B\subset\mathcal B_A,
\quad
\mathcal B_\varnothing=\varnothing,\quad
\mathcal B_{\{t\}}=\{t^2\},\quad
\mathcal B_{\{u\}}=\{u^2\},\quad
\mathcal B_{\{t,u\}}=\{t^2,tu,u^2\}.
\tag{4}
$$
There are \(1+2\cdot2+2^3=13\) types, with content \(\{1\}\cup A\cup B\). The exact activities and interpacket factors are those of outgoing packet defect (5)–(7). The \(p!q!\) in (3) already cancel the ordered auxiliary assignments. Individual packet terms are not given separate prescriptions at collisions.

## Narrow completed sector

Work first on
$$
|t|=|u|=e^\delta,\qquad
\frac{\arg s}{2\pi}=\frac13+\epsilon_s,\quad
|\epsilon_s|\le E,\qquad s=t,u,
\tag{5}
$$
with original-root arguments \(\xi_i\in[-L_0,L_0]\). Choose
$$
W_+=L_0+E+\tau,\qquad
W_-=L_0+2E+2\tau,\qquad
\eta_+=\frac{\delta}{32},\qquad
\eta_-=\frac{\delta}{4}.
\tag{6}
$$
All three phase neighborhoods are disjoint, and \(\tau\asymp\beta\). In logarithmic polar coordinates \(z=e^{h+2\pi i\theta}\), set
$$
\begin{aligned}
D_+^{\rm n}
&=\{\delta-\eta_+<h<\delta+\eta_+,\ |\theta-1/3|<W_+\},\\
D_-^{\rm n}
&=\{2\delta-\eta_-<h<2\delta+\eta_-,\ |\theta-2/3|<W_-\}.
\end{aligned}
\tag{7}
$$
Their complete positive boundaries are \(\Gamma_\pm^{\rm n}\).

The current (3) equals the product on these narrow boundaries. First shrink the positive radial interval from \((3\delta/4,5\delta/4)\) to \((\delta-\eta_+,\delta+\eta_+)\), keeping the old negative boundary. Original forward nodes stay inside. Inverse images of the old negative roofs stay outside the positive interval; images of its angular connectors stay outside the positive angular interval by (6).

Next shrink the negative interval from \((-\delta/2,3\delta)\) to \((2\delta-\eta_-,2\delta+\eta_-)\). Its outgoing nodes \(tx_a,ux_a\) remain inside. Original inverse-root nodes remain below the inner boundary. Same-phase negative variables supply no scalar pole in this negative phase deformation. The order just stated avoids identifying the old positive roof with an inverse image of the new negative roof.

Every connector and intermediate product face is retained. The strict inclusions are
$$
t\overline{D_+^{\rm n}},\
u\overline{D_+^{\rm n}}
\Subset D_-^{\rm n},
\qquad
\eta_- -\eta_+=\frac{7\delta}{32},
\tag{8}
$$
with angular margin at least \(\tau\). An inverse image of a negative roof has level \(\delta\pm\eta_-\), outside the narrower positive interval. An inverse image of a negative connector is outside the positive angular interval.

## Every face is guarded and far

On the complete narrow product boundaries, every scalar denominator between auxiliaries or between an auxiliary and an original root satisfies
$$
\boxed{
|1-sz_a/z_b|,\ |1-sz_b/z_a|
\ge c\min(\delta,\tau),\qquad s=t,u.
}
\tag{9}
$$
For \(\delta\ll\tau\), this is \(c\delta\). Same-phase pairs are angularly separated from the scalar pole phases. For a positive-negative pair, a negative roof is radially separated from every forward image of the positive boundary by \(\eta_- -\eta_+\). A negative connector is angularly separated from every such image by \(\tau\). This covers connector-connector corners as well.

The positive-original-root guard is \(\eta_+\) on roofs and \(\tau\) on connectors. Negative-original-root scalar nodes have radial levels outside the negative interval. No vector or wheel zero is discarded to prove these guards.

There is a fixed \(d_0>0\) such that every auxiliary boundary point has angular distance at least \(d_0\) from every original root. Thus
$$
\boxed{
\sum_{a,b=1}^{N}d_{\mathbb T}(\theta_a-\theta_b)^2
\ge 2d_0^2 rD.
}
\tag{10}
$$
Only original-root/auxiliary pairs are used in this inequality. The angles are those of this actual sector representative. In particular all \(D\) auxiliary slots are far. This statement is not assigned to the full circles below.

## Four full circles

Let \(C_h\) denote the positive full circle of logarithmic radius \(h\), and put
$$
\boxed{
\mathsf A_+=C_{\delta+\eta_+}-C_{\delta-\eta_+},
\qquad
\mathsf A_-=C_{2\delta+\eta_-}-C_{2\delta-\eta_-}.
}
\tag{11}
$$
Then
$$
\boxed{
\mathcal J_{p,q}(V)
=\frac1{p!q!}
\left\langle\mathsf A_+^p\mathsf A_-^q,\Omega_D(\,\cdot\,;V)\right\rangle.
}
\tag{12}
$$

To prove (12), first enlarge each narrow negative sector to the full annulus \(\mathsf A_-\), keeping the positive variables on \(\Gamma_+^{\rm n}\). The annulus contains \(tx_a,ux_a\), and the sector already contains all their angles. It contains no original-root node, whose level is \(\pm\delta\), and no inverse positive node, whose level is near zero. Multiplying or dividing the entire negative radial interval by a scalar moves it outside itself because \(2\eta_-<\delta\). Therefore other negative variables introduce no pole in the enlargement, including after earlier variables have been replaced by full circles.

Next enlarge the positive sectors to \(\mathsf A_+\). For a negative variable on either full circle, its inverse images have levels
$$
(2\delta\pm\eta_-)-\delta=\delta\pm\eta_-,
\tag{13}
$$
outside the positive annulus. Its forward images are farther out. Other positive variables supply images near levels zero or \(2\delta\), also outside. The only positive enclosed poles are still \(tv_i,uv_i\). This proves the identity sequentially without adding a new provider.

The four levels are
$$
\frac{31\delta}{32},\quad \frac{33\delta}{32},\quad
\frac{7\delta}{4},\quad \frac{9\delta}{4}.
\tag{14}
$$
Within either band the width is less than \(\delta\). Across the bands, radial differences stay at least \(7\delta/32\) from the scalar shift \(\delta\). Root-positive circle clearance is \(\delta/32\). Hence every full-circle monomial has scalar clearance \(c\delta\), independently of every angle and population. If an exact interface exposes reciprocal \(tu\) factors, these levels also avoid the product shift \(2\delta\) by a fixed multiple of \(\delta\).

Including the unit original roots, the radial span is \(9\delta/4\). The source therefore needs an \(O(\delta)\) ratio collar, with no \(D\delta\) factor. The signs in (11) are the annular boundary orientations; the coupled source remains inside the current.

## Whole outgoing sum

On the equal-modulus slice the restoration sign at the combined two-color forward wall is \((-1)^{p+1}\). The all-negative residual component at degree \(D\) is
$$
\mathcal O_D
=\sum_{\substack{p+q=D\\p\ge1}}(-1)^{p+1}\mathcal J_{p,q}.
\tag{15}
$$
For the physical source, all auxiliary slots are symmetric. The ordinary-power identity gives
$$
\boxed{
\mathcal O_D
=\left\langle
\frac{\mathsf A_-^D-(\mathsf A_- -\mathsf A_+)^D}{D!},
\Omega_D
\right\rangle.
}
\tag{16}
$$
For \(D>0\), the \(\mathsf A_-^D\) period vanishes: without a positive provider its annulus contains no root pole or image of another negative variable. Thus (16) also equals the negative of the second power. Keeping both terms displays the original exclusion of \(p=0\).

For an insertion symmetric only within the two lists, retain (12) and (15); an ordinary-power collapse of that different colored source is not asserted. Expanding the physical (16) into four circles has normalized coefficient mass at most \(4^D/D!\), or mass \(4^D\) if the common \(1/D!\) is left outside. There is no packet count per bare root and no extra fork factorial.

## Capacity and original rank

Positive residues select a subset of the \(2r\) original forward nodes. Their double pair zero forbids repeated occupancy:
$$
p\le2r.
\tag{17}
$$
If \(f\) original roots carry a positive fork and \(s\) carry one positive child, then \(p=2f+s\). Their outgoing pool (4) has \(3f+s=p+f\) nodes. Negative repeated occupancy is again killed by its pair double zero. Therefore
$$
q\le p+f\le\left\lfloor\frac{3p}{2}\right\rfloor.
\tag{18}
$$
These complete-period identities hold generically and extend through confluence by the grouped contour continuation. In particular they retain the shared square node.

Every nonzero term satisfies
$$
\boxed{
D=p+q\le5r,\qquad
r=N-D\ge N/6,\qquad D\le5N/6.
}
\tag{19}
$$
Here \(r\) is the ORIGINAL root count before any row exposure, not the eventual signed-core rank. Combining (10) and (19) gives
$$
\sum_{a,b}d_{\mathbb T}(\theta_a-\theta_b)^2
\ge \frac{d_0^2}{3}ND.
\tag{20}
$$
This is the geometric input for the macroscopic-\(D\) estimate. It is distinct from that analytic estimate.

## Whole-current scalar continuation

For unequal exterior logs set
$$
\delta_s=\log|s|,\qquad
\bar\delta=\frac{\delta_t+\delta_u}{2}>0,\qquad
|\delta_s-\bar\delta|<\frac{\bar\delta}{128},
\quad s=t,u.
\tag{21}
$$
Use (14) with \(\delta=\bar\delta\). Root-positive clearance is at least \(3\bar\delta/128\), and positive-negative scalar clearance at least \(27\bar\delta/128\). Same-band gaps stay positive. These are modulus guards for all scalar phases.

Choose \(\bar\delta<c_0\beta\) within the original source chamber, including its physical balancing dependence. At a given scalar point, freeze the four gauge circles in a small complex parameter neighborhood. Their integral is holomorphic. Nearby admissible radial choices have the same period by pole-free deformation. Since the circles are closed and the source is single-valued, these local definitions give a single-valued holomorphic whole family on the cone (21).

For the original Laurent scalar extraction or compact filter \(\Psi(t,u)\), simultaneous radial transport gives
$$
\boxed{
\begin{aligned}
&\int_{|t|=|u|=e^{\delta_0}}
\Psi(t,u)\mathcal J_{p,q}(t,u)
\frac{dt}{2\pi it}\frac{du}{2\pi iu}\\
&\qquad=
\int_{|t|=|u|=e^{\delta_*}}
\Psi(t,u)\mathcal J_{p,q}(t,u)
\frac{dt}{2\pi it}\frac{du}{2\pi iu},
\end{aligned}
}
\tag{22}
$$
for \(0<\delta_0\le\delta_*<c_0\beta\), and likewise for \(\mathcal O_D\). This uses the closed simultaneous homotopy inside the cone, not a sequential wide rectangular motion.

The original roots do not move. Their compact chart, real trace section, and fixed original face restrictions can be paired with (22). At finite regulator this is a compact real current; an equivalent real-Fourier representation keeps exactly the same original marked labels. No auxiliary enters that trace. Apparent singular terms of a packet expansion must be recombined to the complete family before this continuation is used.

## Position in the complete restoration

At the combined forward wall the ORIGINAL attached current is
$$
\mathcal A_D
=\sum_{p=1}^D\frac{(-1)^{p+1}}{p!q!}
\left\langle
\rho^p P_q(A_1^-,\ldots,A_q^-),\Omega_D
\right\rangle,\qquad q=D-p.
\tag{23}
$$
This is forward-wall subset current (8),(11), with every residual phase retained. Restricting all residual variables to the completed negative sector gives (15). Therefore its exact complement is
$$
\boxed{
\mathcal V_D:=\mathcal A_D-\mathcal O_D
=\sum_{p=1}^D\frac{(-1)^{p+1}}{p!q!}
\left\langle
\rho^p\left\{
P_q(A_1^-,\ldots,A_q^-)-(\Gamma_-^{\rm n})^q
\right\},\Omega_D
\right\rangle.
}
\tag{24}
$$
The difference is read through the same completed angular subdivision, retaining every mixed-sector side and corner. Its \(q=0\) term vanishes. Every remaining component has at least one residual slot outside the all-negative component.

The bounded root-only base correction
\(\mathcal R_k=\langle[B^k-(b+\rho)^k]/k!,\Omega_k\rangle\)
is not by definition the whole complement (24). Its algebraic role is visible in the base residual
$$
\mathcal U_D=\frac1{D!}P_D(C_1-b-\rho,\ldots,C_D-b-\rho).
\tag{25}
$$
When the outer levels \(C_i\) are separated from the bounded base hull and the full source domain is retained, common Abel translation and the root-free identity \(P_D(C-B)=0\) give
$$
\boxed{
\mathcal U_D
=\sum_{k=2}^D(-1)^{k+1}
\mathcal R_k\,\frac{P_{D-k}(C_1,\ldots,C_{D-k})}{(D-k)!}.
}
\tag{26}
$$
All products act against the SAME full \(D\)-slot density. Expanding the two common inner symbols gives the coefficient
\((-1)^k((b+\rho)^k-B^k)/k!\), proving the sign. The first-order root-only base difference vanishes.

The outer-circle variables in (26) remain physical spectators with their full cross interactions. The available \(\mathcal R_k\) norm alone does not bound those spectator Abel operations. Previously captured nonroot seeds can add poles to either annulus and require their actual enlarged pool; they are not silently included in (3).

The completed family here is (12)–(22): all thirteen packet types, their collisions, and their full fixed-degree sign sum have one bounded four-level continuation and one local all-far representative. The complement (24), the spectator operation in (26), any remaining original-root-chart complement, and the nonzero scalar polar signal retain their separate roles in the complete index problem.
