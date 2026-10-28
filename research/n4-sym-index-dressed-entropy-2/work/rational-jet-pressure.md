# Regulated rational cycle and complete boundary source

Date: 2026-10-28. Seventh analytic batch. Status: a completed physical Gaussian resummation for the relative root-cycle boundary, an all-phase root-cycle source cover, and a precise obstruction to an unnormalized boundary majorant. The original canonical coefficient has not been bounded by this resummation, so no quarter-root index-pressure theorem or entropy counterexample is claimed. The full entry was reread; the Markdown style skill was applied. No numerical scan, independent review, shared-report edit, or commit was performed.

## Result

Fix a primitive root \(\zeta_d\), with \(d\ge2\), and retain the full physical source

\[
x=\zeta_d e^{-\delta+i\eta},\qquad
|u|=|v|=|p|=t,\qquad q=xuv/p,
\quad \delta\ge0,
\]
\[
g_m=(1-x^m)h_m,
\qquad
h_m=1-\frac{(1-u^m)(1-v^m)}{(1-p^m)(1-q^m)}.
\tag{1}
\]

The [exact Hardy-cycle identity](root-cycle-boundary.md) has a relative boundary determinant whose natural analytic \(1/d\) root is

\[
\boxed{
\mathcal C_d(x;\xi)
=\exp\left[\sum_{m\ge1}a_{d,m}(x)|\xi_m|^2\right],
\qquad
a_{d,m}(x)=b_{d,m}(x)h_m(x),
\quad
b_{d,m}(x)=1-\frac1d\sum_{j=0}^{d-1}x^{-jm}.}
\tag{2}
\]

Here the \(\xi_m\) are independent standard circular complex Gaussians. The root in (2) is specified by the displayed quadratic exponential, normalized to one at zero field; it is not an arbitrary principal root of a determinant.

For both \(t=2/9\) and \(t=1/4\), there is an explicit fixed neighborhood \(\delta+|\eta|\le\varepsilon_{d,t}>0\) on which the complete Gaussian average is

\[
\boxed{
\mathbb E\,\mathcal C_d(x;\xi)
=\prod_{m\ge1}\frac1{1-a_{d,m}(x)}.}
\tag{3}
\]

Both the product and the absolute Gaussian integral are bounded uniformly over every transverse phase. A uniform \(L^p\) bound holds for one \(p>1\). Every physical mode is included, and the product is taken after the signed quadratic source has been retained.

At the root, (3) has the explicit quotient form

\[
\boxed{
\mathbb E\,\mathcal C_d(\zeta_d;\xi)
=\prod_{d\nmid m}
\frac{(1-p^m)(1-q^m)}{(1-u^m)(1-v^m)}
=\frac{F(p)F(q)F(u^d)F(v^d)}
{F(u)F(v)F(p^d)F(q^d)},}
\tag{4}
\]
\[
F(z)=\prod_{m\ge1}(1-z^m),\qquad q=\zeta_duv/p.
\]

The orbital bulk has a separate completed estimate in [root-cycle-bulk.md](root-cycle-bulk.md). Combining it with the \(L^p\) margin in (3) proves that the natural rooted boundary factor together with any fixed linear exponential of that bulk field has zero quadratic Gaussian pressure on every shrinking fixed-denominator root arc. More strongly, a direct Dirichlet choice with \(d\le\lceil\delta^{-1/3}\rceil\) makes this source estimate uniform over the entire scalar circle. At \(\delta_N=1/\log N\), only cycle lengths \(d=O((\log N)^{1/3})\) are needed, and the normalized Gaussian logarithm is \(O_t((\log N)^{-1/3})\).

The unresolved step is to dominate the actual single canonical Fredholm coefficient by this controlled source expression. The scalar identity that produces a \(d\)-cycle controls a product of \(d\) rotated grand determinants. It does not itself control one coefficient of one factor. The last section records the exact distinction.

## Completed boundary identity

