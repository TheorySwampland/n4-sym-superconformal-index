# Affine wall transport

Date: 2026-10-17. The fixed-level minor in [wall-minor.md](wall-minor.md) admits an affine version of the common-mass transport in [wall-transport.md](wall-transport.md). The new scalar term is the affine trace times the common coefficient \(\lambda\). A bounded magnetic contour controls that term, the mass drift, and the full stable Schur expressions needed for external Vandermonde factors. The resulting bound keeps the external Gaussian and has at most linear cutoff dependence in its remaining exponent.

The affine magnetic characteristic constructed below is an analytic functional with a proved uniform bound. Its identification with a particular completed affine electric integral requires a pole-safe completion on which the affine Ward identity has no boundary term. This geometric premise does not follow merely by translating the zero-trace completion. The final part of this note avoids that premise: transport before FI projection has an actual product completion, a Gaussian bound uniform on the low-FI window, and the sparse exterior estimate needed by the compact comparison in [wall-boundary.md](wall-boundary.md).

## Parameter and source

Keep the three equal fundamental masses \(\mu\), and put

\[
m=N-h,\qquad K=N-\frac32,\qquad
1\le h\le\kappa N,\qquad \kappa<1,
\qquad \Lambda=N-h-3.
\tag{1}
\]

All statements concern sufficiently large \(N\), so \(\Lambda\ge c_\kappa N\). Fix \(0<\theta<\pi/4\), write \(\sigma=e^{-i\theta}\), and fix an affine trace

\[
\sum_{j=1}^m x_j=-T,\qquad T=\sigma U,\qquad U\in\mathbb R.
\tag{2}
\]

The masses belong to a fixed small complex neighborhood of \(i[r_0,r_1]\), where \(0<r_0<r_1<1\). Choose this neighborhood and the ray angle with a strict magnetic pole and zero gap. Boundary applications have \(r=h-1\) fixed external coordinates \(X_\ell=\sigma u_\ell\), \(|u_\ell|\le R\), and \(T=\sum_\ell X_\ell\). Thus \(|U|\le rR\). More generally the estimates use only the displayed bounds on \(U\).

Let the magnetic half-width be \(A\ge A_0\), where \(A_0\) is a fixed sufficiently large constant. Fix a slope margin \(0<\delta_0<1\), and assume

\[
\boxed{\quad |U|\cos\theta\le(1-\delta_0)\Lambda A.\quad}
\tag{3}
\]

For endpoint data and \(A=R\cos\theta\), every fixed \(\kappa<1/2\) satisfies (3), after choosing \(\delta_0\) sufficiently small and taking \(N\) large. For a larger fraction \(\kappa<1\), it suffices to enlarge \(A\) by a fixed multiple depending on \(\kappa\). No parameter or mass is translated.

Use a power-sum domain

\[
|p_k|\le M h D^{|k|}\quad(k\ne0),\qquad p_0=m,
\qquad \log D\le C(1+A),
\tag{4}
\]

with fixed nested margins. The source kernel is linear in the nonzero power sums, as in [wall-transport.md, equation (3)](wall-transport.md), and its coefficients may depend on the fixed external parameters. On a slightly larger domain require the weighted Fourier bounds

\[
\sum_{k\ge1}(1+k)^4 W^k
\left[
\frac{|b_k^+|+|b_k^-|}{h}
+|c_k^+|+|c_k^-|
\right]\le\epsilon,
\qquad \log W\le C_0(1+A+R),
\tag{5}
\]

where \(W\) is chosen larger than the finitely many products of letter and moment radii used in the construction. Bounds are uniform on the fixed enlarged mass neighborhood. Cauchy estimates on that neighborhood supply the required mass derivatives. Externalizing an originally small pair kernel gives one-body coefficients of size \(O(h\epsilon)\), which explains the factor \(h^{-1}\) in (5).

The constants in the analytic operations can be chosen independently of \(A,R\) when their genuine exponential dependence is included in the Fourier weight \(W^k\). For example, the divided difference below has a bounded boundary multiplier \((z-a_\mu)/(z-z_c)\) on annuli whose inner and outer circles are separated from the fixed mass letters. Multiplicative annular margins control logarithmic derivatives with constants independent of the annulus width. The only remaining explicit large affine factor is \(|T|\).

## Affine Ward identity

Set \(a_\mu=e^{-2\pi\mu}\), \(z_c=a_\mu(1-3/N)\), and

\[
C_0=-2\pi iK,\qquad
H(z)=-3\pi i\frac{z+a_\mu}{z-a_\mu},\qquad
C(z)=C_0+H(z)=-2\pi iN\frac{z-z_c}{z-a_\mu}.
\tag{6}
\]

For a covariant source kernel \(c\), use the rank-\(m\) contraction \(\mathcal E_m\) of [wall-transport.md, equation (14)](wall-transport.md), and define

\[
\begin{aligned}
C_i^{\mathrm{src}}&=c(z_i;p,\mu)-\mathcal E_m[c]/m,\\
d_c(z)&=-\frac{z-a_\mu}{2\pi iN}
\frac{c(z;p,\mu)-c(z_c;p,\mu)}{z-z_c},\\
u_c&=\mathcal E_m[d_c]/m,\qquad v_{c,i}=d_c(z_i)-u_c,\\
\lambda_c&=c(z_c;p,\mu)-\mathcal E_m[c]/m+C_0u_c.
\end{aligned}
\tag{7}
\]

