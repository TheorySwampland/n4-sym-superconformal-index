# Positive contour for a pure-color band

Date: 2026-10-25. Positive real band periods are sufficient for the endpoint-protected fast pattern once its actual alternating interfaces are used in the local model. The resulting contour solves the complete coarse continuum equation, carries positive mass, and stays in a vanishing-height pole-free tube. A periodic cell with a frozen duty is not a uniformly accurate pointwise model near every short neighboring band. The construction below instead retains every actual real seam in a rational Cauchy model.

The input is the complete filling solution in [the complete-source note](finite-beta-fast-mixture-complete-source-filling-45.md), with its original regulator and all source modes. The real pattern and the estimates for imaginary interface motion are those of [the bare interface note](finite-beta-fast-mixture-imaginary-interface-45.md). No particle critical point or original-cycle contribution is asserted here.

## The constant-duty example

For a period of length one, let \(q=1\) on \((0,a)\) and \(q=0\) on \((a,1)\), where \(0<a<1\). On the first band the physical bare density is

\[
 \rho_a(z)=1-\frac{i}{\pi}
 \Log\frac{\sin\pi z}{\sin\pi(a-z)}.
 \tag{1}
\]

The logarithm is real on \((0,a)\). Its continuation into the lower half-plane has real part between zero and one: it is the Poisson extension of the periodic indicator of that band. On the second band use the real logarithmic germ with denominator \(\sin\pi(z-a)\); its continuation into the upper half-plane has real part between zero and one. These are the physical band germs, rather than one logarithm continued across a color interface without its jump.

