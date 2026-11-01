# Discrete Euclidean data and the physical-strip limit

Convergence of the exact contact-free current response at every fixed positive Matsubara frequency implies locally uniform convergence of its second time derivative on the physical strip, provided the spectral measures are positive and the limiting Euclidean data come from the prescribed classical spectral measure. A uniform high-frequency OPE is unnecessary for this leading-limit theorem. One Euclidean three-frequency combination already supplies the positive bound used for compactness.

The proof keeps both spectral endpoints. Mass accumulating at zero is detected by the differentiated response. Mass escaping to infinite frequency would appear as a constant in the divided Euclidean transform; the classical transform's decay excludes it. A genuinely static Wightman term is separate and disappears under time differentiation.

This result does not establish the assumed Euclidean convergence for exact SYM, does not identify finite-order strong-coupling coefficients from formal fixed-frequency calculations, and does not provide continuation beyond the physical strip. It complements the quantitative [logarithmic-frequency transfer criterion](logarithmic-frequency-transfer.md).

## Spectral and contact convention

Set \(\beta=1\), and let \(h\downarrow0\) denote a limiting parameter, for example \(h=\lambda^{-1/2}\). Let \(\rho_h\) be the zero-spatial-momentum commutator spectral density, nonnegative for positive frequency. Define the positive measure

\[
d\mu_h(\nu)=\frac{\nu\rho_h(\nu)}\pi\,d\nu,
\qquad \nu>0.
\tag{1}
\]

The notation permits general positive spectral measures. In particular, the limit argument allows an atom at \(\nu=0\), even when none occurs before taking the limit. Assume

\[
\int_{[0,\infty)}\frac{d\mu_h(\nu)}{(1+\nu^2)^3}<\infty.
\tag{2}
\]

For a dimension-three current with \(\rho_h(\nu)\sim\mathrm{const}\,\nu^2\), this weighted moment is finite. No bound uniform in \(h\) on the ultraviolet onset or on the coefficient of a thermal remainder is assumed.

The Euclidean current response \(g_h(s)=G_{E,h}(\sqrt s,\mathbf0)\) is defined up to an affine contact polynomial in \(s\). Its twice-subtracted dispersion relation has the positive measure (1). For distinct fixed \(s_1,s_2>0\), form the symmetric second divided difference

\[
\begin{aligned}
H_h(Q)&=g_h[Q^2,s_1,s_2]\\
&=\frac{g_h(Q^2)}{(Q^2-s_1)(Q^2-s_2)}
+\frac{g_h(s_1)}{(s_1-Q^2)(s_1-s_2)}
+\frac{g_h(s_2)}{(s_2-Q^2)(s_2-s_1)}.
\end{aligned}
\tag{3}
\]

The apparent singularities at \(Q^2=s_1,s_2\) are removable. The constant and linear contact terms cancel, as do the subtraction terms in the dispersion relation. Therefore

\[
\boxed{
H_h(Q)=\int_{[0,\infty)}
\frac{d\mu_h(\nu)}
{(\nu^2+Q^2)(\nu^2+s_1)(\nu^2+s_2)},
\qquad \operatorname{Re}Q>0.
}
\tag{4}
\]

This is an exact positive spectral representation, rather than a vacuum-subtracted signed representation. The usual current scaling-degree contact prescription is understood; arbitrary higher-degree external-source counterterms would require further divided differences. The contact cancellation is the same one used in [the continuum filtered sum rule](current-signed-moment.md).

## The transfer theorem

Let \(Q_n=2\pi n\), \(n\geq1\). Choose two distinct positive Matsubara squares for \(s_1,s_2\). Let \(\mu_0\) be a specified positive limiting measure satisfying (2), and let \(H_0\) be its transform (4). Suppose that

\[
H_h(Q_n)\longrightarrow H_0(Q_n)
\quad\text{for every }n\geq1
\text{ with }Q_n^2\notin\{s_1,s_2\}.
\tag{5}
\]

Omitting any further finite set of indices makes no difference. In particular, no derivatives at the two interpolation anchors are needed.

Define the differentiated two-sided response by

\[
D_h(z)=-\int_{[0,\infty)}
\frac{\nu\cos(\nu z)}{2\sinh(\nu/2)}\,d\mu_h(\nu),
\qquad |\operatorname{Im}z|<\frac12,
\tag{6}
\]

where the kernel at zero is defined by continuity. Whenever the original Wightman integral exists, \(D_h=C_h''\). Then

\[
\boxed{
D_h\longrightarrow D_0
\quad\text{locally uniformly on }
S=\{z:|\operatorname{Im}z|<\tfrac12\}.
}
\tag{7}
\]

All time derivatives of \(D_h\) converge locally uniformly as well. No rate in \(h\) is asserted.

If the responses are even, as in the present two-sided zero-density convention, then

\[
C_h(z)-C_h(0)\longrightarrow C_0(z)-C_0(0)
\tag{8}
\]

