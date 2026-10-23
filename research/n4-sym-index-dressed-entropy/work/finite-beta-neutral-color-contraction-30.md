# Uniform neutral-color contraction on the complete graph

Date: 2026-10-23. Batch 30. The neutral \(\mathbb Z_5\) component of the complete Gaussian source can be contracted at its actual coupling on the entire common contour. For the explicit triangular graph, including all rotated sectors and connectors, its normalized \(N\)-particle multiplier is

\[
\mathcal C_N(\boldsymbol z)=1+O(N^{-1})
\tag{1}
\]

uniformly over all configurations. The logarithmically optimized tilt gives \(1+O(\log N/N)\). The estimate sums every neutral mode and every Gaussian order at the original regulator \(\delta_N=\beta/N^2\). It is stronger than a susceptibility estimate and does not use the divergent original Laurent expansion on the wide graph.

The remaining source matrix can be chosen to have determinant one pointwise. The contraction (1) is a multiplicative density statement; it is not a relative estimate after the remaining signed integral. The cancellation issue in [the full Fredholm completion](finite-beta-product-cycle-fredholm-completion-29.md) therefore remains. The new derivation awaits separate independent review.

## Exact neutral source

Keep the original benchmark parameters

\[
\beta=\frac{\pi}{\sqrt{15}},\quad \gamma=\frac{\pi}{5},\quad
\zeta=e^{2i\gamma},\quad p=e^{-\beta-i\gamma},\quad
t=\zeta e^{-\delta},\quad v=p\zeta^2e^{\delta/2}.
\tag{2}
\]

Let \(W_\delta(x)\) be the full physical pair kernel, \(S_t(x)\) its scalar Cauchy factor, and \(\mathscr R_\delta(x)=W_\delta(x)/S_t(x)\). The continued source logarithm on the common graph is the one fixed by the physical homotopy in batch 29.

Set

\[
P=p^5=-e^{-5\beta},\qquad
\lambda=5\delta,\qquad A=e^{-\lambda},\qquad B=Pe^{\lambda/2}.
\tag{3}
\]

Gamma multiplication, with the scalar factors multiplied at the same time, gives

\[
\prod_{a=0}^4\mathscr R_\delta(\zeta^a x)
=R_{\lambda,P}(x^5),
\tag{4}
\]

where

\[
R_{\lambda,P}(X)=
\frac{\Gamma_e(AX^{\pm1};P,P)\Gamma_e(BX^{\pm1};P,P)^2}
{\Gamma_e(X^{\pm1};P,P)S_A(X)}.
\tag{5}
\]

The notation \(f(X^{\pm1})\) means the product at \(X,X^{-1}\). At \(\lambda=0\), elliptic reflection gives \(R_{0,P}=1\) identically. Its first logarithmic \(\lambda\)-derivative is also identically zero. The known unit-circle \(O(\lambda^2)\) bound in [the grouped-root calculation](finite-beta-grouped-root.md) is not sufficient on the present wide contour; the next two sections supply its uniform continuation estimate.

For points \(z,w\) on the common graph, define

\[
B_0(z,w)=\frac15H_\lambda((z/w)^5),
\qquad H_\lambda=\log R_{\lambda,P},
\tag{6}
\]

with \(H_0=0\) and continuation along \(\lambda\). It is precisely the bilinear covariance of the neutral color field. If \(B(z,w)=\log\mathscr R_\delta(z/w)\) is the complete covariance, then

\[
\frac1{25}\sum_{a,b=0}^4B(\zeta^az,\zeta^bw)
=\frac15\sum_{a=0}^4B(\zeta^az,w)
=B_0(z,w).
\tag{7}
\]

There is no unspecified \(2\pi i\) constant in (6)--(7): both sides agree with their convergent unit-circle series, and the regular two-parameter homotopy below preserves that agreement.

## A one-sided geometric estimate

The actual common graph has more structure than a bound on its absolute Lipschitz constant. Write

