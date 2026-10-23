# Signed asymptotic of the complete attractive polygon marginal

Date: 2026-10-23. The complete highest cyclotomic contact coefficient has a nonzero signed asymptotic on a fixed complex neighborhood of every attractive real point in [polygon pressure](double-scalar-polygon-pressure.md). The original anchor torus is retained. A diagonal contour rotation, a dimension-uniform quartic bound, and [the global complement estimate](double-scalar-polygon-complement.md) control the entire powered-kernel marginal.

The result concerns that complete Laurent coefficient at ranks divisible by the polygon order. Other normal coefficients and other components of the coupled Abel current can still cancel it. No coefficient-window result for the full index follows. The deduction awaits independent review.

## Complete physical quantity

Fix the integers \(a\ge1\), \(d\ge2\), and an attractive real point

\[
0<p_0<1,\qquad u_0>1,\qquad q_0u_0<p_0^{2a},\qquad q_0>0,
\tag{1}
\]

with the additional physical divisor coincidences excluded as in the preceding note. Let \(\lambda=(p,q,u)\) range over a sufficiently small fixed complex neighborhood \(\mathcal U\) of this point. Set \(P=p^d\), \(Q=q^d\), and \(U=u^d\). The full canceled polygon kernel is

\[
K_\lambda(z)=U^{2a}\prod_{j=1}^a
\frac{\theta(P^jz/U;Q)\theta(P^j/(Uz);Q)}
{\theta(P^jz;Q)\theta(P^j/z;Q)}.
\tag{2}
\]

It is the physical gamma kernel after its exact nome telescope, not an independently assigned interaction. The complete highest current is

\[
\mathcal H_{dm}(\lambda)=\frac{\mathfrak a_d(\lambda)^m}{m!}Z_m(\lambda),
\qquad
Z_m(\lambda)=\int_{\mathbb T^m}\prod_{i<j}K_\lambda(A_i/A_j)^d\,d\mu(A).
\tag{3}
\]

Here \(\mathfrak a_d\) is the nonzero physical polygon activity. Its original normalization, all physical slots, and the single eventual abelian division are unchanged.

Choose the logarithm continued from the positive real kernel,

\[
L_\lambda(\phi)=\log K_\lambda(e^{i\phi}),\qquad
\ell_\lambda=L_\lambda(0),\qquad
V_\lambda(\phi)=\ell_\lambda-L_\lambda(\phi).
\tag{4}
\]

This is an even analytic function in a common complex angular strip. Define

\[
A_\lambda=-\frac12L_\lambda''(0),\qquad
B_\lambda=\frac1{24}L_\lambda^{(4)}(0).
\tag{5}
\]

In the Fourier notation of polygon pressure,

\[
A_\lambda=\sum_{n\ge1}n b_n(\lambda),\qquad
B_\lambda=\frac1{12}\sum_{n\ge1}n^3b_n(\lambda).
\tag{6}
\]

Both sums converge normally after \(\mathcal U\) is reduced. At the real base point, \(A_0>0\). Every complex power of \(A_\lambda\) below uses the branch continued from that positive value.

## Asymptotic

Uniformly on a fixed smaller neighborhood whose closure lies in \(\mathcal U\),

\[
\boxed{
Z_m(\lambda)
=e^{d\binom m2\ell_\lambda}
\sqrt m\,(4\pi d A_\lambda m)^{-(m-1)/2}
\exp\!\left(\frac{3B_\lambda}{2dA_\lambda^2}\right)
\left[1+O(m^{-1/2})\right].
}
\tag{7}
\]

Equivalently, the last exponential is
\(\exp[(\sum n^3b_n)/(8dA_\lambda^2)]\). In particular the whole integral is eventually nonzero throughout this fixed complex neighborhood, through every integer \(m\), and

\[
\boxed{
\lim_{m\to\infty}\frac1{(dm)^2}\log|\mathcal H_{dm}(\lambda)|
=\frac{\operatorname{Re}\ell_\lambda}{2d}.
}
\tag{8}
\]

The convergence in (8) is locally uniform. The real attractive pressure is strictly positive, so \(\mathcal U\) can also be chosen with a positive uniform rate. The signed marginal therefore retains its quadratic growth on an open complex parameter set, not only on the positive real slice.

## Diagonal coordinate and Gaussian normalization

Fix a sufficiently small \(\delta>0\), independent of rank. Let \(\mathcal D_\delta\) contain the configurations lying in one circle arc of length \(\delta\). Modulo common rotation, every such configuration has a unique real lift

