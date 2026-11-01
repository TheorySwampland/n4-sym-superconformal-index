# A conformal energy route to local high moments

The missing high-moment estimate in [entropy-to-moment.md](entropy-to-moment.md) can be reduced to the all-state energy-compression coefficient of the primary. This is not Gaussian hypercontractivity: it applies to any field satisfying the stated energy estimate. A compact Gevrey partition also removes the noncompact-support obstacle of the exact midpoint filter, provided a local Rényi estimate is available on one fixed double cone. These reductions do not establish the required energy coefficient or Rényi estimate for interacting SYM.

The later [free local Rényi theorem](free-local-renyi-upper.md) proves the needed $O(c)$ budget on a nonzero order interval for a continuum family of free conformal scalars. Together with the free cubic energy bound, it supplies an actual field-theory realization of both hypotheses below. Its Gaussian proof does not transfer automatically to interacting SYM.

## Conditional theorem

Work in the Minkowski vacuum representation, with positive Hamiltonian $H$, vacuum $\Omega$, and $P(E)=\mathbf1_{[0,E]}(H)$. Let $O$ be a Hermitian scalar point field interpreted as a quadratic form. Suppose its bounded energy compressions obey

\[
\|P(E)OP(E)\|\leq K E^\Delta,\qquad E>0.
\tag{1}
\]

Take real time test functions $g$ with the derivative estimate

\[
\|g^{(m)}\|_1\leq A B^m(m!)^s,
\qquad m=0,1,\ldots,
\qquad s\geq1.
\tag{2}
\]

Here $B,s$ are fixed. The conclusion is that, with $C=C(B,s,\Delta)$ independent of the Hilbert-space multiplicity and of $K,A,n$,

\[
\boxed{
\|O_g^n\Omega\|\leq (CAK)^n n^{s\Delta n},
\qquad
\bigl\langle |O_g|^{2n}\bigr\rangle_\Omega^{1/n}
\leq C^2A^2K^2n^{2s\Delta}.
}
\tag{3}
\]

The first inequality concerns the iterated Wightman-field domain, or its limit from the energy cutoffs used below. To identify it with the displayed spectral moment, assume a self-adjoint smeared-field representative agreeing with those products on $\Omega$. For local applications, its affiliation to the algebra of a double cone containing the time support is also required. Alternatively every inequality can be applied to a field regulator with these properties and passed to a limit if the corresponding local states, moments, and Rényi bounds converge. These domain and locality requirements are additional hypotheses, not consequences of the selected problem's thermal two-point input alone.

Conformal covariance gives (1) with $\Delta=3$ and $K=\|P(1)OP(1)\|$ whenever this norm is finite, as derived in [phase-space-bound.md](phase-space-bound.md). Thus (3) gives a $n^{6s}$ bound for the squared dimension-three field. It leaves the rank dependence of $K$ explicit.

## Energy-transfer estimate

Let $P_j=\mathbf1_{[j,j+1)}(H)$ for integers $j\geq0$. From (1),

\[
\|P_iOP_j\|\leq K(1+\max(i,j))^\Delta.
\tag{4}
\]

Write $T_{ij}=P_iO_gP_j$. If $i\geq j+2$, the spectra on the two sides are separated by $d=i-j-1>0$. On this rectangular operator space the derivation $\mathcal L(X)=H_iX-XH_j$ has inverse

\[
\mathcal L^{-1}(X)=\int_0^\infty e^{-uH_i}Xe^{uH_j}\,du,
\qquad \|\mathcal L^{-1}\|\leq d^{-1}.
\]

Integration by parts in the time-smearing gives $\|\mathcal L^m(T_{ij})\|\leq\|g^{(m)}\|_1\|P_iOP_j\|$. Consequently

\[
\|T_{ij}\|\leq AK(1+\max(i,j))^\Delta
\inf_{m\geq0}\frac{B^m(m!)^s}{d^m}.
\tag{5}
\]

For the reverse ordering use the negative derivation. Adjacent blocks use $m=0$. Optimizing the integer $m$ in (5), for example by $m\asymp d^{1/s}$ and $m!\leq m^m$, proves that constants $C_0,a>0$ depending only on $B,s$ satisfy

\[
\boxed{
\|P_iO_gP_j\|\leq C_0AK(1+\max(i,j))^\Delta
 e^{-a|i-j|^{1/s}}.
}
\tag{6}
\]

This proves an operator norm estimate for whole spectral blocks. It does not substitute the supremum of a scalar Fourier multiplier for an operator multiplier norm.

