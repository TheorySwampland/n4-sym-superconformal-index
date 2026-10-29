# Fixed scalar-phase minimax obstruction

Date: 2026-10-28. Fifteenth analytic batch, starting from `e8f2f40`. Status: one explicit **fixed scalar phase** and one radius-independent gauge density obstruct the complete-inner-torus modulus comparison at both small targets. The true order \(\inf_t\sup_{\rm transverse\ phase}\) has a lower bound exceeding gravity by more than \(1/50\). The final symmetry extension proves the same obstruction for **all three transverse toric radii**, including anisotropic choices depending on the gauge profile and scalar phase. The witness extends to strict inward scalar radii and to an open scalar phase interval. No minimum and maximum are interchanged. The obstruction concerns modulus comparison currents; no original signed-index or coefficient lower bound follows. The new derivation awaits independent review.

The unit entry and fifteenth coordination were reread. The earlier moving-phase barrier in [strong-phase-pressure.md](strong-phase-pressure.md), equations (20)–(25), was not rerun. The new [symbolic certificate](scalar-phase-minimax-certificate.py) and its [exact output](scalar-phase-minimax-certificate.json) verify one fixed rational construction and the displayed arithmetic identities. There is no parameter scan, independent review, report edit, commit, or child delegation. The Markdown style skill is applied.

The broader obstruction class was already established in the eighth-batch [complete transverse coefficient period](complete-transverse-period.md), equations (7)–(8) and (34): its whole conditional three-fugacity period has an above-gravity gauge-total-variation lower rate, invariant under every homologous transverse contour change, including \(U\)-dependent contours, and persisting on an open scalar-phase arc for arbitrary inward scalar approaches. This note adds a different explicit certificate—a single rational scalar phase for both targets, a global radius supporting line, and the convex balanced-radius reduction below. It does not newly rule out the contour class or replace the earlier signed-period theorem. Signed Haar integration and the fourth scalar coefficient remain outside both obstructions.

## Comparison class and fixed witness

Keep the original targets

\[
B\in\left\{\frac{544}{3375},\frac{1035}{21296}\right\},
\qquad H_B=2B,
\]
\[
S_{544/3375}=\frac{8\pi\sqrt2}{75},\qquad
S_{1035/21296}=\frac{\pi\sqrt{2115}}{968}.
\tag{1}
\]

For a fixed scalar boundary phase \(x=e^{i\theta}\), define the actual balanced transverse maximum

\[
M(t;\theta)=\max_{|u|=|v|=|p|=t}
\operatorname{Re}\left[
(x-1)\frac{(1-u)(1-v)}{(1-p)(1-q)}\right],
\qquad q=xuv/p,
\quad0<t<1.
\tag{2}
\]

Thus \(|q|=t\), every physical balance relation is enforced, and the maximum is over the whole three-phase transverse torus. A radius may be selected **after fixing \(\theta\)** but before applying this full transverse modulus comparison.

Use one fixed probability density for every radius and phase calculation below:

\[
\boxed{d\rho_0(\varphi)=(1+\cos\varphi)\frac{d\varphi}{2\pi}.}
\tag{3}
\]

It has \(z_1=1/2\) and \(z_m=0\) for every \(m\ge2\). Its complete source-plus-Haar energy is therefore exactly

\[
\mathcal E_X(\rho_0)
=\sum_{m\ge1}\frac{\operatorname{Re}(f_m(X)-1)}m|z_m|^2
=\frac14\operatorname{Re}(f_1(X)-1).
\tag{4}
\]

Every source mode remains in (4); its higher moments vanish in this particular measure. The Haar contribution is \(-1/4\). The original SU subtraction is retained in the finite-rank integral and has no quadratic contribution at a fixed strict physical radius.

Set

