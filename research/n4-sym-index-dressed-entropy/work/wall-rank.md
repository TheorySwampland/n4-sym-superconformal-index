# Mixed-wall magnetic rank

Date: 2026-10-17. A completed core with \(h\) light wall outliers has a rank-\(h\) hyperbolic dual. The duality below retains arbitrary masses, both chiralities, all mesons, the contact polynomial, and the original trace projection. On a fixed pole-free mass domain, its absolute magnetic integral is bounded uniformly for \(1\le h\le\kappa N\), with any fixed \(\kappa<1/4\). The complete normalized trace core has logarithmic upper bound \(O(Nh)\), rather than \(O(N^2)\) independent of \(h\).

This is a theorem about the specified hyperbolic completion. It does not transfer the finite-\(\tau\) heavy insertion, identify an original compact elliptic cycle with this completion, or bound the external elliptic interaction between different wall outliers. Those distinctions remain necessary when using this result in the original index.

The later [wall-multiple-action.md](wall-multiple-action.md) combines this structure with the external scalar and exact external interactions. [wall-mass-system.md](wall-mass-system.md) then includes the full heavy insertion and proves uniform suppression of the completed model on an interior physical wall domain. The actual compact connection remains open; the scope statements below concern the initial estimate proved here.

## Physical coordinate

Use the ray and equal flavor of [wall-duality.md](wall-duality.md),

\[
\tau=\frac{\beta}{2\pi}(-1/\sqrt3+i),\qquad
\Delta=\frac{1+2\tau}{3}.
\tag{1}
\]

Let \(h_+\) outliers approach the positive first wall and \(h_-\) approach the negative first wall. Set

\[
h=h_++h_-,\quad n=N-h,\quad
p=3h_+,\quad q=3h_-,\quad f=p+q=3h,\quad \chi=p-q.
\tag{2}
\]

Write the outliers and the central core relative to the same center \(c\):

\[
t_e=c+\frac{\sigma_e}{3}+s_e,\qquad
u_j=c-i\tau x_j,\qquad \sum_jx_j=0,
\qquad
c=-\frac{(h_+-h_-)/3+\sum_es_e}{N},
\tag{3}
\]

where \(\sigma_e=\pm1\). Thus \(s_e\), rather than the absolute position \(t_e-\sigma_e/3\), measures distance from the conditional core wall. The light masses are

\[
\mu_e=i\left(\frac23-\frac{s_e}{\tau}\right)
\quad(\sigma_e=+1),\qquad
\nu_e=i\left(\frac23+\frac{s_e}{\tau}\right)
\quad(\sigma_e=-1),
\tag{4}
\]

each repeated three times in the equal-flavor problem. Keeping the masses distinct temporarily gives useful holomorphic identities and allows their coincident specialization at the end.

The exact light identity [wall-duality.md, equation (7)](wall-duality.md) contributes \(+\pi i x_j^2/2\) per flavor to the original conditional Gaussian \(e^{-\pi iN\sum_jx_j^2}\). Therefore the electric bare level is

\[
K=N-\frac32h=n-\frac h2.
\tag{5}
\]

The mass-dependent scalar from every light extraction and the external classical action must still be retained separately. The formula below concerns the hyperbolic core after that extraction.

## Exact duality

Put \(\Gamma(z)=\Gamma_h(z;i,i)\), \(\zeta=e^{\pi i/12}\), and

\[
D_r(x)^2=\prod_{j<k}4\sinh^2\pi(x_j-x_k).
\tag{6}
\]

For a generic FI variable \(L\), define

\[
\begin{aligned}
Z_{n,K}(\mu;\nu;L)
={}&\frac1{n!}\int_{\mathcal C_e^n}
 e^{-\pi iK\sum_jx_j^2-\pi iL\sum_jx_j}D_n(x)^2\\
&\hspace{12mm}\times
\prod_{j=1}^n\left[
\prod_{a=1}^p\Gamma(x_j+\mu_a)
\prod_{b=1}^q\Gamma(\nu_b-x_j)
\right]d^nx.
\end{aligned}
\tag{7}
\]