## Iteration without state counting

Put $\alpha=1/s\in(0,1]$. Start a block path at $j_0=0$ and let $\ell_r=j_r-j_{r-1}$, $S=\sum_{r=1}^n|\ell_r|$. Every intermediate energy label obeys $j_r\leq S$. The product of the bounds (6) along the path is therefore at most

\[
(C_0AK)^n(1+S)^{n\Delta}
\exp\!\left[-a\sum_{r=1}^n|\ell_r|^\alpha\right].
\]

Since $S^\alpha\leq\sum_r|\ell_r|^\alpha$, split the exponential into two halves and use

\[
\sup_{S\geq0}(1+S)^{n\Delta}e^{-aS^\alpha/2}
\leq C_1^n n^{n\Delta/\alpha}.
\tag{7}
\]

This follows by maximizing $y^{n\Delta/\alpha}e^{-ay/2}$ with $y=S^\alpha$, absorbing the small-$S$ part into $C_1^n$. The remaining sum over paths is bounded by

\[
\sum_{\ell_1,\ldots,\ell_n\in\mathbb Z}
\exp\!\left[-\frac a2\sum_{r=1}^n|\ell_r|^\alpha\right]
=\left(\sum_{\ell\in\mathbb Z}e^{-a|\ell|^\alpha/2}\right)^n.
\tag{8}
\]

Applying the triangle inequality after summing the block paths proves the first part of (3), initially with a finite energy cutoff. The summable majorant supplies the vacuum-product limit. There is no dimension or degeneracy factor: every block was bounded in operator norm before the path sum.

## The exact midpoint filter

For the kernel in [separated-midpoint.md](separated-midpoint.md),

\[
f_\beta(t)=\frac{\Gamma(1/4+it/\beta)\Gamma(1/4-it/\beta)}{\sqrt2\,\pi^{3/2}\beta},
\qquad
\widehat f_\beta(\omega)=\operatorname{sech}^{1/2}(\beta\omega/2),
\]

holomorphy holds in $|\operatorname{Im}t|<\beta/4$. Cauchy estimates on a narrower strip and the gamma-function large-real-time decay give

\[
\|f_\beta^{(m)}\|_1\leq A_\beta B_\beta^m m!.
\]

Thus $s=1$ in (3), and, for a dimension-three primary satisfying (1),

\[
\boxed{
\bigl\langle |O_{f_\beta}|^{2n}\bigr\rangle_\Omega^{1/n}
\leq C_\beta K^2n^6.
}
\tag{9}
\]

The vacuum is not a faithful reference on the global observable algebra, so (9) alone does not compare a thermal state to it. It is nevertheless a genuine high-moment theorem for the exact quantum time filter under an energy-bound hypothesis; the smearing is not replaced by a commuting Gaussian cubic.

## A local partition of the filter

Choose any fixed $s>1$. There exists a nonnegative compactly supported Gevrey partition of unity $\chi_j(t)=\chi(t-jT)$ with $\sum_{j\in\mathbb Z}\chi_j(t)=1$, fixed support width, and derivatives bounded by $B^m(m!)^s$. One construction begins with a Gevrey bump and divides its translates by their strictly positive periodic sum. Set

\[
g_j(t)=f_\beta(t)\chi_j(t),\qquad
O_{f_\beta}=\sum_{j\in\mathbb Z}O_{g_j}.
\tag{10}
\]

After translating the center $jT$ to zero, the functions $g_j$ are supported on one fixed interval and obey

\[
\|g_j^{(m)}\|_1\leq A e^{-\kappa|j|}B_1^m(m!)^s,
\tag{11}
\]

with fixed $A,\kappa,B_1>0$. The estimate follows from the uniform narrower-strip bounds for $f_\beta$ and the Leibniz rule; $s>1$ absorbs the analytic derivative factorials. Choose a fixed double cone $B$ containing the worldline interval in its interior. Every translated $O_{g_j}$ is then affiliated to the same local algebra $\mathcal A(B)$, subject to the domain hypothesis above.

Let $\omega$ and $\rho$ be the vacuum and time-translation-invariant thermal states restricted to $\mathcal A(B)$. Suppose for an integer $n>1$,

\[
\widetilde D_{n/(n-1)}(\rho\Vert\omega)\leq D_n.
\tag{12}
\]

The weighted Hölder/Araki–Lieb–Thirring estimate in [entropy-to-moment.md](entropy-to-moment.md), applied to $A_j=O_{g_j}^2$, gives