\[
k=\frac18,\qquad
a=\frac{63}{65},\quad b=\frac{16}{65},\quad
\zeta=a+ib=e^{i\eta},\quad\eta=2\arctan(1/8),
\]
\[
\boxed{
\theta_*=4\eta=8\arctan(1/8),\qquad
x_*=\zeta^4=\frac{9722113+14970816i}{17850625}.}
\tag{5}
\]

The scalar phase (5) is fixed once and for all. It is the same for both targets and for every \(0<t<1\).

## Explicit balanced transverse family

For each radius, define

\[
D_t=a+bt+i(b-at),\qquad
u_t=v_t=it\frac{\overline{D_t}}{D_t},\qquad
p_t=q_t=-\zeta^2u_t.
\tag{6}
\]

The real part of \(D_t\) is positive. Directly,

\[
|u_t|=|v_t|=|p_t|=|q_t|=t,
\qquad p_tq_t=x_*u_tv_t.
\tag{7}
\]

Consequently (6) is an admissible member of the **inner** maximum in (2) at the same fixed outer phase (5). The equality \(p_t=q_t\) is only a selected point of that three-phase torus; it is not a replacement for the original independent spin-difference coefficient extraction.

Here is an exact way to evaluate its activity. Put

\[
U_t=\frac{1+t^2}{1-t^2},\qquad V_t=\frac{2t}{1-t^2},
\qquad
W_t=\zeta\frac{1-u_t}{1-p_t}.
\]

Equation (6) gives

\[
W_t=aU_t+i(b-aV_t).
\tag{8}
\]

Equivalently, the Möbius image of \(|u|=t\) with \(p=-\zeta^2u\) is a circle centered at \(aU_t+ib\), with radius \(aV_t\); (8) is its lower point. Since

\[
f_1-1=(x_*-1)\left(\frac{1-u_t}{1-p_t}\right)^2
=4iab\,W_t^2,
\]

the complete density energy is

\[
\boxed{
g(t):=\mathcal E_{X(t)}(\rho_0)
=2a^2bU_t(aV_t-b)
=\frac{254016(t+8)(8t-1)(1+t^2)}
{17850625(1-t^2)^2}.}
\tag{9}
\]

In particular \(M(t;\theta_*)/4\ge g(t)\) at every radius. The transverse phase is allowed to depend on \(t\) inside this maximum; the scalar phase and gauge density do not.

## One global supporting line

Let

\[
\lambda=\frac{4096}{4225},\qquad
\lambda k=\frac{512}{4225}.
\]

There is an exact identity on the **whole** interval \(0<t<1\):

\[
\boxed{
g(t)-\lambda(t-k)
=\frac{64(8t-1)^2
\{2048+12415t-32t^2-4225t^3\}}
{17850625(1-t^2)^2}\ge0.}
\tag{10}
\]

The sign is immediate because

\[
2048+12415t-32t^2-4225t^3
\ge2048+8158t>0\qquad(0\le t\le1).
\]

This is a global rational certificate, not a local radial Hessian or a sampled convexity claim.

For every radius, (9)–(10) now give

\[
-H_B\log t+\frac14M(t;\theta_*)
\ge-H_B\log t+\lambda(t-k).
\]

Minimizing the last elementary function over all \(t>0\) yields

\[
\boxed{
\inf_{0<t<1}\left\{-H_B\log t+\frac14M(t;\theta_*)\right\}
\ge\mathcal L_B
:=H_B\left(1+\log\frac{\lambda}{H_B}\right)
-\frac{512}{4225}.}
\tag{11}
\]

Its minimizing comparison radius \(H_B/\lambda\) lies in \((0,1)\) at both targets. More generally, extending the comparison minimum to \(t>0\) would still be a valid lower bound. The proof first fixes \(\rho_0\) and \(\theta_*\), then supplies a legal transverse point for **each** radius, and only then takes the radius infimum. No \(\inf\) and \(\sup\) have been exchanged.

## Strict gap above both gravitational values

Only elementary rational estimates are needed to compare (11) with gravity. At the main target,