\[
\Gamma=\{e^{h(\theta)+i\theta}\},\qquad
h(\theta+2\gamma)=h(\theta),\qquad
h'(\theta)\le k<\beta/\gamma,\qquad m=\beta-k\gamma>0.
\tag{8}
\]

The derivative bound is one-sided. Its large negative connector slope is allowed. The piecewise linear graph in [batch 28](finite-beta-triangular-product-cycle-28.md) has slopes \(k\) and \(-kA'/(\gamma-A')\), so it satisfies (8). Convolution with an even nonnegative periodic mollifier preserves the upper derivative bound, periodicity, and oddness. If its support is smaller than the retained node margin, it also leaves the graph exactly linear near every specified node. Thus smooth representatives satisfying (8) are available.

For an angular difference \(d\in[0,2\gamma]\), put
\(u=h(\theta+d)-h(\theta)\). Integrating the derivative over that interval and over its complementary interval proves

\[
\boxed{-k(2\gamma-d)\le u\le kd.}
\tag{9}
\]

In particular \(|u|\le2k\gamma<2\beta\). This estimate controls both sides of a half-period contact without paying for the negative connector slope.

For \(X\in\mathbb C^\times\), define the logarithmic divisor distance

\[
d_P(X)=\min\left\{1,
\inf_{\substack{n\in\{-2,-1,1,2\}\\ \ell\in\mathbb Z}}
|\log X-n\log P-2\pi i\ell|\right\}.
\tag{10}
\]

The infimum makes the definition independent of both logarithm branches. Every graph ratio obeys

\[
\boxed{
d_P((z/w)^5)\ge
\min\left\{1,\frac{5m}{\sqrt{1+k^2}}\right\},
\qquad z,w\in\Gamma.}
\tag{11}
\]

To see this at the targets \(P^{\pm1}\), write \(d=\gamma+e\). The relevant radial targets before taking fifth powers are \(\pm\beta\). Equation (9) gives
\(\beta-u\ge m-ke\) and \(u+\beta\ge m+ke\).
Minimizing the squared radial-plus-angular distance gives \(m^2/(1+k^2)\). Taking the fifth power multiplies logarithmic distances by five. At \(P^{\pm2}\), the bound \(|u|\le2k\gamma=2\beta-2m\) already gives radial distance at least \(10m\) in the quotient coordinate. These are all targets in (10).

The same proof applies to every homotopy graph \(u_0h\), \(0\le u_0\le1\), because its upper slope is at most \(k\). Thus the divisor bound covers the entire original physical deformation, not only its endpoint.

## Continued gamma finite difference

The regular source admits an explicit product expansion that preserves its quadratic cancellation beyond the original Fourier annulus. Put

\[
L_n(q;X)=
-\log[(1-P^ne^qX)(1-P^ne^q/X)],\qquad n\ge1.
\tag{12}
\]

The branches in a finite difference are continued from \(q=0\). Direct expansion of the elliptic-gamma product gives

\[
\boxed{
\begin{aligned}
H_\lambda(X)=\sum_{n\ge1}\bigl\{&
2n[L_n(\lambda/2)-L_n(-\lambda/2)
+L_n(-\lambda)-L_n(0)]\\
&-(n-1)[L_n(\lambda)+L_n(-\lambda)-2L_n(0)]
\bigr\}.
\end{aligned}}
\tag{13}
\]

For example, in the original convergence annulus the mode-\(r\) coefficient is

\[
\frac{1-e^{-\lambda r}}r
\left[1-\frac{(1-P^re^{\lambda r/2})^2}{(1-P^r)^2}\right].
\tag{14}
\]

Using \(P^r/(1-P^r)^2=\sum_{n\ge1}nP^{nr}\) and
\(P^{2r}/(1-P^r)^2=\sum_{n\ge2}(n-1)P^{nr}\) gives (13). The normally convergent remaining product continues the identity throughout its regular domain. Constants and first \(q\)-derivatives cancel separately in each bracket; no mode cutoff is used.

