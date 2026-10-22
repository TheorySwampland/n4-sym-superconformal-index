# Center contour, endpoint multiplicity, and tail phase

Date: 2026-10-22. This note advances the complete center-retaining finite-strip functional from [the Fresnel endpoint construction](finite-beta-full-strip-fresnel-endpoint.md). It does not replace the strip by a completed Gaussian. The new conclusions are:

* The center FI contour rotates exactly to a Gaussian-weighted complex FI contour, for an arbitrary fixed one-body source on the original real strip.
* Coincidence of all angular endpoints forces the finite moment determinant to decay as \(|\xi|^{-K^2}\), including a source-dependent leading coefficient. A determinant-preserving finite-difference transformation makes this multiplicity explicit.
* For the pure Gaussian–vector backbone, an exact endpoint-ray integral gives an explicit, population-uniform tail bound. The part with \(|\xi|\ge 3K\) is at most \(\exp[-\tfrac32K^2+O(K\log K)]\).
* The far-tail center integrand has alternating phases along integer FI values. A uniform strict positive sector on the entire real FI axis is therefore impossible.

These deductions leave a concrete signed problem on \([-3K,3K]\). They do not prove that this central integral is nonzero or has a subquadratic logarithmic lower bound. All deductions in this note await independent review.

## Definition

Write

$$
\begin{aligned}
\mathcal Z_K[\phi]
&=\frac1{K!}\int_{[-1,1]^K}
e^{i\pi K\sum_i u_i^2-i\pi(\sum_i u_i)^2}
\mathcal V_K(e^{2\pi iu})\prod_i\phi(u_i)\,d^Ku,\\
m_n(\xi;\phi)
&=\int_{-1}^1e^{i\pi Ku^2+2\pi i(n+\xi)u}\phi(u)\,du,\\
M_K(\xi;\phi)&=[m_{j-k}(\xi;\phi)]_{j,k=0}^{K-1},\\
D_K(\xi;\phi)&=\det M_K(\xi;\phi),\qquad
E_K(\xi;\phi)=e^{i\pi\xi^2}D_K(\xi;\phi),
\end{aligned}
\tag{1}
$$

where

$$
\mathcal V_K(z)=\prod_{i<j}(1-z_i/z_j)(1-z_j/z_i).
$$

The previously established exact center identity, for \(K\ge2\) and \(\phi\in C^1[-1,1]\), is

$$
\boxed{\mathcal Z_K[\phi]=e^{-i\pi/4}\int_{\mathbb R}E_K(\xi;\phi)\,d\xi.}
\tag{2}
$$

An omitted \(\phi\) means \(\phi=1\). No physical scalar, measure normalization, or full \(h,v\) source is implicit in that omission.

## Exact center contour

For complex \(\xi\), Andréief's formula and the nonnegative real-strip vector weight give

$$
|D_K(\xi;\phi)|
\le 2^K\|\phi\|_\infty^K e^{2\pi K|\operatorname{Im}\xi|}.
\tag{3}
$$

Here \(K!^{-1}\int_{[-1,1]^K}\mathcal V_K\,d^Ku=2^K\). The moment determinant is entire in \(\xi\), even when \(\phi\) is only defined on the real interval.

On the arc \(\xi=Re^{i\theta}\), \(0\le\theta\le\pi/4\), the center-compensated determinant obeys

$$
|E_K(Re^{i\theta};\phi)|
\le 2^K\|\phi\|_\infty^K
\exp[-\pi R^2\sin(2\theta)+2\pi KR\sin\theta].
\tag{4}
$$

Since \(\sin(2\theta)\ge\sqrt2\sin\theta\), the integral of this bound over the arc is \(O_{K,\phi}(R^{-1})\) as \(R\to\infty\). The same estimate applies to the negative ray rotated into the third quadrant. Cauchy's theorem therefore proves

$$
\boxed{
\mathcal Z_K[\phi]
=\int_{\mathbb R}e^{-\pi t^2}
D_K(e^{i\pi/4}t;\phi)\,dt.
}
\tag{5}
$$

The right side is absolutely convergent by (3). This rotation needs the center chirp \(e^{i\pi\xi^2}\); it is not a rotation of the trace-only Fourier integral. It also does not require a contour continuation of \(\phi\) away from the original strip.

For the pure backbone, completion of the square has another exact interpretation:

$$
E_K(\xi)=
\det\!\left[
\int_{-1+\xi/K}^{1+\xi/K}
e^{i\pi Kt^2+2\pi i(j-k)t}\,dt
\right]_{j,k=0}^{K-1}.
\tag{6}
$$

For complex \(\xi\), the integration segment in (6) is the translated straight segment. The row and column phase factors from completing the square cancel in the determinant; the remaining scalar is precisely the center compensation. Formula (6) is an identity for a sliding finite window, not a replacement by the whole real line.

Neither (3) nor (5) supplies a useful signed lower bound. For example, the direct absolute bound in (5) contains \(e^{-\pi t^2+\sqrt2\pi K|t|}\), whose maximum has a quadratic exponential size.

