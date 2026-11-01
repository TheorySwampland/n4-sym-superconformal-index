# Energy and relative entropy do not bound the filtered cubic

This note gives an exact free-field obstruction to deriving the midpoint estimate from a bounded energy second moment or small relative entropy alone. The observable is the same vacuum-normalized cubic and the same exact midpoint filter as in [separated-midpoint.md](separated-midpoint.md). The states used below are gauge invariant and R-symmetry invariant, but they are deliberately not the canonical Gibbs states in the question. Consequently the result rejects a proposed inference; it is not a counterexample to the SYM midpoint bound or to problem 117.

## A neutral radial family

Fix one rank $N\geq3$, set the coupling to zero, and work on the unit three-sphere. Set the vacuum energy to zero. The lowest scalar harmonic consists of

\[
d=6(N^2-1)
\]

canonical oscillators $a_j$, each of frequency one. Write $x_j=a_j+a_j^\dagger$, so their vacuum coordinate distribution is the standard $d$-dimensional real Gaussian. The normalized radial states

\[
|K\rangle=c_K\left(\sum_{j=1}^d a_j^\dagger a_j^\dagger\right)^K|0\rangle,
\qquad K=0,1,2,\ldots,
\tag{1}
\]

have energy $2K$. All other scalar, gauge, and fermion modes remain in the vacuum. The contraction in (1) is invariant under color and SO(6), so these are physical Gauss singlets and R-symmetry singlets. Their coordinate probability distribution is radial. Also,

\[
\langle K|r^2|K\rangle=4K+d,
\qquad r^2=\sum_jx_j^2.
\tag{2}
\]

The lowest-mode part $P_3(x)$ of the normalized point cubic is a real, homogeneous, harmonic cubic. Harmonicity follows directly from its form as the real part of a holomorphic cubic in $X^1+iX^2$. Thus its tensor is trace free and no self-contraction remains. On the unit sphere the lowest-mode field coefficient is $1/(2\pi)$; together with the vacuum normalization in [separated-midpoint.md, Eq. (6)](separated-midpoint.md), this gives

\[
\mathbb E_{\rm Gauss}P_3(x)^2=1.
\tag{3}
\]

For a standard Gaussian, $\mathbb E r^6=d(d+2)(d+4)$. Radiality and homogeneity therefore give the exact angular identity

\[
\langle K|P_3(x)^2|K\rangle
=\frac{\langle K|r^6|K\rangle}{d(d+2)(d+4)}
\geq\frac{(4K+d)^3}{d(d+2)(d+4)}.
\tag{4}
\]

The inequality is scalar Jensen applied to the positive coordinate distribution of $|K\rangle$.

## The midpoint filter preserves the large occupation tail

Let $F_\beta=O_{f_\beta}$, where

\[
\widehat f_\beta(\omega)=\operatorname{sech}^{1/2}(\beta\omega/2).
\]

The positive quadratic form $A_\beta=F_\beta^\dagger F_\beta$ is the filtered norm; in its thermal expectation it equals the physical midpoint correlator. These statements can first be made with a finite spatial-mode regulator and unrestricted oscillator occupation, or with finite occupation projections followed by their form limit.

Project the output $F_\beta|K\rangle$ to the lowest-mode oscillator sector with all other modes in their vacuum. The result is exactly the filtered $P_3$. Its energy transfers are $\Delta E\in\{-3,-1,1,3\}$. Distinct transfer sectors are orthogonal. Each squared filter multiplier is at least $\operatorname{sech}(3\beta/2)$, so (4) proves

\[
\boxed{
\langle K|A_\beta|K\rangle
\geq b_{\beta,d}(4K+d)^3,
\qquad
b_{\beta,d}:=
\frac{\operatorname{sech}(3\beta/2)}{d(d+2)(d+4)}>0.
}
\tag{5}
\]

Higher spherical modes can only increase the full squared norm after this orthogonal projection. Thus the lower bound applies to the point-field filter, not merely to a replacement coarse oscillator observable.

## Small relative entropy with a divergent filtered norm

Let $\sigma_\beta=e^{-\beta H}/Z$ be the free canonical Gibbs state on the physical Hilbert space at this fixed rank and radius. Its partition function and every fixed energy moment are finite. For integers $K\geq2$, define

\[
\rho_K=(1-K^{-2})\sigma_\beta+K^{-2}|K\rangle\langle K|.
\tag{6}
\]

The states are stationary, gauge invariant, and R-symmetry invariant. They satisfy

