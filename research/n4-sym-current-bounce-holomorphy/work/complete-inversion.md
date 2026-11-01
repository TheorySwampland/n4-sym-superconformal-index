# Complete twist sum and the inversion discontinuity

The fixed-twist continuation in [large-spin thermal continuation](large-spin-thermal.md) does not by itself control the complete current response. The large-twist kernel has exponential rate \(|u|^\sigma\), with a \(\sigma^{-3/2}\) prefactor. Thus a concrete sufficient condition for a common bounce neighborhood is a suitable exponential bound on the total variation of the exact inversion measures, summed over every family. A direct attempt to eliminate the twist sum instead requires continuation of the inversion discontinuity in its second lightcone coordinate. Its real-domain inversion formula alone does not justify that continuation.

The estimates and conditional resummation below sharpen the remaining input. They do not establish it for the planar current. In particular, failure of an absolute bound is not a singularity theorem: signed or resummed twist sums may have a larger continuation domain.

## Exact high spin sector

Use the trace reduction in [the current tensor calculation](current-tensor.md). For a fixed twist \(\sigma>4\), let the traced thermal coefficient have the exact representation

\[
T_{J+\sigma,J}
=\int_1^\infty v^{-J}\,d\mu_\sigma(v),
\qquad J\geq J_*,\quad J\ \text{even},
\]

with a common even cutoff \(J_*\) and

\[
M_\sigma=\int_1^\infty v^{-J_*}\,d|\mu_\sigma|(v)<\infty.
\tag{1}
\]

The high-spin contribution of this twist to the spatial-current retarded germ is \(H_\sigma/3\), where

\[
\begin{aligned}
H_\sigma(u)
&=K_\sigma u^{\sigma-3}
\int_1^\infty d\mu_\sigma(v)
\int_0^1dx\,[x(1-x)]^{\sigma/2-2}
S_{J_*}\!\left(\frac{2ux}{v}\right),\\
K_\sigma
&=\frac{\pi2^{\sigma-1}}{\sigma-4}
\sin\pi\left(\frac\sigma2-3\right),\\
S_{J_*}(X)
&=(-1)^{J_*/2}X^{J_*}
\frac{(J_*+1)+(J_*-1)X^2}{(1+X^2)^2}.
\end{aligned}
\tag{2}
\]

The power of \(u\) uses the logarithm on \(\operatorname{Re}u>0\). The coefficient representation must contain the exact measure, including the part not determined by an inverse-spin asymptotic expansion. In a complete sum, \(M_\sigma\) below means the sum of total variations over all families with that twist, rather than a bound for one selected family.

This first criterion concerns a sum of exact fixed-twist families. A trajectory whose twist moves with spin is not converted into that class by freezing its large-spin asymptotics; it requires a separate uniform representation or the full-discontinuity approach below.

## Large twist saddle

Put \(a=\sigma/2-1\). The beta weight in (2), normalized by \(B(a,a)\), is concentrated at \(x=1/2\), with variance \(1/[4(2a+1)]\). For any compact \(K\) in the right half-plane and fixed \(J_*\),

\[
\begin{aligned}
&\int d\mu_\sigma(v)\int_0^1dx\,
[x(1-x)]^{a-1}S_{J_*}(2ux/v)\\
&\quad=B(a,a)
\left[
\int S_{J_*}(u/v)\,d\mu_\sigma(v)
+O_{K,J_*}\!\left(\frac{M_\sigma}{\sigma}\right)
\right],
\qquad u\in K.
\end{aligned}
\tag{3}
\]

The error is uniform in \(v\geq1\): the second derivative in \(x\) is bounded by a compact-dependent constant times \(v^{-J_*}\), and the beta distribution has mean \(1/2\). Kernel poles cannot meet the real parameter interval when \(u\) remains in \(K\).

Duplication and Stirling's formula give

\[
\begin{aligned}
K_\sigma B(a,a)
&=\frac{\pi2^{\sigma-1}}{\sigma-4}
\frac{\Gamma(\sigma/2-1)^2}{\Gamma(\sigma-2)}
\sin\pi\left(\frac\sigma2-3\right)\\
&=4\pi\sqrt{2\pi}\,
\sigma^{-3/2}\sin\pi\left(\frac\sigma2-3\right)
\left[1+O(\sigma^{-1})\right].
\end{aligned}
\tag{4}
\]

The factors \(2^\sigma\) and \(4^{-\sigma/2}\) cancel. Consequently,

