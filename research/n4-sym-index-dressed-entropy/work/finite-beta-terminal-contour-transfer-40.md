# Exact force transfer to the terminal mass contour

Date: 2026-10-25. The exact terminal CDF contour solves the same complete conditional force equation as the batch-39 straight-cut equilibrium. The necessary contour condition is supplied by a certificate for every pair of points at independently chosen homotopy times. This gives residue-free deformation of the compact force integral, while the ordinary coincidence Cauchy term is transferred by its Plemelj boundary identity.

Clearance on the two endpoint contours alone would not generally prove this statement: a shifted pole could lie between them. The [mixed-homotopy calculation](finite-beta-terminal-homotopy-40.py) and [certificate](finite-beta-terminal-homotopy-40.json) prove the stronger condition actually used below. The deduction is analytic; it does not rerun the equilibrium, CDF, or geometry calculation.

## Certified input

Let

\[
b=0.7444828430811031-0.7302720623697617i,
\qquad E=E_{1.005}.
\tag{1}
\]

The [endpoint-linear theorem](finite-beta-linear-endpoint-continuation-39.md) supplies an exact even normalized density \(A_*\) and source \(g_*\). The [density bootstrap](finite-beta-terminal-density-bootstrap-40.md) extends that density to \(E_{1.11}\), with an explicit enclosure around the reconstructed polynomial. The [terminal CDF calculation](finite-beta-terminal-cdf-40.py) and [complete certificate](finite-beta-terminal-cdf-40.json) give a holomorphic transport \(\chi\) on a neighborhood of the filled ellipse \(E\), with

\[
\chi(\pm1)=\pm b,
\qquad \chi(-x)=-\chi(x),
\qquad
\operatorname{Re}\chi'(x)>0.467145738,
\quad |\chi'(x)|<2.639060173.
\tag{2}
\]

The 1,280 CDF patches glue for the exact density. Their normalized image lies strictly inside \(E_{1.11}\). On the real parameter interval, the exact CDF identity says that \(\chi\) pushes the semicircle probability measure

\[
d\mu_{\rm sc}(x)=\frac2\pi\sqrt{1-x^2}\,dx
\tag{3}
\]

to the analytic density differential of the exact equilibrium.

Define the common-endpoint homotopy

\[
H_t(x)=(1-t)bx+t\chi(x),
\qquad h_t(x)=H_t(x)/b,
\qquad 0\le t\le1.
\tag{4}
\]

Convexity gives \(h_t(E)\subset E_{1.11}\), and (2) gives

\[
\operatorname{Re}H_t'(x)>0.467145738.
\tag{5}
\]

Since \(E\) is convex, every divided difference of \(H_t\) has positive real part. Hence every \(H_t\) is injective on the filled ellipse, with no collision of distinct parameters.

The saved image boxes give the stronger uniform strip bound

\[
\sup_{t\in[0,1],\,x\in E}|\operatorname{Im}h_t(x)|
<0.065706218115.
\tag{6}
\]

Therefore every independent mixed-time difference has imaginary part less than \(0.131412436230\) in modulus. The nearest noncoincidence force divisors are \(\pm\alpha,\pm b_v,\pm2b_v\), where

\[
\alpha=2\pi/5,\qquad b_v=\pi/5-i\pi/\sqrt{15}.
\tag{7}
\]

Their certified normalized imaginary margins are greater than \(0.71239728\), \(0.001958713077\), and \(0.13532986\), respectively. In angular distance, the smallest of these lower bounds is greater than \(0.002042658832\). These bounds hold for

\[
H_t(x)-H_s(y),\qquad t,s\in[0,1],\quad x,y\in E,
\tag{8}
\]

with \(t,s\) independent. The remaining complete smooth-product factors are already holomorphic and nonzero on \(2bE_{1.45}\), which contains the mixed difference domain \(b(E_{1.11}-E_{1.11})\). Thus every noncoincidence zero and pole of the complete conditional pair factor is excluded throughout the deformation.

## Transfer lemma

Write the complete conditional angular force, with the first regular Gaussian mode removed, as