The removable divided difference gives

\[
C_i^{\mathrm{src}}=C(z_i)v_{c,i}+u_cH(z_i)+\lambda_c,
\qquad \sum_i v_{c,i}=0,\qquad
\sum_i d_c(z_i)H(z_i)=-m\lambda_c.
\tag{8}
\]

Let \(W\) denote the original electric density, including its three light gamma factors. With \(V_i=\partial_{x_i}\log D_m^2\), direct differentiation on the affine hyperplane gives

\[
v_c\cdot\nabla_x\log W+u_c\partial_\mu\log W
=R_c+[T-m(\mu-i)]\lambda_c+v_c\cdot V,
\qquad R_c=\sum_i x_i C_i^{\mathrm{src}}.
\tag{9}
\]

Consequently the scalar and the boundary-free Ward identity are

\[
S_c^T=\operatorname{div}_{H_m}v_c+\partial_\mu u_c
+[T-m(\mu-i)]\lambda_c+v_c\cdot V
=S_c^0+T\lambda_c,
\tag{10}
\]

\[
\mathcal I_\mu^T[R_cF]
=\partial_\mu\mathcal I_\mu^T[u_cF]
+\mathcal I_\mu^T[-v_c\cdot\nabla_xF-u_c\partial_\mu F-S_c^TF].
\tag{11}
\]

The normal direction of the affine hyperplane is unchanged, so the tangent divergence is the same rank-\(m\) expression as at zero trace. Collision denominators cancel by equivariance. Formula (11) follows by integration by parts whenever the chosen cycle has vanishing boundary terms; on a compact face those terms must be retained.

Centering an uncentered source is no longer free. The exact correction is

\[
\sum_i x_i b(z_i;p,\mu)
=R_B-\frac{T}{m}\mathcal E_m[b],
\qquad B_i=b(z_i;p,\mu)-\mathcal E_m[b]/m.
\tag{12}
\]

The second term is periodic and belongs in the periodic test factor.

## Closed affine evolution

Keep the source \(b\), the trace \(T\), and all external parameters fixed. Let \(\mathscr L_b\) be the operator in [wall-transport.md, equations (19)–(20)](wall-transport.md), with the rank-\(m\) mean. The affine term does not alter that operator. Under (5), the conditional minor estimate there gives

\[
\|\mathscr L_b c\|\le C_\kappa\epsilon\|c\|,
\qquad c_s=(I+s\mathscr L_b)^{-1}b,
\qquad \|c_s\|\le Ch\epsilon,
\quad 0\le s\le1.
\tag{13}
\]

Here the source is differentiated, rather than the iterated kernel, and its power-sum dependence is linear. Thus the operator bound costs \(\epsilon\), rather than \(h\epsilon\). Fixed nested analytic domains suffice for all Neumann iterates.

The exact scalar is

\[
G_s^T=S_{c_s}^T+s\mathcal E_m[(d_{c_s}-u_s)B]
=G_s^0+T\lambda_{c_s}.
\tag{14}
\]

The formal signed evolution of \(J_s^T(F)=\mathcal I_\mu^T[e^{sR_B}F]\) is

\[
\partial_sJ_s^T(F)
=\partial_\mu J_s^T(u_sF)
+J_s^T[-v_s\cdot\nabla_xF-u_s\partial_\mu F-G_s^TF].
\tag{15}
\]

The uniform symbol estimates are

\[
|d_{c_s}|+|u_s|\le C\frac{h\epsilon}{N},\qquad
|\lambda_{c_s}|\le Ch\epsilon,\qquad
|G_s^T|\le Ch\epsilon(N+|T|).
\tag{16}
\]

In particular, \(|T|\le(h-1)R\) gives an exponent \(CNh(1+R)\epsilon\). This dependence is explicit; it is not hidden in a cutoff-dependent constant.

## Initial affine symbol

The exact initial functional follows from [wall-minor.md, equation (20)](wall-minor.md). Write \(Y=\sum_\alpha y_\alpha\), \(V_\times=\prod_\alpha e^{2\pi y_\alpha}\), and

\[
\mathcal C_{m,h}(\mu)
=\zeta^{(N-1)(N-2)}e^{i\pi/4}
\exp\!\left\{\pi i\left[-\frac{3N}{2}\mu^2+3mi\mu
-\frac12(m^2+h^2-3m)\right]\right\},
\tag{17}
\]

where \(\zeta=e^{\pi i/12}\). Define

\[
\begin{aligned}
\mathcal W_{m,h}^T(\mu,y)
={}&\mathcal C_{m,h}(\mu)
e^{\pi i[K\sum_\alpha y_\alpha^2-(Y-T)^2-3\mu Y+(3\mu-3i)T]}\\
&\times D_h(y)^2\prod_{\alpha=1}^h\Gamma_h(i-\mu-y_\alpha)^3.
\end{aligned}
\tag{18}
\]

The initial virtual alphabet contains all \(N\) roots of

\[
z^{N-3}(z-a_\mu)^3-(-1)^{N+1}V_\times e^{-2\pi T}=0
\tag{19}
\]

