# A complete one-outlier insertion at the triangular core

Date: 2026-10-20. The full physical one-outlier fiber through the explicit triangular core has a nonzero signed asymptotic. Its cap contribution is the two-endpoint Gaussian, with an exponentially smaller interior and contact correction. Its strip contribution has the same phase. For a core of size \(K=N-1\), the complete insertion is

$$
\boxed{
\mathfrak I_N
=-\frac{L e^{i\pi/4}}{2\pi i\sqrt K}\,F_{K,N}(1)
[1+O(K^{-1/2})].}
\tag{1}
$$

Here \(\mathfrak I_N\) is the projected coefficient of the full coupled gauge top form, not a fixed-core contour integral through its contact bands. The distinction is essential because a contact correction can move a core coordinate. The definition below retains its full Jacobian.

This is a conditional insertion theorem at a specified growing-rank core, and it extends uniformly to a polynomially small coherent core box. It does not compare the signed integral over all core configurations with that box, and does not establish the pressure of the complete index.

## Setup and existing endpoint result

Use

$$
\beta=\frac\pi{\sqrt{15}},\quad \gamma=\frac\pi5,\quad
L=-\beta-i\gamma,\quad p=e^L,\quad
\nu=\frac{\sqrt{15}}4,\quad \delta_N=\frac\beta{N^2},
$$
$$
t=e^{-\delta_N+2i\gamma},\qquad
v=p e^{4i\gamma+\delta_N/2},\qquad tv^2=p^2,
\tag{2}
$$

and the complete pair kernel

$$
W(x)=\frac{\Gamma_e(tx;p,p)\Gamma_e(t/x;p,p)
\Gamma_e(vx;p,p)^2\Gamma_e(v/x;p,p)^2}
{\Gamma_e(x;p,p)\Gamma_e(1/x;p,p)}.
\tag{3}
$$

Set \(K=N-1\), and use the exact triangular lift assignment

$$
s_j=\frac{j+1/2}{K},\qquad
\epsilon_j=\left\lfloor\frac{(j+1)^2}{2K}\right\rfloor-
\left\lfloor\frac{j^2}{2K}\right\rfloor,\qquad
r_j=s_j-\epsilon_j,\qquad w_j=p^{r_j}.
\tag{4}
$$

Write

$$
\mathcal W_K(\mathbf w)=\prod_{j<\ell}W(w_j/w_\ell),
\qquad F(z)=\prod_j W(z/w_j),\qquad F_*=F(1)\ne0.
\tag{5}
$$

The exact multiplication, lift, and transport formulas are in [the endpoint resummation](finite-beta-cap-endpoint-resummation.md). In particular, uniformly on a fixed complex neighborhood of \([-1,1]\),

$$
\frac{F(p^u)}{F_*}
=\cos^2(\pi Ku)\exp\{\pi iKu^2+E_K(u)\},
\quad E_K(0)=0,\quad |E_K^{(j)}(u)|\le C_j,
\tag{6}
$$

for each fixed derivative order on smaller neighborhoods. Its exact endpoint transport gives

$$
F(p)=F(p^{-1})=F_*.
\tag{7}
$$

The physical radial graph is the strip \(\Gamma:p\to1\to p^{-1}\) followed by the descending cap \(D:p^{-1}\to p\). In the cap parameter

$$
u_D(\lambda)=-1-d\lambda,\qquad
0\le\lambda\le5,\qquad d=\frac7{20}+i\nu,
\tag{8}
$$

one has \(z_D=p^{u_D}\). The endpoint theorem already proves that two fixed sufficiently short endpoint arcs satisfy

$$
\int_{D_-+D_+}F(z)\frac{dz}{2\pi iz}
=-\frac{L e^{i\pi/4}}{8\pi i\sqrt K}F_*
[1+O(K^{-1/2})].
\tag{9}
$$

It also proves that these arcs belong to the uncorrected product part of the actual coupled cycle.

## Arithmetic clearance on the whole naive cap

The naive radial cap has no pair divisor against this midpoint core, including in its interior. This follows from an arithmetic property of (4), rather than from a pole-free assertion for a general product radial graph.

