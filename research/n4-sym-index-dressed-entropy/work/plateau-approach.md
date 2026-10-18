# Canonical approach to a high-density plateau

This note develops a route from the open undressed result in [canonical-neighborhood.md](canonical-neighborhood.md) toward a high-density scalar plateau. It gives a connected-domain pressure propagation lemma that allows a subexponential prefactor, an explicit family of chemical-potential ratios approaching the plateau, and a holomorphic period chart that keeps the good period circle fixed as one scalar decay tends to zero. The missing boundary estimate is stated quantitatively. The signed local transport certificate is recorded separately in [scalar-transport.md](scalar-transport.md).

The formal parameter calculations and analytic lemma below are deductions. Extending the full-index upper bound over the entire proposed tube, and uniformly to a rank-dependent scalar boundary distance, remains an additional task. No dressed coefficient lower bound is claimed.

## Pressure propagation

Let $\Omega\subset\mathbb C^4$ be connected, let $F$ be holomorphic there, and set $n=N^2$ and

$$
h_N(w)=\frac{I_N(w)}{N e^{(n-1)F(w)}}.
\tag{1}
$$

Suppose that for each compact $K\Subset\Omega$,

$$
\log^+\sup_K|h_N|=o(n),
\tag{2}
$$

and at one anchor $w_0\in\Omega$,

$$
\log|h_N(w_0)|\ge-o(n).
\tag{3}
$$

The known nonzero canonical asymptotic in canonical-neighborhood.md supplies (3). Unlike a fixed neighborhood of pointwise nonvanishing, the pressure conclusion below does not require a rank-independent bound on $h_N$.

Let $S$ be any fixed open phase cube, at fixed logarithmic fugacity radii, with closure inside $\Omega$. Then

$$
\boxed{
\log\int_S|h_N|^2\,d\theta\ge-o(n).
}
\tag{4}
$$

Here the phase cube is an open subset of a translate of $\mathbb R^4$, with the harmless $2\pi$ coordinate conversion understood. All constants may depend on the chosen cube and its path to the anchor; they do not depend on rank.

An elementary propagation-of-smallness argument proves (4). Choose a finite compact neighborhood $K\Subset\Omega$ containing the cube and a path to $w_0$. There are constants $C<\infty$ and $\vartheta>0$, depending only on this fixed geometry, such that every holomorphic $h$ obeys

$$
|h(w_0)|
\le C M^{1-\vartheta}
\left(\int_S|h|^2\,d\theta\right)^{\vartheta/2},
\qquad
M=\max(1,\sup_K|h|).
\tag{5}
$$

For completeness, this inequality can be obtained as follows. Cauchy's derivative estimate on a slightly larger complex cube bounds the real Lipschitz constant by $C_1M$. If $v$ is the supremum on an inner real cube of dimension $d=4$, a real ball of radius comparable to $v/M$ has modulus at least $v/2$. Therefore

$$
v\le C_2 M^{d/(d+2)}\|h\|_{L^2(S)}^{2/(d+2)}.
$$

Next apply the maximum principle to $\log|h|$ on a disk slit along an inner real interval. On a fixed compact set off that slit, its harmonic measure has a positive lower bound. This turns a bound $v$ on the interval and a bound $M$ on the disk into $M^{1-\gamma}v^\gamma$, with fixed $\gamma>0$. Perform this step successively in the four coordinates to obtain a bound on a complex open polydisc. A finite chain of overlapping complex balls, using the three-circle inequality, carries the bound to $w_0$. Multiplying these fixed positive exponents gives (5). Zeros are allowed throughout; the argument applies to the subharmonic logarithm by regularization if needed. Substitution of (2)–(3) in (5) proves (4).

Now suppose the formal phase maximum at a radius vector $\boldsymbol\beta$ is attained at $w_*(\boldsymbol\beta)\in\Omega$, and write

$$
P(\boldsymbol\beta)=\operatorname{Re}F(w_*(\boldsymbol\beta)).
$$

For every $\delta>0$, choose a fixed phase cube $S_\delta$ around the maximum with $\operatorname{Re}F\ge P-\delta$. Equations (1) and (4) give

$$
\liminf_N\frac1{2n}\log
\int_{\mathbb T^4}|I_N(e^{-\boldsymbol\beta+i\theta})|^2\,d\theta
\ge P(\boldsymbol\beta)-\delta.
$$

Letting $\delta\downarrow0$ proves the canonical lower pressure. A matching whole-torus upper bound consequently gives

$$
\boxed{
\frac1{2N^2}\log\sum_a|c_N(a)|^2
e^{-2\boldsymbol\beta\cdot a}
\longrightarrow P(\boldsymbol\beta).
}
\tag{6}
$$

If the same hypotheses hold in an open radius neighborhood and $P$ is differentiable there, the eight-tilt argument of canonical-neighborhood.md gives the exact local coefficient entropy at $\alpha=-\nabla P$. Thus a connected complex upper-bound domain and one anchor can extend the coefficient theorem beyond the initial nonvanishing polydisc. One need not prove that the normalized prefactor stays nonzero at each individual phase optimum.