\[
\begin{aligned}
H_\sigma(u)
=4\pi\sqrt{2\pi}\,\sigma^{-3/2}
\sin\pi\left(\frac\sigma2-3\right)u^{\sigma-3}
\left[
\int S_{J_*}(u/v)\,d\mu_\sigma(v)
+O_{K,J_*}\!\left(\frac{M_\sigma}{\sigma}\right)
\right].
\end{aligned}
\tag{5}
\]

In particular, if \(r=\max_{u\in K}|u|\), then for sufficiently large real \(\sigma\),

\[
\sup_{u\in K}|H_\sigma(u)|
\leq C_{K,J_*}\,M_\sigma\,\sigma^{-3/2}r^\sigma.
\tag{6}
\]

The compact excludes \(u=0\), so its \(u^{-3}\) factor is absorbed in the constant. Equation (6) does not divide by the sine and remains valid when that sine vanishes.

The exponential rate in this absolute operator bound cannot generally be improved. At the bounce \(u_b=(1+i)/2\), the kernel \(S_{J_*}(u_b/v)\) is nonzero for generic real \(v\geq1\). The beta saddle therefore retains the rate \(|u_b|^\sigma\) along nonresonant twists. Cancellation between signed measures or between different twists is additional information, not part of a total-variation bound.

## Common neighborhood criterion

For a complete high-spin sector with a fixed gap \(\sigma\geq4+\delta\), a sufficient condition for normal convergence on a compact \(K\) is

\[
\sum_\sigma M_\sigma\,\sigma^{-3/2}r^\sigma<\infty,
\qquad r=\max_{u\in K}|u|.
\tag{7}
\]

For a noninteger spectrum, this notation denotes the actual discrete sum over twists with multiplicity already included in \(M_\sigma\). Equivalently, let

\[
\mathcal M_n=\sum_{\sigma\in[n,n+1)}M_\sigma,
\qquad
\gamma=\limsup_{n\to\infty}\frac{\log\mathcal M_n}{n}.
\]

Then \(\gamma<-\log r\) implies (7). A bound at equality needs the polynomial factors and spectral counting to be retained; it is not automatic.

The translated upper Wightman tube obeys

\[
|u|<r_\epsilon:=\frac1{\sqrt2}+\epsilon.
\]

Hence a strict growth estimate

\[
\gamma<-\log r_\epsilon
\tag{8}
\]

would control the complete high-spin sector throughout that tube, assuming all representations and remaining sectors are justified. For some nonzero common width, the sufficient exponential threshold is

\[
\gamma<\frac12\log2\simeq0.3465735903.
\tag{9}
\]

For the full permitted width \(1/8\), it is

\[
\gamma<
-\log\left(\frac1{\sqrt2}+\frac18\right)
\simeq0.1837945036.
\tag{10}
\]

For the proposition's coupling tail, it suffices to have a shared strict exponent \(\gamma_\lambda\leq\gamma_*\) satisfying (8), while all amplitude constants and convergence bounds may depend on \(\lambda\). A threshold proved separately for each \(\lambda\), with its margin tending to zero, does not give a common tube.

These are sufficient absolute estimates for this representation. They are not necessary conditions for holomorphic continuation of the full correlator.

## Relation to the inversion discontinuity

The four-dimensional traced inversion formula from [the large-spin calculation](large-spin-thermal.md) is

\[
\mathcal A(h,J)=\frac1{2\pi}
\int_0^1d\bar z\,\bar z^{2-h}
\int_1^{1/\bar z}dv\,v^{2-h-J}
E(v,\bar z),
\qquad
E(v,\bar z)=\left(1-\frac{\bar z}{v}\right)
\operatorname{Disc}_{z}g_{\mathrm{tr}}(v,\bar z).
\tag{11}
\]

Its physical domain has \(v\geq1\), \(0<\bar z<1/v\). Suppose, as a stronger hypothesis, there is an exact expansion

\[
E(v,\bar z)=\sum_{p>-1}E_p(v)\bar z^p
\tag{12}
\]

whose residue extraction and \(v\)-integration can be interchanged with the necessary bounds. The associated fixed twist is \(\sigma=2p+6\), and its measure density is

\[
f_\sigma(v)=\frac1\pi v^{-p-1}E_p(v).
\tag{13}
\]

Thus the generating function of the measure densities is

\[
\boxed{
E(v,y^2/v)
=\pi v\sum_\sigma f_\sigma(v)y^{\sigma-6}.}
\tag{14}
\]

