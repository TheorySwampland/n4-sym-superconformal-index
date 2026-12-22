# Removing arithmetic progressions while preserving both positive transfer spectra

## Candidate at the pause

**Unfinished draft, 2026-12-12 UTC.** The [earlier four-dimensional obstruction](locality.md) uses an infinite set of exchanged dimensions with the same fractional part. The proposed extension would move these dimensions one spin at a time. Only the building blocks and spectral estimates have been drafted. The following target concerns thermal **two-point data**, with no assignment of an interacting vacuum operator algebra or of the sphere trace of [#117](../input/problem.md). It would not be a counterexample to the proposition.

Use the free cubic $F=(\mathcal P r^{-2})^3$ and $\beta=1$ as in [the locality note](locality.md). The goal is to construct a sequence $G_N$ with $L=(N+100)^2$, for all sufficiently large $N$, having the following properties.

* KMS, the relativistic thermal tube, microcausality, spatial clustering and both positive transfer representations hold. In each representation the positive measure lies between $1-e^{-L/5}$ and $1+e^{-L/5}$ times the measure of $F$.
* The full angular expansion of $r^6G_N$ is absolutely convergent on compact subsets of the local lifted bidisk. Every **integer** dimension at every spin agrees with the reference. All changes have twist $\Delta-J\ge N+100$. Their dimensions are locally finite, pairwise incongruent modulo one, and even algebraically independent. Each new dimension carries only one even spin. There is at most one added dimension for each original integer and spin in the first replacement of the reference perturbation, though later tail corrections can introduce further dimensions nearby.
* The changes are invisible to every fixed finite OPE cutoff eventually. Nevertheless
  $$
   \log|z_b^6 G_N^\gamma(z_b,\mathbf0)|
      = L/4+O(N),\qquad
   1+\log(2+M_N(49/50))\asymp L.
   \tag{1}
  $$
  These are the upper lift and dimension-ordered partial sum norm of the question.

If successful this would exclude a repair based solely on the absence of exact integral spacings among **the additional powers**. It would leave all free reference data unchanged. It would not address the actual locations or multiplicities of heavy SYM primaries.

The construction uses the image-product technique of [#116, the high-dimensional deformation][escape] for spectral control. The new step is a family of arbitrarily clean leading powers on every strict radial disk. The other images can carry a large analytic response, but a close pair of shifts cancels it at every integer power. It is necessary to control that response in a different norm from the leading power.

## Notation and a comparison for smooth perturbations

Let $u=|\mathbf x|$, $r_n=\sqrt{(\tau+n)^2+u^2}$, $r=r_0$ on the Euclidean section, and $Z=\tau+iu$, $W=\tau-iu$. Use right roots from the Euclidean section on the two physical domains specified below. On the local bidisk the zero root is $\sqrt{ZW}$ with the inherited logs. With $\chi_J=C_J^{(1)}/(J+1)$ put
$$
 P_J(\tau,u)=r^J\chi_J(\tau/r)
     =\frac1{J+1}\sum_{\ell=0}^J Z^\ell W^{J-\ell}.
$$
Only even $J$ will be used. For a dimension and spin expansion of the stripped function define the absolute norm
$$
 \left\|\sum_{\Delta,J} c_{\Delta,J} r^\Delta\chi_J(\tau/r)\right\|_b
       =\sum_{\Delta,J}|c_{\Delta,J}|b^\Delta,\qquad 0<b<1.
 \tag{2}
$$
It controls the bidisk $|Z|,|W|\le b$ whenever $\Delta\ge J$, by the polynomial formula. The factors $r^{\Delta-J}$ have real powers with modulus independent of the real choice of lifted angle. Analytic homogeneous polynomials in $Z,W$ symmetric in these variables and even under simultaneous negation decompose into the displayed finite spin sums after taking out radial factors. More explicitly the coefficients of $P_J$ are recovered by first differences of neighboring monomial coefficients at fixed homogeneous degree, with factors $J+1$. Thus uniform Taylor estimates on a larger bidisk imply (2) by a polynomial loss in degree. The same applies to such Taylor series multiplied by a single real radial power and an even harmonic polynomial.

Here is a scalar version of [the comparison for #116][comparison]. For a smooth periodic deformation $D$ even in $\tau$ and radial in space it suffices to establish bounds
$$
 \begin{aligned}
 |\widehat D_{\rm mid}(\omega,\mathbf p)|
   &\le d\,(1+|\omega|+|\mathbf p|)^{-4}
                   e^{-\max(|\omega|,|\mathbf p|)/2},\\
 D_n(u)&=\int_{|k|}^\infty \frac{e^{-Mu}}u b_n(M)\,dM,\qquad
           |b_n(M)|\le d\min(1,M-|k|),\qquad k=2\pi n .
 \end{aligned}
 \tag{3}
$$
The first Fourier transform uses $\tau=1/2+it$ and real spatial arguments. The second index is the Euclidean circle mode. Fixed Fourier constants are absorbed into the comparisons. Then the variations in either spectral measure are bounded by $C d$ times the corresponding free measure.

For the spatial comparison, $F_n$ has a positive subdensity $\pi^3(M-|k|)_+$ from the pair of zero circle modes in the convolution of three massless scalar propagators, by [the first spatial comparison](locality.md#space). For the time comparison each scalar has both midpoint shells with weights proportional to $[2\sinh(|\omega|/2)]^{-1}\ge e^{-|\omega|/2}$ against invariant massless phase space. At timelike momentum the two-shell convolution has a lower bound $c e^{-|\omega|/2}$ from the two equal signs and the constant invariant two-body phase space. At spacelike momentum, put $P=|\mathbf p|$, $Q=\sqrt{P^2-\omega^2}$. In the zero-energy frame take the two energies $E,-E$ with longitudinal momenta $Q/2,Q/2$ and opposite transverse momenta of modulus $\sqrt{E^2-Q^2/4}$. The two-shell measure is a fixed positive constant times $dE\,d\theta/Q$ by the two delta functions. After boosting back the sum of absolute energies is $2P E/Q$. Integrating from $E=Q/2$ to $E=Q/2+Q/(1+P)$ gives at least $c e^{-P/2}/(1+P)$. Convolve these lower bounds with a third positive massless shell at energies in $[1,2]$. The shifted momentum is off the null surface almost everywhere and its maximum norm increases by at most two. This proves a lower density $c e^{-\max(|\omega|,P)/2}/(1+P)$ almost everywhere. Restoring the midpoint weight in time and using the positive three-dimensional propagator in space proves the comparison.

## Image blocks

Take a fixed smooth probability density supported in $[1,2]$ with positive mean, with Laplace transform $h$. It can be chosen with derivatives of order $j$ of $L^1$ norm at most $C^{j+1}(j!)^2$. For example normalize $\exp[-1/(t-1)-1/(2-t)]$ on $1<t<2$ and extend by zero. The bound follows by Cauchy on disks of radius a small fixed fraction of the distance to the nearer endpoint, then maximizing the endpoint exponential times the inverse distance power. Write
$$
 h_a(r)=h(a r),\qquad v_K(r)=(1-h_b(r))^K
$$
with integer $K\ge100$ and positive parameters $a,b$. In this and the next two sections $b$ in $h_b$ is a scale, independent of the radius in (2). For the blocks take $b\ge1$. The function $v_K$ is entire with a zero of order $K$ at zero and tends rapidly to one at infinity on $\Re r\ge0$. The transforms $h_a$ and their fixed derivatives decrease faster than any power there by integration by parts.

For $d-J-6=\lambda\ge100$ and $J$ even define the unstripped block
$$
 \begin{aligned}
 V_{d,J}&=\frac1{C_*}
  \sum_{n\in\mathbb Z} P_J(\tau+n,u)\,r_n^\lambda
           h_a(r_n)h_a(r_{n-1})h_a(r_{n+1})
                  \prod_{\ell\ne n}v_K(r_\ell),\\
 C_*&=h_a(1)^2\prod_{\ell\ne0} v_K(|\ell|)>0 .
 \end{aligned}
 \tag{4}
$$
Sums are even and periodic by reindexing. We will also use an unnormalized variant with $e^{-Lr_n}$ inserted in each term. Integer $K$ is critical for the exact type of the other images in the OPE. The three distinct factors of $h_a$ control a light ray escaping to infinity even when one or two roots remain small.

### Physical regularity and continuity of (3)

Each block obeys (3) with a finite constant. With $J,K,a,b$ fixed, the constant for $V_{d+\xi,J}-V_{d,J}$ is $O(|\xi|)$ for $0\le\xi\le1/4$. Here and below bounds need not be uniform in the parameters of different blocks. We give details since continuity at a moving fractional power is essential. It suffices to allow one extra $\log r_n$ in the block, from differentiating in $d$. Roots are taken with $|\arg r_n|\le\pi/2$ on the closed physical domains.

In the time tube write $\tau=s+it$, $\mathbf x=\mathbf y+i\mathbf v$ with $0\le s\le1$ and $|\mathbf v|\le\min(s,1-s)$. Each radicand avoids the nonpositive real axis in the interior. If its imaginary part vanished then $|t|\le|\mathbf y|$ and its real part would be positive. At the boundary, near a zero, each term has either the power $r_n^\lambda$ or the factor $v_K(r_\ell)$ at that zero, including when it also has a neighboring $h_a$. These give continuous boundary values through at least twelve real derivatives, also with the extra log. Differentiating in coordinates through order $j$ costs at most $2j$ powers of a small root and polynomial factors of the coordinates. There is no need for infinitely many boundary derivatives.

For $|n|\ge3$, $|r_n|\ge c(1+|n|)$ uniformly. Indeed use the real part for $2|t|\le\sqrt{(s+n)^2+|\mathbf y|^2}$ and otherwise the imaginary part, of modulus at least $2(|s+n|-1)|t|$. Hence the product is normally bounded, including derivatives with fixed polynomial costs in the coordinates. More explicitly, the undifferentiated bound follows from
$$
 \prod_{\ell\ne n}|v_K(r_\ell)|
        \le\exp\left(K\sum_{\ell\ne n}|h_b(r_\ell)|\right).
$$
For derivatives use the product rule, grouping all factors at a small root and summing the fixed derivatives at large roots using rapid decay. For large $|\mathbf y|>2|t|$ all roots have modulus at least $c|\mathbf y|$. For large $|t|$ at most one root has modulus below $\sqrt{|t|/2}$, since the imaginary parts of the squared roots differ by $2(n-\ell)t$. Thus in each summand there is rapid decay in $(t,\mathbf y)$ from the three distinct profile factors. Polynomial growth in the central root to a fixed power is absorbed by its own profile. The index sum is finite with all these bounds, by retaining an extra inverse power at the central root for summability. These estimates hold uniformly to the closed tube. Moving the midpoint Fourier contour to the boundary gives the exponential in (3) from the support function of $|s-1/2|+|\mathbf v|\le1/2$. Integration by parts four times gives the polynomial factor. At real spacelike separation the two boundary values agree by the roots and reindexing, giving locality.

For spatial transfer use $\Re u>0$ and $|\Im\tau|<\Re u$. The two factors $\tau+\ell\pm iu$ have imaginary parts of opposite signs. Their product avoids the negative real axis. Moreover
$$
 |r_\ell|\ge
     \min(|\Re\tau+\ell-\Im u|,|\Re\tau+\ell+\Im u|).
$$
Thus sums of $(1+|r_\ell|)^{-p}$ for $p>1$ are uniformly bounded by two translated lattice sums. Polynomial factors from $P_J$ cost at most a power of $1+|u|$ times a power of $1+|r_n|$ on this domain. Moving the period contour to $\Im\tau=-\operatorname{sgn}(k)\Re u$ by a boundary limit gives
$$
 |u D_n(u)|\le C(1+|u|)^{J+1} e^{-|k|\Re u}.
$$
At $u=iy+0$, $\tau$ real, at most two roots are within the exceptional sets $|\tau+\ell\pm y|<1/4$ in one of the two signs. For every other index $|r_\ell|\ge c\sqrt{|y|}$ when $|y|$ is large. The three distinct profiles give rapid decrease in $y$ for the summation, with the same small-root control as before. The inverse density
$$
 b_n(M)=\frac1{2\pi}\int_{\mathbb R} e^{i y M} i y\,D_n(iy+0)\,dy
$$
and its first derivative in $M$ are bounded uniformly in the mode $n$. The density vanishes for $M<|k|$ by shifting the contour to positive real part tending to infinity after testing against a smooth compact function below threshold. The preceding half-plane bound beats the inverse-transform growth of such a test, with rapid decay in $\Im u$ by integration by parts. The same shift to fixed positive real part and Fourier uniqueness give the Laplace representation (3). Continuity and the derivative bound give the missing factor $M-|k|$. Reality follows by evenness and conjugation. This proves both claims about the spectral costs.

## Restart point

The planned replacement for a coefficient $c$ at $(d,J)$ adds $c(V_{d+\xi,J}-V_{d,J})$ with $K>d$, choosing $a$ small and $b$ large for the central image, then $\xi>0$ tiny for the other images and (3). Still to establish are the triangular tail estimates in (2), convergence of all successive replacements, and the seed and endpoint estimates for (1). No conclusion from the proposed iteration has been used elsewhere.

[escape]: https://github.com/TheorySwampland/n4-sym-superconformal-index/blob/0c9a474b2f340a8d198c03e664d781db86fa2b76/research/n4-bounce-116-astra-20261211/work/escape.md
[comparison]: https://github.com/TheorySwampland/n4-sym-superconformal-index/blob/0c9a474b2f340a8d198c03e664d781db86fa2b76/research/n4-bounce-116-astra-20261211/work/comparison.md
