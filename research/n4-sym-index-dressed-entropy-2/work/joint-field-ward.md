# Joint Gaussian and gauge moment restriction

Date: 2026-10-28. Eighth analytic batch. Status: exact Gaussian-angle resummation with a hard field annulus, evaluated conditional suppression, and a common-remainder extension, awaiting independent review. The remaining signed gauge integral is unevaluated. No new complete entropy upper bound or counterexample is claimed.

Inside the surviving macroscopic Gaussian annulus, the complete contribution of sufficiently small gauge moments is exponentially negligible. This is an estimate of an actual joint sector on the original unitary gauge contour. It uses neither a Gaussian saddle substituted for the full integral nor a gauge contour deformation.

The useful cancellation is performed before the estimate: every Gaussian angle can be integrated exactly because the retained field event depends only on Gaussian radii. The resulting Bessel product admits a directional bound involving \((|g_m|+\operatorname{Re}g_m)/2\). All higher modes remain present.

## Complete joint integral

The unit entry and current report were reread in full. Use the original physical variables and the full scalar split

\[
|x|=r_N<1,\qquad |u|=|v|=|p|=t\le\frac14,
\qquad q=xuv/p,
\]
\[
f_m=x^m+g_m,\qquad g_m=(1-x^m)h_m,
\qquad
G_{\rm phys}=\sum_{m\ge1}\frac{g_m}{m}.
\tag{1}
\]

Let \(Z_m\) be independent standard complex Gaussians. For a unitary matrix \(U\), put

\[
P_m=\operatorname{Tr}U^m,\qquad
a_m=\sqrt{mh_m}Z_m,\qquad
b_m=\sqrt{mh_m}\overline{Z_m},
\]
\[
L(U,Z)=
\sum_{m\ge1}
\frac{(1-x^m)a_mP_m+b_mP_{-m}}m.
\tag{2}
\]

The [complete Gaussian theorem](gaussian-connected-resummation.md) proves the original fixed-rank identity

\[
I_N=(1-x)e^{-G_{\rm phys}}
\int_{U(N)}
e^{\sum_m x^m|P_m|^2/m}
\mathbb E e^{L(U,Z)}\,dU.
\tag{3}
\]

Its \(SU(N)\) correction, every mode, and the original source completion are retained. Define

\[
\alpha_m=\sqrt{|h_m|/m},\qquad
W_0=\sum_m\alpha_m|Z_m|,
\qquad
A=\sum_m\alpha_m^2,\qquad
\mu=\frac{\sqrt\pi}{2}\sum_m\alpha_m.
\tag{4}
\]

Uniformly over all physical phases,

\[
A\le A_*:=\frac83,\qquad \mu<3.
\tag{5}
\]

The retained event is

\[
\mathcal B_{\epsilon,N}
=\{\epsilon N<W_0<10N\}.
\tag{6}
\]

The following results also hold for an arbitrary smaller event depending only on the radii \((|Z_m|)_{m\ge1}\), provided it is contained in \(W_0>\epsilon N\).

## Exact Gaussian-angle resummation

Write \(Z_m=R_me^{i\vartheta_m}\). Each radius has density \(2R_me^{-R_m^2}\), independently of its uniform angle. Since \(P_{-m}=\overline{P_m}\),

\[
\frac1{2\pi}\int_0^{2\pi}
\exp\left[
R_m\sqrt{\frac{h_m}{m}}
\left((1-x^m)P_me^{i\vartheta_m}
+P_{-m}e^{-i\vartheta_m}\right)
\right]d\vartheta_m
=
I_0\left(2R_m|P_m|\sqrt{\frac{g_m}{m}}\right).
\tag{7}
\]

The identity follows by the entire power series of \(I_0\), so the square-root branch does not matter. For the conditional annulus integral, it gives exactly

\[
\boxed{
\mathbb E\!\left[e^{L(U,Z)}
\mathbf1_{\mathcal B_{\epsilon,N}}\right]
=
\mathbb E_R\!\left[
\mathbf1_{\{\epsilon N<\sum_m\alpha_mR_m<10N\}}
\prod_{m\ge1}
I_0\left(2R_m|P_m|\sqrt{\frac{g_m}{m}}\right)
\right].}
\tag{8}
\]

This is a complete resummation of the Gaussian angles with the hard annulus still present. The source is not truncated to finitely many modes.

For completeness, (7)–(8) may first be used for a finite mode cutoff. The absolute linear source is bounded by \(3NW_0\), and the complete Gaussian estimate

\[
\log\mathbb E e^{sW_0}\le s\mu+\frac{s^2A}{4}
\tag{9}
\]

holds for every \(s\ge0\). Thus the product limit in (8), the original Gaussian integral, and its restricted version follow by dominated convergence at each fixed rank. No grand-canonical exchange is used.

