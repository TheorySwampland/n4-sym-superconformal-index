# Complete hard-wall packet and cross-degree cancellation

Date: 2026-10-28. Ninth analytic batch. The full entry, current report, finite singlet carrier, and saved scalar/Schur estimates were read. Status: evaluated coefficient and Gaussian asymptotics for a complete retained degree packet, and an actual exponentially accurate cancellation by its complete lower-degree complement. The original index entropy at the target is still unevaluated. No numerical scan, report edit, commit, or independent review was performed.

## Result

Set

\[
n=N^2,\qquad b=\frac{544}{3375},\qquad c=1+2b=\frac{4463}{3375},
\]
\[
b_N=\lfloor bn\rfloor,\qquad
D_N=n+2b_N,\qquad a_N=(n,b_N,b_N,0).
\tag{1}
\]

The charge sequence approaches the original target \(\alpha_\star=(1,b,b,0)\). Its physical grade is exactly \(2D_N<3n\) for all sufficiently large ranks.

Let \(P_N\) be the complete minimal-physical-grade packet of ordinary symmetric degree \(D_N\) in the retained carrier of [singlet-localized-pressure.md](singlet-localized-pressure.md). It retains all the specified forbidden diagrams, high symmetric-group dimension, total-cycle count, and short-cycle count. Then its target coefficient is positive and has the exact all-rank rate

\[
\boxed{
\lim_{N\to\infty}\frac1n\log P_N(a_N)
=S_{\rm id}:=c\log c-2b\log b>\frac{22}{25}.}
\tag{2}
\]

The entire four-charge Gaussian norm of this minimal-grade packet also has an evaluated limit, given in (15) below. Its strong-localization limit is \(S_{\rm id}\).

A separate complete-index upper bound at the fixed transverse radius \(1/6\) gives

\[
\limsup_N\frac1n\log(1+\|c_N\|_{\kappa,\alpha_\star})
<\frac56\qquad(\kappa\ge4096).
\tag{3}
\]

This upper bound is above the gravitational target \(S_\star=8\pi\sqrt2/75\), so it is not a counterexample. It is, however, strictly below the evaluated packet rate. Combining it with the saved carrier error proves that the **entire retained lower-ordinary-degree contribution** at \(a_N\) satisfies

\[
\boxed{
\frac{Q_N(a_N)}{P_N(a_N)}
=-1+O\left(e^{-(7/150-o(1))n}\right).}
\tag{4}
\]

In particular, \(Q_N(a_N)\) is eventually negative and has the same rate \(S_{\rm id}\). This is actual cross-degree cancellation in the original finite signed carrier, with the full source and SU convolution retained. It does not follow from an unsigned state count or a diagonal gauge replica.

## Original finite carrier

Retain the notation

\[
E(X)=\exp\left[-\sum_{m\ge1}\frac{f(X^m)}m\right],
\qquad f_\nu(X)=\prod_m f(X^m)^{\nu_m}.
\]

The saved carrier before its overall minus sign is

\[
F_N(X)=E(X)
\sum_{(\lambda,\nu)\in\mathcal R_N}
\frac{\chi^\lambda(\nu)^2}{z_\nu}f_\nu(X),
\tag{5}
\]

where \(\mathcal R_N\) imposes

\[
N<D\le3n/2,\quad \lambda,\nu\vdash D,\quad
\ell(\lambda)>N,\quad f^\lambda>e^{7n/15},
\]
\[
\sum_m\nu_m>n/25,\qquad
\nu_1+\nu_2+\nu_3>n/200.
\]

After the original physical prefix, the index coefficient array obeys

\[
c_N=e_N-\mathsf P_{j\le3n}F_N,
\qquad
\limsup_N\frac1n\log(1+\|e_N\|_{\kappa,\alpha_\star})
\le\frac7{15},
\quad\kappa\ge4096.
\tag{6}
\]

These are the existing carrier and error, used at their recorded status. No new label cutoff is introduced.

The ordinary diagram \(\lambda\) in (5) labels a symmetric-group character after exact gauge-singlet integration. It is not the Macdonald row label of the other current.

