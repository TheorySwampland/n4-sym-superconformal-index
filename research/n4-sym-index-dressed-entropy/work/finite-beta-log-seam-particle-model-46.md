# Universal particle correction at a logarithmic seam

Date: 2026-10-25. The order-one particle force at a logarithmic color junction has an explicit universal correction. It works for every shifted mass lattice whose phase stays in a compact subset of \((0,1)\). At a fixed label, the required position change is \(O_M((N\log^2N)^{-1})\), one logarithmic factor smaller than the local particle gap. The correction is obtained by solving a discrete Cauchy equation exactly; it is not a soft-edge approximation.

The input is the [positive pure-band contour](finite-beta-pure-band-positive-contour-45.md), its [complete density decomposition](finite-beta-fast-mixture-complete-source-filling-45.md), and the all-rank global mass grid and quadrature estimate in [the raw residual calculation](finite-beta-pure-band-quantile-residual-46.md). The result below cancels the full limiting force at every fixed microscopic label. It does not prove the global Jacobian inverse, an exact finite-rank critical array, or original-cycle incidence.

## The common local germ

Fix a sufficiently large stage \(M\), a true seam at folded position \(z_0\) and mass coordinate \(T\), and the original regulator \(\delta_N=\beta/N^2\). Constants below can depend on this fixed stage, but all source modes and the original regulator are retained. Write

\[
 w(t)=\Phi_N(T+t)-z_0,
 \qquad a_n=N(t_n-T)=n+\nu,
 \qquad n\in\mathbb Z,
 \qquad \nu\in[\nu_0,1-\nu_0].
 \tag{1}
\]

Only the labels lying in a fixed seam collar occur in a finite array. The global phase selection in the raw residual note supplies a fixed \(\nu_0>0\) at every rank, without a parity or divisibility condition.

The actual density has a stronger local property than equality of its two leading logarithmic coefficients. Its two real band germs can be written

\[
 \rho(z_0+w)=C(w)\log_{\mathrm{or}}w+D(w),
 \qquad C(0)=C\ne0,
 \tag{2}
\]

where \(D\) is a common analytic finite part and \(\log_{\mathrm{or}}w\) is the logarithm real on each respective real band before the contour is rotated. This follows from the exact decomposition

\[
 \rho=1+(i+a)Hd+\sigma,
 \qquad C=-\frac{c(i+a(z_0))}{\pi},
 \qquad c\in\{+1,-1\}.
 \tag{3}
\]

Only the selected seam term in \(Hd\) is singular; the other seam terms and \(\sigma\) have a common analytic germ there. For example, when \(c=+1\), the right germ contains \(\Log w\), and the left germ contains \(\Log(-w)\). The right positive-mass arc rotates clockwise from the positive real axis, while the left arc rotates from the negative real axis in the same oriented sense. Consequently, after writing \(w=\kappa x\), both oriented logarithms have the value

\[
 \log_{\mathrm{or}}(\kappa x)
 =\Log\kappa+\log|x|
 \quad\text{for real }x\ne0
 \tag{4}
\]

on their respective germs. The seam of the other sign has the reflected rotation. Complex interface continuation and the small complete source change the common rotation continuously and preserve (4). Apparent unequal finite parts obtained by using one ordinary logarithm on both sides must first include this branch adjustment. There is no additional \(|x|\) term in the physical local mass expansion.

Integrating (2), with \(D=D(0)\), gives

\[
 t=Cw\log_{\mathrm{or}}w+(D-C)w+O_M(w^2\log w).
 \tag{5}
\]

Choose the small solution \(\kappa=\kappa_N\), on the positive-mass tangent, of

\[
 N\kappa\,[C\Log\kappa+D-C]=1,
 \qquad
 \kappa\sim-\frac1{NC\log N},
 \qquad
 \epsilon=N C\kappa\sim-\frac1{\log N}.
 \tag{6}
\]

It is the large-negative-logarithm branch of the corresponding Lambert equation. The local inverse function theorem, or contraction in a fixed neighborhood of \(-\log N\) after using \(y=\Log\kappa+D/C-1\), supplies it uniformly for the fixed-stage coefficient bounds.

Put

\[
 f(x)=x\log|x|,
 \qquad f(0)=0.
 \tag{7}
\]

