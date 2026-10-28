# Field-dependent gauge deformation near the original cycle

Date: 2026-10-28. Eighth analytic batch. Status: evaluated obstruction for a specified class of analytic joint gauge/Gaussian deformations. The complete signed annulus remains unevaluated. The full entry and current report were reread. No numerical search or independent review was performed.

A gauge contour may vary with the original Gaussian fields and still fail after the entire signed Gaussian integral is completed. This note proves that failure for analytic radial graphs inside a uniformly pole-safe scalar tube, depending on a fixed finite set of scaled Gaussian coordinates. The full retained annulus has a gauge-total-variation rate at least

\[
E_{1/4}=\frac{128}{2025}>0.027,\qquad
E_{2/9}=\frac{288}{5929}>0.003056.
\tag{1}
\]

These are lower bounds on upper estimators, not lower bounds on the signed index. The signed conditional-period theorem does not cover gauge displacements with angular motion, increasing Fourier or Gaussian complexity, scalar-pole crossings with completed contact currents, or general non-fibered joint cycles. A separate modulus-only statement below does allow growing Fourier support with a fixed analytic-strip bound.

## Physical point and retained annulus

Use the complete source and asymmetric Gaussian convention from [joint-gaussian-contour.md](joint-gaussian-contour.md). In particular,

\[
f_m=x^m+(1-x^m)h_m,\qquad
W_0=\sum_{m\ge1}\sqrt{|h_m|/m}\,|Z_m|,
\tag{2}
\]

and the original annulus is

\[
\mathcal A_N=\{N/200<W_0<10N\}.
\tag{3}
\]

Fix \(t=1/4\) or \(t=2/9\), and set

\[
\delta_N=\frac1{\log(N+e)},\quad r_N=e^{-\delta_N},
\quad c_t=\frac{1-it}{1+it},
\]
\[
x=r_Nc_t^2,\qquad u=v=-it,\qquad
p=itc_t,\qquad q=r_Np.
\tag{4}
\]

All four original fugacity conditions hold. These phases lie outside the three excluded regions of [gaussian-phase-remainder.md](gaussian-phase-remainder.md). At the boundary,

\[
f_1-1\longrightarrow
\frac{8t^2}{(1-t^2)^2}
-i\frac{4t}{1-t^2}.
\tag{5}
\]

The smooth positive density

\[
\rho(\phi)=\frac{1+(2/3)\cos\phi}{2\pi}
\tag{6}
\]

has only the positive Fourier moment \(\rho_1=1/3\). Its complete real gauge action is

\[
E_t=\frac{8t^2}{9(1-t^2)^2}.
\tag{7}
\]

The original-contour Jensen proof of this floor, and its transfer to the actual annulus after complete signed Gaussian integration, are equations (14)–(20) of [joint-gaussian-contour.md](joint-gaussian-contour.md). Those results are not re-proved here. The new statement allows the gauge contour itself to depend on Gaussian fields.

## Admissible joint graph

Fix integers \(K,L\), independent of rank. Use the first \(K\) original complex Gaussian variables through the scaled real coordinates

\[
Y=N^{-1}(\operatorname{Re}Z_1,\operatorname{Im}Z_1,\ldots,
\operatorname{Re}Z_K,\operatorname{Im}Z_K)\in\mathbb R^{2K}.
\tag{8}
\]

For each \(N\), let \(v_N(\phi,Y)\) satisfy the following conditions.

* It is \(2\pi\)-periodic and a trigonometric polynomial of degree at most \(L\) in \(\phi\).
* It is real for real \(\phi,Y\), and holomorphic in \(Y\) on the strip \(|\operatorname{Im}Y_j|<4\).
* On that strip, for all real \(\phi\) and all real parts of \(Y\), it obeys \(|v_N|\le1/4\). Its derivatives in \(\phi\) are uniformly bounded; fixed Fourier degree already gives such bounds from the displayed uniform norm.

The gauge graph is

\[
z_i=\exp\{i\phi_i-\delta_Nv_N(\phi_i,Y)\},
\qquad i=1,\ldots,N.
\tag{9}
\]

The Gaussian variables remain on their original real cycle in this definition. The graph is genuinely allowed to vary with them. For example, a sufficiently small multiple of \(\cos\phi\,\sin Y_1\) satisfies the hypotheses.

