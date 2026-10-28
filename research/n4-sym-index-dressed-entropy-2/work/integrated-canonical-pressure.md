# Integrated canonical pressure

Date: 2026-10-28. Eighth analytic batch. Status: evaluated contributions of the original signed canonical Gaussian integral on new phase regions. Four Schur phase tubes are controlled across the entire scalar circle, and a broader quarter-root source region has an exponentially decreasing original macroscopic Gaussian contribution. The generic transverse complement remains unresolved. The new derivations await independent review.

The root guide, full unit entry, current report at `650409a`, and eighth coordination record were read. The Markdown style skill remains in use. No shared-report edit, commit, deletion, numerical scan, or independent review was performed.

## Evaluated statement

Keep the original physical torus and full source

\[
|x|=r=e^{-\delta},\qquad |u|=|v|=|p|=t\le\frac14,
\qquad q=xuv/p,
\]
\[
h_m=1-\frac{(1-u^m)(1-v^m)}{(1-p^m)(1-q^m)},
\qquad g_m=(1-x^m)h_m,
\qquad G=\sum_{m\ge1}\frac{g_m}{m}.
\tag{1}
\]

The original Gaussian remainder uses independent standard complex variables \(Z_m\) and the radial norm

\[
W_0=\sum_{m\ge1}\sqrt{|h_m|/m}\,|Z_m|.
\tag{2}
\]

Let \(I_N^\Psi\) denote the actual signed \(SU(N)\) Gaussian contribution with a bounded measurable radial insertion \(\Psi\), and assume \(|\Psi|\le\mathbf1_{\{W_0\ge R\}}\). The [completed integral bound](integrated-canonical-average.md) proves

\[
\boxed{
|I_N^\Psi|
\le C_t\exp\left[A_t(\delta)+7(\epsilon+\delta)^2N^2-\frac{R^2}{32}\right]}
\tag{3}
\]

uniformly on the union of the four phase tubes

\[
\mathcal S_N(\epsilon)=
\left\{
\min\left(
|\arg(u/p)|_{\mathbb T},|\arg(v/p)|_{\mathbb T},
|\arg(u/q)|_{\mathbb T},|\arg(v/q)|_{\mathbb T}
\right)\le\epsilon
\right\}.
\tag{4}
\]

Every scalar phase is allowed. On either of the first two tubes, \(7(\epsilon+\delta)^2\) in (3) improves to \(7\epsilon^2\). The \(q\)-based tubes pay explicitly for \(|q|=rt\); no symmetry of the original torus under \(p\leftrightarrow q\) is assumed.

One may take

\[
C_t=2\exp\left[16\log\frac1{1-t}+\frac27\right],
\qquad
A_t(\delta)=16\sum_{m\ge1}
\frac{r^m+(128/7)t^m}{1-r^m}
=O_t\!\left(\delta^{-1}\log(1/\delta)\right).
\tag{5}
\]

At the convenient legal direct-Cauchy radius

\[
\delta_N=\frac1{\log(N+e)},
\tag{6}
\]

the error in (5) is subquadratic. Consequently, on \(\mathcal S_N(1/20)\),

\[
\limsup_N\frac1{N^2}\log
\left(1+\sup_{\mathcal S_N(1/20)}|I_N|\right)
\le\frac7{400}<\frac{12}{625}<\frac{27}{1000},
\tag{7}
\]

and the exact original macroscopic annulus has the stronger bound

\[
\boxed{
\limsup_N\frac1{N^2}\log
\sup_{\mathcal S_N(1/20)}
\left|I_N^{\{N/200<W_0<10N\}}\right|
\le\frac7{400}-\frac1{1280000}.}
\tag{8}
\]

Thus these whole-circle phase tubes can be removed from the previously retained Gaussian/phase current without increasing its discarded pressure cap \(12/625\). The estimate concerns the original asymmetric Gaussian restriction itself.

There is a larger source domain near each primitive quarter root where the quadratic phase-distance term in (3) disappears. Put

\[
x=\omega e^{-\delta+i\eta},\qquad
\omega\in\{i,-i\},\qquad
0<\delta\le\frac1{10},\qquad |\eta|\le\frac\delta4,
\]
\[
\kappa(g_1):=\frac{|g_1|+\operatorname{Re}g_1}{2}\le\frac45.
\tag{9}
\]

All transverse phases satisfying the displayed source condition are allowed. On (9),

\[
\boxed{|I_N^\Psi|\le C_t\exp[A_t(\delta)-R^2/32].}
\tag{10}
\]

In particular, the full added-one pressure is zero, and the original annulus has raw upper rate

\[
\boxed{
\limsup_N\frac1{N^2}\log
\sup_{(9)}\left|I_N^{\{N/200<W_0<10N\}}\right|
\le-\frac1{1280000}.}
\tag{11}
\]

The Schur tube \(|\arg(u/p)|\le1/20\), and its \(u\leftrightarrow v\) counterpart, lie in (9) on these arcs. The source domain also includes points outside all four tubes: at the boundary point \(x=i\), \(u=v=i/4\), \(p=e^{i\pi/4}/4\), \(q=-p\), one has \(g_1=(122+104i)/257\) and \(\kappa(g_1)<9/16\). The strict inequality persists on its legal inward neighborhood, while every phase distance in (4) stays above \(1/20\). Equations (8) and (11) are evaluated signed contributions, rather than new unevaluated determinant representations.

