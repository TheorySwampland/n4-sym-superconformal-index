# Dilation by a longitudinal momentum test

## Result

For the exact point of [#117](../input/problem.md) the independent fluctuation estimate on the cutoff dilation charge in [source (8)](source.md) can be eliminated. The price is a low-energy response of the same source and the enthalpy density. All statements here concern the flat thermal state at each fixed rank, with $\beta=1$. They use neither a hydrodynamic approximation nor a finite-volume interchange.

Write $e=T^{00}$, $q_i=T^{0i}$, $\varepsilon=\langle e\rangle$, $\langle T^{ij}\rangle=p\delta_{ij}$, $w=\varepsilon+p=4\varepsilon/3$. Assume the usual local stress tensor, its translation, boost and dilation Ward actions on the indicated fields, conservation, microcausality, and tempered translation-covariant KMS two-point distributions with positive matrix spectral measures. These are physical inputs beyond the one-variable assumptions in the question. There is no equal-time product of two stress tensors in the argument. No static susceptibility, pressure derivative, spatial screening or large-distance clustering assumption is needed.

For a Hermitian compact spacetime test $Y$ let $Y(t,\mathbf x)$ denote its translate. The mean dilation response $d(Y)$ is the expectation of $i[D,Y]$ in the local Ward sense, where $D$ generates dilations with the convention of [source (7)](source.md). It is unchanged by translating the test. We also allow a finite list of Hermitian tests with the squared responses added, in particular the real and imaginary parts of $Y_L(W)$ in [source (3)](source.md).

Choose any real smooth unit-integral $g$ compactly supported inside
$$
 |t|+|\mathbf x|<1,\qquad
 g_\Lambda(t,\mathbf x)=\Lambda^{-4}g(t/\Lambda,\mathbf x/\Lambda),
 \quad Y_\Lambda=\int g_\Lambda(t,\mathbf x)Y(t,\mathbf x)\,dt\,d^3x.
$$
Write the spectral measure of $Y$ with convention
$$
 \langle Y(t,\mathbf x)Y\rangle=
 \int e^{-i\omega t+i\mathbf k\cdot\mathbf x}\,d\mu_Y(\omega,\mathbf k).
$$
Use the same Fourier phase for tests. Put
$$
 \mathcal J_{\Lambda,g}(Y)=
 \Lambda^5\int \omega(1-e^{-\omega})|\widehat g(\Lambda\omega,\Lambda\mathbf k)|^2
                  \,d\mu_Y(\omega,\mathbf k)
 =\Lambda^5\langle i[\dot Y_\Lambda,Y_\Lambda]\rangle\ge0 .
 \tag{1}
$$
Here $\dot Y_\Lambda$ differentiates translation of the whole smeared test. For a complex source sum (1) over its two Hermitian parts. Then
$$
 \boxed{\displaystyle
 |d(Y)|^2\ \le\ \frac{4\pi}{5}\,w\,\liminf_{\Lambda\to\infty}
                 \mathcal J_{\Lambda,g}(Y).}
 \tag{2}
$$
The constant is optimal for this geometry, including in a conformal thermal state with positive enthalpy. If $w=0$, the inequality with a finite right-hand seminorm gives zero. We state the applications below for $w>0$.

The factor $\omega(1-e^{-\omega})$ suppresses near-static weight quadratically and kills all exactly static pieces, including disconnected contributions. The limit probes only an arbitrarily small neighborhood of zero in energy and momentum. Indeed outside any fixed such neighborhood the rapid decay of $\widehat g$ beats every power of $\Lambda$ against the fixed tempered measures, using detailed balance on the negative axis. This statement is at fixed $N,L$.

## Longitudinal sum rule

Use a real compact smooth time mollifier $a$ with $\int a=1$, $\widetilde a(t)=a(-t)$ and $A=a*\widetilde a$. Define the spatial Fourier transform of the smeared commutator
$$
 C_i(\mathbf k)=\int dt\,d^3x\,A(t)e^{-i\mathbf k\cdot\mathbf x}
       \langle [q_i(t,\mathbf x),e(0)]\rangle .
 \tag{3}
$$
This is the Fourier transform of a compactly supported spatial distribution by causality. In particular it is entire and has polynomial growth on real momenta. Rotations and the boost Ward identity give
$$
 C_i(\mathbf k)=k_i S_a(\mathbf k),\qquad S_a(0)=w.
 \tag{4}
$$
To see the coefficient, the spatial first moment of the commutator at each time, in the distributional sense, is
$$
 \int d^3x\, x_j\langle[q_i(t,\mathbf x),e(0)]\rangle
 =\left\langle\left[\int d^3y\, y_j e(0,\mathbf y), q_i(t,\mathbf0)\right]\right\rangle
 =i(\varepsilon+p)\delta_{ij}.
$$
The first equality uses translations and reversal of commutator order. In the second equality the integrated field is the boost charge at zero time up to sign. The orbital derivative has zero expectation and the two transformed indices of $T^{0i}$ supply $\varepsilon$ and $p$. The sign corresponds to $\partial_t e+\partial_i q_i=0$ and the indicated Fourier convention. Equivalently smear both insertions in time against $a$ and translate the boost to the time of its insertion. The extra momentum charge has vanishing commutator expectation by homogeneity. In either version every charge integral is needed only on a bounded causal support. Differentiating (3) at zero yields (4). The scalar $S_a$ is regular at zero because the analytic rotationally covariant vector is radial and odd.

Define the punctured positive Bogoliubov form of a test $B$ by
$$
 \mathcal I(B)=\int_{\omega\ne0} \frac{1-e^{-\omega}}{\omega}\,d\mu_B .
$$
For the unsmeared momentum-density matrix, define its spatial measure after time filtering by
$$
 d\Sigma_{ij}(\mathbf k)=
 \int_{\omega\ne0}\frac{1-e^{-\omega}}{\omega}
           |\widehat a(\omega)|^2\,d\mu_{q_i q_j}(\omega,\mathbf k).
$$
KMS and conservation give the exact distributional identity
$$
 k_j d\Sigma_{ij}(\mathbf k)
   = C_i(\mathbf k)\frac{d^3k}{(2\pi)^3}.
 \tag{5}
$$
Indeed, the conserved operator in the second slot implies $\omega\,d\mu_{q_i e}=k_j d\mu_{q_i q_j}$. The commutator in (3) pairs with $(1-e^{-\omega})\,d\mu_{q_i e}$, which has no atom at zero frequency. Away from zero one may divide the conservation law by $\omega$ and multiply by this scalar factor. Its quotient extends boundedly to zero, so taking a punctured limit proves (5). The $(2\pi)^{-3}$ is due to the convention for $\mu$. No disintegration at a prescribed wave vector is assumed. In particular on $\mathbf k\ne0$ the longitudinal contraction $\hat k_i\hat k_j d\Sigma_{ij}$ is exactly $S_a(\mathbf k)d^3k/(2\pi)^3$, hence nonnegative. A residual mass at $\mathbf k=0$ will not affect gradient tests.

## Estimate and constant

Let $v=\nabla\phi$ for a real smooth compact potential $\phi$, with $v$ equal to $\mathbf x$ on the unit ball. We can take $v(\mathbf x)=\mathbf x\eta(|\mathbf x|)$ with a radial cutoff. Put
$$
 K_\Lambda=\int dt\,d^3x\,a(t)\Lambda v_i(\mathbf x/\Lambda)q_i(t,\mathbf x).
$$
The possible overall sign of $K_\Lambda$ is immaterial. Its spatial Fourier coefficient is longitudinal, equal to $\Lambda^4\widehat v_i(\Lambda\mathbf k)$ and zero at $\mathbf k=0$. By (5) and dominated convergence,
$$
 \Lambda^{-5}\mathcal I(K_\Lambda)
 =\int\frac{d^3u}{(2\pi)^3}\,|\widehat v(\mathbf u)|^2
                       S_a(\mathbf u/\Lambda)
 \longrightarrow w\int |v(\mathbf x)|^2\,d^3x.
 \tag{6}
$$
All domination uses only polynomial growth at a single fixed rank.

At sufficiently large $\Lambda$ the portion where $\Lambda v(\mathbf x/\Lambda)=\mathbf x$ contains the full region on the time slices of $a$ causally related to the translated tests. This uses the strict support margin of $g$ and the fixed compact support of $Y$. The integral acts in the commutator as the spatial part of a full dilation. The omitted term proportional to $t$ times the Hamiltonian has zero commutator expectation by stationarity. The orbital shift from translating $Y$ also gives zero by translation invariance. Thus
$$
 |\langle i[K_\Lambda,Y_\Lambda]\rangle|=|d(Y)|.
$$
Cauchy–Schwarz for matrix spectral measures on the full punctured frequency axis gives
$$
 |\langle i[K_\Lambda,Y_\Lambda]\rangle|^2
 \le\mathcal I(K_\Lambda)
        \int \omega(1-e^{-\omega})\,d\mu_{Y_\Lambda}
 =\Lambda^{-5}\mathcal I(K_\Lambda)\mathcal J_{\Lambda,g}(Y).
$$
There is no factor of two here, since both signed frequency halves are included in both positive forms. Sum for the two Hermitian parts if needed. Use (6) and then take radial cutoffs approaching the unit ball, with $\int|v|^2\to\int_{|\mathbf x|<1}|\mathbf x|^2d^3x=4\pi/5$. This proves (2). One may instead use the radius of any smaller centered diamond containing the scaled support, changing the constant by its fifth power.

### The original nonzero-transfer norm

There is a direct estimate in the convention of [source (8)](source.md) as well. Take an extra compact smooth real unit-integral time filter $h_\Lambda(t)=\Lambda^{-1}h(t/\Lambda)$ on $K_\Lambda$, defining $K_\Lambda^h$ by translating the momentum density in time while leaving its spatial weight fixed. To retain the same Ward action choose $\operatorname{supp}h\subset(-\eta,\eta)$ and $\operatorname{supp}g\subset\{|t|+|\mathbf x|<1-\eta\}$ for some $\eta>0$. The form $\mathcal R$ of the source note integrates just the positive frequency half. Detailed balance and (6) give
$$
 \mathcal R(K_\Lambda^h)\le
 \frac{\sup_{u\ge0}u|\widehat h(u)|^2}{2\Lambda}\mathcal I(K_\Lambda),
 \qquad
 \limsup_{\Lambda\to\infty}\Lambda^{-4}\mathcal R(K_\Lambda^h)
 \le \frac{w}{2}\left(\int |v|^2\right)\sup_{u\ge0}u|\widehat h(u)|^2 .
$$
The original Cauchy estimate can then be used with $\liminf\Lambda^4\mathcal R(Y_\Lambda)$. The weighted allocation in (2) needs no extra time filter on $K_\Lambda$. Neither argument gives a uniform bound on a fixed finite-radius charge.

### Sharpness on the actual conserved energy

Take $Y$ to be $e$ smeared with $a$ and a fixed smooth compact spatial probability density. The dilation response is $4\varepsilon=3w$. Take $g(t,\mathbf x)=h(t)\psi(\mathbf x)$ with both factors nonnegative of integral one inside the allowed support. Continuity of the energy current gives $\omega^2\,d\mu_{ee}=k_i k_j\,d\mu_{q_i q_j}$. Since $|\widehat h|\le1$, (5) implies
$$
 \limsup_{\Lambda\to\infty}\mathcal J_{\Lambda,g}(Y)
 \le w\int |\nabla\psi|^2\,d^3x .
$$
The fixed spatial smearing is harmless by the same change of variables as in (6). Shrink the time support to zero and approximate
$$
 \psi_*(\mathbf x)=\frac{15}{8\pi}(1-|\mathbf x|^2)_+
$$
by unit-integral smooth nonnegative tests inside the unit ball with sufficient margin. This is possible by slight radial compression and convolution, with convergence in $H^1$. Then $\int|\nabla\psi_*|^2=45/(4\pi)$. The limit of the upper estimate matches (2), since $(4\pi/5)w^2\,45/(4\pi)=9w^2$. Thus the loss in (2) cannot be reduced for general fields by a better universal multiplicative constant.

## Exact energy projection

The bound has a local Hilbert-space formulation. On Hermitian tests write
$$
 (A,B)_1=\langle i[\dot A,B]\rangle ,\qquad
 \|A\|_1^2=\int\omega(1-e^{-\omega})\,d\mu_A .
$$
The form is real symmetric by stationarity and positive by KMS. Quotient by its kernel and complexify for complex coefficient lists. With $\phi$ as in (6) set
$$
 U_\Lambda=\int dt\,d^3x\,a(t)\Lambda^2\phi(\mathbf x/\Lambda)e(t,\mathbf x).
$$
Then $\dot U_\Lambda=K_\Lambda$ by conservation, and $\|U_\Lambda\|_1^2=\mathcal I(K_\Lambda)$ exactly. Up to the common overall sign convention,
$$
 (U_\Lambda,Y_\Lambda)_1=d(Y)
$$
at every sufficiently large $\Lambda$. Thus the weighted energy projection has an exact Pythagorean remainder
$$
 \mathcal J_{\Lambda,g}(Y)=
 \frac{\Lambda^5 |d(Y)|^2}{\|U_\Lambda\|_1^2}
 +\Lambda^5\left\|Y_\Lambda-
       \frac{(U_\Lambda,Y_\Lambda)_1}{\|U_\Lambda\|_1^2}U_\Lambda\right\|_1^2 .
 \tag{7}
$$
In the complex convention take the inner product linear in the second variable. This identifies a danger in using transport hypotheses. Even complete decay of the part orthogonal to the energy response would leave the first term containing the unknown amplitude.

## Small spectral balls

One can use just the mass of a shrinking ball in the ordinary Wightman measure, for the fixed smeared source. Let
$$
 B_r=\{(\omega,\mathbf k):\omega^2+|\mathbf k|^2\le r^2\},\qquad
 d\nu_Y=\omega(1-e^{-\omega})d\mu_Y.
$$
The exact static mass is always excluded in tests of $\mu_Y$ below. For any fixed $g$ as in (1), shell summation gives
$$
 \limsup_{\Lambda\to\infty}\mathcal J_{\Lambda,g}(Y)
 \le C_g\limsup_{r\downarrow0}r^{-5}\nu_Y(B_r)
 \le C_g'\limsup_{r\downarrow0}r^{-3}\mu_Y(B_r\cap\{\omega\ne0\}).
 \tag{8}
$$
In fact if the first density is bounded by $M$ at all sufficiently small radii, the ball of radius $1/\Lambda$ contributes at most $M\|\widehat g\|_\infty^2$, and the successive doubled shells are bounded by $C M\,2^{5j}(1+2^j)^{-8}$. The remaining tail vanishes at fixed rank and cutoff. The last inequality uses $\omega(1-e^{-\omega})\le C\omega^2$ near zero. The first comparison also reverses up to a constant. Indeed $|\widehat g|\ge1/2$ on some fixed ball of radius $b>0$ by unit normalization, so $\mathcal J_{\Lambda,g}(Y)\ge\Lambda^5\nu_Y(B_{b/\Lambda})/4$. Thus its upper limit tests precisely the upper density with power five in (8), without requiring a differentiable spectral density.

There is also a version with a **limit inferior** and an explicit logarithmic cost. For $w>0$,
$$
 \boxed{\displaystyle
 |d(Y)|^2\le C w\,\liminf_{r\downarrow0}
       \frac{\log^5(1/r)}{r^5}\nu_Y(B_r).}
 \tag{9}
$$
For this claim $\nu_Y$ may be any fixed tempered positive measure arising above. Take a fixed smooth compact probability density $g_0$ in the open diamond and use for $g$ the density of the average of $n$ independent copies with law $g_0$. The support remains in a common smaller diamond and $\widehat g(p)=\widehat g_0(p/n)^n$. The Ward proof works with this varying choice since the charge is independent of $g$. Fix $D$ large enough that $|\widehat g_0(u)|\le e^{-1}$ for $|u|\ge D$. Put
$$
 n=\lceil 4\log(1/r)\rceil,\qquad \Lambda= D n/r .
$$
On $B_r$ the multiplier is bounded by one. Outside $B_r$, retain two powers of $\widehat g_0$ for rapid decay and bound the remainder by $e^{-2(n-1)}$. The tail of (1) is at most
$$
 C_{Y,M}\Lambda^5 e^{-2(n-1)}
 \int (1+|p|)^{-M}d\nu_Y(p)=o(1)
$$
for a sufficiently large fixed $M$, since $\Lambda/n\ge1$. The dependence on $Y$ is taken before any rank comparison. The prefactor left on $B_r$ is bounded by $C r^{-5}\log^5(1/r)$, proving (9) with a universal constant. In particular nonzero response forces punctured Wightman mass at least of order $r^3/\log^5(1/r)$ at every sufficiently small radius, with coefficient proportional to $|d(Y)|^2/w$.

## A second estimate by ordered spectral limits

Here $Y$ is a spatial scalar under rotations. The specified source can always be prepared with a radial spatial mollifier. Choose any nonnegative smooth $\chi$ supported on $1<|\mathbf k|<2$ with $\int\chi(\mathbf k)d^3k/(2\pi)^3=1$, and set $\chi_\delta(\mathbf k)=\delta^{-3}\chi(\mathbf k/\delta)$. A different bound is
$$
 \boxed{\displaystyle
 |d(Y)|^2\le 9w\,\lim_{u\downarrow0}\liminf_{\delta\downarrow0}
       \int_{0<|\omega|\le u}\chi_\delta(\mathbf k)\,d\mu_Y(\omega,\mathbf k).}
 \tag{10}
$$
This probes the nonzero-frequency weight collapsing to zero as spatial momentum vanishes. In contrast to the joint scaling of (1), here momentum goes to zero first. No separate duration or velocity scale for the fluctuations is assumed.

### Longitudinal stress

Write $q_\parallel=\hat k_i q_i$, $P_\parallel=\hat k_i\hat k_j T^{ij}$ on $\mathbf k\ne0$. This notation denotes contractions of measures at each momentum. Let
$$
 d\sigma_{AB}=\mathbf1_{\omega\ne0}\frac{1-e^{-\omega}}{\omega}
                     |\widehat a(\omega)|^2d\mu_{AB} .
$$
Write $S_t(k)$ for the spatial density with respect to $d^3k/(2\pi)^3$ of $\int \cos(t\omega)\,d\sigma_{q_\parallel q_\parallel}$ for $k=|\mathbf k|>0$. Extend it evenly to real signed $k$. By the proof of (4)–(5) with $A$ replaced by $[A(\cdot-t)+A(\cdot+t)]/2$, this density exists and satisfies
$$
 S_0=S_a,\qquad S_t(0)=w,\qquad |S_t(k)|\le S_0(k).
$$
Here $S_0$ denotes the zero-*time* density, the same as the function in (4) at the original mollifier. Along any directed line in $\mathbf k$ the one-dimensional inverse Fourier transform of $S_t$ is supported in $[-|t|-b,|t|+b]$, for a fixed $b$ containing the support radius of $A$. In fact $k S_t(k)$ is given by a commutator supported in that spatial slab, after transverse integration. Its value at $k=0$ vanishes, so taking the spatial primitive to divide by $k$ does not enlarge the support.

For $t>0$ put $H_t(\omega)=\operatorname{sinc}^2(t\omega/2)$ with $\operatorname{sinc} x=\sin(x)/x$. The conservation equation $\omega q_\parallel=k P_\parallel$ on spectral transitions gives
$$
 \int H_t(\omega)d\sigma_{P_\parallel P_\parallel}
 =V_t(k)\frac{d^3k}{(2\pi)^3},\qquad
 V_t(k)=\frac{2[S_0(k)-S_t(k)]}{t^2k^2},\qquad
 V_t(0)=\frac{S_0''(0)-S_t''(0)}{t^2}.
 \tag{11}
$$
The singularity at zero in the density formula is removable. Only the punctured spatial measure is used.

We claim $\limsup_{t\to\infty} V_t(0)\le w$. The point is to control a second derivative at the origin without a uniform bound on the high-momentum spectral density. Choose a fixed integer $m$ exceeding the real-axis polynomial growth degree of $S_0$ by at least three. Let
$$
 F_t(x)=S_t(x/t)\operatorname{sinc}^m(x/\sqrt t),\qquad t\ge1 .
$$
This integrable function is band limited to $[-b_t,b_t]$, $b_t=1+b/t+m/\sqrt t$. Its supremum has limit superior at most $w$. Indeed on $|x|\le\eta t$ use $\sup_{|k|\le\eta} S_0(k)$ and then let $\eta\downarrow0$. Outside that range the polynomial bound times $(\sqrt t/|x|)^m$ tends uniformly to zero at fixed $\eta$. Also $F_t''(0)=S_t''(0)/t^2+O(w/t)$.

The needed Bernstein inequality is immediate here. In the Fourier representation of $-F_t''(0)$ expand $\xi^2$ on $|\xi|\le b_t$ by
$$
 \xi^2=\frac{b_t^2}{\pi^2}
 \left(\frac{\pi^2}{3}+4\sum_{n=1}^\infty
              \frac{(-1)^n}{n^2}\cos(n\pi\xi/b_t)\right).
$$
The coefficients are absolutely summable, with total absolute weight $b_t^2$, and the cosine terms give averages of two translates of $F_t$. Thus $|F_t''(0)|\le b_t^2\sup |F_t|$. This proves the claim from (11).

### Mixed Ward coefficient

The spatial density of $\int H_t\,d\sigma_{P_\parallel Y}$ is smooth at zero and its value there is $\pm d(Y)/3$. Indeed apply momentum conservation to the commutator of $q_i$ and $Y$ as in (5), this time using the time filter with Fourier transform $|\widehat a|^2 H_t$. This filter is smooth, compactly supported and has unit integral because it convolves $A$ with a unit-integral triangular function. The vector commutator is analytic in spatial momentum and proportional to $\mathbf k$ by rotations. Contracting along $\mathbf k$ and dividing by $k$ gives the mixed density. The sum of its three underlying first derivatives at zero is the commutator with the spatial part of the dilation charge, up to the conventional factors of $i$ already in the Fourier derivative. Its value is $\pm d(Y)$ by the local Ward identity and stationarity of the mean. This proves the coefficient. The support enlarges by the fixed support of $Y$, harmless at each finite $t$.

Use spectral Cauchy–Schwarz with $\chi_\delta H_t$ and take $\delta\downarrow0$ at fixed $t$. The mixed term tends to the stated coefficient, the first diagonal term tends to $V_t(0)$, and hence
$$
 |d(Y)|^2/9\ \le\
 V_t(0)\,\liminf_{\delta\downarrow0}\int\chi_\delta H_t\,d\sigma_{YY}.
$$
If the lower limit is finite this follows by taking a subsequence realizing it. For $|\omega|>u$ the last integral is bounded on that part by
$$
 \frac{4}{t^2 u^4}\int\chi_\delta(\mathbf k)\,
            \omega(1-e^{-\omega})|\widehat a|^2\,d\mu_Y .
$$
The integral without its prefactor stays bounded as $\delta\downarrow0$. It pairs $\chi_\delta$ with a smooth spatial density, since the latter is the Fourier transform of a compactly supported commutator differentiated in time and filtered by $A$. For $0<|\omega|\le u$ the multiplier of $\mu_Y$ is at most $1+o(1)$ as $u\downarrow0$ uniformly in $t$. Taking $t\to\infty$ first and then $u\downarrow0$ proves (10). Infinite lower limits at all $u$ give a vacuous inequality. Adding the two Hermitian versions at a common momentum cutoff gives the result for complex $Y$ with the same convention as (1).

The ordered limit does not include a zero-frequency atom at any nonzero spatial momentum. It can still see propagating or diffusing peaks. Bounding this term by the static thermodynamic response would require additional information about the field in the chosen state.

## Application to the cubic

Use $Y_{N,L}=Y_L(z_b^E)$ from [source](source.md). For any fixed $g$ above one obtains
$$
 |H_N^\gamma(z_b)-1|^2
 \le \frac{4\pi}{5}\,w_N
        \liminf_{L\to\infty}\liminf_{\Lambda\to\infty}
            \mathcal J_{\Lambda,g}(Y_{N,L}).
 \tag{12}
$$
Equations (8), (9) or the independent estimate (10) can replace the last seminorm by the corresponding spectral condition. The order of limits is essential. All energies that are exactly equal are combined in the source, and the low transfer refers to *thermal* energy differences, independently of the radial energies used to prepare $Y_{N,L}$. It is permissible to change the smooth unit-integral smearing of each tested primary, since only its mean dilation response is used on the left. One may also minimize the right-hand tests after adding any fixed local total derivatives with compact smearing at each $N,L$. Their mean dilation response vanishes by translation invariance and the commutator of dilations with translations. The [vacuum control of the tests](source.md#main-construction) does not bound their thermal response in (12).

For the branch difference $\mathcal D_N$ the same estimate applies to $\sqrt{c_N}\,Y_L(z_b^E-u^E)$ with $w_N$ replaced by $w_N/c_N$. This version concerns only the difference. Equation (12) acts directly on the original local observable without a separate physical midpoint assumption.

A polynomial bound on the right of (12) suffices. For example it would suffice to have $w_N=O(c_N)$ and a polynomial bound on the punctured low-energy density in (8) for these sources in the stated limit order. The four-dimensional thermal-coefficient bound proposed by [Kusuki–Tang, arXiv:2610.37449v2](https://arxiv.org/abs/2610.37449v2) would control $w_N$ here because $a_N=c_N$ and $w_N=4p_N$ at $\beta=1$. That general bound is conjectural. The source bound remains a separate dynamical problem even granting ordinary plasma pressure scaling. No bound on the thermal low-energy density of the cubic source or determination of #117 is claimed.
