# Fixed-flux breathing response on the black brane

The retained invariant IIB background sector contains an additional scalar that cannot be discarded with the massive string tower: the \(S^5\) breathing mode comes from the ten-dimensional massless metric, although its five-dimensional AdS mass is \(32/L^2\). Its static inverse is elementary and bounded with the physical horizon and boundary conditions. Together with the existing Einstein/dilaton inverse and the fixed five-form constraint, this closes the linear response problem in the specified invariant sector.

The known leading \(\alpha'^3\) background supplies a complete compatible source tuple for this block. The metric source is derived below in the five-dimensional Einstein frame at fixed temperature; the sphere warp and five-form correction remain explicit. These are actual IIB background data and an inverse theorem, not an all-orders finite-coupling background or current-continuation result.

## Retained invariant sector and field frame

Set the unperturbed AdS radius and horizon radius to one. Retain the static, translation-invariant, spatially isotropic, \(SO(6)\)-invariant metric, dilaton \(\Phi\), sphere breathing field \(\nu\), and five-form. The axion is fixed to zero in the selected parity-even sector; two-form field strengths are set to zero. The assertion below is about this sector, not an independently proved all-orders truncation of every corrected IIB field equation.

Use the ten-dimensional Einstein-frame ansatz

\[
ds_{10}^2=e^{-10\nu/3}ds_5^2+e^{2\nu}d\Omega_5^2,
\qquad
ds_5^2=f e^{-2\chi}d\tau^2+\frac{dr^2}{f}+r^2d\mathbf x^2.
\tag{1}
\]

The two-derivative reduced action is, up to its constant overall factor,

\[
I_5=\int\sqrt{g_5}\left[
R_5-\frac12(\partial\Phi)^2
-\frac{40}{3}(\partial\nu)^2-V(\nu)\right],
\qquad
V(\nu)=8e^{-40\nu/3}-20e^{-16\nu/3}.
\tag{2}
\]

This convention is given in [Gubser–Klebanov–Tseytlin, Note Added](https://arxiv.org/html/hep-th/9805156) and [Buchel–Liu–Starinets, equations (18) and (22)](https://arxiv.org/html/hep-th/0406264). The flux term in (2) must be obtained with the self-dual-field reduction prescription; setting \(F_5^2=0\) before variation would erase the wrong part of the equations.

For magnetic flux coefficient \(Q\), closure and the leading self-duality constraint give

\[
\boxed{
F_5=Q\left[\omega_{S^5}
+e^{-40\nu/3}\operatorname{vol}_5\right],
\qquad Q'=0.}
\tag{3}
\]

The Lorentzian convention is displayed; the Euclidean electric term has its usual constant phase. The Hodge factor follows from the two warp exponents in (1). Here \(\omega_{S^5}\) is the unit-sphere volume form, whereas \(\operatorname{vol}_5\) belongs to \(g_5\). Flux quantization fixes \(Q=4\) in these units and requires \(\delta Q=0\). Thus the five-form has no additional freely chosen radial function at two-derivative order.

More generally the flux term in the potential is \(Q^2e^{-40\nu/3}/2\). A flux variation would source a constant shift \(\delta\nu=\delta Q/16\) around \(Q=4\), changing the asymptotic radius. That mode is excluded by the fixed flux and boundary data, rather than absorbed into a decaying source norm.

## Linear operator and compatibility

At \(\nu=0\),

\[
V(0)=-12,\qquad V'(0)=0,\qquad
V''(0)=\frac{2560}{3},\qquad
\frac{3}{80}V''(0)=32.
\tag{4}
\]

The background scalars are constant. Their stress begins quadratically, so the first-order five-dimensional Einstein metric, dilaton, and breathing equations decouple as differential operators. In particular, with \(f_0=r^2-r^{-2}\), the breathing equation is

\[
\boxed{
\mathcal L_{32}\nu
:={1\over r^3}\big(r^3f_0\nu'\big)'-32\nu=J_\nu.}
\tag{5}
\]

Its boundary conditions exclude the nonnormalizable \(r^4\) mode and require smoothness at the cigar tip. The mass \(32\) is fixed in AdS units; it is not the string grade gap used in the separate flat massive-field contraction.

The Einstein source must obey the radial conservation identity in [the static massless inverse](black-brane-massless-inverse.md). There is a useful source-level explanation of its decoupling from \(J_\nu,J_\Phi\) at this order. For a covariant correction functional \(\Gamma[g,\Phi,\nu]\), define

\[
S_{ab}=-\frac1{\sqrt g}\frac{\delta\Gamma}{\delta g^{ab}},
\qquad
E_\Phi=\frac1{\sqrt g}\frac{\delta\Gamma}{\delta\Phi},
\qquad
E_\nu=\frac1{\sqrt g}\frac{\delta\Gamma}{\delta\nu}.
\]

Diffeomorphism invariance gives

\[
2\nabla^aS_{ab}=E_\Phi\partial_b\Phi+E_\nu\partial_b\nu.
\tag{6}
\]

On the constant zeroth-order scalars the right side vanishes, even when both scalar sources are nonzero. At nonlinear order the scalar terms and corrected five-form constraint must be retained. Separate conservation of an arbitrarily prescribed metric source is then not automatic.

## Elementary breathing inverse

Put \(P(r)=r^3f_0(r)\). Two homogeneous solutions of (5) are

\[
a(r)=r^4-\frac12,
\qquad
b(r)=-\left(r^4-\frac12\right)\log(1-r^{-4})-1.
\tag{7}
\]

The function \(a\) is regular and positive at the horizon. The function \(b\) is positive, logarithmic at the horizon, and normalizable at infinity:

\[
b(r)=\frac1{12}r^{-8}+O(r^{-12}).
\tag{8}
\]

A direct derivation uses reduction of order,

\[
b(r)=a(r)\int_r^\infty\frac{ds}{P(s)a(s)^2},
\qquad
P(ab'-a'b)=-1.
\tag{9}
\]

For a smooth source \(|J_\nu(r)|\leq\mathcal J_p r^{-p}\), \(p>8\), the unique solution is

\[
\boxed{
\nu(r)=-b(r)\int_1^r a(s)s^3J_\nu(s)\,ds
-a(r)\int_r^\infty b(s)s^3J_\nu(s)\,ds.}
\tag{10}
\]

The logarithmic endpoint is integrable. The first integral vanishes linearly at the tip, and the combined expression is the regular Frobenius solution. Its derivative satisfies

\[
\nu'(1)=8\nu(1)+\frac14J_\nu(1).
\tag{11}
\]

Uniqueness follows by multiplying the homogeneous equation by \(r^3\bar\nu\) and integrating: both boundary terms vanish, leaving \(\int P|\nu'|^2+32r^3|\nu|^2=0\). Formula (10) therefore fixes the normalizable coefficient globally; it is not an independently adjustable breathing condensate.

Define \(M_\nu=\int_1^\infty a(s)s^3J_\nu(s)ds\). Then

\[
\nu(r)=-M_\nu b(r)+O(\mathcal J_p r^{-p}),
\qquad
|M_\nu|\leq\frac{\mathcal J_p}{p-8}.
\tag{12}
\]

Keeping the complete \(b(r)\) retains its subleading normalizable powers when \(p\) is large.

## Weighted source bound

The negative Green kernel gives \(\|\nu\|_\infty\leq\|J_\nu\|_\infty/32\). A direct weighted bound can also be given without estimating a logarithm near the horizon. Set

\[
\beta=\min(p,12)>8,
\qquad c_\beta=\frac{32}{\beta^2},
\qquad w_\beta=r^{-8}-c_\beta r^{-\beta}>0.
\]

Since

\[
\mathcal L_{32}r^{-k}
=(k-8)(k+4)r^{-k}-k^2r^{-k-4},
\tag{13}
\]

one obtains

\[
-\mathcal L_{32}w_\beta
\geq c_\beta(\beta-8)(\beta+4)r^{-\beta}.
\]

The maximum principle on the smooth cigar and the zero boundary value imply

\[
\boxed{
\sup_{r\geq1}r^8|\nu(r)|
\leq\frac{\beta^2}{32(\beta-8)(\beta+4)}\,\mathcal J_p.}
\tag{14}
\]

For the physically relevant weight \(p=16\), the exact barrier is stronger:

\[
\mathcal L_{32}\frac{r^{-8}+r^{-12}}{144}=-r^{-16},
\qquad
\boxed{\sup r^8|\nu|\leq\frac{\mathcal J_{16}}{72}.}
\tag{15}
\]

The constant \(1/72\) is sharp for this weighted source norm, attained at the horizon by a source of constant phase proportional to \(r^{-16}\). Smooth weighted derivative estimates follow from (10) and (5), including (11).

Thus compatible Einstein sources with weight \(p_g>4\), dilaton sources with \(p_\Phi>4\), and breathing sources with \(p_\nu>8\) have a bounded linear inverse with fixed boundary metric, boundary dilaton, temperature, sphere nonnormalizable mode, and flux. The asymptotic responses are respectively metric \(r^{-4}\), dilaton \(r^{-4}\), and breathing \(r^{-8}\), with the more precise homogeneous profiles retained in the individual inverse formulas. Equation (3) then fixes the electric five-form response algebraically.

## Actual leading string source

Let \(\gamma=\zeta(3)\alpha'^3/8\) at unit AdS radius, with the asymptotic dilaton factor absorbed in the usual convention. The retained correction has \(W_0=180r^{-16}\). Its ten-dimensional reduction has the breathing expansion

\[
\sqrt{g_{10}}W_{10}/\sqrt{g_5}
=180r^{-16}+1800r^{-16}\nu+O(\nu^2,\gamma),
\tag{16}
\]

as stated explicitly in [Buchel–Liu–Starinets, equation (23)](https://arxiv.org/html/hep-th/0406264). Replacing this dependence by an independently chosen five-dimensional Weyl invariant would lose the breathing source. Varying the scalar kinetic terms and (16) gives

\[
J_\nu=-\frac{135}{2}\gamma r^{-16},
\qquad J_\Phi=270\gamma r^{-16}.
\tag{17}
\]

The inverses give

\[
\boxed{
\nu=\frac{15\gamma}{32}(r^{-8}+r^{-12}),
\qquad
\Phi=-\frac{45\gamma}{8}
\left(r^{-4}+\frac12r^{-8}+\frac13r^{-12}\right).}
\tag{18}
\]

In particular \(\|\nu\|_\infty=15|\gamma|/16\). These reproduce the established background profiles; the new content is their placement in the controlled full-exterior inverse and source norm.

The five-form completion is relevant to the status of this input. [Myers–Paulos–Sinha](https://arxiv.org/html/0806.2156) shows that on the unperturbed Einstein product, the additional five-form terms have vanishing metric and five-form first variations. The known corrected self-duality relation therefore reduces to ordinary self-duality for this order's background response. This justifies the metric/five-form source block at \(O(\gamma)\); it is not a statement that all higher-order five-form variations or all other IIB fields vanish. Their discussion explicitly leaves possible other fields irrelevant to the metric at this order. The retained parity-even sector and the order of the assertion must be kept explicit.

## Einstein source in the fixed-temperature frame

For the metric input use the five-dimensional Einstein-frame convention of [Buchel–Liu–Starinets, equations (19)–(21)](https://arxiv.org/html/hep-th/0406264), with \(u=r_0^2/r^2\). Their two exponent functions, with \(\gamma\) factored out, are

\[
A_1(u)=-15(5u^2+5u^4-3u^6),
\qquad B_1(u)=15(5u^2+5u^4-19u^6).
\tag{19}
\]

At \(r_0=1\), conversion to \(f=f_0e^{-\gamma B_1}\) and \(\chi=-\gamma(A_1+B_1)/2\) gives

\[
\chi_1=120r^{-12},
\qquad
m_1^{\,r_0\,\mathrm{fixed}}=75-360r^{-8}+285r^{-12}.
\tag{20}
\]

Here and below \(m=1+\gamma m_1\), \(\chi=\gamma\chi_1\). Using the exact Einstein identities from the preceding note derives the source, rather than inferring it from a temperature formula:

\[
\boxed{
\begin{aligned}
S_\tau&=-4320r^{-12}+5130r^{-16},\\
S_r&=810r^{-16},\\
S_x&=1440r^{-12}-2070r^{-16},\\
q&=(S_\tau-S_r)/f_0=-4320r^{-14}.
\end{aligned}}
\tag{21}
\]

These coefficients multiply \(\gamma\) in the Einstein equation. They obey the radial conservation identity, have \(S_\tau(1)=S_r(1)=810\), and belong to the source class \(p_g=12\).

The unshifted temperature is \(T=r_0(1+15\gamma)/\pi\). Fixing \(T=1/\pi\) gives the horizon displacement and mass function

\[
\boxed{
a_h=\chi_1(1)-S_\tau(1)/6=-15,
\qquad
m_1^{T}=15-360r^{-8}+285r^{-12}.}
\tag{22}
\]

Thus \(m_1^T(1)=-60=4a_h\), while its boundary value is \(15\). The scalar profiles in (18) do not change at this order: shifting their argument or \(r_0\) changes them only at \(O(\gamma^2)\). The smooth horizon-lock pullback from the Einstein inverse applies to the resulting tensor. No singular ratio at the old horizon is used as a field norm.

## Reconstructing the ten-dimensional response

The external ten-dimensional relative metric perturbation is the five-dimensional Einstein perturbation minus \(10\nu/3\); the sphere relative perturbation is \(2\nu\). The common external conformal factor is smooth at the tip, so it does not change the period condition already imposed in (22).

In areal coordinates,

\[
\operatorname{vol}_5=r^3e^{-\chi}
d\tau\wedge dr\wedge d^3x.
\]

The electric coefficient in (3) therefore has relative correction

\[
\boxed{
-\chi_1-\frac{40}{3}\nu_1
=-\frac{25}{4}r^{-8}-\frac{505}{4}r^{-12}.}
\tag{23}
\]

The function \(f\), including the homogeneous mass shift in (22), cancels from this volume determinant. The magnetic unit-sphere flux is unchanged. A subsequent horizon-lock coordinate change acts on this differential form with its ordinary Jacobian; it is not an independent flux correction.

## What remains beyond this block

The actual leading source tuple (17), (21), its Noether compatibility, and the fixed-flux response are now explicit in one consistent field frame. The static retained inverse has no undetermined sphere or mass integration parameter once the stated boundary data are fixed.

A nonlinear finite-coupling construction still requires bounds on the complete reduced source map and corrected self-duality functional, compatible gauge identities, the behavior of any further retained fields, and control of derivative loss on this global geometry. The leading five-form cancellation cannot be extrapolated to those data. The current is a separate fluctuation channel, so these background results do not supply its exact complex-frequency continuation or decide the common bounce-neighborhood proposition.

The potential derivatives, homogeneous breathing modes, Green Wronskian, known source profiles, radial conservation, and fixed-temperature relations were checked symbolically with `uv run --no-project --with sympy python`. The inverse and norm statements follow from the displayed Green and barrier arguments. No separately commissioned review was performed.
