# What fixed two-ball character bounds miss

## A permutation construction

This is an obstruction to a geometry-only estimate for [the thermal comparison](transfer.md), together with a rigidity test for proposed bounds on [the three-region constant](entropy.md). It does not change the gauge theory of [#117](../input/problem.md). In fact the example has only linear growth of the local entropy in its central charge. It does **not** exclude a polynomial bound using that charge, a bound on the small-inverse-temperature growth rate of the character, or additional SYM information.

Take a bosonic four-dimensional conformal vacuum net with Hilbert space $\mathcal H$, cyclic and separating vacuum $\Omega$ on diamonds, geometric modular action, compact energy $D\ge0$ with simple vacuum at zero, and finite $Z(s)=\operatorname{Tr} e^{-sD}$ for all $s>0$. A nontrivial free conformal real scalar suffices throughout the thermal example. Take $m$ copies, use the diagonal spacetime action, and retain the fixed algebra of permutations on each region in its **vacuum representation**. More precisely,
$$
 P_m=\frac1{m!}\sum_{\pi\in S_m}U_\pi,\qquad
 \mathcal H_m=P_m\mathcal H^{\otimes m}=\operatorname{Sym}^m\mathcal H,\qquad
 A_m=\left.(A^{\bar\otimes m})^{S_m}\right|_{\mathcal H_m}.
$$
For local $A$ the representation is faithful, since a fixed element annihilating the vacuum vanishes by separation in the full product. It is normal, and its inverse on its range is normal. Averaging $a\Omega^{\otimes m}$ over the permutations gives a dense set in $\mathcal H_m$, hence cyclicity. The product modular group preserves the fixed algebra and the vacuum, so is its modular group on the restricted representation by the KMS identity. Equivalently, the Tomita graph on the invariant space is the restriction of the original graph, by averaging a graph core. The construction only uses local commuting algebras and their vacuum modular data. It does not require a claim about added charged sectors or a sum over extra sectors of a gauged theory.

At every fixed $s>0$ the ordinary character of the vacuum representation satisfies
$$
 Z_m(s)=\operatorname{Tr}_{\mathcal H_m}e^{-s\sum_i D_i}
 \le \prod_{E>0}(1-e^{-sE})^{-g_E}<\infty,\qquad g_E=\dim\ker(D-E).
 \tag{1}
$$
Indeed the vacuum occupation fills all unused slots and dropping the upper bound on total excited occupation gives the product. Its logarithm converges by the gap and $Z(s)<\infty$. Thus a **single** finite-valued envelope works at every fixed positive inverse temperature simultaneously. This includes all fixed-separation vacuum order-two two-ball bounds from [the sewing identity](ball.md). Inclusion of a geometric opposite algebra in the actual commutant suffices by data processing. For a fixed split pair in the seed the corresponding pair remains split after this construction. The fixed algebras are subalgebras of the split product, and restriction to $\mathcal H_m$ on their join is faithful by separation on a containing diamond or by cyclicity of a diamond in the collar.

## The other limit

At a fixed integer $m$ first send $s=\beta/R_{\rm sphere}$ to zero in the **ordinary** trace on $\mathcal H_m$. Let $\rho_s=e^{-sD}/Z(s)$. For uniformly bounded operators $X_i$ on the seed copy,
$$
 \left|\operatorname{Tr}\left[U_\pi \bigotimes_i(\rho_s X_i)\right]\right|
 \le \prod_i\|X_i\|
       \prod_{\text{cycles }c\text{ of }\pi}
              \frac{Z(|c|s)}{Z(s)^{|c|}} .
$$
Expand in a basis around each cycle and use Schatten Hölder with exponent the cycle length. A length $\ell\ge2$ costs at most $Z(s)^{1-\ell}\to0$ by monotonicity and infinite dimension. Therefore only the identity permutation survives after normalization by $\operatorname{Tr}P_m\rho_s^{\otimes m}\to1/m!$. The local spherical tests may depend on $s$. No estimate uniform in $m$ is needed or inferred.

Suppose the seed sphere Gibbs states converge on the local tests to $\varphi_\beta$. On symmetrizations of finite products the flat limit is exactly $\varphi_\beta^{\otimes m}$ restricted to the fixed algebra. On the norm closure this follows by uniform approximation. When using local von Neumann algebras, take the locally normal extension, assuming local normality of the seed state and of the limiting prescription. Uniqueness follows from weak density after averaging. In the explicit lower bound below only a single commuting measurement and its finite products are required, so no von Neumann limit assumption is needed for that bound.

For any diamond and any $q>1$, including the possibility of infinity,
$$
 \boxed{\displaystyle
 \widetilde D_q^{A_m}(\varphi_{\beta,m}\Vert\omega_m)
 =m\,\widetilde D_q^A(\varphi_\beta\Vert\omega).}
 \tag{2}
$$
The same holds for ordinary relative entropy. Both product states on the full algebra are invariant, so precomposing their restrictions with the normal permutation average restores them exactly. Data processing in both directions gives equality to the unrestricted product divergence. Additivity follows from the tensor product density formula, or the product relative modular operator for ordinary entropy. The projection used in (1) is essential for the character estimate. It causes no entropy loss in (2).

For concreteness, at $\beta=1$ take the free real conformal scalar normalized to vacuum kernel $1/|x|^2$. Its separated Euclidean thermal kernel on the unit-time-period flat cylinder is the image sum. This follows by the Gaussian oscillator trace followed by summing the Bose factors. On a sphere of radius $R$ the corresponding vacuum kernel is
$$
 [2R^2(\cosh(\tau/R)-\cos(\ell/R))]^{-1}
$$
at geodesic separation $\ell$, by conformal transformation. The exact ordinary thermal kernel is again its image sum. At time zero the nonzero images converge locally uniformly to the flat ones by the $1/n^2$ bound. The unshifted singularity is locally integrable in three spatial dimensions. Thus for a smooth nonnegative spatial test $f$ of integral one supported inside the unit ball, use the time-zero smear with $f_r(\mathbf x)=r^{-2}f(\mathbf x/r)$ in a diamond of radius $r$. Its vacuum variance is constant and its thermal variance increment is
$$
 r^2\int f(\mathbf x)f(\mathbf y)
       \sum_{n\ne0}\frac{d^3x\,d^3y}{n^2+r^2|\mathbf x-\mathbf y|^2}
 =\frac{\pi^2}{3}r^2+O(r^4).
$$
The bounded effect $(1+\cos\Phi(f_r))/2$ therefore has vacuum and thermal probabilities differing by at least $b r^2$ at small $r$, by the centered Gaussian characteristic function. Measure just the number of successes among the $m$ copies, an invariant measurement. The relative entropy of the two binomial laws is $m$ times the Bernoulli divergence. By Pinsker, the local entropy and all higher sandwiched divergences are at least $2 b^2 m r^4$. This gives an explicit obstruction even on the fixed algebra at radii tending to zero more slowly than $m^{-1/4}$. The total stress tensor is the sum and the central charge grows linearly in $m$.

## Consequence for the three-cap test

For the same cap arrangement as in [entropy (1)](entropy.md), let $\Xi_{\alpha,m}$ denote the constant of the fixed net. Then
$$
 \boxed{\displaystyle \Xi_{\alpha,m}\ge \Xi_{\alpha,1}^m .}
 \tag{3}
$$
Indeed for positive bounded $x_j$ use the invariant tests $x_j^{\otimes m}$. The numerator is the $m$-th power of the original vacuum expectation. The symmetric embedding is $\Delta_{A_j}^{1/4}x_j\Omega$ on each leg. Its tensor power is already invariant and equals the embedded vector in the fixed representation by the modular restriction above. Taking the supremum proves (3).

Thus a uniform bound based only on a common envelope such as (1), or even a bound polynomial in the total central charge valid for **all such nets** at a fixed angle with the envelope fixed, would force the sharp assertion $\Xi_{\alpha,1}=1$ on every seed. Equation (3) does not prove that sharp assertion and gives no obstruction to a theorem for the specific simple gauge family. The three-cap problem is a product estimate and cannot be identified with (2).

## A geometric check on the number of caps

One can show that a direct extension to four caps fails already for the four-dimensional free conformal real scalar. In three spacetime dimensions the analogous three-cap product estimate fails. Neither is a violation for the three caps in four dimensions.

Use $n$ caps with the centers of [entropy](entropy.md) but with $u_j$ the vertices of a regular simplex of $n$ points. Stereographic projection from $-n_0$ gives equal spatial balls of radius $R$ centered at $L u_j$ with $h=L/R=\cot\alpha$. In fact $R=\sin\alpha/(\sin\alpha+\cos\alpha)$ and $L=1-R$. Put $a=\sqrt{2n/(n-1)}$, so the center spacing is $aL$. Strict separation means $h>2/a$.

Take the free scalar of dimension $\Delta=(d-2)/2$ in spacetime dimension $d$, with two-point function $|x-y|^{-2\Delta}$ at time zero. Take equal smooth unit-mass time-zero smears $F_j$ centered near $(L-tR)u_j$, $0<t<1$, with small support and profiles related by rotations. Use $x_j=\exp(\lambda F_j)$ by bounded positive spectral truncation. For the Gaussian field the ratio defining the $n$-factor test tends, at fixed $\lambda$, to
$$
 \exp\!\left[\lambda^2\left(
 \sum_{i<j}\langle F_i F_j\rangle
 -\frac12\sum_j\langle F_j J_j F_j J_j\rangle\right)\right].
$$
Indeed $\|i_j(x_j)\|_2^2=\omega(x_j J_j x_j J_j)$, with $J_j$ the vacuum modular conjugation. The unsmeared self-variance at fixed smoothing cancels by the Gaussian exponential formula. Truncations converge in the paired expectations by ordinary Gaussian integration on the commuting fields. For these free fields $J_j$ takes time-zero fields to the Kelvin-reflected fields with the conformal factor. This also follows by mapping the ball to a half-space and using wedge reflection, then mapping back. See [Hislop–Longo](https://projecteuclid.org/journals/communications-in-mathematical-physics/volume-84/issue-1/Modular-structure-of-the-local-algebras-associated-with-the-free/cmp/1103921046.pdf) for the double-cone modular geometry.

As the supports shrink, the cross covariance tends to $[aR(h-t)]^{-2\Delta}$, and the reflected covariance tends to $[R(1-t^2)]^{-2\Delta}$. For the latter the distance to the image is $R(t^{-1}-t)$ and the field factor is $t^{-2\Delta}$. With $t=h-\sqrt{h^2-1}$ a sufficient condition for the exponent to be strictly positive is exactly
$$
 (n-1)(2t/a)^{2\Delta}>1 .
$$
Choose fixed smooth tests once this holds and send $\lambda$ to infinity. This proves an infinite product constant in the following open ranges:
$$
 \begin{array}{c|c|c}
 d& n& h=\cot\alpha\\ \hline
 4&4& \sqrt{3/2}<h<11/(6\sqrt2)\\
 3&3& 2/\sqrt3<h<19/(8\sqrt3).
 \end{array}
$$
For $d=4,n=3$ the left side is at most $8/9$ in this family of concentrated tests. It proves neither violation nor the sharp bound for the actual geometry. The restriction to three rather than four caps matters when seeking a dimension-independent entropy inequality by vacuum products.