\[
\frac{\lambda}{H_B}=\frac{8640}{2873}>3>e,
\qquad
\mathcal L_{544/3375}>
\frac{298624}{570375}.
\tag{12}
\]

At the smaller target,

\[
\frac{\lambda}{H_B}=\frac{43614208}{4372875}>9>e^2,
\qquad
\mathcal L_{1035/21296}>
\frac{7666849}{44987800}.
\tag{13}
\]

The standard elementary bounds \(\pi<22/7\), \(\sqrt2<10/7\), and \(\sqrt{2115}<46\) give

\[
S_{544/3375}<\frac{352}{735},\qquad
S_{1035/21296}<\frac{253}{1694}.
\]

The exact rational gaps are respectively

\[
\frac{298624}{570375}-\frac{352}{735}
=\frac{1247776}{27948375}>\frac1{50},
\]
\[
\frac{7666849}{44987800}-\frac{253}{1694}
=\frac{6635243}{314914600}>\frac1{50}.
\tag{14}
\]

Thus the fixed-phase minimax statement is

\[
\boxed{
\inf_{0<t<1}\left\{-2B\log t+\frac14M(t;\theta_*)\right\}
>S_B+\frac1{50}
\quad\text{at both original small targets}.}
\tag{15}
\]

A full Gaussian Cauchy comparison adds a nonnegative square-completion cost to the displayed expression. That additional cost cannot remove this obstruction.

## Strict inward scalar approach

The boundary in (2) is not used as an original scalar integration contour. For a strict scalar radius, set

\[
x_r=r x_*,\qquad
u=u_t,\quad v=u_t,\quad p=p_t,\quad q=r p_t,
\qquad 0<r<1.
\tag{16}
\]

Then \(q=x_ruv/p\) exactly, and \(|u|=|v|=|p|=t\), \(|q|=rt\), as required for the complete original inner period. Define its exact density energy

\[
g_r(t)=\frac14\operatorname{Re}
\frac{(r x_*-1)(1-u_t)^2}{(1-p_t)(1-rp_t)}.
\tag{17}
\]

For every fixed compact radius interval in \((0,1)\), \(g_r\to g\) uniformly as \(r\uparrow1\). The endpoints cannot hide a smaller variational infimum. At \(t\downarrow0\), \(g_r(t)\) remains bounded uniformly for \(r\) near one, while \(-H_B\log t\to+\infty\).

At the other endpoint, the exact family has

\[
p_1=1,\qquad p'_1=1+i,\qquad
(x_*-1)(1-u_1)^2=16i a^3b.
\tag{18}
\]

Put \(\epsilon=1-t\), \(\delta=1-r\). Taylor expansion in these two real variables gives the uniform asymptotic

\[
\boxed{
g_r(t)=
\frac{4a^3b(\delta+2\epsilon)}
{\epsilon\{\delta^2+(\delta+2\epsilon)^2\}}
\{1+O(\delta+\epsilon)\}.}
\tag{19}
\]

For completeness, \(1-p_t=(1+i)\epsilon+O(\epsilon^2)\), and the leading product of denominators is
\(\epsilon\{\delta+i(\delta+2\epsilon)\}\). Its argument stays in a fixed first-quadrant sector, so taking the real part of the leading imaginary numerator preserves a uniform relative estimate. The leading expression in (19) is bounded below by \(a^3b/[\epsilon(\delta+\epsilon)]\) and tends to \(+\infty\) whenever \(r,t\uparrow1\).

Consequently minimizing radii remain in a fixed compact subinterval as \(r\uparrow1\). Compact convergence gives

\[
\boxed{
\liminf_{r\uparrow1}\inf_{0<t<1}
\{-H_B\log t+g_r(t)\}
\ge\inf_{0<t<1}\{-H_B\log t+g(t)\}
\ge\mathcal L_B.}
\tag{20}
\]

