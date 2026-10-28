# Complete signed amplitude on a nonreal root domain

Date: 2026-10-28. Eighth analytic batch. Status: evaluated nonzero original-index amplitudes on explicit quarter-root phase domains, a complete upper bound on a larger transverse half-torus, and an exact even-source clock reference. The full transverse quarter-root problem remains open. The new derivations await separately commissioned review.

The unit entry and current seven-batch report were reread. No shared-report edit, commit, numerical scan, or independent review was performed. The physical source, original four independent charges, and complete \(SU(N)\) subtraction remain unchanged.

There are two actual amplitude results on the explicit radius \(e^{-1/\log(N+e)}\). A complete Gaussian estimate evaluates the nonzero stable amplitude where \((|g_1|+\operatorname{Re}g_1)/2<1\). An analytic moment argument reaches the larger quarter-root domain \(\operatorname{Re}g_1<1\), including a transverse half-torus beyond that Gaussian criterion. Both statements concern the original full signed index, with every physical mode and the entire Gaussian integral retained.

## Explicit-radius amplitude

Fix \(0<t\le1/4\), \(0<\epsilon\le1/2\), and write

\[
\delta_N=\frac1{\log(N+e)},\qquad
x=\omega e^{-\delta_N+i\eta},\qquad
\omega\in\{i,-i\},\qquad |\eta|\le\delta_N/4,
\]
\[
|u|=|v|=|p|=t,\qquad q=xuv/p.
\tag{1}
\]

All three transverse phases remain independent, subject only to the source inequality stated below. Retain

\[
h_m=1-\frac{(1-u^m)(1-v^m)}{(1-p^m)(1-q^m)},
\qquad g_m=(1-x^m)h_m,
\qquad f_m=x^m+g_m,
\]
\[
G=\sum_{m\ge1}\frac{g_m}{m},\qquad
D_N(x)=\prod_{j=2}^N(1-x^j),\qquad
\mathcal A=e^{-G}\prod_{m\ge1}(1-h_m)^{-1},
\]
\[
\kappa(z)=\frac{|z|+\operatorname{Re}z}{2}.
\tag{2}
\]

On the entire physical domain

\[
\boxed{\kappa(g_1(x,u,v,p))\le1-\epsilon,}
\tag{3}
\]

the original complete index satisfies

\[
\boxed{
D_N(x)I_N(x,u,v,p)
=\mathcal A(x,u,v,p)\,[1+o(1)],}
\tag{4}
\]

uniformly through all integer ranks and all allowed phases. The leading factor is bounded above and away from zero by constants depending only on \(t\). Thus the original index is eventually nonzero on (1)–(3), and its uniform raw quadratic pressure is zero.

The complete original Gaussian contribution with the radial restriction \(W_0\ge R\), where

\[
W_0=\sum_{m\ge1}\sqrt{|h_m|/m}\,|Z_m|,
\tag{5}
\]

has the finite-rank bound

\[
\boxed{
|I_N^\Psi|\le C_t
\exp\left[A_t(\delta)-\frac{\epsilon R^2}{16}\right],
\qquad |\Psi|\le\mathbf1_{\{W_0\ge R\}},}
\tag{6}
\]

provided \(0<\delta\le\min\{1/10,\epsilon\}\) and \(|\eta|\le\delta/4\). Here

\[
A_t(\delta)=16\sum_{m\ge1}
\frac{e^{-m\delta}+(128/7)t^m}{1-e^{-m\delta}}
=O_t\!\left(\delta^{-1}\log(1/\delta)\right),
\]
\[
C_t=2\exp\left[16\log\frac1{1-t}+\frac27\right].
\tag{7}
\]

In particular, the exact original annulus \(N/200<W_0<10N\) has upper logarithmic rate at most \(-\epsilon/640000\) on (3). The sharper evaluated rate \(-1/1280000\) on the concrete subdomain \(\kappa(g_1)\le4/5\) is established by [integrated-canonical-average.md](integrated-canonical-average.md).

The complete radial transport and the higher-mode margin used below are those of [integrated-canonical-exterior.md](integrated-canonical-exterior.md) and [integrated-canonical-average.md](integrated-canonical-average.md). The weighted-tail upgrade to the nonzero amplitude, and the compact domain (3), are recorded explicitly here rather than inferred from a source-only bound.