Let \(T\) denote the Hardy Toeplitz operator and \(D_xe_j=x^je_j\), \(j\ge0\). In the symmetric physical Gaussian representation,

\[
V(z)=\sum_{m\ge1}\sqrt{g_m/m}
\left(\xi_mz^m+\overline{\xi_m}z^{-m}\right),
\qquad K=D_xT(e^V).
\tag{5}
\]

The same square root multiplies the two Fourier fields. Thus
\(mV_mV_{-m}=g_m|\xi_m|^2\), with the actual complex covariance.

Define the negatively shifted orbital factors

\[
a_j(z)=e^{V(x^{-j}z)},\qquad
A_d=\prod_{j=0}^{d-1}a_j,\qquad
P_d=T(a_{d-1})\cdots T(a_0).
\]

The companion proves the full identities

\[
K^d=D_x^dP_d,
\qquad P_d=T(A_d)+B_d,
\tag{6}
\]
\[
\det[T(A_d)^{-1}P_d]
=\exp\left[-\sum_{m\ge1}mV_mV_{-m}
\Phi_d(x^{-m})\right],
\quad
\Phi_d(z)=\sum_{\ell=1}^{d-1}(d-\ell)z^\ell.
\tag{7}
\]

The boundary \(B_d\) is a completed sum of Hankel contractions, not a first-order boundary approximation. The relative determinant is nonzero at every field size. The triangular factorization of \(T(A_d)\) also makes its inverse well defined.

The elementary polynomial identity

\[
-\frac{1-y}{d}\Phi_d(y^{-1})
=1-\frac1d\sum_{j=0}^{d-1}y^{-j}
\tag{8}
\]

turns (7) into (2). In particular, no division by a small \(1-x^m\) remains in the physical quadratic coefficient.

The full Gaussian field belongs almost surely to every analytic Wiener space with width less than \(\tfrac12\log(1/t)\). Taking

\[
0\le\delta\le\delta_{d,t}:=
\frac{\log(1/t)}{4(d-1)}
\tag{9}
\]

leaves a common positive analytic width for every shifted field in (6). The operator identity therefore applies to the whole Gaussian field. It does not require a mode cutoff before (7).

## Uniform physical accretivity

For \(0\le s\le1/4\), define

\[
\kappa(s)=
\left(\frac{1-s}{1+s}\right)^2
\left(1-8s^2+8s^4\right).
\tag{10}
\]

If \(|u|,|v|,|p|,|q|\le s\), then

\[
\boxed{
\operatorname{Re}\frac{(1-u)(1-v)}{(1-p)(1-q)}
\ge\kappa(s)>0.}
\tag{11}
\]

Indeed \(|\arg(1-z)|\le\arcsin s\) for \(|z|\le s\), while the quotient modulus is at least \(((1-s)/(1+s))^2\). Its argument has modulus at most \(4\arcsin s<\pi/2\), and
\(\cos(4\arcsin s)=1-8s^2+8s^4\). Both positive factors in (10) decrease on the stated interval. Consequently

\[
\operatorname{Re}(1-h_m(x))\ge\kappa(t^m)\ge\kappa(t),
\tag{12}
\]

uniformly over all phases and all \(|x|\le1\). In particular,

\[
\kappa(2/9)=\frac{200753}{793881},
\qquad
\kappa(1/4)=\frac{153}{800}.
\tag{13}
\]

This is a signed quadratic estimate. It does not replace \(h_m\) by its modulus.

The complete product of inverse lower bounds is finite. A convenient explicit estimate for \(t\le1/4\) is

\[
\boxed{
\prod_{m\ge1}\kappa(t^m)^{-1}
\le\exp\left[\frac{124}{15}\frac{t}{1-t}\right].}
\tag{14}
\]

To see this, for \(0\le s\le1/4\),

\[
-\log\kappa(s)
\le\frac{4s}{1-s^2}+\frac{8s^2}{1-8s^2}
\le\frac{64}{15}s+16s^2
\le\frac{124}{15}s.
\]

Sum over the complete geometric sequence \(s=t^m\).