with weight \(+1\), and the additional \(h\) letters \(v_\alpha=e^{2\pi y_\alpha}\) with weight \(-1\). Its signed product is \(e^{-2\pi T}\). For each chosen Laurent-polynomial expression \(F\),

\[
J_0^T(F;\mu)=\frac1{h!}\int\mathcal W_{m,h}^T(\mu,y)
F(p^{(0)}(\mu,y,T),\mu)\,d^hy.
\tag{20}
\]

This preserves the affine FI substitution \(R_{\mathrm{Bethe}}=V_\times e^{-2\pi T}\); it does not identify a magnetic letter pointwise with a root of (19).

On the bounded magnetic contour below, \(|\operatorname{Re}y_\alpha|\le A\). Therefore

\[
\left|\log|R_{\mathrm{Bethe}}|\right|
\le2\pi(hA+|U|\cos\theta)
\le2\pi(N-3-\delta_0\Lambda)A.
\tag{21}
\]

Comparison of \(|z|^{N-3}|z-a_\mu|^3\) on inner and outer circles gives a fixed logarithmic margin inside an annulus of width \(O(1+A)\). The comparison uses only moduli, so root collisions are harmless. The low positive root moments are \(3a_\mu^k\) for \(k<N\); the low negative root moments vanish for \(k<N-3\). Subtracting the \(h\) holes gives \(O(h)\) low moments. In the high-mode range, enlarging the exponential radius by a fixed factor absorbs \(N+h\). This proves (4), including on the enlarged fixed mass neighborhood.

## Characteristic and mass stability

Give the root and hole letters their signed weights \(\omega_\ell\in\{+1,-1\}\), so \(\sum\omega_\ell=m\). Evolve

\[
\dot\mu_s=-u_s,\qquad
\dot z_{\ell,s}=-2\pi z_{\ell,s}
[d_{c_s}(z_{\ell,s};p(s),\mu_s)-u_s],
\qquad p_k(s)=\sum_\ell\omega_\ell z_{\ell,s}^k.
\tag{22}
\]

The same fixed-annulus bootstrap as in [wall-transport.md](wall-transport.md) gives

\[
\mu_s-\mu_0=O(h\epsilon/N),\qquad
\partial_{\mu_0}\mu_s=1+O(h\epsilon/N),\qquad
|p_k(s)-p_k(0)|\le Ch\epsilon |k|D_1^{|k|},
\quad D_1<D.
\tag{23}
\]

The signed product is unchanged because \(\mathcal E_m[d-u]=0\). Thus it remains \(e^{-2\pi T}\), and the trace is never converted into a mass shift. Symmetric dependence on the initial roots continues through collisions by uniqueness of the identical letter equations.

For a fixed final mass \(\mu\), invert \(\mu_s(\mu_0,y,T)=\mu\). The analytic characteristic solution of (15) with initial value (20) is

\[
\boxed{
\widehat J_s^T(F;\mu)
=\frac1{h!}\int
\frac{\mathcal W_{m,h}^T(\mu_0,y)}
{\partial_{\mu_0}\mu_s}
\exp\!\left[-\int_0^sG_t^T\,dt\right]
F(p(s),\mu)\,d^hy.
}
\tag{24}
\]

Only the common mass coordinate produces a Jacobian. The letter coordinates carry evaluation functionals. The hat distinguishes this constructed solution from an electric-cycle realization whose homology has not yet been specified.

One common magnetic contour avoids poles and zeros for every mass encountered in (23). Its gamma logarithmic derivative is bounded by \(C(1+|y|)\), with constants independent of its outer width. The explicit contact and affine Gaussian therefore give

\[
\left|\frac{\mathcal W_{m,h}^T(\mu_0,y)}
{\mathcal W_{m,h}^T(\mu,y)}\right|
\le\exp\left\{Ch\epsilon\left[
1+\frac{|T|}{N}+\frac1N\sum_\alpha|y_\alpha|
\right]\right\}.
\tag{25}
\]

At a Vandermonde zero this is understood after canceling the common Vandermonde factor. No shift by \(-T/m\), and no crossing of a gamma pole, is used.

## Magnetic bound with an explicit cutoff

Parametrize the magnetic contour by

\[
y(t)=x(t)+it,\qquad
x(t)=\operatorname{clip}(\cot\theta\,t,-A,A),
\qquad b=A\tan\theta.
\tag{26}
\]

For \(Q_T=K\sum y_\alpha^2-(Y-T)^2\), the exact identity is

\[
\begin{aligned}
\frac12\operatorname{Im}Q_T
={}&(K-h)\sum_\alpha x_\alpha t_\alpha
+\sum_{\alpha<\gamma}(x_\alpha-x_\gamma)(t_\alpha-t_\gamma)\\
&+U\cos\theta\sum_\alpha\operatorname{sgn}(t_\alpha)
(|t_\alpha|-b)_+
+\frac{\sin2\theta}{2}U^2.
\end{aligned}
\tag{27}
\]

The pair term is nonnegative by monotonicity. The affine coupling vanishes on each central segment; it begins only where a contour turns vertical. After the three gamma factors use \(3/2\) units of coercivity, (3) absorbs that tail coupling and leaves a fixed fraction of \(\Lambda\sum x_\alpha t_\alpha\). The full external factor \(e^{-a_\theta U^2}\), \(a_\theta=\pi\sin2\theta\), remains.

