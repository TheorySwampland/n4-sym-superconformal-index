# A nonzero planar singularity invisible at every fixed OPE dimension

## Statement and limits of the result

This construction tests the passage from fixed-energy information to a planar answer. It works at the level of **four-dimensional thermal current two-point functions**. It does not implement the $\mathcal N=4$ operator algebra, its spectrum at finite coupling or the specified sphere Gibbs state. It is **not a counterexample to #116**.

Let $G^0$ be the free current reference of [the matrix comparison](comparison.md). For any $0<\epsilon<1$ we construct a sequence $G^N$ with the following properties. $N$ here is a sequence label.

* The tensors are real Euclidean, spatially isotropic, conserved, KMS and microcausal. Their complete matrix measures in both the physical and spatial reconstructions are between $1-\epsilon$ and $1+\epsilon$ times those of $G^0$ in quadratic form. The noncompact spatial mass at circle momentum $k$ is at least $|k|$. The vacuum singularity and current normalization are unchanged.
* At each $N$ the local expansion on the logarithmic bidisc is convergent. Every integer-dimension coefficient of the reference is unchanged, in all angular components. Changes only occur at dimensions in $\tfrac12+\mathbb Z$ above a threshold tending to infinity, and have twist tending to infinity. The integrated response at each $N$ extends across the whole closed corridor. On compact subsets of the local lifted bidisc the growth in rank is at most $\exp(C_K N)$.
* The integrated response converges on the physical strip with error $O_K(N^{-p})$ for **every** fixed $p$. The unintegrated limiting change is flat to all orders at Euclidean coincidence. Nevertheless after the strip limit and the specified continuation from within the corridor,
  $$
   C(z)=\frac{i\pi^2}{6(z-z_b)^3}+O(1+|\log|z-z_b||),
   \qquad z=1/2+i(1-\delta),\qquad \delta\downarrow0 .
   \tag{1}
  $$
  In particular the limiting function cannot extend to any of the requested neighborhoods. The negative powers agree with [the classical benchmark](https://github.com/TheorySwampland/n4-sym-superconformal-index/blob/deff057db34e1879e423103848639d32b9135b94/research/n4-sym-current-bounce-holomorphy/work/classical-benchmark.md). No meromorphicity of the residual term is asserted. The zero perturbation gives the regular alternative.

This strengthens a methodological warning from [the scalar construction for #117](../../n4-bounce-117-astra-20261211/work/locality.md), commit `567aa2daf0cf4b1bc30bfc61e94f55f675535190`. Here the obstruction is a singularity of the **strip limit** of the spatially integrated current. Blowup of a sequence of continued point values alone would not imply it. The construction uses a flat function of the radial separation, a product over thermal images, and simultaneous current matrix comparisons.

## Profile in the right half-plane

Set $\beta=1$, $\tau=1/2+iz$, $\tau_*=(-1+i)/2$. Choose a nonnegative smooth probability density supported in a sufficiently small compact interval of strictly positive numbers and let $a(r)$ be its Laplace transform. Thus $a(0)=1$, $a$ is entire, and $a$ and its derivatives are rapidly decreasing on $\Re r\ge0$ by integration by parts. Take the interval close enough to zero that $a$ is nonzero at $\tau_*,1+\tau_*,1-\tau_*$. Define
$$
 \begin{aligned}
 u(r)&=\exp[-r^{-1/2}a(r)],\\
 v(r)&=a(r)\left[
  e^{-\Lambda(r-\tau_*)}\sum_{j=0}^2 A_j(r-\tau_*)^{3/2+j}
 +e^{-\Lambda(r-\overline{\tau_*})}\sum_{j=0}^2
             \overline{A_j}(r-\overline{\tau_*})^{3/2+j}\right].
 \end{aligned}
 \tag{2}
$$
Use principal powers continued from the right. $\Lambda>0$ and the three complex coefficients will be fixed below. The function $u$ is flat at zero, uniformly on the closed right half-plane, since $\Re(r^{-1/2}a(r))\ge c|r|^{-1/2}$ there for small $r$. The function $u-1$ and all derivatives decrease rapidly at infinity on that half-plane. The same bounds for $v$ have constants at most a polynomial in $\Lambda$ times $e^{-\Lambda/2}$ if the $A_j$ grow polynomially.

We need finite-label approximants $u_N,v_N$ of special form
$$
 u_N(r)=r^{1/2}\int_0^{2N}e^{-rt}\psi_N(t)\,dt,\qquad
 v_N(r)=\int_0^{2N} e^{-rt}\gamma_N(t)\,dt .
 \tag{3}
$$
The entire factor of $u_N$ has a zero of order $h_N\to\infty$ at zero. The changes $u_N-u$ and $v_N-v$ are $O(N^{-p})$ for every fixed $p$ in every fixed polynomially weighted derivative norm on the closed right half-plane, for sufficiently large $N$ depending on the norm. For $u_N$ the same approximation near zero holds with any fixed number of additional inverse powers of $r$.

Here are details. The boundary values of $u-1$ and $v$ on the imaginary axis are Schwartz. Their inverse Fourier transforms $f,\gamma$ are Schwartz supported on $[0,\infty)$ and give the Laplace representations on $\Re r>0$. Indeed translate the boundary line to $\Re r=b>0$ by Cauchy's theorem. The Fourier inversion for that line multiplies the inverse by $e^{-bt}$, and the bounds as $b\to\infty$ imply zero on $t<0$. Also $\int f=-1$ and $\int t^k f(t)\,dt=0$ for $k\ge1$ by flatness at zero. Thus
$$
 r^{-1/2}u(r)=\int_0^\infty e^{-rt}\psi(t)\,dt,\qquad
 \psi=q+q*f,\quad q(t)=\frac{\mathbf1_{t>0}}{\sqrt{\pi t}} .
$$
At the origin $\psi$ is locally integrable. At infinity it decreases rapidly with all derivatives. For the latter claim split the convolution at $t/2$, expanding $(t-s)^{-1/2}$ to any order on $s\le t/2$ and using rapid decay of $f$ on the rest. The first term cancels $q$ and all higher moments vanish. For derivatives one can put the derivatives on $f$ and integrate its moments by parts, with the same cancellation of the corresponding derivative of $q$. All nonnegative moments of $\psi$ vanish by flatness of $r^{-1/2}u(r)$ at zero.

Multiply $\psi,\gamma$ by a smooth cutoff equal to one on $[0,N]$ and zero after $2N$. This suffices for $\gamma_N$. For $\psi_N$ restore the first $h$ zero moments by adding a polynomial of degree at most $h-1$ times a fixed nonnegative nonzero bump in $(1,2)$. The moment matrix is positive definite on polynomials. For each fixed $h$ the corrections and the removed tails are smaller than every power of $1/N$ in any fixed Schwartz norm away from zero. Choose $h=h_N\to\infty$ sufficiently slowly, for example increasing to $h$ only once errors through order and weight $h$ are below $N^{-h}$ for all subsequent $N$ at that fixed $h$. The Laplace transform bounds follow by integration by parts at infinity and the matching moments with Taylor's formula at zero. Both $\psi_N$ and $\gamma_N$ have bounded $L^1$ norms. This proves all the assertions about (3).

## A periodic scalar and the conserved tensor

Use the spatial radius $r=|\mathbf x|$ and put
$$
 r_m=\sqrt{(\tau+m)^2+\mathbf x^2},\qquad m\in\mathbb Z .
$$
For complex spatial coordinates $\mathbf x^2$ denotes the bilinear square. Start with positive roots at real Euclidean configurations. Set
$$
 D_N(\tau,\mathbf x)=
 \left(\prod_{m\in\mathbb Z}u_N(r_m)\right)
 \sum_{j\in\mathbb Z} v_N(r_j)\,a(r_{j-1})\,a(r_{j+1}),
 \qquad G^N=G^0+\mathcal L D_N ,
 \tag{4}
$$
where $\mathcal L$ is [the sixth-order conserved operator (1)](comparison.md#reference-and-operator). Use $D$ for the same expression with $u,v$. The images make (4) periodic and even in $\tau$. The three distinct factors in each term of the sum ensure rapid decay also on the spatial transfer boundary. All terms are real on the Euclidean section. For the finitely many small $N$ not meeting the bounds below, set the perturbation to zero.

On the lifted unit bidisc $Z=\tau+ir,\ W=\tau-ir$, each root with $m\ne0$ has positive real part: take the two square roots of $\operatorname{sgn}(m)(m+Z)$ and $\operatorname{sgn}(m)(m+W)$ and multiply them. Their arguments have sum strictly between $-\pi/2$ and $\pi/2$. Image products and sums away from the zero image converge normally by the rapid bounds. The zero root is $\rho=\sqrt{ZW}$ on the chosen lift. It contributes the factor $\rho^{1/2}$ times an entire function vanishing to order at least $h_N$. All other dependence is analytic in $\rho,\tau,r^2$ near zero and extends by the power series on strict subdomains. This follows by separating the finitely many terms involving $r_0$ and expanding the other analytic functions in $Z,W$. Only $r_0$ can sample the left half-plane. Equation (3) gives at most exponential growth $\exp(C_K N)$ on any fixed compact of the lift, also after differentiation.

In particular before applying $\mathcal L$ each term is a half-integer power of $\rho$ of order at least $h_N+1/2$ times a Cartesian polynomial. After the six derivatives and stripping $\rho^{-6}$ the dimensions are still half-integers at least $h_N+1/2$. For a polynomial of degree $d$ the angular degree after differentiation is at most $d+6$, so dimension minus angular degree is at least $h_N+1/2-6$. One may first decompose the scalar $\partial_\tau^2\square D_N$ into even harmonics and then apply $\delta_{\mu\nu}\square-\partial_\mu\partial_\nu$ to each. This gives homogeneous conserved structures at the indicated dimensions with twists above the unitary lower bound. These are properties of the local two-point expansion, without specifying a unitary four-point completion of its exchanged operators. The limiting deformation involving $u$ is flat at Euclidean coincidence. It can be nonzero on the punctured Euclidean domain despite this fact.

## Bounds in both spectral representations

We prove (2)–(3) of [the comparison](comparison.md#reference-and-operator) with constants tending to zero as $\Lambda$ grows, first for $D$ and then for all sufficiently large labels. The following estimates with any fixed finite number of derivatives are uniform in large $N$. For any fixed order, differences from the limiting expression are $O(N^{-p})$ for every fixed $p$ with $\Lambda$ fixed. In differentiating a summand group the factors $u_N(r_m)$ with $v_N(r_m)$ or $a(r_m)$ when present. Derivatives of the square root at zero then cause no difficulty. The vanishing order in (3) tends to infinity and $u$ is flat. All estimates linear in $v$ have constants bounded by a polynomial in $\Lambda$ times $e^{-\Lambda/2}$ for (2).

### Physical time

Use the whole closed thermal tube
$$
 \tau=s+it,\qquad 0\le s\le1,\qquad
 \mathbf x=\mathbf y+i\mathbf b,\qquad |\mathbf b|\le\min(s,1-s).
$$
Every square root is taken from the right half-plane. In the interior the radicand avoids the nonpositive real axis: if its imaginary part vanishes, then $(s+m)t=-\mathbf y\cdot\mathbf b$, hence $|t|\le|\mathbf y|$, and the real part is positive. At the boundary use the corresponding one-sided values, with flatness to the required order when a root is zero.

Here $|r_m|\ge c(1+|m|)$ for $|m|\ge3$. In fact write $d_m=s+m$. If $2|t|\le\sqrt{d_m^2+|\mathbf y|^2}$ use the real part of $r_m^2$. Otherwise $|\mathbf y|\le2|t|$ and $|\Im r_m^2|\ge 2(|d_m|-1)|t|$. Thus the product in (4) is uniformly bounded, using $\prod(1+|u_N-1|)$, and the sum converges. For $|\mathbf y|>2|t|$ with $|\mathbf y|$ large every $|r_m|$ is at least $c|\mathbf y|$. For $|t|$ large the difference of the imaginary parts of $r_m^2$ and $r_l^2$ is $2(m-l)t$. Hence at most one of the three distinct indices in a summand has $|r_m|<\sqrt{|t|/2}$. These estimates give rapid decrease in $(t,\mathbf y)$ after summing. They apply with the polynomial costs of any fixed differentiation, since the profiles decrease to arbitrary order at large argument and the grouped factors control small roots. More explicitly each differentiated argument squared contributes at most a polynomial in $1+|m|+|t|+|\mathbf y|$; the large-index decay absorbs powers of $|m|$ and leaves a summable majorant. The remaining polynomial is absorbed by one large root in the three factors. For a differentiated product one sums over at most the number of differentiated indices, with the other factors bounded by the preceding product estimate.

Taking the midpoint Fourier transform, shift the contour in $(t,\mathbf y)$ by the allowed imaginary displacements, approaching boundary values from inside. The support function of $|s-1/2|+|\mathbf b|\le1/2$ is $\max(|\omega|,P)/2$. Integration by parts on the shifted lines therefore proves (2) of the comparison, with any fixed polynomial denominator. Periodicity and evenness give the KMS relation, including exchange of tensor indices. For real spacelike separations the zero-image root has matching boundary values at $\Re\tau=0$ on both sides. Every other image is analytic there. The commutator thus vanishes on the open spacelike region, also after applying (1) of the comparison.

### Spatial transfer

For the circle coefficient $D_n(r)$ of $D$ or $D_N$, the function $rD_n(r)$ is holomorphic in $\Re r>0$. Shift $\tau$ in a period integral by $-i\operatorname{sgn}(k)b$ with $0\le b<\Re r$, $k=2\pi n$. The two factors $\tau+m\pm ir$ have imaginary parts of opposite signs. Their product has a root of positive real part. For real $s=\Re\tau$,
$$
 |r_m|\ \ge\ \min(|s+m-\Im r|,|s+m+\Im r|).
$$
Thus $\sum_m(1+|r_m|)^{-p}$ is uniformly bounded for $p>1$, by the two translates of a summable lattice majorant. The image expression is uniformly bounded on this whole domain. Letting $b\uparrow\Re r$ gives
$$
 |r D_n(r)|\le C |r| e^{-|k|\Re r}.
 \tag{5}
$$

At $r=iy+0$, $\tau$ real, $r_m^2=(\tau+m)^2-y^2$ with the boundary prescription from $\Re r>0$. For $|y|$ large, at most two indices have $\min(|\tau+m-y|,|\tau+m+y|)<1/4$. All others have $|r_m|\ge\sqrt{|y|/4}$. Each summand has three distinct profile factors, hence rapid decay in $y$. As in the time estimate, this holds after any required fixed number of derivatives, also at zeros by grouping. Powers of $|m|$ from derivatives are absorbed by the translated lattice bounds and powers of $1+|y|$. Consequently $iyD_n(iy+0)$ has a continuous inverse Fourier density $b_n(M)$ bounded by $C(1+|M|)^{-12}$ uniformly in $n$. Explicitly use $(2\pi)^{-1}\int e^{iyM}iyD_n(iy+0)\,dy$, integrating by parts sufficiently many times.

The density vanishes for $M<|k|$ by (5). To see this distributionally, pair with a smooth compactly supported test below $|k|$, move the inverse transform to $\Re r=B$, and let $B\to\infty$. The transformed test is rapidly decreasing in $\Im r$, with at most polynomial losses in $B$ times $e^{B\sup\operatorname{supp}}$ where the supremum is that of the test's support. Bound (5) dominates this. The same contour shift at finite $B$ gives the Laplace representation (3) of the comparison. Evenness and reality give real densities. These arguments only use a fixed finite number of boundary derivatives to obtain the stated power bound.

This proves the spectral hypotheses for the tensor comparison. Taking $\Lambda$ large, then $N$ sufficiently large, gives the advertised arbitrarily small relative matrix bounds. The powers of the Laplacians, together with (5), matter at threshold. No positivity is inferred merely from small pointwise changes in Euclidean position space.

## The integrated strip limit

By the time bounds the deformation and its fixed derivatives decay at spatial infinity uniformly on strip compacta. Its integrated $11$ component is exactly
$$
 4\pi\partial_\tau^6\int_0^\infty r^2D_N(\tau,r)\,dr,
 \tag{6}
$$
since all terms with spatial derivatives integrate to zero on the full space by a vanishing surface term. This computes the prescribed ball limit. The free reference has the usual convergent separated spatial integral, with at worst $r^{-4}$ decay from its bosonic zero mode. The finite-label continuation follows from [the cross theorem](cross.md) using the lifted local expansion, tensor conservation and positive transfer just proved. Equivalently the scalar deformation can be continued by the contour below where it is needed. The free normalized answer is independent of the color multiplicity and is regular on the attached tube.

Taking the limit in (6) on the strip simply replaces $D_N$ by $D$ with error smaller than any fixed inverse power of the label, including for the six derivatives. This assertion is only on strip compacta. In particular we do **not** evaluate (3) in the left half-plane and then take the limit there.

## Continuation on the specified path

Write $\tau=s+i/2$. Start at $s=1/8$, still on the prescribed strip, and decrease $s$ to $-1/2$ from above. For the limiting integral in (6) deform the spatial ray to
$$
 r=iy,\quad 0\le y\le3/5,\qquad
 r=x+3i/5,\quad 0\le x<\infty .
 \tag{7}
$$
On the seed this follows by ordinary deformation in the intervening band. For $m\ne0$, $r_m$ stays in the right half-plane on (7). Indeed $s+m>0$ for $m\ge1$ and the imaginary part of $r_m^2$ then stays positive. For $m\le-1$, $|s+m|\ge7/8>3/5$, so any crossing of the real axis by $r_m^2$ is at a positive point. This follows by substituting $x=-(s+m)/(2b)$ for a horizontal segment of height $b>0$.

Use $r_0=\tau$ at the initial endpoint $r=0$ of (7). Along the imaginary segment the root has positive imaginary part. On the horizontal segment, for $s<0$, the real crossing of its square is negative since $|s|<3/5$. It follows the upper root continuously into the right half-plane, retaining positive imaginary part. For $s\ge0$ the upper determination is immediate. The cut of $(r_0-\tau_*)^{3/2+j}$ would require $\Im r_0=1/2,\ \Re r_0\le-1/2$, hence $\Im r_0^2\le-1/2$. But this last imaginary part is $s$ on the first piece and $s+6x/5$ on the second. Equality with the cut at $s=-1/2$ on the first piece requires $r_0=\tau_*$ and $y=0$. The conjugate cut is never met. Thus (7) gives holomorphic neighborhoods of every point of the path before the endpoint. The horizontal tail decays normally, since all roots there eventually have large positive real parts with summable image bounds. The only nonregular contribution at the endpoint is the $j=0$ **image** of the sum in (4), near $r=0$. All occurrences of $u$ and $a$ there are analytic and nonzero at the endpoint. The infinite product is nonzero because its deviations from one are summable and no factor vanishes.

## Local singular term

Set $\tau=\tau_*+\delta$, $\delta>0$. On the first piece of (7), put
$$
 f(\delta,y)=\sqrt{\tau^2-y^2}-\tau_*
     =\delta+c_* y^2+O((|\delta|+y^2)y^2),\qquad
 c_*=-1/(2\tau_*)=(1+i)/2 .
$$
The contribution before the prefactor $4\pi$ and derivatives is locally the sum, for $j=0,1,2$, of
$$
 -i A_j\int_0^{y_0} y^2 f(\delta,y)^{3/2+j}
                         g(\delta,y^2)\,dy ,
$$
where $g$ is analytic with
$$
 g(0,0)=\left.\prod_m u(r_m)\right|_{r=0,\tau=\tau_*}
                 a(\tau_*)a(1+\tau_*)a(1-\tau_*)\ne0 .
$$
It includes $e^{-\Lambda f}$, whose Taylor coefficients of each fixed order are polynomial in $\Lambda$. The other cut of $v$ is regular here and its contribution is bounded as $\delta\downarrow0$ for fixed $\Lambda$.

After the six derivatives, the term from $A_j$ starts with $\delta^{j-3}$ and its coefficient, including $4\pi$, is
$$
 B_j A_j,\qquad
 B_j=-2\pi i\,g(0,0)c_*^{-3/2}
       (3/2+j)^{\underline6}
       \frac{\Gamma(3/2)\Gamma(3-j)}{\Gamma(9/2-j)}\ne0 ,
 \tag{8}
$$
where $x^{\underline6}=\prod_{l=0}^5(x-l)$. This follows from the leading power $(\delta+c_*y^2)^{j-9/2}$ and the beta integral after scaling $y=\sqrt\delta\,t$. The beta integral for $\Re c_*>0$ follows by analytic continuation from positive real $c_*$.

For precision, assign degree one to $\delta$ and $y^2$. In the differentiated integrand before the factor $y^2$, expand through degree $-5/2$. This is valid uniformly since $|\delta+c_*y^2|\ge c(\delta+y^2)$, the nonlinear correction starts at degree two and $y_0$ is small. Taylor expansion of the analytic coefficients and the binomial expansion of the powers leave an error $O((\delta+y^2)^{-3/2})$. This error integrates against $y^2dy$ to $O(1+|\log\delta|)$. Each retained homogeneous term can be integrated up to infinity after scaling, with only a bounded error from replacing the upper limit, because its degree is below $-3/2$. Thus the negative powers are precisely among $\delta^{-3},\delta^{-2},\delta^{-1}$.

The three coefficients depend triangularly on $A_0,A_1,A_2$ with diagonal (8) independent of $\Lambda$. Fix them successively to give $\pi^2/6,0,0$ in the $\delta$ variable. The required $A_j$ grow at most polynomially in $\Lambda$. This validates the smallness choice in both spectral estimates. Since $z-z_b=-i\delta$, the resulting expansion is (1). No term from the rest of the contour can cancel its leading coefficient.

## Implication for the search

For every fixed energy cutoff the deformation eventually contributes zero to the signed thermal coefficient tests below the cutoff. Even an all-orders expansion in inverse rank on the strip, positive spectra in both quantizations and matching every integer power do not close the high-energy step in this class. The signed tail estimators in [the distribution theorem](signed.md) and [the resolvent test](resolvent.md) cannot be bounded on a subsequence for the singular model, since their proofs at fixed parameters would give the forbidden continuation.

This example does not independently impose vacuum superconformal sum rules, actual finite-coupling anomalous dimensions, higher-point consistency, or the sphere preparation of the thermal state. It gives no reason to change the answer for SYM in either direction. It isolates the need to exploit additional dynamical information when using a fixed-energy argument.
