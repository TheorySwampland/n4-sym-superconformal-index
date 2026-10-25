# Conformal-center coordinate and an actual collective cycle

Date: 2026-10-25. The complete unitary eigenvalue integral has an exact global decomposition into a conformal center $a\in\mathbb D$ and a centered shape satisfying $\sum_jw_j=0$. The centering Jacobian is explicit. Complexifying the center and its conjugate then gives a genuine compactly supported deformation of the original full integration cycle that rotates both first-Fourier directions at the clock. Every higher-mode interaction, the transition region, and the outer center domain remain in the formula.

This constructs a nonlinear collective coordinate and its actual transported cycle. It does not estimate the macroscopic remainder or assign a global steepest-descent incidence to the clock. The entry was reread in full. The new measure identity and cycle construction await separate review; no numerical worker or independent review was used.

## Global center and centered shape

Let $N\ge3$ and write the probability CUE eigenvalue measure as

$$
d\mu_N(z)=\frac1{N!}\prod_{i<j}(1-z_i/z_j)(1-z_j/z_i)
\prod_{j=1}^N\frac{dz_j}{2\pi iz_j},\qquad |z_j|=1.
\tag{1}
$$

For almost every labeled configuration there is a unique $a\in\mathbb D$ for which

$$
w_j=\frac{z_j-a}{1-\overline a z_j},\qquad
\boxed{\sum_jw_j=0.}
\tag{2}
$$

