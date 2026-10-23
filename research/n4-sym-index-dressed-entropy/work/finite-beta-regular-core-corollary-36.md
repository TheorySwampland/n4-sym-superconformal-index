# Regular transported core at the certified conditional equilibrium

Date: 2026-10-23. The [complex Newton certificate](finite-beta-correlated-newton-36.md) supplies an exact one-cut equilibrium for the complete physical conditional kernel at

\[
 g_0=c_1(0)-\tfrac14,
 \qquad \delta=0.
\tag{1}
\]

Together with the batch-35 transport, kernel, and coercivity certificates, this proves the hypotheses of the batch-34 quadratic Gaussian theorem on a small transported core. The exact equilibrium extends to a local holomorphic source-and-regulator family, which includes the original sequence \(\delta_N=\beta/N^2\) for all sufficiently large \(N\). A separate bounded first-moment calculation proves that this equilibrium is not an outer Hubbard–Stratonovich stationary point.

## Exact equilibrium and derivative

Let \(u=(b,(a_j)_{j\ge1})\), with \(a_0=2\), and use the weighted spaces of the [endpoint remainder proof](finite-beta-endpoint-taylor-remainder-36.md). The complex Newton certificate proves, throughout the radius-\(r=2\times10^{-6}\) ball about the exact decimal reference \(u_0\),

\[
 \|P\|<2.381673,
 \quad \|P\mathcal F(u_0)\|<1.318484\times10^{-6},
 \quad \|I-PD_u\mathcal F(u)\|<0.012764011=:Z<1.
\tag{2}
\]

Here \(P\) is an invertible finite-block inverse extended by the identity on the coefficient tail. Since \(Y+Zr<r\), the contraction theorem gives the unique zero \(u_*\) in this ball. At that zero,

\[
 (D_u\mathcal F(u_*))^{-1}
 =(PD_u\mathcal F(u_*))^{-1}P,
 \qquad
 \|(D_u\mathcal F(u_*))^{-1}\|
 \le\frac{\|P\|}{1-Z}<2.414.
\tag{3}
\]

Thus the derivative is invertible in the infinite-dimensional weighted spaces, beyond the retained finite matrix.

The full force is holomorphic in \((u,g,\delta)\) near this point. The six separated Cauchy branches remain on their fixed analytic branches. The complete product retains a common geometric tail and remains free of zeros and poles on the required local domains after a sufficiently small complex parameter change. These strict margins give holomorphy as a map into the weighted force space, not merely pointwise holomorphy. The analytic Banach implicit-function theorem therefore yields

\[
 u=u(g,\delta),\qquad \mathcal F(u(g,\delta);g,\delta)=0
\tag{4}
\]

on an open neighborhood of \((g_0,0)\). The normalization and evenness are built into its coefficient space. No numerical radius for this parameter neighborhood or finite threshold in \(N\) is claimed.

## Transport and real stability

For \(A_*(z)=2+\sum_{j\ge1}a_j^*U_{2j}(z)\), the weighted norm and the Chebyshev bound imply

\[
 |b_*-b_0|\le2\times10^{-6},
 \qquad
 \|A_*-A_0\|_{E_{1.2}}
 \le\frac{36}{11}r
 <6.546\times10^{-6}.
\tag{5}
\]

Both errors are strictly below the common \(8\times10^{-6}\) allowance in the [coercivity certificate](finite-beta-coercivity-enclosure-35.md). The [CDF certificate](finite-beta-cdf-enclosure-35.md) therefore gives an exact analytic, injective mass transport \(\chi_*\) on a neighborhood of \(E_{1.075}\), with nonvanishing derivative. Its pushforward of the semicircle measure is the exact equilibrium. The [complete kernel enclosure](finite-beta-kernel-enclosure-35.md) applies with its existing perturbation buffers, and the real energy operator satisfies

\[
 I-D_*\ge\kappa I,\qquad \kappa>0.072.
\tag{6}
\]

The inequalities are strict, so they persist after shrinking the parameter neighborhood in (4). For the regulator change, this uses continuity of the complete product and of the analytic kernel coefficients; the batch-35 numerical certificate itself was performed at \(\delta=0\). Choose any sufficiently small compact neighborhood inside this open family. It then has common analytic domains, injective transports, a positive derivative margin, and a positive coercivity margin.

On the support, the exact equilibrium equation gives the complex Euler–Lagrange identity. After semicircle transport, its regular analytic part is

\[
 V_{g,\delta}(x)+\int K_{g,\delta}(x,y)\,d\mu_{\rm sc}(y)
 =c_{g,\delta}-2x^2.
\tag{7}
\]