## The actual radial integral

Use the original asymmetric field

\[
V_{\rm a}(U;Z)=\sum_m\sqrt{h_m/m}
\left[(1-x^m)Z_mP_m+\overline{Z_m}P_{-m}\right],
\qquad P_m=\operatorname{Tr}U^m.
\tag{8}
\]

At fixed rank, a radial insertion \(\Psi\) gives exactly

\[
I_N^\Psi=(1-x)e^{-G}\int_{U(N)}
e^{\sum_mx^m|P_m|^2/m}
\mathbb E[\Psi e^{V_{\rm a}}],dU.
\tag{9}
\]

Conditional integration of every Gaussian angle preserves the complex product of its two linear coefficients. Consequently the full signed radial integral (9) is unchanged when the field is replaced by

\[
V_{\rm b}(U;Z)=\sum_m\sqrt{g_m/m}
\left[Z_mP_m+\overline{Z_m}P_{-m}\right].
\tag{10}
\]

The same original radii and the same insertion \(\Psi\) are retained. The cited transport proof includes the complete mode limit and fixed-rank integrability. It does not interchange an unbounded Gaussian average with a grand-rank Fredholm series.

For nonnegative precision weights \(\nu_m\) satisfying

\[
\sup_m\nu_m\le\frac18,\qquad
\sum_m\nu_m\le\frac14,
\tag{11}
\]

the complete Gaussian integral of the real part of (10) obeys

\[
\mathbb E\exp\left[\sum_m\nu_m|Z_m|^2+
\operatorname{Re}V_{\rm b}\right]
\le e^{2/7}
\exp\left[\sum_m
\frac{\kappa(g_m)}{m(1-\nu_m)}|P_m|^2\right].
\tag{12}
\]

Thus the effective real Haar activities are

\[
\beta_m=\operatorname{Re}x^m+
\frac{\kappa(g_m)}{1-\nu_m}.
\tag{13}
\]

The complete higher-mode calculation in the companion gives, on the quarter-root arcs with \(\delta\le1/10\),

\[
\beta_m\le1-\frac{1-r^m}{16}
\quad(m\ge2),\qquad r=e^{-\delta},
\tag{14}
\]

for every choice of (11) and every transverse phase. In that calculation the second mode has the direct cap \(12/35\); the other nonresonant modes have cap \(15/28\). For \(4\mid m\), the source retains its actual small factor \(1-x^m\), and the stronger bound is
\(\beta_m\le1-(107/112)(1-r^m)\). No mode has been set to zero.

If, more specifically, \(\nu_1\le\epsilon/4\), condition (3) and \(\delta\le\epsilon\) give

\[
\beta_1\le\frac\epsilon4+
\frac{1-\epsilon}{1-\epsilon/4}
\le1-\frac\epsilon2
\le1-\frac{1-r}{16}.
\tag{15}
\]

For \(a_m=\max\{\beta_m,0\}\), the complete power-sum norm inequality implies

\[
\int_{U(N)}e^{\sum_ma_m|P_m|^2/m},dU
\le\prod_m(1-a_m)^{-1}
\le e^{A_t(\delta)}.
\tag{16}
\]

The final bound uses \(a_m\le r^m+(128/7)t^m\) and the margin (14)–(15). It is uniform in rank and includes the full positive comparison series.

For (6), use the deterministic envelope
\(b_m=\sqrt{8t^m/m}\), so \(W_0\le\sum_mb_m|Z_m|\),
\(\sum_mb_m\le2\sqrt2\), and \(\sup_mb_m\le\sqrt2\).
Set \(\lambda=\epsilon/16\), \(\nu_m=\lambda(2\sqrt2)b_m\). Then

\[
\lambda W_0^2\le\sum_m\nu_m|Z_m|^2,
\quad \sup_m\nu_m\le\epsilon/4\le1/8,
\quad \sum_m\nu_m\le\epsilon/2\le1/4.
\tag{17}
\]

