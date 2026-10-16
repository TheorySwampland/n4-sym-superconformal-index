# Cardy torus bound

Date: 2026-10-17. The exact positive model obtained by taking the modulus on the original holonomy contour cannot give a whole-torus upper bound touching the optimized Cardy pressure. A compact semicircle trial already exceeds that pressure by a fixed positive amount. This is a limitation of the absolute-integrand method, not evidence that the signed index exceeds the proposed pressure.

The second part develops a different contour mechanism. Unequal Gaussian weights in a Cauchy–Schwarz estimate give a quadratic loss for the pure squashed Chern–Simons integral near equal angles. Its extension to the full compact index requires the physical modular insertion and all contour boundaries; those requirements are kept explicit below.

## Positive compact obstruction

Let
\[
\boldsymbol\beta_{\rm sym}
=\left(\frac{2\beta}3,\frac{2\beta}3,\frac{2\beta}3,\beta\right),
\qquad t=\frac{\beta}{2\pi}.
\tag{1}
\]
Use the small negative stationary branch
\[
\tau_*=a_*+it,\qquad
a_*=-\frac{\xi}{2},\qquad
t=\frac{\sqrt3\,\xi}{2}
\sqrt{\frac{1-\xi}{1+3\xi}},
\tag{2}
\]
and put
\[
\Delta=\frac{1+2\tau_*}{3},\qquad
P_*(\beta)=\operatorname{Re}
\left(-\frac{\pi i\Delta^3}{\tau_*^2}\right).
\tag{3}
\]
These are the optimized phase and pressure in [cardy-phase-localization.md](cardy-phase-localization.md).

Write \(\mathcal C(\boldsymbol\beta)\) for the exact Haar-retaining positive variational upper model of [canonical-bound.md](canonical-bound.md). Define
\[
\vartheta=\arctan(-a_*/t),\qquad
A=\pi\sin(2\vartheta),\qquad
L=\sqrt{\frac2A}.
\tag{4}
\]

Then, for sufficiently small positive \(\beta\),

\[
\boxed{
\mathcal C(\boldsymbol\beta_{\rm sym})
\ge P_*(\beta)
+\frac12\log\frac{2\pi}{\sin(2\vartheta)}
-\frac34-\varepsilon_\beta,
}
\tag{5}
\]
where \(\varepsilon_\beta\to0\) exponentially fast as \(\beta\downarrow0\). In particular,
\[
\boxed{
\liminf_{\beta\downarrow0}
\left[\mathcal C(\boldsymbol\beta_{\rm sym})-P_*(\beta)\right]
\ge
\frac12\log\frac{4\pi}{\sqrt3}-\frac34
=0.2408590513\ldots .
}
\tag{6}
\]

An explicit conservative version is
\[
\boxed{
\mathcal C(\boldsymbol\beta_{\rm sym})
\ge P_*(\beta)+0.16,
\qquad 0<\beta\le\frac{\pi}{12}.
}
\tag{7}
\]
The same lower bounds hold for the large-rank pressure of the absolute index integrand at the single optimized phase. No additional maximization over fugacity phases is needed.

## Scalar and compact trial

The physical holonomies for the trial measure are
\[
u=|\tau_*|y,\qquad
x=\frac{iu}{\tau_*}=e^{-i\vartheta}y.
\tag{8}
\]
The exact central pair reduction in [clump-contour.md, equations (34)–(37)](clump-contour.md) has unordered-pair scalar
\[
K_{\tau_*}
=\exp\left(
-\frac{2\pi i\Delta^3}{\tau_*^2}
+\frac{5\pi i}{6}\right),
\qquad
\frac12\log|K_{\tau_*}|=P_*(\beta).
\tag{9}
\]

The quadratic pair term is
\[
\operatorname{Re}\left(\frac{\pi i(u-v)^2}{\tau_*^2}\right)
=-A(y-z)^2.
\tag{10}
\]
For a centered probability measure \(\mu\) on the real \(y\) line, the factor \(1/2\) from unordered pairs converts this to
\(-A\int y^2\,d\mu(y)\).
The square of the hyperbolic Vandermonde contributes
\(\iint\log|2\sinh(\pi e^{-i\vartheta}(y-z))|\,d\mu(y)d\mu(z)\).