## Approaching radius family

For the formal calculation, use the physical potentials of [plateau-potential.md](plateau-potential.md), with action

$$
\Phi=\frac{\Delta_1\Delta_2\Delta_3}{2\omega_1\omega_2},
\qquad
\sum_i\Delta_i-\sum_j\omega_j=2\pi i.
$$

Consider the logarithmic radii

$$
\beta_1=\eta\beta,
\qquad
\beta_2=\beta_3=(1-\eta/2)\beta,
\qquad
\beta_p=\beta_q=\beta,
\qquad 0\le\eta\le2/3.
\tag{7}
$$

The equal-charge anchor corresponds to $\eta=2/3$. The endpoint $\eta=0$ is the scalar boundary. For every fixed $\eta_0>0$, the interval $\eta\in[\eta_0,2/3]$ lies in a compact set of strictly positive decay ratios.

On the symmetric angular and transverse-electric slice, write the phase variables as

$$
\begin{aligned}
\omega_1=\omega_2&=\beta(1+iu),\\
\Delta_1&=\eta\beta+i(2\pi/3+\beta v),\\
\Delta_2=\Delta_3&=(1-\eta/2)\beta
+i\bigl(2\pi/3+\beta(u-v/2)\bigr).
\end{aligned}
\tag{8}
$$

The balancing constraint is exact. Put $a_0=2\pi/3$, $b=1+iu$, and

$$
h=\eta-2/3+i(v-2u/3).
$$

The numerator expansion uses

$$
2(2b/3+h)(2b/3-h/2)+(2b/3-h/2)^2
=\frac43b^2-\frac34h^2.
$$

It follows that

$$
\Phi=
-\frac{ia_0^3}{2\beta^2b^2}
-\frac{a_0^2}{\beta b}
+\frac{2ia_0}{3}
-\frac{3ia_0h^2}{8b^2}
+O(\beta),
\tag{9}
$$

uniformly with fixed derivatives on bounded $u,v,\eta$ sets. The leading angular maximum has $u_0=-1/\sqrt3$. At this value, maximizing the finite quadratic term in $v$ gives

$$
\boxed{
u=-\frac1{\sqrt3}+O(\beta),
\qquad
v=\frac{\eta-4/3}{\sqrt3}+O(\beta).
}
\tag{10}
$$

The leading angular maximizer and its first correction are independent of $\eta$: the first two terms of (9) have that property. Its $\eta$-dependent finite contribution is therefore unambiguous. If $P(\beta,\eta)$ denotes the resulting formal maximum, then

$$
\boxed{
P(\beta,\eta)-P(\beta,2/3)
=\frac{\pi\sqrt3}{8}(\eta-2/3)^2+O(\beta).
}
\tag{11}
$$

The two omitted antisymmetric phase directions have the same strictly negative leading scaled Hessian as at the symmetric Cardy point. The parameters in (8) differ from that point by $O(\beta)$ in the electric potentials, and the leading scaled Hessian is independent of the bounded decay-ratio split. The local formal maximizer therefore continues uniformly over the compact $\eta$ interval for sufficiently small $\beta$. This local statement is not a substitute for the whole-torus upper bound required in (6).

For the corresponding symmetric quotient charges $\alpha=(a,B,B,0)$, differentiation along (7) gives

$$
\partial_\eta P=-\beta(a-B).
$$

Consequently

$$
\boxed{
a-B=\frac{\pi\sqrt3}{4\beta}(2/3-\eta)+O(1).
}
\tag{12}
$$

This exhibits the scalar approach to the onset on the charge side. It does not by itself identify coefficients at charges beyond the onset.

## Exact endpoint

For the plateau parameter $s>1$, the endpoint has

$$
B=\frac{s^3-s}{2},
\qquad
a_*=\frac{s^3}{2},
\qquad
\beta=\frac{\pi}{\sqrt{(s+1)(3s-1)}}.
\tag{13}
$$

Its physical phases are

$$
\operatorname{Im}\Delta_1=\frac{2\pi(s-1)}{3s-1},
\quad
\operatorname{Im}\Delta_2=\operatorname{Im}\Delta_3
=\frac{\pi(2s-1)}{3s-1},
\quad
\operatorname{Im}\omega=-\frac\pi{3s-1}.
$$

Thus $\beta\sim\pi/(\sqrt3s)$, and (12) agrees with the exact endpoint displacement $a_*-B=s/2$. All electric phases remain within $O(\beta)$ of $2\pi/3$, and the angular phase is $-\beta/\sqrt3+O(\beta^2)$. The entire approach stays inside the same fixed Cardy phase boxes once $\beta$ is sufficiently small.

To compare with the positive additive branch in canonical-neighborhood.md, conjugate the multiplicative fugacities. At the endpoint the additive variables are

$$
\begin{aligned}
\Delta_1^{\rm add}&=\frac{s-1}{3s-1},\\
\Delta_2^{\rm add}=\Delta_3^{\rm add}
&=\frac{2s-1}{2(3s-1)}+\frac{i\beta}{2\pi},\\
\sigma=\tau&=-\frac1{2(3s-1)}+\frac{i\beta}{2\pi}.
\end{aligned}
\tag{14}
$$

