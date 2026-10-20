# Signed Gaussian resummation at a cap endpoint

Date: 2026-10-20. For the explicit triangular core, the two short endpoint arcs of the physical cap have the same nonzero leading phase. Their complete one-outlier integral is an explicit Gaussian of size \(K^{-1/2}F_{K,N}(1)\), with relative error \(O(K^{-1/2})\). This uses the full pair kernel at the moving regulator \(\delta_N=\beta/N^2\). On these short arcs the coupled physical representative is exactly the product radial graph, so the calculation does not omit a contact correction there.

The cap interior, its capture grouping, and sectors with several cap variables are not evaluated. In particular, the endpoint result is not a lower bound for the complete physical index.

## Full kernel and core

Use the parameters and physical cap of [the full-source outlier potential](finite-beta-cap-outlier-potential.md):

$$
\beta=\frac{\pi}{\sqrt{15}},\qquad \gamma=\frac\pi5,\qquad
L=-\beta-i\gamma,\qquad p=e^L,\qquad
\nu=\frac{\sqrt{15}}4,
$$
$$
t=e^{-\delta_N+2i\gamma},\qquad
v=p e^{4i\gamma+\delta_N/2},\qquad tv^2=p^2,
\tag{1}
$$

and

$$
W(x)=\frac{\Gamma_e(tx;p,p)\Gamma_e(t/x;p,p)
\Gamma_e(vx;p,p)^2\Gamma_e(v/x;p,p)^2}
{\Gamma_e(x;p,p)\Gamma_e(1/x;p,p)}.
\tag{2}
$$

Let \(K\le N-1\), \(K\to\infty\), and set

$$
s_j=\frac{j+1/2}{K},\qquad
\epsilon_j=\left\lfloor\frac{(j+1)^2}{2K}\right\rfloor-
\left\lfloor\frac{j^2}{2K}\right\rfloor,\qquad
r_j=s_j-\epsilon_j,\qquad w_j=p^{r_j}.
\tag{3}
$$

The frozen-core one-outlier factor is

$$
F(z)=\prod_{j=0}^{K-1}W(z/w_j).
\tag{4}
$$

All estimates below are uniform in \(K\le N-1\). More generally they are uniform for any sufficiently small nonnegative regulator; no source-mode truncation is made.

## Exact multiplication and transport

Write \(\rho=p^{1/K}\), with the logarithm \(L/K\), and let \(F_0\) be (4) before the integer lifts in (3). The defining gamma product gives the exact identity

$$
\prod_{j=0}^{K-1}\Gamma_e(X\rho^j;p,p)=\Gamma_e(X;\rho,p).
\tag{5}
$$

Consequently

$$
F_0(z)=
\frac{\displaystyle\prod_{a\in\{t,v,v\}}
\Gamma_e(azp^{-1}\sqrt\rho;\rho,p)
\Gamma_e(a\sqrt\rho/z;\rho,p)}
{\Gamma_e(zp^{-1}\sqrt\rho;\rho,p)
\Gamma_e(\sqrt\rho/z;\rho,p)}.
\tag{6}
$$

The square roots here and below mean \(e^{L/(2K)}\) and \(e^{L/2}\). In particular, the complete vector product in \(F_0\) is

$$
\left(-\frac z{\sqrt p}\right)^K\theta(z\sqrt\rho;\rho)^2.
\tag{7}
$$

Define the full elliptic transport factor

$$
R(x)=-x\frac{\theta(tx;p)\theta(vx;p)^2}
{\theta(t/x;p)\theta(v/x;p)^2}.
\tag{8}
$$

As proved in [the triangular lift cycle](finite-beta-triangular-lift-cycle.md),

$$
W(px)=R(x)W(x),\qquad R(px)=R(x),\qquad
R(x^{-1})=R(x)^{-1},\qquad R(p^{1/2})=1.
\tag{9}
$$

The lifts must be retained:

$$
F(z)=F_0(z)\prod_j R(z\rho^{-j-1/2})^{\epsilon_j}.
\tag{10}
$$