The estimates needed here have constants independent of \(A\ge A_0\):

\[
\log|\Gamma_h(i-\mu-y)^3|
\le3\pi xt+C(|x|+|t|+1),\qquad
\log|D_h(y)^2|\le Ch^2+Ch\sum_\alpha|x_\alpha|.
\tag{28}
\]

For the first inequality, use the shift recurrence to reduce the gamma argument to a fixed imaginary strip. On a tail, the real part is separated from zero uniformly by \(A_0\) minus the mass width, so every inverse recurrence denominator has a uniform lower bound after extracting its exponential factor. The remaining small-real-part region is a fixed compact part of the central ray, separated from poles and zeros. This gives (28) without a constant growing exponentially in \(A\).

Since \(xt\ge\tan\theta\,x^2\), Young's inequality absorbs the vector linear term with cost \(Ch^3/\Lambda=O_\kappa(h^2)\). The remaining \(C|t|\) term and the small extra term in (25) are absorbed by the central Gaussian and vertical tail slope. The one-variable integral is bounded by \(C\Lambda^{-1/2}\), uniformly in \(A\ge A_0\).

The same proof works during the common homotopy \(x_s(t)=(1-s)\cot\theta\,t+s x(t)\). Its affine deviation is exactly \(s\) times the endpoint deviation in (27), and its coordinate function stays monotone. Therefore the deformation from the standard magnetic ray is pole-safe, absolutely convergent, and has vanishing caps at infinity.

For any bounded magnetic test factor \(f\), this proves

\[
\frac1{h!}\int|\mathcal W_{m,h}^T(\mu,y)f(y)|\,|d^hy|
\le|\mathcal C_{m,h}(\mu)|
\frac{e^{Ch^2}C^h}{h!\Lambda^{h/2}}
e^{-a_\theta U^2+C|U|}\|f\|_\infty.
\tag{29}
\]

Combining (16), (23), (25), and (29) gives the transported bound

\[
\boxed{
|\widehat J_1^T(F;\mu)|
\le|\mathcal C_{m,h}(\mu)|
\frac{e^{Ch^2+C h\epsilon(N+|T|)}C^h}
{h!\Lambda^{h/2}}
e^{-a_\theta U^2+C|U|}\|F\|_{\mathrm{ps}}.
}
\tag{30}
\]

Here \(\|F\|_{\mathrm{ps}}\) is evaluated on an enlarged domain containing the whole characteristic. Constants depend on \(\kappa,\delta_0,\theta\), fixed mass margins, and fixed multiplicative analytic margins, but not on \(A,R,N,h\). Since \(|\mathcal C_{m,h}|\le e^{CN}\), division by the nonzero rank-one reference core changes only an \(e^{CN}\) factor and a polynomial normalization, which are absorbed by \(e^{CNh}\).

## Stable Schur insertion

Let \(r=h-1\) and \(\lambda,\nu\subset r^m\). Along the characteristic, use the stable symmetric-function expression \(s_\lambda[p(s)]\), evaluated on the full signed alphabet. Continuing the initial reduced expression \(s_\lambda[A_3-V_h]\) would not in general describe the same evolving insertion.

The elementary generator and its coefficient bound are

\[
E_s(t)=\exp\left[\sum_{k\ge1}\frac{(-1)^{k-1}}k p_k(s)t^k\right],
\qquad
|e_j(s)|\le e^{Ch(1+\epsilon)}(2D)^j.
\tag{31}
\]

Indeed, evaluate the generator on \(|t|=(2D)^{-1}\) and use (4). Dual Jacobi–Trudi has size \(r\), and every nonzero permutation term has total elementary index \(|\lambda|\). Hence

\[
|s_\lambda[p(s)]|
\le r!e^{Chr(1+\epsilon)}(2D)^{|\lambda|},
\qquad
|s_\lambda[p(s)]s_\nu[p(s)]|
\le e^{CNh[1+\epsilon+\log(2D)]}.
\tag{32}
\]

For \(h=1\), both partitions are empty and the expression is one. The bound uses \(|\lambda|,|\nu|\le mr\), so no additional factor \(N\) occurs in the exponent.

At the initial time,

\[
E_0(t)=\frac{(1+a_\mu t)^3+R_{\mathrm{Bethe}}t^N}
{\prod_{\alpha=1}^h(1+v_\alpha t)}.
\tag{33}
\]

The largest elementary index in the two determinants is \(m+r-1=N-2\). Thus the term \(R_{\mathrm{Bethe}}t^N\) contributes nothing, and the stable expression initially agrees exactly with the reduced cofactor representative in [wall-minor.md](wall-minor.md). This validates the initial condition while allowing the evolved alphabet to leave its original polynomial locus.

Combining (30) and (32), with \(|U|\le rR\), gives

\[
\boxed{
|\widehat J_1^T(s_\lambda s_\nu F;\mu)|
\le\frac{
e^{CNh[1+A+(1+R)\epsilon]}}
{h!N^{h/2}}
e^{-a_\theta U^2+C|U|}\|F\|_{\mathrm{ps}}.
}
\tag{34}
\]