For every fixed finite set of nonzero labels, (5)–(6) give

\[
 \frac{w(a_n/N)}{\kappa}
 =a_n-\epsilon f(a_n)+o_M(\epsilon),
 \tag{8}
\]

uniformly in the compact phase interval. More explicitly the remainder on a bounded label interval is \(O_M(\epsilon^2)+O_M(\kappa)\). The common analytic finite part has already been absorbed into \(\kappa\); an additional common affine term in (8) would lie in the kernel of the local Cauchy operator and would not change the force calculation.

## The exact lattice equation

For sequences with the growth used below define the symmetrically summed operator

\[
 (\mathcal L u)_n
 =\sum_{m=1}^{\infty}
 \frac{2u_n-u_{n-m}-u_{n+m}}{m^2}.
 \tag{9}
\]

Its Fourier symbol is

\[
 \lambda(\theta)
 =2\sum_{m\ge1}\frac{1-\cos(m\theta)}{m^2}
 =\frac{\theta(2\pi-\theta)}2,
 \qquad 0\le\theta\le2\pi.
 \tag{10}
\]

The continuous counterpart is

\[
 (\mathcal L_{\mathbb R}f)(x)
 =\operatorname{PV}\int_{\mathbb R}
 \frac{f(x)-f(y)}{(x-y)^2}\,dy
 =-\frac{\pi^2}{2}\operatorname{sgn}x.
 \tag{11}
\]