\[
H_m=\{x\in\mathbb R^m:\ \sum_i x_i=0\},\qquad
\mathcal P_\delta=\{x\in H_m:\ \max_i x_i-\min_i x_i<\delta\}.
\tag{9}
\]

The uniqueness is modulo the already integrated common circle; \(\delta<\pi\) excludes a competing unwrap. Anchor coordinates \(y_i=\theta_i-\theta_m\), \(1\le i<m\), obey \(y_i=x_i-x_m\). Their Euclidean Jacobian is

\[
dy_1\cdots dy_{m-1}=\sqrt m\,d\sigma_{H_m}(x).
\tag{10}
\]

For example, the inverse map has column Gram matrix \(I-\mathbf1\mathbf1^T/m\), whose determinant is \(1/m\). Thus the normalized diagonal integral is exactly

\[
\frac{\sqrt m}{(2\pi)^{m-1}}
\int_{\mathcal P_\delta}
\exp\!\left[-d\sum_{i<j}V_\lambda(x_i-x_j)\right]d\sigma_{H_m}(x).
\tag{11}
\]

There is one common rotation, not \(m\) competing diagonal saddles. The identities

\[
\sum_{i<j}(x_i-x_j)^2=m\sum_i x_i^2,
\qquad
\sum_{i<j}(x_i-x_j)^4
=m\sum_i x_i^4+3\left(\sum_i x_i^2\right)^2
\tag{12}
\]

hold on \(H_m\). In particular the exact Gaussian normalization of (11) is

\[
G_m(A)=\sqrt m\,(4\pi d A m)^{-(m-1)/2}.
\tag{13}
\]

## A uniform Gaussian moment bound

Let \(G=(G_1,\ldots,G_m)\) be the standard centered Gaussian on \(H_m\); its covariance is \(I-\mathbf1\mathbf1^T/m\). For each fixed \(C>0\), there are \(\eta>0\) and \(C_1<\infty\), independent of \(m\), such that

\[
\boxed{
\mathbb E\left[
\exp\!\left(
\frac C m\sum_iG_i^4+
\frac C{m^2}\left(\sum_iG_i^2\right)^2
\right)
\mathbf1_{\max|G_i|\le\eta\sqrt m}
\right]\le C_1.
}
\tag{14}
\]

This bound remains true with any prescribed fixed multiple of \(C\), after reducing \(\eta\). The cutoff is essential: an unrestricted positive quartic exponential has no Gaussian moment.

Here is a direct proof retaining the trace-zero conditioning. For the first term, take independent standard real Gaussians \(Y_i\), and put

\[
M_m=\mathbb E\left[e^{C Y_1^4/m}\mathbf1_{|Y_1|\le\eta\sqrt m}\right].
\]

If \(C\eta^2<1/4\), the inequality \(e^t-1\le te^t\) gives

\[
M_m\le1+\frac C m\mathbb E[Y_1^4e^{C\eta^2Y_1^2}]
\le1+\frac{C_2}{m}.
\tag{15}
\]

Normalize the one-variable truncated weight to a probability density \(w_m\). Its variance is bounded above and below, its derivative has uniformly bounded total variation, and it converges in \(L^1\) to the standard Gaussian with error \(O(m^{-1})\). These facts follow directly from (15), its analogues with fixed powers of \(Y_1\), and

\[
\frac{d}{dy}\left(-\frac{y^2}2+\frac{Cy^4}{m}\right)
=-y+\frac{4Cy^3}{m};
\]

the cutoff jump is exponentially small. The density \(f_m\) of a sum of \(m\) independent \(w_m\) variables satisfies

\[
f_m(0)\le C_3m^{-1/2}.
\tag{16}
\]

For completeness, Fourier inversion proves (16) without a uniform central-limit theorem assumption. For small \(|t|\), the characteristic function obeys \(|\widehat w_m(t)|\le1-c t^2\), using its uniform mass on a fixed interval and its variance lower bound. On a fixed intermediate interval away from zero, its \(L^1\) proximity to the Gaussian gives \(|\widehat w_m(t)|\le r<1\). Integration by parts and the variation bound give \(|\widehat w_m(t)|\le C_4/|t|\) on the remaining tail. Integrating the \(m\)-th powers of these three bounds gives \(C_3m^{-1/2}\). Finitely many small \(m\) are absorbed in the constant.

