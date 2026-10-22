# Critical endpoint coordinate and the Chern–Simons comparison

Date: 2026-10-23. The bare Chern–Simons spectral curve gives an exact square-root endpoint coordinate at the period collision. Its normalization converts a scalar compatibility forcing into a specific candidate displacement coefficient for the full physical homotopy. The conversion is exact in the bare model. Identifying it with the full source requires an additional endpoint-period theorem, which is not proved here.

This record separates that missing statement from the elementary spectral-curve calculation and the existing endpoint data. It does not assert a new full-coupling saddle or a physical contour contribution. The new comparisons await independent review.

## Bare force and coupling

The exact physical factorization in [the affine pair form](finite-beta-affine-pair-normal-form.md) is

\[
W_\delta(p^s)=\text{constant}\cdot
e^{i\pi s^2+s h_\delta(e^{2\pi is})+v_\delta(e^{2\pi is})}
(2\sin\pi s)^2.
\tag{1}
\]

Its zero-modular-source force is

\[
F_0(s)=2\pi\cot(\pi s)+2\pi i s.
\tag{2}
\]

For a normalized measure of mean zero, the standard Chern–Simons saddle in logarithmic coordinate \(u\) has

\[
\frac uT=\operatorname{PV}\int\coth\frac{u-v}{2}\,d\mu(v).
\]

Putting \(u=2\pi is\) converts it to the pair-force equation with

\[
F_T(s)=2\pi\cot(\pi s)+\frac{4\pi^2}{T}s.
\tag{3}
\]

Consequently (2) corresponds to \(T_0=-2\pi i\). This is a statement about the bare factor in (1), not a removal of the physical functions \(h_\delta,v_\delta\).

## Exact endpoint curve

After the centering change from the Stieltjes–Wigert variable to \(Z=e^u\), the cut endpoints are

\[
Z_\pm=\left(e^{T/2}\pm\sqrt{e^T-1}\right)^2,
\qquad Z_+Z_-=1.
\tag{4}
\]

This follows directly from the endpoint formula in [Mariño, *Les Houches lectures on matrix models and topological strings*, §4.1, equations (4.15)–(4.17)](https://arxiv.org/html/hep-th/0410165v3#S4.SS1). Choose the logarithmic endpoint lift \(a\) that approaches \(2\pi i\) at \(T_0\). The square-root and logarithm branches inherited from that continuation give

\[
\cosh(a/2)=e^{T/2}.
\tag{5}
\]

The lift matters: both multiplicative endpoints approach \(Z=1\), while the logarithmic endpoints approach distinct lifts \(\pm2\pi i\).

Write \(a=2\pi i+\eta\), \(T=T_0+\Delta T\). Equation (5) becomes the exact local relation

\[
\boxed{\Delta T=2\log\cosh(\eta/2).}
\tag{6}
\]

The logarithm is its analytic germ at \(\eta=0\). Thus

\[
\begin{split}
\Delta T&=\frac{\eta^2}{4}-\frac{\eta^4}{96}+\frac{\eta^6}{1440}+O(\eta^8),\\
\eta^2&=4\Delta T+\frac23(\Delta T)^2+\frac2{45}(\Delta T)^3+O((\Delta T)^4),\\
\eta&=\pm2\sqrt{\Delta T}\left[1+\frac{\Delta T}{12}+\frac{(\Delta T)^2}{480}+O((\Delta T)^3)\right].
\end{split}
\tag{7}
\]

The normalized period endpoint \(\alpha=a/(2\pi i)\) therefore obeys

\[
\boxed{(\alpha-1)^2=-\frac{\Delta T}{\pi^2}+O((\Delta T)^2).}
\tag{8}
\]

This is an exact analytic normal form for the bare curve, not an exponent fitted to finite-rank data.

## Compatibility normalization

The [full physical boundary-response calculation](finite-beta-folded-boundary-response-26.md) uses the triangular measure \(\mathsf T(s)=1-|s|\) on \([-1,1]\) and the projection

\[
\mathfrak P(H)=\int_0^1[H(x)-H(x-1)]\,dx.
\tag{9}
\]

For the full physical contact-completed force on two fixed period branches, this projection vanishes identically. The actual tail homotopy has forcing \(\varepsilon B_\delta\), with \(\varepsilon=1-\lambda_{\rm tail}\) and

\[
\mathfrak P(B_\delta)=2M_\delta,
\qquad
M_0=0.05422472584263418+1.15233324942824705i
\tag{10}
\]

enclosed in the companion calculation. It is this nonzero projected forcing that excludes a regular perturbation on the two fixed period branches.

For comparison, expanding the actual bare force (3) gives

\[
F_{T_0+\Delta T}(s)=F_{T_0}(s)+\Delta T\,s+O((\Delta T)^2s).
\tag{11}
\]

Since \(\mathfrak P(s)=1\), its projected forcing is \(\Delta T\), or equivalently its \(M\)-normalization is \(\Delta T/2\). Matching that projection alone would set \(\Delta T=2M_0\varepsilon+o(\varepsilon)\). Equations (8) and (11) then predict the model coefficient

\[
\boxed{(\alpha-1)^2=-\frac{2M_0}{\pi^2}\varepsilon+o(\varepsilon).}
\tag{12}
\]

The implication in this last sentence is conditional: the full physical endpoint-period equation must be shown to have the same leading relation after the affine-periodic source and measure response are retained. Equality of one forcing projection does not establish equality of the endpoint equations. The small modular Fourier norm does not by itself give a relative perturbation theorem at the degenerate endpoint.

## Existing physical continuation data

Let \(b_\triangle=\pi/5-i\pi/\sqrt{15}\), and set \(\alpha=b/b_\triangle\) for the symmetric endpoint in the original radian eigenangle. The branch of the square root in (12) pointing toward the saved endpoints is approximately

\[
\sqrt{-2M_0/\pi^2}=-0.333752679+0.349827211i.
\tag{13}
\]

The already resolved checkpoints of [the full-source continuation](finite-beta-full-source-gaussian-domain.json), without rerunning any stationary calculation, give:

| Tail coupling | \((b/b_\triangle-1)/\sqrt{1-\lambda_{\rm tail}}\) |
| --- | --- |
| \(0.8\) | \(-0.250261868+0.298751259i\) |
| \(0.9\) | \(-0.274661843+0.314872206i\) |
| \(0.95\) | \(-0.293725722+0.326608071i\) |

These values motivate the normalized endpoint coordinate, but do not prove convergence to (13), the square-root exponent for the full source, or existence of a smooth branch arbitrarily close to full coupling. The unresolved \(0.975\) checkpoint is not used as evidence for an asymptotic coefficient.

The next analytic step is to derive the actual free-endpoint solvability condition with the complete \(s h_\delta+v_\delta\) interaction and the specified vector-contact boundary value. Even proving (12) for that condition would leave the finite-rank signed contour, its participation, and the coefficient-window limit to be controlled.