The integral at infinity is symmetric. To check its value, integrate by parts and use \(f'(y)=1+\log|y|\). At \(x=1\), the remaining integral is

\[
 2\int_0^\infty\frac{\log y}{1-y^2}\,dy
 =-\frac{\pi^2}{2};
 \tag{12}
\]

splitting at one and expanding \((1-y^2)^{-1}\) proves the identity directly. Scaling and oddness give (11).

Here is an explicit discrete solution with exactly the same right-hand side. Let \(\gamma\) be Euler's constant, let \(\operatorname{Ci}\) be the cosine integral, and define the even sequence

\[
 v_0=1-\gamma-\log(2\pi),
 \qquad
 v_n=1+\log|n|-\operatorname{Ci}(2\pi|n|)
 \quad(n\ne0).
 \tag{13}
\]

Let \(U\) be its odd-about-\(-1/2\) discrete primitive:

\[
 U_n-U_{n-1}=v_n,
 \qquad U_{-n-1}=-U_n.
 \tag{14}
\]

For example, its nonnegative labels have the closed expression

\[
 U_n=
 \frac{1-\gamma-\log(2\pi)}2
 +n+\log\Gamma(n+1)
 -\sum_{k=1}^{n}\operatorname{Ci}(2\pi k),
 \qquad n\ge0.
 \tag{15}
\]

Then

\[
 \boxed{
 (\mathcal L U)_n
 =-\frac{\pi^2}{2}\operatorname{sgn}(n+1/2).
 }
 \tag{16}
\]

The proof needs no spectral invertibility assumption. The definition of the cosine integral gives

\[
 v_n-v_0
 =\int_0^{2\pi}\frac{1-\cos(n\theta)}{\theta}\,d\theta.
 \tag{17}
\]

Using (10) inside this integral yields

\[
 (\mathcal L v)_n
 =-\int_0^{2\pi}
 \left(\pi-\frac\theta2\right)\cos(n\theta)\,d\theta
 =-\pi^2\mathbf1_{n=0}.
 \tag{18}
\]

The sum and integral may be interchanged: near \(\theta=0\), the sum of absolute differences is bounded by \(C\theta[1+|\log\theta|]\), which is integrable after division by \(\theta\). Since \(U_n=O((1+|n|)\log(2+|n|))\), the symmetric sum in (9) converges; its difference commutes with \(\mathcal L\). Equation (18) makes \(\mathcal L U\) constant on each half-lattice. The symmetry in (14) fixes the two constants to be the opposite values in (16).

## The phase-dependent correction

For any allowed phase define

\[
 \boxed{
 H_\nu(n)=f(n+\nu)-U_n.
 }
 \tag{19}
\]

Since \(\operatorname{sgn}(n+\nu)=\operatorname{sgn}(n+1/2)\), equations (11) and (16) imply the exact identity

\[
 \boxed{
 \mathcal L H_\nu
 =\mathcal L\bigl(f(n+\nu)\bigr)
 -\bigl(\mathcal L_{\mathbb R}f\bigr)(n+\nu).
 }
 \tag{20}
\]

Thus this is the inverse of the continuum-to-lattice defect itself, for every phase. It does not require a reflected quantile pair or a half-integer seam phase.

The asymptotic behavior is explicit:

\[
 U_n=f(n+1/2)-\frac14\operatorname{sgn}(n+1/2)
       +O((1+|n|)^{-1}),
 \tag{21}
\]

\[
 H_\nu(n)=
 (\nu-1/2)[\log|n+1/2|+1]
 +\frac14\operatorname{sgn}(n+1/2)
 +O_{\nu_0}((1+|n|)^{-1}).
 \tag{22}
\]

In particular,

\[
 |H_\nu(n)|\le C_{\nu_0}\log(2+|n|),
 \qquad
 |H_\nu(n+1)-H_\nu(n)|
 \le\frac{C_{\nu_0}}{1+|n|},
 \tag{23}
\]

and the corresponding second difference is \(O_{\nu_0}((1+|n|)^{-2})\). For \(\nu=1/2\), \(H_{1/2}\) is bounded and tends to \(+1/4\) and \(-1/4\) on its two tails.

For completeness, the constant in (21) is exact. Integration of the Laplace representation of \((x+t)^{-1}\) gives

\[
 \operatorname{Ci}(2\pi k)
 =-\int_0^\infty\frac{t e^{-2\pi kt}}{1+t^2}\,dt.
 \tag{24}
\]

Hence

\[
 \sum_{k\ge1}\operatorname{Ci}(2\pi k)
 =-\int_0^\infty
 \frac{t\,dt}{(1+t^2)(e^{2\pi t}-1)}
 =\frac14-\frac\gamma2.
 \tag{25}
\]

The last equality is [Binet's digamma formula at \(z=1\), DLMF 5.9.15](https://dlmf.nist.gov/5.9.E15), with \(\psi(1)=-\gamma\). Stirling's formula in (15) now proves (21), and subtraction gives (22). The quarter in (21) is a coefficient of the first logarithmic correction; it is not an order-one quarter-cell shift in the original particle positions.

## The actual force limit

Use the force normalization of the raw residual note:

\[
 \mathfrak f_{N,i}(r)
 =\frac1N\sum_{k\ne i}
 \left[2\pi\cot\pi(r_i-r_k)
       +2\pi i(r_i-r_k)
       +S_{\delta_N}(r_i-r_k)\right].
 \tag{26}
\]

Let \(r^0_N\) be its centered global mass-grid array. Near the selected seam, integer lift differences drop out of the cotangent, so its singular part is \(2/(N(w_n-w_k))\). Expanding (8), using \(\epsilon/(N\kappa)=C\), gives

\[
 \frac2{N(w_n-w_k)}
 =\frac2{N\kappa(a_n-a_k)}
 +2C\frac{f(a_n)-f(a_k)}{(a_n-a_k)^2}
 +o_M(1)
 \tag{27}
\]

for distinct fixed labels. The leading uniform-lattice term has zero quadrature defect. The continuum has the corresponding integral term, and its full force is exactly zero. Therefore the precise microscopic residual is

\[
 \boxed{
 \mathfrak f_{N,n}(r_N^0)
 =2C_N(\mathcal L H_{\nu_N})_n+o_M(1)
 }
 \tag{28}
\]

for every fixed label, uniformly on compact phase intervals. This formulation also covers varying \(C_N\), \(D_N\), and \(\nu_N\); it does not silently choose a phase subsequence.

Here are the two details needed to pass from (27) to the actual complete force. First, use the exact parameter-cotangent subtraction from the raw residual note. Its scaled local limit is

\[
 2C\left[
 \frac{f(a)-f(b)}{(a-b)^2}
 -\frac{f'(a)}{a-b}\right].
 \tag{29}
\]

At \(b=a\), its removable value is \(-C/a\). The discrete sum excludes precisely this self value. Keeping it gives the sum-minus-integral expression (20); dropping it would change (28). Second, after this subtraction the exterior grid bins \(|b|>R>2|a|\) cost at most

\[
 C_M\frac{1+\log(R/|a|)}R+o_N(1).
 \tag{30}
\]

This is the integrated exterior derivative bound in equations (21)–(25) of the raw residual note. It permits taking a finite-label limit first and then \(R\to\infty\). The complete analytic source and affine regular force have quadrature error \(O_M(N^{-1})\), so they do not alter (28).

## A constructive local displacement

At the first microscopic order, replace (8) by

\[
 \frac{w_n^{\mathrm{mod}}}{\kappa}
 =a_n-\epsilon U_n.
 \tag{31}
\]

Equivalently, the correction to the actual raw quantile is

\[
 \boxed{
 \Delta w_n=\kappa_N\epsilon_N H_{\nu_N}(n).
 }
 \tag{32}
\]

For a fixed label this is \(O_M((N\log^2N)^{-1})\). Its difference between neighboring labels is

\[
 |\Delta w_{n+1}-\Delta w_n|
 \le\frac{C_M}{N\log^2N(1+|n|)}.
 \tag{33}
\]

The force derivative of (32) is

\[
 -\frac2N\sum_{k\ne n}
 \frac{\Delta w_n-\Delta w_k}{(w_n-w_k)^2}
 =-2C_N(\mathcal L H_{\nu_N})_n+o_M(1).
 \tag{34}
\]

Equations (28) and (34) cancel. The sign in (32) matters: the corrected scaled position contains \(-\epsilon U\), whereas the raw quantile contains \(-\epsilon f\).

A finite array can implement this without prescribing an infinite tail. Let \(\chi_R(n)\) equal one on \(|n|\le R\), vanish on \(|n|\ge2R\), and have adjacent differences bounded by \(C/R\). Apply

\[
 \Delta w_n^{(R)}
 =\kappa_N\epsilon_N\chi_R(n)H_{\nu_N}(n)
 \tag{35}
\]

at each true seam. For every fixed \(R\), these supports are disjoint for sufficiently large \(N\), including bands of mass \(\asymp M^{-2}\). For any fixed target label,

\[
 \limsup_{N\to\infty}
 |\mathfrak f_{N,n}(r_N^0+\Delta w^{(R)})|
 \le C_M\frac{\log(2R)}R.
 \tag{36}
\]

Indeed, the missing corrector tail in (34) is bounded by \(\sum_{|k|>R}\log(2+|k|)/|k-n|^2\), and every finite set of corrected particles has a uniform linearization error tending to zero. Contributions from other seam supports and the complete smooth source also tend to zero. Consequently

\[
 \boxed{
 \lim_{R\to\infty}\limsup_{N\to\infty}
 |\mathfrak f_{N,n}(r_N^0+\Delta w^{(R)})|=0
 }
 \tag{37}
\]

simultaneously for every finite set of labels at every seam. A deterministic diagonal choice \(R=R_N\to\infty\), increasing sufficiently slowly, gives one all-rank corrected sequence with the same fixed-label conclusion. This follows from the uniform bounds, without choosing a rank or phase subsequence. One may impose \(R_N=o(NM^{-2})\) and \(\log R_N=o(\log N)\) while making that choice. Equations (23) and (35) then keep every correction small compared with its neighboring gap. Recentring the array restores exact trace zero and changes no pair difference or pair force.

At the symmetric phase, the bounded tails in (22) give opposite limiting displacement coefficients \(\pm\kappa_N\epsilon_N/4\). Away from that phase, the additional \((\nu-1/2)\log|n|\) tail is necessary. A bounded phase-independent displacement would not solve the same matching problem for all the global mass-grid phases.

## Scope

The universal logarithmic junction is explicitly soluble at its first nontrivial particle order. Its complete order-one force defect, including the omitted self term, is cancelled by (32). The construction supplies a local displacement, its sign, its phase dependence, and its exact quarter coefficient. No separate phase equation needs to force every seam onto a half-integer lattice.

For the global existence argument, the raw residual note already proves a small logarithmically weighted residual without this preliminary correction. The missing actual-array inverse remains a global question. The present local solution neither supplies that inverse nor removes the separate critical-action, local-period, and original-cycle obligations.