The actual strict transverse maximum is at least \(4g_r(t)\), so it satisfies the same lower obstruction. This step is a uniform inward statement for the density-energy minimax. It does not infer a signed finite-rank amplitude from a boundary saddle.

The obstruction is also not confined to a measure-zero scalar phase. In (6)–(9), replace \(a,b\) by \(\cos(\theta/4),\sin(\theta/4)\) near \(\theta_*\). The same formulas remain balanced and continuous; endpoint coercivity in the argument for (20) is uniform on a sufficiently small closed phase interval. The minimized density-energy cost is therefore continuous there. The strict gap (15) supplies a nonzero fixed scalar interval on which the minimax cost still exceeds \(S_B+1/100\), simultaneously at both targets.

## Complete modulus-current interpretation

At a fixed strict transverse radius, (4) is the full logarithmic energy of the positive modulus integral

\[
\int_{SU(N)}|F_N(X,U)|\,dU,
\qquad
F_N=\exp\left[\sum_{m\ge1}\frac{f_m(X)}m
\{p_mp_{-m}-1\}\right].
\tag{21}
\]

It is also a lower witness for a comparison that takes the modulus over the entire inner transverse phase torus before extracting its coefficient. The Cauchy weight at \((B,B,0)N^2\) contributes exactly \(-2B\log t\); scalar-phase dependence of a common inner radius does not change (15).

If a strictly positive gauge density is desired, use
\((1+(1-\varepsilon)\cos\varphi)d\varphi/(2\pi)\) with fixed small \(\varepsilon>0\). Its only nonzero moment is \(z_1=(1-\varepsilon)/2\), so the complete energy is \((1-\varepsilon)^2g_r(t)\). The global supporting-line proof and its strict gaps persist for sufficiently small fixed \(\varepsilon\).

The usual quantile-box lower estimate then gives a finite-rank total-variation realization through all ranks at every fixed strict transverse radius. Common-gauge invariance permits normalized U quantile coordinates for the original SU integral while retaining its exact subtraction. For the legal slow scalar approach \(r_N=e^{-1/\log(N+e)}\), one may split the full Fourier source at \(L_N=\lceil\log^2(N+e)\rceil\): quantile moment errors in the finite part are \(o(1)\) in normalized energy, and the complete scalar tail is bounded by \(O(e^{-\delta_NL_N}/(\delta_NL_N))=o(1)\). The regular transverse tail decays geometrically. Box volume, Weyl normalization, and the exact SU subtraction have subquadratic logarithms. No higher source mode is removed from (21).

The selected transverse phase in (6) can be surrounded by a fixed small phase neighborhood. Its density energy differs from (9) by an arbitrarily small amount, uniformly along this scalar approach; the phase-neighborhood volume has zero quadratic rate. Thus, for every fixed \(t\), the **whole** inner-phase modulus current obeys

\[
\liminf_N\frac1{N^2}\log\left[
t^{-H_BN^2}\int_{\mathbb T^3}\int_{SU(N)}
|F_N(r_Nx_*,t e^{i\phi_u},t e^{i\phi_v},t e^{i\phi_p};U)|
\,dU\,\frac{d^3\phi}{(2\pi)^3}\right]
\ge-H_B\log t+g(t).
\tag{22}
\]

Physical balance determines \(q\) throughout this integral. The density and phase neighborhoods are used only for a lower bound on a positive complete current; all their complements remain in that current. Formula (22) supplies the full-modulus interpretation of the fixed-phase variational obstruction, without interchanging its radius infimum with a rank limit.

Most directly, any modulus variational rule that assigns a common radius using the gauge moment profile and the scalar phase must assign some \(t\) at the single pair \((\rho_0,\theta_*)\). Inequality (15) holds for **every** such assignment. This includes the idealized rule that minimizes the radius separately at each gauge profile and scalar phase before maximizing the complete inner transverse modulus. Finite scalar-phase partitions with fixed legal radii cannot evade it, and the open scalar interval above prevents evasion by assigning the one displayed phase to a partition edge.