## Exact radial canonical transport

The key bridge is the [radial transport theorem](integrated-canonical-exterior.md). On the original unitary contour, compare the asymmetric and balanced fields

\[
V_{\rm a}(z)=\sum_m\sqrt{h_m/m}
\left[(1-x^m)Z_mz^m+\overline{Z_m}z^{-m}\right],
\]
\[
V_{\rm b}(z)=\sum_m\sqrt{g_m/m}
\left[Z_mz^m+\overline{Z_m}z^{-m}\right].
\tag{12}
\]

Writing \(Z_m=R_me^{i\phi_m}\), the conditional angular average of a single mode is

\[
\frac1{2\pi}\int_0^{2\pi}
e^{aR_me^{i\phi}+bR_me^{-i\phi}}d\phi
=\sum_{k\ge0}\frac{(abR_m^2)^k}{(k!)^2}.
\tag{13}
\]

At fixed gauge matrix, both fields have exactly the product
\(ab=g_m|\operatorname{Tr}U^m|^2/m\). Therefore every bounded radial insertion is preserved signedly. Directly in canonical notation,

\[
\boxed{
\mathbb E\left[\Psi\,[s^N]\det(I+sD_xT(e^{V_{\rm a}}))\right]
=
\mathbb E\left[\Psi\,[s^N]\det(I+sD_xT(e^{V_{\rm b}}))\right].}
\tag{14}
\]

The fixed-rank coefficient is extracted before the Gaussian average. Both complete field exponentials admit the common fixed-rank bound \(e^{3NW_0}\), which is Gaussian integrable. Hence finite-mode approximation proves (14) while keeping the original full insertion \(\Psi\) unchanged, including its dependence on all radii. The original \(SU(N)\) prefactor \((1-x)e^{-G}x^{-N(N-1)/2}\) is then restored exactly.

This is stronger than the previously used equality of unrestricted Gaussian averages. It does not identify the two fields samplewise and does not equate their absolute integrals. It applies precisely because the retained event is radial. A nonradial event has not been transported by this argument.

## Evaluation after transport

The physical all-mode envelope \(|h_m|\le8t^m\) permits a complete quadratic tilt

\[
\frac{W_0^2}{32}\le\sum_m\varepsilon_m|Z_m|^2,
\qquad
\sup_m\varepsilon_m\le\frac18,
\quad \sum_m\varepsilon_m\le\frac14.
\tag{15}
\]

After the exact transport (14), Gaussian integration of the real part of the balanced field is explicit. It gives the real gauge activities

\[
\beta_m=\operatorname{Re}x^m+
\frac{\kappa(g_m)}{1-\varepsilon_m},
\tag{16}
\]

and a Gaussian normalization at most \(e^{2/7}\). This operation retains the complex source before the directional real-part estimate; it does not replace \(g_m\) by an unsigned source series.

For the whole-circle Schur comparison, write \(s=t^m\), \(U_m=|1-x^m|\). The exact complete source subtraction gives

\[
|g_m|\le\frac{s}{1-s}U_m^2+
\frac{2s(1+s)}{(1-s)^3}U_mD_m,
\tag{17}
\]

where one may use

\[
D_m=\min\left\{
|1-(u/p)^m|,\ |1-(xv/p)^m|
\right\},
\tag{18}
\]

and also its \(u\leftrightarrow v\) counterpart. In (4), the appropriate choice obeys \(D_m\le m\epsilon\) or \(D_m\le m(\epsilon+\delta)\).

The identity \(\operatorname{Re}x^m=(1+r^{2m}-U_m^2)/2\) leaves a strictly negative quadratic coefficient in \(U_m\). Completing that square yields

\[
\beta_m\le\frac{1+r^m}{2}+E_m,
\qquad
\sum_m\frac{E_m}{m}\le7(\epsilon+\delta)^2.
\tag{19}
\]

This is a complete all-mode estimate. The companion bounds the first contribution by \(10240/1701\) and the complete remaining sum by \(31/640\), both multiplying the squared phase-distance allowance; their sum is below seven. Using \(|\operatorname{Tr}U^m|\le N\) pays the explicit quadratic term in (3).

The remaining positive gauge activities have a finite stable Haar product. For \(0\le a_m<1\),

\[
\int_{U(N)}\exp\sum_m\frac{a_m}{m}
|\operatorname{Tr}U^m|^2\,dU
\le\prod_m(1-a_m)^{-1},
\tag{20}
\]

by the finite-rank power-sum norm bound and positive completion. The companion evaluates the product logarithm by (5), rather than leaving the gauge integral open.

On the quarter-root domain (9), the stronger estimate

\[
\beta_m\le1-\frac{1-r^m}{16}\qquad(m\ge1)
\tag{21}
\]