## Uniform root neighborhood

The following constants give one explicit neighborhood; their size has not been optimized. Put

\[
H_t=\frac6{(1-t)^2},\qquad
J_t=\frac{(1+t)^2}{(1-t)^3},\qquad
\kappa_t=\kappa(t),
\]
\[
C_{d,t}=
\frac{H_t(d-1)}2\frac{\sqrt t}{(1-\sqrt t)^2}
+J_t\frac{t}{(1-t)^2},
\qquad
\varepsilon_{d,t}=
\min\left\{\delta_{d,t},\frac{\kappa_t}{2C_{d,t}}\right\}.
\tag{15}
\]

Write \(\varepsilon=\delta+|\eta|\le\varepsilon_{d,t}\). At the root, denote the coefficient in (2) by \(a^0_{d,m}\). Then

\[
b_{d,m}(\zeta_d)=
\begin{cases}1,&d\nmid m,\\0,&d\mid m,\end{cases}
\qquad
\boxed{
\sum_{m\ge1}|a_{d,m}(x)-a^0_{d,m}|
\le C_{d,t}\varepsilon.}
\tag{16}
\]

For completeness, the physical source has the uniform bounds

\[
|h_m(x)|\le H_tt^m,
\qquad
|h_m(x)-h_m(\zeta_d)|\le J_t m\varepsilon t^m.
\tag{17}
\]

The first follows by expanding the two numerator products in \(1-K_m\). For the second, the only moving transverse fugacity is \(q=xuv/p\); subtracting its two denominators gives

\[
|h_m(x)-h_m(\zeta_d)|
\le\frac{(1+t^m)^2t^m}{(1-t^m)^3}
|x^m-\zeta_d^m|,
\qquad |x^m-\zeta_d^m|\le m\varepsilon.
\]

Also,

\[
|b_{d,m}(x)-b_{d,m}(\zeta_d)|
\le\frac{d-1}{2}m\varepsilon e^{(d-1)m\delta}.
\tag{18}
\]

Multiplying (18) by the first bound in (17), adding the second bound in (17), and summing \(mT^m=T/(1-T)^2\) proves (16). The radial restriction (9) gives
\(te^{(d-1)\delta}\le t^{3/4}\le\sqrt t\), which explains the uniform constant in (15).

Equations (12) and (16) now give the complete quadratic margin

\[
\boxed{
1-\operatorname{Re}a_{d,m}(x)\ge\kappa_t/2
\qquad(m\ge1).}
\tag{19}
\]

The coefficients are also summable uniformly. Thus the infinite quadratic exponential in (2) exists almost surely and in \(L^1\), and independent Gaussian integration proves (3). There is no interchange of a divergent absolute series.

More explicitly, putting \(\nu_m=1-\operatorname{Re}a_{d,m}(x)\), one has

\[
\mathbb E|\mathcal C_d(x;\xi)|
=\prod_m\nu_m^{-1}
\le\exp\left[
\frac{124}{15}\frac{t}{1-t}
+\frac{2C_{d,t}\varepsilon}{\kappa_t}
\right].
\tag{20}
\]

At the root the corresponding denominator is either one or
\(\operatorname{Re}(1-h_m)\ge\kappa(t^m)\). Its perturbation has total absolute size at most \(C_{d,t}\varepsilon\). Since every root denominator is at least \(\kappa_t\), the elementary inequality \(-\log(1-z)\le2z\) for \(0\le z\le1/2\) proves (20).

Take

\[
p_{d,t}=1+\kappa_t/4>1.
\tag{21}
\]

Equation (19) implies
\(1-p_{d,t}\operatorname{Re}a_{d,m}\ge\kappa_t/4\), and summability proves

\[
\boxed{\sup\mathbb E|\mathcal C_d|^{p_{d,t}}<\infty.}
\tag{22}
\]

The supremum includes the entire neighborhood (15) and the full transverse torus. For example, an explicit finite upper bound follows from