Uniformly on the fixed annulus
\(|P|^2\le|X|\le|P|^{-2}\), whenever \(0\le\lambda\le d_P(X)/2\), this yields

\[
\boxed{
|H_\lambda(X)|\le C\frac{\lambda^2}{d_P(X)^2}.}
\tag{15}
\]

Only \(n=1,2\) can approach a divisor on that annulus. For them,

\[
L_n''(q;X)=
\frac{P^ne^qX}{(1-P^ne^qX)^2}
+\frac{P^ne^q/X}{(1-P^ne^q/X)^2}
\tag{16}
\]

is bounded by \(C/d_P(X)^2\) for \(|q|\le\lambda\), after decreasing the fixed small-\(\lambda\) range if necessary. The distance condition leaves a fixed fraction of the logarithmic clearance. Taylor's integral remainder bounds the brackets of (13) by their second derivative norm times \(C\lambda^2\). For \(n\ge3\), both arguments have modulus at most \(e^\lambda|P|^{n-2}\); their derivatives and the \(n\)-weighted sum have a uniform geometric bound. This proves (15), including the full tail.

The same argument gives an optional complete leading replacement:

\[
H_\lambda(X)=\lambda^2Q_P(X)
+O\!\left(\frac{\lambda^3}{d_P(X)^3}\right),
\tag{17}
\]

\[
Q_P(X)=\sum_{n\ge1}
\left[\frac{P^nX}{(1-P^nX)^2}
+\frac{P^n/X}{(1-P^n/X)^2}\right].
\tag{18}
\]

The coefficient follows because the second-order coefficient of the \(n\)-th summand of (13) is \([n-(n-1)]L_n''(0)\).

For the physical graph, \(|(z/w)^5|\) lies in the stated annulus by (9). Equations (11) and (15) therefore prove the graph-uniform estimate

\[
\boxed{\sup_{z,w\in\Gamma}|B_0(z,w)|
\le C\frac{\delta_N^2}{m_N^2}.}
\tag{19}
\]

The \((u_0,\lambda)\) rectangle joining the original unit-circle physical logarithm to (13) is regular once \(5\delta_N\ll m_N\). Hence these bounds use the physical branch specified in (6)--(7).

## Original-rank estimate

For the simple tilt from batch 28,

\[
\eta_N=\frac{\gamma}{2\beta\sqrt N},\qquad
k_N=\frac{\beta\cos\eta_N-\gamma\sin\eta_N}
{\gamma\cos\eta_N+\beta\sin\eta_N},
\tag{20}
\]

the explicit estimate is

\[
m_N=\beta-\gamma k_N\ge\frac{2\beta}{5\sqrt N}.
\tag{21}
\]

Positive smoothing preserves the one-sided slope bound, so it preserves this choice of \(m_N\). Equations (19)--(21), at the original \(\delta_N=\beta/N^2\), give

\[
\sup_{\Gamma_N\times\Gamma_N}|B_0|=O(N^{-3}).
\tag{22}
\]

Consequently the exact neutral pair contraction satisfies

\[
\boxed{
\mathcal C_N(\boldsymbol z):=
\exp\!\left[\sum_{i<j}B_0(z_i,z_j)\right],
\qquad
\sup_{\Gamma_N^N}|\log\mathcal C_N|\le\frac C N,
\qquad
\sup_{\Gamma_N^N}|\mathcal C_N^{\pm1}-1|=O(N^{-1}).}
\tag{23}
\]

The statement includes all connector configurations and arbitrary mixtures of the five sectors. It is not restricted to quantile neighborhoods or a fixed number of outliers.

For the optimized tilt
\(\eta_N=\gamma/[2\beta\sqrt{N\log(N+1)}]\),
the same proof gives \(\sup|\log\mathcal C_N|=O(\log N/N)\).
Equation (17) also gives, on the simple graph,