The affine mean correction (12), or a periodic modular correction, may be included in \(F\). If its norm is at most \(\exp[CNh(1+R)\epsilon]\), it has the same displayed cost.

## External cross factor

Keep the external variables fixed, put \(Z_\ell=e^{2\pi X_\ell}\) and \(E_T=\prod Z_\ell\), and let \(n=m+r=N-1\). The affine determinant constraint gives the exact finite expansion

\[
\prod_{j,\ell}4\sinh^2\pi(x_j-X_\ell)
=E_T^n\sum_{\lambda,\nu\subset r^m}
(-1)^{|\lambda|+|\nu|}
s_\lambda(z)s_\nu(z)
s_{\lambda'}(Z^{-1})s_{\nu'}(Z^{-1}).
\tag{35}
\]

The external coefficients do not advect. Their coefficient sums, the number of partitions, and their letter degrees give a total bound \(\exp[CNh(1+R)]\), exactly as in [wall-minor.md, equations (35)–(37)](wall-minor.md). Equation (34) therefore controls the entire cross factor by

\[
\frac{\exp\{CNh[1+A+R+(1+R)\epsilon]\}}
{h!N^{h/2}}
e^{-a_\theta U^2+C|U|}\|F\|_{\mathrm{ps}}.
\tag{36}
\]

For \(|u_\ell|=R\), the original external one-body Gaussian contributes \(\exp[-a_\theta(N-3)rR^2+CrR]\); the external Vandermonde costs at most \(\exp[Cr^2(1+R)]\). With \(A\le C_\kappa(1+R)\), these combine with (36) into

\[
\boxed{
\exp\left[-c_\kappa NrR^2
+C_\kappa N(r+1)(1+R)(1+\epsilon)\right]
\|F\|_{\mathrm{ps}},
\qquad r\ge1,
}
\tag{37}
\]

up to the explicit measure and Weyl normalizations belonging to the boundary hierarchy. The additional factor \(e^{-a_\theta U^2}\) may be retained; dropping it only weakens (37). A fixed sufficiently large cutoff makes the negative quadratic term dominate the linear cutoff loss.

For the physical scaling \(R\asymp\delta_{\mathrm{cmp}}/\beta\), (5) uses a Fourier weight \(e^{C\delta_{\mathrm{cmp}}k/\beta}\). Choose the compact width sufficiently small relative to the available modular Fourier strip, and require \((1+R)\epsilon\) small. Then the source still has an exponentially small weighted norm. The losses in (34)–(37) are polynomial in \(R\) inside the exponent; no constant of size \(e^{C/\beta}\) is being used to dominate an \(R^2\) Gaussian.

## Electric realization and remaining interface

If a specified completed affine electric cycle is pole-safe, is homologous to the straight affine hyperbolic cycle for every Laurent-polynomial insertion, has vanishing Ward boundary terms, and admits a strict integrable semilinear slope margin, then its integral equals (24). The proof is the fixed-rank Taylor recursion from (11), followed by the same analytic continuation and Fourier-approximation argument as in [wall-transport.md](wall-transport.md). Under those geometric hypotheses, (30), (34), and (36) are estimates for that signed completed electric integral.

Those hypotheses must be checked for the actual cycle. The zero-trace sign-preserving graph in [wall-contour.md](wall-contour.md) cannot simply be shifted by \(-T/m\). That operation changes the gamma arguments and may cross chiral poles. There is also a direct obstruction to copying its quadrant argument at fixed width: the affine imaginary hyperplane can contain a point with just one positive coordinate, while a bounded same-quadrant graph can supply at most one width unit of negative real trace. This is insufficient when \(|U|\cos\theta>A\).

Accordingly, this note establishes the affine transport algebra, the analytic magnetic comparison functional, and its cutoff-uniform inserted bound. It does not assert an unproved standalone geometric completion for every affine face. In a compact Ward comparison, its initial pure compact-minus-completed term and the explicit boundary source hierarchy remain to be controlled. No compact finite-\(\tau\) theorem is inferred from the magnetic bound alone.

## Fixed-FI product completion

There is a direct way to obtain the completed sparse estimate needed for a compact upper bound without constructing a bounded-strip affine trace cycle. Keep the FI parameter before its final integration:

\[
L=e^{i\theta}\ell,\qquad |\ell|\le L_0=qNR,
\qquad a=R\cos\theta,\qquad b=R\sin\theta,
\tag{38}
\]

where \(q>0\) is fixed and sufficiently small. Complete each electric segment independently by the clipped contour through \(-a+ib\) and \(a-ib\), with vertical tails in quadrants II and IV. Denote this contour by \(\gamma_{e,R}\). Its real parts remain in \([-a,a]\). The product cycle \(\gamma_{e,R}^m\) has no trace constraint.

At a tail point \(X=\eta[a-i(b+t)]\), \(\eta\in\{+1,-1\}\), \(t\ge0\), the modulus of its FI factor satisfies

\[
|e^{-\pi iLX}|\le e^{\pi|\ell|\cos\theta\,t}.
\tag{39}
\]