This is the conformal barycenter of the equal-atom measure. Existence and uniqueness hold when no atom has mass at least one half; distinct configurations with $N\ge3$ satisfy that condition. The relevant theorem and hyperbolic convex potential are recorded in [Cantarella--Schumacher, Section 5 and Theorem 5.9](https://arxiv.org/pdf/2004.03958). The exceptional collision configurations have zero CUE measure.

In the present disk coordinate the potential can be written, up to an irrelevant constant, as

$$
\Psi_z(a)=\sum_j\log|z_j-a|^2-N\log(1-|a|^2).
\tag{3}
$$

Its critical equation is (2). For a stable finite atomic measure, properness at the disk boundary and strict hyperbolic convexity give its unique minimum. The inverse coordinate is

$$
z_j=M_{a,\overline a}(w_j),\qquad
M_{a,b}(w)=\frac{w+a}{1+bw}.
\tag{4}
$$

Thus this is a full-dimensional change of variables, rather than a restriction to a family of eigenvalue configurations. The centered shape has $N-2$ real dimensions, including common rotation; the center supplies the other two.

## Centering Jacobian

For fixed $z$, set $F_z(a)=\sum_j(z_j-a)/(1-\overline a z_j)$. At a zero, with $P_2(w)=\sum_jw_j^2$,

$$
\partial_aF_z=-\frac{N}{1-|a|^2},\qquad
\partial_{\overline a}F_z=\frac{P_2(w)}{1-|a|^2}.
$$

The real determinant is therefore

$$
\boxed{
\det_{\mathbb R}DF_z(a)
=\frac{N^2-|P_2(w)|^2}{(1-|a|^2)^2}>0
}
\tag{5}
$$

on the regular centered locus. Equality in $|P_2|\le N$ would put every $w_j$ at two antipodal points; centering then requires equal populations. This is an exceptional collision locus, not a second generic root of (2).

Uniqueness and (5) give the exact delta identity

$$
1=\int_{\mathbb D}d^2a\,
\frac{N^2-|P_2(w)|^2}{(1-|a|^2)^2}
\delta^{(2)}\!\left(\sum_jw_j\right),
\quad w=M_{a,\overline a}^{-1}(z).
\tag{6}
$$

Here $d^2a=d(\operatorname{Re}a)d(\operatorname{Im}a)$ and $\delta^{(2)}$ is normalized for ordinary Lebesgue measure. No factor of $\pi$ is hidden in (6).

For fixed $a$, the full Haar pullback is

$$
\boxed{
d\mu_N(M_{a,\overline a}w)
=(1-|a|^2)^{N^2}
\prod_j|1+\overline a w_j|^{-2N}\,d\mu_N(w).
}
\tag{7}
$$

For example,
$M(w_i)-M(w_j)=(1-|a|^2)(w_i-w_j)/[(1+\overline a w_i)(1+\overline a w_j)]$; multiplying the pair factors and the $N$ angular Jacobians proves (7).

Define the positive centered-shape measure on the regular locus by

$$
d\sigma_N(w)=
\bigl(N^2-P_2(w)P_{-2}(w)\bigr)
\delta^{(2)}(P_1(w))\,d\mu_N(w).
\tag{8}
$$

The delta factor is interpreted by the coarea formula. Exceptional balanced antipodal configurations may be removed and recovered by the nonnegative limiting identity (6). The resulting measure is finite: insert $G=1$ below and restrict $a$ to any sufficiently small disk, where the remaining positive factors have a uniform positive lower bound.

Combining (6)--(8) proves, for every integrable symmetric observable $G$,

$$
\boxed{
\mathbb E_{\mu_N}G(z)
=\int_{\mathbb D}d^2a\,(1-|a|^2)^{N^2-2}
\int_{P_1(w)=0}
\frac{G(M_{a,\overline a}w)}
{\prod_j|1+\overline a w_j|^{2N}}\,d\sigma_N(w).
}
\tag{9}
$$

The centered measure is not assigned mass one. Equation (9), with its displayed normalization, is the full identity.

## Stable-bath norm on the centered shape

The exact decomposition also gives a growing-rank norm for the centered-shape measure. Let $0\le b_m<1$, $m\ge2$, with $B=\sum_{m\ge2}b_m<\infty$, and put

$$
C_b=\prod_{m\ge2}(1-b_m)^{-1},\qquad
S_b(w)=\sum_{m\ge2}\frac{b_m}{m}|P_m(w)|^2.
$$

Then

$$
\boxed{
\int e^{S_b(w)}\,d\sigma_N(w)
\le\frac4\pi e^{2+3B}N^4C_b.
}
\tag{9a}
$$

To prove this, apply (9) to $G=e^{S_b}$ and restrict its positive center integral to $|a|\le1/(2N^2)$. On the physical disk automorphism,

$$
|M_{a,\overline a}(w)-w|\le\frac{2|a|}{1-|a|},\qquad
|S_b(M_{a,\overline a}w)-S_b(w)|
\le\frac{4N^2|a|}{1-|a|}B\le3B.
$$

The remaining positive weight in (9) is at least

$$
\left(\frac{1-|a|}{1+|a|}\right)^{N^2}
\ge e^{-2}.
$$

The center disk has area $\pi/(4N^4)$. Finally, the CUE balanced-moment inequality gives $\mathbb E_{\mu_N}e^{S_b}\le C_b$. These facts prove (9a), including its normalization. In particular, $\sigma_N$ is finite with an explicit polynomial bound.

A linear-probe version is available. Suppose $T=\sum_{m\ge2}m|t_m|<\infty$, and define

$$
G_{b,t}(w)=\exp\left[S_b(w)+2\operatorname{Re}\sum_{m\ge2}t_mP_m(w)\right].
$$

Then

$$
\boxed{
\int G_{b,t}(w)\,d\sigma_N(w)
\le\frac4\pi e^{5+3B}N^4\left(1+\frac TN\right)^2
C_b\exp\left[\sum_{m\ge2}\frac{m|t_m|^2}{1-b_m}\right].
}
\tag{9b}
$$

The same proof uses the center radius $[2N^2(1+T/N)]^{-1}$. The change in the linear source is at most three on this disk, while the previous two bounds are unchanged. The uncentered Gaussian estimate used here is

$$
\mathbb E_{\mu_N}G_{b,t}
\le C_b\exp\left[\sum_{m\ge2}\frac{m|t_m|^2}{1-b_m}\right].
$$

For completeness, Schur orthogonality gives the finite-rank single-trace inequality
$\mathbb E\exp[2\operatorname{Re}\sum t_mP_m]\le\exp[\sum m|t_m|^2]$: the Haar expectation is the sum of $|s_\lambda|^2$ over $\ell(\lambda)\le N$, bounded by the full Cauchy sum. Averaging this inequality over independent positive Gaussian sources of variances $b_m/m$ proves the displayed bath estimate. Finite truncation and convergence of the stated sums justify its infinite-mode form.

Thus stable higher-mode sources and linear probes retain their Gaussian pressure bound on the centered shape with only a polynomial normalization loss. Equations (9a)--(9b) do not assert that the physical transformed interaction (13) already satisfies a particular stable majorant; constructing such a majorant on the needed center region remains a separate estimate.

## Full physical insertion

Keep the complete physical pair weight $W$ and let $H(x)=(1-x)(1-x^{-1})$. On the original circle,

$$
G_{\mathrm{full}}(z)
=\exp\left[\sum_{m\ge1}\frac{f_m}{m}P_m(z)P_{-m}(z)\right]
=\mathcal C^N\prod_{i<j}\frac{W(z_i/z_j)}{H(z_i/z_j)}.
\tag{10}
$$

The product on the right defines the required holomorphic continuation. It retains every physical vector and chiral factor; it is used when a Fourier series ceases to converge. The physical index is $\mathcal I_N=\mathcal C^{-1}\mathbb E_{\mu_N}G_{\mathrm{full}}$.

The actual first-mode Bessel response is covered as well. Put

$$
D=\exp\sum_{m\ge2}\frac{f_m}{m},\qquad
W_b(x)=W(x)e^{-f_1(x+x^{-1})},\qquad Q(z)=P_1(z)P_{-1}(z).
$$

Then take

$$
G_s(z)=D^N\prod_{i<j}\frac{W_b(z_i/z_j)}{H(z_i/z_j)}
I_0(2\sqrt{sQ(z)}).
\tag{11}
$$

The Bessel power series is entire in $sQ$. It is not replaced by an expression involving $|P_1|$ after the contour has moved. Substituting (11) into (9) gives the complete $B_N(s)$.

For the actual signed Laplace tail on $\phi=5\pi/6$, one can replace the Bessel factor in (11) by the entire function

$$
K_R(Q)=\frac{e^{i\phi}}{f_1}\int_R^\infty
e^{-e^{i\phi}t/f_1}I_0(2\sqrt{e^{i\phi}tQ})\,dt.
\tag{12}
$$

Since $\operatorname{Re}(e^{i\phi}/f_1)>0$, this integral is locally uniformly convergent in $Q$. This gives the actual $\mathcal T_N(R)$, with the same global center coordinate. The finite-rank interchange and transport of (12) are also established in [the common-contour construction](one-nome-common-contour-transport-44.md).

## Holomorphic center form

Complexify $a$ and $\overline a$ as independent variables $a,b$, and define for each centered shape

$$
\Phi_G(a,b;w)=
(1-ab)^{N^2-2}
\prod_j(1+bw_j)^{-N}(1+a/w_j)^{-N}
G(M_{a,b}w).
\tag{13}
$$

The original real center disk is the two-cycle $\Delta=\{(a,b):b=\overline a,\ |a|<1\}$, with

$$
d^2a=-\frac{da\wedge db}{2i}.
\tag{14}
$$

For the physical nome path, the first chiral pair poles are at relative logarithmic radius $\theta$. If $|a|,|b|\le R<1$, then for every $|w|=1$,

$$
\frac{1-R}{1+R}\le|M_{a,b}(w)|\le\frac{1+R}{1-R}.
$$

Every pair ratio consequently satisfies

$$
\left|\log|z_i/z_j|\right|\le4\operatorname{arctanh}R.
$$

Thus the sufficient condition

$$
\boxed{R<\tanh(\theta/4)}
\tag{15}
$$

makes (13) holomorphic throughout the relevant closed bidisk for all the physical insertions (10)--(12). The ratios $W/H$ and $W_b/H$ are regular at coincidence; their vector zeros elsewhere remain ordinary zeros. No logarithm of those factors is used in the cycle proof.

## An actual rotation with its transition retained

Choose a smooth real function $\psi(r)$ that is constant near $r=0$ and vanishes for $r\ge R$, with $R$ as in (15). Replace the physical center disk by

$$
\boxed{
a=e^{i\psi(r)}r e^{i\varphi},\qquad
b=e^{i\psi(r)}r e^{-i\varphi},
\quad0\le r<1,\quad0\le\varphi<2\pi.
}
\tag{16}
$$

The homotopy $\psi\mapsto t\psi$, $0\le t\le1$, is compactly supported in the holomorphic bidisk. It matches the original disk near its outer boundary. Stokes' theorem for the holomorphic two-form $-\Phi_G,da\wedge db/(2i)$ therefore proves equality of the original and deformed integrals for each regular centered shape. Finiteness of $\sigma_N$ and the compact pole-free region permit integration over the shape.

The pulled-back center measure is exactly

$$
\boxed{
-\frac{da\wedge db}{2i}
=r e^{2i\psi(r)}\bigl(1+i r\psi'(r)\bigr)\,dr\,d\varphi.
}
\tag{17}
$$

Equations (9), (13), and (16)--(17) are an explicit transported representation of the full index, the complete Bessel response, or its signed tail. The transition where $\psi'$ is nonzero is part of this formula. The region $r\ge R$ is also retained exactly. There is no discarded cylindrical side current, since the deformation returns to the original cycle before reaching its boundary.

## The two clock directions in this coordinate

At $w_j=e^{2\pi ij/N}$ and $a=b=0$, the infinitesimal displacement is

$$
\delta z_j=a-bw_j^2,
\qquad
\delta\theta_j=-i(a w_j^{-1}-b w_j).
\tag{18}
$$

These are exactly the two real first-Fourier directions on the original center disk $b=\overline a$. Thus (16) restores and moves both directions; they have not been removed by the centered-shape condition.

Let $a_{N,1}$ denote the exact physical clock stiffness from [batch 41](one-nome-clock-hessian-41.md), so its pair-action Hessian eigenvalue is $-4\pi^2a_{N,1}$. The complete center integrand (13) with (10), at this fixed clock shape, has quadratic term

$$
\log\Phi_{G_{\mathrm{full}}}(a,b;w)
=\mathrm{constant}-Q_Nab+O((|a|+|b|)^3),
\qquad
\boxed{Q_N=Na_{N,1}+N-2.}
\tag{19}
$$

The pair action contributes $-Na_{N,1}ab$, the angular Jacobian contributes $-Nab$, and the centering Jacobian contributes $+2ab$. This accounts for the exact finite-rank measure rather than using the pair Hessian alone.

The existing tail estimate gives

$$
\frac{Q_N}{N^2}=1-f_1+R_N-\frac2{N^2},\qquad
|R_N|\le2T_{\lceil N/2\rceil}.
\tag{20}
$$

At $\theta=1.3$, choose the inner rotation

$$
\psi(0)=-\frac12\arg(1-f_1).
$$

For every $N\ge256$, the certified inequalities $\operatorname{Im}f_1>6.48$ and $2T_{128}<0.215$ imply

$$
\boxed{
\operatorname{Re}\bigl(e^{2i\psi(0)}Q_N\bigr)>6.26N^2.
}
\tag{21}
$$

Consequently the actual transported center cycle has a strictly decreasing quadratic real exponent at the clock in both formerly unstable directions. The homotopy retains all other shape coordinates and the full physical source.

## Remaining global estimate

The new information is global coordinate and cycle data: a unique center on the full-measure original configuration space, its exact positive centering Jacobian, a finite centered-shape measure, and a compact pole-free rotation with explicit transition weight. It also applies directly to the signed tail through (12).

Equation (21) is local. It does not control the transitioned center annulus, the outer disk $r\ge R$, or the complete shape integral there. Those regions may carry the nonuniform contribution left by the exponentially accurate central-field expansion. Nor does a locally decreasing tangent determine the global intersection number with a steepest-descent cycle. Estimating these retained regions, or assembling their actual cycle intersections, remains necessary for the physical macroscopic-tail conclusion.
