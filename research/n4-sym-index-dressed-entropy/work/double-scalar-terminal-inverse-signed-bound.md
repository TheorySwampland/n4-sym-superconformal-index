# Terminal inverse signed bound

Date: 2026-10-20. The complete two-layer block consisting of positive root captures and central inverse captures has a growing-deficit signed bound at general temperature-scale scalar angular detuning, provided no uncaptured inner slot remains. Both auxiliary groups admit nested contours with temperature-scale pole clearance. The positive group supplies the far-slot action, while the central group supplies an analytic vector numerator to the original signed core. There is no inverse scalar-regulator loss.

This concerns the root-only seed and the terminal component of the exact two-layer identity. It does not estimate terms with remaining inner slots, previously captured seeds with additional providers, or the entire residual shell current. The deduction awaits independent review.

The exact incidence and capacity are [base central inverse](double-scalar-base-central-inverse.md). The signed-core input is [fixed-gap core](double-scalar-fixed-gap-core.md), its actual-path version in [cleared contour core](double-scalar-cleared-contour-core.md), and the analytic-numerator theorem in [compact light core](squashed-geronimus.md). The existing nested-period estimate [nested regular core](double-scalar-nested-regular-core.md) provides the corresponding source and normalization convention; the central inverse group below requires the different numerator treatment given explicitly here.

## Actual terminal component

Let \(m\) positive labels and \(j\) central inverse labels remain, put
\[
D=m+j,\qquad r=N-D,
\qquad
v_i=e^{2\pi i\xi_i},\quad
\xi\in T_0^{(r)}
=\{\xi\in[-L_0,L_0]^r:\ \sum_i\xi_i=0\}.
\tag{1}
\]
The original roots are the only original Fourier marks. Let \(\rho\) denote the complete positive root cloud, and let \(I_X\) be the complete central inverse pool of the positive slots:
\[
\{x_a/t,\ x_a/u:\ 1\le a\le m\}.
\tag{2}
\]
Neither current is split into individual provider residues before the other one is evaluated.

In the root-only two-layer identity, the terminal component with these label counts has coefficient
\[
\frac{(-1)^j}{m!\,j!}\rho^m I_X^j.
\tag{3}
\]
The defining feature is that no \(b_{\rm pre}\) variable remains. With such a remaining variable, its inverse provider would lie next to (2) and obstruct the contour enlargement below.

The actual capacity theorem gives
\[
j\le m.
\tag{4}
\]
Indeed, after the grouped positive capture, a single positive child \(x=sv_i\) has inverse candidates \(v_i\) and \((s/o)v_i\), where \(\{s,o\}=\{t,u\}\). The original-root double vector zero kills the candidate \(v_i\). For a positive fork \(\{tv_i,uv_i\}\), the two inverse poles at \(v_i\) are likewise exactly canceled by that double zero. The remaining wrong-color nodes number one per positive child. The central inverse variables have no mutual scalar pole in their phase sector. The complete-current continuation gives (4) also at provider or color confluence. This is a capacity statement for the actual two-layer current, not for a provider pool with the original-root factors deleted.

For \(m=0\), the terminal inverse component is empty unless \(j=0\). The nonempty estimate below assumes \(m\ge1\). By (4),
\[
m\ge D/2.
\tag{5}
\]

## Nested fixed-width contour

Write
\[
t=e^{\delta_t+2\pi i(1/3+\epsilon_t)},\qquad
u=e^{\delta_u+2\pi i(1/3+\epsilon_u)},
\qquad
|\epsilon_t|,|\epsilon_u|\le E=C_E\beta,
\quad
0<\delta_t,\delta_u\le\delta_*.
\tag{6}
\]
There is no condition \(\epsilon_s=O(\delta_*)\). Choose \(h=c_h\beta\) and \(\tau=c_\tau\beta\), with fixed sufficiently small positive constants, and assume \(\delta_*<h/10\).

In coordinates \(z=e^{\varrho+2\pi i\theta}\), choose the two domains
\[
\begin{aligned}
D_+&=\{|\theta-1/3|<L_0+E+\tau,\quad |\varrho|<h\},\\
D_0&=\{|\theta|<L_0+3E+2\tau,\quad |\varrho|<3h\},
\end{aligned}
\qquad
\Gamma_+=\partial D_+,\quad \Gamma_0=\partial D_0.
\tag{7}
\]
The central phase lift is taken about zero. All four sides of each boundary have their positive complex orientation. Corners may be rounded inside the displayed margins.

Every original forward node \(tv_i,uv_i\) lies in \(D_+\), with fixed tangential and normal margin. More importantly,
\[
\boxed{
t^{-1}\overline D_+,\quad
u^{-1}\overline D_+,\quad
tu\,\overline D_+
\Subset D_0.
}
\tag{8}
\]
The clearances are at least \(c\min(h,\tau)\). The first two sets contain the actual inverse providers. The third set gives the wheel-wall guard and is retained even though it is a zero of the full pair kernel.

