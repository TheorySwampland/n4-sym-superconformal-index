# Signed cloud control with a shrinking collar

Date: 2026-10-20. The separated five-string fiber theorem extends to polynomially shrinking collars. For collar width $\eta_N=N^{-a}$ with any fixed $0<a<1$, its normalized signed fiber remains $1+O(N^{a-1})$, uniformly for macroscopic cloud and core ranks, under the quantitative primitive bounds stated below. The estimate retains the complex first-mode field and all physical higher modes.

The new ingredient is a finite-rank signed estimate for a positive scalar gas. Its proof controls each Fourier Slater determinant before averaging; it does not replace the fermionic determinant by absolute connected graphs. The collar-scale boundary $\eta_N\asymp N^{-1}$ is not covered by the vanishing-error conclusion. Exact crossing and dense capture require the separate algebraic constructions.

## Uniform signed linear statistic

Let $0<R<1$, and let $\mathbb E_{M,R}$ be the normalized positive rank-$M$ scalar ensemble on a circle, with the center coordinate rescaled to $|v|=1$. Its Cauchy expansion is a positive mixture over sets of distinct occupied Fourier modes $S=\{n_1,\ldots,n_M\}\subset\mathbb Z_{\ge0}$, with weights proportional to $R^{\sum n_j}$. Conditional on $S$, the density is the normalized squared Slater determinant of the orthonormal functions $e^{in_j\theta}$.

Let $f$ be a bounded complex function on the circle with zero mean. Write $\|f\|_2^2=\int|f|^2d\theta/(2\pi)$. If

$$
\|f\|_\infty\le\log(3/2),
\tag{1}
$$

then

$$
\boxed{
\left|\mathbb E_{M,R}
\exp\left(\sum_{j=1}^M f(v_j)\right)-1\right|
\le \exp\bigl(3M\|f\|_2^2\bigr)-1.
}
\tag{2}
$$

The bound is uniform in $R$ and in the occupied modes. A nonzero constant term of $f$ is removed first and contributes its exact factor $e^{M f_0}$.

To prove (2), fix $S$. Andreief's identity expresses its expectation as $\det(I+E)$, where

$$
E_{ab}=\int(e^{f(\theta)}-1)
e^{i(n_a-n_b)\theta}\frac{d\theta}{2\pi}.
\tag{3}
$$

Put $b=\|f\|_\infty$. Compression of multiplication gives $\|E\|\le e^b-1\le1/2$. The zero mean removes the linear contribution to the trace:

$$
|\operatorname{Tr}E|
\le \frac{M}{2}e^b\|f\|_2^2.
\tag{4}
$$

For each fixed row, the mode differences form a subset of the Fourier indices. Parseval therefore gives

$$
\|E\|_{\rm HS}^2
\le M\|e^f-1\|_2^2
\le M e^{2b}\|f\|_2^2.
\tag{5}
$$

The convergent logarithm series and $|\operatorname{Tr}E^j|\le\|E\|_{\rm HS}^2\|E\|^{j-2}$ for $j\ge2$ imply

$$
|\log\det(I+E)|
\le
\frac{M}{2}e^b\|f\|_2^2
+\frac{M e^{2b}\|f\|_2^2}{2(1-\|E\|)}
\le3M\|f\|_2^2.
\tag{6}
$$

Thus each conditional determinant differs from one by at most the right side of (2). Averaging with the positive Slater weights proves the assertion. In particular, the expectation is nonzero whenever $3M\|f\|_2^2<\log2$.

## Coboundary field near a shrinking collar

Use the full physical primitive $A_\delta$ and exact mixed five-string identity from [finite-beta-mixed-five-string-cloud.md](finite-beta-mixed-five-string-cloud.md):

$$
B_\delta(x)=t^{-5}\frac{A_\delta(x)}{A_\delta(Rx)},
\qquad R=t^5=e^{-5\delta}.
\tag{7}
$$

For a core $z_1,\ldots,z_K$ and cloud radius $\rho$, remove the integer winding of each $A_\delta(\rho v/z_j)$ and write its single-valued logarithm as

$$
\log A_\delta(\rho v/z_j)
=\nu_j\log v+b_{j,0}
+\sum_{m\ne0}b_{j,m}v^m.
\tag{8}
$$

Equation (8) is understood on an annular collar where the primitive has no zero or pole. The quantitative input needed here is

$$
\boxed{
|b_{j,m}|\le\frac{C_0}{|m|}e^{-\eta|m|},
\qquad m\ne0,
\qquad 5\delta\le\eta/2.
}
\tag{9}
$$