\[
\log\mathbb E|\mathcal C_d|^{p_{d,t}}
\le\frac{4p_{d,t}}{\kappa_t}
\left(\frac{H_tt}{1-t}+\frac{\kappa_t}{2}\right).
\]

For an upper majorant, the negative quadratic coefficients may be removed without losing the Gaussian margin. Define

\[
\boxed{
\mathcal C_d^+(x;\xi)
=\exp\left[\sum_{m\ge1}
[\operatorname{Re}a_{d,m}(x)]_+|\xi_m|^2\right]
\ge|\mathcal C_d(x;\xi)|.}
\tag{22a}
\]

The same explicit bound proves \(\sup\mathbb E(\mathcal C_d^+)^{p_{d,t}}<\infty\), because \(1-p_{d,t}[\operatorname{Re}a_{d,m}]_+\ge\kappa_t/4\) and the positive coefficients are summable. Thus a prospective canonical upper bound need not claim the negative quadratic decay present in \(|\mathcal C_d|\). The signed product (3) belongs to \(\mathcal C_d\); the larger expression (22a) is used only as an upper comparison target.

The complementary [canonical-source calculation](../tmp/quarter-root-canonical.md), equations (24)–(27), supplies a still more generous directional envelope. With

\[
v(z)=\frac{|z|+\operatorname{Re}z}{2},
\]

it proves, uniformly on the complete physical torus for \(t\le1/4\),

\[
v(h_m)<\frac{31}{32},\qquad
\prod_{m\ge1}(1-v(h_m))^{-1}
\le32e^{128/129}.
\tag{22b}
\]

The function \(v\) is one-Lipschitz. Thus (16), after decreasing the neighborhood so that \(C_{d,t}\varepsilon\le1/64\), gives

\[
v(a_{d,m})\le\frac{63}{64},\qquad
\mathcal M_d:=\exp\left[\sum_m v(a_{d,m})|\xi_m|^2\right]
\ge\mathcal C_d^+\ge|\mathcal C_d|,
\]
\[
\boxed{
\mathbb E\mathcal M_d\le32e^{1+128/129},
\qquad
\sup\mathbb E\mathcal M_d^{127/126}<\infty.}
\tag{22c}
\]

For the first bound, compare the Gaussian denominator product with its root value, using the root precision at least \(1/32\) and total coefficient perturbation at most \(1/64\). For the second, \((127/126)(63/64)=127/128\) leaves precision at least \(1/128\), and the coefficients remain summable. All constants can be chosen uniformly in growing \(d\) under the condition \(c_t^{\partial}d\varepsilon\le1/64\) below. This envelope allows positive modulus growth from a complex source even when its real part is nonpositive; no canonical estimate by this envelope is assumed.

Finally, at the root only the nonresonant coefficients remain in (3). Replacing \(1-h_m\) by its physical product in (1) gives (4), including its signed value and every transverse mode.

## Combination with the complete orbital bulk

Let \(Y_d\) be the full centered-orbit Gaussian Wiener majorant from [root-cycle-bulk.md](root-cycle-bulk.md). That derivation retains resonant and nonresonant modes separately and proves, for a deterministic scale \(B_d\),

\[
\mathbb E\exp\left(\frac{Y_d^2}{8B_d^2}\right)\le e,
\qquad
B_d\longrightarrow0
\quad\text{as }\delta+|\eta|\longrightarrow0,
\tag{23}
\]

for fixed \(d,t\) and a fixed allowed analytic width. In particular, (23) is valid with \(N\delta_N\to\infty\). The exact resonant covariance after compression is based on scalar \(x^{d^2}\), with coarse physical activity tending to \(h_{dk}\); it is not obtained by dropping resonant modes.

Set \(p=p_{d,t}\) and \(q=p/(p-1)\). For every fixed \(c\ge0\), Hölder and the elementary inequality
\(\lambda Y\le Y^2/(8B^2)+2\lambda^2B^2\) give

