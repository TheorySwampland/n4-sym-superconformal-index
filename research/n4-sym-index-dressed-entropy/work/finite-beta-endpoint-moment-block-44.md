# Complete endpoint equation in a weighted moment space

Date: 2026-10-25. Batch 44. The complete physical conditional equation near the triangular endpoint can be written as a closed linear Fredholm block for the integer periodic moments, their lifted moments, and the first-mode outer residual. The density is reconstructed by the exact bare Cauchy inverse on the regularized two-wrap cut. This formulation permits the shrinking endpoint layer; it does not impose a fixed analytic norm on the density.

The scalar part gives an explicit exclusion. In the regular two-wrap soft-edge class described below, if the weighted modular moment norm is at most \(1/8\), no nonzero endpoint parameter \(0<|d|\le1/20\) can be a complete physical continuum saddle. Along any conditional family whose modular moments approach the triangular values, the outer residual has the universal leading term

\[
R(d)=-\frac{d}{4(1-\cos b_v)}+o(d).
\tag{1}
\]

The existence and uniform inverse bound of the corrected conditional family are not proved here. The exclusion concerns a continuum soft-edge class, not the discrete critical arrays previously certified at particular ranks.

## Coordinate and complete force

Use

\[
\beta=\frac\pi{\sqrt{15}},\qquad
b_v=\frac\pi5-i\beta,\qquad
\tau=\frac{b_v}{2\pi},\qquad
t_0=-2\pi i,
\tag{2}
\]

and parameterize the positive-contact endpoint sheet by

\[
d=2\operatorname{Log}[-\cos(\pi a)],\qquad
t=t_0+d,\qquad
a=1+\frac{i}{\pi}\operatorname{arcosh}(e^{d/2}).
\tag{3}
\]

For real \(d>0\), this is the explicit CS regularization. Near \(a=1\),

\[
d=-\pi^2(a-1)^2+O((a-1)^4).
\tag{4}
\]

The physical radian endpoint is \(b=a b_v\). The branch with \(\operatorname{Im}a>0\) is retained. The straight cut and its positive-mass deformation in [the contour construction](finite-beta-cs-positive-mass-contour-44.md) have the same endpoint and two-wrap logarithmic class. More generally, the formulas apply to a regular cut in this class on which the scalar Cauchy problem and the residue-free contour transfers are valid.

The [companion moment calculation](finite-beta-cs-complete-moment-equation-44.md) uses the opposite sign of \(\tau\), corresponding to the reflected angular convention. The even moment \(P(\tau)\) and the force \(\tau\sin(2\pi\tau r)\) are unchanged.

For an even normalized density \(\mu\), define

\[
P_m=\int e^{2\pi imr}\,d\mu(r),\qquad
L_m=\int r e^{2\pi imr}\,d\mu(r),\qquad m\ge1.
\tag{5}
\]

Reflection gives \(P_{-m}=P_m\), \(L_{-m}=-L_m\), and the trace is zero. The complete modular coefficients obey

\[
|C_m|\le\frac{51}{50m}400^{-m},\qquad
|V_m|\le\frac{33}{10m}400^{-m},\qquad
0\le\delta\le\beta/4.
\tag{6}
\]

With the complete logarithmic force divided by \(2\pi\), the regular bath is the linear function of these moments

\[
\begin{aligned}
\mathscr B_\delta[P,L](r)
=\sum_{m\ge1}\bigg\{&2imC_mP_m\,r\cos(2\pi mr)\\
&+\left[\frac{iC_mP_m}{\pi}
-2m(C_mL_m+V_mP_m)\right]\sin(2\pi mr)\bigg\}.
\end{aligned}
\tag{7}
\]

All physical modes occur in (7). This is the normally convergent modular representation of the full meromorphic product, not a truncation of its physical Fourier tail.

For a first physical mode exposed through the Gaussian head, put

\[
M_\tau(\mu)=\int\cos(b_vr)\,d\mu(r),\qquad
R=g-c_1M_\tau(\mu).
\tag{8}
\]

The actual complete conditional equation is

\[
\boxed{\quad
\operatorname{PV}\int\cot\pi(r-r')\,d\mu(r')
+ir+\mathscr B_\delta[P,L](r)
=2\tau R\sin(b_vr).
\quad}
\tag{9}
\]

It follows either by differentiating the complete pair action or by the invariant residual identity in [batch 43](finite-beta-outer-boundary-obstruction-43.md). In particular, complete outer stationarity is \(R=0\).

## Adapted moment space

The integer moment variables live in the Banach space

\[
\mathcal M_8
=\left\{(P,L):
\|(P,L)\|_8
:=\sum_{m\ge1}8^{-m}(|P_m|+|L_m|)<\infty\right\}.
\tag{10}
\]

The triangular density has \(P_m=L_m=0\) for every nonzero integer \(m\), so this norm directly measures its modular displacement. The explicit CS family obeys
\(\|(P^0(d),L^0(d))\|_8\le121|d|/320\), as proved in the companion moment calculation. Positive measures on the bounded contours of the contour construction have a uniform exponential moment majorant. Weak convergence to the triangle therefore implies convergence to zero in (10), by dominated convergence of the series.