Let \(F_a'=\rho_a\), with \(F_a(0)=0\). Reflection gives \(F_a(a)=a\). The equation

\[
 \operatorname{Im}F_a(x+i y(x))=0,
 \qquad 0<x<a,
 \tag{2}
\]

has a unique solution \(y(x)<0\). Along it,

\[
 \frac{d}{dx}\operatorname{Re}F_a(x+i y(x))
 =\frac{|\rho_a|^2}{\operatorname{Re}\rho_a}>0.
 \tag{3}
\]

The second band has the corresponding upper arc. Thus both arcs carry their positive prescribed masses. They join at logarithmic tips and form a simple periodic contour. The proof below gives the uniform bound \(|y|<a/2\) on the first arc and the analogous bound \(|y|<(1-a)/2\) on the second, including degenerating duties.

At the first tip, with positive mass \(t\downarrow0\),

\[
 z(t)=-\frac{i\pi t}{\log(1/t)}[1+o(1)].
 \tag{4}
\]

The adjacent band approaches the same tip from the opposite direction. Scaling the period to \(h\) scales the entire contour by \(h\). This already gives a positive pure binary cell; the remainder of the note allows unequal neighboring duties, complex interfaces, and the complete analytic source.

## A model with every actual seam

Put \(h=M^{-1}\). Use the protected real pattern \(q_h\) of the bare interface note, and extend it to the real line by

\[
 \widehat q_h(x)=0\quad(x\le0),
 \qquad \widehat q_h(x)=1\quad(x\ge1).
 \tag{5}
\]

This is a binary function on the entire line. Its distributional derivative consists exactly of the actual real seam charges \(c_k=\pm1\) at \(x_k\in(0,1)\). Their sum is one. There is no charge at either zero or one.

Fix any real band \(I=(A,B)\), of length \(\ell=B-A\), including the first and last protected bands. On that band choose the real logarithmic germs and define

\[
 g_I(z)=1-\frac{i}{\pi}\sum_k c_k\Log_I(z-x_k)-i\gamma_I,
 \qquad \gamma_I\in\mathbb R,
 \tag{6}
\]

where the constant is chosen so that

\[
 \int_A^B g_I(x)dx=\ell.
 \tag{7}
\]

The integral before subtracting \(i\gamma_I\) has real part \(\ell\), so this normalization is always possible. It changes no derivative or logarithmic coefficient.

If \(q_h=1\) on \(I\), continue (6) into the lower half-plane. Its real part there is exactly the Poisson extension of \(\widehat q_h\). If \(q_h=0\), continue into the upper half-plane; its real part is the Poisson extension of \(1-\widehat q_h\). In either case, write the chosen boundary indicator as \(Q_I\). Then

\[
 0<\operatorname{Re}g_I<1,
 \qquad Q_I=1\text{ on }I,
 \qquad 0\le Q_I\le1\text{ on }\mathbb R.
 \tag{8}
\]

Strict inequalities hold in the open half-plane. On the opposite half-plane, using continuation through \(I\), the real part is the Poisson extension of \(2-Q_I\), and is at least one. This opposite continuation is needed for an inverse neighborhood of the mass interval. Restricting the construction to the vertical physical strip over \(I\) would not supply a fixed-angle mass lens near its logarithmic endpoints.

## The band arc and its inverse strip

Let \(F_I'=g_I\), with \(F_I(A)=0\), and put \(s_I=2q_h|_I-1\). Thus the preferred half-plane has \(z=x-i s_I v\), \(v>0\). On the real band,

\[
 F_I(x)=x-A+iY_I(x),
 \qquad Y_I(A)=Y_I(B)=0.
 \tag{9}
\]

Integration by parts against the binary function gives

\[
 0\le -(s_IY_I)''(x)
 =\frac1\pi\int_{\mathbb R\setminus I}
 \frac{1-Q_I(u)}{(x-u)^2}du
 \le\frac1\pi\left(\frac1{x-A}+\frac1{B-x}\right).
 \tag{10}
\]

Consequently \(s_IY_I\) is a nonnegative concave hump bounded above by the isolated-interval hump

\[
 Y_{\rm iso}(x)=
 -\frac1\pi\left[
 (x-A)\log\frac{x-A}{\ell}
 +(B-x)\log\frac{B-x}{\ell}\right].
 \tag{11}
\]

Moreover, \(\operatorname{Re}g_I\) in the preferred half-plane dominates the Poisson extension \(u_{\rm iso}\) of \(\mathbf1_I\). Therefore

\[
 s_I\operatorname{Im}F_I(x-i s_Iv)
 \le Y_{\rm iso}(x)-\int_0^v u_{\rm iso}(x-i r)dr.
 \tag{12}
\]

At \(v=\ell/2\), the right-hand side is strictly negative for all \(x\in[A,B]\). Its maximum occurs at the midpoint, where it equals

\[
 \ell\left(\frac{\log2}{2\pi}-\frac14\right)<0.
 \tag{13}
\]

The vertical derivative in (12) is strictly negative. Hence each \(x\in(A,B)\) has a unique root \(0\le v_I(x)<\ell/2\), and

\[
 \Gamma_I^0:\quad z=x-i s_Iv_I(x)
 \tag{14}
\]

is a positive-mass arc from \(A\) to \(B\). It is strictly in the preferred half-plane unless the hump vanishes. Throughout the rectangle swept out by this arc,

\[
 \operatorname{Re}g_I\ge c_0,
 \qquad c_0=\frac{\arctan2}{\pi}>0,
 \tag{15}
\]

because the isolated-interval Poisson mass at an endpoint and depth \(\ell/2\) gives this lower bound. Formula (3), with \(g_I\), proves monotonicity of the mass along the arc.

The primitive has a single-valued univalent inverse

\[
 \zeta_I:\{0<\operatorname{Re}w<\ell\}\longrightarrow\mathbb C,
 \qquad F_I(\zeta_I(w))=w.
 \tag{16}
\]

Here the source domain uses the preferred half-plane and the continuation through the selected band into the opposite half-plane; cuts outside that band remain in place. A direct boundary argument proves (16). In the preferred half-plane, \(\operatorname{Re}g_I>0\), so the primitive is univalent. Its boundary real coordinate is nondecreasing, and the selected band is precisely the portion with real mass coordinate between zero and \(\ell\). All other boundary portions have real coordinate outside that open interval; zero-color intervals can give vertical slit segments only at its boundary or farther away. Thus its image contains the part of the mass strip on the preferred side of the graph \(x+iY_I(A+x)\). In the opposite half-plane the boundary real derivative is \(2-Q_I\ge1\); its image contains the other side of that same graph. The two inverses agree through the selected band and glue. One may verify the image assertions by the argument principle on half-disks: the primitive is proper at infinity, with leading term proportional to \(z\Log z\), and the monotone boundary real coordinate gives exactly one crossing of a vertical line through this mass strip.

Fix a sufficiently small absolute \(\eta>0\), and set

\[
 \mathcal L_{I,\eta}=\left\{
 0<\operatorname{Re}w<\ell,
 \quad |\operatorname{Im}w|<\eta\min(\operatorname{Re}w,\ell-\operatorname{Re}w)
 \right\}.
 \tag{17}
\]

Koebe distortion on the disks of radius \(\min(t,\ell-t)\) in the strip, centered at real \(t\), gives uniform constants such that

\[
 |g_I(\zeta_I(w))|\ge c,
 \qquad
 |\zeta_I(w)-\zeta_I(t)|
 \le C\eta\frac{\min(t,\ell-t)}{|g_I(\zeta_I(t))|},
 \quad t=\operatorname{Re}w.
 \tag{18}
\]

The quarter theorem also gives

\[
 \frac{\min(t,\ell-t)}{|g_I(\zeta_I(t))|}
 \le4\min(|\zeta_I(t)-A|,|\zeta_I(t)-B|).
 \tag{19}
\]

Indeed, \(A\) and \(B\) are omitted boundary points of the inverse-strip image. These estimates are uniform in every band width and in all neighboring widths. The lens can cross the vertical lines through \(A\) or \(B\); it stays on the correct side of the logarithmic cuts. Equations (18)–(19), rather than vertical-strip positivity, provide the required endpoint control.

## Comparison with the periodic density

On real interfaces the periodic bare density is

\[
 \rho_x(z)=1-\frac i\pi\sum_kc_k\Log_I(2\sin\pi(z-x_k)).
 \tag{20}
\]

The difference between (20) and the unnormalized rational expression in (6) is analytic near all the bands: their actual seam logarithms cancel. On the inverse lenses,

\[
 |\partial_z(\rho_x-g_I)|\le C\log(2M).
 \tag{21}
\]

Only periodic images near the wrapped point need an \(M\)-dependent bound. Near the left endpoint pair each \(+a_p\) with \(-b_p\), whose separation is \(h\theta_p\le Ch a_p\). Near the right endpoint use the opposite pairing \(-b_p\) with \(+a_{p+1}\), whose separation is \(h(1-\theta_p)\le Ch(1-a_p)\). Change the pairing in the middle, leaving a bounded number of unpaired charges a fixed distance away. A wrapped pair at distance \(r\ge ch\) contributes at most \(Ch/r\) to the derivative sum after its two cotangent terms are subtracted. Summing \(r\asymp kh\) gives \(C\sum_{k\le M}k^{-1}\). All other terms are bounded by integration by parts against the bounded binary function. This proves (21), also in the complex lens neighborhoods because their horizontal extension past zero or one is at most a fixed small fraction of \(h\).

The bare band-average estimate and the normalization (7) now give the pointwise estimate

\[
 \boxed{
 |\rho_x(z)-g_I(z)|\le Ch\log(2M)
 \quad\text{on }\zeta_I(\mathcal L_{I,\eta}).
 }
 \tag{22}
\]

To see why the possibly large imaginary constant causes no problem, the average of \(\rho_x-g_I\) on \(I\) is exactly the bare imaginary band defect divided by \(\ell\), of size \(Ch\log M\). Its variation from that average is bounded by \(C\ell\log M\) using (21). This argument retains both nearby companion poles even when their distances are very unequal.

The first and last bands require no fictitious seam at zero. The rational model (5) is constant through zero on the left and through one on the right, so both are regular points of its selected band germ. The alternating pairing in (21) accounts for their nearby periodic images. This explicitly covers the protected outer bands; a periodic tiny-duty template with a pulse inserted at zero would not do so.

## Complex interface and complete-source perturbation

Let \(z_k=x_k+i y_k\) be the complete filling solution. Its estimates are

\[
 \kappa=\|y\|_{\rm Lip}\le Ch\log(2M),
 \qquad
 m_I\in\mathbb R_{>0},
 \qquad
 m_I=\ell[1+O(h\log^2(2M))].
 \tag{23}
\]

For \(I=(A,B)\), align its two endpoints by the affine map

\[
 T_I(z)=z_A+\lambda_I(z-A),
 \qquad \lambda_I=\frac{z_B-z_A}{B-A}=1+O(i\kappa).
 \tag{24}
\]

Use the actual band continuation of the complete density and pull it back as

\[
 p_I(z)=\lambda_I\rho(T_I(z)).
 \tag{25}
\]

The exact source decomposition from the complete-source note is

\[
 \rho=\rho_0+aHd+\sigma,
 \qquad
 \|a\|_{\rm an}+\|\sigma\|_{\rm an}\le C(h+\kappa).
 \tag{26}
\]

On the model inverse lens,

\[
 \boxed{
 |p_I(z)-g_I(z)|\le\varepsilon_M|g_I(z)|,
 \qquad
 \varepsilon_M\le C h\log^2(2M)\longrightarrow0.
 }
 \tag{27}
\]

Here is the logarithmic comparison behind this bound. After (24), the selected endpoint factors change exactly by the multiplier \(\lambda_I\). Every other interface displacement relative to that affine map is at most \(C\kappa\) times its distance to either selected endpoint. The lens estimate (19) keeps its argument a comparable distance from all other real interfaces. Individual nearby logarithm ratios are therefore \(O(\kappa)\). For a remote neighboring opposite-charge pair of width \(b\) at distance \(r\), subtract its two ratios before estimating: the result is \(O(\kappa b/r)\). The sum is \(O(\kappa\log M)\). An endpoint logarithm multiplied by \(\lambda_I-1\) contributes \(O(\kappa|g_I|)\). This proves the bare bound

\[
 |\lambda_I\rho_0(T_I(z))-\rho_x(z)|
 \le C\kappa\log(2M)+C\kappa(1+|\rho_x(z)|).
 \tag{28}
\]

The same pairing works near the wrapped endpoint as in (21). Branches are fixed by continuation from the reference graph. The analytic terms in (26) add at most \(C(h+\kappa)(1+|\rho_x|+\kappa\log M)\). Combine this with (22) and the lower bound in (18) to obtain (27). Thus (27) is a relative density estimate on a genuine complex inverse neighborhood. A small band average by itself would not establish it.

## Stability of the positive mass interval

Let \(P_I'=p_I\), with \(P_I(A)=0\). Exact filling reality gives \(P_I(B)=m_I\). On the convex mass lens define

\[
 \Phi_I(w)=P_I(\zeta_I(w)).
 \tag{29}
\]

Equation (27) implies

\[
 |\Phi_I'(w)-1|\le\varepsilon_M,
 \qquad \Phi_I(0)=0,
 \qquad \Phi_I(\ell)=m_I\in\mathbb R_{>0}.
 \tag{30}
\]

For \(\varepsilon_M\ll\eta\), the map is univalent on the lens. Its upper boundary has positive imaginary part, and its lower boundary has negative imaginary part: integrate the derivative error from the nearer endpoint, where the endpoint value is real. Hence its image contains the complete interval \((0,m_I)\). Its inverse on that interval gives

\[
 z_I(t)=T_I\zeta_I(\Phi_I^{-1}(t)),
 \qquad 0<t<m_I,
 \qquad \rho(z_I(t))z_I'(t)=1.
 \tag{31}
\]

This is the required positive band arc. With \(s=\ell t/m_I\), distortion and the two real endpoint values give

\[
 |z_I(t)-T_I\zeta_I(s)|
 \le C\varepsilon_M
 \min(|\zeta_I(s)-A|,|\zeta_I(s)-B|).
 \tag{32}
\]

There is no lower cutoff on the endpoint distance in this estimate. In particular it includes the exponentially small region where a complex logarithmic coefficient rotates the tip away from a vertically monotone graph.

## Separation and periodic gluing

Adjacent model arcs lie in opposite endpoint quadrants: one approaches a shared seam from above and the other departs below, or conversely. Their separation is bounded below by a fixed constant times the sum of their distances to that seam. The affine slopes are \(O(\kappa)\), and (32) is a relative \(O(\varepsilon_M)\) change, so adjacent physical arcs remain disjoint away from their common endpoint.

For nonadjacent bands the smallest intervening real gap is \(ch^2\). A useful uniform bound on each model arc is

\[
 |\operatorname{Im}g_I(z)|
 \le C\left[\log(2M)+\log_+\frac{\ell}{r}\right],
 \qquad r=\min(|z-A|,|z-B|).
 \tag{33}
\]

It follows by integrating the bounded binary function against the rational Cauchy kernel; only the nearest endpoint logarithm remains. Together with (15) and the graph equation this bounds the height near a facing endpoint by

\[
 |\operatorname{Im}z|
 \le C u\left[\log(2M)+\log_+\frac{h}{u}\right],
 \tag{34}
\]

where \(u\) is its horizontal distance to that endpoint. If two nonadjacent arcs have an intervening gap \(g\ge ch^2\), their horizontal separation is \(g+u_1+u_2\). Applying (34) and \(u\log(h/u)\le C(g+u)\log(2M)\) shows that their endpoint distances are at most

\[
 C\log(2M)\,|z-w|.
 \tag{35}
\]

Thus the affine interface changes and (32) alter their separation by at most a relative \(C(\kappa+\varepsilon_M)\log(2M)=O(h\log^3M)\). It tends to zero, so no nonadjacent intersection is introduced. The same argument applies to neighboring integer translates. More distant translates are excluded directly by the \(O(h)\) horizontal extension of each band.

At a true interface, the two physical band germs have the same nonzero logarithmic coefficient. Their primitives have the form

\[
 \Phi(z)-\Phi(z_j)
 =C_j(z-z_j)\Log(z-z_j)+O(z-z_j),
 \qquad C_j=-\frac{i c_j}{\pi}+o(1).
 \tag{36}
\]

Positive and negative mass increments approach the same rotated tangent from opposite sides. This agrees with the adjacent-arc separation above and gives the oriented logarithmic join. At zero and one there is no logarithmic coefficient. Periodicity identifies their regular densities, and uniqueness of the regular mass ODE in (31) joins the first and last arcs smoothly through the pinned point. No extra small pulse or wrapped logarithmic seam is inserted there.

The resulting periodic contour is simple and has no nontrivial integer chord. Its height obeys

\[
 \boxed{
 \sup_{z\in\Gamma_M}|\operatorname{Im}z|
 \le\|y\|_\infty+Ch
 \le Ch\log(2M)\longrightarrow0.
 }
 \tag{37}
\]

For all sufficiently large \(M\), every pair difference therefore stays in the fixed complete-source pole strip. This uses the full source pole strip, together with the already proved exclusion of nontrivial integer chords.

## Continuum conclusion and remaining obligation

For every sufficiently large fixed \(M\), the endpoint-protected pure pattern has a simple positive-mass periodic contour satisfying the complete coarse continuum stationarity equation, with every band filling real and positive. Its interface motion has Lipschitz norm \(O(h\log M)\), its total height is \(O(h\log M)\), and its band masses differ relatively from the original widths by \(O(h\log^2M)\). The deformation from each reference band to (31) fixes its endpoints, uses the same logarithmic branch, and crosses no source pole. Native Cauchy deformation therefore transfers the complete equation, normalization, and reflection constraint to this contour. No source frequency or regulator contribution has been discarded.

This is a continuum existence result. A finite-rank contribution still requires the actual \(N\)-particle force analysis at the alternating logarithmic junctions, its seam correction and global inverse, and, if that route is pursued, a coherent critical-action and local-period estimate. Original-cycle incidence and control of cancellation against the complementary cycle remain separate obligations. The positive continuum contour alone does not remove any of them.
