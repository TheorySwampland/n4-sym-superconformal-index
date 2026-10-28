# Signed cancellation before the intermediate trace

Date: 2026-10-28. Status: a completed projection-correction amplitude is evaluated; the signed conditional trace in the surviving physical annulus remains unresolved. New derivations await independent review.

The completed Schur projection correction has an explicit nonzero complex asymptotic, with the full stable physical bath and the balanced fifth-root regulator retained. Its leading amplitude is evaluated below, including the root-of-unity phase and the original \(SU(N)\) normalization. The same correction can be integrated exactly over a small disk of the actual physical auxiliary field; its pressure is \(\beta/10\), while the physical conditional contribution there has strictly smaller upper pressure.

This is an evaluated signed cancellation result. It is not an asymptotic for the small difference left after that cancellation, and it does not evaluate the retained intermediate gauge sector. The positive field domain where the result applies is explicitly disjoint from the surviving physical Laplace annulus.

## Exact conditional object

The unit entry and current report were reread in full. Keep

\[
 n=N^2,\qquad \beta=\frac{\pi}{\sqrt{15}},\qquad
 \zeta=e^{-2\pi i/5},\qquad \delta_N=\beta/n,
\]
\[
 p_*=e^{-\beta+i\pi/5},\qquad
 x_N=\zeta e^{-\delta_N},\qquad
 u_N=v_N=\zeta^2p_*e^{\delta_N/2},\qquad q_N=p_*.
 \tag{1}
\]

Let \(f_{m,N}\) be the complete original physical letter, and write
\(g_{m,N}=f_{m,N}-x_N^m\). Separate only the first regular mode:

\[
 d_{1,N}=x_N,\qquad d_{m,N}=f_{m,N}\quad(m\ge2).
\]

The full-bath conditional function is

\[
 L_N(a,b)=\int_{U(N)}
 \exp\left[
 a\operatorname{Tr}U+b\operatorname{Tr}U^{-1}
 +\sum_{m\ge1}\frac{d_{m,N}}m
                     |\operatorname{Tr}U^m|^2
 \right]dU.
 \tag{2}
\]

All higher physical modes remain in (2). The exact physical singlet factor is

\[
 \mathsf S_N=
 e^{-\sum_m f_{m,N}/m}
 =(1-x_N)\exp\left(-\sum_m\frac{g_{m,N}}m\right).
 \tag{3}
\]

It converges to a finite nonzero \(\mathsf S_*\). The original \(SU(N)\) index is recovered by the exact Gaussian average of
\(\mathsf S_N L_N(c_N\xi,c_N\bar\xi)\), where \(c_N^2=g_{1,N}\), using the same square root in both fields. Thus the normalization is fixed before any asymptotic operation.

The all-mode conditional estimate is imported from the old unit's [complete stable remainder](../../n4-sym-index-dressed-entropy/work/finite-beta-stable-remainder.md), with its recorded evidence status. It gives, for \(\kappa_0=69/100\) and fields in a fixed compact set,

\[
 |L_N(NA,NB)|
 \le\exp\left[
 n\frac{|A+\overline B|^2}{4\kappa_0}
 +O(N\log(N+1))
 \right].
 \tag{4}
\]

This is only an upper bound for the conditional amplitude.

## A genuine completed projection correction

The [projected-amplitude proof](signed-projected-amplitude.md) keeps the coherent Schur sum intact before its auxiliary Gaussian expectation. Let \(\tau_N\) be the coherent Schur kernel with \(\ell(\lambda)\le N\), and let \(\tau_\infty\) be the unrestricted coherent kernel. Gaussian averaging produces

\[
 \mathcal G_N(a,b)
 =\left[\prod_{m\ge1}(1-d_{m,N})^{-1}\right]
             \exp\left(\frac{ab}{1-x_N}\right),
\]
\[
 \mathcal R_N(a,b)
 =\mathbb E(\tau_\infty-\tau_N)
 =\mathcal G_N(a,b)-L_N(a,b).
 \tag{5}
\]