For each real \(Y\), the homotopy obtained by multiplying \(v_N\) by a number in \([0,1]\) preserves the original gauge-cycle class. Indeed, even on the stated complex \(Y\)-strip,

\[
|z_i/z_j|\le e^{\delta_N/2},\qquad
|xz_i/z_j|\le e^{-\delta_N/2}<1.
\tag{10}
\]

Every scalar pole is therefore avoided with an explicit clearance. The regular products also remain in a strict chamber because \(t e^{\delta_N/2}<1\) for large \(N\). The complete source converges there; no mode or scalar contact is deleted.

The full Jacobian of this graph is triangular in the gauge and Gaussian coordinates. In the joint top form, derivatives of \(z_i\) in \(Y\) disappear when wedged with all Gaussian differentials. The gauge Jacobian is exactly

\[
\prod_i\left(1+i\delta_N\partial_\phi v_N(\phi_i,Y)\right).
\tag{11}
\]

Its logarithm is \(O(N\delta_N)\), and it is holomorphic and nonzero on the complex strip for large \(N\).

Let \(\mathcal J_N^{v,\mathrm{ann}}(\boldsymbol\phi)\) denote the resulting gauge-coordinate density after integrating all Gaussian variables with their signs over (3). It includes the original \(SU(N)\) factor and Weyl normalization. Since (3) is independent of the gauge coordinates, the pointwise gauge homotopy at each original Gaussian point proves the exact identity

\[
I_N^{\mathrm{ann}}
=\int_{\mathbb T^N}\mathcal J_N^{v,\mathrm{ann}}
\prod_i\frac{d\phi_i}{2\pi}.
\tag{12}
\]

No Gaussian annulus boundary has been transported.

## Evaluated obstruction

Every graph satisfying the preceding hypotheses obeys

\[
\boxed{
\liminf_{N\to\infty}\frac1{N^2}
\log\int_{\mathbb T^N}
|\mathcal J_N^{v,\mathrm{ann}}(\boldsymbol\phi)|
\prod_i\frac{d\phi_i}{2\pi}
\ge E_t.
}
\tag{13}
\]

Thus completing the signed Gaussian annulus on these field-dependent contours and then taking gauge moduli cannot provide either target pressure bound in (1).

The proof below evaluates the actual conditional Gaussian period. A pointwise \(e^{o(N^2)}\) comparison of complex integrands would not prove (13), and is not used as a substitute for that evaluation.

## Smooth gauge box and complete source

Choose the \(N\) quantiles \(\phi_i^0\) of (6), and let \(\mathcal B_N\) be their product of angle intervals of width \(2N^{-3}\). Their mutual spacing is comparable to \(1/N\), and

\[
\log\operatorname{vol}(\mathcal B_N)=-O(N\log N).
\tag{14}
\]

The undeformed scalar/Haar density, including the Weyl normalization, has uniformly on these boxes the real rate

\[
E_t^0=\frac{\operatorname{Re}(c_t^2-1)}9
=-\frac{8t^2}{9(1+t^2)^2}<0.
\tag{15}
\]

For completeness, the Vandermonde logarithmic Riemann sum has limit \(-1/9\). The scalar part has limit \(\operatorname{Re}c_t^2/9\). One direct control of the latter uses

\[
\left|\frac{P_m}{N}-\rho_m\right|\le C m/N
\]

on the quantile boxes, a scalar-mode cutoff of order \(\delta_N^{-1}\log N\), and the geometric tail after that cutoff. This retains the entire scalar source. Every regular-source tail is uniformly summable because \(|g_m|\le C_t t^m\).

The complex logarithm of the deformed scalar/Haar form, optionally multiplied by the exactly integrated regular tail with \(m>K\), differs from its undeformed value by

\[
O\!\left(N^2\delta_N\log(1/\delta_N)+N\right)
\tag{16}
\]

uniformly on \(\mathcal B_N\) and the whole \(Y\)-strip, before the linear head source is included. Here and below the constants may depend on the fixed \(K,L,t\), but not on \(N\) or the particular graph.

The Haar factors present no hidden zero in this estimate. The difference \(v_N(\phi_i,Y)-v_N(\phi_j,Y)\) is bounded by a constant times their circular angular distance. Thus each deformed Vandermonde factor divided by its original factor is \(1+O(\delta_N)\), uniformly also near neighboring angles. The logarithm is analytic on the strip.

For a scalar pair, a straight interpolation inside (10) gives