Equations (9)–(17), together with
\(|(1-x)e^{-G}|\le2\exp[16\log(1/(1-t))]\), prove (6). This is an estimate of the original restricted canonical integral, not only of an auxiliary determinant.

## Weighted tail and nonzero amplitude

The previously evaluated central contribution uses the original radial norm

\[
W_s=\sum_{m\ge1}(2^{m/2}+1)\sqrt{|h_m|}\,|Z_m|,
\qquad L_N=\frac{N\delta_N^2}{64}.
\tag{18}
\]

The full physical envelope \(|h_m|\le8t^m\) gives

\[
W_s\le\sum_ma_m^{\rm w}|Z_m|,
\qquad
a_m^{\rm w}=\sqrt8\left[2^{-m/2}+2^{-m}\right],
\]
\[
\sum_ma_m^{\rm w}=4+4\sqrt2<10,
\qquad \sup_ma_m^{\rm w}=2+\sqrt2<7/2.
\tag{19}
\]

Take \(\lambda_s=\epsilon/200\) and
\(\nu_m=(\epsilon/20)a_m^{\rm w}\). Then

\[
\lambda_s W_s^2\le\sum_m\nu_m|Z_m|^2,
\quad \sup_m\nu_m<7\epsilon/40<\epsilon/4,
\quad \sum_m\nu_m<\epsilon/2.
\tag{20}
\]

The same complete Gaussian and Haar argument therefore applies to the exact original complement of the central event:

\[
\boxed{
\left|I_N^{W_s>L_N}\right|
\le C_t\exp\left[A_t(\delta_N)
-\frac{\epsilon N^2\delta_N^4}{819200}\right].}
\tag{21}
\]

Every field larger than the central cutoff is included in (21), including the entire macroscopic annulus and all rarer fields. The event in (21) is exactly the one complementary to [gaussian-fermion-bound.md](gaussian-fermion-bound.md), rather than a cutoff in a different Gaussian representation.

On the explicit radius (1), that prior central theorem states

\[
D_N(x)I_N^{W_s\le L_N}
=\mathcal A+O(e^{-c_tN\delta_N}).
\tag{22}
\]

Also \(\log^+|D_N(x)|\le1/\delta_N\). The right side of (21), even after this scalar normalization, tends to zero faster than the error in (22). Addition of the two exact contributions proves (4). Since \(\mathcal A\) has a uniform positive lower modulus and \(|\log|D_N(x)||=O(1/\delta_N)\), eventual nonvanishing and zero raw pressure follow.

This argument evaluates the missing large-field completion on (3). It does not assume that a fixed-field quarter-root determinant is bounded by its rooted cycle determinant.

## The larger real-part domain on the same radius

The Gaussian condition (3) is not necessary for the complete amplitude. Let \(\mathcal K_\epsilon\) be the compact transverse phase domain at the boundary root \(\omega\) defined by

\[
\boxed{
\operatorname{Re}g_1(\omega,u,v,p)\le1-\epsilon,
\qquad |u|=|v|=|p|=t,\qquad q=\omega uv/p,}
\tag{23}
\]

where \(0<\epsilon\le1/2\). On the same explicit radius and arcs (1),

\[
\boxed{
D_N(x)I_N(x,u,v,p)
=\mathcal A(x,u,v,p)\,[1+o(1)]
\qquad ((u,v,p)\in\mathcal K_\epsilon).}
\tag{24}
\]

The relative error is uniform over every allowed phase and all integer ranks. The proof below gives an error \(O_{t,\epsilon}(e^{-\widetilde c_\epsilon\sqrt N/\log(N+e)})\) for some explicitly positive, conservative constant. It treats the complete signed Haar integral directly and makes no restriction on any Gaussian field.

For \(|x|\le1\), the first physical letter has

\[
\left|\frac{\partial f_1}{\partial x}\right|
\le\left(\frac{1+t}{1-t}\right)^3\le\frac{125}{27}.
\tag{25}
\]