This is an actual convergent completed Gaussian expectation at the stated physical point. The nonresonant modes have \(\operatorname{Re}d_{m,N}<1\) by the stable-bath estimate. At a resonant mode \(m=5k\), all centered parameters in

\[
 1-f_{m,N}
 =(1-x_N^m)\frac{(1-u_N^m)^2}{(1-p_*^m)^2}
\]

are real and the displayed quantity is strictly positive. Hence
\(\operatorname{Re}d_{m,N}<1\) there as well. Every fixed positive regulator also has \(\sum_m|d_{m,N}|<\infty\), so the complete coherent Gaussian kernels are integrable.

The raw geometric trace in the power-sum basis need not converge absolutely: the actual second mode can have modulus larger than one. Formula (5) does not interchange that divergent absolute trace with Gaussian integration. The whole coherent kernel is summed first.

The exact product in (5) simplifies using all physical letters:

\[
 \prod_{m\ge1}(1-d_{m,N})^{-1}
 =
 \frac{(p_*^2;p_*)_\infty^2}
 {(u_N^2;u_N)_\infty^2(x_N;x_N)_\infty}
 =:\frac{\mathcal A_N}{(x_N;x_N)_\infty}.
 \tag{6}
\]

In particular,

\[
 \mathcal A_N\longrightarrow
 \mathcal A_*=
 \frac{(p_*^2;p_*)_\infty^2}
      {(u_*^2;u_*)_\infty^2}\ne0,
 \qquad u_*=\zeta^2p_*,
\]

with relative error \(O(N^{-2})\). The complete stable bath is present in this nonzero prefactor.

## Root product with its phase

The modular transformation of Dedekind's eta function evaluates the remaining root product. Use
\(\tau=-1/5+i\delta/(2\pi)\) and the modular matrix
\(\left(\begin{smallmatrix}1&0\\5&1\end{smallmatrix}\right)\). It sends

\[
 \tau\longmapsto \tau'=\frac15+\frac{2\pi i}{25\delta}.
\]