## Elementary hard-wall mass

At the identity cycle \(\nu=1^{D_N}\), both cycle-count conditions hold. Its retained diagram weight is

\[
w_N^{\rm id}
=\frac1{D_N!}
\sum_{\substack{\lambda\vdash D_N\\\ell(\lambda)>N\\f^\lambda>e^{7n/15}}}
(f^\lambda)^2.
\tag{7}
\]

Since \(D_N>N^2\) eventually, a diagram and its transpose cannot both fit in the \(N\times N\) square. Transposition preserves \(f^\lambda\), while
\(\sum_{\lambda\vdash D_N}(f^\lambda)^2=D_N!\).
Thus the total Plancherel weight of diagrams with \(\ell(\lambda)>N\) is at least one half, at every such rank.

The removed small-dimension diagrams have total identity-cycle weight at most

\[
\epsilon_N:=\frac{p(D_N)e^{14n/15}}{D_N!}
=\exp[-c n\log n+O(n)].
\]

Consequently,

\[
\boxed{\frac12-\epsilon_N\le w_N^{\rm id}\le1.}
\tag{8}
\]

This is a finite-rank hard-wall statement on the actual retained diagram class. It requires no asymptotic RSK or limit-shape theorem. In particular, a uniform quadratic suppression of all retained character weights is impossible: the retained identity-cycle weight remains bounded away from zero.

## Complete maximal-degree coefficient

Every monomial of \(f_m\) has physical grade at least \(2m\), and its complete minimal-grade part is exactly

\[
[j=2m]f_m=x^m+u^m+v^m.
\tag{9}
\]

At ordinary degree \(D_N\) and physical grade \(2D_N\), the full SU factor \(E\) can therefore contribute only its vacuum coefficient one. This is an exact support consequence, not a replacement of \(E\) in the other degrees.

Define the entire minimal-grade packet by

\[
P_N(x,u,v)
=\sum_{\substack{\nu\vdash D_N\\\text{retained cycle conditions}}}
w_N(\nu)\prod_m(x^m+u^m+v^m)^{\nu_m},
\tag{10}
\]

where

\[
w_N(\nu)=\frac1{z_\nu}
\sum_{\substack{\lambda\vdash D_N\\\ell(\lambda)>N\\f^\lambda>e^{7n/15}}}
\chi^\lambda(\nu)^2\in[0,1].
\]

All its coefficients are nonnegative. It is exactly the part of the complete degree-\(D_N\) contribution in (5) at physical grade \(2D_N\).

For every nonnegative triple \(a_1+a_2+a_3=D_N\), let

\[
\operatorname{Mult}(D_N;a)=\frac{D_N!}{a_1!a_2!a_3!}.
\]

The identity cycle gives the lower bound below. For the upper bound, fix any cycle type and realize its cycles as disjoint blocks of \(D_N\) labelled positions. Assigning one of three scalar colors to each complete block injects its monomial colorings into all colorings of the labelled positions. Hence each cycle-product coefficient is at most \(\operatorname{Mult}(D_N;a)\). There are at most \(p(D_N)\) cycle types, and their weights are at most one. Thus

\[
\boxed{
\left(\frac12-\epsilon_N\right)\operatorname{Mult}(D_N;a)
\le[x^{a_1}u^{a_2}v^{a_3}]P_N
\le p(D_N)\operatorname{Mult}(D_N;a).}
\tag{11}
\]

This sandwich is uniform over the whole electric simplex. It has already summed every retained diagram and cycle at this degree. The extensive pure-scalar cycles have not been assigned independent entropy contributions.

Stirling's formula at \(a_N\), together with \(\log p(D_N)=O(N)\), proves (2). An elementary strict comparison is useful. Since

\[
\frac4{25}<b<\frac16,\qquad
c\log c>c-1=2b,\qquad \log6>\frac74,
\]

one gets

\[
S_{\rm id}>2b+2b\log6>\frac{11}{2}b>\frac{22}{25}.
\tag{12}
\]

In particular this packet is far above \(S_\star<1/2\). Its high rate is not claimed to survive the complete sum over ordinary degrees.