\[
\left|
\log\frac{1-xe^{i(\phi_i-\phi_j)}
 e^{-\delta_N(v_i-v_j)}}
 {1-xe^{i(\phi_i-\phi_j)}}
\right|
\le
\frac{C\delta_N}
{\delta_N+
 \operatorname{dist}(\arg x+\phi_i-\phi_j,2\pi\mathbb Z)}.
\tag{17}
\]

The logarithm is defined by this pole-free interpolation. Quasi-uniform spacing makes the sum of (17) at most
\(C N^2\delta_N\log(1/\delta_N)+CN\). The regular-source variation is \(O(N^2\delta_N)\), by its geometric mode bound. Equation (11) is smaller still. These facts prove (16) with the required analytic control, not only a real-axis bound.

## Complete conditional Gaussian saddle

Integrate the Gaussian variables with \(m>K\) first. The gauge graph is independent of them, so their full signed integral is exactly

\[
\exp\left[
\sum_{m>K}\frac{g_m}{m}P_m(z)P_{-m}(z)
\right].
\tag{18}
\]

This infinite product is normally convergent throughout (10). The remaining head is a fixed \(2K\)-dimensional Gaussian integral. With the scaling (8), its exponent, after factoring the original scalar/Haar and tail density, is

\[
N^2\left[-Y\cdot Y+\ell_N\cdot Y+\varepsilon_N(Y)\right].
\tag{19}
\]

The dot product in (19) is complex bilinear, not Hermitian. The undeformed coefficients are

\[
\begin{aligned}
\ell_{2m-1,N}
&=\sqrt{h_m/m}
\left[(1-x^m)\frac{P_m}{N}+\frac{P_{-m}}N\right],\\
\ell_{2m,N}
&=i\sqrt{h_m/m}
\left[(1-x^m)\frac{P_m}{N}-\frac{P_{-m}}N\right].
\end{aligned}
\tag{20}
\]

They are uniformly bounded and satisfy

\[
\frac{\ell_N\cdot\ell_N}{4}
=\sum_{m\le K}\frac{g_m}{m}
\frac{P_mP_{-m}}{N^2}.
\tag{21}
\]

The hypotheses and (16) give, on every fixed compact subset of the strip,

\[
\max_{0\le j\le3}|\partial_Y^j\varepsilon_N|
=O\!\left(\delta_N\log(1/\delta_N)\right)=o(1).
\tag{22}
\]

The derivative statement follows from holomorphy and Cauchy estimates on a slightly larger compact subset. Globally on the strip, the same perturbation is bounded by
\(C\delta_N\log(1/\delta_N)+C\delta_N|Y|\): only the head source grows linearly in the real field coordinates.

The unperturbed critical point is \(Y_0=\ell_N/2\). From
\(|h_m|\le8t^m\) and \(|P_{\pm m}|\le N\), its imaginary coordinates lie strictly inside the strip of width four, uniformly at \(t\le1/4\). The implicit-function theorem gives a unique nearby critical point \(Y_N=Y_0+o(1)\), with Hessian \(-2I+o(1)\).

Translate the head contour to \(Y_N+\mathbb R^{2K}\). This translation is legal in the stated strip: (10) excludes scalar and regular poles, the Haar ratios and Jacobian remain analytic, and the quadratic Gaussian decay dominates the globally at-most-linear perturbation. On a fixed real neighborhood of \(Y_N\), the real Hessian along this translated plane is negative definite. Outside that neighborhood, completing the original Gaussian square and using the global bound after (22) gives a strict Gaussian tail bound. The local rescaling by \(N^{-1}\) therefore evaluates the complete integral as

\[
\exp\left[
N^2\left(\frac{\ell_N\cdot\ell_N}{4}+o(1)\right)
\right](1+o(1)),
\tag{23}
\]

with a nonzero Gaussian determinant tending to one. The Gaussian measure's \(N^{2K}\) scaling cancels the local saddle factor. All errors are uniform on \(\mathcal B_N\). This step controls the full head tails; it does not infer signed stability from (16) alone.

Combining (18), (21), and (23) with the scalar/Haar density proves that the entire conditional Gaussian period satisfies

\[
\frac1{N^2}\log
|\mathcal J_N^{v,\mathrm{full}}(\boldsymbol\phi)|
=E_t+o(1)
\qquad(\boldsymbol\phi\in\mathcal B_N).
\tag{24}
\]

