# Complete singlet exclusion with few short cycles

Date: 2026-10-28. Eighth analytic batch, bounded follow-up to [singlet-schur-compression.md](singlet-schur-compression.md). Status: evaluated complete finite-cycle error, awaiting independent review. No numerical scan, new subagent, report edit, or commit was used.

## Result

Put \(n=N^2\). In the exact ordinary-Schur singlet assembly on the original physical prefix \(j(a)\le3n\), discard cycle types satisfying

\[
\boxed{\nu_1+\nu_2+\nu_3\le n/200.}
\tag{1}
\]

Every selected diagram subfamily is allowed, including one already restricted by large symmetric-group dimension or large total cycle count. At

\[
\alpha_\star=(1,544/3375,544/3375,0),\qquad
S_\star=8\pi\sqrt2/75,
\]

the discarded original coefficient array has upper rate strictly below \(7/15\). Its full four-charge Gaussian upper rate is at most

\[
\frac7{15}+\frac{3\log^24}{4\kappa},
\]

which is strictly below \(S_\star\) for \(\kappa\ge256\), with gap greater than \(31/38400\). The surviving finite singlet calculation must therefore have more than \(n/200\) short cycles in (1), even though its total number of cycles may already be macroscopic.

For \(\kappa\ge4096\), the Gaussian error itself is strictly below \(7/15\), so the original gap greater than \(1/150\) is preserved without enlarging the clipping threshold.

This is a new source-cycle exclusion using the exact existing character weights. It is not a stronger general symmetric-group character inequality.

## Exact selected contribution

Use the original variables \((x,u,v,p)\), \(q=xuv/p\), the full letter \(f_m=f(X^m)\), and

\[
E(X)=\exp\left(-\sum_{m\ge1}\frac{f_m}{m}\right)
=(1-x)\exp\left(-\sum_{m\ge1}\frac{g_m}{m}\right),
\qquad g_m=f_m-x^m.
\tag{2}
\]

The full SU factor is retained. For each cycle partition \(\nu\vdash D\), let \(\mathcal C_{N,\nu}\) be any selected diagram subfamily of degree \(D\). The already completed singlet coefficient weight is

\[
w_N(\nu)=\frac1{z_\nu}
\sum_{\lambda\in\mathcal C_{N,\nu}}\chi^\lambda(\nu)^2,
\qquad 0\le w_N(\nu)\le1.
\tag{3}
\]

The upper bound follows from the complete character-column orthogonality sum, not from a replacement of the gauge singlet by a gauge trace. All physical signs remain in the source product
\(f_\nu=\prod_m f_m^{\nu_m}\).

Every monomial of \(f_m\) has physical grade at least \(2m\). Thus the original prefix \(j\le3n\) uses only \(D\le3n/2\). Define the complete finite auxiliary series

\[
F_N(X)=E(X)
\sum_{D\le\lfloor3n/2\rfloor}
\sum_{\substack{\nu\vdash D\\\nu_1+\nu_2+\nu_3\le n/200}}
w_N(\nu)f_\nu(X).
\tag{4}
\]

Its coefficients, restricted afterward to \(j\le3n\), are exactly the selected error in the original singlet assembly. Each \(f_m\) in (4) includes its complete derivative series, and (2) includes every singlet mode. No physical source expansion has been cut off.

## Same-torus bound

Use

\[
|x|=r_N=e^{-\delta_N},\qquad
\delta_N=1/\log(N+e),\qquad
|u|=|v|=|p|=1/4,
\qquad |q|=r_N/4.
\tag{5}
\]

The complete physical coefficient majorant from [fifth-root-nonresonant.md](fifth-root-nonresonant.md), equation (6), gives

\[
|g_m|\le\mathcal G(4^{-m}),\qquad
\mathcal G(t)=\frac{8t-2t^2}{(1-t)^2}.
\tag{6}
\]

Consequently \(E\) in (2) has a uniform rank-independent bound on this torus, and

\[
|f_m|\le1+\mathcal G(4^{-m}).
\tag{7}
\]

Since \(\mathcal G(1/4)=10/3\), every short mode satisfies

\[
\log|f_m|\le\log(13/3)<3/2\qquad(m=1,2,3).
\tag{8}
\]

The strict exponential comparison follows already from the first five nonnegative terms of the series for \(e^{3/2}\). If a letter value vanishes, the corresponding product estimate is immediate without taking its logarithm.

For the long modes, monotonicity of \(\mathcal G\) and \(\log(1+y)\le y\) give

\[
\frac{\log|f_m|}{m}
\le\frac{\mathcal G(4^{-m})}{m}
\le\frac{\mathcal G(1/256)}4
=\frac{341}{43350},\qquad m\ge4.
\tag{9}
\]