For \(Y\in\Gamma_0\), the possible positive nodes \(tY,uY\) lie outside \(\overline D_+\). For \(X\in\Gamma_+\), the only central inverse poles enclosed by \(\Gamma_0\) are (2). Original-root scalar poles have phases near \(1/3\) and \(-1/3\), and do not lie in the central domain. Ratios of two central variables or two positive variables remain near phase zero, where there is no scalar pole.

Thus the product boundary is clear, and
\[
\operatorname{dist}_{\log}
\left(\frac XY,\{t,u,(tu)^{-1}\}\right)
\ge c\beta
\qquad(X\in\Gamma_+,\ Y\in\Gamma_0).
\tag{9}
\]
The first two members are true poles and the last is the wheel zero. Every positive-variable/original-root scalar denominator also has \(c\beta\) clearance on its actual boundary. Horizontal sides supply radial clearance; vertical sides supply the angular margin from the original root endpoints. The central-variable/original-root pair has the fixed scalar phase gap.

The original central inverse cycle may initially be a thin annulus. Since its only enclosed poles for the fixed positive cloud are in the central phase, it may first be replaced by the completed central sector boundary. Enlarging that sector and then the positive sector to (7) crosses no additional provider. Their mixed boundaries stay nested as in (8). This is a deformation of the complete product period. It is not a replacement of a clipped provider sum by a larger one.

## Exact full-source period

Use
\[
K_{D\mid r}(X,Y;V)
=
\prod_{a<a'}Q(x_a/x_{a'})
\prod_{b<b'}Q(y_b/y_{b'})
\prod_{a,b}Q(x_a/y_b)
\prod_i\prod_{z\in X\cup Y}Q(z/v_i),
\tag{10}
\]
with the full physical first-layer pair
\[
Q(z)=
\frac{(1-z)(1-z^{-1})(1-tu z)(1-tu/z)}
{(1-tz)(1-t/z)(1-uz)(1-u/z)}.
\tag{11}
\]
Let \(F_N=e^{R_N}B_N\), with \(B_N=1\) or the original central collective filter. The actual terminal block is
\[
\boxed{
\begin{aligned}
\mathcal T_{m,j}
={}&
\frac{(-1)^j\sqrt r\,c^N}
{r!\,m!\,j!\,\mathcal A_{\rm ab}}
\int_{T_0^{(r)}}\mathscr Q_r(V)
\int_{\Gamma_+^m\times\Gamma_0^j}
K_{D\mid r}(X,Y;V)\\
&\hspace{38mm}\times
F_N(V,X,Y)\,d\mu(X)\,d\mu(Y)\,
dH_{r-1}(\xi).
\end{aligned}
}
\tag{12}
\]
Here \(d\mu(z)=dz/(2\pi iz)\), and the original abelian divisor is retained once. Both orders of auxiliary integration give the complete two-layer current, by (8). In particular, (12) contains all same-parent and different-parent inverse contributions with their actual common coefficient. Formula (12) is also its confluence prescription.

Every physical slot remains in \(F_N\). No inverse child is substituted for an original-root Fourier mark. The physical coarea, Weyl normalization, and any original compact-root endpoint face are those of (1).

## Central vector numerator

The central group does not require a new light-pole expansion against the original core. In the physical modular factorization, its vector contribution per core coordinate has the form
\[
\mathcal V_Y(x)
=
\prod_{b=1}^j
2\sinh[\pi b_{\rm mod}(x-a_b)]
\,2\sinh[\pi(x-a_b)/b_{\rm mod}],
\tag{13}
\]
with the inherited physical normalization and analytic heavy factors kept outside this displayed vector product. The notation \(b_{\rm mod}\) distinguishes the squashing parameter from an inner contour.

In the two moment alphabets
\[
Z=e^{2\pi b_{\rm mod}x},\qquad
U=e^{2\pi x/b_{\rm mod}},
\tag{14}
\]
equation (13) is a degree-\(j\) polynomial in each alphabet times its exact half-monomial and an external monomial. All these factors are holomorphic on the fixed source domain. Their weighted coefficient allowance is
\[
B_{\mathcal V}\le Cj(1+L_1/\beta),
\tag{15}
\]
where \(L_1\) bounds the displayed small central and positive-sector deviations. Thus the analytic-numerator theorem charges at most \(CNj/\beta+CNj\), after enlarging constants. It introduces no inverse diagonal factor and no scalar-regulator denominator.

The central chirals remain in their heavy phase chambers. Their modular analytic remainder and the external monomials have the same standard numerator allowance. The actual affine scalar is retained: one does not create a new Fourier trace over \(Y\), nor absorb its half-monomial by shifting the Fourier line.

Only the \(m\) positive coordinates supply outgoing light flavors, with total count \(f=O(m)\). Their mass normals on horizontal parts of \(\Gamma_+\) lie in fixed positive or negative intervals. On a vertical part a mass normal can cross the first pole line, but the corresponding tangential pole lies outside the actual compact-root interval by the fixed margin \(\tau\). Therefore the entire actual compact core and both narrow endpoint rectangles remain uniformly clear. Nonzero nome layers are separated by the initial small choice of \(h/\beta\).

