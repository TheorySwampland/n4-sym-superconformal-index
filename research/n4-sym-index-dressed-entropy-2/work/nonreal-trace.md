# Signed trace on a shrinking antipodal arc

Date: 2026-10-28. Status: new analytic upper bound; the original entropy proposition remains unresolved. The derivation awaits independent review.

The complete scalar-normalized signed trace extends analytically to an exterior scalar disk of width proportional to \(1/N\). Propagating the antipodal Hall–Littlewood bound through a slit disk then proves zero added-one pressure on every scalar arc of width \(o(1/N)\), with three independent complex transverse variables retained. More strongly, source order at least \(\varepsilon N^2\) remains exponentially suppressed on a sufficiently small arc of width \(\delta_\varepsilon/N\). The result also allows an arbitrary selection of complete Newton-rank layers.

The continuation does not give a fixed angular neighborhood independent of rank. A separate degree-two obstruction shows that the positive-metric proof itself cannot be continued to a nonreal scalar by making both its rank operator and substitution operator normal in one positive inner product.

## Input and notation

The unit [entry](../ENTRY.md) and [current report](../output/report.md) were reread in full before this continuation. Use the complete original source and marker from [extensive-trace.md](extensive-trace.md):

\[
 n=N^2,\qquad q=xuv/p,\qquad
 f_m=x^m+g_m,\qquad g_m=(1-x^m)h_m,
\]
\[
 h_m=\frac{u^m+v^m-(uv)^m-p^m-q^m+(pq)^m}
              {(1-p^m)(1-q^m)},\qquad
 P_N(w)=D_N(x)I_N(w),\qquad
 D_N(x)=\prod_{j=2}^{N}(1-x^j).
 \tag{1}
\]

The marker \(w\) occurs once per regular-source insertion and is not Adams-substituted. The physical index is \(I_N(1)\).

For a possibly rank-dependent subset \(\Lambda_N\subset\{0,\ldots,N\}\), let

\[
 I_{N,\Lambda}(w)
 =(1-x)\sum_{\ell\in\Lambda_N}
              \frac{B_\ell(w)}{(x;x)_{N-\ell}},
 \qquad
 P_{N,\Lambda}(w)=D_N I_{N,\Lambda}(w).
 \tag{2}
\]