It is exactly one at \(t=0\). The gamma-reduced electric Gaussian has slope of order \(Na\), so (39) uses only a small fraction of that slope when \(q\) is small. A source with a small weighted Fourier norm adds only a small linear tail slope. The individual contours and their homotopies from the usual electric ray avoid the light poles on the one-sided physical mass domain. They also have a fixed pole gap near the imaginary-mass interval after a sufficiently small fixed enlargement. Consequently this is a genuine absolutely convergent completion for the low-FI window, with vanishing integration-by-parts caps. No affine translation is involved.

Write the completed \(U(m)\) functional as

\[
\mathcal Z_{m,N}^L[F]
=\frac1{m!}\int_{\gamma_{e,R}^m}
\prod_j e^{-\pi iKx_j^2-\pi iLx_j}\Gamma_h(x_j+\mu)^3
D_m(x)^2F\,d^mx.
\tag{40}
\]

For a periodic insertion it agrees with the inserted duality in [wall-minor.md, equation (10)](wall-minor.md), first for Laurent polynomials and then by the convergent bounded-strip approximation. For a semilinear insertion it is holomorphic in the source parameter on a neighborhood of \([0,1]\), provided the strict electric tail slope margin holds.

## Transport without moving the FI parameter

Use the uncentered source \(R_b=\sum_i x_i b(z_i;p,\mu)\). For a kernel \(c\), replace (7) by

\[
c_*=c(z_c;p,\mu),\qquad
u_c=-c_*/C_0,\qquad
d_c(z)=\frac{c(z;p,\mu)-c_*}{C(z)},\qquad
v_c(z)=d_c(z)-u_c.
\tag{41}
\]

Now

\[
c(z)=C(z)v_c(z)+u_cH(z),\qquad
d_c(z)H(z)=\frac{3(z+a_\mu)}{2N}
\frac{c(z)-c(z_c)}{z-z_c}.
\tag{42}
\]

There is no common \(\lambda\) and no trace-preserving condition. The gamma divisor still cancels. Direct differentiation gives the exact scalar

\[
S_c^L=\operatorname{div}v_c+\partial_\mu u_c
+(\mu-i)\mathcal E_m[d_cH]
-\pi iL\mathcal E_m[v_c]+v_c\cdot V.
\tag{43}
\]

Thus the Ward identity has the same form as (11), with \(S_c^T\) replaced by \(S_c^L\), the full product integral (40), and no FI derivative. In particular, \(L\) stays fixed throughout the evolution.

Work in the full kernel space; constant kernels are no longer immaterial. Define

\[
\begin{aligned}
\mathcal V_k(c)&=2\pi k\bigl(\mathcal E_m[z^kd_c]-u_cp_k\bigr),\\
\mathscr L_bc&=2\pi z v_c\partial_zb
+\sum_{k\ne0}\mathcal V_k(c)\partial_{p_k}b
+u_c\partial_\mu b,\\
c_s&=(I+s\mathscr L_b)^{-1}b,\qquad
G_s^L=S_{c_s}^L+s\mathcal E_m[v_{c_s}b].
\end{aligned}
\tag{44}
\]

The refined moment-velocity estimate, including the exceptional \(p_0=m\) contraction, proves the same rank-independent resolvent bound as before. On the virtual moment domain,

\[
\|c_s\|\le Ch\epsilon,\qquad
|u_s|+\|d_s\|\le Ch\epsilon/N,\qquad
|\mathcal E_m[v_s]|\le Ch\epsilon,
\qquad |G_s^L|\le Ch\epsilon(N+|\ell|).
\tag{45}
\]

Keeping the last estimate pointwise in \(\ell\), rather than replacing \(|\ell|\) by \(L_0\), is useful for the final Gaussian integral.

The initial characteristic contains \(N\) positive roots of \(Q_R\) and \(h\) negative magnetic letters, with

\[
R=e^{-\pi(L+3\mu_0)}.
\tag{46}
\]

It evolves by \(\dot\mu_s=-u_s\), \(\dot z_{\ell,s}=-2\pi z_{\ell,s}v_s(z_{\ell,s})\). The only Jacobian is again \((\partial_{\mu_0}\mu_s)^{-1}\). The exact density before transport is

\[
\mathcal P_{m,h}(L;\mu_0)
\prod_\alpha e^{\pi iKy_\alpha^2-\pi i(3i-L)y_\alpha}
\Gamma_h(i-\mu_0-y_\alpha)^3 D_h(y)^2,
\tag{47}
\]

with the explicit \(\mathcal P\) of [wall-minor.md, equation (5)](wall-minor.md). Multiplying (47) by \(e^{-\int_0^sG_t^Ldt}\), the common mass Jacobian, and the evolved test gives the fixed-FI characteristic formula for (40). The fixed-rank Taylor recursion, its strict electric majorant, and analytic continuation in the source parameter prove equality. Here those electric hypotheses hold on the product completion just constructed; they do not depend on an affine trace deformation.

## Joint magnetic and FI Gaussian

Put \(P=N-3\), and choose a magnetic half-width \(A\ge A_0\) such that

\[
A-\frac{\cos\theta\,L_0}{2P}\ge A_0.
\tag{48}
\]

For sufficiently small fixed \(q\), one can take \(A\le C(1+R)\), or simply \(A=a\) for sufficiently large \(R\). Keep the same clipped magnetic contour (26). The gamma-reduced quadratic for one coordinate is

