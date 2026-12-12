# Uniform connected vacuum bounds at independent cross ratios

Under [the fixed-rank stress-multiplet input](diagonal.md#vacuum-input), the combination of [the diagonal comparison](evaluation.md) and [positive iteration](positive.md) gives
$$
 \sup_{N,\lambda}\ \sup_{(z,w)\in K}
       |\mathcal H(z,w)|<\infty
 \tag{1}
$$
for every compact $K$ in the product of two planes slit along $(-\infty,0]$ and $[1,\infty)$. Here $w$ denotes the second cross ratio, independent of $z$. Thus in unit normalization the difference of the separated stress-multiplet four-point function from the free answer is $O_K(1/c)$, including the current components on this domain. This is a paper deduction from vacuum data. It concerns no thermal matrix element.

## A common probability bound

Use $h(X,Y)$ and $d(U,X)$ of [the positive representation](positive.md#domain-and-one-dimensional-integral). To avoid conflating the starting point and the successive points, let $X_0=B>1$ real and take $Y=1$. The successive positive increments have first density $P_{B-1}$ and thereafter $P_s$ given the preceding increment $s$. We claim
$$
 0\le h(B,1)\le C\,\frac{B}{\sqrt{B-1}} .
 \tag{2}
$$

For $B'\ge B$ apply the increasing affine transformation $T\mapsto 1+A(T-1)$ with $A=(B'-1)/(B-1)$ to the whole path, including its starting point. Every increment is multiplied by $A$, preserving the probability law with the new start. In (3) of the positive representation the two radial variables $y(a),y(b)$ increase, since both the sum and the difference of $\operatorname{arcosh}\sqrt T$ for the two successive points increase. For the difference this follows by differentiating the transformation, using $1+A(T-1)\le AT$. The spectral sum after division by $(ab)^3$ is increasing, as all exponents are at least three and $y(a)/a=(1+y(a))^2/4$. The factor $V$ decreases by at most $A$. Hence $d(U,X)\le A^2 d(U',X')$, and by positive iteration $h(B,1)\le A^2 h(B',1)$. Integrate this over $B'-1\in[B-1,2(B-1)]$ against $P_1(B'-1)$. The mass is at least a constant times $\sqrt{B-1}/B$. By [the first transition at $(1,0)$](positive.md#positive-iteration) this integral of $h(B',1)$ is at most $h(1,0)$, bounded uniformly by [the diagonal formula](evaluation.md#the-two-extremal-values). This proves (2).

## Complexification of the positive paths

Let $\mathcal S=\mathbb C\setminus(-\infty,0]$. We prove normal convergence locally in
$$
 X_0\in\mathcal S,\qquad l=1-Y/X_0\in\mathcal S .
 \tag{3}
$$
Use the dimensionless path starting at one, successive points $u>v\ge1$ along the positive axis, with first increment of complex density $P_l$ and subsequent increments of the original real law. Evaluate the source at $(X_0u,X_0v)$. For positive real $X_0\ge1$ and $l>0$ this is simply (5) of [the positive representation](positive.md) with all coordinates divided by $X_0$. The first-step density satisfies
$$
 |P_l(s)|\le
 \sec(\arg l/2)
 \max\big\{\sqrt{|l|/l'},\sqrt{l'/|l|}\big\} P_{l'}(s)
 \quad(l'>0)
$$
by the elementary sector inequality for $|s+l|$.

Here is the spectral domination needed for the complex arguments. Put $\alpha(T)=\operatorname{arcosh}\sqrt T$ with nonnegative real part, and
$$
 R_\pm=\tanh\frac{\alpha(X_0u)\pm\alpha(X_0v)}4,\qquad
 g(T)=\sqrt{1+\sqrt T}.
$$
The two radial variables are $R_\pm^2$. At a branch choice for $\alpha$, it is the symmetric expression that is used. Set
$$
 h_*=\sqrt{\frac{|X_0|}{1+|X_0|}}\cos(\arg X_0/2)>0 .
$$
Choose a real $B\ge64(1+|X_0|)h_*^{-2}$ and use primes for the values with $X_0$ replaced by $B$. Then
$$
 \max(|R_+|,|R_-|)\le R'_+,\qquad
 |R_+R_-|\le R'_+ R'_- .
 \tag{4}
$$

For the first inequality, with $T=X_0 u$ or $X_0 v$ one has
$$
 \cosh(\Re\alpha(T))\le\sqrt{1+|T|},\qquad
 \cos(\Im\alpha(T))=\frac{\Re\sqrt T}{\cosh(\Re\alpha(T))}\ge h_* .
$$
For any complex $\gamma$, $|\tanh(\gamma/4)|^2$ is
$$
 \frac{\cosh(\Re\gamma/2)-\cos(\Im\gamma/2)}
      {\cosh(\Re\gamma/2)+\cos(\Im\gamma/2)} .
$$
For either sum or difference of the two angles, the cosine is at least $h_*$. Also $\exp(\Re\alpha(X_0u))\le2\sqrt{(1+|X_0|)u}$ whereas $\exp\alpha(Bu)\ge\sqrt{Bu}$, and likewise for $v$. The chosen $B$ makes the primed hyperbolic cosine for the sum at least $1/h_*$ times either unprimed one. This proves the maximum bound.

For the product use the identity
$$
 R_+R_-=\frac{X_0(u-v)}
 {(\sqrt{X_0u}+\sqrt{X_0v})[g(X_0u)+g(X_0v)]^2}.
 \tag{5}
$$
After factoring $X_0^{1/4}$ out of $g(X_0u)$ one obtains $\sqrt{\sqrt u+X_0^{-1/2}}$, whose real part is at least $\sqrt{\sqrt u+B^{-1/2}}$. The same holds with $v$, proving the second inequality. In particular the product has a holomorphic logarithm in (3), using (5) and continuation from positive real $X_0$.

Extract $[y(a)y(b)]^3$ from each radial term in the second line of [the source formula (3)](positive.md#domain-and-one-dimensional-integral). In a symmetric pair of terms, use the product bound in (4) to the smaller of the remaining exponents and the maximum bound to the difference. The difference is integral. The symmetric expression is holomorphic even at an exchange of the two roots, by (5) and the ordinary symmetric integer powers. The factors $(1+y)^6/4^3$ are bounded by one in modulus and at least $1/4^3$ at the positive comparison points. Also $|V|/V'=B/|X_0|$. Thus
$$
 |d(X_0u,X_0v)|\le C (B/|X_0|)^2 d(Bu,Bv)
 \tag{6}
$$
with an absolute constant. This estimate also proves convergence of the continued source series by comparison at each finite $u,v$.

Choose $B$ uniformly on any compact in (3), and use $l'=1-1/B$ in the first increment. The integral and sum of the positive comparison sources are exactly $h(B,1)$ by [positive iteration](positive.md#positive-iteration). Equations (2) and (6) therefore give normal convergence on compacta, with an absolute bound depending at most polynomially on
$$
 1+|X_0|+|X_0|^{-1}+\sec(\arg X_0/2)+|l|+|l|^{-1}+\sec(\arg l/2).
 \tag{7}
$$
The resulting holomorphic function agrees with (2) of [the positive representation](positive.md) on its original domain by uniqueness. The domination is on the entire path sum. A pointwise bound on each source followed by an unweighted summation over path length would not be sufficient.

## Return to the principal cross ratios

For two independent points in the slit plane use
$$
 a=\sqrt z\sqrt w,\qquad b=\sqrt{1-z}\sqrt{1-w},\qquad
 X_0=(a+b)^2,\qquad l=\frac{4ab}{(a+b)^2}
$$
with principal roots. Write $z=\sin^2\phi$, $w=\sin^2\psi$ with $0<\Re\phi,\Re\psi<\pi/2$. Then $a+b=\cos(\phi-\psi)$ has positive real part. Also $a/b$ avoids the negative real axis since it is a product of two square roots of $z/(1-z)$ and $w/(1-w)$ with positive real parts. Hence $l=4(a/b)/(1+a/b)^2$ is in $\mathcal S$, for instance by writing its reciprocal as $(\sqrt{a/b}+\sqrt{b/a})^2/4$. This proves (3) on the full product of slit planes. The expression $-h/(16a^2b^2)$ agrees with $\mathcal H$ first for Euclidean conjugate roots, a totally real set of uniqueness, and then by holomorphic continuation. This proves (1). The bound controls fixed derivatives on compacta by Cauchy estimates. Since the current correlator minus the free answer is a fixed differential expression in $\mathcal H/c$, the connected rank counting follows as in [the reconstruction argument](vacuum.md#transfer-to-the-whole-traced-pair).

## A full set of turns at small radius

One also obtains uniform smooth spectral tests at **fixed bounded energies**, with all plane weights resolved, without a rank expansion. Here is a convenient proof. Write $p=z/(1-z)$, $q=w/(1-w)$, temporarily taking $0<|p|,|q|<1/4$. In these variables
$$
 X_0=\frac{(1+\sqrt p\sqrt q)^2}{(1+p)(1+q)},\qquad
 l=\frac{4\sqrt p\sqrt q}{(1+\sqrt p\sqrt q)^2}.
$$
Keep arbitrary lifted phases with $|\arg p+\arg q|<2\pi$. The square roots use the chosen lifts. The square root of $X_0$ has positive real part by the small moduli, and $l\in\mathcal S$. Hence (7) bounds the analytic continuation there, with polynomial loss as the phase sum approaches $\pm2\pi$ on fixed compact ranges of the moduli. Agreement follows by continuing the phases from zero. Two consecutive determinations are available whenever the phase sum is not a multiple of $2\pi$: after shifting it modulo $2\pi$ into $(0,2\pi)$ also use its translate in $(-2\pi,0)$.

Indeed the dependence on individual turns is only through the sum of the turn numbers since the radial exponents in (1) of [the positive representation](positive.md) differ by an integer. For the function $(zw)^4 f(z,w)$ the second difference of consecutive turns multiplies the radial coefficient by $-2[1-\cos\pi(\alpha+\beta)]$. The free terms vanish. These second differences are uniformly bounded on every compact radial subdisc by [the positive moment](diagonal.md#contour-identity-and-endpoint), using the diagonal majorant with the larger radial modulus. Thus all determinations on these small moduli have a bound growing at most quadratically in the total turn number, with the stated polynomial loss in the distance of the phase sum from $2\pi\mathbb Z$. The loss can be removed: use a small fixed disc in $\log p$ and the area submean inequality for a sufficiently small positive power of the absolute value of the function. A power of the inverse distance to the horizontal line is locally integrable once its exponent is less than one. At each rank the lifted function is already holomorphic there by radial convergence. This gives the same quadratic bound without the line loss.

In particular choose a fixed sufficiently small radial modulus $r$ in both variables, with $y(z)=r e^{i(t+\varphi)}$, $y(w)=r e^{i(t-\varphi)}$. The logarithms of $p,q$ differ from those of the radial variables by bounded imaginary corrections, since $p=4y(z)/(1-y(z))^2$. One obtains
$$
 \left|\sum_{\alpha,\beta}(b_{\alpha\beta}-b^0_{\alpha\beta})
       r^{\alpha+\beta}e^{it(\alpha+\beta)+i\varphi(\alpha-\beta)}
 \right|\le C_r(1+|t|)^2 .
 \tag{8}
$$
Use the union of the spectra, with zero weights where absent. Fourier inversion against any smooth compactly supported function of energy and the usual integer angular Fourier projection therefore controls the **signed** spectral change on each fixed energy window by a constant independent of $N,\lambda$. In canonical normalization this costs $1/c$. For a test supported below energy $E$ the argument can cost $r^{-E}$ and four derivatives of the test. It gives no uniform polynomial loss in $E$ on the complete two-variable cover. This distinction matters for [the moving cutoff](cutoff.md) and for any attempt to combine the vacuum bound with a thermal projection.