Let

\[
S_+=\sum_a\mu_a,\quad S_-=\sum_b\nu_b,\quad
T_+=\sum_a\mu_a^2,\quad T_-=\sum_b\nu_b^2,\quad
S=S_++S_-,\quad D=S_+-S_-.
\tag{8}
\]

Empty sums and products have their usual meaning. The magnetic integral is

\[
\begin{aligned}
\widetilde Z_h(L)
={}&\frac1{h!}\int_{\mathcal C_m^h}
e^{\pi iK\sum_jy_j^2-\pi i(\chi i-L)\sum_jy_j}D_h(y)^2\\
&\hspace{12mm}\times
\prod_{j=1}^h\left[
\prod_{a=1}^p\Gamma(i-\mu_a-y_j)
\prod_{b=1}^q\Gamma(i-\nu_b+y_j)
\right]d^hy.
\end{aligned}
\tag{9}
\]

For \(K>|\chi|/2\), the rank is \(K+f/2-n=h\), and the exact identity is

\[
\boxed{
Z_{n,K}(\mu;\nu;L)
=\zeta^{\Xi}e^{\pi i A(L)/2}
\prod_{a,b}\Gamma(\mu_a+\nu_b)\,
\widetilde Z_h(L),\qquad
\Xi=K^2-\frac{\chi^2}{4}+2,
}
\tag{10}
\]

where

\[
\begin{aligned}
A(L)={}&
-\left(K+\frac\chi2\right)T_+
-\left(K-\frac\chi2\right)T_-
+\frac12S^2+(2n-f)iS\\
&-n^2+fn-\frac{13h^2+\chi^2}{4}
+\frac12L^2+L(D-\chi i).
\end{aligned}
\tag{11}
\]

