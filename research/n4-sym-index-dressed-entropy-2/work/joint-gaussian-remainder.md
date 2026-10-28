# Common joint-field and Schur-phase remainder

Date: 2026-10-28. Eighth analytic batch. Status: evaluated exact intersection of completed Gaussian-phase and gauge-moment exclusions, awaiting independent review. The retained signed contribution remains unevaluated.

The original signed remainder can now be restricted simultaneously to the macroscopic Gaussian annulus, the complement of the controlled flavor, Schur, and scalar-root phase regions, and a macroscopic gauge moment among modes one through eleven. The scalar-root exclusion includes a fixed-margin real-part domain and fixed-width half-torus arcs supplied by complete-index theorems. Every overlap is controlled on the same original torus. The discarded raw pressure cap remains \(12/625\), with the same coefficient and complete four-charge Gaussian gaps as the preceding common remainder.

## Original torus and contribution

Use

\[
\delta_N=\frac1{\log(N+e)},\qquad
x=e^{-\delta_N+i\theta_x},\qquad
|u|=|v|=|p|=\frac14,\qquad q=xuv/p.
\tag{1}
\]

All four phases are independent. Retain the exact asymmetric Gaussian realization from [gaussian-phase-remainder.md](gaussian-phase-remainder.md), with

\[
g_m=(1-x^m)h_m,\qquad
W_0=\sum_{m\ge1}\sqrt{|h_m|/m}\,|Z_m|,
\qquad
\mathcal B_N=\{N/200<W_0<10N\}.
\tag{2}
\]

For a unitary gauge matrix, put

\[
V_{11}(U;\theta)
=\sum_{m=1}^{11}\frac{|h_m(\theta)|}{m}
\left|\frac{\operatorname{Tr}U^m}{N}\right|^2,
\qquad
\mathcal L_N(\theta)
=\{V_{11}\le1/7\,680\,000\}.
\tag{3}
\]

Let \(I_N^{\rm ann}\) be the original signed contribution of \(\mathcal B_N\), and let \(I_N^{\rm ann,lo}\) be its further restriction to \(\mathcal L_N\) in the original unitary gauge integral. Define
\[
I_N^{\rm ann,hi}=I_N^{\rm ann}-I_N^{\rm ann,lo}.
\tag{4}
\]

The complete source, all higher Gaussian modes, the original \(SU(N)\) factor, and the phase dependence of both masks remain inside these integrals. No gauge contour is changed in this assembly.

The [joint-field estimate](joint-field-ward.md) gives

\[
\boxed{
\limsup_N N^{-2}\log
\sup_{\theta}|I_N^{\rm ann,lo}|
\le-\frac3{640\,000}.
}
\tag{5}
\]

The retained gauge set has
\[
V_{11}>1/7\,680\,000
\quad\Longrightarrow\quad
\max_{1\le m\le11}|\operatorname{Tr}U^m|/N
>1/\sqrt{20\,480\,000}.
\tag{6}
\]

## Compatible phase estimate

Let \(\mathcal C_N\) be the union of the previously controlled flavor tube, unit-root arc, and antipodal arc:

\[
\begin{aligned}
\mathcal C_N={}&
\{|\arg u+\arg v|_{\mathbb T}\le1/25\}\\
&\cup\{|\arg x|_{\mathbb T}\le1/200\}\\
&\cup\{|\arg x-\pi|_{\mathbb T}\le9\delta_N/1600\}.
\end{aligned}
\tag{7}
\]

The new Schur phase union is

\[
\mathcal S_N=
\left\{
\min\left(
|\arg(u/p)|_{\mathbb T},
|\arg(v/p)|_{\mathbb T},
|\arg(q/u)|_{\mathbb T},
|\arg(q/v)|_{\mathbb T}
\right)\le\frac1{20}
\right\}.
\tag{8}
\]

The [integrated canonical theorem](integrated-canonical-average.md), equations (6) and (34)–(36), proves for the actual original annulus

\[
\boxed{
\limsup_N N^{-2}\log
\sup_{\mathcal S_N}|I_N^{\rm ann}|
\le
\frac7{400}-\frac1{1\,280\,000}
<\frac{12}{625}.
}
\tag{9}
\]