The eta multiplier follows from the Dedekind sum
\(s(-1,5)=-1/5\). With principal square roots, the formulas in
[DLMF 23.18.5–23.18.7](https://dlmf.nist.gov/23.18#E5)
give

\[
 \boxed{
 (\zeta e^{-\delta};\zeta e^{-\delta})_\infty^{-1}
 =
 e^{-\pi i/5}\sqrt{\frac{5\delta}{2\pi}}\,
 \exp\left(\frac{\pi^2}{150\delta}-\frac{\delta}{24}\right)
 \left[1+O\left(e^{-4\pi^2/(25\delta)}\right)\right].}
 \tag{7}
\]

The phase in (7) is retained; only taking the modulus would lose part of the signed amplitude. Since \(\beta^2=\pi^2/15\), its exponential rate at \(\delta_N=\beta/n\) is \(\beta/10\).

For bounded \(\Omega\),

\[
 \frac{n\Omega}{1-x_N}
 =
 \frac{n\Omega}{1-\zeta}
 +\frac{\beta\Omega}{4\sin^2(\pi/5)}
 +O_\Omega(N^{-2}),
 \tag{8}
\]

because
\(\zeta/(1-\zeta)^2=-1/[4\sin^2(\pi/5)]\). Equations (6)–(8) give the fully phased comparison amplitude

\[
 \mathcal G_N(NA,NB)
 =
 \frac{\mathcal C(AB)}{N}
 \exp\left\{
 n\left(\frac{\beta}{10}+\frac{AB}{1-\zeta}\right)
 \right\}
 [1+O_{A,B}(N^{-2})],
 \tag{9}
\]
\[
 \mathcal C(\Omega)=
 e^{-\pi i/5}\sqrt{\frac{5\beta}{2\pi}}\,
 \mathcal A_*
 \exp\left(\frac{\beta\Omega}{4\sin^2(\pi/5)}\right)\ne0.
 \tag{10}
\]

These are asymptotics of an explicitly defined Gaussian comparison and, below, of its completed projection correction. They are not yet asymptotics of \(L_N\).

## Evaluated signed correction amplitude

Define the real gap function on the two independent complex fields:

\[
 \mathfrak d(A,B)
 =
 \frac{\beta}{10}
 +\operatorname{Re}\frac{AB}{1-\zeta}
 -\frac{|A+\overline B|^2}{4\kappa_0},
 \qquad
 \mathcal D_{\mathrm{field}}=\{\mathfrak d>0\}.
 \tag{11}
\]

For every compact \(K\Subset\mathcal D_{\mathrm{field}}\), equations (4), (5), and (9) prove

\[
 \boxed{
 \frac{\mathcal R_N(NA,NB)}
      {\mathcal G_N(NA,NB)}
 =
 1+O_K\left(
 e^{-n\inf_K\mathfrak d+O_K(N\log(N+1))}
 \right).}
 \tag{12}
\]

This is an actual signed asymptotic after the complete projection correction has been assembled. It supplies its eventual nonvanishing and its full complex leading term (9). Multiplication by the exact physical factor \(\mathsf S_N\) replaces
\(\mathcal C\) in that term by \(\mathsf S_*\mathcal C\), without changing the pressure or the relative estimate.

For example, the whole real diagonal segment \(A=B=s\), \(0\le s\le1/4\), lies in this domain. There

\[
 \mathfrak d(s,s)
 =\frac{\beta}{10}
  -\left(\frac1{\kappa_0}-\frac12\right)s^2
 \ge\frac{\beta}{10}-\frac{131}{2208}>\frac1{50}.
 \tag{13}
\]

The correction consequently has raw pressure
\(\beta/10+s^2/2\), with the explicit phase and prefactor in (9). The full conditional trace has the smaller upper cap \(s^2/\kappa_0\). The two large terms must cancel when their difference \(L_N\) is formed.

On smaller compact subsets, Cauchy's estimate also differentiates (12). For instance,

\[
 \frac1n\partial_A\log\mathcal R_N(NA,NB)
 =
 \frac{B}{1-x_N}
 +O\left(e^{-cn+O(N\log(N+1))}\right)
 \tag{14}
\]

for some \(c>0\) depending on the compact set. This evaluates the response of the completed correction, not the response of its unevaluated small difference with \(\mathcal G_N\).

## Actual auxiliary inner disk

There is a direct consequence on the actual Gaussian field used in the physical index. Restrict its integral to \(|\xi|\le N/20\). Since \(c_N^2=g_{1,N}\), write

\[
 h_{1,N}=\frac{g_{1,N}}{1-x_N}.
\]

The completed Gaussian comparison integrates exactly:

\[
 \mathcal J_N^{\mathrm{G,in}}
 =
 \frac{\mathcal A_N}{(x_N;x_N)_\infty}
 \frac{1-\exp[-(1-h_{1,N})n/400]}{1-h_{1,N}}.
 \tag{15}
\]

The new finite constant certificate in the projected-amplitude note proves
\(\operatorname{Re}h_{1,N}<3/4\) for all sufficiently large ranks. Thus (15) has pressure \(\beta/10\).

For the actual complete-bath inner integral, the stable conditional bound keeps the Gaussian damping. Using
\(|\operatorname{Re}\sqrt{g_{1,N}}|<1.9\) and \(\kappa_N>0.69\) gives

\[
 \limsup_N\frac1n\log
 |\mathcal J_N^{\mathrm{phys,in}}|
 \le
 \frac{(1.9)^2/0.69-1}{400}
 =\frac{73}{6900}.
 \tag{16}
\]

The complete projection correction on this same disk is the difference of (15) and the actual signed inner integral. It therefore satisfies

\[
 \frac{\mathcal J_N^{\mathrm{corr,in}}}
      {\mathcal J_N^{\mathrm{G,in}}}
 =
 1+O\left(
 e^{-n(\beta/10-73/6900)+O(N\log(N+1))}
 \right),
 \qquad \frac{\beta}{10}-\frac{73}{6900}>\frac7{100}.
 \tag{17}
\]

Restoring \(\mathsf S_N\), its explicit signed amplitude is

\[
 \boxed{
 \mathsf S_N\mathcal J_N^{\mathrm{corr,in}}
 =
 \frac{e^{-\pi i/5}}{N}
 \sqrt{\frac{5\beta}{2\pi}}\,
 \frac{\mathsf S_*\mathcal A_*}{1-h_1^*}
 \exp\left(\frac{\beta N^2}{10}\right)
 [1+O(N^{-2})],}
 \tag{18}
\]

where \(h_1^*=\lim_Nh_{1,N}\), and every displayed prefactor is nonzero. Equation (17) keeps the exponentially accurate cancellation statement separate from the polynomial asymptotic expansion in (18).

This is a completed signed amplitude on the actual physical auxiliary-field disk, with all stable modes present. That disk is inside the previously excluded small-field region. It does not evaluate the retained annulus.

## Why the intermediate field remains

On the physical conditional ray, write
\(A=\sqrt{g_1^*}\,\eta\),
\(B=\sqrt{g_1^*}\,\bar\eta\), and \(y=|\eta|^2\). The surviving Gaussian annulus has \(1/4\le y\le16\). The gap (11) becomes

\[
 \mathfrak d=
 \frac{\beta}{10}
 +\left[
 \operatorname{Re}h_1^*
 -\frac{(\operatorname{Re}\sqrt{g_1^*})^2}{\kappa_0}
 \right]y.
 \tag{19}
\]

The same physical constants make the bracket less than \(-4\), while \(\beta/10<1/10\). Hence (19) is negative throughout that annulus. The successful correction estimate (12) cannot be transplanted to the required physical fields.

The inherited signed strong-field theorem supplies a different nonzero domain, but its available quantitative hypothesis does not bridge this gap. Equation (39) of [finite-beta-core-transport-constant-32.md](../../n4-sym-index-dressed-entropy/work/finite-beta-core-transport-constant-32.md) requires

\[
 \frac{4096\cosh(1)}{3g_*}\le\frac{10^{-12}}4,
 \quad\text{so}\quad
 g_*>\,8.192\times10^{15}.
 \tag{20}
\]

The physical conditional fields have magnitude approximately \(0.96\)–\(7.7\). Subtracting a constant bath contribution does not by itself provide the missing quantitative continuation. No such continuation is asserted here.

The root-five gauge-sector reduction still leaves
\(2/3<|\operatorname{Tr}U|/N<49/50\). Neither (12) nor (18) supplies its signed amplitude or a coefficient lower rate. The four-charge coefficient problem still requires the complete conditional difference and the subsequent physical Cauchy or localized-norm assembly; no unsmoothed charge conclusion is inferred from these specialized field values.

## Record

The completed Gaussian projection representation, gap theorem, and finite physical constants are proved in [signed-projected-amplitude.md](signed-projected-amplitude.md). The stable-bath estimate is the pinned old input already used in the preceding trace batch. The eta multiplier and explicit complex prefactor (7)–(10), and their synthesis with the restored singlet in (18), are derived here.

A single floating arithmetic check confirmed the modular phase in (7); the proof is the cited modular transformation, not that check. No numerical optimization, finite-rank integral sampling, or independent review was performed.

The actual conditional amplitude in the surviving intermediate sector remains open. The new evaluated object is its completed projection correction, whose exponential cancellation must be retained by any further asymptotic method.
