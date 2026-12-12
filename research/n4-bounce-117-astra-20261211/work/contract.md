# Symmetric moment growth from one positive three-region test

## Claim

A fixed **vacuum** product estimate propagates to all finite orders of symmetric moments. We prove this for the conformal inclusion of concentric balls, allowing type III local algebras. In particular the moment cost of one fixed-dimension field is polynomial in the order. The power can be large. The constants and the distinction between symmetric and measurement moments are important here.

Use the hemispherical setting of [the entropy bound](entropy.md) with faithful vacuum $\omega$. Put $h=h_\omega$ and
$$
 \|x\|_{p,\omega}=\|h^{1/(2p)}x h^{1/(2p)}\|_p,\qquad
 \Theta_t x=U(\delta_{e^{-t}})xU(\delta_{e^{-t}})^* ,
$$
where $\delta_r$ is Minkowski dilation by $r$ about the center of the unit ball. For $t\ge0$ the maps are normal unital state-preserving endomorphisms into this ball. On the symmetric $L_2$ embedding they act by $e^{-tD}$. Indeed the canonical inclusion operator $T$ of [the ball calculation](ball.md) gives
$$
 \Delta_M^{1/4}U(\delta_{e^{-t}})\Delta_M^{-1/4}=T U(\delta_{e^{-t}}).