Indeed write \(a=uv/p\), \(B=(1-u)(1-v)/(1-p)\); then
\(f_1=1-B(1-x)/(1-ax)\) and
\(\partial_xf_1=B(1-a)/(1-ax)^2\).
For \(\delta\le\epsilon/16\), \(|\eta|\le\delta/4\), equation (23) therefore gives
\(\operatorname{Re}f_1\le1-\epsilon/2\).
For every nonresonant mode \(m\ge2\), the direct bounds behind (14) give \(\operatorname{Re}f_m\le15/28\).

The resonant modes carry stronger directional information than a real-part bound alone. If \(4\mid m\), then \(|h_m|\le8t^m\le1/32\). The exact inequality
\(r^m|e^{im\eta}-1|\le(1-r^m)/4\) gives

\[
\boxed{
\operatorname{Re}(1-f_m)\ge\frac{123}{128}(1-r^m),
\qquad
|\operatorname{Im}(1-f_m)|\le\frac{37}{128}(1-r^m).}
\tag{26}
\]

For example, write \(1-f_m=(1-x^m)(1-h_m)\), use
\(\operatorname{Re}(1-x^m)\ge1-r^m\),
\(|\operatorname{Im}(1-x^m)|\le(1-r^m)/4\), and
\(|1-x^m|\le5(1-r^m)/4\). This proves (26) with every resonant mode retained.

## Analytic multiplier rectangle

Multiply the complete retained letter by one auxiliary complex variable \(z\); this variable is used only in the proof and is set to one at the end. Put

\[
b=\epsilon/100,\qquad h=\delta/100,
\qquad
\mathcal R_\delta=
\{z:-1/20\le\operatorname{Re}z\le1+h,
\ |\operatorname{Im}z|\le b\}.
\tag{27}
\]

For \(\delta\le\min\{1/10,\epsilon/16\}\), every physical mode satisfies throughout this rectangle

\[
\operatorname{Re}(zf_m)
\le1-\frac\epsilon4(1-r^m),
\qquad |f_m|\le r^m+16t^m.
\tag{28}
\]

Here are explicit margins. At nonnegative \(\operatorname{Re}z\), the first mode uses \(\operatorname{Re}f_1\le1-\epsilon/2\), \(|f_1|\le5\), and \(5b=\epsilon/20\), leaving margin at least \(\epsilon/4\). The other nonresonant modes use \(\operatorname{Re}f_m\le15/28\), \(|f_m|\le2\), leaving margin at least \(1/4\). For a resonant mode, (26), \(1-r^m\ge2\delta\), and \(b\le1/200\) leave margin at least \((1-r^m)/2\). A negative real part of \(z\) costs at most \(5(1/20+b)<1/2\). These bounds prove (28), including modes with a negative real part of \(f_m\).

Let

\[
\mathcal B_{t,\epsilon}(\delta)
=\frac2\delta+
\frac8\epsilon\sum_{m\ge1}
\frac{r^m+16t^m}{1-r^m}
=O_{t,\epsilon}\!\left(\delta^{-1}\log(1/\delta)\right).
\tag{29}
\]

For a temporary mode section \(M\), define

\[
F_{N,M}(z)=\int_{U(N)}
\exp\left(z\sum_{m=1}^M\frac{f_m}{m}|P_m|^2\right)dU,
\qquad
Z_M(z)=\prod_{m=1}^M(1-zf_m)^{-1}.
\tag{30}
\]

They are analytic on a neighborhood of the rectangle. The positive power-sum inequality and (28) imply
\(|F_{N,M}(z)|,|Z_M(z)|\le e^{\mathcal B_{t,\epsilon}(\delta)}\), uniformly in rank, phase, and \(M\). To see the complete bound, take the positive parts of the suprema of \(\operatorname{Re}(zf_m)\) on the rectangle; they are bounded by \(2(r^m+16t^m)\), and their gaps from one are at least \((\epsilon/4)(1-r^m)\). Summing \(-\log(1-a_m)\le a_m/(1-a_m)\) gives (29).

Schur orthogonality now provides a quantitative cancellation. Set \(K=\lfloor N/M\rfloor\). The coefficients of \(F_{N,M}\) and \(Z_M\) agree exactly through Taylor order \(K\): each such term is a power-sum squared norm of weighted degree at most \(MK\le N\), where the finite-rank and stable Hall norms agree. Hence