Equation (10) follows by inverting [Benini–Closset–Cremonesi, equation (5.18)](https://arxiv.org/pdf/1108.5373), applied to the rank-\(h\), level-\(-K\) theory with \(p\) antifundamentals of mass \(i-\mu_a\), \(q\) fundamentals of mass \(i-\nu_b\), and FI parameter \(\chi i-L\). Their \(\lambda\) equals \(L\), and their \(c(X)\) at \(\omega_1=\omega_2=i\) equals \(e^{-\pi iX/2}\). The source mesons are \(\Gamma(2i-\mu_a-\nu_b)=\Gamma(\mu_a+\nu_b)^{-1}\), explaining the mesons in (10) after inversion.

For completeness, the unequal mean masses can be centered explicitly. When \(p,q>0\), set

\[
\bar\mu=S_+/p,\quad \bar\nu=S_-/q,\quad
\delta=(\bar\nu-\bar\mu)/2,\quad
a=i-(\bar\mu+\bar\nu)/2.
\tag{12}
\]

After \(y=y'+\delta\), the source has common mean \(a\), FI parameter \(\chi i-L-2K\delta\), and zero-mean flavor masses. Substituting these in (5.18), retaining the gauge-translation phase, and expanding gives the polynomial (11). There are no denominators in \(p,q\) in the result; the cases \(p=0\) or \(q=0\) follow by the corresponding one-chirality substitution. At \(h=1,p=3,q=0,\mu_a=\mu\), equations (10)–(11) reduce to [wall-duality.md, equations (16)–(17)](wall-duality.md).

## Trace projection

Define the trace integral using the Gaussian Abel prescription, equivalently the rotated trace hyperplane,

\[
Z_{n,K}^{\mathrm{tr}}(\mu;\nu)
=\frac1{n!}\int\delta\left(\sum_jx_j\right)
e^{-\pi iK\sum_jx_j^2}D_n(x)^2
\prod_{j,a}\Gamma(x_j+\mu_a)
\prod_{j,b}\Gamma(\nu_b-x_j)\,d^nx.
\tag{13}
\]

Fourier projection is \(Z^{\mathrm{tr}}=\frac12\int dL\,Z(L)\). Write \(Y=\sum_jy_j\). The elementary FI integral is

\[
\frac12\int dL\,
e^{\pi iL^2/4+\pi iL[Y+(D-\chi i)/2]}
=e^{i\pi/4}
e^{-\pi i[Y+(D-\chi i)/2]^2}.
\tag{14}
\]

Consequently,

\[
\boxed{
Z_{n,K}^{\mathrm{tr}}(\mu;\nu)
=\zeta^{\Xi}e^{i\pi/4}e^{\pi iB}
\prod_{a,b}\Gamma(\mu_a+\nu_b)\;\mathfrak M_h,
}
\tag{15}
\]

where

\[
\begin{aligned}
B={}&-\frac12\left(K+\frac\chi2\right)T_+
-\frac12\left(K-\frac\chi2\right)T_-
+S_+S_-\\
&+i[(n-q)S_++(n-p)S_-]
-\frac12[n^2-fn+h^2+pq],
\end{aligned}
\tag{16}
\]

and

\[
\begin{aligned}
\mathfrak M_h={}&\frac1{h!}\int_{\mathcal C_m^h}
e^{\pi i[K\sum_jy_j^2-Y^2]-\pi iDY}D_h(y)^2\\
&\hspace{10mm}\times
\prod_{j,a}\Gamma(i-\mu_a-y_j)
\prod_{j,b}\Gamma(i-\nu_b+y_j)\,d^hy.
\end{aligned}
\tag{17}
\]

The \(\chi Y\) terms cancel exactly. The trace condition changes the magnetic quadratic form by the rank-one term \(-Y^2\); it does not replace \(K\) by a scalar level uniformly in all magnetic directions. At \(h=1\), (16) reproduces the scalar of [wall-duality.md, equation (22)](wall-duality.md). If \(dH_n\) denotes induced measure on \(H_n=\{\sum_jx_j=0\}\), its Weyl-normalized integral is \(\sqrt n\,Z_{n,K}^{\mathrm{tr}}\).

## Contour domain

Fix \(0<\theta<\pi/4\). Choose \(0<r_0<r_1<1\) and a sufficiently small fixed \(\varepsilon>0\), and allow every mass in

\[
\mathcal U=\{z:|\operatorname{Re}z|\le\varepsilon,
\ r_0\le\operatorname{Im}z\le r_1\}.
\tag{18}
\]

It suffices to choose \(\varepsilon\tan\theta<\min(r_0,1-r_1)/2\). Then the electric and magnetic contours can be taken as

\[
\mathcal C_e=e^{-i\theta}\mathbb R,\qquad
\mathcal C_m=e^{i\theta}\mathbb R.
\tag{19}
\]

The conditions \(\operatorname{Im}z+\tan\theta\operatorname{Re}z>0\) and \(\operatorname{Im}z-\tan\theta\operatorname{Re}z<1\) keep all electric and magnetic poles on their prescribed sides during rotation. The product mesons have imaginary part in \([2r_0,2r_1]\subset(0,2)\), so their arguments stay in a compact pole-free set. The contour convention is the same as the one specified in [wall-duality.md](wall-duality.md); the source identity is continued with its contours, not across poles without their residues.

For \(h\le\kappa N\), \(\kappa<1/4\), both electric asymptotic levels \(K\pm\chi/2\) are strictly positive. The FI proof of (15) can be made absolutely convergent on its magnetic side by taking \(L=2e^{i\theta}v\), \(v\in\mathbb R\). Ignoring linear terms, the worst joint quadratic form is

\[
(v+X)^2+(K-f/2)\sum_jx_j^2-X^2,
\qquad y_j=e^{i\theta}x_j,\quad X=\sum_jx_j.
\tag{20}
\]

Since \(X^2\le h\sum_jx_j^2\), its residual coefficient is

\[
K-f/2-h=N-4h>0.
\tag{21}
\]

The mass-dependent linear terms do not change coercivity. Fubini therefore justifies (14)–(17), first in this domain and then by meromorphic continuation wherever a specified continuation contour exists.

## Uniform magnetic bound

For fixed \(\theta,\mathcal U,\kappa<1/4\), there is \(C\), independent of \(N,h,p,q\) and all masses in \(\mathcal U\), such that

\[
\boxed{
\frac1{h!}\int_{\mathcal C_m^h}
\left|
e^{\pi i[K\sum y_j^2-Y^2]-\pi iDY}D_h(y)^2
\prod_{j,a}\Gamma(i-\mu_a-y_j)
\prod_{j,b}\Gamma(i-\nu_b+y_j)
\right||d^hy|
\le e^{Ch^2}\left(\frac hN\right)^{h^2/2}.
}
\tag{22}
\]

To prove this, differentiate the light gamma as in [wall-duality.md, equation (5)](wall-duality.md):

\[
\frac{d}{dy}\log\Gamma(i-\mu-y)
=i\pi(\mu+y)\coth\pi(\mu+y).
\tag{23}
\]

The exponentially convergent asymptotic remainder of \(\coth\) can be integrated uniformly on the compact mass domain. On either half of the tilted contour this gives

\[
|\Gamma(i-\mu-e^{i\theta}x)|,
\ |\Gamma(i-\nu+e^{i\theta}x)|
\le C\exp\left[\frac\pi2\sin(2\theta)x^2+C|x|\right].
\tag{24}
\]

The apparent logarithmic-derivative singularities at zeros can be avoided by using the original gamma on a bounded segment; no inverse gamma estimate is required. The magnetic Gaussian and \(3h\) light factors per eigenvalue then leave damping

\[
A=\pi\sin(2\theta)(K-5h/2)
=\pi\sin(2\theta)(N-4h)\ge cN.
\tag{25}
\]

Furthermore,

\[
|2\sinh(\pi e^{i\theta}t)|\le2\pi|t|e^{\pi\cos\theta|t|}.
\tag{26}
\]

All linear terms from (24), the source \(D\), and the Vandermonde are bounded by \(Ch\sum_j|x_j|\). Absorbing them into half of the damping costs at most \(Ch^3/N\). Thus the left side of (22) is at most

\[
e^{Ch^2+Ch^3/N}
(2\pi)^{h(h-1)+h/2}A^{-h^2/2}
\frac{\prod_{j=1}^h j!}{h!}.
\tag{27}
\]

Here the last factor comes from the Gaussian Vandermonde integral with weight \(e^{-A\sum x_j^2/2}\). The elementary bound \(\prod_{j=1}^h j!\le h^{h(h+1)/2}\), together with \(h^h/h!\le e^{O(h)}\) and \(h\le\kappa N\), proves (22). Keeping the product in (27) gives a sharper constant if required.

The restriction on \(h/N\) belongs to this particular absolute-contour estimate. In the all-fundamental case, along the cone where every \(x_j\) tends to negative infinity together, the actual leading damping is \(K-5h/2=N-4h\). The chosen straight contour therefore cannot establish the same bound beyond \(h=N/4\).

## Complete core bound

There are \(pq\le9h^2/4\) mesons, each uniformly bounded on (18). Their product costs at most \(e^{Ch^2}\). In (16), all mass-dependent terms have size \(O(Nh+h^2)\), while the mass-independent quadratic expression is real and contributes only a phase. Equations (15) and (22) therefore yield

\[
\boxed{
\left|\sqrt n\,Z_{n,K}^{\mathrm{tr}}(\mu;\nu)\right|
\le\sqrt n\,
\exp(CNh+Ch^2)
\left(\frac hN\right)^{h^2/2},
\qquad 1\le h\le\kappa N,
\quad \kappa<\frac14.
}
\tag{28}
\]

This estimate is uniform in the chirality split, including the all-positive and all-negative limits, and does not require a lower bound on the completed electric integral. In particular, its signed integral can vanish without invalidating the estimate.

The insertion and external-action steps are now developed in [wall-multiple-action.md](wall-multiple-action.md) and [wall-mass-system.md](wall-mass-system.md). An actual compact-cycle identification is still required before these completed estimates control the corresponding contribution to the original superconformal index.