The finite-radius mismatch in the \(q/u\) and \(q/v\) bands is explicitly included in that proof through \(7(\epsilon+\delta_N)^2\). No invariance under a change of angular fugacity radii is assumed.

There is also the quarter-root source region

\[
\mathcal Q_N=
\left\{
\begin{array}{l}
x=\omega e^{-\delta_N+i\eta},
\quad \omega\in\{i,-i\},
\quad |\eta|\le\delta_N/4,\\
\kappa(g_1):=(|g_1|+\operatorname{Re}g_1)/2\le4/5
\end{array}
\right\}.
\tag{10}
\]

Equation (9a) and the completed estimate in the same note give

\[
\boxed{
\limsup_N N^{-2}\log
\sup_{\mathcal Q_N}|I_N^{\rm ann}|
\le-\frac1{1\,280\,000}.
}
\tag{11}
\]

The [radial-mask identity](integrated-canonical-exterior.md) is essential to (9) and (11): the signed asymmetric and balanced Gaussian averages agree for every bounded measurable function of the original Gaussian radii. It keeps exactly the \(W_0\) event in (2), including its physical-phase dependence, before any modulus is taken. These are bounds for the actual original annulus, not for a different field cutoff.

## Additional complete-index phase region

The final [nonreal-root amplitude theorem](nonreal-root-amplitude.md), equations (23)–(24), supplies a larger full-index domain than the Gaussian condition in (10). Fix once and for all

\[
\epsilon_0=\frac1{100}.
\]

For \(\omega\in\{i,-i\}\), define the boundary source using the same three transverse fugacities,

\[
g_{1,\omega}^{\rm b}(u,v,p)
=(1-\omega)
\left[
1-\frac{(1-u)(1-v)}
{(1-p)(1-\omega uv/p)}
\right].
\]

Let

\[
\mathcal T_N=
\bigcup_{\omega\in\{i,-i\}}
\left\{
\begin{array}{l}
x=\omega e^{-\delta_N+i\eta},\quad
|\eta|\le\delta_N/4,\\
\operatorname{Re}g_{1,\omega}^{\rm b}\le99/100
\end{array}
\right\}.
\tag{11a}
\]

The source inequality is evaluated at the boundary root \(\omega\), with dependent fugacity \(\omega uv/p\), exactly as in that theorem. The actual integral still uses \(q=xuv/p\). The theorem gives the complete nonzero stable amplitude uniformly on this fixed-margin domain, and therefore

\[
\limsup_NN^{-2}\log
\left(1+\sup_{\mathcal T_N}|I_N|\right)=0.
\tag{11b}
\]

Its auxiliary requirement \(\delta_N\le\epsilon_0/16\) holds eventually. No union of margins tending to zero is taken.

The same parent note and [its half-torus proof](../tmp/nonreal-coherent-kernel.md), equation (7), give a separate fixed-width domain:

\[
\mathcal H_N=
\bigcup_{\sigma\in\{1,-1\}}
\left\{
\begin{array}{l}
x=\sigma i\,e^{-\delta_N+i\eta},\quad
|\eta|\le1/1000,\\
\operatorname{Re}(e^{\sigma i\pi/4}uv)\ge0
\end{array}
\right\}.
\tag{11c}
\]

Every phase of \(p\) remains free. On the same slow torus,

\[
\limsup_NN^{-2}\log
\left(1+\sup_{\mathcal H_N}|I_N|\right)
\le\frac1{30000}.
\tag{11d}
\]

The helper's finite-radius condition \(\delta_N+|\eta|\le1/500\) holds uniformly on (11c) for all sufficiently large ranks, and \(\log(1/\delta_N)=o(N)\) controls its scalar prefactor.

Equations (11b) and (11d) concern the complete original index, including every Gaussian field. They are used as full-index phase cuts below. No absolute Gaussian estimate, restricted-field amplitude, row selection, or singlet selection is transported from them.

## Exact common remainder