These conclusions retain the order of operations specified in (2), (11), and (20). They do not give a lower bound on \(|I_N|\), on a signed inner coefficient period, or on the original coefficient entropy. A completed signed inner-period mechanism may cancel this modulus current. An anisotropic radius or another contour that changes this comparison class would require its own complete identity and estimate.

The scalar-phase-dependent common-radius modulus class is therefore obstructed above gravity at both small targets. Further constant refinement within this class cannot close the original equality problem; the coherent signed current remains the relevant unresolved object.

## Every anisotropic transverse torus

The common-radius restriction can be removed for these equal-flavor, zero-spin-difference targets. The bounded three-lines principle used here is the existing method in [angular-radius-convexity.md](angular-radius-convexity.md); the new content is its application at a **fixed scalar phase and fixed gauge density**, the exact four-element symmetry average, and the uniform balanced-corner completion below.

Fix \(x=r x_*\), \(0<r\le1\). For logarithmic transverse radii \(\ell=(\ell_u,\ell_v,\ell_p)\), the physical domain is the convex set

\[
\Omega_r=\{\ell_u,\ell_v,\ell_p<0:
\log r+\ell_u+\ell_v-\ell_p<0\}.
\tag{23}
\]

The last inequality is precisely \(|q|<1\), with \(q=xuv/p\). Define the complete transverse maximum for the same density (3),

\[
\mathscr P_r(\ell)=
\max_{\phi\in\mathbb T^3}\frac14\operatorname{Re}(f_1(x,u,v,p)-1)
=\log\max_{\phi\in\mathbb T^3}
\left|\exp\left(\frac{f_1(x,u,v,p)-1}{4}\right)\right|,
\]
\[
|u|=e^{\ell_u},\quad |v|=e^{\ell_v},\quad |p|=e^{\ell_p},
\qquad
\mathscr J_{B,r}(\ell)=-B(\ell_u+\ell_v)+\mathscr P_r(\ell).
\tag{24}
\]

The function \(\mathscr P_r\) is convex on \(\Omega_r\). Indeed, the exponential in (24) is holomorphic on the corresponding Reinhardt domain. For a logarithmic segment \(\ell_0+w(\ell_1-\ell_0)\), replace the real parameter by \(0\le\operatorname{Re}w\le1\). Imaginary translations rotate only the three inner phases. The analytic function is bounded on the closed strip because the segment stays in a compact subset of (23), and its two strip boundaries are bounded by the two full torus maxima. The bounded three-lines maximum principle gives the convexity inequality. The scalar phase is unchanged throughout this argument.

There are two commuting affine involutions,

\[
S(\ell_u,\ell_v,\ell_p)=(\ell_v,\ell_u,\ell_p),
\]
\[
P(\ell_u,\ell_v,\ell_p)
=(\ell_u,\ell_v,\log r+\ell_u+\ell_v-\ell_p).
\tag{25}
\]

They implement \(u\leftrightarrow v\) and \(p\leftrightarrow q\). Their phase maps are bijections of the entire inner torus, and the physical source is invariant. The charge cost in (24) is invariant as well: the two flavor charges are equal, and the independent \(p\)-charge is zero. Consequently \(\mathscr J_{B,r}\) is convex and invariant under the four-element group generated by \(S,P\).

Its exact average radius is

\[
\overline\ell=\frac14(\ell+S\ell+P\ell+SP\ell)
=\left(m,m,m+\frac12\log r\right),
\qquad m=\frac{\ell_u+\ell_v}{2}.
\]

Convexity gives \(\mathscr J_{B,r}(\overline\ell)\le\mathscr J_{B,r}(\ell)\). Thus every anisotropic transverse torus has a balanced one of no greater comparison cost, and the reverse inclusion supplies the exact infimum identity