This is the actual-path hypothesis of cleared contour core. Finite pole clearing handles the enlarged saddle domain, and its uncleared boundary rows are bounded on the actual path. The clearing degree and the boundary-row count remain \(O(m)\). The low-Fourier estimate keeps a signed analytic rank \(N-O(D)\), and the original high-Fourier deformation uses its damping side with every endpoint curtain retained.

Consequently the usual signed-core source estimate applies uniformly on a smaller fixed-width tube around the product boundary (7). This step uses the direct moment argument; it does not require estimating an exposed endpoint pole or dividing by an auxiliary Vandermonde.

## Physical source and growing bound

Decouple the original quadratic source before the finite row operation. The \(D\) actual auxiliary source values contribute \(DX\), while the light/boundary-row theorem contributes \(O(m)X\). The surviving field coefficient is therefore \(O(D)\), and Gaussian integration has its established \(C(1+D^2\epsilon_\beta)\) cost. No source at the retained rank replaces the original \(F_N\).

There are \(m\) positive far slots, each in a fixed neighborhood of phase \(1/3\). They supply the physical heavy action \(-cNm/\beta^2\). The \(j\) central slots contribute their small-phase and analytic-numerator allowances. Continuing the normal coordinates by the fixed widths in (7) changes the heavy polynomial by \(O(ND/\beta)\). The resulting regular signed-core allowance, relative to the same full-rank physical reference \(\mathcal M_N\), is
\[
\exp\!\left[
-\frac{cNm}{\beta^2}
+\frac{CNDL_1^2}{\beta^2}
+\frac{CND}{\beta}
+CND
+\frac{CD^2}{\beta^2}
+CD\log(N/\beta)
\right].
\tag{16}
\]
The exact physical Gaussian level obeys \(|M-r|=O(D)\), as allowed by the signed-core theorem; it is not reset to \(r\).

All remaining mutual auxiliary factors have the fixed boundary guards in (9). Their full product is bounded by
\[
\exp[CD^2(1+\log(1/\beta))]
\tag{17}
\]
for the rational first layer, and by the already included \(CD^2/\beta^2\) allowance when the physical analytic remainders are retained. Same-group vector zeros are kept; they need not be used to compensate any scalar-small pole. The contour lengths are bounded independently of \(N,\delta_t,\delta_u\), and the original factorials in (12) remain unchanged.

Combining (16)–(17) gives
\[
\boxed{
\begin{aligned}
\log\left|\frac{\mathcal T_{m,j}}{\mathcal M_N}\right|
\le{}&
-\frac{cNm}{\beta^2}
+\frac{CNDL_1^2}{\beta^2}
+\frac{CND}{\beta}
+CND\\
&+\frac{CD^2}{\beta^2}
+CD\log(N/\beta).
\end{aligned}
}
\tag{18}
\]
There is no \(\log(1/\delta_t)\), \(\log(1/\delta_u)\), or \(\log|t-u|^{-1}\) term. In particular, the bound is uniform through color confluence in the complete period.

The original real Fourier phase remains
\[
\exp\!\left(2\pi i\lambda\sum_{i=1}^r\xi_i\right).
\tag{19}
\]
No auxiliary contour introduces Fourier growth. The low-Fourier Gaussian estimate and the retained signed-core high-Fourier tail therefore apply in their original order. This is distinct from moving an original marked root to a broad auxiliary contour.

The collective filter retains all original \(N\) slots and its \(N^2\) denominator. The \(m\) far positive slots have fraction \(O(D/N)\); the central slots have phase size \(O(L_1)\) and normal size \(O(\beta)\). Thus the established collective polydisk estimate applies for small \(L_1,D/N,\beta\), with the same plateau factor \(1+144e^{-c_0K/2}\) and removal-difference factor \(144e^{-c_0K/2}\).

Use \(j\le m\), choose the fixed phase width small, then \(D/N\le\kappa\) sufficiently small and the temperature sufficiently small. For large \(N\), (18) gives
\[
\boxed{
|\mathcal T_{m,j}/\mathcal M_N|
\le e^{-c'ND/\beta^2},
\qquad
1\le D\le\kappa N,\quad 0\le j\le m.
}
\tag{20}
\]
This holds at the prescribed \(\delta_t,\delta_u\asymp N^{-2}\), and more generally whenever their upper bound is small enough for (7)–(8). It controls the complete terminal two-layer component at general \(O(\beta)\) scalar angular detuning.

## Remaining inner slot

The absence of an uncaptured inner slot is used in the contour identity, not merely in its estimate. A remaining \(b_{\rm pre}\) coordinate has an inverse scalar image beside the central pool (2). Widening \(\Gamma_0\) would capture that provider, together with its mixed descendants and face current. Equation (12) does not contain those additional terms.

Likewise a previously captured seed can add providers on the same sweep. The root-only capacity (4) and the pole inventory behind (8) cannot be copied to that situation without including those providers. Thus (20) supplies a complete growing component of the residual problem, while the coupled inner-slot and postreturn-seed components still require their own complete-current estimate.
