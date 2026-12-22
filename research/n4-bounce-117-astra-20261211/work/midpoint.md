# Recovering the scalar midpoint from a short real-time commutator

## Statement

There is a way to remove an independent physical-strip amplitude hypothesis in the older [phase-difference test](https://github.com/TheorySwampland/n4-sym-superconformal-index/blob/f94b4ebd44939461591aad7d4e1e8514ba9c7a06/research/n4-sym-thermal-bounce-polynomial-bound/work/monodromy-bound.md). It costs two low-dimensional **signed sums** and, if spatial clustering is unavailable, the spatial constant mode. It needs no bound for the analytic even part starting at dimension six, no spatial OPE coefficient estimate, and no gap in the screening spectrum.

Write $g(z,r)=\beta^6\langle O(\beta z,\beta\mathbf x)O(0)\rangle_\beta$ for $r=|\mathbf x|$. All quantities refer to one finite rank after the flat limit, and $H(z)=z^6 g(z,0)$. Suppress the rank. Put
$$
A_2=\sum_{1\le\delta<3}a_\delta,\quad A_4=\sum_{3\le\delta<5}a_\delta,\qquad
W(b)=\sum_{\delta>0}|a_\delta|\,b^\delta |1-e^{i\pi\delta}|.
$$
Under the physical space-time hypotheses below, for every fixed $0<b<1$,
$$
\boxed{\displaystyle
0\le g(1/2,0)-D_0 \le C_b \big(1+|A_2|+|A_4|+W(b)\big).}
\tag{1}
$$
Here $D_0\ge0$ is the spatially constant part of the two-point function, zero under clustering. Constants are independent of the theory. For the prescribed upper arc this implies
$$
\boxed{\displaystyle
|H^\gamma(z_b)|\le D_0/8+C\big(1+|A_2|+|A_4|+W(r_b)\big).}
\tag{2}
$$
The absolute sum in (1) may be replaced by a **single ordered linear test** specified below. The midpoint bound is an implication for the actual local scalar whenever the stated spectral inputs hold. The rank growth of the right hand side has not been established.

The use of spatial transfer was motivated in part by the [current-channel calculation for #116](https://github.com/TheorySwampland/n4-sym-superconformal-index/blob/d119386/research/n4-bounce-116-astra-20261211/work/screening.md). The scalar transfer measure has a different threshold law. Here the starting data are only at zero spatial separation in the original time quantization. We use the two quantizations successively.

## Space-time input

Use the following hypotheses in addition to the specified time-axis germ, with units $\beta=1$.

* Time-translation and spatial-translation positivity with KMS give a nonnegative momentum measure for the scalar. At positive real time separation $0<u<1$ the correlation at zero space is
  $$
  g(u,0)=D_{\rm time}+\int_{\omega>0}
  (e^{-u\omega}+e^{-(1-u)\omega})\,d\mu(\omega).
  $$
  Here $D_{\rm time}$ includes all zero-frequency weight. For arbitrary real spatial separation and complex time in the strip the same terms have Fourier phases of modulus one. In particular a bound for the positive integral with extra factor $\omega^2$ bounds $|\partial_z^2 g|$ there. At the midpoint $g(1/2,r)$ is positive definite in space.
* Spatial quantization with residual three-dimensional Euclidean invariance has the scalar Källén–Lehmann form for real $r>0$ and real $\tau$,
  $$
  g(\tau,r)=D_0+\frac1r\sum_{n\in\mathbb Z} e^{2\pi i n\tau}\int_{0}^{\infty}e^{-mr}\,d\alpha_n(m),\qquad \alpha_n\ge0 .
  \tag{3}
  $$
  A common propagator constant is included in $\alpha_n$. The measures are paired by reflection, and the positive sum is finite at fixed $r$. This is the usual scalar propagator $e^{-mr}/(4\pi r)$ per screening mass, after Fourier expansion on the circle. It follows from a positive rotation-invariant spatial transfer theory with only a static spatial vacuum contribution. No lower bound $m\ge 2\pi|n|$ is needed. The limit at infinite $r$ is $D_0$, hence $D_0$ is the atom at zero spatial momentum of the midpoint measure by spatial averaging. In particular $|g(1/2,r)-D_0|\le g(1/2,0)-D_0$.
* At fixed $0<r<1/4$ the time function glues across zero in $|z|<r$ to the reflected determination. This is the ordinary spacelike KMS seam by microcausality. At $z=1/2$, the spatial function has an even holomorphic continuation in the axial coordinate $|r|<1/4$. The latter follows, for example, from the relativistic thermal tube or the usual two-variable local OPE. These are qualitative fixed-rank requirements only. See [Bros–Buchholz](https://arxiv.org/abs/hep-th/9606046) on thermal locality and [Iliesiu et al.](https://arxiv.org/abs/1802.10266v2) on the spatial quantization. The use of spatial properties is explicit since the problem itself states only a time-axis OPE.

The spatial constant is kept separate. Invariance of the selected state under $R$ symmetry gives zero one-point function, but that fact alone does not prove clustering in a possible mixture of sectors.

## A single positive test

Choose $0<d<b$, set $\phi(t)=e^{-t}\mathbf1_{[0,d/6]}(t)$, $h=\phi^{*6}$ and $a=h*\check h$ where $\check h(t)=h(-t)$. With the Fourier convention $e^{-i\omega t}$,
$$
\widehat a(\omega)=
\left(\frac{1+e^{-d/3}-2e^{-d/6}\cos(d\omega/6)}{1+\omega^2}\right)^6
\asymp_d (1+\omega^2)^{-6}.
$$
This $a$ is even, supported in $[-d,d]$ and at least $C^{10}$. Define the commutator pairing
$$
\mathcal B=
\lim_{\epsilon\downarrow0}\frac1{2i}\int a'(t)
 [g(\epsilon+it,0)-g(\epsilon-it,0)]\,dt
=\int_0^\infty\omega(1-e^{-\omega})\widehat a(\omega)\,d\mu(\omega).
\tag{4}
$$
The equality follows by one integration by parts and monotone convergence with $0<\epsilon<1/2$. Positivity and $g(u,0)\sim u^{-6}$ give $\mu((0,L])=O_N((1+L)^6)$, by taking $u=1/L$ at large $L$. This gives finiteness of (4) at every rank. The test kills exactly static modes and is of quadratic order at frequency zero.

For $a_0=\min(\Re z,1-\Re z)$ the spectral representation gives
$$
|\partial_z^2 g(z,r)|\le C_d \mathcal B\,a_0^{-13}
\tag{5}
$$
uniformly in real space. Indeed, the ratio of the differentiated absolute weight to the weight in (4) is bounded at small frequency and $O_d(\omega^{13}e^{-a_0\omega})$ at large frequency. The bound at the negative side of the spacelike seam follows by reflection.

## Removing near-static concentration

Let $0<r<1/4$. On the circle $|z|=r/2$ multiply $\partial_z^2g$ by $(1+4z^2/r^2)^{13}$. The modulus of the base factor there equals $4|\Re z|/r$. Analyticity across the seam, (5) and the maximum principle give
$$
|\partial_z^2g(0,r)|\le C_d\mathcal B\,r^{-13}.
$$
Let $\Phi(r)=g(0,r)-D_0$ and $h_*(r)=g(1/2,r)-D_0$. By (3),
$$
0\le \Phi(r)-h_*(r)\le C|\partial_z^2g(0,r)|,\qquad
0\le\Phi(2r)\le\tfrac12\Phi(r).
\tag{6}
$$
For the first estimate apply $1-\cos(\pi n)\le C(2\pi n)^2$ to each mode. The finite second moment follows from Fatou applied to the positive second difference at zero. The second estimate uses the prefactor $1/r$ and the nonnegative screening masses, including $m=0$.

Now $M=h_*(0)\ge0$ and $|h_*(r)|\le M$ for real $r$. For complex $r$ with positive real part, (3) continues the function and bounds $|h_*(r)|$ by $\Phi(\Re r)$. For negative real part in the small disk use evenness. Consequently
$$
|h_*(r)|\le M+C_d\mathcal B|\Re r|^{-13}
\quad (|r|<1/4,\ \Re r\ne0).
$$
On the **fixed** circle $|r|=1/8$, multiply by $(1+64r^2)^{13}$ as before. Division on $|r|\le 1/16$ gives $|h_*(r)|\le C_d'(M+\mathcal B)$ there. Cauchy's estimate and evenness give for $0<r<1/64$
$$
h_*(2r)\ge M-C_d'' r^2(M+\mathcal B).
$$
But (6) gives $h_*(2r)\le\tfrac12(M+C_d\mathcal B r^{-13})$. Choose a fixed $r$ so small that $C_d''r^2<1/4$. It follows that
$$
\boxed{\displaystyle M\le C_d'''\mathcal B.}
\tag{7}
$$
No uniform prior bound on the analytic continuation at imaginary spatial displacement was used. The appearance of $M$ in the intermediate spatial estimate is essential.

In fact at any fixed $u\in(0,1)$,
$$
|g(u,0)-D_0|\le C_{d,u}\mathcal B
$$
by integrating (5) twice from $1/2$, using reflection symmetry. Thus a single real-time commutator test in an arbitrarily short interval controls the entire physical strip on compact substrips, up to $D_0$.

## Which OPE data enter

For each dimension let $L(\delta)$ be the linear test on the power $z^{\delta-6}$ in place of $g$ in (4). Two useful formulas are
$$
\begin{aligned}
L(\delta)&=\frac1{\Gamma(6-\delta)}
\int_0^\infty \omega^{6-\delta}\widehat a(\omega)\,d\omega
&& (0\le\delta<6),\\
L(\delta)&=-2\sin(\pi\delta/2)\int_0^d a'(t)t^{\delta-6}\,dt
&&(\delta>4).
\end{aligned}
\tag{8}
$$
The first follows from the half-plane Laplace integral. The second uses $a'(0)=0$ and the two boundary phases. In particular the test includes contact terms at dimensions $0,2,4$. Every exact even dimension at least six drops out. The dimension-ordered OPE gives the exact limit
$$
\mathcal B=L(0)+\lim_{K\to\infty}\sum_{0<\delta\le K} a_\delta L(\delta).
\tag{9}
$$
For the interchange remove all dimensions below seven first. On the remaining series one has uniform convergence of the dimension cutoffs in $|z|\le d'<1$, $|\arg z|\le\pi/2$, including zero after the shift by six. Indeed choose $d'<r_0<1$ and apply partial summation to the real series at $r_0$. The bound for a tail starting at dimension $K\ge7$ is at most a constant times $(d'/r_0)^{K-6}$, since the phase-derivative cost is bounded by $1+(\pi/2)/\log(r_0/d')$. Use $d'>d$ to cover the small real shifts in (4). All interchanges here are at fixed rank.

By (8), $L$ is Lipschitz on $[1,5]$ and $|L(\delta)|\le C_d d^\delta |1-e^{i\pi\delta}|$ for $\delta\ge5$. On each low interval subtract $L(2)$ or $L(4)$ and use the distance to the closest even integer. Thus
$$
\left|\mathcal B-L(0)-L(2)A_2-L(4)A_4\right|\le C_{d,b} W(b).
$$
This proves (1) by (7). The identity of [the two branches](../input/screen.md) and $|z_b|^6=1/8$ prove (2). In place of (2) one may use the less restrictive bound
$$
|H^\gamma(z_b)|\le D_0/8+C_d\mathcal B+
\left|\lim_{K\to\infty}\sum_{0<\delta\le K}a_\delta(-z_b)^\delta(e^{i\pi\delta}-1)\right|.
\tag{10}
$$
All three terms may depend on rank. (10) does not exclude cancellation between the physical and continued contributions.

## Combination with the vacuum estimate

Take a thermal cut of diameter $r_0>r_b$, $t=r_b/r_0$. Use $P_E,\Psi,B_N$ from [dispersion (14)](dispersion.md#thermal-implication-and-gap). The same proof by Cauchy–Schwarz bounds $W(r_b)$ by $C B_N/\sqrt{c_N}$. In addition (1) of [the window estimate](window.md) gives $\sum_{E\in I_2\cup I_4} q_{E,N}=O(1/c_N)$ because the corresponding nonidentity free cubic weights are $O(1/c_N)$ by Wick contraction. Indeed the disconnected free four-point terms beyond the identity start at dimension six, and every connected graph carries a coefficient $O(1/c_N)$. Thus
$$
|A_2|+|A_4|\le \frac C{\sqrt{c_N}}
\left(\sum_{1\le E<5}\|P_E\Psi\|^2\right)^{1/2}.
$$
Here $r_0^{-E}$ is bounded in the indicated finite interval. Under the stated spatial assumptions this proves
$$
\boxed{\displaystyle
|H_N^\gamma(z_b)|\le D_{0,N}/8+
 C\left[1+
 \frac1{\sqrt{c_N}}\left(\sum_{\substack{E>0\\ E<5\ {\rm or}\ E\notin2\mathbb Z}}
 (1+E)^{14}t^{2E}\|P_E\Psi\|^2\right)^{1/2}\right].}
\tag{11}
$$
The displayed sum is independent of the cut once expressed through the exact OPE data. It asks for no bound on the even energies $E\ge6$. This provides a route to the full question using one projected thermal norm if clustering is known. The needed rank bound on that norm is unproved. Exact integer exponents in the short-distance poles cannot simply be ignored. For example adding a positive multiple of $\sum_{n\in\mathbb Z}[(\tau+n)^2+r^2]^{-1}$ to a clustered scalar covariance with the specified leading singularity preserves the two spectral positivities and changes no phase defect. It changes the dimension-four pole and the midpoint by arbitrary multiples. This illustrates the reason for the low-dimensional terms, without identifying a perturbation of the given SYM.