The norm condition (7) therefore concerns radial convergence of the discontinuity at fixed cut coordinate \(v\), with the weighted \(v\)-integrability in (1). It is stronger than pointwise existence of \(E\) on its original real domain.

If, for example, a power-lattice expansion of (14) is holomorphic with a controlled weighted \(L^1_v\) norm for \(|y|<R\), Cauchy estimates on smaller circles provide bounds on its coefficient norms with exponential rate \(R^{-\sigma}\). This would be enough when \(R>r_\epsilon\), subject to the remaining sectors. For a general noninteger spectrum or logarithmic expansion one instead needs a controlled Mellin-residue or generalized-power estimate; ordinary integer Taylor estimates cannot be used without justification.

Local Euclidean OPE bounds do not supply (14)'s norm bound. For real Euclidean angle, the thermal angular coordinate lies on its unit circle. Here the inversion cut has angular coordinate \(w=v/y\), outside that circle, and requires a discontinuity of the analytically continued function. Finiteness or analyticity of the complete signed discontinuity also does not directly bound the total variations of its separate twist coefficients. The local planar trace and its radial-angular bounds are additional inputs beyond the stipulated integrated physical-strip limit.

## Conditional sum as a second discontinuity

Under the stronger exact-expansion and domination assumptions in (12), the complete sector can be summed before integrating \(v\) and \(x\). Define

\[
w=\frac{4u^2x(1-x)}{v},
\qquad
P_E(v,w)=\sum_{p>-1}
\frac{\sin\pi p}{p+1}E_p(v)w^{p+1}.
\tag{15}
\]

The sum of the fixed-twist kernels, including the current factor \(1/3\), becomes

\[
\boxed{
R_{\mathrm{high}}(u)
=\frac{4u}{3}
\int_1^\infty dv\int_0^1dx\,
S_{J_*}(2ux/v)\,P_E(v,w).}
\tag{16}
\]

For branches fixed by continuation from positive \(w\), the primitive is

\[
P_E(v,w)
=\frac1{2i}
\int_0^w d\xi\,
\left[
E(v,e^{i\pi}\xi)-E(v,e^{-i\pi}\xi)
\right].
\tag{17}
\]

Equation (17) follows term by term from

\[
(e^{i\pi}\xi)^p-(e^{-i\pi}\xi)^p
=2i\sin(\pi p)\xi^p.
\]

It shows exactly which additional analytic object is required: a primitive of a second-sheet discontinuity in \(\bar z\), not just the real \(\operatorname{Disc}_z g_{\mathrm{tr}}\) used in (11).

For complex \(w\), the two evaluations in (17) are the continued branches specified from positive \(w\). They can lie at the same geometric \(\bar z\) point on different sheets. Replacing their difference by a discontinuity on an unrelated branch would change the result.

The required radial scale is favorable but not automatically controlled:

\[
|v\xi|\leq4|u|^2x(1-x)\leq|u|^2.
\tag{18}
\]

At the retarded bounce, the largest \(|v\xi|\) is \(1/2\). Throughout the permitted upper tube it is below \(r_\epsilon^2<1\). These values are inside the usual Euclidean radial radius, but the angular coordinates and sheets in (17) are different. Euclidean radial convergence at real angle cannot be substituted for holomorphy and domination on this continued cut domain.

A practical sufficient condition for (16) is that \(P_E(v,4u^2x(1-x)/v)\) be holomorphic in \(u\) on the proposed tube and admit an integrable majorant after multiplication by \(S_{J_*}(2ux/v)\), uniformly on its compact subsets. Unlike a statement about each family separately, this condition is on the complete discontinuity and automatically retains cancellations between twists. Establishing it for the physical trace would constitute substantial new analytic control.

The hypotheses behind (12) must not be hidden. In the exact inversion domain, \(v\leq1/\bar z\). Replacing this endpoint by infinity in residue extraction requires uniform control as \(\bar z\to0\) and \(v\to\infty\) together. A fixed-\(v\) expansion of \(E\) does not suffice. Moving twist trajectories and resummed anomalous dimensions can invalidate the simple fixed-power extraction precisely in this coupled limit.

## Why a direct full dimension interchange fails

One might try to avoid all twist-by-twist assumptions by inserting the complete inversion coefficient into a Mellin synthesis over \(h\), then summing spin and exchanging all integrals. The formal synthesis convention is