Analytic continuation extends (7) beyond \([-1,1]\). The semicircle argument in the [quadratic Gaussian proof](finite-beta-quadratic-gaussian-continuation-34.md) supplies a common slightly larger interval \(I_\varepsilon=[-1-\varepsilon,1+\varepsilon]\), the strict exterior effective-potential deficit, and persistence of real coercivity on that interval. Hence the real pulled-back model has the unique regular semicircle equilibrium, its support strictly inside the core, and the bounded real Fredholm inverse required by the real correlator theorem. These implications use the exact zero furnished by (2), rather than an approximate force residual.

## Core noncancellation and original regulator

Let \(Z^{\rm core}_{N,g,\delta}\) be the conditional integral over the transported interval \(\chi_{g,\delta}(I_\varepsilon)^N\), written in the pulled-back normalization of batch 34, and let \(Z^R_{N,g,\delta}>0\) be its positive real counterpart. Include the exact diagonal and Jacobian remainder as in that theorem. All its hypotheses now hold on the chosen compact local family. Consequently there are constants \(c>0\) and \(N_0<\infty\) such that

\[
 |Z^{\rm core}_{N,g,\delta}|\ge cZ^R_{N,g,\delta},
 \qquad N\ge N_0,
\tag{8}
\]

uniformly in that family. The modulus ratio is also at most one in this normalization, so

\[
 \frac1{N^2}\log
 \frac{|Z^{\rm core}_{N,g,\delta}|}{Z^R_{N,g,\delta}}
 \longrightarrow0
\tag{9}
\]

uniformly. The nonzero Gaussian determinant controls the full bounded analytic quadratic phase; its imaginary part need not be small. The [endpoint Ward argument](finite-beta-core-endpoint-ward-34.md) can use this denominator and the same real fluctuation estimates.

In particular, the original sequence \(\delta_N=\beta/N^2\) eventually lies in this family, either with \(g=g_0\) or with any prescribed analytic \(g(\delta)\) satisfying \(g(0)=g_0\). Exact equilibrium centering is performed at each \((g(\delta_N),\delta_N)\). Thus the collar is retained in the complete product and in the leading equilibrium equation.

This is a statement about the transported conditional core. A deformation connecting it to the original unitary cycle, control of the remaining integration region, and an outer stationary-point contribution are separate tasks. Local uniqueness does not prove global continuation from the large-source branch.

## Outer stationary residual

The outer first-mode equation for this symmetric source is

\[
 R(g)=g-c_1(0)\mu[\cos\theta]=0.
\tag{10}
\]

The [single moment calculation](finite-beta-outer-moment-enclosure-36.py) and its [ball output](finite-beta-outer-moment-enclosure-36.json) bound this residual throughout the same radius-\(r\) ball. Mass transport and analytic contour deformation give

\[
 \begin{aligned}
 \mu_1(A,b)
 &=\frac1\pi\int_{-1}^1\sqrt{1-x^2}\,A(x)\cos(bx)\,dx,\\
 \mu_1(A_0,b_0)
 &=\sum_{j=0}^{47}a_j^0(-1)^j(2j+1)
 \frac{J_{2j+1}(b_0)}{b_0}.
 \end{aligned}
\tag{11}
\]

The reference Bessel functions are evaluated by their convergent power series through order 64. The first omitted term and a geometric ratio bound the total moment series error by \(9.164\times10^{-220}\); Arb separately encloses arithmetic error. With \(M_A=\sum_j(2j+1)|a_j^0|\), \(\epsilon_A=(36/11)r\), and \(|\Delta b|\le r\), direct integration bounds the perturbation by

\[
 |\Delta\mu_1|
 \le\tfrac12(\epsilon_A+rM_A)
 \cosh(|\Im b_0|+r)
 <8.7600\times10^{-6}.
\tag{12}
\]

This uses \(|\cos z|,|\sin z|\le\cosh|\Im z|\) and \(\pi^{-1}\int_{-1}^1\sqrt{1-x^2}\,dx=1/2\). It controls the full analytic density tail, independently of the finite Bessel sum used only for the reference.

The reference values are

\[
 \begin{aligned}
 \mu_1(A_0,b_0)&\simeq0.975092707236345
 +0.122876234666312i,\\
 R(g_0;A_0,b_0)&\simeq0.009238392047275
 -0.385740227205211i.
 \end{aligned}
\tag{13}
\]

The certified residual uncertainty is less than \(3.24728\times10^{-5}\). Therefore the exact equilibrium obeys

\[
 \boxed{|g_0-c_1(0)\mu_*[\cos\theta]|>0.38581836.}
\tag{14}
\]

The remaining outer equation is thus a concrete failure at this certified conditional solution. It cannot be supplied by improving the endpoint-and-density residual at the same fixed source.