$$
The geometric quarter rotation conjugates the dilation generator to the compact generator with heat sign. Equivalently $T U(\delta_{e^{-t}})$ is positive with square $e^{-2tD}$ by the symmetric interval construction in [Buchholz–D'Antoni–Longo][BDL]. In the field realization this also follows by testing centered scaling fields in a complete radial basis. In particular the semigroup is symmetric in the vacuum KMS inner product.

Suppose $\Xi_\alpha<\infty$ in (1) of [the entropy argument](entropy.md). Then for $2\le p<\infty$,
$$
 \boxed{\displaystyle
 \|\Theta_t x\|_{p,\omega}\le \Xi_\alpha^{1-2/p}\|x\|_{2,\omega},
 \quad
 t\ge 6\cot\alpha\,\log\cot\!\frac{\pi}{2p}.}
 \tag{1}
$$
This holds for every bounded $x$, and then by continuous extension on the input Hilbert space. For a centered dimension-$d$ field $X$ in the radial identification, (1) gives
$$
 \boxed{\displaystyle
 \|X\|_{p,\omega}\le
 \Xi_\alpha^{1-2/p}
 \left(\cot\!\frac{\pi}{2p}\right)^{6d\cot\alpha}\|X\|_{2,\omega}.}
 \tag{2}
$$
The meaning is membership of the symmetric $L_2$ element in the smaller symmetric $L_p$ space. No field product on a coincident time slice is required.

The next proof adapts the strip insight of [Lijun Wang, arXiv:2611.21411v1][Wang], especially the KMS sine factor, to the operator-algebraic domain. The cited theorem concerns **finite-dimensional** channels. We give a proof in symmetric interpolation spaces, using a lower difference estimate in the direction of *decreasing* moment order. This avoids assuming differentiability of unbounded logarithms of sandwiched densities.

## General propagation statement

Let $M$ be a von Neumann algebra with a faithful normal state $\omega$, and let $\Theta_t$ be a semigroup of normal unital completely positive maps preserving $\omega$, with implementation $e^{-tD}$ strongly continuous and self-adjoint on symmetric $L_2$. Suppose for all natural unit vectors of finite energy,
$$
 D_M(\psi\Vert\omega)\le a\langle\psi,D\psi\rangle+b,
 \qquad a>0,\quad b\ge0 .
 \tag{3}
$$
The following estimate implies (1) by $a=6\pi\cot\alpha$, $b=2\log\Xi_\alpha$:
$$
 \|\Theta_t x\|_{p,\omega}
 \le e^{b(1/p_0-1/p)}\|x\|_{p_0,\omega},
 \qquad
 t\ge \frac a\pi\log
 \frac{\tan(\pi/(2p_0))}{\tan(\pi/(2p))},
 \qquad 1<p_0\le p<\infty .
 \tag{4}
$$
We use the Kosaki realization $j(x)=h^{1/2}x h^{1/2}$, a common dense embedding in $L_1$. The compatible spaces $L_{1/s}(M,\omega)$ consist of the elements $h^{(1-s)/2}y h^{(1-s)/2}$ for $y$ in Haagerup $L_{1/s}$, with norm $\|y\|_{1/s}$. The bilinear pairing at complementary parameters is $\operatorname{Tr}(y_1 y_2)$ in those coordinates. We use the interpolation, duality and positive-power continuity facts in [Jenčová, §§2–3][Jen]. The maps $T_t:j(x)\mapsto j(\Theta_t x)$ extend contractively on this whole scale. On $L_\infty$ this is immediate, and on $L_1$ the map is the predual of $\Theta_t$ by KMS symmetry. It is self-transpose in the complementary pairing.

### Strip comparison

Write $\rho$ for a normal state density, $\operatorname{Tr}\rho=1$. For $0<s<1$ set
$$
 f_\rho(s)=h^{(1-s)/2}\rho^s h^{(1-s)/2},
 \qquad F_t(s)=\langle f_\rho(1-s),T_t f_\rho(s)\rangle .
$$
Each $f_\rho(s)$ has norm one at parameter $s$. We claim
$$
 1-F_t(s)\ge\sin(\pi s)\,[1-F_t(1/2)].
 \tag{5}
$$
For a normalized bounded modular-analytic perturbation of $\omega$, use the strip continuation $f_\rho(z)$ of the same expression. In this case
$$
 f_\rho(z)=j\!\left(h^{-z/2}\rho^z h^{-z/2}\right)
$$
is bounded and analytic in the closed-strip sense on $0\le\Re z\le1$, in the $j(M)$ norm. In fact the middle operator is the product of the reflected and direct analytic continuations of $\rho^{z/2}h^{-z/2}$ as in [entropy (4)](entropy.md). The bound follows by separating real and imaginary parameters by the cocycle identity and using unitarity for imaginary parameters. For $z=iy$ the middle operator is unitary. At $z=1+iy$ the $L_1$ norm of $f_\rho(z)$ is one by the imaginary powers in its density expression. Equivalently the two functions on the edges are the usual extremal interpolation functions of a unit positive density. Thus $F_t(z)$ is holomorphic, bounded by one on the strip by the edge estimates and three lines, and satisfies $F_t(z)=F_t(1-z)$.

For clarity on density, the perturbations just used are norm dense in the state space. Faithful states of finite relative entropy are dense by approximating vectors in standard form by $a'\Omega$ for bounded $a'$ in the commutant, normalizing and mixing with $\omega$. These approximants before mixing are dominated by multiples of $\omega$. The variational formula used in [entropy (3)](entropy.md) and the bounded-perturbation identity
$$
 D(\varphi\Vert\omega^h_{\rm norm})=
 D(\varphi\Vert\omega)-\varphi(h)+\log c_h
$$
give approximation of each such finite-entropy state by normalized modular-analytic perturbations by Pinsker's inequality. At every fixed real $0<s<1$ convergence of $F_t(s)$ then follows by continuity of positive powers into the corresponding Haagerup space. This avoids a boundary norm-continuity assumption on arbitrary relative modular imaginary powers.

To prove (5) on the dense class, $1-\Re F_t(z)$ is a bounded nonnegative harmonic function symmetric under $z\mapsto1-z$. For the real-axis restriction the two Poisson kernels can be combined against the data at $iy$ and their reflection. Their sum is
$$
 \frac{\sin(\pi s)\cosh(\pi y)}
      {\cosh^2(\pi y)-\cos^2(\pi s)}
 \ \ge\ \frac{\sin(\pi s)}{\cosh(\pi y)} .
$$
The right side is $\sin(\pi s)$ times the sum at $1/2$. The pairing is real for real $s$ by positivity. This proves (5), and density gives the general statement. Wang's Cayley-transform argument gives a stronger finite-step inequality. Only (5) will be used here.

### Energy on the escort vector

For $x\ge0$ bounded, nonzero and in the norm-generator domain, set $\mathcal Lx=\partial_t\Theta_t x|_{t=0^+}$. At $s\in(0,1)$ put
$$
 Z=\|x\|_{1/s,\omega},\qquad
 \rho=\left(h^{s/2}x h^{s/2}/Z\right)^{1/s}.
$$
Thus $j(x)=Z f_\rho(s)$, and $\rho^{1/2}$ is the natural vector of this normalized state. Taking the small-time limit of (5) gives
$$
 -\langle f_\rho(1-s),j(\mathcal Lx)\rangle/Z
 \ \ge\ \sin(\pi s)\langle\rho^{1/2},D\rho^{1/2}\rangle .
 \tag{6}
$$
Indeed at the midpoint the difference quotient increases to the spectral form of $D$ as $t\downarrow0$. In particular (6) proves finiteness of the form at the vector in (3). The entropy $D_M(\rho\Vert\omega)$ is consequently finite.

### Changing order backwards

For $0<\epsilon<1-s$ apply the norm-one dual test at $s+\epsilon$ built from the **same** $\rho$. Its value on $j(x)$ divided by $Z$ is
$$
 \operatorname{Tr}\rho^{1-s-\epsilon}h^{\epsilon/2}\rho^s h^{\epsilon/2}
 \ \ge\
 \left|\operatorname{Tr}\rho^{1-\epsilon/2}h^{\epsilon/2}\right|^2
 \ \ge\ e^{-\epsilon D_M(\rho\Vert\omega)} .
 \tag{7}
$$
The first expression is the squared $L_2$ norm of
$\rho^{(1-s-\epsilon)/2}h^{\epsilon/2}\rho^{s/2}$. Take its inner product with $\rho^{1/2}$ for the first inequality. The second follows by Jensen in the relative modular spectral measure. This is a lower bound, suited to increasing $s$.

Let $s$ run from $1/p$ up to $1/p_0$ and set
$$
 t(s)=a\int_s^{1/p_0}\frac{du}{\sin(\pi u)},\qquad
 x_s=\Theta_{t(s)}x_0 .
$$
Initially take a positive $x_0$ bounded below by a strictly positive constant, with orbit smooth in operator norm. Define $Z(s)=\|x_s\|_{1/s,\omega}$. At each $s$ use (7) for $x_s$, then add the first variation of $x_{s+\epsilon}-x_s$. For the latter term the test tends in the predual to $f_\rho(1-s)$, since it is the same interpolation family at a strictly interior parameter. This continuity also follows by approximating $\rho$ by the analytic perturbations above and log-convex interpolation on a smaller strip. Explicitly, differences of the analytic families tend to zero in $L_1$ uniformly on smaller strips by the norm-one strip bound and convergence on the interior real interval, using scalar Vitali on every sequence of norming functionals. Thus
$$
 \liminf_{\epsilon\downarrow0}\frac{\log Z(s+\epsilon)-\log Z(s)}{\epsilon}
 \ge -D_M(\rho\Vert\omega)
      -\frac{a}{\sin(\pi s)}
       \langle f_\rho(1-s),j(\mathcal Lx_s)\rangle/Z(s)
 \ge -b .
$$
The norm is continuous by interpolation log-convexity in $s$ and norm continuity of $x_s$. The lower right derivative comparison implies $\log Z(s)+bs$ is nondecreasing. For example add a strictly positive linear slope and rule out a maximum before the right endpoint on any subinterval. Integration gives (4) at the stated time, then contractivity handles larger times.

For a general bounded positive input use a smooth time average of $\Theta_u x$ supported at $u>0$ approaching zero, and add a small positive scalar. Such averages are norm smooth by translating the kernel, with the initial integral in the weak-* sense. They converge in symmetric $L_2$ by strong continuity. Uniform boundedness and interpolation give convergence at every fixed finite order. For the positive cone of the completed input space the same estimate follows by density of positive bounded tests and weak compactness of bounded sets in the reflexive output, identifying their limits in $L_1$. To see the density, separate from the closed cone by a real dual functional. Nonnegativity on $j(M_+)$ makes its predual density positive and hence its unsandwiched dual coordinate positive, so it cannot separate a positive element.

Finally apply the positive two-by-two matrix trick to the completed spaces. If $y$ is the Haagerup input coordinate of a general element, then
$$
 \begin{pmatrix}|y^*|&y\\y^*&|y|\end{pmatrix}\ge0 .
$$
The map acts completely positively at each fixed parameter by positive bounded approximation also for matrices. The diagonal output coordinates satisfy (4). Factoring the off-diagonal coordinate of the positive output matrix between the square roots of those diagonal coordinates and a contraction, then using Hölder, gives (4) with the original constant. Equivalently the positive block first lives at input order. Its diagonal entries at output order imply domination of the block by twice the corresponding diagonal matrix, hence membership at output order and the same factorization there. This completes the proof without a complete version of (3).

[Wang]: https://arxiv.org/abs/2611.21411
[Jen]: https://arxiv.org/abs/1609.08462v4
[BDL]: https://arxiv.org/abs/math-ph/0603083v2