\[
R_{\mathrm{high}}(u)
\stackrel{\mathrm{formal}}=
\frac23
\sum_{\substack{J\geq J_*\\J\ {\rm even}}}
\int\frac{dh}{2\pi i}\,
\mathcal A(h,J)W_{J+2h,J}u^{J+2h-3}.
\tag{19}
\]

The factor two converts the pole residue in \(h\) to the one in \(\Delta\); a contour closing to the right gives the desired coefficient when the requisite arcs vanish. The inversion formula by itself does not guarantee the vertical decay or closing conditions in (19).

If one nevertheless inserts (11), uses the beta integral, and sums even spins, the prospective inner Mellin kernel is

\[
\int_{c-i\infty}^{c+i\infty}\frac{dk}{2\pi i}\,
\frac{-\sin\pi k}{k}
\left[\frac{4u^2x(1-x)}{v\bar z}\right]^k,
\qquad k=h-2,
\tag{20}
\]

with the remaining prefactor \(4u/3\), kernel \(S_{J_*}(2ux/v)\), and integration against \(E(v,\bar z)\) on \(v\geq1,\ 0<\bar z<1/v\).

For \(k=c+is\),

\[
|\sin\pi k|\asymp e^{\pi|s|}.
\]

The power in (20) contributes \(e^{-s\arg(4u^2)}\), since \(v,\bar z,x(1-x)\) are positive. For \(\operatorname{Re}u>0\), this does not compensate both tails of \(e^{\pi|s|}\). Therefore (20) is not an absolutely convergent ordinary kernel, and the proposed Fubini interchange with the real discontinuity integral is invalid.

Additional Mellin decay, a different contour, or a controlled deformation of the \(\bar z\) integration is required. The second-discontinuity representation (17) is the formal result of precisely such a continuation. This failure of the naive interchange is not a proof that the full correlator lacks continuation.

## Low spin and logarithmic sector

A common cutoff \(J_*\) omits only finitely many spin values, but each omitted spin can contain infinitely many scaling dimensions. In a complete response, the low-spin arc contribution is therefore not necessarily a finite sum of monomials. It needs its own radial continuation or spectral estimate.

For fixed \(J\) and large \(\Delta\), the scalar weight without its bounded sine behaves as

\[
I_{\Delta,J}
\sim2^{3/2}\pi^{3/2}(J+1)\Delta^{-3/2}.
\tag{21}
\]

There is no high-spin exponential cost in this sector. Nevertheless, the growth of its exact trace coefficients with dimension still controls its radius. A planar limit known only after spatial integration does not prove the required low-spin local-OPE bound.

The discussion above assumes a high-twist sector with \(\sigma>4\). Low-twist families and lightcone-supported terms must be retained separately unless a consistent distributional continuation includes them. There can be infinitely many spins in such a family; calling it a low-twist sector does not make it finite.

Logarithmic terms can be included in (17) without discarding their discontinuity. For example, a term \(\bar z^p(\log\bar z)^m\) is obtained by differentiating the complete \(p\)-dependent formula \(m\) times. At integer \(p\), the un-differentiated sine may vanish while a logarithmic derivative survives. A uniformly bounded finite logarithmic order changes compact constants and polynomial factors, not the exponential threshold (8). Unbounded logarithmic order or unbounded endpoint-distribution order requires additional estimates.

Finally, polynomial spin coefficients can be represented by finite endpoint derivatives of measures as in the fixed-twist note. If their derivative order grows with twist, the associated kernel derivative constants must be included in the complete norm. The measure variation \(M_\sigma\) alone does not control that more general situation.

## Remaining physical estimate

There are now two precise ways to control the complete high-spin sector:

* Prove the total measure bound (7), with a strict coupling-independent exponent sufficient for (8), while separately controlling low-spin and resonant sectors.
* Establish the complete continued-discontinuity representation (16)–(17), including its coupled endpoint limit and compact domination. This route can retain cancellations that an absolute family bound loses.

The [causal screening argument](thermal-angular.md) supplies finite-\(N\) current-sector angular analyticity and fixed-radius angular inversion. It does not alone prove the radial cut estimate (14), both monodromy branches in (17), or the uniform local control needed to take the planar limit. In particular, a transfer-matrix bound for \(\operatorname{Im}z>0,\operatorname{Im}\bar z<0\) controls one direct branch but cannot be substituted for the difference of differently continued branches in (17). These are the specific missing inputs for turning the single-family continuation into a result for the actual current.