Put
\[
\mathcal F_N=\mathcal C_N\cup\mathcal T_N\cup\mathcal H_N,
\qquad
\mathcal D_N=\mathcal F_N\cup\mathcal S_N\cup\mathcal Q_N.
\]

Let \(I_N^{\rm in}\) and \(I_N^{\rm far}\) be the original Gaussian contributions from \(W_0\le N/200\) and \(W_0\ge10N\). Their uniform upper rates are \(3/200\) and \(-15/2\), respectively. Define the full-index phase error
\[
\mathcal E_N^{\rm full}
=\mathbf1_{\mathcal F_N}I_N
+\mathbf1_{\mathcal F_N^c}
(I_N^{\rm in}+I_N^{\rm far}).
\]

The preceding complete-index cap on \(\mathcal C_N\), together with (11b)–(11d), gives
\[
I_N=\mathcal E_N^{\rm full}
+\mathbf1_{\mathcal F_N^c}I_N^{\rm ann},
\qquad
\limsup_NN^{-2}\log(1+\|\mathcal E_N^{\rm full}\|_\infty)
\le12/625.
\tag{12}
\]

Define

\[
\boxed{
\mathcal R_N^{(8)}
=\mathbf1_{\mathcal D_N^c}I_N^{\rm ann,hi},
}
\tag{13}
\]
\[
\mathcal E_N^{(8)}
=\mathcal E_N^{\rm full}
+\mathbf1_{\mathcal F_N^c\cap(\mathcal S_N\cup\mathcal Q_N)}
I_N^{\rm ann}
+\mathbf1_{\mathcal D_N^c}I_N^{\rm ann,lo}.
\tag{14}
\]

Their sum is exactly the original index, pointwise on (1). On \(\mathcal T_N\) and \(\mathcal H_N\), the entire index is removed in \(\mathcal E_N^{\rm full}\). The annulus bounds are used only outside the complete-index phase union, and the gauge-moment subtraction only outside all phase regions. Thus no separately unproved intersection of a signed phase bound with a Gaussian or gauge selection occurs.

Equations (5), (9), (11), and (12) give

\[
\boxed{
I_N=\mathcal E_N^{(8)}+\mathcal R_N^{(8)},\qquad
\limsup_NN^{-2}\log(1+\|\mathcal E_N^{(8)}\|_\infty)
\le\frac{12}{625}.
}
\tag{15}
\]

This construction does not intersect a Macdonald row cutoff with a Gaussian or gauge-moment cutoff.

## Original charge consequence and limitation

At
\[
\alpha_\star=(1,544/3375,544/3375,0),\qquad
S_\star=8\pi\sqrt2/75,
\]
the original four-charge Cauchy transfer and complete Gaussian square completion from [gaussian-phase-remainder.md](gaussian-phase-remainder.md) apply directly to (15). The coefficient error has upper rate

\[
E_\star=\frac{1088}{3375}\log4+\frac{12}{625},
\qquad
S_\star-E_\star>\frac{39}{5000}.
\tag{16}
\]

The entire Gaussian error has upper rate
\[
E_{\star,\kappa}
=E_\star+\frac{3\log^2 4}{4\kappa},
\qquad
S_\star-E_{\star,\kappa}>
\frac{621}{320\,000}
\quad(\kappa\ge256).
\tag{17}
\]

No charge tail is omitted, and the scalar cost \(\delta_N\alpha_1\) tends to zero. Both original local-rate threshold identities are unchanged, so testing equality at this interior charge is equivalent to testing the one remainder (13).

The physical phase in [joint-gaussian-contour.md](joint-gaussian-contour.md), equation (14), lies outside the additional Schur and quarter-root regions, including (11a) and (11c). Its original gauge-total-variation floor survives the low-moment deletion as well, since (5)'s proof bounds the conditional Gaussian low-moment piece before the final signed gauge integral. Thus the new restrictions do not make a final gauge-modulus estimate sufficient: at \(t=1/4\) that estimator still has lower rate at least \(128/2025>0.027\).

This last statement is an obstruction to an upper-estimation method. The signed gauge contribution of (13) remains unevaluated; no index lower bound, new equality region, or entropy counterexample is inferred.