## Directional conditional estimate

Define the nonnegative directional quantity

\[
\kappa_m=
\frac{|g_m|+\operatorname{Re}g_m}{2}
=|\operatorname{Re}\sqrt{g_m}|^2.
\tag{10}
\]

The elementary angular representation of \(I_0\) gives

\[
|I_0(z)|\le I_0(\operatorname{Re}z)
=I_0(|\operatorname{Re}z|).
\tag{11}
\]

For a fixed unitary \(U\), set

\[
v_m=\sqrt{\frac{\kappa_m}{m}}\,|P_m|,
\qquad
V_g(U)=\frac1{N^2}\sum_m v_m^2,
\]
\[
B_g(U)=\frac1N\sum_m\alpha_mv_m.
\tag{12}
\]

The sums converge absolutely. Cauchy–Schwarz gives

\[
B_g(U)\le\sqrt{A\,V_g(U)}.
\tag{13}
\]

The positive Bessel weight in (11) has an exact Gaussian interpretation:

\[
\mathbb E_R\!\left[
\Phi(R)\prod_m I_0(2v_mR_m)\right]
=
e^{\sum_m v_m^2}
\mathbb E\,
\Phi\bigl((|Z_m+v_m|)_{m\ge1}\bigr)
\tag{14}
\]

for nonnegative measurable \(\Phi\). This is the radial density of an independently shifted complex Gaussian. It follows first in finite dimension by completing the square, and then by the same dominated limits.

The weighted radius obeys

\[
\sum_m\alpha_m|Z_m+v_m|
\le W_0+NB_g(U).
\tag{15}
\]

Equations (8)–(15), ignoring only the upper endpoint \(10N\), prove

\[
\boxed{
\left|
\mathbb E\!\left[e^{L(U,Z)}
\mathbf1_{\mathcal B_{\epsilon,N}}\right]
\right|
\le
\exp\left[
N^2V_g(U)
-\frac{(N(\epsilon-B_g(U))-\mu)_+^2}{A}
\right].}
\tag{16}
\]

When \(A=0\), the annulus is empty and its contribution is zero. If the positive part in (16) vanishes, use the trivial probability bound one. The Gaussian tail bound used otherwise is the Chernoff consequence of (9).

Thus a gauge sector satisfying, uniformly,

\[
V_g(U)-\frac{(\epsilon-B_g(U))_+^2}{A}
\le-\eta<0
\tag{17}
\]

has a strictly negative conditional Gaussian-annulus rate, with the exact directional activities in (10). This is a statement about the conditional annulus. It is not a new upper estimate for the unrestricted Gaussian integral, whose exact value is already \(e^{\sum_m g_m|P_m|^2/m}\).

## An explicit complete low-moment sector

A simple phase-uniform criterion follows from (13):

\[
V_g(U)\le\frac{\epsilon^2}{16A_*}
\quad\Longrightarrow\quad
B_g(U)\le\frac{\epsilon}{4}.
\tag{18}
\]

Using \(A\le A_*\), \(\mu<3\), and (16) gives

\[
\limsup_NN^{-2}
\log\sup_{\substack{\text{all phases},\,U\\
V_g(U)\le\epsilon^2/(16A_*)}}
\left|
\mathbb E\!\left[e^{L(U,Z)}
\mathbf1_{\mathcal B_{\epsilon,N}}\right]
\right|
\le-\frac{\epsilon^2}{2A_*}.
\tag{19}
\]

To express a conservative condition solely in the original regular-source weights, put

\[
V_h(U)=
\sum_{m\ge1}\frac{|h_m|}{m}
\left|\frac{P_m}{N}\right|^2.
\tag{20}
\]

Since \(\kappa_m\le|g_m|\le2|h_m|\),
\(V_g\le2V_h\). Therefore

\[
\boxed{
V_h(U)\le\frac{\epsilon^2}{36A_*}
\quad\Longrightarrow\quad
\text{conditional annulus upper rate}
\le-\frac{\epsilon^2}{2A_*}.}
\tag{21}
\]

The constant \(36\) leaves a margin inside the sharper sufficient bound \(V_h\le\epsilon^2/(32A_*)\). In particular, at the retained value \(\epsilon=1/200\),

\[
\boxed{
V_h(U)\le\frac1{3\,840\,000}
\quad\Longrightarrow\quad
\text{upper rate}\le-\frac3{640\,000}.}
\tag{22}
\]

This estimate remains valid after the original unitary gauge integration. Indeed, the scalar modulus is bounded by the positive scalar reference at \(r_N\), whose integral is \((r_N;r_N)_N^{-1}\). The singlet factor has bounded logarithm. If

\[
\log(r_N;r_N)_N^{-1}=o(N^2),
\tag{23}
\]