locally uniformly on \(S\). Convergence of \(C_h(0)\) is a separate condition for convergence of the undifferentiated response. More generally, values and first derivatives at one basepoint fix the two integration constants.

## One positive Euclidean bound

Choose one sample \(q_*=Q_{n_*}\) not equal to either anchor, and put \(a=q_*^2\). Define the finite positive measure

\[
d\kappa_h(\nu)=
\frac{d\mu_h(\nu)}
{(\nu^2+a)(\nu^2+s_1)(\nu^2+s_2)}.
\tag{9}
\]

Its mass is precisely

\[
\kappa_h([0,\infty))=H_h(q_*).
\tag{10}
\]

Assumption (5) therefore supplies a common finite mass bound for all sufficiently small \(h\). It also rewrites the entire Euclidean transform as

\[
H_h(Q)=\int R_Q(\nu)\,d\kappa_h(\nu),
\qquad
R_Q(\nu)=\frac{\nu^2+a}{\nu^2+Q^2}.
\tag{11}
\]

For \(Q\) in a compact subset of the open right half-plane, \(R_Q\) is uniformly bounded on the compactified half-line \([0,\infty]\): its denominator has no zero there and \(R_Q(\infty)=1\). Equation (11) makes \(H_h\) locally uniformly bounded and holomorphic. Hence it is a normal family.

For the anchors \(s_1=s\), \(s_2=4s\), and sample \(q_*=3\sqrt s\), the positive window from [the preceding sum-rule calculation](current-signed-moment.md) is exactly

\[
\mathcal M_s[g_h]=36s^3H_h(3\sqrt s).
\tag{12}
\]

Thus one bounded exact three-frequency observable supplies all the compactness in this argument. Neither a vacuum-subtracted positivity claim nor a uniform ultraviolet cutoff estimate is used.

## Uniqueness from the Matsubara sample

The normal-family limit is uniquely determined by (5). To see why the discrete sample suffices, put

\[
F_h(Q)=QH_h(Q).
\]

For \(Q=x+iy\), \(x>0\),

\[
\operatorname{Re}\frac{Q}{\nu^2+Q^2}
=\frac{x(\nu^2+|Q|^2)}{|\nu^2+Q^2|^2}>0.
\tag{13}
\]

The remaining factors in (4) are nonnegative. Consequently \(\operatorname{Re}F_h\geq0\), and this inequality survives locally uniform limits.

Let \(H_*\) be any subsequential limit, with \(F_*=QH_*\) and \(F_0=QH_0\). Their Cayley transforms

\[
\phi_j(Q)=\frac{F_j(Q)-1}{F_j(Q)+1},
\qquad j\in\{*,0\},
\]

are bounded holomorphic functions of modulus at most one on the right half-plane. The denominator cannot vanish because its real part is at least one. Their difference is bounded and vanishes at all the sample points in (5).

Map the right half-plane to the unit disk by

\[
\zeta=\frac{Q-q_*}{Q+q_*}.
\]

The images \(\zeta_n\) of the positive Matsubara frequencies obey

\[
1-|\zeta_n|\sim\frac{2q_*}{Q_n},
\qquad
\sum_n(1-|\zeta_n|)=\infty.
\tag{14}
\]

A bounded nonzero analytic disk function cannot have this zero set. Indeed, after removing a possible finite-order zero at the origin, Jensen's formula bounds the sum \(\sum\log(1/|\zeta_n|)\) by a finite constant. Since \(-\log r\geq1-r\), that would contradict (14). Therefore \(\phi_*\equiv\phi_0\), and hence \(H_*=H_0\).

Every convergent subsequence has this limit. Normality then proves

\[
H_h\longrightarrow H_0
\quad\text{locally uniformly on }\operatorname{Re}Q>0.
\tag{15}
\]

This is where the full unbounded Matsubara sequence enters. A finite sample gives compactness and bounds, but not uniqueness. More generally, any positive sample sequence with divergent half-plane Blaschke sum \(\sum_n Q_n/(1+Q_n^2)\) gives the same uniqueness conclusion.

## Spectral mass at infinity and zero

The finite mass bound (10) makes \(\kappa_h\) weakly precompact on \([0,\infty]\). Let \(\kappa_*\) be one such limit. Continuity of the kernel in (11), together with (15), gives

\[
H_0(Q)=\kappa_*(\{\infty\})
+\int_{[0,\infty)}R_Q(\nu)\,d\kappa_*(\nu).
\tag{16}
\]

For real \(Q\geq q_*\), \(0\leq R_Q\leq1\), and it tends to zero at every finite \(\nu\) as \(Q\to\infty\). The prescribed classical transform likewise obeys \(H_0(Q)\to0\) by dominated convergence in its representation (11). Taking that limit in (16) proves

\[
\kappa_*(\{\infty\})=0.
\tag{17}
\]

The same argument also explains the possible pathology if a limiting spectral transform were not specified: an atom of the weighted measure escaping to infinity would leave a constant Euclidean divided difference. For example, \(\kappa_L=\delta_L\) gives \(H_L(Q)=(L^2+a)/(L^2+Q^2)\to1\). This is excluded by the classical data in (5), rather than silently dropped.