Every original regular mode and the \(SU(N)\) correction remain in this period.

## Original annulus boundary and tail

It remains to pass from the full conditional period to the original annulus. This is done by subtraction on the original Gaussian cycle, without deforming the event (3).

For real Gaussian fields, (10) gives
\(|P_{\pm m}(z)|\le N e^{m\delta_N/4}\). Thus the absolute linear source is bounded by \(3N W_\delta\), where

\[
W_\delta
=\sum_{m\ge1}e^{m\delta_N/4}
\sqrt{|h_m|/m}\,|Z_m|.
\tag{25}
\]

The difference \(W_\delta-W_0\) has Gaussian mean \(O(\delta_N)\) and variance proxy \(O(\delta_N^2)\). The weighted Gaussian moment bound used in [gaussian-connected-resummation.md](gaussian-connected-resummation.md) consequently gives

\[
\log\mathbb E
\left[e^{3NW_\delta}\mathbf1_{\{W_0\le N/200\}}\right]
\le \frac3{200}N^2+o(N^2).
\tag{26}
\]

For the far event, \(W_\delta\ge W_0\), and its variance proxy obeys

\[
A_\delta=\sum_m e^{m\delta_N/2}\frac{|h_m|}{m}
\le \frac{8t e^{\delta_N/2}}
 {1-t e^{\delta_N/2}}
\le\frac83+o(1).
\tag{27}
\]

The same Gaussian moment estimate with a Chernoff parameter gives

\[
\log\mathbb E
\left[e^{3NW_\delta}\mathbf1_{\{W_0\ge10N\}}\right]
\le
N^2\left(30-\frac{100}{A_\delta}+o(1)\right)
\le-\frac{15}{2}N^2+o(N^2).
\tag{28}
\]

The scalar/Haar prefactor on \(\mathcal B_N\) has rate \(E_t^0+o(1)\), uniformly for every real head field, by the globally bounded graph and (16). Hence the actual conditional inner and far periods satisfy

\[
\begin{aligned}
N^{-2}\log|\mathcal J_N^{v,\mathrm{in}}|
&\le E_t^0+\frac3{200}+o(1),\\
N^{-2}\log|\mathcal J_N^{v,\mathrm{far}}|
&\le E_t^0-\frac{15}{2}+o(1).
\end{aligned}
\tag{29}
\]

For both target radii, \(E_t^0+3/200<0<E_t\). The exact identity
\(\mathcal J_N^{v,\mathrm{ann}}
=\mathcal J_N^{v,\mathrm{full}}
-\mathcal J_N^{v,\mathrm{in}}
-\mathcal J_N^{v,\mathrm{far}}\), together with (24), therefore proves

\[
N^{-2}\log|\mathcal J_N^{v,\mathrm{ann}}|
=E_t+o(1)
\quad\text{uniformly on }\mathcal B_N.
\tag{30}
\]

Integrating its modulus over the boxes and using (14) proves (13). The hard Gaussian boundaries and every tail are retained in this argument.

## Why fixed-complexity radial motion becomes small

There is a separate elementary constraint explaining the natural scale of (9). Consider a real radial graph
\(z_i=e^{i\phi_i-V(\phi_i,Z)}\), of Fourier degree at most \(L\), reached from the original gauge cycle by a radial homotopy that preserves all real eigenangles and crosses no scalar pole.

At \(\phi_j=\phi_i+\theta_x\), the factor \(1-xz_i/z_j\) would cross zero if
\(V(\phi_i+\theta_x,Z)-V(\phi_i,Z)\) reached \(\delta_N\). Thus necessarily

\[
V(\phi+\theta_x,Z)-V(\phi,Z)<\delta_N
\quad\text{for every }\phi.
\tag{31}
\]

This is a one-sided condition. An absolute-value version is not generally implied at a non-antipodal phase.

The nonnegative function
\(\delta_N-[V(\phi+\theta_x,Z)-V(\phi,Z)]\)
has mean \(\delta_N\). Its nonzero Fourier coefficients have modulus at most that mean. Therefore

\[
|(e^{im\theta_x}-1)V_m(Z)|\le\delta_N,
\]
\[
\|V-V_0\|_\infty
\le2\delta_N\sum_{m=1}^L|1-e^{im\theta_x}|^{-1}.
\tag{32}
\]