For clarity, choose the fixed source rectangle

\[
\mathcal U=\{r:|\operatorname{Re}r|<2,\ |\operatorname{Im}r|<1/4\}.
\tag{11}
\]

All sufficiently small regularized cuts lie inside it. On this rectangle, \(|r|<9/4\), and \(|\sin(2\pi mr)|,|\cos(2\pi mr)|\le e^{\pi m/2}<5^m\). Equations (6) and (7) then give the bounded holomorphic source map

\[
\|\mathscr B_\delta[P,L]\|_{\infty,\mathcal U}
\le\frac65\|(P,L)\|_8.
\tag{12}
\]

Indeed, after multiplying by the input weight \(8^m\), the coefficient of \(|P_m|\) is below \(12\cdot10^{-m}\), and that of \(|L_m|\) is smaller. The same calculation gives the explicit operator tail

\[
\|\mathscr B_\delta-\mathscr B_\delta^{[M]}\|_{
\mathcal M_8\to H^\infty(\mathcal U)}
\le12\cdot10^{-M-1}.
\tag{13}
\]

Thus this moment-to-source map is compact and has a regulator-uniform geometric tail. A finite modal approximation of the block below can be accompanied by (13); no discarded source term is set to zero.

The physical observable \(M_\tau\) must be retained separately. It is a fractional modular moment, not one of the variables in (10). The explicit CS family has a nonzero \(d\log d\) response in this observable while its norm (10) is \(O(d)\). Consequently the map assigning \(M_\tau-M_\tau(T)\) cannot be uniformly bounded by the norm (10) alone near the endpoint. Density reconstruction supplies the missing observable; it cannot be replaced by a norm estimate on integer moments.

## Bare reconstruction and closed block

Let \(\mu_d^0\) be the explicit CS measure, with normalized coefficient \(c_d=t_0/t\). It solves

\[
\operatorname{PV}\int\cot\pi(r-r')\,d\mu_d^0(r')
=-ic_dr.
\tag{14}
\]

Write \(\mu=\mu_d^0+\nu\), where \(\nu\) is even, has mass zero, and has the regular square-root edge behavior on the same cut. For each fixed \(d\ne0\), one may use the standard weighted Hölder space of such densities, with \(\nu/\sqrt{1-x^2}\in C^\alpha[-1,1]\), \(0<\alpha<1\), in an analytic parametrization of the cut. The norm and its inverse bound are allowed to depend on \(d\); no uniform analyticity of the density is assumed as \(d\to0\).

The exact bare Cauchy inverse is denoted by \(\mathscr S_d\). Its range consists of these even zero-mass soft-edge responses, and it inverts

\[
\operatorname{PV}\int\cot\pi(r-r')\,d\nu(r')=h(r)
\tag{15}
\]

for compatible odd holomorphic forces. Its compatibility functional is

\[
\mathscr P_d h
=\int_{-a}^{a}\frac{h(r)}{D_+(e^{2\pi ir})}\,dr,
\qquad
D(z)^2=(z-e^{-B_d})(z-e^{B_d}),
\tag{16}
\]

with the cut, orientation, and square root continued along the regular two-wrap sheet. The detailed Cauchy formula and normalization are established in [the bare-response note](finite-beta-cs-endpoint-response-44.md). Inversion symmetry reduces the two conditions at infinity to the single condition \(\mathscr P_d h=0\).

The exact value

\[
\mathscr P_d r=-\frac{t}{2t_0}\ne0
\tag{17}
\]

allows a bounded projection, at each fixed nonzero \(d\), onto the compatible force space:

\[
\Pi_dh=h-r\frac{\mathscr P_dh}{\mathscr P_dr}.
\tag{18}
\]

Subtracting (14) from (9) gives the exact forcing

\[
h=-\frac{id}{t}r+2\tau R\sin(b_vr)-\mathscr B_\delta[P,L].
\tag{19}
\]

Let \(\mathcal Q_d\) take a density response to its pair of integer moments. Define

\[
\begin{aligned}
U_d&=\mathcal Q_d\mathscr S_d\Pi_d[2\tau\sin(b_vr)],\\
T_{d,\delta}&=\mathcal Q_d\mathscr S_d\Pi_d\mathscr B_\delta,\\
H_d&=\mathscr P_d\sin(b_vr),\qquad
B_{d,\delta}=\mathscr P_d\mathscr B_\delta.
\end{aligned}
\tag{20}
\]

The projection kills the first term in (19). Therefore the actual endpoint problem is the closed linear block

\[
\boxed{\quad
\begin{pmatrix}
I+T_{d,\delta}&-U_d\\
-B_{d,\delta}&2\tau H_d
\end{pmatrix}
\binom{(P,L)}{R}
=
\binom{(P^0(d),L^0(d))}{d/(4\pi)}.
\quad}
\tag{21}
\]

The density is then reconstructed as