Consequently the exact positive variational energy at the optimized fugacity phase is
\[
\begin{aligned}
\mathcal E_\beta(\mu)
={}&P_*(\beta)-A\int y^2\,d\mu(y)\\
&+\iint
\log\left|2\sinh\!\left(\pi e^{-i\vartheta}(y-z)\right)\right|
\,d\mu(y)d\mu(z)
+\operatorname{Re}\mathcal R_\beta(\mu).
\end{aligned}
\tag{11}
\]
This formula is used only when the scaled support lies inside the central modular chamber. The exact modular identities behind it are [González Lezcano–Hong–Liu–Pando Zayas, equations (143)–(145)](https://arxiv.org/html/2007.12604v3#A1.SS2). The Cartan factors, Pochhammer factors, coordinate Jacobian, and Weyl factorial contribute \(o(N^2)\) at fixed \(\beta\); (9) includes the full pair scalar at order \(N^2\). Thus (11) is measured relative to the full \(P_*\), not merely its leading \(\beta^{-2}\) term.

Take the compact semicircle
\[
d\mu_A(y)=\frac A\pi\sqrt{L^2-y^2}\,
\mathbf1_{|y|\le L}\,dy,
\qquad L^2=\frac2A.
\tag{12}
\]
Its elementary integrals are
\[
\int y^2\,d\mu_A(y)=\frac1{2A},\qquad
\iint\log|y-z|\,d\mu_A(y)d\mu_A(z)
=-\frac14-\frac12\log(2A).
\tag{13}
\]

For \(0\le\vartheta\le\pi/4\) and real \(v\),
\[
|\sinh(e^{-i\vartheta}v)|\ge|v|.
\tag{14}
\]
Indeed,
\[
|\sinh(e^{-i\vartheta}v)|^2
=\frac{\cosh(2v\cos\vartheta)-\cos(2v\sin\vartheta)}2.
\]
The quadratic term is \(v^2\). Every higher Taylor coefficient is nonnegative: for even powers of the cosine expansion one uses
\(\cos\vartheta\ge\sin\vartheta\), and the remaining coefficients are sums.

Applying (14) in (11), and then (13), gives
\[
\begin{aligned}
\mathcal E_\beta(\mu_A)-P_*
&\ge
-\frac12+\log(2\pi)
-\frac14-\frac12\log(2A)
-|\mathcal R_\beta(\mu_A)|\\
&=
\frac12\log\frac{2\pi}{\sin(2\vartheta)}
-\frac34-|\mathcal R_\beta(\mu_A)|.
\end{aligned}
\tag{15}
\]

For the small branch in (2), \(\vartheta\to\pi/6\). Its compact support has physical width \(O(\beta)\), so it remains strictly inside the central chart for all sufficiently small \(\beta\). Taking \(\varepsilon_\beta\ge|\mathcal R_\beta(\mu_A)|\) proves (5)–(6).

## Explicit remainder allowance

Let \(\alpha_m,\gamma_m\) be the exact periodic and affine coefficients in [cardy-lower.md, equation (19)](cardy-lower.md). On the support of (12), \(|x_i-x_j|\le2L\), so
\[
|\mathcal R_\beta(\mu_A)|
\le
\varepsilon_\beta
:=
\sum_{m\ge1}
\left(|\alpha_m|+2L|\gamma_m|\right)e^{4\pi Lm}.
\tag{16}
\]

For \(0<t\le1/24\), the optimized branch obeys
\[
\frac{\pi}{6}\le\vartheta\le\frac{\pi}{4},\qquad L<1.
\]
In particular \(2|\tau_*|L<1/3\), so every pair in the compact trial lies in the central chamber. Put
\[
q_0=\left|e^{-2\pi i\Delta/\tau_*}\right|.
\]
Balancing gives \(|r|=q_0^2\), \(|h|=q_0^3\), while
\[
q_0
=\exp\left[-\frac{2\pi t}{3(a_*^2+t^2)}\right]
\le e^{-\pi/(3t)}.
\tag{17}
\]
The explicit coefficient formulas and their continued \(m\) derivative give the sufficient elementary bounds
\[
|\gamma_m|\le\frac{6q_0^m}{m},\qquad
|\alpha_m|\le\frac{14q_0^m}{tm}.
\tag{18}
\]
For example the logarithms entering that derivative satisfy
\[
|\log h|\le\frac{2\pi}{t},\qquad
|\log T|\le\frac{2\pi}{3t}+\frac{4\pi}{3},\qquad
|\log r|\le\frac{4\pi}{3t}+\frac{4\pi}{3}.
\]
The factors \(1-h^m\) are uniformly separated from zero in this range.

Since \(L<1\) and \(t\le1/24\),
\[
q_0 e^{4\pi L}\le e^{-\pi/(6t)}.
\]
Summing (16) yields
\[
\boxed{\varepsilon_\beta\le
\frac{52}{t}e^{-\pi/(6t)}.}
\tag{19}
\]
The right side increases on \(0<t\le1/24\) and is less than \(0.00436\) at the endpoint. The non-error term in (15) is at least
\(\frac12\log(2\pi)-\frac34>0.16893\).
This proves the conservative gap \(0.16\) in (7).

## Absolute integral

Let \(Z_{N,\mathrm{abs}}\) be the positive integral obtained by replacing the original index integrand at the optimized phase by its modulus, with the original Haar normalization. Reweight its flat eigenvalue representation by the product law obtained by pushing (12) through \(u=|\tau_*|y\). Jensen's inequality gives
\[
\log Z_{N,\mathrm{abs}}
\ge N^2\mathcal E_\beta(\mu_A)-O_\beta(N\log N).
\tag{20}
\]

The pair logarithm is integrable against the semicircle product measure. Its expected sum is \(N(N-1)/2\) times the pair average. The density entropy, Cartan factors, and normalization costs grow at most as \(O_\beta(N\log N)\). These observations prove (20) directly; no positive-model saddle theorem or large-deviation principle is needed.

The absolute adjoint integrand is invariant under a common eigenvalue rotation. Factoring that center and the rank-independent abelian index changes no \(N^2\) rate, so the same conclusion holds for \(SU(N)\). Thus the gap is also a gap between \(P_*\) and the actual original-contour total variation, not just a relaxation of the Haar moment constraints.

The formal complex Cardy phase envelope studied in cardy-phase-localization.md is a different optimization. Its value can be \(P_*\) while (20) is strictly larger. The latter maximizes a real modulus over holonomy measures and has discarded the phase cancellation responsible for the signed canonical result.

## Exact positive Gaussian norm

The central positive norm has an additional exact description. For \(0<\vartheta<\pi/2\), put \(s_\vartheta=\sin(2\vartheta)\) and define
\[
\mathcal A_N(\vartheta)
=\frac1{N!}\int_{\mathbb R^N}
e^{-\pi N s_\vartheta\sum_i y_i^2}
\left|\Delta_1(e^{-i\vartheta}y)\right|^2\,d^Ny.
\tag{21}
\]
Andreief's identity gives the Hermitian Gram matrix
\[
G_{jk}
=(Ns_\vartheta)^{-1/2}
\exp\left[
\frac{\pi(e^{-i\vartheta}\rho_j+
e^{i\vartheta}\rho_k)^2}{Ns_\vartheta}\right].
\]
Extracting its diagonal factors and evaluating the remaining real exponential determinant gives
\[
\boxed{
\mathcal A_N(\vartheta)
=(Ns_\vartheta)^{-N/2}
e^{\frac{\pi}{6}\cot(2\vartheta)(N^2-1)}
\prod_{j=1}^{N-1}
\left[2\sinh\frac{\pi j}{Ns_\vartheta}\right]^{N-j}.
}
\tag{22}
\]

Its pressure is
\[
\begin{aligned}
\mathcal F_{\rm abs}(\vartheta)
&=\lim_{N\to\infty}N^{-2}\log\mathcal A_N(\vartheta)\\
&=\frac{\pi\cos^3\vartheta}{6\sin\vartheta}
+\frac{s_\vartheta^2}{4\pi^2}
\left[\zeta(3)-\operatorname{Li}_3(e^{-2\pi/s_\vartheta})\right]>0.
\end{aligned}
\tag{23}
\]
This follows by a Riemann sum in (22) and
\(\log(2\sinh v)=v+\log(1-e^{-2v})\).
The convergence error is \(O_\Theta(N\log N)\) before division by \(N^2\), uniformly when \(\vartheta\) lies in a compact subinterval \(\Theta\subset(0,\pi/2)\).

At \(\vartheta=\pi/6\),
\[
\mathcal F_{\rm abs}(\pi/6)=0.7029976814411112\ldots .
\tag{24}
\]
The induced trace-hyperplane norm is
\(\sqrt{Ns_\vartheta}\,\mathcal A_N\), while the signed pure trace integral has modulus \(\sqrt N\). Hence their exact ratio is
\(\sqrt{s_\vartheta}\,\mathcal A_N\), with the same positive pressure. This computation describes the completed positive Gaussian model; the explicit compact theorem (5) uses only the semicircle trial and does not assume an interchange of compact and completed integrals.

## Gaussian splitting near unequal angles

Use the squashing parameter \(b\) of [squashed-core.md](squashed-core.md), and distinguish it from the temperature \(t\) in (1). For a Gaussian coefficient \(g>0\) and a complex number \(\alpha\ne0\), define
\[
\mathcal G_N(g,\alpha)
=\frac1{N!}\int_{\mathbb R^N}
e^{-\pi Ng\sum_i y_i^2}
|\Delta_\alpha(y)|^2\,d^Ny.
\tag{25}
\]
The same determinant calculation gives
\[
\boxed{
\mathcal G_N(g,\alpha)
=(Ng)^{-N/2}
\exp\left[
\frac{\pi\,\operatorname{Re}(\alpha^2)}{6g}(N^2-1)
\right]
\prod_{j=1}^{N-1}
\left[2\sinh\frac{\pi|\alpha|^2j}{Ng}\right]^{N-j}.
}
\tag{26}
\]

At fixed \(g,\alpha\), its pressure is
\[
\boxed{
\mathscr G(g,\alpha)
=\frac{\pi(\operatorname{Re}\alpha)^2}{3g}
-\frac{\pi g}{12|\alpha|^2}
+\frac{g^2}{4\pi^2|\alpha|^4}
\left[\zeta(3)-\operatorname{Li}_3(e^{-2\pi|\alpha|^2/g})\right].
}
\tag{27}
\]

On the ray \(x=e^{-i\theta}y\), let
\[
\gamma=\sin(2\theta)>0,\qquad
\alpha_1=be^{-i\theta},\quad
\alpha_2=b^{-1}e^{-i\theta}.
\]
For any positive \(g_1,g_2\) with \(g_1+g_2=2\gamma\), Cauchy–Schwarz gives the actual finite-rank integral estimate
\[
\boxed{
|Z_{N,b}[1]|
\le
\left[\mathcal G_N(g_1,\alpha_1)
\mathcal G_N(g_2,\alpha_2)\right]^{1/2}.
}
\tag{28}
\]
More precisely the right side bounds the total variation of the pure squashed density on that ray. Allowing unequal \(g_1,g_2\) is essential to the quadratic estimate; equal weights lose more.

## Uniform pure-core quadratic bound

Write
\[
b=e^{a+i\eta},\qquad |a|\le a_0,\quad |\eta|\le\eta_0,
\tag{29}
\]
where \(\eta_0>0\) is a sufficiently small fixed constant. The exact signed framing pressure is
\[
J(a,\eta)=\frac{\pi}{6}\sinh(2a)\sin(2\eta),
\qquad
\log|Z_{N,b}[1]|=(N^2-1)J(a,\eta).
\tag{30}
\]

There are constants \(C,\kappa>0\), independent of \(N,a,\eta\) in this range, and an explicit Gaussian ray \(\Gamma_{N,b}\), such that
\[
\boxed{
\log\frac{
\displaystyle\frac1{N!}\int_{\Gamma_{N,b}^N}
\left|e^{-\pi iN\sum x_i^2}
\Delta_b(x)\Delta_{1/b}(x)\,d^Nx\right|
}{|Z_{N,b}[1]|}
\le C N^2\eta^2+C N\log(2N).
}
\tag{31}
\]
The same upper bound holds for the induced trace-hyperplane integrals. In particular it is uniform when \(\eta=\eta_N\) tends to zero arbitrarily quickly. Since \(|\eta|\le|\log b|\), it has the requested quadratic dependence on the angular splitting for the pure core.

Here is the explicit construction and proof. Set
\[
d=|\eta|+\frac{\kappa}{N},\qquad
\theta=\frac{\pi}{2}-d,\qquad
\gamma=\sin(2d),\qquad
g_1=\gamma+\sin(2\eta),\quad
g_2=\gamma-\sin(2\eta).
\tag{32}
\]
Choose, for example, \(\kappa=1/8\) and then \(\eta_0\) small enough that every angle in (32) stays in \((0,\pi/2)\). Both \(g_j\) are positive and
\[
\frac cN\le g_j\le C\left(|\eta|+\frac1N\right).
\tag{33}
\]
Use \(\Gamma_{N,b}=e^{-i\theta}\mathbb R\) in (28).

To evaluate its loss, write \(A_0=e^{2a}\),
\[
c=\cos(2d),\qquad
s=\frac{g_1-g_2}{2},\qquad
f(v)=\zeta(3)-\operatorname{Li}_3(e^{-v}),
\]
and
\[
\mathscr H
=\frac12\left[
\mathscr G(g_1,be^{-i\theta})
+\mathscr G(g_2,b^{-1}e^{-i\theta})\right].
\]
A direct rearrangement of (27) gives the exact positive-square identity
\[
\begin{aligned}
\boxed{\mathscr H-J}
={}&\frac{\pi}{24}
\left(\frac{A_0}{g_1}+\frac{A_0^{-1}}{g_2}\right)
\left[(c-\cos2\eta)^2+(s-\sin2\eta)^2\right]\\
&+\frac1{8\pi^2}\left[
g_1^2A_0^{-2}f(2\pi A_0/g_1)
+g_2^2A_0^2f(2\pi A_0^{-1}/g_2)\right].
\end{aligned}
\tag{34}
\]
Every displayed term is nonnegative. For the split (32),
\(s=\sin2\eta\), and
\[
|c-\cos2\eta|
\le C N^{-1}\left(|\eta|+N^{-1}\right).
\]
Since \(0<f(v)<\zeta(3)\), equations (33)–(34) imply
\[
\mathscr H-J\le C\eta^2+\frac C{N^2}.
\tag{35}
\]

It remains to control the finite-rank product error uniformly, rather than first taking \(N\to\infty\) at a fixed nonzero splitting. Formula (26) is equivalently
\[
\begin{aligned}
\log\mathcal G_N(g,\alpha)
={}&-\frac N2\log(Ng)
+\frac{\pi(\operatorname{Re}\alpha)^2}{3g}(N^2-1)\\
&+\sum_{j=1}^{N-1}(N-j)
\log\left(1-e^{-qj/N}\right),
\qquad q=\frac{2\pi|\alpha|^2}{g}.
\end{aligned}
\tag{36}
\]
The function
\((1-x)\log(1-e^{-qx})\) is negative and increasing on \((0,1)\). Its right-Riemann error \(R_N(q)\) therefore satisfies
\[
0\le R_N(q)
\le
N\left[1+\log\left(1+\frac Nq\right)\right].
\tag{37}
\]
One may obtain the last bound by integrating over the first interval and using
\(1-e^{-v}\ge v/(1+v)\).
It follows that
\[
\log\mathcal G_N(g,\alpha)-N^2\mathscr G(g,\alpha)
=-\frac N2\log(Ng)
-\frac{\pi(\operatorname{Re}\alpha)^2}{3g}
+R_N(q).
\tag{38}
\]
With (33), the first term is bounded above by \(CN\), the second is nonpositive, and the last is \(O(N\log(2N))\), uniformly in all current parameters. Applying (38) to both Gram factors in (28), then using (30) and (35), proves (31).

For trace projection, the absolute center Gaussian on this ray contributes \((N\gamma)^{-1/2}\), while the signed center Gaussian has modulus \(N^{-1/2}\). The trace absolute-to-signed ratio is consequently \(\sqrt\gamma\) times the untraced ratio. Since \(\gamma\le1\), the same bound holds.

There is also a useful fixed-splitting limit. For \(\eta>0\), let \(d\downarrow\eta\), \(g_2\downarrow0\), \(g_1\uparrow2\sin2\eta\). Then the second alphabet is purely imaginary and the square in (34) vanishes. For \(\eta<0\), exchange the two alphabets. Writing
\[
r=e^{2a\,\operatorname{sgn}\eta},\qquad
\gamma_\eta=\sin(2|\eta|),
\]
the limiting pressure loss is
\[
\boxed{
\frac{\gamma_\eta^2}{2\pi^2r^2}
\left[\zeta(3)-\operatorname{Li}_3
\left(e^{-\pi r/\gamma_\eta}\right)\right]
=\frac{2\zeta(3)}{\pi^2}
e^{-4a\,\operatorname{sgn}\eta}\eta^2+O(\eta^4).
}
\tag{39}
\]
The finite-\(N\) floor in (32) is essential for a bound uniform at \(\eta=0\); taking a Gram weight to zero at fixed \(N\) would leave a divergent center prefactor. Unequal Gaussian weights are what remove the larger loss obtained from the equal-weight Cauchy–Schwarz estimate.

## Periodic insertion at the equal-angle endpoint

The constant source error \(O(\epsilon_\beta N^2)\) from a pointwise modulus estimate is too large for a touching upper bound at fixed \(\beta\). A useful endpoint fact shows why that error need not be paid after a suitable periodic reduction.

At \(b=1\), consider a purely imaginary Gram integral with \(g=c/N\), where \(c>0\) stays in a fixed compact interval. Since its squared sine Vandermonde is periodic in each \(y_i\), folding the Gaussian over integer translates gives exactly
\[
\mathcal G_N(c/N,-i)
=\mathbb E_{\mathrm{Haar},U(N)}
\prod_{i=1}^N W_c(t_i),
\qquad
W_c(t)=\sum_{\ell\in\mathbb Z}
e^{-\pi c(t+\ell)^2}.
\tag{40}
\]
Here the Haar eigenangles are \(t_i\in[0,1)\). The positive function \(W_c\) is analytic on a uniform strip. Put
\[
V_c(t)=\log W_c(t)=\sum_{m\in\mathbb Z}V_m e^{2\pi imt}.
\]
Its Fourier coefficients have uniform exponential decay.

For a finite family of complex \(t_m\), the Schur expansion and the Cauchy identity give the elementary Haar inequality
\[
\mathbb E_{\mathrm{Haar}}
\exp\left(2\operatorname{Re}\sum_{m\ge1}t_mp_m\right)
\le\exp\left(\sum_{m\ge1}m|t_m|^2\right).
\tag{41}
\]
The sum over representations with at most \(N\) rows is bounded by the unrestricted Cauchy sum. Jensen's inequality also gives
\(\mathbb E_{\mathrm{Haar}}\prod_iW_c(t_i)\ge e^{NV_0}\).
Combining these two facts proves, for the normalized weighted measure in (40),
\[
\mathbb E_c
\exp\left(2\operatorname{Re}\sum_{m\ge1}t_mp_m\right)
\le
\exp\left[
C_V+
2\operatorname{Re}\sum_{m\ge1}m\overline{V_m}t_m
+\sum_{m\ge1}m|t_m|^2\right],
\tag{42}
\]
where \(C_V=\sum_{m\ge1}m|V_m|^2<\infty\).

Let \(w_m\ge0\), \(\sum_m mw_m<\infty\), and choose
\(\epsilon\sup_m(mw_m)<1/2\).
Integrating (42) against independent complex Gaussians yields
\[
\boxed{
\sup_N\,
\mathbb E_c\exp\left(\epsilon\sum_{m\ge1}w_m|p_m|^2\right)
<\infty.
}
\tag{43}
\]
For example the resulting bound is
\[
e^{C_V}\prod_{m\ge1}(1-\epsilon mw_m)^{-1}
\exp\left[
\sum_{m\ge1}
\frac{\epsilon w_m m^2|V_m|^2}{1-\epsilon mw_m}\right].
\]
Finite-mode approximation and monotone convergence justify the infinite sum. Thus a sufficiently small positive quadratic periodic source has no \(N^2\) cost in this endpoint Gram ensemble.

## Remaining compact insertion problem

Equation (31) is an actual cancellation-sensitive upper construction for the pure completed core. Combined with its exact scalar normalization, it has the desired form
\[
N^{-2}\log|\text{pure core}|
\le\operatorname{Re}\mathcal F
+C|\log b|^2+O\!\left(\frac{\log(2N)}N\right).
\tag{44}
\]
It does not yet prove (44) for the full index.

Two specific steps remain.

* The exact physical modular source must be retained on a finite analytic contour domain. For complex \(b\), the two fixed Fourier strips have bounded intersection, as proved in squashed-core.md. Its individual ladder coefficients also diverge as \(b\to1\), although their grouped compact value is analytic. Extending the two Fourier series separately to the full ray in (31), or completing an exponential Fourier truncation term by term, is not justified.
* A deformation of the original compact contour must keep every connector and every crossed-divisor contribution. The positive Gaussian estimate bounds any retained subchain of its ray, but says nothing by itself about those other contour pieces.

A precise sufficient insertion estimate can be formulated without an unspecified analytic-continuation argument. After the equal-angle affine source has been removed with its full Jacobian and Vandermonde factors, suppose the remaining periodic factor is controlled by a small positive quadratic power-sum expression. For the two positive Gram measures, it would suffice to prove a linear-statistic estimate of the form
\[
\mathbb E_{N,b}
\exp\left(2\operatorname{Re}\sum_m t_m(p_m-\nu_m)\right)
\le C_N\exp\left(C\sum_m m|t_m|^2\right),
\]
\[
\sum_mw_m|\nu_m|^2\le C N^2|\log b|^2+C,\qquad
\log C_N=O(N\log(2N)).
\tag{45}
\]
The Gaussian argument used for (43) would then give a quadratic insertion cost
\[
\log\mathbb E_{N,b}
e^{\epsilon_\beta\sum_mw_m|p_m|^2}
\le C\epsilon_\beta N^2|\log b|^2+O(N\log(2N)).
\tag{46}
\]
Equation (42) proves this type of estimate at the exact equal-angle endpoint. It has not been proved here for the active unequal-angle Gram ensemble, nor has the exact transformed physical source been placed in the required quadratic class.

The negative spin-difference Hessian of the formal Cardy action has size \(1/\beta^2\) when expressed in \(\log b\). Therefore a bound with the loss in (44)–(46), together with valid estimates of all other contour terms, could be absorbed by the formal phase gap at sufficiently small fixed \(\beta\). A constant positive loss, even exponentially small in \(1/\beta\), would not suffice for that touching argument. Holomorphy and angular-exchange symmetry alone do not supply the missing quadratic estimate: even entire families such as \(1+e^{CN^2}\zeta^2\) rule out that shortcut.

## Compact pure-core variant

There is a useful finite-contour version that avoids sending the nearly imaginary alphabet to infinity at all. Fix \(L\ge1\), and for \(\eta\ne0\) put
\[
\theta=\frac{\pi}{2}-|\eta|,\qquad
\gamma=\sin(2|\eta|),\qquad
\Gamma_{b,L}=e^{-i\theta}[-L,L].
\tag{47}
\]
At \(\eta=0\), use the imaginary segment. One of
\(be^{-i\theta}\) and \(b^{-1}e^{-i\theta}\) is purely imaginary. Call it \(\alpha_{\rm flat}\), and call the other \(\alpha_{\rm act}\).

In the compact Cauchy–Schwarz estimate, give the flat determinant Gaussian weight zero and the active determinant all the weight \(2\gamma\). The zero-weight compact Gram matrix has diagonal entries \(2L\), so Hadamard's inequality gives
\[
\frac1{N!}\int_{[-L,L]^N}
|\Delta_{\alpha_{\rm flat}}(y)|^2\,d^Ny
\le(2L)^N.
\tag{48}
\]
Therefore
\[
\begin{aligned}
&\frac1{N!}\int_{\Gamma_{b,L}^N}
\left|e^{-\pi iN\sum x_i^2}
\Delta_b(x)\Delta_{1/b}(x)\,d^Nx\right|\\
&\hspace{2cm}\le
(2L)^{N/2}
\left[
\frac1{N!}\int_{[-L,L]^N}
e^{-2\pi N\gamma\sum y_i^2}
|\Delta_{\alpha_{\rm act}}(y)|^2\,d^Ny
\right]^{1/2}.
\end{aligned}
\tag{49}
\]

For \(|\eta|\ge1/N\), enlarge only the active positive integral to the whole real line. Its Gaussian coefficient is at least \(c/N\), so (36)–(38) apply uniformly. The pressure part is exactly the boundary split in (39), hence differs from \(J(a,\eta)\) by at most \(C\eta^2\).

For \(|\eta|<1/N\), retain both compact intervals. Since
\(|\operatorname{Re}\alpha_{\rm act}|\le C|\eta|\), the active Gram diagonal is at most
\[
2L\exp(C|\eta|NL).
\]
Its determinant is at most
\((2L)^N\exp(C|\eta|N^2L)\).
This is \(\exp[O_L(N)]\) in the current range. Also
\((N^2-1)|J(a,\eta)|=O(N)\).
Both cases prove the compact bound
\[
\boxed{
\log\frac{
\displaystyle\frac1{N!}\int_{\Gamma_{b,L}^N}
\left|e^{-\pi iN\sum x_i^2}
\Delta_b(x)\Delta_{1/b}(x)\,d^Nx\right|
}{|Z_{N,b}[1]|}
\le C N^2\eta^2+C_LN\log(2N).
}
\tag{50}
\]
This is uniform at arbitrarily small splitting, and uses no infinite common Fourier strip. At \(\eta=0\), the Gaussian on the imaginary segment has modulus one and the two compact Gram bounds directly give the subleading cost.

The corresponding trace-hyperplane bound follows by a short center thickening. If \(\sum_i y_i=0\) and \(|y_i|\le L\), translate by \(|c|\le1/N\); the translated configuration lies in the expanded cube \([-L-1/N,L+1/N]^N\). The Vandermonde product is unchanged, while the absolute Gaussian gains
\(\exp[-\pi N^2\gamma c^2]\ge e^{-\pi}\).
The coarea factor is \(\sqrt N\,dc\). Hence
\[
\mathcal A^{H}_{N,b}(L)
\le C\sqrt N\,\mathcal A^{U}_{N,b}(L+1/N).
\tag{51}
\]
The signed pure trace modulus is \(\sqrt N\,|Z_{N,b}[1]|\), so the same normalized bound (50) holds.

Equation (50) is directly suited to a finite central chain. Its remaining use for the full index is precisely the source and connector problem described above: the estimate bounds a specified compact ray piece, and does not assert that the original contour equals that piece.

## Affine source on a repeated lift

The affine term cannot in general be included in the endpoint estimate (43). There is an explicit positive-pressure obstruction on an undeformed imaginary segment, even though every coefficient of that term is exponentially small.

At the equal-angle endpoint set \(x=-iy\), with \(y\) real. For a probability measure \(\mu\), define
\[
p_m=\int e^{2\pi imy}\,d\mu(y),\qquad
q_m=\int y e^{2\pi imy}\,d\mu(y).
\]
The continuum versions of the pair modes in [cardy-lower.md, equation (10)](cardy-lower.md) are
\[
P_m/N^2=|p_m|^2,\qquad
L_m/N^2=-2i\operatorname{Im}(q_m\overline{p_m}).
\tag{52}
\]
The pure Gaussian has unit modulus on this segment. The sine Vandermonde energy is
\[
\iint\log|2\sin\pi(y-z)|\,d\mu(y)d\mu(z)
=-\sum_{m\ge1}\frac{|p_m|^2}{m}.
\tag{53}
\]
Thus it controls the folded measure, while \(q_m\) also detects how that measure is distributed among different real lifts of the same circle.

Fix a positive integer \(m\), and take the positive density
\[
d\mu_r(y)=\frac{1+2r\cos(2\pi my)}2\,
\mathbf1_{[-1,1]}(y)\,dy,
\qquad |r|<\frac12.
\tag{54}
\]
All nonzero positive-frequency moments vanish except \(p_m=r\). A direct integral gives
\[
q_m=-\frac{i}{2\pi m}-\frac{ir}{4\pi m},\qquad
L_m/N^2=\frac{ir}{\pi m}+\frac{ir^2}{2\pi m}.
\tag{55}
\]
Let \(\alpha_m,\gamma_m\) denote the exact periodic and affine coefficients used in (16), and put
\[
v_m=\operatorname{Im}\gamma_m,\qquad
D_m=\frac1m-\operatorname{Re}\alpha_m+\frac{v_m}{2\pi m}.
\]
Equations (52)–(55) give the exact continuum pressure relative to the pure central scalar:
\[
\mathcal E_{\rm lift}(\mu_r)
=-\frac{v_m}{\pi m}r-D_mr^2.
\tag{56}
\]
No other source mode contributes. The subtraction of one in \(P_m-1\) has no effect at order \(N^2\).

For sufficiently small coefficients, \(D_m>0\) and the optimizing
\(r=-v_m/(2\pi mD_m)\) lies in \((-1/2,1/2)\). Consequently, whenever \(v_m\ne0\),
\[
\boxed{
\sup_\mu\mathcal E_{\rm lift}(\mu)
\ge\frac{v_m^2}{4\pi^2m^2D_m}>0.
}
\tag{57}
\]
For example, if \(|m\alpha_m|+|v_m|/(2\pi)\le1/2\), the right-hand side is at least \(v_m^2/(6\pi^2m)\). The exact equal-flavor coefficient is
\[
\gamma_m=-\frac{3t^m}{m(1+t^m+t^{2m})},\qquad
t=e^{-2\pi i\Delta/\tau},
\tag{58}
\]
so \(v_m\ne0\) occurs for generic allowed \(\tau\). This is a generic obstruction, with no assertion of a positive gap at the exceptional phases where all relevant \(\gamma_m\) are real.

Equation (57) is also a lower bound for the large-rank pressure of the actual absolute integrand on this compact imaginary segment. Apply Jensen's inequality to the product measure \(\mu_r^{\otimes N}\); its density is bounded above and below, and the logarithmic collision singularities are integrable. The entropy and Weyl-factor corrections are \(O(N\log(2N))\). The affine and periodic series converge uniformly on the segment at sufficiently small fixed \(\beta\). For trace projection, subtract the empirical center: the differences and the absolute integrand are unchanged, the resulting coordinates lie in \([-2,2]\), and the center integration contributes only a subleading factor. Thus the same obstruction holds for a sufficiently long compact trace segment.

This result concerns the undeformed absolute contour. It is compatible with the exact signed equal-angle result and with the periodic normal form in cardy-lower.md. It explains precisely why replacing the original affine source by a positive quadratic periodic source requires a valid analytic change of variables, including its Jacobian and shifted Vandermonde factors.
