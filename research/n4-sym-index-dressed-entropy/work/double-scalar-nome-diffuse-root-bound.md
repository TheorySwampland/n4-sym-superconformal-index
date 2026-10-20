# Diffuse root bound for the first nome layer

Continuation: [the companion sparse-root closure](double-scalar-nome-sparse-root-closure.md) proves the remaining interface specified below, completing the first-layer original-root domain under the same global radial gaps. Nome-depth uniformity remains open.

Date: 2026-10-20. The complete first-\(p\), deficit-two polar coefficient is exponentially suppressed on the macroscopic diffuse part of the original-root torus. The estimate includes its two-horizontal-row contact current, the physical first jet, the horizontal–vertical term, and the three-box horizontal row. After division by the same rank-\(N\) modular reference, the bound is \(\exp(-cN^2/\beta^2)\) at sufficiently small fixed temperature.

This extends [the compact first-layer bound](double-scalar-deficit-two-nome-signed-bound.md) to a genuine part of the full original-root complement. It does not yet cover sparse off-center root cells or sum over nome depth. The remaining sparse interface is stated explicitly below.

Use the physical current and its coefficients from [complete deficit-two principal part](double-scalar-deficit-two-nome-principal-part.md). The source is the full gamma density, with the central and diffuse source filters paired on the same current. The root-region restriction introduced here is a geometric restriction of that original-root current; it is not a new analytic insertion in the attached slots.

## Fixed radial patch

Keep

$$
t_0=-p^{-1/2},\qquad
p=e^{2\pi i\sigma},\quad q=e^{2\pi i\tau},\qquad
h=1-pt^2,
\tag{1}
$$

with the angular sector, small fixed temperature, nonreal period ratio, and first-\(p\)/first-\(q\) normal gap of the compact bound. For a concrete subpatch take

$$
\Delta_u=a+\epsilon\sigma,\qquad
a\in[a_-,a_+]\Subset(0.15,0.22),\qquad
0<\epsilon_-\le\epsilon\le\epsilon_+\ll1.
\tag{2}
$$

Then

$$
\Delta_t=\frac{1-\sigma}{2},\qquad
\Delta_w=\frac12-a+
\left(\frac32-\epsilon\right)\sigma+\tau.
\tag{3}
$$

This choice puts \(u\) inside its unit circle. The \(t\)-radius is the required exterior nome-wall radius.

Strengthen the isolated-patch hypothesis from a central angular interval to the following finite radial condition: after the cancellations displayed in the principal-part formula, every gamma or theta factor remaining in its activities, regular pair factors, spectators, and first jets has a fixed positive radial separation from an unremoved pole on a unit root ratio. The explicitly removed \(h\)-pole and the factors \(1-(1-h)z^{\pm1}\) are the exceptions already represented by that current.

This condition concerns finitely many physical factors. It is compatible with generic \(\epsilon\) in (2) and a sufficiently small period patch with \(|q|<|p|\), away from equality and the other finite radial coincidences. It removes an angular restriction without asserting a bound through a further nome intersection.

At fixed temperature this gives constants \(B_\beta,\rho_\beta>0\), independent of rank, for all the regular exceptional factors on the full original-root torus and its external-coordinate tube of width \(\rho_\beta\). The physical \(H,H\) normal factors remain precisely

$$
Q_{1-h}(z)=
\frac{(1-z)(1-z^{-1})}
     {(1-(1-h)z)(1-(1-h)/z)},
\qquad
B_{1-h}(z)=\frac{1-z}{1-(1-h)z}.
\tag{4}
$$

Thus their global torus currents have the same Poisson and Cauchy jets used in the principal-part formula. The canceled \((2,1)\) spectator has only its one-sided factor \(1/[1-(1-h)z]\); its fixed-rank absolute integral is at most a fixed power of \(1+\log(1/h)\). It still has no negative-power contribution. The formula for \(A_{-2},A_{-1}\) therefore applies to this full torus patch with the same shape coefficients and normal prescriptions.

## An exact shift to interior chemical radii

Write the full physical pair and Cartan factors as

$$
\mathfrak K_{t,u}(z)=
\frac{\Gamma(tz)\Gamma(uz)\Gamma(t/z)\Gamma(u/z)}
     {\Gamma(z)\Gamma(tuz)\Gamma(1/z)\Gamma(tu/z)},
\qquad
\mathfrak c_{t,u}=\varkappa\frac{\Gamma(t)\Gamma(u)}{\Gamma(tu)}.
\tag{5}
$$

The gamma shift \(\Gamma(pz)=\theta(z;q)\Gamma(z)\) gives exactly

