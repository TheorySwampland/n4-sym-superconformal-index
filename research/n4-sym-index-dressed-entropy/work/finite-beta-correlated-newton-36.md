# Exact complex one-cut equilibrium from correlated endpoint jets

Date: 2026-10-23. A complete Banach-space Newton certificate proves an exact normalized even one-cut equilibrium at

\[
 \delta=0,\qquad g=g_0=c_1(0)-\frac14.
 \tag{1}
\]

The solution is unique in the radius \(2\times10^{-6}\) endpoint-and-density ball specified below. It lies inside the previously certified transport and real-coercivity neighborhood. The result concerns the complete physical pair kernel after removing the first Gaussian mode, with that mode supplied by the leading one-body source \(2Ng\cos\theta\). It is not a Fourier truncation.

The [certificate script](finite-beta-correlated-newton-36.py) and [result](finite-beta-correlated-newton-36.json) give

\[
 \boxed{
 \|A\|<2.381673,\quad
 Y<1.318484\times10^{-6},\quad
 Z<0.012764011,\quad
 Y+Zr<1.344012\times10^{-6}<r=2\times10^{-6}.}
 \tag{2}
\]

The decisive change from the [failed rectangle enclosure](finite-beta-one-cut-newton-enclosure-35.md) is that the shared endpoint Taylor coefficients pass through the Fourier transform and preconditioner before their absolute values are taken. The endpoint-column bound falls from 13.45 to less than 0.000222614. The remaining largest bound is the already controlled infinite input tail.

## Exact problem and reference

Keep

\[
 \beta=\pi/\sqrt{15},\quad \gamma=\pi/5,\quad
 p=e^{-\beta-i\gamma},\quad
 q_\delta=e^{2i\gamma-\delta},\quad
 v_\delta=pe^{4i\gamma+\delta/2},
\]
\[
 c_m(\delta)=
 \frac{(1-q_\delta^m)(v_\delta^m-p^m)(2-v_\delta^m-p^m)}
 {m(1-p^m)^2}.
 \tag{3}
\]

The endpoint reference and finite density polynomial are exactly those of the [complete-force residual certificate](finite-beta-one-cut-residual-enclosure-35.md):

\[
 b_0=0.8732287215143614-0.6160069996394419i,
 \qquad A_0(y)=\sum_{j=0}^{47}a_j^0U_{2j}(y),\quad a_0^0=2.
 \tag{4}
\]

All decimals in the referenced basis-48 data are interpreted as exact rationals. In particular, the exact source (1) is not replaced by its saved decimal approximation.

Let \(\rho=6/5\). The unknowns are \(b\) and an infinite even density factor

\[
 A_*(y)=\sum_{j\ge0}a_jU_{2j}(y),\qquad a_0=2,
 \qquad d\mu(y)=\frac{\sqrt{1-y^2}}\pi A_*(y)\,dy.
 \tag{5}
\]

The normalization \(\int d\mu=1\) is exact. Use the Banach norms

\[
 \|x-x_0\|_X=|b-b_0|+\sum_{j\ge1}|a_j-a_j^0|\rho^{2j},
 \qquad
 \|f\|_Y=\sum_{j\ge0}|f_j|\rho^{2j},
 \tag{6}
\]

where \(a_j^0=0\) for \(j\ge48\), and \(f_j\) are odd Chebyshev coefficients.

Let \(\mathcal F(b,a;g,\delta)\) be the coefficients of the complete force equation, multiplied by \(b/2\). At (1), its function form is

\[
 \mathcal R(x)=\sum_{j\ge0}a_jT_{2j+1}(x)
 +\sum_{j\ge0}a_jK_j(b,x)-bg\sin(bx).
 \tag{7}
\]

Here \(K_j\) consists of the six exact shifted Cauchy transforms and the smooth complete product integral in equation (8) of the residual note. The poles are \(\pm2\gamma\), \(\pm b_v\), \(\pm2b_v\), where \(b_v=\gamma-i\beta\), with residues \(-1,-1,2,2,2,2\). Their physical Cauchy branches are retained throughout.

The principal part in (7) is the identity on the density sequence. The operator \(K\) maps the weighted input space to functions analytic on a larger ellipse. Hence (7) defines a holomorphic map \(X\to Y\) near the reference. It does not require the unknown density to extend to the larger output ellipse: only the compact part has that extension.

## Shared endpoint expansion

The [endpoint disk certificate](finite-beta-endpoint-taylor-remainder-36.md) proves that

\[
 |b-b_0|\le d=0.005
 \tag{8}
\]

preserves the smooth-kernel domain and all six Cauchy branches for output arguments in \(E_{1.3}\) and quadrature arguments in \(E_{1.5}\). The certified smooth-domain gauge is below 0.998223, and each shifted-cut margin exceeds 0.011431.

At the reference density, form the fourth-order force jet