removes the term in (19). The first mode uses \(\kappa(g_1)\le4/5\); the second has negative scalar real part; every higher nonresonant mode is uniformly small; and every resonant mode retains its exact factor \(1-x^m\). In particular, resonant Gaussian fields are not set to zero. Equations (15)–(21), together with \(|\Psi|\le e^{-R^2/32}e^{W_0^2/32}\), prove (3) and (10) after full Gaussian and gauge integration.

## Quarter-root amplitude and remaining source

The estimate extends to the weighted central norm used in the seventh-batch canonical theorem,

\[
W_s=\sum_m(2^{m/2}+1)\sqrt{|h_m|}\,|Z_m|.
\tag{22}
\]

Its deterministic coefficient envelope has sum less than ten and maximum less than \(7/2\). Thus the tilt \(W_s^2/400\) still satisfies the two precision conditions in (15). Exact radial transport remains applicable. The complementary central event has bound

\[
|I_N^{\{W_s>L_N\}}|
\le C_t\exp[A_t(\delta_N)-L_N^2/400],
\qquad L_N=\frac{N}{64\log^2(N+e)}.
\tag{23}
\]

This tends to zero after scalar normalization. Combining (23) with the already evaluated central amplitude gives, on (9),

\[
\boxed{
D_N(x)I_N=e^{-G}\prod_{m\ge1}(1-h_m)^{-1}[1+o(1)],
\qquad D_N(x)=\prod_{j=2}^N(1-x^j).}
\tag{24}
\]

The same argument, coordinated with the nonreal-root amplitude route, extends to every fixed source domain

\[
\kappa(g_1)\le1-\varepsilon,\qquad
0<\varepsilon\le\frac12,\qquad
\delta\le\min\{1/10,\varepsilon\}.
\tag{24a}
\]

For the original \(W_0\) norm, use tilt \(\varepsilon W_0^2/16\); its individual Gaussian precision losses are at most \(\varepsilon/4\), with sum at most \(\varepsilon/2\). The first mode then obeys

\[
\beta_1\le\frac\delta4+
\frac{1-\varepsilon}{1-\varepsilon/4}
\le1-\frac\varepsilon2,
\tag{24b}
\]

while every higher-mode estimate in (21) is unchanged. Thus the original annulus has upper rate at most \(-\varepsilon/640000\). For the central norm, the tilt \(\varepsilon W_s^2/200\) has the same precision bounds and again makes the complementary central contribution negligible. Consequently (24) holds uniformly on (24a). The leading factor is uniformly bounded above and away from zero. This is an actual complete primitive-root amplitude with all rare fields included, on its stated source region.

The result does not cover every transverse phase on a quarter-root arc. The source region where \(\kappa(g_1)\) approaches or exceeds one remains a distinct signed problem. It cannot be discarded merely because the corresponding balanced Gaussian modulus ceases to be integrable.

## Exact quarter-root modulus obstruction

The remaining signed requirement is visible at an actual physical point. Set

\[
x=i,\qquad u=v=it,\qquad p=q=te^{-i\pi/4}.
\tag{25}
\]

Direct substitution gives

\[
\operatorname{Re}(f_1-1)
=\frac{(1-t^2)[2\sqrt2t-(1-t)^2]}
{(1+t^2-\sqrt2t)^2}.
\tag{26}
\]

For the positive gauge trial density \((1+\cos\theta)/(2\pi)\), only the first Fourier moment is nonzero, with squared modulus \(1/4\). Jensen's inequality in the original Weyl integral therefore gives the complete original-integrand total-variation lower rate

\[
B(t)=\frac{(1-t^2)[2\sqrt2t-(1-t)^2]}
{4(1+t^2-\sqrt2t)^2}.
\tag{27}
\]

The independent eigenangle entropy, diagonal scalar term, and Haar normalization cost only \(O(N\log N)\). Every other Fourier mode has zero trial moment. The radial limit \(x=ir_N\to i\) and dependent \(q=xuv/p\) preserve the rate by continuity of the complete source.

In particular,

\[
B(1/4)=\frac{15(8\sqrt2-9)}{4(17-4\sqrt2)^2}
>\frac3{50}>\frac{27}{1000},
\]
\[
B(2/9)=\frac{77(36\sqrt2-49)}{4(85-18\sqrt2)^2}
>\frac1{100}>\frac{191}{62500}.
\tag{28}
\]

The rational certificates follow from \(\sqrt2>7/5\) and \(\sqrt2>707/500\), respectively. These are lower bounds on a modulus estimator, not lower bounds on the signed index. They rule out completing either small-pressure test by a uniform original-integrand modulus estimate even on the primitive quarter-root arc.

## Scope

The new radial transport and completed integration remove actual portions of the previously retained signed Gaussian current. They preserve the original radial cutoff, fixed canonical rank, complete physical source, \(SU(N)\) subtraction, and all four coefficient phases. No row cutoff is intersected with a Gaussian cutoff here.

The four whole-circle phase tubes have pressure below the old discarded cap, and the evaluated quarter-root source region has an exponentially decreasing original annulus and a nonzero stable full amplitude. The complement of these regions still contains generic complex scalar and transverse phases. No full four-phase pressure bound below the gravitational allowance, no new entropy equality region, and no counterexample to the original entropy statement is established.
