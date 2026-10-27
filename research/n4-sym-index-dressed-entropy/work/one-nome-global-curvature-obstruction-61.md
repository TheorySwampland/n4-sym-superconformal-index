# Global curvature obstruction and a directional replacement

Date: 2026-10-27. Batch 61, baseline `e96fd06`. The exploration entry was read in full. At the actual canonical phase, the single-coefficient certificate from the [collective regularized flow](one-nome-regularized-collective-flow-60.md) has a parameter-uniform lower floor of \(\log2\). It therefore cannot certify an upper pressure below the gravitational comparison bound \(0.306827\), regardless of the regularization, tube width, or finite flow time. This remains true after improving the old global-curvature coefficient by a factor of two, and even after replacing the full Hessian norm by a global one-sided vertical-curvature bound.

The obstruction concerns that upper-certificate functional. It is not a lower bound on the physical index, and it is not a failure of the collective flow itself. The second part of this note replaces the global absolute Hessian bound in the dissipation estimate by a signed directional quantity, with a finite quartic certification route.

## Certificate functional and the large-regularization obstruction

Use the complete physical product \(K(z)=W(e^{iz})\) and all four physical phases from the [outward certificate data](one-nome-global-curvature-certificate-61.json). No source mode is omitted. Put

\[
\ell_\eta(x,y)=\frac12\log(|K(x+iy)|^2+\eta^2),\qquad
a_\eta(t)=\partial_y\ell_\eta(t,0),\qquad \eta>0,
\]
\[
E_\eta(\rho)=\frac12\iint\ell_\eta(t-s,0)d\rho(t)d\rho(s),
\qquad
D_\eta(\rho)=\int(a_\eta*\rho)^2d\rho,
\]
\[
V_{\eta,c}=\sup_{\rho\in\mathcal P(\mathbb T)}
\bigl[E_\eta(\rho)-cD_\eta(\rho)\bigr].
\tag{1}
\]

The 60 certificate has \(c=(1-e^{-4C_2T})/(4C_2)\), or
\(c=(1-e^{-(4C_2+4C_1/b)T})/(4C_2+4C_1/b)\) with the tube-protecting mobility. The complete-graph quadratic form permits a sharper global coefficient; the argument below covers the larger class

\[
0\le c\le\frac1{2C_2},
\qquad
C_2\ge\sup_{|y|\le\omega}\|\nabla^2\ell_\eta(x,y)\|_{\rm op},
\quad\omega>0.
\tag{2}
\]

The class being excluded uses one scalar \(\eta\) and one coefficient \(c\), common to every measure in (1). They may depend on the physical phase. The conclusion does not cover measure-dependent regularization, a direct certificate for the terminal flow energy, or later and panelwise dissipation bounds.

Because \(K(0)=0\) and \(a_\eta(0)=0\), an atom has

\[
E_\eta(\delta_t)=\frac12\log\eta,\qquad
D_\eta(\delta_t)=0.
\tag{3}
\]

Thus \(\eta\ge4\) already implies \(V_{\eta,c}\ge\log2\). The atom is a legitimate test of the smooth surrogate supremum. The unsmoothed physical product vanishes at collisions, so (3) is not an assertion that an atomic configuration contributes positively to the original integral.

## A real-axis amplitude forces large global curvature

At any real \(t\ne0\), Taylor's integral identity and
\(\ell_\eta(0,0)=\log\eta\), \(\partial_x\ell_\eta(0,0)=0\) give

\[
\boxed{\quad
C_2\ge\frac{\log(1+|K(t)|^2/\eta^2)}{t^2}.
\quad}
\tag{4}
\]

Only one complete-product amplitude is needed. The bound holds for every positive tube width because its proof stays on the real axis. In particular, for \(\eta\le\eta_*\), replace \(\eta\) on the right by \(\eta_*\) to obtain a uniform lower bound.