Conditioning \(\sum Y_i=0\) gives exactly the Gaussian \(G\). Since the ordinary Gaussian sum has density \((2\pi m)^{-1/2}\) at zero,

\[
\mathbb E\left[e^{C\sum G_i^4/m}\mathbf1_{\max|G_i|\le\eta\sqrt m}\right]
=M_m^m\,\frac{f_m(0)}{(2\pi m)^{-1/2}}
\le C_5.
\tag{17}
\]

For the second term in (14), \(R=\sum G_i^2\) has the \(\chi^2_{m-1}\) distribution. On the cutoff, \(R\le\eta^2m^2\). Split at \(R=Km\). Below it the extra factor is at most \(e^{CK^2}\). Above it, choose \(C\eta^2<1/8\) and use

\[
e^{CR^2/m^2}\le e^{R/8},\qquad
\mathbb E[e^{R/8}\mathbf1_{R>Km}]
\le e^{-Km/8}\mathbb E e^{R/4}
=e^{-Km/8}2^{(m-1)/2}.
\tag{18}
\]

A fixed sufficiently large \(K\) bounds this uniformly. Cauchy–Schwarz, applied with \(2C\) in the two separate bounds, proves (14).

## Rotation of the complete fixed tube

Set

\[
\zeta_\lambda=(A_0/A_\lambda)^{1/2},\qquad
\zeta_{\lambda,t}=1+t(\zeta_\lambda-1),\quad 0\le t\le1.
\tag{19}
\]

Reduce \(\mathcal U\) so these scalars are close to one and
\(\operatorname{Re}(A_\lambda\zeta_{\lambda,t}^2)\ge c_*>0\). The entire homotopy \(\zeta_{\lambda,t}\mathcal P_\delta\) lies in the common holomorphic angular strip. Cauchy's theorem on the complexified trace hyperplane replaces (11) by its integral on \(\zeta_\lambda\mathcal P_\delta\), plus the side chain swept out by the boundary.

That side chain is exponentially small relative to \(|G_m(A_\lambda)|\). The details matter because the dimension grows. A facet of \(\mathcal P_\delta\) has \(x_i-x_j=\delta\) and unit normal \((e_i-e_j)/\sqrt2\). The homotopy Jacobian along it has absolute factor

\[
|\zeta_{\lambda,t}|^{m-2}|\zeta_\lambda-1|\frac\delta{\sqrt2}.
\tag{20}
\]

There are at most \(m(m-1)\) facets. In the whole polytope, the even Taylor expansion bounds the exponent in absolute value by the Gaussian with coefficient
\(a_t=\operatorname{Re}(A_\lambda\zeta_{\lambda,t}^2)\), multiplied by

\[
\exp\!\left[C\left(m\sum_i x_i^4+
\left(\sum_i x_i^2\right)^2\right)\right].
\tag{21}
\]

After the Gaussian scaling, (14) gives a uniform second moment for (21), provided \(\delta\) was chosen small enough.

An exact facet can be bounded by a slab of thickness \(1/m\) immediately inside the polytope. Moving its two extreme coordinates toward one another stays in the polytope. The logarithmic integrand derivative along this motion is at most \(Cm\delta\), so the facet integral is at most \(Cm\) times the slab integral. Every point of the slab has \(|x_i-x_j|\ge\delta/2\) for large \(m\). Under the coefficient-\(a_t\) Gaussian, \(x_i-x_j\) has variance \((d a_t m)^{-1}\). Cauchy–Schwarz and (14) therefore bound the weighted slab integral by

\[
C e^{-c_6\delta^2m}
\left(\frac\pi{d a_t m}\right)^{(m-1)/2}.
\tag{22}
\]

The ratio between this Gaussian volume with the factor in (20) and the absolute signed normalization in (13) has exponential part

\[
\left(\frac{|A_\lambda\zeta_{\lambda,t}^2|}
{\operatorname{Re}(A_\lambda\zeta_{\lambda,t}^2)}\right)^{(m-1)/2}
\le e^{C_7\varepsilon^2m},
\tag{23}
\]

where \(\varepsilon\) bounds the complex parameter displacement. Choose the fixed neighborhood so \(C_7\varepsilon^2<c_6\delta^2/2\). The polynomial facet, slab, and Jacobian factors are then absorbed in the remaining exponential gap. Consequently the whole side chain is

\[
O(e^{-c_8m})|G_m(A_\lambda)|.
\tag{24}
\]