Their additive balancing constant is one. With $\lambda_i=\Delta_i^{\rm add}-(1+2\sigma)/3$,

$$
\lambda_1=-\frac1{3(3s-1)}-\frac{i\beta}{3\pi},
\qquad
\lambda_2=\lambda_3=-\lambda_1/2.
\tag{15}
$$

In particular all $\lambda_i/\beta$ remain bounded. The approach leaves a small splitting neighborhood of the equal-charge decay ratios, but it does not require unbounded scaled electric perturbations or a change of dominant phase chart.

For integer $s$, the scalar endpoint is a root of unity of order

$$
d=\frac{3s-1}{\gcd(s-1,2)}.
\tag{16}
$$

Taking a sufficiently large fixed integer $s$ therefore provides a high-density plateau with a fixed scalar cycle length. The bound in [scalar-cycle-insertion.md](scalar-cycle-insertion.md) applies to that cycle as $N\to\infty$.

## Fixed period circle

There is a useful chart choice near the endpoint. Holding $(s_{\rm ang},\lambda_i)$ fixed while varying the period ratio changes every electric potential by $2s_{\rm ang}(\cosh d-1)/3$. If the first decay is only $\eta\beta$, a circle of radius $r$ can then produce an $O(\beta r^2)$ change larger than that decay. This particular chart would impose $r^2\lesssim\eta$.

Instead use the holomorphic coordinates

$$
(s_{\rm ang},d,\Delta_1^{\rm add},\nu),
\qquad \nu=\Delta_2^{\rm add}-\Delta_3^{\rm add},
$$

with

$$
\sigma=s_{\rm ang}e^d,
\quad\tau=s_{\rm ang}e^{-d},
\quad
\Delta_{2,3}^{\rm add}
=\frac{1+2s_{\rm ang}\cosh d-\Delta_1^{\rm add}\pm\nu}{2}.
\tag{17}
$$

The Jacobian determinant to $(\Delta_1^{\rm add},\Delta_2^{\rm add},\Delta_3^{\rm add},\sigma)$ is $s_{\rm ang}\ne0$. Hold $s_{\rm ang},\Delta_1^{\rm add},\nu$ fixed on the good period circle. The small first decay is then exactly fixed. Only the other two electric decays absorb the $O(\beta r^2)$ change, while their lower bounds remain a fixed positive multiple of $\beta$. A sufficiently small fixed circle can therefore remain physical for every $\eta>0$, without a radius that shrinks with $\eta$.

The real electric centers drift by $O(\beta r^2)$. In the sparse cover, the flavor lists can be frozen using their central values and a margin $\Gamma\gg\beta$; this drift is absorbed by that margin. Thus this chart does not force a moving list of light flavors. The chart removes a period-circle obstruction, while leaving the genuine light-mass obstruction intact.

## Boundary margin and required uniformity

The exact normal-strip identity in [squashed-light-interface.md, equation (11)](squashed-light-interface.md) gives, along (7),

$$
\ell_\theta(m_1^0)
=\frac{\operatorname{Im}\Delta_1^{\rm add}}{|s_{\rm ang}|}
=\frac{\eta}{\sqrt{1+u^2}}
=\frac{\sqrt3}{2}\eta+O(\beta\eta).
\tag{18}
$$

The complementary first-flavor margin tends to $\sqrt3$, and both margins for each remaining flavor stay positive. Therefore only the lower first-chiral strip collapses. A theorem proved on each fixed $\eta\ge\eta_0>0$ is not uniform at $\eta=0$ merely because the period circle remains fixed.

There is also a precise requirement for applying pressure propagation to a rank-dependent boundary distance. Suppose the geometric propagation inequality at that distance has constants $\vartheta_N,C_N$, the normalized anchor obeys $\log|h_N(w_0)|\ge-a_N$, and the connected-domain upper bound is $\log M_N\le b_N$. Equation (5) then gives

$$
\log\|h_N\|_{L^2(S_N)}
\ge-\frac{a_N+(1-\vartheta_N)b_N+\log C_N}{\vartheta_N}.
\tag{19}
$$

For this to remain negligible at scale $N^2$, the right-hand loss must be $o(N^2)$. One also needs the phase cube to have $\operatorname{Re}F\ge P-o(1)$; any volume or normalization costs must be subexponential. Fixed-domain propagation supplies none of these quantitative facts when $\eta=\eta_N\to0$. In particular, substituting $\eta_N\asymp N^{-2}$ into constants chosen only for fixed positive $\eta$ is not justified.

Even a successful boundary pressure theorem would leave a separate local issue. At $\beta_1=0$, the negative scalar-radius tilt used by the eight-tilt localization lies outside the original convergence chamber. The positive canonical pressure can locate an onset charge without determining the signed coefficient mass at every $a>a_*$. The scalar transport inequalities provide a precise additional condition: an appropriate finite-difference defect must be small relative to the known core mass. Neither connected-domain propagation nor the fixed-cycle forward norm supplies that relative estimate automatically.