A complementary pointwise formula can be useful when derivatives are available. Where \(K(t)\ne0\), let
\(A=K'/K\), \(B=(\log K)''\), and
\(\lambda_\eta=|K|^2/(|K|^2+\eta^2)\). Then

\[
\nabla^2\ell_\eta
=\lambda_\eta\nabla^2\log|K|
+2\lambda_\eta(1-\lambda_\eta)
\nabla\log|K|\nabla\log|K|^{\mathsf T},
\]
\[
\|\nabla^2\ell_\eta\|_{\rm op}
=\lambda_\eta(1-\lambda_\eta)|A|^2
+\lambda_\eta|B+(1-\lambda_\eta)A^2|
\ge\lambda_\eta|B|.
\tag{5}
\]

The last inequality also follows directly from the positive eigenvector of the harmonic Hessian \(\nabla^2\log|K|\), whose eigenvalues are \(\pm|B|\). Formula (4) is sufficient for the actual certificate below.

The reason this bound is strong is the exact collision coefficient

\[
K(z)=\mathcal C^2z^2(1+O(z^2)),\qquad
\mathcal C=\exp\sum_{m\ge1}\frac{f_m}{m}.
\tag{6}
\]

The Haar factor contributes \(z^2\), and the regular pair source at zero contributes \(\exp(2\sum f_m/m)\). Large \(|\mathcal C|\) makes the regularized collision profile steep at a small real separation, even though the desired collective descent need not point in that steep direction.

## Uniform dissipation bound for a simple physical trial density

Take

\[
d\rho_*(t)=\frac{1+\cos t}{2\pi}\,dt.
\tag{7}
\]

Its only nonzero positive Fourier moment is \((\rho_*)_1=1/2\). The unregularized complete energy is therefore

\[
E_\eta(\rho_*)\ge E_0(\rho_*)=
\frac{\operatorname{Re}f_1-1}{4}=:E_*.
\tag{8}
\]

On the real circle, the vector collision factor has real logarithmic derivative, so
\(a_0(t)=2\sum_{m\ge1}(\operatorname{Im}f_m)\sin mt\).
The exact relation is \(a_\eta(t)=\lambda_\eta(t)a_0(t)\), with
\(0\le\lambda_\eta\le1\). The function \(a_\eta\) is odd. If its first sine coefficient is \(a_{\eta,1}\), then

\[
a_\eta*\rho_*=\frac{a_{\eta,1}}2\sin t,
\qquad D_\eta(\rho_*)=\frac{a_{\eta,1}^2}{8}.
\]
\[
a_{\eta,1}^2
\le\frac1\pi\int_0^{2\pi}a_0(t)^2dt
=4\sum_{m\ge1}(\operatorname{Im}f_m)^2,
\qquad
D_\eta(\rho_*)\le\frac12 S,
\quad S:=\sum_{m\ge1}(\operatorname{Im}f_m)^2.
\tag{9}
\]

This bound is uniform in \(\eta\). It does not assume that pairwise damping decreases the full collective force pointwise; it uses the exact Fourier response of the trial density and Cauchy--Schwarz.

## Actual all-parameter obstruction

The companion [certificate script](one-nome-global-curvature-certificate-61.py) and [outward data](one-nome-global-curvature-certificate-61.json) use 192-bit arithmetic and 1024 source modes with the full tail. They certify

\[
E_*>\frac{359}{500},\qquad
S<18,\qquad
|K(1/20)|>11.
\tag{10}
\]

The reported central values are
\(E_*=0.71844059956600539164\),
\(S<17.503224386412398\), and
\(|K(1/20)|=11.38093783496287\) to the displayed precision.
For every \(0<\eta\le4\), equation (4) gives

\[
C_2\ge400\log\left(1+\frac{|K(1/20)|^2}{16}\right)
>400\log\frac{137}{16}>800.
\tag{11}
\]

The last elementary inequality follows from \(e<11/4\), hence
\(e^2<121/16<137/16\). The rational bound \(e<11/4\), for example, follows by summing its series through degree three and bounding the remaining factorial tail by a geometric series.

Combining (2), (8), (9), and (11),

\[
V_{\eta,c}\ge E_*-cD_\eta(\rho_*)
\ge E_*-\frac{S}{4C_2}
>\frac{359}{500}-\frac{18}{3200}
=\frac{5699}{8000}>\frac7{10}>\log2
\qquad(0<\eta\le4).
\tag{12}
\]

For the last comparison, the exponential series through degree four gives \(e^{7/10}>2\). The sharper outward numbers yield \(C_2>883.10571887777\) and a small-regularization floor above \(0.7134855800\).

Together with (3), this proves the parameter-uniform statement

\[
\boxed{\qquad
V_{\eta,c}\ge\log2\approx0.6931471805599453
\quad\text{for all }\eta>0\text{ and all coefficients in (2).}
\qquad}
\tag{13}
\]

It includes every tube width and finite time allowed in the 60 construction, and the factor-two improvement of its crude curvature estimate. The gap between this floor and \(0.306827\) exceeds \(0.3863201805\). Refining a grid, increasing a Bernstein degree, or sharpening the existing optimization of this same functional cannot cross that gap. The Jacobian, self-diagonal, factorial, and scalar normalization have lower-than-quadratic-rank logarithms and cannot remove this quadratic-rank floor.

## A global vertical-curvature bound has the same obstruction

The full Hessian norm in (4) is not needed for the strongest obstruction. Let \(K_v\) be any global upper bound for the single vertical derivative \(\ell_{\eta,yy}\) on the protected tube. This is a one-sided bound; negative vertical curvature need not be bounded in modulus. At \(t_0=1/20\), put

\[
L_{yy}(t_0)=\frac12\csc^2(t_0/2)
+2\sum_{m\ge1}m\operatorname{Re}f_m\cos(mt_0).
\]
\[
K_v\ge\ell_{\eta,yy}(t_0,0)
\ge\frac{|K(t_0)|^2}{|K(t_0)|^2+16}L_{yy}(t_0)>250
\qquad(0<\eta\le4).
\tag{14}
\]

The middle inequality follows from (5) and \(L_{yy}(t_0)>0\). The same outward certificate gives
\(L_{yy}(t_0)=836.2812679289362391\) and a lower bound above
\(744.33533633714\) for the weighted expression in (14), with the complete derivative tail included.

The complete-graph directional estimate below allows at most \(c\le1/(2K_v)\) for a single constant global ceiling. Therefore, for \(\eta\le4\), the trial density gives
\(V_{\eta,c}>359/500-18/(4\cdot250)=7/10>\log2\).
The sharper outward small-regularization floor is above \(0.7125617894612260\). The atom argument remains unchanged for \(\eta\ge4\). Thus the universal floor (13) survives this more selective global-curvature improvement as well. The next section must retain actual force differences, not merely choose a smaller global derivative norm.

## Exact directional curvature

The global obstruction does not apply to a certificate retaining the actual dissipation during the flow. For the plain flow of the 60 note, let
\(p=N^{-1}\nabla_yU_{N,\eta}\), \(A_y=p_y\), and
\(D=N^{-1}\sum_jp_j^2\). Its exact evolution is

\[
D'=-2\kappa_{\rm dir}D,
\qquad
\kappa_{\rm dir}=
\frac{p^{\mathsf T}A_yp}{p^{\mathsf T}p}
=\frac{\sum_{j<k}\ell_{\eta,yy}(z_j-z_k)(p_j-p_k)^2}
{N\sum_jp_j^2},
\tag{15}
\]

when \(D>0\). At \(D=0\), the equivalent quadratic-form inequality below remains meaningful. Only an upper bound on this signed, force-weighted curvature is needed. Taking absolute values of every Hessian entry discards this information.

The elementary complete-graph identity
\(\sum_{j<k}(p_j-p_k)^2=N\sum_jp_j^2\), since \(\sum_jp_j=0\), proves \(\kappa_{\rm dir}\le C_2\). This explains the factor-two improvement already covered by (13). A useful replacement must improve on this global bound by retaining the differences \(p_j-p_k\) and the signs of the actual curvature.

For a configuration measure \(\mu\) on the complex cylinder, define

\[
p_\mu(z)=\int\ell_{\eta,y}(z-w)d\mu(w),\qquad
D(\mu)=\int p_\mu^2d\mu,
\]
\[
Q(\mu)=\frac12\iint
\ell_{\eta,yy}(z-w)[p_\mu(z)-p_\mu(w)]^2
d\mu(z)d\mu(w).
\tag{16}
\]

Here the derivatives are real derivatives with respect to the imaginary component of the difference. The finite-rank expression is exactly \(\kappa_{\rm dir}=Q(\mu_N)/D(\mu_N)\). Thus the needed certificate is

\[
Q(\mu)\le kD(\mu)
\tag{17}
\]

on the states reached during a time panel. This is a quartic inequality in the measure after homogenizing the cubic denominator by its unit mass. It does not require a spectral bound on the complete Hessian in all configuration directions.

## Why the collision obstruction cancels directionally

At the initial real circle this distinction is analytic, not merely aspirational. Put \(b_m=\operatorname{Im}f_m\), and let \(a_0(t)=2\sum b_m\sin mt\). The function \(a_0\) is smooth and vanishes at collisions. On the punctured real circle,

\[
a_\eta'=\lambda_\eta a_0'
+2\lambda_\eta(1-\lambda_\eta)a_0\operatorname{Re}(K'/K).
\tag{18}
\]

Although \(K'/K\sim2/t\), the product
\(a_0\operatorname{Re}(K'/K)\) is bounded. Consequently every \(a_\eta\) has a common Lipschitz bound independent of \(\eta\). One explicit choice is

\[
\|a_\eta'\|_\infty\le L,
\qquad
L=4\sum_{m\ge1}m|b_m|
+2\left(\sum_{m\ge1}|b_m|\right)
\left(\sum_{m\ge1}|\operatorname{Re}f_m|\right).
\tag{19}
\]

Indeed, \(\operatorname{Re}(K'/K)=\cot(t/2)-2\sum\operatorname{Re}f_m\sin mt\), and
\(|\sin mt\,\cot(t/2)|\le2m\). All sums in (19) converge for the complete source.

For every real-circle probability measure, its collective force therefore obeys
\(|p(t)-p(s)|\le\pi L|\sin((t-s)/2)|\).
Meanwhile

\[
\ell_{\eta,yy}(t,0)
=\lambda_\eta\left[
\frac12\csc^2(t/2)+2\sum_{m\ge1}m\operatorname{Re}f_m\cos mt\right]
+2\lambda_\eta(1-\lambda_\eta)a_0(t)^2.
\tag{20}
\]

The factor \([p(t)-p(s)]^2\) in (16) cancels the inverse-square Haar collision. For example, if
\(A_0=2\sum|b_m|\) and
\(R_0=2\sum m|\operatorname{Re}f_m|\), then

\[
Q(\rho)\le\frac{\pi^2L^2}{2}
\left(\frac12+R_0+\frac{A_0^2}{2}\right)
\tag{21}
\]

uniformly in \(\eta\) and in the real-circle probability measure. This conservative bound is not proposed as the quantitative final certificate. Its significance is that the directional numerator has no regularized-collision divergence, whereas the global curvature entering (11) does. A sharper numerical or interval treatment should retain the finite quartic expression (16), including its signs, rather than replace it by (21).

This cancellation is confined to the ordinary diagonal on the initial real circle, or to a later curve where a suitable force Lipschitz bound has separately been proved. At a translated vector contact, two distinct points can have the same image modulo the vector torus while their collective forces differ. Their force difference need not vanish, so the contact curvature need not cancel in (16). Actual time panels must retain those contacts and certify their contribution; the initial-circle argument does not authorize dropping them.

## Actual negative initial directional curvature

There is already a constructive quantitative distinction at the canonical phase. For
\(d\rho_r=(1+2r\cos t)dt/(2\pi)\), with \(0<r\le1/2\) and \(\operatorname{Im}f_1\ne0\), the limit \(\eta\downarrow0\) on the initial real circle has

\[
p_0(t)=2r\operatorname{Im}f_1\sin t,\qquad
D_0=2r^2(\operatorname{Im}f_1)^2,
\]
\[
\boxed{\quad
\kappa_0=1+r^2+(r^2-1)\operatorname{Re}f_1
-2r^2\operatorname{Re}f_2.
\quad}
\tag{22}
\]

This is an identity for the complete source. To derive it, divide (16) by \(D_0\); the remaining factor is
\(\iint\ell_{0,yy}(t-s)(\sin t-\sin s)^2d\rho_r(t)d\rho_r(s)\).
The Haar term reduces to \(1+\cos(t+s)\), whose expectation is \(1+r^2\). For the source, the integrals
\(I_m=\iint\cos m(t-s)(\sin t-\sin s)^2d\rho_r(t)d\rho_r(s)\)
are \(I_1=(r^2-1)/2\), \(I_2=-r^2/2\), and zero for every \(m\ge3\). All higher modes disappear by exact orthogonality, not by a source truncation.

The uniform Lipschitz estimate (19) implies \(p_\eta\to p_0\) uniformly. Equations (20)--(21) dominate the collision term for the smooth density \(\rho_r\), so dominated convergence gives
\(D_\eta\to D_0\), \(Q_\eta\to Q_0\), and \(\kappa_\eta\to\kappa_0\).
For the trial \(r=1/2\), the same outward source certificate verifies

\[
\kappa_0=\frac54-\frac34\operatorname{Re}f_1
-\frac12\operatorname{Re}f_2
\approx-1.51150566705960906493<-\frac32,
\]
\[
D_0\approx5.34484099303931719570>5,
\qquad
\lim_{\eta\downarrow0}D_\eta'(0)
=-2\kappa_0D_0
\approx16.15751490102287293781>15.
\tag{23}
\]

Consequently every sufficiently small positive regularization has increasing initial dissipation for this smooth trial, despite the large positive global-curvature ceiling. The statement concerns the plain flow at the initial real cycle; no quantitative positive-\(\eta\) interval or finite time panel has been certified. The initial derivatives of the energy are \(E_\eta'(0)=-D_\eta(0)\) and \(E_\eta''(0)=-D_\eta'(0)\), so both have strictly negative limits here. This provides a concrete reason to pursue the directional replacement rather than the scalar global-curvature reduction.

## Panelwise descent and finite certification

Let \(0=t_0<t_1<\cdots<t_J=T\). Suppose (17) is certified with a number \(k_j\) throughout the states reached on the \(j\)-th panel. Define

\[
\Phi(k,\Delta)=
\begin{cases}
(1-e^{-2k\Delta})/(2k),&k\ne0,\\
\Delta,&k=0.
\end{cases}
\]
\[
D(t_{j+1})\ge e^{-2k_j\Delta_j}D(t_j),\qquad
E(t_{j+1})\le E(t_j)-\Phi(k_j,\Delta_j)D(t_j).
\tag{24}
\]

These statements hold for negative as well as positive \(k_j\). The cumulative coefficient inferred from \(D(0)\) alone is

\[
\sum_{j=0}^{J-1}
\exp\left(-2\sum_{i<j}k_i\Delta_i\right)
\Phi(k_j,\Delta_j).
\tag{25}
\]

Unlike the fixed positive-curvature coefficient in (2), it need not saturate at \(1/(2C_2)\). Retaining certified lower values of \(D(t_j)\) directly can be stronger than propagating only \(D(0)\). The globally valid Jacobian estimate from the 60 note can be kept separately; it does not force the same global constant to be used in (24).

The curvature certificate itself has a finite route. Discretize a protected complex tube with maximum point displacement \(\delta\), and put
\(A_{ij}=\ell_{\eta,y}(z_i-z_j)\),
\(B_{ij}=\ell_{\eta,yy}(z_i-z_j)\). For simplex weights \(w\), set

\[
p_i=\sum_jA_{ij}w_j,\qquad
D_h=\sum_iw_ip_i^2,\qquad
Q_h=\frac12\sum_{i,j}w_iw_jB_{ij}(p_i-p_j)^2.
\tag{26}
\]

If \(|\nabla\ell_{\eta,yy}|\le C_3\) on the relevant pair tube, direct transport of the measure gives

\[
|D-D_h|\le4C_1C_2\delta,
\qquad
|Q-Q_h|\le
(4C_1^2C_3+8C_1C_2^2)\delta.
\tag{27}
\]

Thus an upper bound for \(Q_h-kD_h\), plus
\((4C_1^2C_3+8C_1C_2^2+4|k|C_1C_2)\delta\), certifies (17). The constants are obtained from the same complete-product interval procedure as in the 60 note, with one extra derivative. The grid should be enlarged slightly so that transport segments stay in the certified tube.

The polynomial in (26) has degree at most four. After homogenization, finite Bernstein degree elevation or a polynomial/moment certificate applies exactly as in the 60 construction. It is important to retain the actual state restrictions of each time panel; proving (17) over all measures in the entire tube can be unnecessarily weak. A state enclosure or a subdivision used for this purpose must be certified, not inferred from a single sampled trajectory. No such time-panel certificate is claimed in this batch.

## Directional identity with the all-time mobility

The same replacement is compatible with the tube-protecting mobility. Use the notation of the 60 note:
\(m_j=1-y_j^2/b^2\), \(q_j=p_j-\lambda\),
\(F_j=-m_jq_j\), and
\(\mathcal D=N^{-1}\sum_jm_jq_j^2\). Its exact identity is

\[
\mathcal D'=-2\kappa_{\rm mob}\mathcal D,
\qquad
\kappa_{\rm mob}=
\frac{F^{\mathsf T}A_yF+\frac12\sum_jm_j'm_jq_j^3}
{\sum_jm_jq_j^2}.
\tag{28}
\]

The first numerator term is
\(N^{-1}\sum_{j<k}\ell_{\eta,yy}(z_j-z_k)(F_j-F_k)^2\).
The second retains the sign of the mobility variation. Equation (24) applies with a certified upper bound on (28). For finite time the denominator \(\sum m_j\) appearing in \(\lambda\) is bounded below explicitly in the 60 note, so one may clear that positive denominator before applying a polynomial certificate. The global fallback \(\kappa_{\rm mob}\le K_v+2C_1/b\) is valid but is already covered by the obstruction above.

The completed result of this batch is therefore decisive about one implementation choice: the single global-curvature reduction cannot answer the canonical-phase comparison. The next informative calculation is a certified directional or terminal-energy bound along the collective flow, with the whole product and its vector contacts retained. The exact cycle, scalar normalization, finite-rank diagonal accounting, and global Jacobian control from the 60 construction remain available for that calculation.