\[
\nu=\mathscr S_d\Pi_d
\left[2\tau R\sin(b_vr)-\mathscr B_\delta[P,L]\right],
\qquad
g=R+c_1M_\tau(\mu_d^0+\nu).
\tag{22}
\]

Moment matching in the first row and compatibility in the second row make (21) equivalent to (9) in this regular class. In particular, the source in (22) is the actual physical first-mode Gaussian source. It is not a periodic modular surrogate.

For each fixed regular cut, the bare inverse and moment maps are bounded between the indicated spaces. Equation (13) consequently makes \(T_{d,\delta}\) compact. The block is an identity-plus-compact system with a one-dimensional border, hence a Fredholm problem of index zero. Its modal tails are bounded by (13) times the relevant norm of \(\mathcal Q_d\mathscr S_d\Pi_d\). A proof of its inverse, especially one uniform through the endpoint layer, remains necessary before asserting existence of a corrected family. Exponential decay of the physical bath alone does not supply that inverse.

## Uniform scalar exclusion

The exact endpoint projection has the following uniform bounds on the continued sheet for \(|d|\le1/20\):

\[
\left|\mathscr P_d\sin(2\pi mr)\right|
\le\frac{|d|4^m}{2},\qquad
\left|\mathscr P_d[r\cos(2\pi mr)]\right|
\le|d|4^m,
\qquad m\ge1.
\tag{23}
\]

They follow from the explicit Legendre projection formulas and coefficient majorants in the bare-response note. Combining (23) with (6) and (7), without estimating the density in a fixed analytic norm, gives

\[
\begin{aligned}
|B_{d,\delta}(P,L)|
\le |d|\sum_{m\ge1}100^{-m}
\left[
\left(\frac{267}{50}+\frac{51}{100\pi m}\right)|P_m|
+\frac{51}{50}|L_m|
\right].
\end{aligned}
\tag{24}
\]

After the weights in (10) are inserted, the largest coefficient occurs at \(m=1\). Using \(\pi>3\) proves

\[
\boxed{\qquad
|B_{d,\delta}(P,L)|
\le\frac{551}{1250}|d|\,\|(P,L)\|_8.
\qquad}
\tag{25}
\]

The scalar row of (21) is therefore a quantitative outer obstruction. If \(\|(P,L)\|_8\le1/8\), then

\[
\begin{aligned}
\left|\frac{d}{4\pi}+B_{d,\delta}(P,L)\right|
&\ge |d|\left(\frac1{4\pi}-\frac{551}{10000}\right)\\
&>\frac3{125}|d|.
\end{aligned}
\tag{26}
\]

The last strict inequality follows already from \(\pi<22/7\). Hence the scalar row cannot hold with \(R=0\) for any \(0<|d|\le1/20\). This proves the announced exclusion for the complete physical bath uniformly in the original regulator interval.

The argument does not require the inverse of the full block, since every regular solution would necessarily satisfy its scalar row. It also applies to a larger exposed finite head when all of its outer residuals vanish: the physical equation is again the zero-source version of (9), so the same incompatibility remains.

## Leading outer residual and boundary interpretation

The boundary-limit proof in the bare-response note gives, throughout the positive-contact endpoint sheet,

\[
H_d\longrightarrow-\int_0^1\sin(b_vr)\,dr
=-\frac{1-\cos b_v}{b_v}\ne0.
\tag{27}
\]

Consequently, for any regular conditional family in this class with \(\|(P,L)\|_8\to0\), the scalar row and (25) prove (1). Equivalently, in the physical endpoint coordinate,

\[
R(b)=
\frac{\pi^2}{4b_v^2(1-\cos b_v)}(b-b_v)^2
+o(|b-b_v|^2).
\tag{28}
\]

This is a conditional asymptotic theorem, not an assertion that the batch-39 family has been continued into this class. It gives the nonzero quadratic coefficient whenever that continuation and triangular moment convergence are established. The coefficient is independent of the physical modular bath at leading order because its endpoint projection vanishes linearly in \(d\), while its moments vanish at the triangle.

[The constant postprocessor](finite-beta-endpoint-moment-constant-44.py) records outward-rounded values for (25), (26), the two coefficients in (1) and (28), and the nonzero bare fractional logarithm coefficient in [its data](finite-beta-endpoint-moment-constant-44.json). It performs no equilibrium solve or branch continuation.

The fractional physical moment generally has a \(d\log d\) term, as shown by the explicit CS moment equation. Thus \(g-g_\triangle\), \(R\), and the endpoint displacement have different scales. The invariant action relation \(d\Phi=-2R\,dg/c_1\) remains the appropriate relation to the radial Gaussian integral; treating \(b\) or \(d\) as a nondegenerate source coordinate would lose this distinction.

The positive-mass contours and exact trace-zero quantiles in the contour construction are legitimate continuum measures and finite-rank configurations. They are not critical configurations. The exclusion (26) is not a lower bound on a discrete finite-rank force and does not rule out the previously certified microscopic critical arrays. A discrete critical sequence can balance an order-\(d\) continuum residual against finite-rank corrections on a finer endpoint scale, or can leave this regular soft-edge class. Establishing that balance and its signed cycle remains a separate problem.