\[
\boxed{
\mathbb E\left[\mathcal C_d^+e^{cNY_d}\right]
\le C_{d,t}^{\rm G}
\exp(2q c^2N^2B_d^2),}
\tag{24}
\]

where \(C_{d,t}^{\rm G}\) is finite and independent of rank and all physical phases. This completes the Gaussian source tail for this particular rooted boundary-and-bulk expression. Along every shrinking root arc,

\[
\limsup_N\frac1{N^2}
\log\mathbb E\left[\mathcal C_d^+e^{cNY_d}\right]\le0.
\tag{25}
\]

This result is not yet an estimate of the original index. It specifies a fully summable source expression to which an actual canonical bound may be compared.

There is also an explicit budget for an additional Gaussian norm. If
\(Y=2\sum_m\beta_m|\xi_m|\), \(\beta_m\ge0\), and
\(B_\nu=\sum_m\beta_m/\sqrt{\nu_m}<\infty\), then

\[
\mathbb E\left[|\mathcal C_d|
\exp\left(\frac{Y^2}{8B_\nu^2}\right)\right]
\le e\prod_m\nu_m^{-1}.
\tag{26}
\]

Indeed, weighting the Gaussian law by \(|\mathcal C_d|\) changes its independent precisions to \(\nu_m\). Rescaling each field, followed by the same weighted Cauchy–Schwarz estimate as in (23), proves (26). A proposed canonical remainder with an extra quadratic cost must fit such a positive precision budget; an unspecified \(e^{CY^2}\) estimate does not suffice.

The same assertion holds with \(\mathcal C_d^+\) and \(\nu_m^+=1-[\operatorname{Re}a_{d,m}]_+\) in place of \(|\mathcal C_d|\) and \(\nu_m\). These clipped precisions still have the uniform lower bound \(\kappa_t/2\).

## Complete scalar-circle source cover

The preceding Gaussian estimates can be made uniform in a growing root denominator. Define

\[
c_t^{\partial}=
\frac{H_t}{2}\frac{\sqrt t}{(1-\sqrt t)^2}
+J_t\frac{t}{(1-t)^2},
\qquad
\omega_t=\min\left\{
\frac14\log(1/t),\frac{\kappa_t}{2c_t^{\partial}}
\right\}.
\tag{26a}
\]

For every \(d\ge2\), the constant in (15) satisfies
\(C_{d,t}\le c_t^{\partial}d\). Hence all bounds (19)–(22) hold with constants independent of \(d\) whenever

\[
d(\delta+|\eta|)\le\omega_t.
\tag{26b}
\]

The radial part of (26b) also implies the common analytic-width condition (9). For \(d=1\), the boundary is absent and \(\mathcal C_1=1\), so the same uniform Gaussian conclusions are automatic.

Now let \(\delta\downarrow0\), put

\[
Q=\left\lceil\delta^{-1/3}\right\rceil,
\qquad x=e^{-\delta+i\theta},
\tag{26c}
\]

and apply Dirichlet approximation to each scalar phase. There is a reduced rational phase with denominator \(1\le d\le Q\) such that

\[
x=\zeta_de^{-\delta+i\eta},\qquad
|\eta|\le\frac{2\pi}{dQ}.
\]

Consequently

\[
d(\delta+|\eta|)
\le Q\delta+\frac{2\pi}{Q}
=O(\delta^{1/3}),
\tag{26d}
\]

uniformly over the entire scalar circle. Equation (26b) eventually holds for every selected root.

The completed orbital bounds in [root-cycle-bulk.md](root-cycle-bulk.md) are uniform for this same choice. In a fixed strict analytic annulus, they give

\[
B_{\rm res}^2\le C_t(\delta+Q^{-1}),
\]
\[
B_{\rm nr}^2
\le C_t\left[
Q^3\delta^2+Q^{-1}
+Q^2\exp\left(-\frac{c_t}{Q\delta+Q^{-1}}\right)
\right].
\tag{26e}
\]