Therefore every cycle product in (4) has

\[
\begin{aligned}
\log|f_\nu|
&\le\frac32(\nu_1+\nu_2+\nu_3)
+\frac{341}{43350}\sum_{m\ge4}m\nu_m\\
&\le n\left(\frac3{400}+\frac{341}{28900}\right)
=n\frac{2231}{115600}.
\end{aligned}
\tag{10}
\]

There are only \(\exp[O(N)]\) cycle types through \(D\le3n/2\). All diagram selections have already been summed into (3), so there is no additional diagram-dimension factor. Equations (2)–(10) prove

\[
\boxed{
\limsup_N\frac1n\log(1+\|F_N\|_{\infty,(5)})
\le c_{\rm short}:=\frac{2231}{115600}.}
\tag{11}
\]

This bound is uniform over all four physical phases. Its proof does not use a saddle, a phase scan, or a modewise independent choice of fugacity phases.

## Original coefficient and Gaussian gap

For every original charge, the Cauchy bound from (11) is

\[
|[X^a]F_N|
\le\exp\left[n(c_{\rm short}+o(1))
+\delta_Na_1+\log4\,(a_2+a_3+a_4)\right].
\tag{12}
\]

The \(o(1)\) is independent of \(a\). At the specified target this gives local rate

\[
E_{\rm short}
=\frac{1088}{3375}\log4+\frac{2231}{115600}
<\frac7{15}.
\tag{13}
\]

A finite rational logarithm certificate is

\[
\log2
<2\left(\frac13+\frac1{81}+\frac1{1215}\right)
+\frac{2(1/3)^7}{7(1-1/9)}
=\frac{842}{1215}+\frac1{6804}
<\frac{1733}{2500}.
\tag{14}
\]

It follows that \(\log4<1733/1250\), and the exact margin in the rational upper comparison for (13) is

\[
\frac7{15}
-\frac{1088}{3375}\frac{1733}{1250}
-\frac{2231}{115600}
=\frac{4224127}{9753750000}>0.
\tag{15}
\]

The complete four-charge Gaussian norm follows by square completion in (12). Since \(\delta_N\to0\), its upper rate at the target is at most

\[
E_{\rm short}+\frac{3\log^24}{4\kappa}
<\frac7{15}+\frac{3\log^24}{4\kappa}.
\tag{16}
\]

This estimate includes the entire charge tail. Restricting the coefficient array afterward to \(j\le3n\) can only decrease this positive norm.

The exact target certificate in [singlet-schur-compression.md](singlet-schur-compression.md) gives \(S_\star-7/15>1/150\). Also \(\log^24<2\), so for \(\kappa\ge256\),

\[
\boxed{
S_\star-\left(\frac7{15}+\frac{3\log^24}{4\kappa}\right)
>\frac1{150}-\frac3{512}
=\frac{31}{38400}>0.}
\tag{17}
\]

The rational margin in (15) permits the stronger common threshold at sufficiently strong fixed localization. For \(\kappa\ge4096\),

\[
\frac7{15}-E_{\rm short}-\frac{3\log^24}{4\kappa}
>\frac{4224127}{9753750000}-\frac3{8192}
=\frac{333924899}{4993920000000}>0.
\tag{18}
\]

Thus the sharper short-cycle remainder has whole-Gaussian error below \(7/15\) for \(\kappa\ge4096\), and hence gravitational gap greater than \(1/150\).

The fixed rational comparisons (14)–(17) were checked with exact fraction arithmetic through \(\texttt{uv run python}\), without approximate evaluation.

## Compatible finite remainder

Because the diagram subfamily in (3) is arbitrary, the error bound applies after retaining only diagrams with large \(f^\lambda\), after a total-cycle-count restriction, or after both. The coefficient-space physical prefix and all these finite label restrictions are exact selections of the same completed Frobenius assembly. Overlaps can therefore be removed disjointly, retaining the same maximum error cap.

The resulting optional refinement is

\[
D\le3n/2,\qquad
\ell(\lambda)>N,\qquad
f^\lambda>e^{7n/15},\qquad
\nu_1+\nu_2+\nu_3>n/200,
\]

along with any already justified total-cycle lower cutoff. The short-cycle condition is genuinely stronger than a lower bound on total cycle count: a macroscopic family of four-cycles can have many cycles and still be removed by (1).

The positive bounds above control the discarded coefficient and Gaussian arrays, not the retained signed sum. No lower bound for an isolated character block and no intersection with a sharp phase or auxiliary-field mask is inferred.