Their multiplier is \(p\)-periodic, so both \(F\) and \(F_0\) have the same exact period transport,

$$
F(pz)=A_K(z)F(z),\qquad
A_K(z)=\prod_{j=0}^{K-1}R(z\rho^{j+1/2}).
\tag{11}
$$

Theta multiplication simplifies it to

$$
\boxed{
A_K(z)=z^{4K}
\frac{\theta(tz\sqrt\rho;\rho)\theta(vz\sqrt\rho;\rho)^2}
{\theta(t\sqrt\rho/z;\rho)\theta(v\sqrt\rho/z;\rho)^2}.}
\tag{12}
$$

Thus \(A_K(\rho z)=A_K(z)\) and \(A_K(1)=1\). Formula (12) is an actual finite-regulator identity. Replacing the triangular core by the unlifted gamma product (6) alone would change its endpoint asymptotic.

## Analytic quadratic factor

Choose a sufficiently small fixed \(\eta>0\). The full-kernel divisor calculation in [the outlier potential](finite-beta-cap-outlier-potential.md) gives a zero-free factorization on \(|\operatorname{Im}u|<\eta\),

$$
W(p^u)=(2\sin\pi u)^2 H(u),\qquad H(u)\ne0.
\tag{13}
$$

The chiral zero and pole rows stay a fixed positive distance from this strip as \(\delta_N\to0\). Integer transport extends the factorization along the whole real axis. Choose the holomorphic logarithm \(h=\log H\) on this simply connected strip. Evenness of \(W(p^u)\) and of \(\sin^2\pi u\) makes \(h\) even after its additive constant is fixed.

Set \(r(u)=h(u+1)-h(u)\). Then \(e^{r(u)}=R(p^u)\). The winding of \(R(p^u)\) along one real period is \(+1\), as established in the outlier-potential note, and remains so at the moving regulator. Therefore

$$
r(u+1)-r(u)=2\pi i,
\qquad
h(u+1)-2h(u)+h(u-1)=2\pi i.
\tag{14}
$$

These are identities of continued holomorphic logarithms, not identities of principal logarithms. In particular, the sign in (14) is fixed by the full-kernel winding.

The triangular convolution

$$
J(u)=\int_{-1}^1(1-|s|)h(u-s)\,ds
\tag{15}
$$

satisfies \(J''(u)=2\pi i\), by (14), and is even. Hence

$$
J(u)-J(0)=\pi i u^2.
\tag{16}
$$

The empirical distribution of the exponents (3) has cumulative discrepancy \(O(K^{-1})\) from \((1-|s|)\,ds\). Indeed, its lifted prefix count is exactly \(\lfloor j^2/(2K)\rfloor\); the unlifted count is its complement. Integration by parts against this discrepancy gives, uniformly on a smaller fixed strip and a fixed bounded real interval,

$$
\sum_j h(u-r_j)=KJ(u)+Q_K(u),\qquad
|Q_K(u)|+|Q_K'(u)|\le C.
\tag{17}
$$

The constants are uniform in the physical regulator. This also follows for higher derivatives on smaller domains by Cauchy's estimate.

The integer lifts disappear from the vector sine product, which is exact:

$$
\prod_j(2\sin\pi(u-r_j))^2=4\cos^2(\pi K u).
\tag{18}
$$

Combining (13), (16), and (17) proves the local signed factorization