Here the positive constants depend only on the fixed transverse radius and annulus. The resonant bound uses the bounded quantities
\(d^2T^d/(1-T^{d/2})^2\) and \(dT^d/(1-T^{d/2})^2\), with \(T<1\). For the nonresonant head,
\(d^3(\delta+2\pi/(dQ))^2\le C(Q^3\delta^2+Q^{-1})\). Its complete geometric tail starts at a mode of order \(1/[d(\delta+|\eta|)]\), proving the final term in (26e). The \(d=1\) case consists only of the resonant estimate.

In particular, the full Gaussian Wiener scale obeys

\[
\boxed{\sup_{\theta,\,\boldsymbol\theta_\perp}B_d^2
\le C_t\delta^{1/3}.}
\tag{26f}
\]

These bounds apply to the negative orbital convention in (6). If the bulk is first written with positive shifts, then
\(A_d^-(z)=A_d^+(x^{-(d-1)}z)\). Centering the negative orbit by \(z=x^{(d-1)/2}z_0\) gives the same balanced Fourier coefficients as the positive orbit. The two original unit circles lie at opposite radii in the same symmetric annulus, so no Hardy similarity or contour replacement is needed for (26f).

Combining (22), (24), and (26f) proves the complete scalar-circle source estimate

\[
\boxed{
\sup_{\theta,\,\boldsymbol\theta_\perp}
\mathbb E\left[\mathcal C_{d(\theta)}^+(x;\xi)
e^{cNY_{d(\theta)}}\right]
\le K_t\exp(K_{t,c}N^2\delta^{1/3})}
\tag{26g}
\]

for every fixed \(c\ge0\) and all sufficiently small \(\delta\). The constants are independent of rank and of the selected denominator. The supremum is outside the Gaussian expectation; an expectation of a phase supremum is not asserted.

For the legal Cauchy choice \(\delta_N=1/\log N\), equation (26g) has zero upper quadratic pressure, uniformly over all four physical phases, with
\(d\le\lceil(\log N)^{1/3}\rceil\). Thus the arithmetic cover and the full source integrability are completed for this intermediate cycle expression. The missing comparison to the actual canonical coefficient remains exactly the one described below; (26g) is not an original-index bound.

The stronger directional envelope in (22c) has the same complete-circle conclusion. The Dirichlet bound (26d) eventually ensures its smaller perturbation allowance. Hölder with exponents \(127/126\) and \(127\), followed by (23) and (26f), gives

\[
\boxed{
\sup_{\theta,\,\boldsymbol\theta_\perp}
\mathbb E\left[\mathcal M_{d(\theta)}e^{cNY_{d(\theta)}}\right]
\le\widetilde K_t
\exp(\widetilde K_{t,c}N^2\delta^{1/3}).}
\tag{26h}
\]

Thus the source completion also supports a prospective canonical comparison with the larger half-variance quadratic cost. It does not rely on pointwise negative-quadratic decay of the original relative determinant.

## Physical failure of the unrooted majorant

The \(1/d\) normalization cannot be discarded before Gaussian averaging. At the actual physical point

\[
d=4,\qquad x=i,\qquad
u=v=p=t=2/9,\qquad q=it,
\]
\[
h_1=1-\frac{1-t}{1-it}=\frac{22-14i}{85},
\qquad 4\operatorname{Re}h_1=\frac{88}{85}>1.
\tag{27}
\]

The unrooted relative determinant equals \(\mathcal C_4^4\). Its absolute Gaussian expectation diverges already in the first field:

\[
\boxed{
\mathbb E\left|
\det[T(A_4)^{-1}P_4]\right|=\infty.}
\tag{28}
\]

The strict inequality in (27) persists for all sufficiently small inward radial and angular perturbations of this physical point, because \(4\operatorname{Re}(b_{4,1}(x)h_1(x))\) is continuous. Thus (28) also obstructs an unrooted absolute-boundary majorant on actual regulated quarter-root arcs, not only on the endpoint circle.