\[
 \mathcal F(b,a^0)=\sum_{n=0}^4F_n(b-b_0)^n+R_F(b).
 \tag{9}
\]

For each represented density column, retain the quadratic jet

\[
 K_j(b)=\sum_{n=0}^2K_{j,n}(b-b_0)^n+R_j(b).
 \tag{10}
\]

The formal series coefficients are evaluated with 160-bit complex ball arithmetic at the exact \(b_0\). The endpoint variable is shared by all factors and samples. Cauchy square roots are selected by the same \(|Q|<1\) branch as in the exact force formula.

The calculation uses 512 ellipse samples, 96-node second-kind Gauss–Chebyshev quadrature, and 192 retained odd output coefficients. Product factors are evaluated through cutoff 48. The full product tail, quadrature error, Fourier aliasing and infinite output tail are bounded analytically. Thus neither (9) nor (10) discards physical modes or unrepresented force coefficients.

More explicitly, let \(M_F\) bound the reference force on \(E_{1.3}\) throughout (8), and let \(M_j\) bound the compact column there. Cauchy's estimate bounds the order-\(n\) jet error and majorant by the corresponding uniform quantity divided by \(d^n\). For \(s=r/d\),

\[
 \|R_F'(b)\|_Y
 \le\frac{C_YM_F}{d}
 \frac{s^4(5-4s)}{(1-s)^2},
 \qquad
 \|R_j(b)\|_Y
 \le C_YM_j\frac{s^3}{1-s},
 \quad C_Y=10.4.
 \tag{11}
\]

For a density column, its input weight \(\rho^{2j}\) is divided out in (11). This calculation uses quadratic density-column jets; the stronger fourth-order density remainder in the auxiliary note is not needed.

## Preconditioner and actual residual

The first block has inputs \((b,a_1,\ldots,a_{47})\) and outputs \((f_0,\ldots,f_{47})\), with the weights in (6) already incorporated. Let \(B\) be the exact dyadic midpoint of the ball enclosure of this derivative block at \(b_0,a^0\). Define

\[
 P=B^{-1},\qquad A=P\oplus I_{j\ge48}.
 \tag{12}
\]

The complex interval matrix inversion encloses the inverse of this fixed rational matrix. Consequently \(A\) is a specified invertible bounded map from \(Y\) to \(X\). Its norm is bounded as in (2).

The actual preconditioned residual is evaluated: the first 48 force coefficients are multiplied by \(P\), and the remaining output coefficients are unchanged. Absolute values are taken after this operation. The computed finite sum is less than \(1.317491325\times10^{-6}\). Adding all quadrature, product, alias and output-tail errors gives

\[
 Y:=\|A\mathcal F(x_0)\|_X<1.318484\times10^{-6}.
 \tag{13}
\]

This is stronger than bounding \(Y\) by the product of the preconditioner norm and the unpreconditioned residual.

## Derivative bound

The endpoint column of \(I-A D\mathcal F\) at the reference density is assembled from

\[
 e_0-AF_1,\qquad -2AF_2(b-b_0),\qquad
 -3AF_3(b-b_0)^2,\qquad -4AF_4(b-b_0)^3.
 \tag{14}
\]

The finite coefficients in (14) are transformed and preconditioned before their norms are taken. On \(|b-b_0|\le r=2\times10^{-6}\), their respective upper bounds are

\[
 9.772\times10^{-5},\quad 8.475\times10^{-5},\quad
 7.555\times10^{-10},\quad1.105\times10^{-14}.
 \tag{15}
\]

The preconditioned analytic endpoint remainder is below \(5.597\times10^{-7}\). The endpoint derivative also depends on the unknown density. The independently valid derivative estimate from the bounded batch-35 calculation is

\[
 \sup_{|b-b_0|\le10^{-5}}
 \|h\mapsto\textstyle\sum_{j\ge1}h_j\partial_bK_j(b)\|
 <8.312.
 \tag{16}
\]

Although that earlier full Newton test failed, (16) was a complete enclosure of this particular operator, including its infinite input and output tails. It remains applicable on the smaller ball here. Its contribution is at most \(\|A\|8.312r<3.960\times10^{-5}\). Thus the complete endpoint-column defect is less than 0.000222614.

The represented density columns use (10) and their exact principal unit columns. Their largest preconditioned defect is below \(1.307\times10^{-5}\). For every unrepresented input \(j\ge48\), the exact identity principal part is separated and

\[
 \sup_{E_{1.3}}|K_j(b,x)|
 \le5+\frac{(|b_0|+d)M_R(2j+1)}4.
 \tag{17}
\]

After division by \(\rho^{2j}\), this decreases for \(j\ge48\). The analytic coefficient bound therefore controls every such input column simultaneously. It gives

\[
 Z_{\rm tail}<0.012764011.
 \tag{18}
\]

Because the domain norm is \(\ell^1\), the full operator norm is bounded by the largest column bound. Equations (14)–(18), including all approximation errors, establish