## Endpoint multiplicity with a full one-body source

Let \(z=e^{2\pi iu}\), \(f(u)=e^{i\pi Ku^2}\phi(u)\), and let \(T\) be the lower-triangular Pascal difference matrix

$$
T_{jr}=(-1)^{j-r}\binom jr,\qquad 0\le r\le j\le K-1.
$$

Since \(\det T=1\), the transformation \(\widetilde M=T M_K T^T\) preserves the determinant exactly. Its entries are

$$
\boxed{
\widetilde M_{jk}(\xi;\phi)=
\int_{-1}^1 e^{2\pi i\xi u}
f(u)(z-1)^j(z^{-1}-1)^k\,du.
}
\tag{7}
$$

Both endpoints have \(z=1\). Thus the amplitude in (7) vanishes to order \(j+k\) at each endpoint. Put

$$
b_\phi(\xi)=(-1)^K
\left[e^{2\pi i\xi}\phi(1)-e^{-2\pi i\xi}\phi(-1)\right],
\qquad
G_K=\prod_{j=0}^{K-1}(j!)^2.
\tag{8}
$$

If \(\phi\in C^{2K}[-1,1]\), integration by parts gives, uniformly for real \(|\xi|\to\infty\),

$$
\widetilde M_{jk}(\xi;\phi)
=\frac{(-1)^j b_\phi(\xi)(j+k)!}
{2\pi i\,\xi^{j+k+1}}
+O_{K,\phi}(|\xi|^{-j-k-2}).
\tag{9}
$$

Indeed, the first surviving endpoint derivative has order \(r=j+k\) and value

$$
\left.\frac{d^r}{du^r}
\left[f(u)(z-1)^j(z^{-1}-1)^k\right]\right|_{u=\pm1}
=r!(2\pi i)^j(-2\pi i)^k f(\pm1).
$$

Extracting \(\xi^{-j}\) from row \(j\), \(\xi^{-k}\) from column \(k\), and \(\xi^{-1}\) from each row, the total extracted exponent is \(K^2\). The factorial Hankel determinant is \(\det[(j+k)!]=G_K\). Consequently

$$
\boxed{
D_K(\xi;\phi)=
(-1)^{K(K-1)/2}G_K
\left[\frac{b_\phi(\xi)}{2\pi i}\right]^K
\xi^{-K^2}
+O_{K,\phi}(|\xi|^{-K^2-1}).
}
\tag{10}
$$

The endpoint factor may vanish at special FI values; (10) is an additive asymptotic expansion and does not divide by that factor. In particular,

$$
D_K(\xi;\phi)=O_{K,\phi}(|\xi|^{-K^2}).
\tag{11}
$$

This conclusion keeps unequal endpoint values and the entire one-body field. It does not use analyticity of \(\phi\) off the contour.

There is also an explicit derivative-norm version. For \(r=j+k\), define

$$
\begin{aligned}
g_{jk}(u)&=f(u)(z-1)^j(z^{-1}-1)^k,\\
A_{jk}&=
\frac{|g_{jk}^{(r)}(1)|+|g_{jk}^{(r)}(-1)|
+\|g_{jk}^{(r+1)}\|_{L^1[-1,1]}}
{(2\pi)^{r+1}}.
\end{aligned}
$$

After \(r+1\) integrations by parts and the same row and column scaling, Hadamard's inequality yields

$$
\boxed{
|D_K(\xi;\phi)|
\le |\xi|^{-K^2}
\prod_{j=0}^{K-1}
\left(\sum_{k=0}^{K-1}A_{jk}^2\right)^{1/2}.
}
\tag{12}
$$

This is useful when a full auxiliary-field construction supplies derivative bounds for its actual \(\phi\). It does not justify uniformity in that auxiliary field without those bounds.

## Exact endpoint-ray integral

For \(\phi=1\) and real \(\xi>2K-1\), every moment contour may be pushed upward. The upper horizontal segment vanishes because \(\xi+n-K>0\) for \(|n|\le K-1\). The two remaining endpoint rays give

$$
m_n(\xi)=i(-1)^K\int_0^\infty
e^{-i\pi Ky^2-2\pi\xi y-2\pi ny}
\left[
e^{-2\pi i\xi+2\pi Ky}
-e^{2\pi i\xi-2\pi Ky}
\right]dy.
\tag{13}
$$

All endpoint angular variables are now \(z=e^{-2\pi y}\). Writing \(P=K(K-1)/2\), a second application of Andréief gives

$$
\boxed{
\begin{aligned}
D_K(\xi)
={}&\frac{i^K(-1)^{K^2+P}}{K!}
\int_{\mathbb R_+^K}
e^{-2\pi\xi\sum_i y_i-i\pi K\sum_i y_i^2}\\
&\quad\times
\prod_i\left[
e^{-2\pi i\xi+2\pi Ky_i}
-e^{2\pi i\xi-2\pi Ky_i}
\right]
\prod_{i<j}(2\sinh\pi(y_i-y_j))^2\,d^Ky.
\end{aligned}
}
\tag{14}
$$