At every finite rank, the original canonical Gaussian integral is nevertheless convergent: its completed coefficient grows at most exponentially linearly in the field norm. The divergence in (28) is introduced by the proposed intermediate majorant. It is not a positive pressure lower bound, and it does not obstruct (3), (20), or a correctly normalized canonical method.

## Regulator and source-jet scale

For a direct one-sided coefficient bound one may choose any

\[
|x|=e^{-\delta_N},\qquad \delta_N\to0.
\tag{29}
\]

If \(a_1/N^2\) stays in a fixed compact set, the scalar inverse-monomial cost divided by \(N^2\) is \(\delta_Na_1/N^2\to0\). Thus, with \(\beta=-\log t\), a complete full-phase estimate on (29) would imply

\[
s_+(\alpha)
\le\beta(\alpha_2+\alpha_3+\alpha_4)
+\limsup_N\frac1{N^2}\log(1+M_N(e^{-\delta_N};t)).
\tag{30}
\]

This is a new-torus Cauchy upper test, not a claim that the old torus pressure is unchanged. Choices such as \(\delta_N=N^{-1/2}\) or \(1/\log N\) are legal in (30), and make \(|x|^N\to0\).

The exact-center rank collapse and this stronger inward regime have different source amplitudes even at first marked degree. In the scalar Hall–Littlewood source trace, with a degree marker \(z\), the exact first block is

\[
\operatorname{Tr}(C_NT_{z^mh_m})
=1+(1-x^N)h_1z+O(z^2).
\tag{31}
\]

For ranks divisible by \(d\) and a radial approach to \(\zeta_d\), its first coefficient tends to zero if \(N\delta_N\to0\), to \((1-e^{-L})h_1(\zeta_d)\) if \(N\delta_N\to L\in(0,\infty)\), and to \(h_1(\zeta_d)\) if \(N\delta_N\to\infty\). Restoring the marked physical SU factor gives

\[
P_N(z)=1+(x-x^N)h_1z+O(z^2).
\tag{32}
\]

These are exact finite-degree identities, not an interchange of the infinite source sum and a rank limit. They show why the exact root-center amplitude cannot be imported into the slowly inward regime. A pressure theorem could still hold in both regimes with different bounded amplitudes.

## Remaining canonical factor

For \(|x|<1\), \(K\) in (5) is trace class. If \(\omega_d\) is a primitive \(d\)-th root, the exact determinant identity is

\[
\boxed{
\prod_{a=0}^{d-1}\det(I+\omega_d^a sK)
=\det[I-(-s)^dK^d].}
\tag{33}
\]

Its proof is the finite polynomial identity for commuting copies of \(K\), followed by the trace-class determinant limit. Equation (33) controls a product of rotated grand determinants. It supplies neither an upper bound for one factor nor an upper bound for the coefficient \([s^N]\det(I+sK)\) after Gaussian averaging.

Moreover, writing \(P_d=T(A_d)+B_d\) in the right side of (33) introduces a weighted boundary factor

\[
\det\left[I+z(I+zD_x^dT(A_d))^{-1}D_x^dB_d\right]
\tag{34}
\]

where \(z=-(-s)^d\), whenever the displayed resolvent exists. Its exact relative unweighted limit is not a substitute for the resolvent and the canonical coefficient. Equations (3) and (24) only evaluate the particular relative determinant (7) with its natural \(1/d\) normalization. They do not remove (34).

The completed boundary estimate supplies arbitrary-field nuclear and singular-value bounds, and explicit physical-mode and boundary-depth tails. The completed bulk estimate makes the orbital Gaussian variance small. The present note evaluates the full rooted boundary source, proves its uniform integrability, and shows that an unrooted absolute alternative fails at a physical point. What remains is a canonical inequality whose residual field dependence fits (19), (24), or (26), uniformly over the required quarter-root arc and all transverse phases.

Until that inequality is obtained, the full-phase pressure tolerances \(191/62500\) at \(t=2/9\) and \(27/1000\) at \(t=1/4\) are not met. No rational-phase cover or interior entropy counterexample follows from the present source resummation alone.