## Evaluated full Gaussian packet

Regard \(P_N\) as an original four-charge array supported on

\[
a_i\ge0\ (i=1,2,3),\qquad
a_1+a_2+a_3=D_N,\qquad a_4=0.
\]

Uniform Stirling bounds in (11), including boundary triples, and the polynomial number of triples give the exact fixed-strength limit

\[
\boxed{
\lim_N\frac1n\log\|P_N\|_{\kappa,\alpha_\star}
=\Psi_\kappa,}
\tag{13}
\]
\[
\Psi_\kappa=\max_{\substack{\gamma_i\ge0\\\gamma_1+\gamma_2+\gamma_3=c}}
\left[c\log c-\sum_{i=1}^3\gamma_i\log\gamma_i
-\kappa\sum_{i=1}^3(\gamma_i-\alpha_{\star,i})^2\right].
\tag{14}
\]

This is an evaluated finite-dimensional concave optimization with a unique maximizer. Symmetry forces \(\gamma_2=\gamma_3=z_\kappa\), and the unique solution lies in \(b<z_\kappa<c/3\) and obeys

\[
\log\frac{c-2z_\kappa}{z_\kappa}
=6\kappa(z_\kappa-b).
\]

Equivalently,

\[
\boxed{
\Psi_\kappa
=c\log c-(c-2z_\kappa)\log(c-2z_\kappa)
-2z_\kappa\log z_\kappa-6\kappa(z_\kappa-b)^2.}
\tag{15}
\]

Concavity also gives the explicit localization bound

\[
S_{\rm id}\le\Psi_\kappa
\le S_{\rm id}+\frac{\log^2(1/b)}{6\kappa},
\qquad
\lim_{\kappa\to\infty}\Psi_\kappa=S_{\rm id}.
\tag{16}
\]

The rank limit is taken first at each fixed \(\kappa\). These are the norms of the actual completed minimal-grade packet, not of a diagonal gauge replica or an independently absolutized character sum.

## Complete-index upper bound for comparison

A modest full-index bound suffices to detect actual cancellation. Use the legal scalar regulator \(|x|=e^{-\tau/n}\) and the fixed transverse radius \(t=1/6\). The full-mode estimate from [phase-cover.md](phase-cover.md), equations (5) and (12), gives

\[
\log\sup_{\mathbb T^4}|I_N|
\le n\sum_{m\ge1}\frac{\Psi(6^{-m})}{m}+O_\tau(N\log(N+1)),
\quad
\Psi(s)=\frac{8s^2(1+s^2)}{(1-s^2)^2}.
\tag{17}
\]

This bound concerns the complete original signed gauge integral and retains all modes and its SU subtraction.

The first mode is exactly \(\Psi(1/6)=296/1225\). For \(m\ge2\), the factor \(8(1+s^2)/(1-s^2)^2\) is at most nine on \(s\le1/36\). Hence

\[
\sum_{m\ge1}\frac{\Psi(6^{-m})}{m}
\le\frac{296}{1225}
+9\frac{(1/36)^2}{2(1-1/36)}
=\frac{2403}{9800}.
\tag{18}
\]

Original four-charge Cauchy extraction and complete Gaussian square completion give

\[
\limsup_N\frac1n\log(1+\|c_N\|_{\kappa,\alpha_\star})
\le\frac{2403}{9800}
+\frac{1088}{3375}\log6+\frac{3\log^26}{4\kappa}.
\tag{19}
\]

The scalar Cauchy cost vanishes in this normalized limit. Since \(1088/3375<13/40\) and \(\log6<9/5\), the right side of (19) is strictly below

\[
\frac{1017}{1225}+\frac{243}{100\kappa}<\frac56
\qquad(\kappa\ge4096).
\tag{20}
\]

The same bound without its last Gaussian term applies to the coefficient sequence \(a_N\). This establishes (3), while remaining above the gravitational entropy.

All fixed logarithm comparisons have short rational certificates. The first four positive arctanh terms give

\[
2\sum_{j=0}^{3}\frac{(5/7)^{2j+1}}{2j+1}
-\frac74=\frac{1591339}{69177612}>0,
\]