\[
F_{N,M}(z)-Z_M(z)=O(z^{K+1})
\qquad(z\to0).
\tag{30a}
\]

This is equality of complete coefficients of the retained vector of modes. It does not replace the physical letter by a positive source.

## Quantitative propagation and complete mode tail

The high-order zero in (30a) can be propagated to \(z=1\) with an elementary rectangle barrier. The disk \(|z|\le b/2\) lies inside \(\mathcal R_\delta\). Schwarz's lemma makes the difference at most
\(2e^{\mathcal B}2^{-(K+1)}\) on the left edge of the smaller rectangle
\([b/8,1+h]\times i[-b/8,b/8]\); its other edges have bound \(2e^{\mathcal B}\).

Set \(k=4\pi/b\). The harmonic measure of that left edge, at \(z=1\), is at least

\[
\frac{\sinh(kh)}{\sinh(k(1+h-b/8))}
\ge\frac{k\delta}{100\sinh(2k)}.
\tag{30b}
\]

Indeed the harmonic barrier is
\(\sinh(k(1+h-s))\cos(ky)/\sinh(k(1+h-b/8))\): it is zero on the other three edges and at most one on the left. The subharmonic two-constants principle therefore gives

\[
\boxed{
|F_{N,M}(1)-Z_M(1)|
\le2\exp\{\mathcal B-c_\epsilon(K+1)\delta\},
\qquad
c_\epsilon=\frac{k\log2}{100\sinh(2k)}>0.}
\tag{30c}
\]

No uniformity in \(\epsilon\downarrow0\) is asserted. The constant is deliberately conservative, but it is independent of rank and every physical phase.

Take \(M=\lfloor\sqrt N\rfloor\), retaining the exact physical source outside this section by an explicit error. Its omitted exponent is pointwise bounded by

\[
N^2\sum_{m>M}\frac{|f_m|}{m}
\le T_{N,M}:=\frac{5N^2}{\delta}e^{-\delta(M+1)}.
\tag{30d}
\]

The bound follows from \(t<r\), \(\delta\le1/10\), and the full geometric envelope in (28). Since the retained Haar exponential has absolute integral at most \(e^{\mathcal B}\), restoring the complete physical tail changes it by at most
\(e^{\mathcal B}(e^{T_{N,M}}-1)\). For all sufficiently large ranks, \(\sup_{m>M}|f_m|<1/2\), and the logarithm of the infinite Gaussian product tail has modulus at most \(2\sum_{m>M}|f_m|\le2T_{N,M}/N^2\le T_{N,M}\). It therefore has the same error bound. In particular, with

\[
F_N=\int_{U(N)}e^{\sum_mf_m|P_m|^2/m},dU,
\qquad Z_\infty=\prod_m(1-f_m)^{-1},
\]

and \(T_{N,M}\le1\), equations (30c)–(30d) imply

\[
\boxed{
\left|\frac{F_N}{Z_\infty}-1\right|
\le e^{\delta^{-1}+16/3}
\left[4e^{\mathcal B}T_{N,M}
+2e^{\mathcal B-c_\epsilon(K+1)\delta}\right].}
\tag{30e}
\]

The lower bound \(|Z_\infty|\ge\exp[-\sum_m|f_m|]\ge e^{-\delta^{-1}-16/3}\) justifies this relative estimate. Every scalar and transverse mode has now been restored.

At \(\delta_N=1/\log(N+e)\), one has
\(\mathcal B=O_{t,\epsilon}(\log N\log\log N)\), whereas both \(M\delta_N\) and \((K+1)\delta_N\) have order \(\sqrt N/\log N\). Thus (30e) tends to zero uniformly with the rate stated after (24); one may take \(\widetilde c_\epsilon=\min\{1,c_\epsilon\}/4\).

Finally the exact original singlet and product identities give

\[
e^{-\sum_mf_m/m}Z_\infty
=\frac{1-x}{(x;x)_\infty}\mathcal A,
\qquad
D_NI_N
=\frac{\mathcal A}{(x^{N+1};x)_\infty}
\frac{F_N}{Z_\infty}.
\tag{30f}
\]