\[
\rho(O_{g_j}^2)^{1/2}
\leq e^{D_n/(2n)}\,\omega(|O_{g_j}|^{2n})^{1/(2n)}
\leq CAK e^{-\kappa|j|}e^{D_n/(2n)}n^{3s}.
\tag{13}
\]

Time translation preserves both states, so the same local divergence applies to every translated piece. The thermal GNS norm satisfies the triangle inequality. Therefore the sum in (10) converges in that norm and

\[
\boxed{
G_\beta(\beta/2)=\rho(O_{f_\beta}^2)
\leq C_{\beta,T,s}K^2 e^{D_n/n}n^{6s}.
}
\tag{14}
\]

Identification with the original filtered field follows from the partition identity in the field distribution, or from the convergent regulated limits. The original midpoint identity remains exact. No prior thermal norm estimate on the discarded time tail is used: (13) proves summability of the entire tail.

If, along the chosen SYM sequence,

\[
K_N\leq K_0c_N^a,
\qquad
\widetilde D_{1+c_N^{-\kappa}}(\rho_{N,B}\Vert\omega_{N,B})
\leq D_0c_N^\kappa,
\tag{15}
\]

then choose $n=\lceil1+c_N^\kappa\rceil$. Monotonicity of sandwiched Rényi divergence ensures (12), and (14) gives

\[
\boxed{G_{N,\beta}(\beta/2)\leq C c_N^{2a+6s\kappa}.}
\tag{16}
\]

Constants may depend on fixed $\beta,T,s$; conformal rescaling removes $\beta$ after inserting the expected $\beta^6$. Any one fixed $s>1$ suffices. This is a conditional local-to-midpoint theorem, not a bound for the continued bounce endpoint; the branch-sensitive continuation input remains separate.

## What exact CFT structure supplies

The free massless scalar benchmark satisfies (1) with a rank-independent coefficient. The proof of [separated-midpoint.md](separated-midpoint.md), equation (8), works directly in Minkowski space as well: the one-particle integral is

\[
\|g_E/\sqrt\omega\|^2
=\int_{|\mathbf k|\leq E}\frac{d^3\mathbf k}{(2\pi)^3\,2|\mathbf k|^2}
=\frac{E}{4\pi^2}.
\]

For a vacuum-normalized real Wick cubic, the same eight creation/annihilation terms give $K\leq8/\sqrt6$, independently of species. Thus (3), (9), and the compactly supported version are actual four-dimensional free-CFT quantum moment bounds. They go beyond treating the field as a commuting cubic Gaussian variable.

For interacting SYM, [protected-sector-energy.md](protected-sector-energy.md) gives a rank-independent constant after compressing both sides to protected conformal families. Such compression cannot bound $K_N$ for the full operator. Repeated products in (3) sample arbitrary intermediate families; the one-dimensional energy-label sum does not remove the norm of those omitted blocks.

Vacuum four-point crossing positivity controls the OPE-weighted state created by two selected insertions. The all-state norm (1) instead takes a supremum over arbitrary normalized energy-bounded bra and ket states, or equivalently over mixed three-point data involving arbitrary external families. A four-point bound for $O_N$ does not by itself produce that supremum. No claimed impossibility theorem for deriving it from the complete CFT axioms is intended here.

The standard phase-space literature makes polynomial energy bounds additional hypotheses: [Bostelmann, arXiv:math-ph/0502004v3, section II, equations (2)–(3)](https://arxiv.org/html/math-ph/0502004v3#S2) starts with precisely such energy-damped fields. Neither that theorem nor the protected two-point normalization supplies an $N$-uniform all-state coefficient for the specified SYM trajectory.

The exact quantum filter also has a useful lower-bound benchmark: [free-filter-moment.md](free-filter-moment.md) proves $\langle O_f^{2p}\rangle^{1/p}\geq c p^4$ for one normalized real free conformal cubic. Thus the commuting Gaussian cubic's $p^3$ exponent cannot be transferred directly, even though the $p^6$ upper bound above remains valid. This lower bound is not asserted for arbitrary species tensors or the SYM chiral cubic.

The remaining concrete tasks are therefore the two estimates in (15). The local partition proves that the exact filter's infinite time support is not a third independent obstruction once those estimates hold. The local Rényi requirement must still include a quantitative interval above one; finite ordinary relative entropy or finite ball modular-energy excess does not provide it, as the same-theory four-dimensional free-CFT example in [local-modular-renyi.md](local-modular-renyi.md) shows.