\[
\mathcal K(d)=\frac2d+\mathcal K_{\rm reg}(d).
\tag{9}
\]

The second term includes all six shifted Cauchy poles and the complete smooth remainder. For the normalized density variable, define

\[
\omega(z)=\frac1\pi\sqrt{1-z^2}\,A_*(z)\,dz,
\tag{10}
\]

using the branch positive on \((-1,1)\). Let \(C_t=h_t([-1,1])\) and \(\Gamma_t=bC_t\), oriented from their negative to positive endpoint.

**Lemma.** Suppose \(A_*\) is holomorphic on the density domain, each \(C_t\) is a regular simple arc joining \(-1\) to 1, the branch in (10) continues through the homotopy, and \(\mathcal K_{\rm reg}(b(z-y))\) has no pole for every independent mixed-homotopy pair. If the original straight-cut force equation holds, then

\[
\boxed{\quad
\operatorname{PV}\int_{\Gamma_t}
\mathcal K(\theta-\zeta)\,d\nu_t(\zeta)
=2g_*\sin\theta,
\qquad \theta\in\operatorname{int}\Gamma_t,
\quad}
\tag{11}
\]

where \(d\nu_t(bz)=\omega(z)\) along the continued branch. In particular, at \(t=1\), \(d\nu_1=\chi_*d\mu_{\rm sc}\) is the exact positive-mass measure from the CDF certificate.

All hypotheses hold for (1)--(8). The branch requirement follows concretely from (5): on the real parameter interval, \(\operatorname{Re}H_t(x)\) lies strictly between \(-\operatorname{Re}b\) and \(\operatorname{Re}b\). Thus no interior point of \(C_t\) lies on either outward real ray \(( -\infty,-1]\) or \([1,\infty)\). Equation (10) is holomorphic on the density ellipse with those rays removed, and its square-root endpoint zeros are integrable. Small endpoint connectors have vanishing integrals as their length tends to zero.

**Proof of the compact part.** Fix a target \(z\) on any one of the arcs. The mixed-time guard makes the one-form

\[
\mathcal K_{\rm reg}(b(z-y))\omega(y)
\tag{12}
\]

holomorphic throughout the integration-contour deformation, with the endpoint behavior just described. Cauchy's theorem therefore gives

\[
\int_{C_t}\mathcal K_{\rm reg}(b(z-y))\omega(y)
=\int_{[-1,1]}\mathcal K_{\rm reg}(b(z-y))\omega(y).
\tag{13}
\]

The strict guard makes this identity valid on a neighborhood of each target arc. Using only target-target and old-target clearance would not justify (13); a singularity inside the intervening deformation could then contribute a residue.

**Proof of the diagonal part.** Put

\[
M_t(z)=\int_{C_t}\frac{\omega(y)}{z-y},\qquad z\notin C_t,
\qquad
F_A(z)=\sum_{j\ge0}a_j^*T_{2j+1}(z).
\tag{14}
\]

The density bootstrap and exact force identity make \(F_A\) holomorphic on the required density domain. For the original real cut, the Chebyshev Cauchy identity is

\[
M_0(z)=F_A(z)-\sqrt{z^2-1}\,A_*(z),
\tag{15}
\]

with the square root asymptotic to \(z\) off the cut. Move the square-root cut along \(C_t\), obtaining \(S_t(z)\). Across \(C_t\), the Plemelj jump of \(M_t\) cancels the jump of \(S_tA_*\); the endpoint singularities of their sum are removable. Contour deformation away from the homotopy then shows

\[
M_t(z)+S_t(z)A_*(z)=F_A(z).
\tag{16}
\]

There is a common open region for this comparison above the strip in (6), still inside the density ellipse. Alternatively, (16) follows by continuing the same germ during the homotopy. Taking the average of the two boundary values on \(C_t\), where \(S_{t,+}+S_{t,-}=0\), gives

\[
\boxed{\quad
\operatorname{PV}\int_{C_t}\frac{\omega(y)}{z-y}=F_A(z).
\quad}
\tag{17}
\]

This treats the coincidence pole with the transported principal-value prescription. It is not permissible simply to include that pole in (13).