then these factors add no quadratic rate. This includes the committed radius
\(r_N=e^{-1/\log(N+e)}\), as well as every regulator with
\(-\log r_N\ge\tau/N^2\) for fixed \(\tau>0\).

The result also bounds the gauge integral of the absolute value of the conditionally evaluated annulus. No complex deformation of the hard gauge mask is involved.

## A fixed-mode consequence without source deletion

At \(t\le1/4\), the full source has \(|h_m|\le8\,4^{-m}\). Thus

\[
\sum_{m>11}\frac{|h_m|}{m}
\le
\frac{8\,4^{-12}}{12(1-1/4)}
=\frac1{18\,874\,368}
<\frac1{7\,680\,000}.
\tag{24}
\]

Since \(|P_m|/N\le1\), every gauge matrix with

\[
V_h^{\le11}(U):=
\sum_{m=1}^{11}\frac{|h_m|}{m}
\left|\frac{P_m}{N}\right|^2
\le\frac1{7\,680\,000}
\tag{25}
\]

satisfies the complete condition in (22). Consequently the retained current may be required to have

\[
\boxed{
V_h^{\le11}(U)>\frac1{7\,680\,000},
\qquad
\max_{1\le m\le11}\frac{|P_m|}{N}
>\frac1{\sqrt{20\,480\,000}}.}
\tag{26}
\]

The second inequality follows from
\(\sum_{m\le11}|h_m|/m\le8/3\).
Equation (24) bounds only the diagnostic moment tail. Every source mode, every Gaussian field, and every interaction from \(m>11\) remains inside the integral in (8). This is not a low-mode approximation to the index.

## Compatibility with the common phase remainder

Use exactly the torus, field event, and phase union \(\mathcal C_N\) from [the common Gaussian/phase theorem](gaussian-phase-remainder.md):

\[
t=\frac14,\qquad
r_N=e^{-1/\log(N+e)},\qquad
\epsilon=\frac1{200},
\]
\[
\mathcal C_N=
\{|\arg u+\arg v|_{\mathbb T}\le1/25\}
\cup\{|\arg x|_{\mathbb T}\le1/200\}
\cup
\{|\arg x-\pi|_{\mathbb T}
\le9/[1600\log(N+e)]\}.
\tag{27}
\]

Let \(\mathcal R_N\) be its saved exact annulus current on
\(\mathcal C_N^c\). Define \(\mathcal R_N^{\rm mom}\) by retaining, within that same joint Gaussian and original unitary gauge integral, only

\[
V_h^{\le11}(U)>\frac1{7\,680\,000}.
\tag{28}
\]

The new difference
\(\mathcal L_N=\mathcal R_N-\mathcal R_N^{\rm mom}\)
is precisely the conditionally suppressed sector (25), restricted to \(\mathcal C_N^c\). Therefore

\[
\boxed{
\limsup_NN^{-2}\log\|\mathcal L_N\|_\infty
\le-\frac3{640\,000}.}
\tag{29}
\]

All phase dependence of \(h_m\), of \(W_0\), and of the gauge condition is kept. The partition is pointwise on the original cycle, so it creates no contact term or contour boundary.

If \(\mathcal E_N\) denotes the previous common error, the new exact decomposition is

\[
I_N=(\mathcal E_N+\mathcal L_N)
+\mathcal R_N^{\rm mom}.
\tag{30}
\]

The previous error has raw cap \(12/625\), which dominates (29). Hence the same raw cap, original local coefficient gap, and whole-Gaussian gap remain unchanged. At

\[
\alpha_\star=
\left(1,\frac{544}{3375},\frac{544}{3375},0\right),
\qquad
\widehat s_{\rm dress}(\alpha_\star)
=\frac{8\pi\sqrt2}{75},
\]

the coefficient error remains below gravity by more than \(39/5000\), and the complete four-charge Gaussian error has gap greater than \(621/320000\) for \(\kappa\ge256\). This uses the saved Cauchy and full-tail transfer on the same torus; no proof or numerical certificate is rerun.

Thus the same original equality test may be restricted to the signed annulus outside the three phase cuts and with the additional low-mode moment condition (28). No Macdonald row restriction or other gauge mask is inferred.

## Scope of the remaining Ward problem

The Gaussian angular integration is exact and retains the hard annulus. Its directional estimate removes a completed joint sector. Once all Gaussian radii are integrated after taking a modulus, however, \(\kappa_m\ge\operatorname{Re}g_m\); this operation cannot improve the exact unrestricted Gaussian value followed by the original gauge modulus.

Accordingly, the next step must use signed correlations in the remaining gauge integration, or a joint deformation with its contact contribution controlled. A formal Gaussian stationary equation only returns the original effective gauge action. No uniform gauge phase-gradient gap, no contour displacement through scalar poles, and no evaluation of the retained macroscopic moment sector is asserted here.
