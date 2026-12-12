# The first return from a regular singular end

Here the objective is to identify an actual singularity of the boundary kernel, including its leading coefficient. In [the application](turning.md) the end is a simple turning point of the fixed-temperature Maxwell model. This argument does not use high-frequency WKB or a frequency-contour approximation. It also works with extra channels under the endpoint hypotheses below. We do **not** know that the exact finite-tension problem has such an end.

## Analyticity of a separated wave response

We first make explicit a point about [the wave construction](wave.md). We use its equation (2) and first-channel normalization, for each fixed finite system. Let $\mathcal R^{\rm w}$ be the unscaled output kernel, the coefficient of $x^{3/2}$ for input coefficient $x^{-1/2}$. A branch on the real axis at positive times is understood in distributions. Suppose the regular part $B$ is holomorphic near the straight spatial segments $[0,\zeta]$, except for the allowed sectors at zero, and the segments vary continuously from a positive real starting segment. Assume the boundedness and first-column and first-row conditions at zero there. Then $\mathcal R^{\rm w}$ continues holomorphically at $t=2\zeta$ along this path. The positive real seed can be any time with these properties.

Here is also a curved-path version. Use an interval of length $2l$ in the real $T$ coordinate, with input and output supports in small neighborhoods of $T=s_0$ and $T=s_0+2$, lying strictly inside the interval. Take $l$ slightly greater than one. As in [the characteristic change](wave.md#two-characteristics) use $\gamma(u)$ on the corresponding half interval. For the curved version require all forward differences to be in the indicated coefficient domain, divided differences bounded away from zero and $\gamma$ smooth. We assume $\gamma$ locally affine at the two supports, of the form
$$
 \gamma(u)=\zeta_1(u-s_0/2)\quad\text{near }s_0/2,\qquad
 \gamma(u)=\zeta+\zeta_1(u-s_0/2-1)\quad\text{near }s_0/2+1 .
 \tag{1}
$$
A common additive constant is immaterial. The slope $\zeta_1\ne0$ can be changed during deformation. The same conclusion holds for deformations from a strictly increasing real path, including continuous paths of such curves covered by analytic parameter charts. In applications the paths depend linearly on finitely many complex parameters. Neighborhoods of the two supports may be reduced along a compact continuation. In a straight path the slight extension of the interval is possible by openness.

To prove the assertions, let $K$ be the distribution kernel of [the bilinear pairing (5)](wave.md#separated-boundary-pairing), on these two time intervals. It is holomorphic as a distribution of locally bounded order in the path parameters. Indeed the $L^1 L^2$ estimates for the two forcing terms cost at most four derivatives of the tests, and bounded perturbations have a normally convergent Volterra expansion. To pass from separated tests to a general test one may expand the latter on a slightly larger rectangle in Fourier series and multiply by two cutoffs. The coefficients decay to arbitrary order and the estimates have polynomial cost in each frequency.

For a real increasing curve the pairing kernel, written with variables $T,S$ near the two centers, is
$$
 K(T,S)=\zeta_1^3\mathcal R^{\rm w}(2\zeta+\zeta_1(T-S-2)).
 \tag{2}
$$
This is exactly the change of source and receiver variables in [the Green identity](wave.md#separated-boundary-pairing). In particular it is stationary on the rectangle. Allow independent small changes of $\zeta,\zeta_1$ using smooth functions equal to the required affine terms near the ends. The identities
$$
 (\partial_T+\partial_S)K=0,\qquad
 \partial_\zeta K=2\zeta_1^{-1}\partial_T K,\qquad
 \zeta_1\partial_{\zeta_1}K=3K+(T-S-2)\partial_T K
 \tag{3}
$$
and vanishing derivatives in all parameters that preserve (1) continue from the real set by uniqueness. Alternatively for a straight path through the origin with $\zeta_1=\zeta$, the single scaling identity is $\zeta\partial_\zeta K=(3+(T-S)\partial_T)K$.

For clarity, stationarity gives a distribution $k(y)$ in $y=T-S-2$ on a smaller interval. This follows by using the second coordinate $S$ and integrating against one test of integral one in that coordinate. Cauchy estimates on a parameter disc at fixed $\zeta_1$ now bound $\partial_y^n k$ in a fixed negative Sobolev norm by $A B^n n!$ on that interval. A local Sobolev estimate gives pointwise bounds of the same kind on a smaller interval. For example bound the supremum on a compact subinterval by the sum of the $H^{-d}$ norms of derivatives through order $d+1$ on a larger interval, using a cutoff and the one-dimensional Fourier inequality. Apply this to each derivative and absorb the fixed power of $n+1$ by increasing $B$. Thus (2) is an identity of analytic germs and $\zeta_1^{-3} k(0)$ continues the point value at $2\zeta$. At chart changes one can include the two parameter sets in their common linear span, or use (3) and agreement of the pairings at the shared curve. This proves the assertions. This argument needs only separated boundary tests and gives the physical real-time germ itself.

## Endpoint hypothesis

Let $b\ne0$ and rotate and rescale the straight segment by $x=bX$, $t=bT$. In the rescaled wave problem put $V(X)=b^2 V^{\rm phys}(b X)$, $0<X<1$. Assume the preceding analytic identification for all shorter straight segments, with a connecting path from a real seed. At $X=0$ suppose
$$
 V(X)=C/X^2+O(1),\qquad C_{11}=3/4,
$$
where $C$ is diagonal real, $C\ge 3/4$, and the bounded remainder in the first column and row is $O(|X|^\eta)$ for some $\eta>0$. At the other end assume
$$
 V(X)=L/(1-X)^2+O(|1-X|^{-2+\alpha}),\qquad \alpha>0 .
 \tag{4}
$$
Take $L$ real symmetric with eigenvalues strictly above $-1/4$. For the basic formula suppose $e_1$ is an eigenvector with eigenvalue $\nu^2-1/4$, $\nu>0$. Both estimates are holomorphic sector estimates in a fixed acute cone about the incoming real interval at each end. Elsewhere we need holomorphy in a neighborhood of the interval. There is no size bound on the remainder uniform in coupling. An off-diagonal remainder strictly below inverse-square order is allowed. The system need only be finite for each fixed label.

Then in the continuation specified above, as $T=2-h$, $h\downarrow0$,
$$
 \boxed{\displaystyle
 b^3\mathcal R^{\rm w}(bT)=
        -\frac{\cos\pi\nu}{(T-2)^3}
        +O\left(h^{-3} e_\alpha(h)\right),\qquad
 e_\alpha(h)=h+\int_0^1 d^{-1+\alpha}\min(1,h/d)\,dd .}
 \tag{5}
$$
In particular $e_\alpha(h)$ is $O(h^\alpha)$ for $0<\alpha<1$, $O(h(1+|\log h|))$ at one and $O(h)$ above one. The estimate holds also on small complex discs of radius $c h$ around $2-h$ after subtracting the indicated leading term. Thus if $\cos\pi\nu\ne0$, there is an actual obstruction at $2b$. The conclusion concerns the incident branch. It need not be a meromorphic pole in a punctured disc.

## An exactly soluble reference

On the first component use
$$
 H_\nu=-\partial_X^2+k^2\left[
       \frac{3}{4\sin^2(kX)}
       +\frac{\nu^2-1/4}{\cos^2(kX)}\right],
 \qquad k=\pi/2 ,
 \tag{6}
$$
with Friedrichs conditions. Its constant regular term at zero is not generally zero. For the comparison of lifted solutions below we will handle that constant explicitly. Put $p_n=(\sin kX)^{3/2}(\cos kX)^{\nu+1/2} P_n^{(1,\nu)}(\cos 2kX)$. By the Jacobi equation and orthogonality its frequencies and norms are
$$
 \omega_n=k(2n+\nu+2),\qquad
 \|p_n\|^2=\frac{n+1}{2k(2n+\nu+2)(n+\nu+1)} .
$$
These identities also follow by substitution, with orthogonality weight $(1-z)(1+z)^\nu dz$ for $z=\cos 2kX$. Polynomials are dense for this positive integrable weight. For the unit eigenfunction the coefficient $a_n$ at $X^{3/2}$ therefore satisfies
$$
 a_n^2=2k^4(2n+\nu+2)(n+\nu+1)(n+1).
$$
Integration against the wave equation gives the scalar force $2a_n f$ on this eigenmode for boundary data $f$. In the boundary form the two powers at zero give $2a_n$ exactly. After the support of $f$ the rapidly decreasing time transform permits termwise boundary reading. Consequently its separated response for $T>0$ is
$$
 R_\nu(T)=4k^3\sum_{n\ge0}(n+1)(n+\nu+1)\sin(\omega_n T)
 \tag{7}
$$
in distributions. Abel summation gives a rational exponential formula away from $2\mathbb Z$. At $T=2+s$ the leading term in the positive exponential sum before taking its imaginary part is $e^{i\pi\nu}2/(-i\pi s)^3$. This proves the leading term in (5) with error $O(h^{-2})$ for (6).

No condition at $X=1$ has been imposed on a physical black hole. All times used below are strictly shorter than a first round trip. We may use any convenient continuation of the equation outside the diamond of dependence. The reference end condition only provides a fast computation of (7).

## Comparison on shrinking diamonds

Use a reference $H$ equal to (6) in the first component. In the orthogonal complement use the restrictions of $C/X^2+L/(1-X)^2$ and $-\partial_X^2$. Define $A=H+C_0$ with $C_0$ sufficiently large. By a partition near the two ends and the Hardy inequality, the form norm of $A$ is equivalent to the $H^1_0(0,1)$ norm. Indeed the negative part of $L$ is strictly smaller than $1/4$ and the partition only costs a bounded potential. In particular
$$
 \|U/X\|_2+\|U/(1-X)\|_2\le C\|A^{1/2}U\|_2,
 \qquad
 \|A^{-1/2}F\|_2\le C\min(\|X F\|_2,\|(1-X)F\|_2).
 \tag{8}
$$
Constants may depend on the fixed system. The same energy and support argument as for [the wave pairing](wave.md#separated-boundary-pairing) applies on the interval. For singular ends one can first impose Dirichlet conditions at $\epsilon,1-\epsilon$ and approximate the forms from the dense union of the interior form domains. The lower bound is uniform by (8). Strong resolvent convergence and the bounded sine propagator on each bounded time interval give propagation speed at most one in the limit.

Use input $f_h(S)=h^{-1}f(S/h)$ and receiver $b_h(T)=h^{-1}g((2-T)/h)$ with $f,g$ supported in $(1/3,2/3)$. In this paragraph $b_h$ is a test function. Use a lift supported in $X<h/12$ with a fixed smooth cutoff $\chi(X/h)$ equal to one near zero. For the scaled potential $\lambda_1^2 V(\lambda_1 X)$ choose $\lambda_1=e^{h u}$ with $|u|<c$ small. The reference potential is scaled in exactly the same way. In the first component, writing $v_0$ for the regular constant at zero **of the potential being used**, take
$$
 E_f=\chi(X/h)\left[X^{-1/2} f_h(S)
        +\tfrac12 X^{3/2}\log(X/h)(f_h''(S)+v_0 f_h(S))\right]e_1 .
 \tag{9}
$$
For (6) the constant changes with $\lambda_1$. For the actual potential it is zero. This lift cancels the $X^{-1/2}$ term in the forcing and changes only a contact term compared with a lift using $\log X$. Use transposition for the receiver. For $F_f=\mathcal L E_f$, the **normalized** forces $P_f=h^2 F_f$ and $P_g=h^2 F_g$ have $L^1_T L^2_X$ norms bounded by a constant times the $C^4$ test norms. The changes of these normalized forces from the reference forces are $O(h^2)$ in the same norm. In fact under $S=h s,\ X=h y$ the lift is $h^{-3/2}$ times a fixed expression with an extra $h^2$ multiplying the regular constant. The scaled difference of regular potentials also has the $h^2$ factor, and its action at $y=0$ after cancellation has at worst $y^{-1/2+\eta'}$ and terms of order $y^{3/2}\log y$, for some $\eta'>0$. This gives both estimates.

Propagation between the supports needs only
$$
 0<X\le \min(T,2-T)-h/4,\quad
 d=1-X\ge |T-1|+h/4=:D(T).
$$
Cut the time-dependent perturbations off outside this region without altering the pairing. Subtract the fixed base $A$ from the scaled operators. The resulting regular potentials $W$ and $W_{\rm ref}$, and their difference, satisfy
$$
 \begin{aligned}
 \|W\|+\|W_{\rm ref}\|&\le C(1+d^{-2+\alpha}+h d^{-3}),\\
 \|W-W_{\rm ref}\|&\le C(1+d^{-2+\alpha}).
 \end{aligned}
 \tag{10}
$$
Here and below we may decrease an exponent above two to two without changing the order in (5). The common size $h d^{-3}$ comes from rescaling the inverse-square term at the second end. It cancels in the difference. The sector condition applies since $h|u|$ is a sufficiently small multiple of $d$. At zero the inverse-square terms both rescale exactly. Consequently $\int \sup_X d\|W\|\,dT$ and its reference analogue are bounded independently of $h$.

Let $U$ denote either retarded solution with normalized forcing. In the energy norm $\|\partial_T U\|_2+\|A^{1/2}U\|_2$, the free propagation is bounded and $W$ costs $C\sup_X d\|W\|$ by (8). In the weaker norm $\|A^{-1/2}\partial_T U\|_2+\|U\|_2$ the same estimate follows from the second inequality of (8). The forcing in the weaker norm gains $O(h)$ by its support at zero. Thus Gronwall gives, uniformly in time and the parameter disc,
$$
 \|A^{1/2}U\|_2=O(1),\qquad \|U\|_2=O(h).
$$
The difference of the two solutions has extra force $(W_{\rm ref}-W)U_{\rm ref}$. By using the two estimates separately its $L^1 L^2$ norm is
$$
 O\left(h+\int_{D(T)\le1} \sup_{D(T)\le d\le1}
       d^{-2+\alpha}\min(h,d)\,dT\right)=O(e_\alpha(h)).
$$
For $d\ge D(T)\ge h/4$ use $h D(T)^{-2+\alpha}$ when $\alpha\le2$. Therefore the difference is $O(e_\alpha(h))$ in the energy norm. By the first inequality of (8) the restriction to the receiver support gains one more factor of $h$ in $L^2$. Combining with the bounds on $P_g$ and its difference, and restoring $h^{-4}$ from the two forces, bounds the difference of the two boundary pairings by
$$
 C h^{-3}e_\alpha(h)\,\|f\|_{C^4}\|g\|_{C^4}.
 \tag{11}
$$
All statements are at separated times. In particular the possible change of the regular output convention in (9) never meets the other test.

To obtain a pointwise statement let $D_0(T)=b^3\mathcal R^{\rm w}(bT)-R_\nu(T)$. For real $u$ the rescaled kernel of the difference is $\lambda_1^3 D_0(\lambda_1(2-h(s+t)))$ in the two rescaled test variables. By (11), after dividing by $\lambda_1^3$ and multiplying by $h^3/e_\alpha(h)$ it is a uniformly bounded family of distributions of fixed order, holomorphic on $|u|<c$. It depends only on $y=s+t$ near one. Change that variable to $v=-h^{-1}\log(1-hy/2)$. This and its inverse have uniform smooth bounds on the fixed local intervals in use. The argument of $D_0$ is now $2e^{-h(v-u)}$. Hence derivatives in $v$ equal negative derivatives in $u$, first for real $u$ and then by uniqueness. The same Cauchy and Sobolev argument as in (3) gives a uniform analytic bound at $y=1$ and on a fixed smaller complex neighborhood. In the original $T$ coordinate this is the claimed disc estimate. Together with (7) this proves (5).

## Scope of the comparison

The proof uses energy control only along a single incoming segment, up to a complex thickness proportional to the remaining distance. It has no cost in the form of an exponential weight on channel labels. Constants can depend on all the coefficients and masses at the label being studied. The price relative to [the two-arc theorem](wave.md#the-contradiction) is the actual local structure (4), including the incident eigenvector condition. Nothing in a fixed-order expansion of the exact gauge theory supplies (4) for a completed radial equation.