Multiplying the original force equation by \(b/2\), its diagonal term is exactly \(F_A\). Combining (13) and (17), and continuing the original analytic force identity to the density domain, proves (11). The CDF relation then identifies the terminal measure as positive in its mass parameter. This proves the lemma.

## Euler--Lagrange identity and kernel branch

The same guard fixes the complete logarithmic branch. Let \(\mathcal P(d)\) denote the conditional pair factor whose logarithmic derivative is \(\mathcal K(d)\). After removing its ordinary coincidence zero,

\[
\mathcal P(d)=d^2G(d).
\tag{18}
\]

One convenient convex normalized difference domain is

\[
\mathcal D=2\operatorname{int}E_{1.12}
\cap\{z:\ |\operatorname{Im}z|<0.132\}.
\tag{19}
\]

It contains every normalized mixed difference in (8). The six separated divisors lie outside its strip, and the remaining smooth-product factors are regular on the larger certified domain. Hence \(G\) is holomorphic and nonzero on \(b\mathcal D\). Fix its holomorphic logarithm by continuation from the original pair germ at zero.

For the terminal transport, define the analytic divided difference and regular pulled-back kernel

\[
D_\chi(x,y)=\frac{\chi(x)-\chi(y)}{x-y},
\qquad D_\chi(x,x)=\chi'(x),
\]

\[
K_\chi(x,y)=2\log D_\chi(x,y)
+\log G(\chi(x)-\chi(y)).
\tag{20}
\]

The logarithm of \(D_\chi\) is unambiguous on the branch reached from \(b\): by (2), every divided difference lies in the right half-plane. Thus (20) is a holomorphic symmetric kernel on a neighborhood of \(E^2\), with its branch fixed by the actual homotopy.

Integrating (11) along the connected support gives the exact complex Euler--Lagrange identity. In semicircle coordinates it is

\[
\boxed{\quad
2g_*\cos\chi(x)
+\int K_\chi(x,y)\,d\mu_{\rm sc}(y)
=c-2x^2,
\qquad x\in E,
\quad}
\tag{21}
\]

for one complex constant \(c\). On the real interval this follows because the universal logarithmic semicircle potential is \(2x^2\) plus a constant. Both remaining sides of (21) are holomorphic in \(x\), so the identity extends to the filled ellipse. The exact equilibrium is therefore centered on the certified positive-mass contour, rather than merely on the original complex straight segment.

## Cycle scope and regulator

The independent-time guard also permits separate deformation of finitely many eigenvalue variables between the support arcs \([-b,b]\) and \(\chi([-1,1])\). The original integrand has an ordinary zero at coincidences, not a pole, and all other relevant pair divisors are excluded. For an analytic conditional one-body factor, the two finite-rank support-arc integrals are consequently related by an ordinary common-endpoint contour deformation with no residue contribution.

This statement concerns those fixed-endpoint support arcs. Enlarging the core past the soft endpoints changes \(H_t(\pm(1+\varepsilon))\), so endpoint connectors and their boundary currents must then be retained. It does not remove the exterior or cap terms relating the core to the original full gauge cycle, and it does not imply noncancellation or dominance of that cycle.

The exact endpoint-linear family already extends holomorphically in the original regulator \(\delta\). The density bootstrap mechanism and the strict CDF and homotopy margins persist in a sufficiently small common regulator neighborhood. Therefore this transfer also applies to the original \(\delta_N=\beta/N^2\) for all sufficiently large ranks, after the corresponding equilibrium and CDF contour are continued. This is a qualitative collar statement; no explicit regulator radius or rank threshold is claimed.

The terminal positive-mass contour satisfies the exact conditional force equation and its full complex Euler--Lagrange identity. The [terminal Hessian witness](finite-beta-terminal-hessian-witness-40.md) additionally certifies an explicit bounded even zero-mass semicircle variation with real quadratic energy \(Q<-0.00719385174138417007\). Thus this exact terminal equilibrium has a negative real-Hessian direction; the positive-real coercivity condition fails there. A complex Schur-gap certificate, a solution of outer Gaussian stationarity, and control of the complementary current in the full physical cycle remain unresolved.