\[
 \sup_{\|x-x_0\|_X\le r}\|I-A D\mathcal F(x)\|_{X\to X}
 <Z=0.012764011<1.
 \tag{19}
\]

## Existence, uniqueness and transfer

Define \(T(x)=x-A\mathcal F(x)\). Equations (13) and (19) imply that \(T\) maps the closed radius-\(r\) ball into itself and contracts it. Since \(A\) is invertible, its fixed point is exactly a zero of the complete force map. The Banach fixed-point theorem gives a unique zero \(x_*=(b_*,a_*)\) in that ball. This uniqueness is local in the stated even one-cut space; it does not classify other saddles.

The solution satisfies

\[
 \|x_*-x_0\|_X\le\frac{Y}{1-Z}<1.336\times10^{-6}.
 \tag{20}
\]

For compatibility with the existing certificates, even the original enclosing ball gives

\[
 |b_*-b_0|\le2\times10^{-6},\qquad
 \|A_*-A_0\|_{E_{1.2}}
 \le\frac{2\times10^{-6}}{1-(5/6)^2}
 <6.546\times10^{-6}.
 \tag{21}
\]

The bound follows from \(|U_{2j}(z)|\le\rho^{2j}/(1-\rho^{-2})\) on \(E_\rho\). Both errors in (21) are below the explicit \(8\times10^{-6}\) allowance in the [coercivity transfer certificate](finite-beta-coercivity-enclosure-35.md). Hence the exact equilibrium has the certified analytic injective semicircle transport, a holomorphic complete pulled-back kernel on \(E_{1.075}^2\), and real energy coercivity greater than 0.072. The represented polynomial is no longer being substituted for an unknown equilibrium in this application.

The exact density remains regular at its endpoints by the validated transport neighborhood. Integrating the exact force equation on the connected cut gives the complex Euler–Lagrange identity. In addition, (19) and (12) give a genuine inverse of the full complex force derivative at the solution:

\[
 \|D\mathcal F(x_*)^{-1}\|
 \le\frac{\|A\|}{1-Z}<2.413.
 \tag{22}
\]

This is an inverse for the endpoint-plus-density Banach map itself, not an inference from the different real energy Hessian.

## Local source and collar family

The complete force is jointly holomorphic in \((g,\delta,b,a)\) near \((g_0,0,x_*)\), with (3) defining the fugacity dependence and with the first mode removed from the pair kernel using \(c_1(\delta)\). The scalar poles move to \(\pm(2\gamma+i\delta)\); the four vector poles stay fixed. The certified strict divisor margins and convergent product tails preserve a common analytic domain for sufficiently small complex \(\delta\).

The analytic implicit-function theorem applied with (22) therefore supplies a locally unique holomorphic equilibrium

\[
 (g,\delta)\longmapsto\bigl(b_*(g,\delta),a_*(g,\delta)\bigr).
 \tag{23}
\]

No numerical parameter sweep is used for this conclusion. Shrinking the parameter neighborhood preserves the strict transport, soft-edge and coercivity margins. In particular, the physical curve

\[
 g(\delta)=c_1(\delta)-\tfrac14,\qquad
 \delta_N=\beta/N^2
 \tag{24}
\]

lies in this family for all sufficiently large \(N\). The result is qualitative in the collar radius and threshold rank; neither is numerically asserted.

## Conditional core and remaining distinction

For this exact family, the analytic semicircle transport makes the complex Euler–Lagrange identity exact. The real pulled-back energy is strictly coercive, and its exterior effective-potential gap on a slightly enlarged core is the Gaussian gap described in the [core Ward argument](finite-beta-core-endpoint-ward-34.md). The positive real gas consequently satisfies the regular one-cut hypotheses used in [quadratic Gaussian continuation](finite-beta-quadratic-gaussian-continuation-34.md), after the core and parameter neighborhoods are chosen uniformly small.

That theorem now applies to the complete pair kernel at the certified moderate source. On the transported core, the signed partition function is eventually nonzero; divided by its positive-real comparison and deterministic phase, it converges to the nonzero characteristic function of the limiting real Gaussian quadratic form. Its leading real pressure equals that of the positive-real core. The conclusion persists along (24), and the endpoint-current estimate of the Ward argument holds on this local regular family.

The [regular-core corollary](finite-beta-regular-core-corollary-36.md) gives the detailed uniform implication and the first-moment enclosure. These are statements about the specified transported core. They do not estimate the exterior and cap integrals in the original full-circle cycle. Nor is (1) an outer Hubbard–Stratonovich stationary point: the moment enclosure proves that \(|g_0-c_1(0)\mu_1|>0.38581836\) throughout the certified equilibrium ball. Thus exact conditional equilibrium, outer Gaussian stationarity, and dominance or noncancellation of the original full integral remain separate questions.

The single correlated-jet computation ended with `passed: true`. No unchanged certificate or parameter sweep was rerun.
