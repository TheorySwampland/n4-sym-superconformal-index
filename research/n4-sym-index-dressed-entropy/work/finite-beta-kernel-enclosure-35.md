# Certified analytic kernel on the transported biellipse

Date: 2026-10-23. For the exact represented basis-48 density and its [certified transport](finite-beta-cdf-enclosure-35.md), the complete pulled-back real kernel is analytic on \(E_{1.075}^2\) and satisfies

\[
 \boxed{\|K_R\|_{E_{1.075}^2}<10.}
\tag{1}
\]

The bound includes a transport buffer \(\|\Delta\chi\|\le0.00017\), \(\|\Delta\chi'\|\le0.00045\), sufficient for the density and endpoint perturbation of size \(10^{-4}\) certified in the transport note. It is a certificate for that analytic neighborhood of the represented map. It does not assert that an exact physical equilibrium belongs to the neighborhood.

The [script](finite-beta-kernel-enclosure-35.py) and [certificate](finite-beta-kernel-enclosure-35.json) use Arb arithmetic at 110-bit precision. The final certificate has `complete_boundary_cover: true`, with no failed cells. An earlier bounded run stopped at an optional derivative cap of 120; increasing that cap to 200 in the same enclosure completed the cover. No kernel norm was claimed from the incomplete run.

## Divisor exclusion

Write \(\beta=\pi/\sqrt{15}\), \(\alpha=2\pi/5\), \(p=e^{-\beta-i\pi/5}\), and \(\zeta=e^{2\pi i/5}\). The transport is odd and analytic on the filled ellipse. Its derivative bounds are

\[
 \Re\chi'>0.4368,\qquad |\chi'|<2.171.
\tag{2}
\]

At each boundary-arc midpoint, a new ball Newton solve encloses the CDF root and identifies it with the already certified global branch. The derivative bound encloses the entire intervening arc. For each dangerous divisor \(d_*\), the calculation chooses a direction \(n\) and proves

\[
 \Re(nd_*)/2-\sup_{z\in E_{1.075}}|\Re(n\chi(z))|>0.
\tag{3}
\]

The supremum is bounded on the ellipse boundary by the harmonic maximum principle; the interval arc cover includes every boundary point. The certified half-difference separations are:

| Divisor | Separation lower bound |
|---|---:|
| Scalar pole \(\alpha\) | \(0.2962489008\) |
| \(\pi/5-i\beta\) | \(0.0006064225\) |
| \(-\pi/5-i\beta\) | \(0.4044667368\) |
| \(-3\pi/5-i\beta\) | \(0.8088494533\) |
| \(-\pi-i\beta\) | \(1.2133807423\) |

Oddness also excludes the opposite divisors. The positive margin for the nearest divisor remains after the map buffer \(0.00017\) is charged to (3).

The same boundary cover proves

\[
 |\Im\chi|<0.633289378,
 \qquad |\Re\chi|<0.883184702.
\tag{4}
\]

All product factors beginning at \(p^2\) are zero-free because

\[
 |p|^2\exp\big(2\sup|\Im\chi|\big)<0.700660<1.
\tag{5}
\]

The buffered version also remains below one. The real-coordinate bound excludes the other periodic copies of the explicitly listed divisors. Thus no product zero or pole is discarded from the domain argument.

## Complete product representation

The calculation uses an exact regrouping to evaluate the full product efficiently. At the limiting collar, the bath can be written as

\[
 W_{\rm bath}(d)
 =\sum_{n\ge1}\sum_{r=0}^4m_{n,r}
 \log\big[(1-p^n\zeta^r e^{id})(1-p^n\zeta^r e^{-id})\big]
 -2c_1\cos d,
\tag{6}
\]

where

\[
 (m_{n,0},m_{n,1},m_{n,2},m_{n,3},m_{n,4})
 =(2,-n-1,-2n,2n,n-1).
\tag{7}
\]

The \(n=1\) factors are retained exactly. All \(n\ge2\) factors have a convergent analytic Fourier representation on the certified domain. With \(r=p^m\), \(w=\zeta^m\), its coefficient is

\[
 c_m^{\ge2}
 =\frac{(1-w)r^2}{m(1-r)^2}
 \big[4w^2-3-w^4+2r(1-w^2)\big].
\tag{8}
\]

The remaining sum is \(2\sum_{m\ge1}c_m^{\ge2}\cos(md)\), with the physical first-mode subtraction in (6) still present. This is a regrouping of the complete product; it does not impose the invalid full-bath Fourier strip or delete higher physical modes.

If \(|\Im d|\le T\), put \(q=|p|^2e^T<1\) and

\[
 C=\frac{2(8+4|p|)}{(1-|p|)^2}.
\tag{9}
\]

After \(M\) terms the absolute remainder is at most

\[
 \frac{2Cq^{M+1}}{(M+1)(1-q)},
\tag{10}
\]

and the derivative remainder is at most \(2Cq^{M+1}/(1-q)\). The certificate uses \(M=112\); its buffered kernel and derivative tails are below \(1.358\times10^{-17}\) and \(1.535\times10^{-15}\), respectively.

## Analytic logarithm

Divisor exclusion is used before bounding logarithms. The convex hull of the difference domain contains zero and excludes each selected divisor \(d_*\). Therefore \(1-d/d_*\) cannot lie on the negative real axis: otherwise the segment from zero to \(d\) would contain \(d_*\). This justifies the principal logarithms of \(1\pm d/d_*\) on the entire domain.

For a first product factor \(a=p\zeta^r\), choose \(d_a=(1-2r)\pi/5-i\beta\), so \(ae^{id_a}=1\). Its pair logarithm is evaluated as

\[
 \begin{aligned}
 L_a(d)={}&\Log(1-d/d_a)+\Log(1+d/d_a)\\
 &+\Log\operatorname{sinc}\frac{d-d_a}{2}
 +\Log\operatorname{sinc}\frac{d+d_a}{2}
 -2\Log\operatorname{sinc}\frac{d_a}{2}
 +2\Log(1-a).
 \end{aligned}
\tag{11}
\]

The scalar factor is treated by the corresponding factorization at \(\pm\alpha\). These formulas fix the logarithm by its value at \(d=0\), without numerical phase unwrapping.

The principal logarithm of \(\operatorname{sinc}z\) is analytic in \(|\Re z|<\pi\). Indeed, for \(0<x<\pi\), \(y>0\), the imaginary part of \(\sin(x+iy)/(x+iy)\) is negative; for \(x<\pi/2\) this follows from \(\tan x>x\) and \(\tanh y<y\), and for \(x\ge\pi/2\) both terms have the same sign. On either coordinate axis its value is positive in the strip. Equation (4) keeps every sinc argument in (11) and in the scalar factor within that strip.

## Norm enclosure

The pulled-back kernel is

\[
 K(z,w)=2\Log\frac{\chi(z)-\chi(w)}{z-w}
 +W_{\rm complete}(\chi(z)-\chi(w)),
 \qquad K_R=\tfrac12(K+K^\#),
\tag{12}
\]

where \(\#\) denotes Schwarz reflection. The divided difference has real part at least \(0.4368-0.00045\) and modulus at most \(2.171+0.00045\), also under the buffered perturbation. Its reflected logarithmic contribution is bounded by

\[
 2\sqrt{
 \max\{|\log(0.43635)|,|\log(2.17145)|\}^2
 +\arccos^2(0.43635/2.17145)}
 <3.200291500.
\tag{13}
\]

The remaining reflected pair term is enclosed on every boundary biellipse cell using (6)–(11). Analyticity has already been proved, so the two-variable maximum principle extends the boundary bound to the filled biellipse. Adaptive subdivision is part of an exhaustive cover; cells are accepted only when their complete ball bounds pass. Symmetry and Schwarz reflection reduce duplicate cells, and both reflected values are included.

The final result is:

| Quantity | Certified upper bound |
|---|---:|
| Reflected pair term | \(6.749909126\) |
| Divided-difference contribution | \(3.200291500\) |
| Complete \(K_R\) | \(9.950200625<10\) |
| Complex pair derivative \(|W_{\rm complete}'|\) | \(199.988<200\) |

There are 36,575 accepted boundary cells, 72,894 interval evaluations, and no unresolved cell. The derivative bound includes both reflected orientations; it is not inferred from the real part alone.

## Scope and continuation

Together with the transport certificate, (1) closes the analytic-kernel prerequisite for the represented polynomial and its stated map neighborhood. The [real coercivity enclosure](finite-beta-coercivity-enclosure-35.md) uses this majorant for its infinite Chebyshev tail.

The physical parameters in this certificate have collar displacement zero. Its strict analytic and divisor margins are open conditions, so they persist under sufficiently small parameter changes. A true equilibrium at the fixed source, or along the original rank-dependent collar, additionally needs the exact equilibrium existence and proximity result. The bounded complex Newton attempt in this batch did not establish that result. Neither an inverse for the transported real energy nor (1) certifies that complex endpoint-and-density Newton inverse.

Reproduce this enclosure after the CDF certificate with

~~~sh
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 uv run research/n4-sym-index-dressed-entropy/work/finite-beta-kernel-enclosure-35.py --bound
~~~