\[
\boxed{
\inf_{\ell\in\Omega_r}\mathscr J_{B,r}(\ell)
=\inf_{0<t<1}
\left\{-H_B\log t+\frac14 M_{\rm bal}(r,t;\theta_*)\right\}.}
\tag{26}
\]

Here \(M_{\rm bal}\) is the full balanced transverse maximum at

\[
|u|=|v|=t,\qquad |p|=|q|=\sqrt r\,t,
\qquad x=r x_*.
\]

At \(r=1\), this is exactly (2), so (15) already proves the all-anisotropic boundary minimax obstruction. Equation (26) is a proved symmetry reduction of the radius infimum; no optimizer of the transverse phase maximum is assumed and no extrema are interchanged.

## Uniform strict balanced corner

The strict balanced family differs from (16). Put \(\delta=1-r\) and use the boundary family (6) to define

\[
\widetilde u_{r,t}=\widetilde v_{r,t}=e^{-i\delta/2}u_t,
\qquad
\widetilde p_{r,t}=\widetilde q_{r,t}
=\sqrt r\,e^{-i\delta/2}p_t.
\tag{27}
\]

The balance relation is exact:
\(\widetilde p_{r,t}\widetilde q_{r,t}
=r x_*\widetilde u_{r,t}\widetilde v_{r,t}\).
All four inner moduli are the ones required in (26). Its complete density energy is

\[
\widetilde g_r(t)=\frac14\operatorname{Re}
\frac{(r x_*-1)(1-\widetilde u_{r,t})^2}
{(1-\widetilde p_{r,t})^2}.
\tag{28}
\]

It tends to \(g(t)\) uniformly on each compact radius interval. For the potentially noncompact corner, set \(\epsilon=1-t\). Equation (18) and the extra balanced phase in (27) give

\[
1-\widetilde p_{r,t}
=(1+i)(\epsilon+\delta/2)+O((\epsilon+\delta)^2),
\]
\[
(r x_*-1)(1-\widetilde u_{r,t})^2
=16i a^3b+O(\epsilon+\delta).
\]

The resulting energy has the uniform positive asymptotic

\[
\boxed{
\widetilde g_r(t)=
\frac{2a^3b}{(\epsilon+\delta/2)^2}
\{1+O(\epsilon+\delta)\}.}
\tag{29}
\]

In particular it tends to \(+\infty\) along every approach \((r,t)\to(1,1)\). At \(t\downarrow0\), the energy is bounded uniformly near \(r=1\), and the Cauchy cost diverges. Minimizing radii therefore stay in a fixed compact interval as \(r\uparrow1\). Applying compact convergence to (28), and then the fixed global inequality (11), proves

\[
\boxed{
\begin{aligned}
\liminf_{r\uparrow1}\inf_{\ell\in\Omega_r}\mathscr J_{B,r}(\ell)
&\ge\liminf_{r\uparrow1}\inf_{0<t<1}
\{-H_B\log t+\widetilde g_r(t)\}\\
&\ge\mathcal L_B>S_B+\frac1{50}.
\end{aligned}}
\tag{30}
\]

The omitted scalar Cauchy cost is \(-\alpha_1\log r=-\log r\ge0\) at these targets and tends to zero. Including it, or a nonnegative Gaussian square-completion cost, cannot lower the obstruction.

At the fixed pair \((\rho_0,\theta_*)\), every possible choice of the three transverse toric radii is covered by (26)–(30). Hence allowing those radii to depend on both the gauge profile and the scalar phase does not evade this full-inner-modulus comparison barrier. The inward statement is uniform at the density-energy minimax level; the fixed-radius complete-modulus realization remains (22).

The scalar radius has remained fixed during each inner symmetry reduction and is then taken inward to the unit circle as stated. No obstruction for an arbitrary joint optimization of all four external radii, a non-toric contour, or a coherently signed inner period is inferred. The new extension closes all **three transverse toric-radius** choices in the specified comparison class and preserves the signed-period priority.