\[
\mathcal C_N(\boldsymbol z)
=\exp\!\left[\frac{25\delta_N^2}{5}
\sum_{i<j}Q_P((z_i/z_j)^5)\right]
[1+O(N^{-5/2})]
\tag{24}
\]

uniformly on the whole contour. Its displayed exponent is \(O(N^{-1})\). This leading replacement is optional; the bound (23) already contracts the complete physical neutral source at strength one.

## Exact determinant-one source matrix

Use the contour-adapted Gaussian field \(X\) and source matrix \(\mathsf M\) of batch 29. Its rotation-invariant part is

\[
X_0(z)=\frac15\sum_{a=0}^4X(\zeta^az),\qquad
X_\perp=X-X_0.
\tag{25}
\]

The two fields may be chosen independent. Indeed the actual covariance is invariant under simultaneous fifth rotation. In its parameter Fourier construction, the neutral field uses exactly the independent Gaussian variables with both mode indices divisible by five, while the remaining variables have nonzero opposite color classes. The mixed covariance vanishes and
\(\mathbb E X_0(z)X_0(w)=B_0(z,w)\).

Put \(F_\perp=e^{X_\perp}\), and form \(\mathsf M_\perp\) from the same exact five-sector transform as in batch 29. Then

\[
\boxed{
\mathsf M(Z)=e^{X_0(Z)}\mathsf M_\perp(Z),
\qquad \det\mathsf M_\perp(Z)=1.}
\tag{26}
\]

The determinant identity is pointwise and samplewise:
\(\det\mathsf M_\perp=\prod_{a=0}^4F_\perp(\zeta^az)
=\exp(\sum_aX_\perp(\zeta^az))=1\).
No color off-diagonal entry is dropped.

The diagonal source normalization remains exact. Let

\[
G_0=\sum_{5\mid r}c_r(\delta_N),\qquad
G_\perp=G-G_0,\qquad B_0(z,z)=2G_0,
\tag{27}
\]

where \(c_r,G\) are the original regular coefficients of batch 29. For every \(N\)-point Fredholm integrand,

\[
\boxed{
e^{-NG_0}\,
\mathbb E_0\prod_{i=1}^Ne^{X_0(z_i)}
=\mathcal C_N(\boldsymbol z).}
\tag{28}
\]

Thus integrating the complete neutral field first replaces the canonical Fredholm integrand by the determinant-one colored source, multiplied by the explicit near-identity factor (23), and changes the Gaussian prefactor \(e^{-NG}\) to \(e^{-NG_\perp}\). The physical \(SU(N)\) Cartan factor \(I_1^{N-1}\), scalar factor \((1-t)^Nt^{-N(N-1)/2}\), canonical degree \(N\), and original regulator all remain unchanged. In particular no rank-\(N/5\) index is substituted for this contraction.

## Scope of signed control

Equation (28) is an exact all-orders Gaussian contraction, and (23) controls its multiplier on every point of the complete physical contour. It isolates the remaining difficulty in the determinant-one matrix \(\mathsf M_\perp\) and its complete signed canonical integral.

Let \(D_N^\perp\) denote that fully normalized remaining deterministic density after the nonneutral Gaussian expectation is also performed. Then the precise comparison is

\[
\mathcal I_N^{SU}=\int_{\Gamma_N^N}\mathcal C_N D_N^\perp,\qquad
\left|\mathcal I_N^{SU}-\int_{\Gamma_N^N}D_N^\perp\right|
\le O(N^{-1})\int_{\Gamma_N^N}|D_N^\perp|.
\tag{29}
\]

The optimized tilt replaces \(N^{-1}\) by \(\log N/N\). A near-identity pointwise multiplier does not by itself preserve an exponentially canceling signed integral. In view of the strict modulus excess already present on this graph, (29) is not a relative entropy estimate. A full signed bound for the remaining determinant-one color sector, or a stability estimate against the specific analytic multiplier (23), is still required.