$$
\boxed{
\mathfrak K_{t,u}(z)=
\mathfrak K_{pt,u}(z)
\frac{\theta(tuz;q)\theta(tu/z;q)}
     {\theta(tz;q)\theta(t/z;q)},
\qquad
\mathfrak c_{t,u}
=\mathfrak c_{pt,u}\frac{\theta(tu;q)}{\theta(t;q)}.
}
\tag{6}
$$

The balanced third flavor changes to \(w'=w/p\). At \(t=t_0\),

$$
\Delta_{t'}=\frac{1+\sigma}{2},\qquad
\Delta_{u'}=a+\epsilon\sigma,\qquad
\Delta_{w'}=\frac12-a+
\left(\frac12-\epsilon\right)\sigma+\tau.
\tag{7}
$$

All three shifted decay rates are bounded below by a positive constant times \(\beta\). Their leading real phases remain

$$
d=(1/2,a,1/2-a).
\tag{8}
$$

For \(|z|=1\), the theta quotient in (6) obeys

$$
\left|
\frac{\theta(t_0uz;q)\theta(t_0u/z;q)}
     {\theta(t_0z;q)\theta(t_0/z;q)}
\right|
\le e^{C/\beta}.
\tag{9}
$$

Indeed \(|t_0|=e^{\beta_p/2}\) and
\(|t_0u|=e^{(1/2-\epsilon)\beta_p}\), where
\(\beta_p=-\log|p|\). Their logarithmic radii stay a fixed fractional distance from the \(q\)-theta radii. The product formula for theta, using
\(|1-re^{i\phi}|\ge|1-r|\), gives a lower bound \(e^{-C/\beta}\) for the denominators and an upper bound \(e^{C/\beta}\) for the numerators, uniformly in angle. The same bound holds for the Cartan quotient. It includes the small-radius logarithms, since \(|\log\beta|\le C/\beta\).

Consequently the exterior-to-interior shift costs at most \(CN^2/\beta\) in a logarithmic absolute estimate. It does not change the leading \(N^2/\beta^2\) root action. No gamma factor or source term has been discarded in obtaining (6).

## The half-phase Bernoulli gap

Let \(B_3\) be periodically continued, and put

$$
K_d(v)=\frac12\sum_{j=1}^{3}
\bigl[B_3(d_j+v)+B_3(d_j-v)\bigr],
\qquad
G_d(v)=K_d(0)-K_d(v).
\tag{10}
$$

Set \(b_0=1/2-a\). For \(0\le v\le1/2\), direct use of
\(B_3(x+1)-B_3(x)=3x^2\) gives

$$
\boxed{
G_d(v)=
\begin{cases}
\dfrac32v^2,&0\le v\le a,\\[2mm]
3av-\dfrac32a^2,&a\le v\le b_0,\\[2mm]
\dfrac32(-v^2+v-a^2-b_0^2),&b_0\le v\le1/2.
\end{cases}
}
\tag{11}
$$

The ratio \(G_d(v)/v^2\) is nonincreasing on this interval. On its last piece its derivative has the sign of \(2(a^2+b_0^2)-v\), which is nonpositive because
\(2(a^2+b_0^2)\le b_0\) for \(a\le1/4\). Hence

$$
\boxed{
G_d(v)\ge12a(1/2-a)\,d_{\mathbb T}(v)^2
\ge c_a\,d_{\mathbb T}(v)^2.
}
\tag{12}
$$

Also \(K_d(0)=3d_1d_2d_3\). The half-phase is therefore not a flat direction of the leading root action. Its simultaneous two-orientation light wall does not eliminate the global Bernoulli gap.

For the shifted interior parameters (7), the elementary letter expansion used in [squashed holonomy complement](squashed-global.md), equations (5)–(9), gives

$$
\operatorname{Re}f_\ell
=
\frac1{2\pi^2}
\operatorname{Re}\!\left(\frac{-i}{\sigma\tau}\right)
\frac{\sum_j\sin(2\pi\ell d_j)}{\ell^2}
+r_\ell,
\qquad
\sum_{\ell\ge1}\frac{|r_\ell|}{\ell}\le\frac C\beta.
\tag{13}
$$

The remainder estimate uses only fixed positive decay rates and the compact phase set in (8); closeness to equal electric phases is not needed for this elementary expansion. The gap needed here is supplied directly by (11).

Let \(W_m\) be the full physical non-Haar density of a retained \(m\)-root core at the original exterior parameters. Equations (6), (9), and (13) imply

$$
\boxed{
\log|W_m(\xi)|
\le
m^2\operatorname{Re}F_0
-\frac{c}{\beta^2}
\sum_{i,j=1}^{m}d_{\mathbb T}(\xi_i-\xi_j)^2
+\frac{Cm^2}{\beta},
\qquad
F_0=-\frac{\pi i\,d_1d_2d_3}{\sigma\tau}.
}
\tag{14}
$$

The Haar factor is normalized and kept intact. The original abelian divisor costs only a fixed-temperature scalar. Replacing \(F_0\) by the exact physical \(F=-\pi i\Delta_t\Delta_u\Delta_w/(\sigma\tau)\) changes the logarithmic estimate by \(O(m^2/\beta)\), already present in (14).

## Diffuseness survives the finite exposure

For \(r=N-2\), fix \(\kappa>0\) and \(0<\delta<1/4\). Define the actual diffuse original-root region

$$
\mathscr D_r(\kappa,\delta)
=
\left\{
\max_{c\in\mathbb T}
\#\{j:d_{\mathbb T}(\xi_j-c)<\delta\}
\le(1-\kappa)r
\right\}.
\tag{15}
$$

It is permutation invariant and invariant under common rotation.

Every term in the complete physical first jet exposes at most four original roots in total: the two horizontal anchors and at most two additional roots from a retained-pair derivative. The Cauchy contact exposes only one additional root. Thus every remaining ordinary core has

$$
m\ge r-4=N-6.
\tag{16}
$$

If the original configuration is in (15), deletion of at most four labels leaves a core in
\(\mathscr D_m(\kappa/2,\delta)\) for \(N\) sufficiently large depending only on \(\kappa\). In particular

$$
\sum_{i,j=1}^{m}d_{\mathbb T}(\xi_i-\xi_j)^2
\ge \frac{\kappa}{2}\delta^2m^2.
\tag{17}
$$

For each root center, at least \(\kappa m/2\) core labels are outside its \(\delta\)-arc, which proves (17) directly.

Combining (14) and (17) gives

$$
\log|W_m|
\le
m^2\operatorname{Re}F
-\frac{c\kappa\delta^2}{\beta^2}m^2
+\frac{Cm^2}{\beta}.
\tag{18}
$$

Choose the geometric \(\kappa,\delta\) first and then
\(\beta<c_0\kappa\delta^2\). Since \(N-m\) is bounded, comparison with the original rank-\(N\) modular reference costs only \(C_\beta N\). The normalized Haar integral of the remaining majorant is one. The same statement holds on the inherited affine determinant fiber: the core majorant is invariant under common rotation, so its normalized Haar fiber integral is independent of the external trace target. The original Fourier marks are not changed.

## Complete contact and first jet

All regular interactions of the finitely many exposed roots with the remaining core are literal physical one-body factors. The radial patch gives their total majorant \(e^{C_\beta N}\), including one external derivative. This estimate is used only after (18) has supplied a negative quadratic-rank action; it does not replace the signed compact-core estimate in the complementary region.

For the principal-part identity

$$
H_1=H_0\left[
2g_A+ng_c+g_U+
\sum_{a,j}g_S(v_a/y_j)+
\sum_{i<j}g_K(y_i/y_j)
\right],
\tag{19}
$$

expose the one or two indicated roots before applying (18). There are \(O(N^2)\) terms. The canceled regular products and their derivatives have the stated fixed-temperature bounds on the full root torus.

The Cauchy current is handled by exact label exchange, with the geometric diffuse indicator retained:

$$
\left\langle
\mathbf1_{\mathscr D_r}\operatorname{PV}\cot\pi(v-y),F(v,y)
\right\rangle
=
\frac12\left\langle
\mathbf1_{\mathscr D_r}\cot\pi(v-y),
F(v,y)-F(y,v)
\right\rangle.
\tag{20}
$$

Near the diagonal choose compatible angle lifts. The quotient of the last difference by \(v-y\) is the fixed-sum integral of \((\partial_v-\partial_y)F\), exactly as in the compact bound. Away from the diagonal the cotangent is bounded. No derivative of the diffuse indicator is taken.

During the fixed-sum interpolation only the two exposed positions move. The retained core does not move and still satisfies (17). The original trace and Fourier factor remain fixed. Thus (18) bounds (20) with the same \(e^{C_\beta N}\) one-body allowance. This argument also controls a symmetric smooth approximation to the geometric restriction; the uniform majorant gives the inherited limiting current. Boundary values on sets of zero induced measure do not affect the estimate.

The row–core and row–row delta contacts keep their original mark multiplicities. They leave the same diffuse retained core after the identified labels are exposed. Their coarea factors, original factorials, and the \(O(N^2)\) jet count cost at most a fixed power of \(N\).

The horizontal–vertical and three-box terms are regular at this normal order and use the same argument. Thus the original combination

$$
A_{-2,\mathrm{dif}}=\frac{J_{0,\mathrm{dif}}}{2!(N-4)!},
\qquad
A_{-1,\mathrm{dif}}
=\frac{J_{1,\mathrm{dif}}}{2!(N-4)!}
+\frac{L_{H,V,\mathrm{dif}}}{(N-4)!}
+\frac{L_{3,\mathrm{dif}}}{(N-3)!}
\tag{21}
$$

obeys

$$
\boxed{
\frac{|A_{-2,\mathrm{dif}}|+|A_{-1,\mathrm{dif}}|}
     {|\mathfrak M_N|}
\le
N^C
\exp\!\left[
-\frac{c\kappa\delta^2}{\beta^2}N^2+C_\beta N
\right].
}
\tag{22}
$$

After increasing the fixed rank threshold,

$$
\boxed{
\left|
\frac{\mathcal R_{2,\mathrm{dif}}}{\mathfrak M_N}
\right|
\le e^{-c' \kappa\delta^2N^2/\beta^2},
\qquad
\mathcal R_{2,\mathrm{dif}}
=-\frac12(A_{-1,\mathrm{dif}}+A_{-2,\mathrm{dif}}).
}
\tag{23}
$$

The exact scalar Jacobian is unchanged. No cancellation between shape classes is required for this diffuse estimate.

## Remaining sparse interface

The original geometric root cover now separates the completed first-layer coefficient into:

* The common compact part already bounded by \(N^C e^{C_\beta N}|\mathfrak M_N|\).
* The macroscopic diffuse part bounded in (22).
* Sparse cells with \(h\) ordinary original roots outside a central interval, \(1\le h\le\kappa r\), together with the fixed exceptional alphabet of the deficit-two current.

The third item remains. The relevant change from the near-cubic sparse interface is concrete. At the half-phase chiral wall both
\(\Delta_t-r\) and \(\Delta_t+r-1\) can be light at the same far-root location. With the normal functional \(\ell_\theta\) of the fixed-gap theorem, both have

$$
\ell_\theta(m_t^0)
=-\frac{\operatorname{Im}\sigma}{2|s|}.
\tag{24}
$$

Their two orientations must both be retained. The period normals are positive, and
\(\operatorname{Im}\sigma<\operatorname{Im}\tau\). Hence this negative half-\(p\) normal lies a fixed distance from every hyperbolic pole layer. The \(u\) masses have positive normal \(\epsilon\,\operatorname{Im}\sigma/|s|\), while the \(w\) masses also have positive normal. The either-sign theorem of [fixed-gap core](double-scalar-fixed-gap-core.md) is therefore applicable to their actual mass ranges. The light list has at most \(6h+C\) entries; a one-orientation list would miss the half-phase wall.

A sufficient remaining bound is the actual sparse conditional estimate, with all affine scalars and original source coefficients retained,

$$
\begin{aligned}
\log\left|\frac{\mathcal S_h}{\mathfrak M_N}\right|
\le{}&
-\frac{cN}{\beta^2}
\bigl[L^2(h-h_{\rm light})+h_{\rm light}\bigr]\\
&+\frac{CN h_{\rm light}\Gamma^2}{\beta^2}
+\frac{CNh}{\beta}
+\frac{Ch^2}{\beta^2}
+Ch\log(N/\beta)
+C_\beta N,
\end{aligned}
\tag{25}
$$

where \(\Gamma=C_*L\) is the fixed light width and \(h_{\rm light}\) counts ordinary far roots carrying at least one of the two-orientation light factors. Every such root has fixed positive separation from the core, whereas a nonlight far root has separation at least a constant multiple of \(L\). If (25) is established for these actual conditional currents, the usual parameter order \(L\) small, \(\beta\ll L^2\), and \(\kappa\ll L^2\) closes their geometric sum with only an \(e^{C_\beta N}\) allowance.

Equation (25) is an explicit remaining interface, not a conclusion of this note. The local mass-gap theorem and the global leading gap (12) remove two possible obstructions, but the simultaneous two-orientation branch scalar and the actual conditional current still have to be assembled together. No new source or smaller-rank partition function may replace them.

The result proved here is the full physical macroscopic diffuse estimate (22)–(23), with the complete first-layer principal-part combination and its original root/Fourier geometry.