The total mass in (16) is \(H_0(q_*)\). The finite part is determined by

\[
\int\frac{d\kappa_*(\nu)}{\nu^2+Q^2}
=\frac{H_0(Q)-H_0(q_*)}{a-Q^2},
\qquad Q^2\ne a.
\tag{18}
\]

This is the Stieltjes transform of a finite measure in the variable \(\nu^2\). It uniquely determines that measure: the resolvents \((\nu^2+s)^{-1}\), together with constants, generate a uniformly dense algebra on the compactified half-line. Products with distinct \(s\) reduce to differences of resolvents, repeated factors follow by limits, and these functions separate points. Equality of their integrals therefore implies equality of the finite measures. Equation (18) identifies \(\kappa_*\) with \(\kappa_0\), the measure obtained from \(\mu_0\) by (9).

It follows that the whole family \(\kappa_h\) converges weakly to \(\kappa_0\). This includes the endpoint \(\nu=0\). A concentration of positive weighted mass there is detected by (18); it is not identified with an arbitrary static Wightman constant.

## Transfer to the time strip

Rewrite (6) against the finite measure:

\[
D_h(z)=\int T_z(\nu)\,d\kappa_h(\nu),
\]

\[
T_z(\nu)=-(\nu^2+a)(\nu^2+s_1)(\nu^2+s_2)
\frac{\nu\cos(\nu z)}{2\sinh(\nu/2)}.
\tag{19}
\]

At the two endpoints,

\[
T_z(0)=-as_1s_2,
\qquad T_z(\infty)=0.
\tag{20}
\]

The second statement, and the corresponding statements for every \(z\)-derivative, hold uniformly on compact subsets of \(S\). If \(|\operatorname{Im}z|\leq b<1/2\), the large-frequency bound is a fixed polynomial times \(e^{-(1/2-b)\nu}\).

Thus \(T_z\) is continuous on \([0,\infty]\), and the family of such kernels for \(z\) in a compact subset of \(S\) is compact in the uniform norm. A finite uniform approximation to that family, the common mass bound (10), and weak convergence of \(\kappa_h\) prove (7). The same argument applies to every derivative, or one can use Cauchy's formula after obtaining locally uniform holomorphic convergence.

For completeness, one bounded Euclidean sample also yields an explicit tail estimate. If \(H_h(q_*)\leq B\), then for sufficiently large \(L\),

\[
\sup_{|\operatorname{Im}z|\leq b}
\left|\partial_z^kD_{h,\nu>L}(z)\right|
\leq C_{a,s_1,s_2,b,k}\,
B L^{k+7}e^{-(1/2-b)L}.
\tag{21}
\]

The degree seven comes from the degree-six inverse measure weight and the extra frequency in the descendant kernel. Equation (21) follows by taking the supremum of the kernel over \(\nu>L\), not by assuming a uniform pointwise spectral-density asymptotic. The [logarithmic-frequency criterion](logarithmic-frequency-transfer.md) uses this mechanism quantitatively when the bound and low-frequency remainders carry powers of \(h\).

## Static constant and scope

The original even Wightman response has the form

\[
C_h(z)=q_h+
\int_{(0,\infty)}
\frac{\cos(\nu z)}{2\nu\sinh(\nu/2)}\,d\mu_h(\nu),
\tag{22}
\]

when the infrared integral exists. The genuinely static term \(q_h\) is invisible to the nonzero-frequency commutator data and to (6). Its size is not bounded by the theorem. Also, measures supported at positive frequencies approaching zero can make \(C_h(0)\) large while leaving \(D_h\) finite. Keeping that integration constant separate is therefore necessary.

The difference \(C_h(z)-C_h(0)\) has a kernel continuous at zero, since \((\cos\nu z-1)/(2\nu\sinh(\nu/2))\to-z^2/2\). The same weighted-measure argument proves (8). Alternatively, evenness fixes the first derivative at zero, and integrating (7) twice proves it. The [nonstatic reformulation](nonstatic-current-projection.md) shows why this is compatible with the original holomorphy target: on its star-shaped domain, extension of \(C_h''\) is equivalent to extension of \(C_h\) after retaining the two integration constants.

For the SYM application, the hypotheses concern convergence of exact Euclidean three-frequency data as the coupling grows. They are not implied by a formal bulk coefficient at each fixed frequency, by protected vacuum normalization, or by the problem's planar-strip existence assumption at each finite coupling. If established, they would prove the leading physical-strip limit of the descendant without a separate uniform ultraviolet OPE.

The argument is qualitative in the limiting parameter. Pointwise convergence in (5) supplies no order of convergence, and the normal-family uniqueness proof does not identify finite-order strip coefficients from formal Matsubara expansions. Finally, all exponential damping in (19) belongs to the physical strip. Nothing here controls the crossed branches or the all-family sums needed to reach the bounce corridor. The common-neighborhood proposition remains undecided.