The constant radial shift \(V_0\) is irrelevant to the adjoint gauge integrand. At the two phases (4), \(c_t^2\) is not a root of unity, so the finite sum is independent of rank. For example, its real parts are \(161/289\) and \(4633/7225\), respectively; neither is among the possible rational real parts of a root of unity.

Thus a fixed-degree pole-free radial homotopy has only \(O(\delta_N)\) nonconstant displacement at these retained phases, even when its coefficients depend on Gaussian fields. Equation (32) does not imply the analytic Gaussian-strip hypotheses of the theorem. Those hypotheses remain explicit requirements for the stronger signed conditional-period statement (13).

## Growing Fourier support with bounded analytic norm

There is a broader, modulus-only consequence of the pole constraint. Assume a real radial graph \(V_N(\phi)\) is analytic on a fixed angular strip \(|\operatorname{Im}\phi|<s\), has a uniform bound \(B\) there after subtracting its constant coefficient, and is reached by the pole-free, angle-preserving homotopy used in (31). Its Fourier support need not be bounded.

At the two physical phases, write

\[
x_*=\frac{a+ib}{D},
\qquad
D=289\ \text{or}\ 7225.
\]

Because \(x_*\) is not a root of unity, \(D^m-(a+ib)^m\) is a nonzero Gaussian integer. Therefore

\[
|1-x_*^m|\ge D^{-m}.
\tag{33}
\]

Combining the one-sided contact constraint with the analytic Fourier bound gives

\[
|V_m|
\le\min\{\delta_ND^m,\ B e^{-s|m|}\}.
\tag{34}
\]

Split the sum near
\(M=\log(B/\delta_N)/(s+\log D)\). The two geometric tails prove

\[
\boxed{
\|V_N-(V_N)_0\|_\infty
\le C_{s,B,D}\,
\delta_N^{\,s/(s+\log D)}
=:\varepsilon_N\longrightarrow0.
}
\tag{35}
\]

The non-root assertion used here is elementary: if a root of unity has rational real part, twice that real part is a rational algebraic integer in \([-2,2]\), hence an integer. This excludes both rational values displayed after (32).

The full original gauge-total-variation floor \(E_t\) survives every graph in this class. To see this, apply the product-density Jensen argument from [joint-gaussian-contour.md](joint-gaussian-contour.md) to the graph. On a real radial graph,

\[
\left|
(1-z_i/z_j)(1-z_j/z_i)
\right|
\ge
|1-e^{i(\phi_i-\phi_j)}|^2,
\]

and \(|1+iV_N'(\phi)|\ge1\), so the Haar pair factors and radial Jacobian do not lower the modulus. The regular-source logarithm changes by at most \(C_tN^2\varepsilon_N\).

For each scalar pair, its denominator can increase by at most \(C\varepsilon_N\) in absolute value. Integrating the resulting logarithmic loss against the smooth product density bounds it by

\[
C\int_0^\pi
\log\left(1+\frac{C\varepsilon_N}{\delta_N+u}\right)du
\le
C'\varepsilon_N\log(e/\varepsilon_N).
\tag{36}
\]

This tends to zero independently of how \(\delta_N\) compares with \(\varepsilon_N\). The exact scalar diagonal and \(SU(N)\) factors are unchanged. Thus the Jensen rate is at least
\(E_t-O(\varepsilon_N\log(e/\varepsilon_N))\).

The estimate is uniform in any additional Gaussian parameters when the same \(s,B\) bounds hold for every real field value. It consequently also bounds from below Gaussian averages of these gauge total variations, including the complete-square family with a standard residual Gaussian cycle. It is not a theorem about the signed conditional annulus after an arbitrary growing-complexity Gaussian-dependent graph; that stronger conclusion still requires the hypotheses and saddle proof above.

## Scope and next step

The evaluated result is the actual annulus floor (13) for a genuinely field-dependent family of legal gauge cycles. It strengthens the fixed-gauge Gaussian-fiber obstruction in [joint-gaussian-contour.md](joint-gaussian-contour.md). The proof includes the complete conditional Gaussian saddle, full source tails, original annulus boundaries, and scalar-pole clearance.

It supplies no lower bound for the final signed gauge integral and no counterexample to the original entropy proposition. It rules out completion by this finite-complexity, small-strip radial deformation followed by gauge moduli. A useful joint contour must go beyond these hypotheses, retain further gauge cancellation, or account quantitatively for the scalar contacts crossed by larger motion.