Both endpoint populations remain inside the same signed integrand. Formula (14) is not an assertion that the integrand is positive.

Use

$$
\begin{aligned}
|e^{-2\pi i\xi+2\pi Ky}-e^{2\pi i\xi-2\pi Ky}|
&\le2e^{2\pi Ky},\\
2|\sinh(\pi d)|&\le2\pi|d|e^{\pi|d|},\\
\sum_{i<j}|y_i-y_j|&\le(K-1)\sum_i y_i.
\end{aligned}
$$

The Laguerre integral

$$
\frac1{K!}\int_{\mathbb R_+^K}
e^{-a\sum_i y_i}\Delta(y)^2\,d^Ky
=G_Ka^{-K^2}
$$

then proves the explicit bound

$$
\boxed{
|D_K(\xi)|
\le
\frac{2^K G_K}
{(2\pi)^K(\xi-2K+1)^{K^2}},
\qquad \xi>2K-1.
}
\tag{15}
$$

Since \(D_K(-\xi)=D_K(\xi)\), the same bound applies with \(|\xi|\) in place of \(\xi\).

## Complete tail bound

For \(R>2K-1\), equations (2) and (15) give

$$
\boxed{
\left|
e^{-i\pi/4}\int_{|\xi|\ge R}E_K(\xi)\,d\xi
\right|
\le
\frac{2^{K+1}G_K}{(2\pi)^K(K^2-1)}
(R-2K+1)^{1-K^2}.
}
\tag{16}
$$

This bounds the actual center integral tail, since the real-axis center chirp has modulus one. Elementary summation of \(\log G_K=2\sum_{m=1}^{K-1}(K-m)\log m\) gives

$$
\log G_K=K^2\log K-\frac32K^2+O(K\log K).
$$

In particular,

$$
\boxed{
\left|
e^{-i\pi/4}\int_{|\xi|\ge3K}E_K(\xi)\,d\xi
\right|
\le
\exp\!\left[-\frac32K^2+O(K\log K)\right].
}
\tag{17}
$$

More generally \(R=BK\), \(B>2\), gives quadratic exponent
\(-[\,\tfrac32+\log(B-2)\,]K^2+O(K\log K)\). This is a decaying quadratic bound when \(B>2+e^{-3/2}\).

Thus a proof that

$$
\left|e^{-i\pi/4}\int_{-3K}^{3K}E_K(\xi)\,d\xi\right|
\ge e^{-o(K^2)}
\tag{18}
$$

would immediately prove the same lower-rate statement for the whole finite strip. The tails cannot cancel a central contribution of the size in (18). No such signed central lower bound is proved here.

## Far-tail sector obstruction

For the pure backbone, the leading endpoint factor in (10) vanishes at every half-integer FI value. At an integer \(N\), one more integration by parts in each entry of (7) gives

$$
\widetilde M_{jk}(N)
=\frac{(-1)^j iK(-1)^K(j+k+1)!}
{\pi N^{j+k+2}}
+O_K(N^{-j-k-3}).
$$

Since

$$
\det[(j+k+1)!]_{j,k=0}^{K-1}
=\prod_{j=0}^{K-1}j!(j+1)!,
$$

the fixed-\(K\), integer-\(N\) asymptotic is

$$
\boxed{
D_K(N)=
i^K(-1)^{K(K+1)/2}
\left(\frac K\pi\right)^K
\left[\prod_{j=0}^{K-1}j!(j+1)!\right]
N^{-K(K+1)}\bigl(1+O_K(N^{-1})\bigr).
}
\tag{19}
$$

The leading phase in (19) is \(1\) for even \(K\), and \(-i\) for odd \(K\). The center compensation instead gives

$$
E_K(N)=(-1)^N D_K(N).
\tag{20}
$$

The even and odd integer subsequences therefore approach opposite phase rays. For any fixed \(K\), no single sector of aperture strictly below \(\pi\) contains the nonzero center integrand on the entire sufficiently distant real tail. This rules out a global strict-sector shortcut, even though those oppositely phased tails are extremely small by (16).

The remaining viable sector question concerns a central integral, or an average over FI cells, with the tail estimated separately. Pointwise numerical sector behavior in a bounded FI window is not enough to establish (18).

## Source interface and remaining issue

The center rotation (5), the determinant-preserving transformation (7), and the endpoint expansion (10) apply to the full one-body field supplied by the auxiliary representation of \(h,v\). Their endpoint coefficient is \(b_\phi\), not the pure sine factor, and their derivative constants depend on the actual field. The physical source average and any marked endpoint current must still be taken with those quantities intact.

The explicit population-uniform estimate (15) was proved only for \(\phi=1\). Extending its endpoint-ray argument to a full source requires control of that source on the rays; the real-contour derivative estimate (12) is an alternative that avoids such a continuation. Neither condition may be silently assumed after an auxiliary-field average.

The pure backbone now has an exact finite-window center problem with a quadratically small certified tail. Its nonzero subquadratic lower bound, and the transfer of such a lower bound through the complete physical \(h,v\) source, remain open.