$$
\boxed{
\frac{F(p^u)}{F(1)}
=\cos^2(\pi K u)
\exp\{\pi iK u^2+E_K(u)\},
\qquad E_K(0)=0,\quad |E_K'(u)|\le C.}
\tag{19}
$$

In particular, \(F(1)\ne0\). The bounded analytic error in (19) retains the actual discrete lift assignment; replacing it by a density only after taking an absolute value would not establish this formula.

## Exponential accuracy of period transport

Evenness of \(h\) gives \(r(-u-1)=-r(u)\). Thus

$$
r(u)=2\pi i u+\pi i+P(u),\qquad
P(u+1)=P(u),\qquad \int_0^1P(u)\,du=0.
\tag{20}
$$

The analytic periodic function \(P\) has exponentially decaying Fourier coefficients, uniformly in \(\delta_N\). Midpoint sampling in (11) keeps only nonzero Fourier modes divisible by \(K\); the affine part exponentiates exactly to \(e^{2\pi iK u}\). On any sufficiently small fixed closed substrip,

$$
\boxed{
A_K(p^u)=e^{2\pi iK u}\,[1+O(Ke^{-cK})].}
\tag{21}
$$

The estimate also holds after any fixed number of derivatives, with polynomial factors in \(K\). Besides the exact roots \(A_K(p^{j/K})=1\), it fixes the local phase of the transport needed at both cap endpoints.

## Endpoint integral

Let

$$
a=\frac7{20},\qquad d=a+i\nu.
\tag{22}
$$

The cap logarithm is \(u(\lambda)=-1-d\lambda\), \(0\le\lambda\le5\). Its two endpoint arcs of a fixed sufficiently short length \(\lambda_0>0\) are

$$
D_-:\ z=p^{-1-d\lambda},\quad 0\le\lambda\le\lambda_0,
$$
$$
D_+:\ z=p^{1+d\tau},\quad \lambda_0\ge\tau\ge0.
\tag{23}
$$

The second formula uses the logarithmic period \(2\pi i/L\); both orientations in (23) are inherited from the cap \(p^{-1}\to p\). Choose \(\lambda_0<1/4\) small enough for (19) and (21) to apply to \(u=\pm d\lambda\).

Transport by \(p^{\mp1}\) cancels the growing vector harmonic. Equations (19) and (21) give

$$
\frac{F(p^{-1-d\lambda})}{F(1)}
=\frac{(1+e^{2\pi iKd\lambda})^2}{4}
\exp\{\pi iKd^2\lambda^2+E_K(-d\lambda)\}
[1+O(Ke^{-cK})],
\tag{24}
$$

and the same formula at \(p^{1+d\lambda}\), with \(E_K(d\lambda)\). Here

$$
\operatorname{Re}(\pi i d^2)=-2\pi a\nu<0,
\qquad |e^{2\pi iKd\lambda}|=e^{-2\pi\nu K\lambda}.
\tag{25}
$$

Thus the two extra harmonics in (24) have integrals \(O(K^{-1})\). The error \(E_K(\pm d\lambda)=O(\lambda)\) likewise contributes \(O(K^{-1})\). The main Gaussian has the unambiguous value

$$
\int_0^\infty e^{\pi iKd^2\lambda^2}\,d\lambda
=\frac{e^{i\pi/4}}{2d\sqrt K}.
\tag{26}
$$

Since \(dz/z=-Ld\,d\lambda\) at the first endpoint, and reversing \(\tau\) gives the same factor at the second, the actual signed integrals are

$$
\boxed{
\int_{D_-}F(z)\frac{dz}{2\pi iz}
=\int_{D_+}F(z)\frac{dz}{2\pi iz}
+O\!\left(\frac{|F(1)|}{K}\right)
=-\frac{L e^{i\pi/4}}{16\pi i\sqrt K}F(1)
\,[1+O(K^{-1/2})].}
\tag{27}
$$

The equality between the two integrals in (27) means equality of their leading terms, with the displayed additive error. In particular their sum is

$$
\boxed{
\int_{D_-+D_+}F(z)\frac{dz}{2\pi iz}
=-\frac{L e^{i\pi/4}}{8\pi i\sqrt K}F(1)
\,[1+O(K^{-1/2})].}
\tag{28}
$$

The two endpoints do not cancel at leading order. The cap slope \(d\) cancels between the tangent and the Gaussian integral; its role is to place the arc in the decaying sector.

## Physical incidence

The endpoint arcs in (23), against a core anywhere in the strip \(J=[-\gamma,\gamma]\), require no coupled correction when \(\lambda_0\) is sufficiently small and the contact parameter is sufficiently large. This is stronger than checking separated lattice angles.

At the first endpoint write the cap angle as \(\theta_o=\gamma+\alpha\), with \(0\le\alpha\le8\gamma\lambda_0/5\). Its height is \(h_o=\beta-\beta\alpha/(4\gamma)\). A strip point of angle \(\theta_c\) has height \(h_c=\beta\theta_c/\gamma\). The possible selected negative contact phases for \(\theta_c-\theta_o\) are \(-\gamma\) and \(-2\gamma\). At these phases,

$$
h_c-h_o=-\beta+\frac{5\beta\alpha}{4\gamma}
\quad\text{or}\quad
-2\beta+\frac{5\beta\alpha}{4\gamma},
\tag{29}
$$

both strictly negative for the chosen \(\lambda_0\). The opposite ordered angle difference remains a fixed distance from every selected negative phase. Heights are uniformly Lipschitz in the angle, so the exact-contact inequalities extend to all angles once the coefficient of angular distance in the contact cost is sufficiently large. All core-core inequalities already hold on the strip. The original heights therefore obey every directed edge constraint; summing along paths shows that the empty path realizes the coupled height minimum.

At the second endpoint the same calculation applies with the order reversed: at the possible negative contact phases the cap point is strictly lower than the strip point. Thus the shortest-path correction also vanishes there. The choice \(C_N\asymp N^4\) in the established physical representative certainly suffices. No pole is crossed and no capture residue is omitted in (27)–(28).

For \(K=N-1\), one may also integrate the core angles over the same \(N^{-4}\)-sized coherent box used in the existing patch construction. The full-kernel logarithmic derivative is \(O(N)\) at the relevant vector clearances, so all core and outlier perturbations change the integrand relatively by \(1+O(N^{-1})\). The logarithmic core tangent is \(T_J=-L/\gamma\). With \(\varepsilon_N=N^{-4}\), the union of these two physical cap subcurrents has signed integral

$$
\mathscr N_{N,\delta_N}\,\mathcal W_{K,\delta_N}(\mathbf w)F(1)
\left(\frac{\varepsilon_N T_J}{2\pi i}\right)^K
\left[-\frac{L e^{i\pi/4}}{8\pi i\sqrt K}\right]
[1+O(K^{-1/2})].
\tag{30}
$$

The core lift alignment and the outlier estimate give \(\log|\mathcal W_K(\mathbf w)F(1)|=N^2(3\beta/2)+O(N\log N)\). Thus (30) is another nonzero physical cap subcurrent at the proposed quadratic rate, now resolving the complete \(N^{-1/2}\) Gaussian endpoint layer and its relative phase at both ends. It still does not control cancellation with the rest of the cycle.

## Exact residue identity and remaining term

The same transport gives a useful exact identity for a closed admissible one-variable contour. Define

$$
G(z)=\frac{F(z)}{1-A_K(z)}.
\tag{31}
$$

Because \(A_K(pz)=A_K(z)\), one has \(G(z)-G(pz)=F(z)\). Hence

$$
\oint_C F(z)\frac{dz}{2\pi iz}
=\oint_{C-pC}G(z)\frac{dz}{2\pi iz}.
\tag{32}
$$

If the interpolating annulus is taken with the appropriate indentations, its right side is the signed sum of all enclosed residues of \(G(z)dz/z\). Those include the physical capture poles and the zeros of \(1-A_K\); neither family may be discarded. The central Bethe root at \(z=1\) is simple for large \(K\), with

$$
\operatorname*{Res}_{z=1}G(z)\frac{dz}{z}
=-\frac{L}{2\pi iK}F(1)[1+O(K^2e^{-cK})].
\tag{33}
$$

Thus (12), (19), and (32) retain both the exact finite-core transport and the contour bookkeeping. The endpoint theorem evaluates a genuine physical part of that bookkeeping. It does not yet sum the interior capture residues or establish a signed rank recursion for several outliers.