\[
2Pxt+\ell(\sin\theta\,x+\cos\theta\,t).
\tag{49}
\]

Its exact algebraic completion of the square is

\[
\begin{aligned}
2Pxt+\ell(\sin\theta\,x+\cos\theta\,t)
&=2P(x-x_*)(t-t_*)-\frac{\sin2\theta}{4P}\ell^2,\\
x_*&=-\frac{\cos\theta}{2P}\ell,\qquad
t_*=-\frac{\sin\theta}{2P}\ell.
\end{aligned}
\tag{50}
\]

This is an inequality calculation on the original contour, not a contour or mass translation. In the centered coordinates the same path is an asymmetric clipped ray, and (48) leaves both distances from its center to its endpoints at least \(A_0\). The Vandermonde is invariant under this common algebraic centering. Its linear growth is therefore controlled by the centered coordinates, without an additional \(h^2|\ell|/N\) loss. The gamma linear remainder costs at most \(Ch|\ell|/P\) in addition to those coordinates.

The contact factor contains \(e^{\pi iL^2/4}\). Combining it with the \(h\) terms in (50) gives

\[
\exp\left[-\frac{a_\theta}{4}
\left(1-\frac hP\right)\ell^2\right],
\qquad a_\theta=\pi\sin2\theta.
\tag{51}
\]

Because \(h\le\kappa N\), this retains a fixed Gaussian margin. The remaining contact dependence linear in \(L\) costs \(e^{C|\ell|}\). Equations (28) and (50), including during the clipped-contour homotopy, then give

\[
\frac1{h!}\int |(47)|\,|d^hy|
\le |\mathcal P_{m,h}(0;\mu)|
\frac{e^{Ch^2+C|\ell|}C^h}{h!P^{h/2}}
\exp\left[-\frac{a_\theta}{4}
\left(1-\frac hP\right)\ell^2\right].
\tag{52}
\]

Constants are independent of \(R,A\) under (48). The root constant (46) obeys \(|\log|R||\le\pi|\ell|\cos\theta+C\); the same width margin places all complete roots within the available annulus. The low moments and the fixed-factor enlargement for high modes again give (4).

The common mass drift remains \(O(h\epsilon/N)\). Its density ratio is bounded by

\[
\exp\left[C\frac{h\epsilon}{N}
\left(N+|\ell|+h+\sum_\alpha|y_\alpha|\right)\right].
\tag{53}
\]

The last term is absorbed by the magnetic tail margin. Equations (45), (52), and (53) prove, with \(c_\kappa>0\),

\[
\boxed{
|\mathcal Z_{m,N}^L[e^{R_b}F]|
\le |\mathcal P_{m,h}(0;\mu)|
\frac{C^h e^{Ch^2+CNh\epsilon}}{h!N^{h/2}}
e^{-c_\kappa\ell^2+C(1+h\epsilon)|\ell|}
\|F\|_{\mathrm{ps}}.
}
\tag{54}
\]

In particular, integrating its right side over the low-FI window uses only a bounded Gaussian integral. The extra \(h\epsilon|\ell|\) costs \(e^{Ch^2\epsilon^2}\), which is absorbed by \(e^{CNh\epsilon}\). No factor \(NR\) from the window length is needed.

## Sparse exterior insertion before FI projection

Suppose \(r=h-1\) external coordinates lie on the electric vertical tails,

\[
X_\ell=\eta_\ell[a-i(b+t_\ell)],\qquad
\eta_\ell\in\{+1,-1\},\quad t_\ell\ge0,
\qquad Z_\ell=e^{2\pi X_\ell},\quad E=\prod_\ell Z_\ell.
\tag{55}
\]

Their exponential letters remain in a fixed annulus even when \(t_\ell\) is unbounded. The externalized source in the internal semilinear kernel therefore still has norm \(O(h\epsilon)\). Terms with an external linear coordinate become a periodic test in the internal variables. The relevant physical modular insertion satisfies the sufficient bound

\[
\|F_{\mathrm{ext}}\|_{\mathrm{ps}}
\le\exp\left[CN\epsilon+Ch^2\epsilon
+Ch\epsilon\sum_{\ell=1}^r(1+|X_\ell|)\right].
\tag{56}
\]

This follows directly by substituting the virtual moment bound \(O(h)D^{|k|}\) into the external one-body and pair kernels. Fourier weights include the fixed real endpoint width; the unbounded \(t_\ell\) occurs only through the explicitly displayed linear factor.

Before FI projection there is no affine determinant relation. The correct cross expansion is

\[
\prod_{j,\ell}4\sinh^2\pi(x_j-X_\ell)
=E^mD_e^{-r}
\sum_{\lambda,\nu\subset r^m}(-1)^{|\lambda|+|\nu|}
s_\lambda(z)s_\nu(z)
s_{\lambda'}(Z^{-1})s_{\nu'}(Z^{-1}),
\qquad D_e=\prod_jz_j.
\tag{57}
\]

Transport the determinant as the signed product of the evolving letters, denoted by \(\Pi_s\). It obeys

\[
\Pi_0=\frac{e^{-\pi(L+3\mu_0)}}{V_\times},\qquad
\frac{d}{ds}\log\Pi_s=-2\pi\mathcal E_m[v_s],\qquad
\Pi_s/\Pi_0=e^{O(h\epsilon)}.
\tag{58}
\]