\[
\operatorname{Tr}\rho_KH^2
\leq\operatorname{Tr}\sigma_\beta H^2+4.
\tag{7}
\]

Convexity of quantum relative entropy in its first argument gives

\[
\begin{aligned}
D(\rho_K\|\sigma_\beta)
&\leq K^{-2}D(|K\rangle\langle K|\|\sigma_\beta)\\
&=K^{-2}(2\beta K+\log Z)
\longrightarrow0.
\end{aligned}
\tag{8}
\]

Nevertheless, (5) implies

\[
\operatorname{Tr}\rho_KA_\beta
\geq K^{-2}b_{\beta,d}(4K+d)^3
\longrightarrow\infty.
\tag{9}
\]

The example works at one fixed rank. It therefore excludes an estimate depending only on a fixed bound for the second energy moment and a fixed upper bound for relative entropy, even before rank uniformity is considered. The failure concerns control of rare large occupations, not the ultraviolet existence of the physical midpoint. The free canonical midpoint itself is finite.

There is also a genuinely local version of the inference failure. Choose smooth compact time cutoffs $\chi_L$ tending to one with $0\leq\chi_L\leq1$, and replace $f_\beta$ by $f_\beta\chi_L$. Its Fourier transform converges uniformly to $\widehat f_\beta$, so for sufficiently large but fixed $L$ all four multipliers at $\Delta E=\pm1,\pm3$ are bounded away from zero. The same proof gives (5) with a different positive constant. This compactly time-smeared field is localized in a bounded region containing its time segment. Restriction to that local algebra can only decrease relative entropy, so its restricted states still satisfy (8), while the corresponding local filtered norm diverges as in (9). This corollary concerns the compact filter; the exact midpoint filter itself has noncompact time support.

## The required entropy exponential moment is infinite

The same states diagnose the exponential-moment obstacle in the standard entropy inequality. Since the $|K\rangle$ are orthogonal energy eigenstates, positivity and scalar spectral Jensen give, for every $t>0$,

\[
\begin{aligned}
\operatorname{Tr}\sigma_\beta e^{tA_\beta}
&\geq Z^{-1}\sum_{K\geq0}e^{-2\beta K}
\langle K|e^{tA_\beta}|K\rangle\\
&\geq Z^{-1}\sum_{K\geq0}
\exp\left[-2\beta K+t b_{\beta,d}(4K+d)^3\right]
=\infty.
\end{aligned}
\tag{10}
\]

The variational quantum version is equally obstructed. Without requiring a formal definition of an unbounded positive tilt, its variational free energy obeys

\[
\sup_\rho\{t\operatorname{Tr}\rho A_\beta-D(\rho\|\sigma_\beta)\}
\geq\sup_K\{t b_{\beta,d}(4K+d)^3-2\beta K-\log Z\}
=\infty.
\tag{11}
\]

Thus neither $\log\operatorname{Tr}\sigma_\beta e^{tA_\beta}$ nor the Gibbs-variational logarithm can provide a finite entropy-to-midpoint coefficient. This is the expected mismatch between a cubic observable squared and a Gaussian occupation tail, now realized by neutral states of the actual free cubic sector.

## What remains viable

The obstruction does not apply to a suitable high-moment estimate for the actual canonical state. Already the lowest-mode sector requires control beyond a second energy moment: (5) grows cubically with its occupation. At an ultraviolet regulator, the weighted eigenfunction estimate in [regulated-midpoint.md](regulated-midpoint.md) provides such a sixth coordinate moment from a third global energy moment, but its global-volume and continuum constants are not uniform. The local second moment in [local-moment-bound.md](local-moment-bound.md) cannot replace that missing estimate.

A stronger relative-entropy hypothesis can also exclude the rare occupation mixture. For every fixed $\alpha>1$, its commuting Rényi divergence from $\sigma_\beta$ has the lower bound

\[
D_\alpha(\rho_K\|\sigma_\beta)
\geq 2\beta K+\log Z-\frac{2\alpha}{\alpha-1}\log K,
\tag{12}
\]

obtained from the single $|K\rangle$ probability in the defining sum. This tends to infinity. Controlling a Rényi divergence with $\alpha>1$, together with high reference-state moments of $A_\beta$, is therefore a distinct route from ordinary relative entropy; it needs its own uniform SYM estimates. Thermal screening likewise supplies information different from a local moment bound. The rare-state construction gives no obstruction to proving those stronger statements for the prescribed canonical sequence.