so \(\log6>7/4\). Conversely,

\[
\sum_{j=0}^{6}\frac{(9/5)^j}{j!}-6
=\frac{42629}{1250000}>0,
\]

so \(\log6<9/5\). Finally,

\[
\frac56-\frac{1017}{1225}-\frac{243}{409600}
=\frac{30539}{12042240}>0.
\]

These fixed rational checks were evaluated with exact fractions through `uv run python`, without an optimization or a scan.

## Actual complete lower-degree cancellation

Project the original arrays onto the exact physical grade \(j=2D_N\). This projection is used to identify the cancellation; it is not an additional discarded sector of the entropy target.

At this grade no ordinary degree greater than \(D_N\) contributes. Let \(Q_N\) be the entire physical-grade-\(2D_N\) contribution of (5) from its retained degrees \(D<D_N\). It includes every retained diagram and cycle at those degrees and the full signed physical source and SU factor. Then

\[
\mathsf P_{j=2D_N}c_N
=\mathsf P_{j=2D_N}e_N-P_N-Q_N.
\tag{21}
\]

The physical-grade projection is contractive in the original four-charge Gaussian norm. Equations (6) and (20) therefore imply

\[
\limsup_N\frac1n\log(1+\|P_N+Q_N\|_{\kappa,\alpha_\star})
\le\frac56,
\qquad \kappa\ge4096.
\tag{22}
\]

Combining this with (13) and (16) proves the actual relative Hilbert-space cancellation

\[
\boxed{
\limsup_N\frac1n
\log\frac{\|P_N+Q_N\|_{\kappa,\alpha_\star}}
{\|P_N\|_{\kappa,\alpha_\star}}
\le\frac56-\Psi_\kappa<-\frac7{150}.}
\tag{23}
\]

It follows in particular that

\[
\boxed{
\lim_N\frac1n\log\|Q_N\|_{\kappa,\alpha_\star}
=\Psi_\kappa,
\qquad\kappa\ge4096.}
\tag{24}
\]

Thus the Gaussian norm of the complete lower-degree signed complement is evaluated as well. Both arrays in (23) are supported at the same physical grade; no contribution from another grade is being absorbed into this cancellation.

At the single target sequence \(a_N\), the same argument uses the coefficient lower bound in (11), the original coefficient bound from (19), and the pointwise consequence of the error norm in (6). It gives

\[
\frac{Q_N(a_N)}{P_N(a_N)}
=-1+O\left(e^{-[S_{\rm id}-5/6-o(1)]n}\right),
\]

which implies (4), eventual negativity of \(Q_N(a_N)\), and
\(n^{-1}\log|Q_N(a_N)|\to S_{\rm id}\).

## Scalar completion and scope

The pure-scalar cycles must be completed before assigning a rate. When \(f_m=x^m\), exact character orthogonality gives

\[
\sum_{\nu\vdash D}\frac{\chi^\lambda(\nu)^2}{z_\nu}=1.
\]

Thus every complete diagram contributes only \(x^D\), and the SU factor \(1-x\) recovers the ordinary partition series. Even with the retained cycle selections, a scalar degree coefficient lies between zero and \(p(D)\), so its quadratic rate is zero. This exact scalar resummation is consistent with (10)–(11); it is not replaced by an identity-cycle estimate.

At the interior target with two extensive transverse electric charges, the complete maximal-degree minimal-grade packet instead has the evaluated rate (2). Since all its coefficients are positive, its suppression in the full carrier is supplied by lower ordinary degrees, where fermionic letters, derivative terms, and nonvacuum SU shifts can enter. Equations (21)–(24) quantify that cancellation with the original physical signs retained.

The result rules out a subgravity bound obtained by taking a positive norm separately in each ordinary degree of this carrier: the completed degree packet itself already exceeds \(22/25\), and its complete lower-degree complement has the same rate. It does not identify the smaller residual \(P_N+Q_N\) with the gravitational rate, and the upper bound \(5/6\) still exceeds \(S_\star\). A full index upper bound below gravity or a new-density original-index lower bound remains missing.