The constant $C_0$ is independent of $j,N$, and $\eta$. For the physical meromorphic primitive, this follows when core and cloud radii remain in fixed compact subsets of $(0,\infty)$ and every primitive zero and pole has logarithmic radial distance at least $\eta$ from the cloud circle. On such compact sets only a bounded number, counted with multiplicity, of the primitive's zero and pole factors can approach the circle. Each elementary logarithmic factor supplies the $e^{-\eta|m|}/|m|$ bound; the remaining infinite-product tail is uniformly analytic on a fixed wider collar. This is a quantitative distance hypothesis, stronger than merely saying that the circle itself contains no divisor.

After extracting the exact constant factor $R^{-(K+\sum_j\nu_j)}$ per cloud particle, the core-induced field has Fourier coefficients

$$
f_m=(1-R^m)\sum_{j=1}^K b_{j,m},\qquad m\ne0.
\tag{10}
$$

For negative as well as positive $m$, (9) gives

$$
|f_m|\le C\delta K e^{-\eta|m|/2}.
\tag{11}
$$

The conditional first field contributes only to $m=\pm1$, with coefficients $O(N\delta)$ for bounded physical $c$ and cloud radii in the stated compact set. Including it in $f$, still with $f_0=0$, yields

$$
\|f\|_\infty
\le C\frac{\delta(K+N)}{\eta},
\qquad
\|f\|_2^2
\le C\frac{\delta^2(K+N)^2}{\eta}.
\tag{12}
$$

The constants retain the complete physical primitive; no regular Fourier mode is discarded.

## Balanced signed fiber

Let $K+5M\le N$, $\delta=\beta/N^2$, and suppose $N\eta_N\to\infty$. Equations (2) and (12) imply

$$
\mathbb E_{M,R}\exp\left(\sum_jf(v_j)\right)
=1+O\left(\frac1{N\eta_N}\right).
\tag{13}
$$

The complete regular interaction among the five-string centers can also be retained. Its fused coefficients obey the previously established exponential bound $C\delta^2m^2e^{-\sigma m}$, so its exponent $V$ satisfies the pointwise estimate

$$
\|V\|_\infty\le C\delta^2M^2=O(N^{-2}).
\tag{14}
$$

To combine it with the complex one-body field, apply (2) also to $\operatorname{Re}f$, which has zero mean. It bounds $\mathbb E\exp(\sum_j\operatorname{Re}f(v_j))$ uniformly by $1+O((N\eta_N)^{-1})$. Consequently inserting $e^V$ changes (13) by $O(N^{-2})$.

Restoring the exact scalar and winding factors gives the full signed fiber estimate

$$
\boxed{
\mathcal I_{M\mid K}
=\frac{t^{-10M^2}}{(R;R)_M}
R^{-M(K+\sum_j\nu_j)}
\left[1+O\left(\frac1{N\eta_N}\right)\right].
}
\tag{15}
$$

The leading factor is positive. With uniformly bounded primitive winding per core point, its logarithm is $O(N\log N)$. For $\eta_N=N^{-a}$, $0<a<1$, the error is $O(N^{a-1})$ and the fiber is nonzero for all sufficiently large $N$.

The result is a uniform signed integration over the macroscopic cloud, conditional on the displayed core geometry. It supplies no relative estimate after integrating a strongly cancelling core: the resulting error is still bounded by the core's total variation multiplied by the relative fiber bound.

## Which cores can meet a shrinking collar densely

There is a useful deterministic geometric qualification. Suppose core points lie on a fixed continuous radial graph $z=e^{h(\theta)+i\theta}$, where $h$ is strictly monotone, and their empirical angle measures converge to an atomless measure. In a fixed compact range of core and cloud radii, only finitely many primitive image radii need be considered. A primitive zero or pole within logarithmic distance $\eta_N\to0$ of the cloud circle then requires a core point in one of finitely many shrinking intervals of $h(\theta)$.

The empirical radial measures converge to an atomless measure as well. Their mass in intervals of vanishing length tends uniformly to zero. Thus only $o(N)$ core variables can lie in those primitive collar bands, even if the cloud radius varies within the compact range. A macroscopic number of such radial contacts requires an atom in the limiting radial distribution, a radial plateau, or failure of the assumed core geometry.

This observation does not discard those exceptional variables or estimate their residues. Removing $o(N)$ points and controlling their actual signed currents are separate operations. It does identify where dense collar-crossing algebra is needed and where the uniform signed estimate (15) applies directly.