At zero regulator, the complete chiral divisor rows in the cap band occur at \(\lambda=1,2,3,4\). The coordinates of the corresponding divisors in \(u-r_j\), modulo integer translation, and the required folded core positions are

$$
\begin{array}{c|c|c}
\lambda&\text{divisor coordinate in }u-r_j&\text{required }s_j\pmod1\\ \hline
1&-\tfrac34-i\nu&\tfrac25\\
2&-\tfrac12-2i\nu&\tfrac45\\
3&-\tfrac{13}4-3i\nu&\tfrac15\\
4&-3-4i\nu&\tfrac35.
\end{array}
\tag{10}
$$

These are the full gamma divisor rows from [the outlier potential](finite-beta-cap-outlier-potential.md), including their possible zero multiplicities. A midpoint \((j+1/2)/K\) cannot equal \(a/5\) modulo one for \(a=1,2,3,4\): equality would give \(10j+5=2aK\) modulo \(10K\), whose two sides have opposite parity. Quantitatively,

$$
\operatorname{dist}\!\left(\frac{j+1/2}{K}-\frac a5,\mathbb Z\right)
\ge\frac1{10K}.
\tag{11}
$$

The cap crosses each horizontal divisor row transversely. Thus its distance from every relevant chiral divisor is at least \(c/K\). The vector rows at the two endpoints have the stronger half-step clearance \(1/(2K)\). Only finitely many divisor translates enter the compact ratio range. The physical regulator moves their locations by \(O(\delta_N)=O(N^{-2})\), which is smaller than (11). Therefore the whole naive cap, at the actual regulator, has uniform divisor clearance \(c'/K\) for all sufficiently large \(N\).

The cumulative discrepancy of (4) from the triangular density is \(O(K^{-1})\). Separating the finitely many nearby divisor factors, truncating their logarithms at the established clearance, and integrating by parts gives the uniform full-cap estimate

$$
\log\left|\frac{F(z_D(\lambda))}{F_*}\right|
=-K\,\mathfrak c(\lambda)+O(\log K),
\qquad 0\le\lambda\le5.
\tag{12}
$$

Here \(\mathfrak c\) is the strictly positive interior cap cost from the outlier-potential note. The displacement of the regulator contributes at most \(O(K\delta_N|\log\delta_N|)\), absorbed in the error. In contrast to the earlier separated-angle estimate, (12) holds along the entire continuous naive cap.

For fixed short endpoint arcs, \(\mathfrak c\) has a positive minimum on the complementary compact interval. Since the cap tangent is constant, that interval contributes

$$
\left|\int_{D\setminus(D_-+D_+)}F(z)\frac{dz}{2\pi iz}\right|
\le |F_*|\exp[-cK+O(\log K)].
\tag{13}
$$

Combining this actual integral bound with (9) gives the signed complete naive-cap asymptotic

$$
\boxed{
\int_DF(z)\frac{dz}{2\pi iz}
=-\frac{L e^{i\pi/4}}{8\pi i\sqrt K}F_*
[1+O(K^{-1/2})].}
\tag{14}
$$

Equation (14) alone would not establish the corresponding physical statement. The remaining step is the coupled contact correction.

## Physical fiber and contact comparison

Use the established coupled representative with \(C_N=C_0N^4\). Let \(\theta_o\) be the outlier angle, and fix the core angle parameters at \(\theta_j^*=-\gamma r_j\). Write

$$
z_i=z_i(\theta_o,\boldsymbol\theta),\qquad
\mathscr J_{i\ell}=\frac{\partial\log z_i}{\partial\theta_\ell},
\qquad T_J=-\frac L\gamma.
\tag{15}
$$

The angle ordering in \(\mathscr J\) is the same as the coordinate ordering in the gauge top form. Define its projected cap coefficient by

$$
\mathfrak C_N=
\int_{\gamma}^{2\pi-\gamma}
\frac{\mathcal W_N(\mathbf z(\theta_o,\boldsymbol\theta^*))}
{\mathcal W_K(\mathbf w)}
\frac{\det\mathscr J(\theta_o,\boldsymbol\theta^*)}{T_J^K}
\frac{d\theta_o}{2\pi i}.
\tag{16}
$$

The Lipschitz exceptional sets where the minimum defining the coupled height changes have measure zero; (16) uses the almost-everywhere derivative. On a product piece its integrand is exactly \(F(z_o)\,dz_o/(2\pi iz_o)\). Inside a contact band this identification is generally false, and (16) retains the changed core interactions and the full determinant.

[The one-cap contact-gap analysis](finite-beta-one-cap-contact-gap.md) proves the needed growing-rank comparison. Its relevant statements are:

* Distinct core/contact centers have separation at least \(\gamma/K\), while active widths are \(O(C_N^{-1})\). Core-core edge costs exceed the entire radial span. The two contact directions occur on disjoint cap intervals. Consequently at most one directed edge is active, and at most one core coordinate or the outlier is moved; there is no path propagation.
* Only scalar \(t\) bands can cross a pole. The \(tp\) bands never activate, the \(vp\) constraint is dominated by \(t\), and the \(v\) bands that activate do not cross their pole. In a left scalar band the core coordinate moves; its potential gain must be added to the cap loss.
* On every active scalar correction path, the sum of the moved-point triangular potentials has loss at least \(7\pi\nu/10+o(1)\) relative to the frozen core and \(F_*\). The \(v\) bands have a larger fixed loss. This controls the entire physical path, including the limiting capture point, rather than merely the naive cap location.
* After the active pair factor is separated, all spectator products have their potential estimates with \(O(\log N)\) error. Integrating the active pair with the full Jacobian costs at most a polynomial in \(N\); the local near-pole factor has only logarithmic integrated growth. There are \(O(K)\) disjoint bands.

It follows that, for some constants \(A,c>0\),

$$
\left|\mathfrak C_N-\int_DF(z)\frac{dz}{2\pi iz}\right|
\le |F_*|N^A e^{-cK}.
\tag{17}
$$

Here \(K=N-1\), so the polynomial cost is negligible. The same conclusion holds for \(K\ge c_0N\) if the corresponding \((K+1)\)-variable representative is used with regulator \(\delta_N\). The common scalar gap can be taken arbitrarily close to \(7\pi\nu/10\); (17) only needs some positive value.

Thus the complete physical cap coefficient is

$$
\boxed{
\mathfrak C_N
=-\frac{L e^{i\pi/4}}{8\pi i\sqrt K}F_*
[1+O(K^{-1/2})].}
\tag{18}
$$

The uniform whole-cap action-gap claim remains false: the endpoints are precisely the leading term in (18). The strict gap is used only after those endpoint arcs have been retained.

## Strip stationary phase

The strip is uncorrected for every core and outlier angle in \(J\). Its projected coefficient is therefore the actual one-variable integral

$$
\mathfrak S_N=\int_\Gamma F(z)\frac{dz}{2\pi iz}
=-\frac{L F_*}{2\pi i}
\int_{-1}^1\cos^2(\pi Ku)
\exp\{\pi iKu^2+E_K(u)\}\,du.
\tag{19}
$$

Expand

$$
\cos^2(\pi Ku)=\frac12+\frac14e^{2\pi iKu}+\frac14e^{-2\pi iKu}.
\tag{20}
$$

The first term has an interior stationary point at \(u=0\). Each remaining term has a stationary point at one endpoint, \(u=-1\) or \(u=1\). Equation (7), applied to (6), fixes the endpoint phase exactly:

$$
e^{E_K(1)}=e^{E_K(-1)}=(-1)^K.
\tag{21}
$$

This cancels the factor \(e^{-\pi iK}\) from completing the square in the corresponding harmonic. All three stationary contributions therefore have the same phase. Uniform stationary phase, using the bounded derivatives in (6), gives weights \(1/2\) from the interior saddle and \(1/8\) from each endpoint:

$$
\int_{-1}^1\cos^2(\pi Ku)e^{\pi iKu^2+E_K(u)}\,du
=\frac{3e^{i\pi/4}}{4\sqrt K}+O(K^{-1}).
\tag{22}
$$

Consequently

$$
\boxed{
\mathfrak S_N
=-\frac{3L e^{i\pi/4}}{8\pi i\sqrt K}F_*
[1+O(K^{-1/2})].}
\tag{23}
$$

Adding (18) and (23) proves (1). In particular,

$$
\frac{\mathfrak C_N}{\mathfrak S_N}\longrightarrow\frac13,
\qquad
\frac{\mathfrak I_N}{\mathfrak S_N}\longrightarrow\frac43.
\tag{24}
$$

The cap is a definite leading correction to this conditional insertion. It neither vanishes nor cancels the strip contribution.

## Coherent core integration

The insertion theorem also gives a genuine growing-dimensional physical subcurrent, rather than only a fiber at a set of measure zero. Restrict each core angle to an interval of length \(\varepsilon_N=N^{-4}\) centered at \(\theta_j^*\), and leave the outlier angle unrestricted on the full circle. Apply the coupled representative to this parameter box.

The contact classification and its fixed potential gaps are stable under these perturbations. The scalar band locations can shift by their own narrow width, but their disjointness and all integrated bounds persist. The endpoint estimate is uniform because the nearest vector clearance there is \(c/K\).

For the strip contribution, one must also account for its moving vector zeros; a relative pointwise estimate at those zeros would be invalid. The required absolute estimate follows from the finite sine product. If the midpoint phases are perturbed by at most \(C\varepsilon_N\), the polynomial identity \(\prod_j(z-e^{2\pi is_j})=z^K+1\) and expansion in the root displacements imply, on \(|z|=1\),

$$
\left|\prod_j2\sin\pi(u-s_j-\eta_j)
-\prod_j2\sin\pi(u-s_j)\right|
\le CK^2\varepsilon_N,
\qquad u\in\mathbb R.
\tag{25}
$$

For example, a product with \(m\) roots omitted is a divided difference of \(z^K+1\) and is bounded by \(\binom Km\) on the unit circle; summing the displacement expansion bounds its change by \(e^{CK^2\varepsilon_N}-1\). The harmless phase prefactor in the sine product has change \(O(K\varepsilon_N)\). Squaring (25) and using the uniformly smooth factor in (6) gives an \(O(|F_*|K^2\varepsilon_N)\) strip-integral error, or relative \(O(K^{5/2}\varepsilon_N)\) compared with (23). The same polynomial estimate on a fixed complex strip, combined with endpoint transport, controls the cap endpoints. The core pair product itself changes relatively by \(1+O(N^3\varepsilon_N)\).

The resulting physical subcurrent, denoted \(\mathcal Q_N^{\mathrm{free}}\), therefore satisfies

$$
\boxed{
\int_{\mathcal Q_N^{\mathrm{free}}}\Omega_N
=\mathscr N_{N,\delta_N}\,\mathcal W_K(\mathbf w)F_*
\left(\frac{\varepsilon_N T_J}{2\pi i}\right)^K
\left[-\frac{L e^{i\pi/4}}{2\pi i\sqrt K}\right]
[1+O(K^{-1/2})].}
\tag{26}
$$

The outlier is unrestricted in angle, including the complete physical cap and its contact correction. The core box remains restricted. Using the established grid and outlier normalizations,

$$
\log|\mathcal W_K(\mathbf w)F_*|
=N^2\frac{3\beta}{2}+O(N\log N),
\tag{27}
$$

while the box volume and fugacity-only normalization have logarithmic cost \(O(N\log N)\). Thus (26) is nonzero for large \(N\), with quadratic rate \(3\beta/2\).

## Scope of the insertion

The new comparison is signed and includes an entire unrestricted outlier, not just endpoint boxes or pointwise cap values. It controls the physically incident contact and capture correction by a strict interior loss after the displaced core interaction has been included. It also fixes the relative coefficients of the strip, cap, and their sum.

The hypotheses still retain the explicit triangular core, or its small coherent neighborhood. An iteration would require control after many core coordinates become unrestricted, when several contacts can interact and the empirical core need not remain triangular. Nothing here supplies that uniform extension. Cancellation against other core configurations in the full gauge integral, and the full-source pressure itself, remain unresolved.