The last scalar tail is \(1+O(e^{-N\delta_N}/\delta_N)\). Equations (30e)–(30f) prove (24) on the explicit radius (1), with the full \(SU(N)\) normalization. The proof uses the complete signed integral and its exact finite-degree cancellations; no positive saddle or auxiliary source component supplies the leading amplitude.

## A complete half-torus beyond the Gaussian criterion

The companion [nonreal-coherent-kernel.md](../tmp/nonreal-coherent-kernel.md) proves a broader evaluated physical phase bound near \(i\):

\[
\boxed{\operatorname{Re}(e^{i\pi/4}uv)\ge0.}
\tag{31}
\]

This is a branch-free subset of measure one half in the original transverse phase torus. The individual phases of \(u,v,p\) are unrestricted apart from (31). Its first boundary real energy has the uniform strict bound
\(\operatorname{Re}(f_1-1)\le-3/125\); all other boundary modes are nonpositive. The note completes every regulated mode and the Haar and singlet factors, proving zero full-index upper pressure on every shrinking quarter-root arc for every slow radius with \(\log(1/\delta_N)=o(N)\). In particular it applies to the explicit radius (1).

It also proves an actual fixed-width cap: on \(|\eta|\le a\le1/1000\), the upper pressure is at most \(a/30\le1/30000\). This is a complete signed-index estimate, not a Gaussian-source reference. The conjugate statement near \(-i\) uses \(e^{-i\pi/4}\) in (31).

The half-torus is contained in (23) with \(\epsilon=3/125\), so (24) further gives its uniform nonzero stable amplitude on the explicit radius (1). This amplitude extension includes points outside the domain (3). An explicit point at \(t=1/4\) is

\[
x=i,\qquad u=v=t e^{2\pi i/3},\qquad
p=q=t e^{-\pi i/12}.
\tag{32}
\]

It lies strictly inside (31), outside the conjugate-flavor tube, and outside every Schur band obtained by comparing an electric and derivative phase. The companion gives exact radical certificates for

\[
\operatorname{Re}g_1>1/5,\qquad
\operatorname{Im}g_1>2,\qquad
\kappa(g_1)>11/10>1.
\tag{33}
\]

Thus the original complete odd source is present beyond the Gaussian criterion. The larger real-part domain is controlled by the analytic moment argument, even though the absolute Gaussian tilt used for (4) does not apply there.

## Exact clock reference and the unresolved source

The companion [nonreal-clock-canonical.md](../tmp/nonreal-clock-canonical.md) retains the single canonical coefficient under the even/odd Hardy decomposition. With \(w=z^2\),

\[
D_x=\operatorname{diag}(D_{x^2},xD_{x^2}),\qquad
T(e^V)\ \longleftrightarrow\
T\!\begin{pmatrix}E&wO\\O&E\end{pmatrix},
\]
\[
E=\frac{e^{V(z)}+e^{V(-z)}}2,
\qquad O=\frac{e^{V(z)}-e^{V(-z)}}{2z}.
\tag{34}
\]

At \(x=ie^{-\delta}\), the common thermal parameter is \(x^2=-e^{-2\delta}\), which permits two positive scalar references. If the odd pair-source insertions alone are set to zero while the full singlet factor stays unmarked, the exact rank convolution and its shared Gaussian fields can be evaluated:

\[
\boxed{
D_N(x)I_N^{(0)}
=e^{-G}\prod_{m\ge1}(1-h_{2m})^{-1}[1+o(1)],
\qquad N\delta_N^2\to\infty.}
\tag{35}
\]

This holds uniformly over every transverse phase and all integer ranks. It is a source component rather than the full physical amplitude. The actual odd completion changes both the diagonal \(\cosh\) symbol and the coupled Schur-return determinant, including its rank-one Hardy correction. It cannot be restored by discarding only the off-diagonal block or by multiplying separate species bounds.

Equations (4) and (24) evaluate the full original index on their stated nonreal phase domains. Equation (35) supplies a reference for the still unresolved transverse complement. None controls all transverse phases near the quarter root, all scalar phases, or the full original coefficient window. In particular, the regions with positive first-mode real gauge energy remain a signed problem; a real saddle action or a cycle-source determinant alone does not evaluate their contribution.