No microscopic real-cycle tail is compared directly with a complex Gaussian normalization; the fixed tube is rotated first.

## Quartic limit on the rotated tube

After \(x\mapsto\zeta_\lambda x\), the quadratic exponent is exactly \(-dA_0m\sum x_i^2\). Let

\[
G_i=\sqrt{2dA_0m}\,x_i,
\qquad R=\sum_iG_i^2.
\]

The remaining exponent is

\[
T_m(\lambda,G)
=\frac{B_\lambda}{4dA_\lambda^2}
\left[\frac1m\sum_iG_i^4+3\left(\frac Rm\right)^2\right]
+\mathcal R_m,
\tag{25}
\]

where, on the fixed tube,

\[
|\mathcal R_m|\le\frac C{m^2}\sum_i|G_i|^6.
\tag{26}
\]

The bound follows from the uniform sixth-order Taylor remainder and
\(\sum_{i<j}|x_i-x_j|^6\le32m\sum_i|x_i|^6\). The exact original source remains in \(A_\lambda\), \(B_\lambda\), and this analytic remainder.

Under the trace-zero Gaussian,

\[
\frac1m\sum_iG_i^4\longrightarrow3,
\qquad \frac Rm\longrightarrow1
\tag{27}
\]

in \(L^2\), with errors \(O(m^{-1/2})\). These are elementary Gaussian moment estimates. For example \(R\sim\chi^2_{m-1}\), and if \(v=1-1/m\), the covariance of two fourth powers is

\[
\operatorname{Cov}(G_i^4,G_j^4)
=72v^2\Pi_{ij}^2+24\Pi_{ij}^4,
\qquad \Pi_{ij}=\delta_{ij}-1/m.
\tag{28}
\]

The variance of the average in (27) is therefore \(O(m^{-1})\). Also the right side of (26) has \(L^2\) norm \(O(m^{-1})\). Thus

\[
T_m\longrightarrow\frac{3B_\lambda}{2dA_\lambda^2}
\quad\text{in }L^2,
\tag{29}
\]

uniformly on the parameter neighborhood, with error \(O(m^{-1/2})\).

The convergence of exponentials is not inferred from (29) alone. On the fixed tube, the sixth-order remainder is bounded by a constant times the same fourth-order expression because \(\max|x_i|\le\delta\). Equation (14), with an increased fixed constant, therefore gives

\[
\mathbb E\bigl[e^{2|T_m|}\mathbf1_{x\in\mathcal P_\delta}\bigr]\le C_9.
\tag{30}
\]

The Gaussian probability of the omitted tube complement is \(O(m^2e^{-c_{10}m})\). Cauchy–Schwarz applied to
\(|e^z-e^w|\le|z-w|(e^{|z|}+e^{|w|})\), together with (29)–(30), now gives

\[
\mathbb E\left[e^{T_m}\mathbf1_{x\in\mathcal P_\delta}\right]
=\exp\!\left(\frac{3B_\lambda}{2dA_\lambda^2}\right)
\left[1+O(m^{-1/2})\right].
\tag{31}
\]

The exponential factor is bounded away from zero on a compact smaller neighborhood. The rotation Jacobian \(\zeta_\lambda^{m-1}\) turns the coefficient-\(A_0\) Gaussian into exactly \(G_m(A_\lambda)\). Equations (24) and (31) establish the local signed asymptotic with its correct phase and quartic constant.

## Complete-cycle assembly

[The fixed-tube complement theorem](double-scalar-polygon-complement.md), applied to (4), proves

\[
\int_{\mathbb T^m\setminus\mathcal D_\delta}
\left|e^{-d\sum_{i<j}V_\lambda(\theta_i-\theta_j)}\right|d\mu
\le Ce^{-\kappa m}|G_m(A_\lambda)|.
\tag{32}
\]

That theorem keeps the full Gaussian volume of the large core, includes all outlier populations, and explicitly absorbs the modulus-to-signed Gaussian discrepancy. Combining (32) with the local result proves (7) for the original complete torus integral. Thus the nonzero factor in (7) cannot be canceled by the remainder of this particular powered marginal.

Equation (3) then gives (8), since \(\log|\mathfrak a_d^m/m!|=O(m\log m)\). The diffuse original-slot filter is one on the highest polygon coefficient and therefore obeys the same theorem. The central original-slot filter is zero there. The actual scalar residue generally uses lower normal coefficients as well; neither their asymptotic nor their cancellation with (3) is determined by (7).