The evolving positive letters need not continue to solve \(Q_{e^{-\pi(L+3\mu_s)}}=0\). In particular, replacing \(\Pi_s\) by that polynomial's product divided by the current holes would be incorrect. Equation (58) gives instead

\[
|\Pi_s^{-r}|
\le\exp[CArh+Cr|\ell|+Cr+Crh\epsilon].
\tag{59}
\]

The full stable Schur estimate (32) applies unchanged. The finite sum and the fixed external Schur coefficients in (57) cost at most \(e^{CNh(1+R)}\). Combining (54)–(59), and using the Gaussian to absorb \(r|\ell|\), proves the sparse completed-core estimate

\[
\boxed{
\left|\mathcal Z_{m,N}^L
\left[e^{R_b}F_{\mathrm{ext}}
\prod_{j,\ell}4\sinh^2\pi(x_j-X_\ell)\right]\right|
\le\frac{e^{CNh(1+R)+CNh\epsilon}}{h!N^{h/2}}
e^{-c_\kappa\ell^2}
e^{Ch\epsilon\sum_\ell t_\ell}.
}
\tag{60}
\]

The compact-mass contact bound \(|\mathcal P_{m,h}(0;\mu)|\le e^{CN}\) is included here. The factor \(C h\epsilon rR\) from (56) is absorbed in \(CNh(1+R)\) for \(\epsilon\le1\). All constants outside the displayed cutoff are uniform; (60) contains no \(e^{CR}\) constant multiplying \(Nh\).

For an external coordinate (55), the original one-body factor, its FI factor, and the mutual external Vandermonde satisfy a combined estimate of the form

\[
\exp\left[-cNrR^2-cNR\sum_\ell t_\ell
+Cr^2(1+R)+CrR\right],
\tag{61}
\]

after choosing \(q\) small enough in (38). To see why the endpoint Gaussian remains, use (39): the FI modulus is one at each endpoint and grows only with \(t_\ell\). Its slope \(\pi|\ell|\cos\theta\) is a fixed small fraction of the electric slope \(2\pi(N-3)a\). The last factor in (60) is absorbed by the same strict slope margin for small \(\epsilon\).

Thus each sparse exterior stratum, integrated over its vertical tails and the low-FI window with its exact Weyl normalization, is bounded by a polynomial measure factor times

\[
\boxed{
\exp\left[-c_\kappa NrR^2
+C_\kappa N(r+1)(1+R)+C_\kappa N(r+1)\epsilon\right],
\qquad 1\le r,\quad r+1\le\kappa N.
}
\tag{62}
\]

The exact product inclusion–exclusion coefficients, the dense exterior bound, and the high-FI compact estimate belong to [wall-boundary.md](wall-boundary.md). Equation (62) supplies the inserted sparse term. It does not require identification with the earlier balanced trace completion outside the low-FI window.

## Main-term normalization

When \(r=0\), one has \(m=n=N-1\), \(h=1\), and no cross determinant or Schur insertion. The \(R\)-dependent loss in (60) is absent. The precise useful specialization of (54) is

\[
\boxed{
\frac12\int_{-L_0}^{L_0}
\left|\mathcal Z_{n,N}^{e^{i\theta}\ell}[e^{R_b}F]\right|d\ell
\le C\,|\mathcal P_{n,1}(0;\mu)|\,
N^{-1/2}e^{CN\epsilon}\|F\|_{\mathrm{ps}}.
}
\tag{63}
\]

The factor \(1/2\) is the FI normalization in [wall-minor.md](wall-minor.md), and \(|dL|=d\ell\). The contact is exactly

\[
\begin{aligned}
\mathcal P_{n,1}(0;\mu)
&=\zeta^{(N-1)(N-2)}\exp\left[\frac{\pi i}{2}A_{n,1}(0;\mu)\right],\\
A_{n,1}(0;\mu)
&=-3N\mu^2+\frac92\mu^2+(6n-9)i\mu
-n^2+3n-\frac{11}{2}.
\end{aligned}
\tag{64}
\]

It has modulus one for purely imaginary \(\mu\). On a fixed complex mass compact set its modulus is bounded above and below by \(e^{\pm CN}\). Converting the delta-coordinate trace measure to the induced measure multiplies (63) by \(\sqrt n\), which cancels the displayed \(N^{-1/2}\) up to a bounded factor.

If the periodic modular factor obeys \(\|F\|_{\mathrm{ps}}\le e^{CN\eta}\), the main-term induced-measure upper bound is therefore

\[
C\,|\mathcal P_{n,1}(0;\mu)|\,e^{CN(\epsilon+\eta)}
\le e^{CN+CN(\epsilon+\eta)}.
\tag{65}
\]

This keeps the known contact normalization and does not introduce an \(NR\) loss at \(r=0\). The physical weighted norms may include explicit polynomial factors in \(1/\beta\); they remain exponentially small when the compact width leaves a strict modular Fourier margin. Together with the other two terms controlled in [wall-boundary.md](wall-boundary.md), (62) and (65) are the needed low-FI inputs for a compact upper estimate. They make no nonvanishing or relative lower-bound assertion.