The full choice gives the original index. The kernels and their polynomial degree bounds are imported from the pinned [joint rank and source reduction](https://github.com/TheorySwampland/research-atlas-cache/blob/3849a09b2b61bb6bf30c028093dedc8b27f6e213/problem/0081-n4-sym-index-dressed-entropy/attempt/20261027-common-moment-obstruction/work/joint-rank-source-reduction.md), with that note's recorded evidence status. No new assertion about the unit scalar principal-part projection is made here.

Fix the explicit transverse polydisk of equations (37)–(39) in the preceding note. In particular there is a number \(T<1\), independent of rank, such that

\[
 |u|,\ |v|,\ |p|,\ |uv/p|\le T,
 \tag{3}
\]

and a summable sequence \(a_m\) with \(\sup_m a_m<1\) such that \(|h_m|\le a_m\) for every real \(-1<x<0\). Choose \(w_0>1\) satisfying \(w_0\sup_m a_m<1\). The signed contraction already proved there gives a constant \(B\ge1\) such that

\[
 |P_{N,\Lambda}(x,u,v,p;w)|\le B
 \quad(-1<x<0,\ |w|\le w_0),
 \tag{4}
\]

uniformly in rank, the selected subset, and the three independent complex transverse variables. The extension below uses this bound on the actual assembled trace.

## Exterior analytic disk

Put

\[
 s_0=T^{-1/2},\qquad
 T_1=s_0T=\sqrt T,\qquad
 c=\frac14\log(1/T),\qquad
 \rho_N=e^{-1/n},\qquad R_N=e^{c/N}.
 \tag{5}
\]

Thus \(\log s_0=2c\). Scaling \((u,v,p)\) by a common complex number \(s\) also scales \(q=xuv/p\) by \(s\). Let \([P_{N,\Lambda}]_H\) denote the coefficient of \(s^H\) under this scaling. It is the complete transverse homogeneous component, with all original compositions and source orders retained.

The inherited finite-head identity gives scalar degree at most \((N+2)H\) for the full \(P_N\), and at most \((\ell+2)H\) for \(B_\ell\). Since

\[
 P_{N,\Lambda}
 =\sum_{\ell\in\Lambda_N}
       \frac{(x;x)_N}{(x;x)_{N-\ell}}B_\ell,
\]

the degree bound needed uniformly for every subset is

\[
 \deg_x [P_{N,\Lambda}]_H
 \le L_N+(N+2)H,\qquad L_N=\frac{N(N+1)}2.
 \tag{6}
\]

This is a polynomial identity after each entire transverse component has been assembled. The apparent scalar denominators in a Newton inversion cannot be estimated before invoking that identity.

Only a coarse analytic bound is needed on the larger boundary. Define

\[
 A=12w_0\sum_{m\ge1}
       \frac{T_1^m}{m(1-T_1^m)^2}<\infty.
 \tag{7}
\]

On \(|x|=\rho_N\), \(|s|=s_0\), the full regular-source sum satisfies

\[
 \sum_{m\ge1}\frac{|g_m|}{m}
 \le12\sum_{m\ge1}\frac{T_1^m}{m(1-T_1^m)^2}.
\]

For every algebraic rank \(j\le N\), keeping the scalar gas exact therefore bounds its marked scalar-normalized trace by

\[
 |P_j(w)|\le (4n)^N e^{An}.
 \tag{8}
\]

Indeed, its scalar numerator is at most \(2^j\), its scalar reference integral is \((\rho_N;\rho_N)_j^{-1}\), and \(1-\rho_N\ge1/(2n)\). Its source character has modulus at most \(n\). Algebraic rank zero obeys the same estimate directly from its singlet exponential.

For a rank selection, use the exact finite Newton inversion

\[
 B_\ell(w)=\sum_{j=0}^{\ell}
 \frac{(-1)^{\ell-j}x^{(\ell-j)(\ell-j-1)/2}P_j(w)}
      {(x;x)_j(x;x)_{\ell-j}}.
 \tag{9}
\]

On the interior circle its two denominator products contain only \(\ell\le N\) factors. The inversion, multiplication by the rank weight, and summation over \(\ell\) cost at most

\[
 |P_{N,\Lambda}(w)|
 \le M_N:=(N+1)^2(16n^2)^N e^{An}.
 \tag{10}
\]

This coarse estimate is not a proposed coefficient entropy bound. It is used only on the outer boundary for analytic propagation of the stronger signed estimate (4).

Cauchy's formula in \(s\) now gives

\[
 \sup_{|x|=\rho_N}|[P_{N,\Lambda}]_H(x)|\le M_Ns_0^{-H}.
 \tag{11}
\]

For a polynomial of degree \(d\), its supremum on radius \(R\ge\rho\) is at most \((R/\rho)^d\) times its supremum on radius \(\rho\). Apply this to the already assembled polynomial (6):

\[
 \sup_{|x|\le R_N}|[P_{N,\Lambda}]_H(x)|
 \le M_N(R_N/\rho_N)^{L_N}
       \left(\frac{(R_N/\rho_N)^{N+2}}{s_0}\right)^H.
 \tag{12}
\]

The geometric ratio tends to \(e^{-c}<1\). For all sufficiently large \(N\), it is at most \(e^{-c/2}\), while \((R_N/\rho_N)^{L_N}=e^{O_c(N)}\). The sum over every \(H\) thus converges normally, proving both the analytic continuation and the uniform bound

\[
 \boxed{
 \sup_{\substack{|x|\le e^{c/N}\\ |w|\le w_0\\
                       (u,v,p)\ \mathrm{in\ the\ polydisk}}}
 |P_{N,\Lambda}(x,u,v,p;w)|
 \le \exp\{An+O_{T,w_0}(N\log(N+1))\}.}
 \tag{13}
\]

The continuation agrees with the original trace on \(|x|<1\), since it sums its homogeneous expansion there. It crosses only the scalar poles already removed by \(D_N\). No contour for the unnormalized index is carried through a pole.

## Slit-disk propagation

Let

\[
 d_N=\frac{c}{2N},\qquad z=\frac{x+1}{d_N}.
 \tag{14}
\]

The disk \(|x+1|<d_N\) is inside the analytic disk of (13). Its radial slit \(x\in[-1,-1+d_N)\) inherits (4); continuity of the normalized trace includes the endpoint \(x=-1\).

The harmonic measure of the circular boundary in the unit disk slit along \([0,1)\) is

\[
 \omega(z)=\frac2\pi\arg\frac{1+\sqrt z}{1-\sqrt z}.
 \tag{15}
\]

Here the square root has argument in \((0,\pi)\), so it maps the slit disk to the upper half disk. The displayed fractional-linear map sends its diameter to the positive real axis and its semicircle to the positive imaginary axis. Thus \(\omega=0\) on the slit and \(\omega=1\) on the circle.

For \(|z|\le1/4\),

\[
 0\le\omega(z)
 \le\frac4\pi\operatorname{arctanh}\sqrt{|z|}
 \le2\sqrt{|z|}.
 \tag{16}
\]

The last inequality follows by bounding \(\operatorname{arctanh}r\le r/(1-r^2)\) for \(r\le1/2\). The value on the slit is read by continuity.

Apply the two-constants principle to the subharmonic function \(\log|P_{N,\Lambda}|\), with (4) on the slit and (13) on the circle. This gives, uniformly in the transverse variables, marker, and selected rank subset,

\[
 \log|P_{N,\Lambda}(x;w)|
 \le (1-\omega(z))\log B
       +\omega(z)\{An+O(N\log(N+1))\}.
 \tag{17}
\]

Possible zeros cause no difficulty for this upper bound. The use of (4) is essential: it is a signed trace estimate, rather than a bound on the gauge-integrand modulus.

## Physical arc and extensive source

Return to the physical scalar circle and write

\[
 x=-e^{-\tau/n+i\theta},\qquad |\theta|\le\delta/N,
 \qquad 0<\delta<c/8.
 \tag{18}
\]

Then \(|x+1|\le\tau/n+\delta/N\), so (16)–(17) yield

\[
 \limsup_N\frac1n
 \log\sup_{\substack{|\theta|\le\delta/N,\ |w|\le w_0\\
                     (u,v,p)\ \mathrm{in\ the\ polydisk}}}
 |P_{N,\Lambda}(x;w)|
 \le2A\sqrt{\frac{2\delta}{c}}.
 \tag{19}
\]

The original scalar denominator has uniformly subquadratic inverse modulus on this circle, since

\[
 |D_N(x)|^{-1}
 \le\prod_{j=2}^{N}(1-e^{-\tau j/n})^{-1}
 =\exp\{O_\tau(N\log(N+1))\}.
 \tag{20}
\]

Thus (19) also bounds the unnormalized signed trace. In particular, for every nonnegative sequence \(\delta_N\) with \(N\delta_N\to0\),

\[
 \boxed{
 \sup_{\substack{|\theta|\le\delta_N\\
                 (u,v,p)\ \mathrm{in\ the\ polydisk}}}
 \frac1n\log\left(1+
 |I_{N,\Lambda}(-e^{-\tau/n+i\theta};1)|\right)
 \longrightarrow0.}
 \tag{21}
\]

This is an added-one pressure statement. For the raw logarithm it gives only an upper rate at most zero; no nonvanishing on this complex phase region is asserted.

More usefully, Cauchy's formula in the marker and geometric summation give, for \(R=\lceil\varepsilon n\rceil\),

\[
 |P_{N,\Lambda}^{\ge R}(x;1)|
 \le\frac{w_0^{-R}}{1-w_0^{-1}}
       \sup_{|w|=w_0}|P_{N,\Lambda}(x;w)|.
 \tag{22}
\]

Here \(P_{N,\Lambda}^{\ge R}\) means the sum of its complete marker coefficients of order at least \(R\). Since \(D_N\) does not depend on \(w\), (19)–(22) prove

\[
 \boxed{
 \limsup_N\frac1n\log
 \sup_{\substack{|\theta|\le\delta/N\\
                 (u,v,p)\ \mathrm{in\ the\ polydisk}}}
 |I_{N,\Lambda}^{\ge\lceil\varepsilon n\rceil}
                  (-e^{-\tau/n+i\theta};1)|
 \le2A\sqrt{\frac{2\delta}{c}}-\varepsilon\log w_0.}
 \tag{23}
\]

For example, choose

\[
 0<\delta_\varepsilon\le
 \min\left\{\frac c{16},
       \frac{c\varepsilon^2(\log w_0)^2}{32A^2}\right\}.
 \tag{24}
\]

Then the right side of (23) is at most \(-\varepsilon\log w_0/2<0\). This gives an actual nonreal scalar arc, with the three transverse complex variables independent, on which the complete extensive-source trace is exponentially suppressed. The assertion is uniform through all integer ranks and arbitrary selected rank subsets.

The angular width is proportional to \(1/N\); it does not become a fixed arc after taking the rank limit. Nor does its negative rate automatically dominate the four-charge Cauchy or Gaussian weight. Consequently this result alone is not an entropy-preserving deletion of the antipodal arc from the full original coefficient extraction.

## Obstruction to a common positive metric

A direct continuation of the earlier contraction proof would seek one positive Hermitian inner product in which both the rank operator \(C_N(x)\) and the power-sum substitution \(T_h\) are normal. This is already impossible in symmetric-function degree two whenever \(x\) is nonreal and \(|x|<1\).

The two Hall–Littlewood eigenvectors are

\[
 P_{(2)}=\frac{(1-x)p_1^2+(1+x)p_2}{2},
 \qquad
 P_{(1,1)}=\frac{p_1^2-p_2}{2}.
 \tag{25}
\]

These are the standard degree-two formulas, recorded for example in [Huang, equation (2.12)](https://arxiv.org/html/2610.18452v1#S2.SS2). For \(N\ge2\), the corresponding eigenvalues of \(C_N(x)\) are \(1-x^N\) and \((1-x^{N-1})(1-x^N)\). They are distinct for \(0<|x|<1\). Normality of \(C_N\) therefore requires these two eigenvectors to be orthogonal.

Meanwhile \(T_h\) has power-sum eigenvectors \(p_1^2,p_2\), with eigenvalues \(h_1^2,h_2\). These are distinct at generic physical transverse parameters, so its normality requires those power sums to be orthogonal. Write their positive squared norms as \(A_2,B_2\). Orthogonality of (25) would force

\[
 (1-x)A_2-(1+x)B_2=0,
 \qquad
 \frac{A_2}{B_2}=\frac{1+x}{1-x}.
 \tag{26}
\]

The right side has imaginary part \(2\operatorname{Im}x/|1-x|^2\), whereas the left side is positive real. This is the contradiction.

The use of generic physical activities is substantive, rather than an assumption of independent unphysical mode parameters. On the physical center \(u=v=p=t\), for small \(t\),

\[
 h_1^2-h_2=-2x(1-x)t^2+O(t^3),
 \tag{27}
\]

which is nonzero for a generic sufficiently small positive \(t\). An open physical family therefore contains a substitution with simple degree-two spectrum.

In particular, regulators \(x=r\zeta\) approaching a nonreal root of unity cannot acquire the same simultaneous positive normal representation merely by rescaling power sums or changing their positive diagonal weights. This rules out that specific metric shortcut. It does not exclude a nonnormal operator bound, a larger graded representation, or cancellation in the full trace.

## Remaining direction

The new bound controls the actual complete trace on a shrinking nonreal neighborhood, including extensive insertion order and macroscopic rank selection. It uses the finite-head polynomial identity only to obtain an exterior analytic disk; it never replaces the physical source by finitely many Adams modes.

The next missing step is control on a scalar phase set of fixed positive width, or a quantitative way to combine shrinking root neighborhoods with the remaining phase region at the level of the original coefficient or localized norm. The positive-metric obstruction identifies why a direct root-of-unity repetition of the real-scalar proof is insufficient. The universal dressed entropy equality is neither proved nor refuted.

No numerical optimization, finite-rank sampling, or independent review was performed for this note.
