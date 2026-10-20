# Joint summation of the native hook source

Date: 2026-10-20. The multicycle Gram estimate in [ward-native-gram-compression.md](ward-native-gram-compression.md) makes the complete thermal hook source absolutely summable on an explicit nonempty domain of four independent coefficient radii. The bound is uniform in rank and sums every tangential charge, every hook degree, and every thermal degree simultaneously. It removes the factorial obstruction left in [ward-thermal-partition-shift.md](ward-thermal-partition-shift.md) on this small-activity domain. It does not establish the proposed full physical character estimate or cross its required gravitational threshold.

## Full generating function

Keep the notation of ward-thermal-partition-shift.md:

$$
D_m=1-h^m,\qquad M_m=(1-q^m)(1-u^m),\qquad y_m=(-hz)^m,
$$
$$
Z_A=\prod_{m\ge1}(D_m+y_m)^{-1},\qquad
\mathcal W_N(h,q,u,z)=Z_A I_N,
\tag{1}
$$

where $I_N$ is the exact finite-rank Haar integral with double-trace activity $1-M_m/(D_m+y_m)$. For $N\ge1$, its normalized native expansion is

$$
\mathcal W_N
=\prod_{m\ge1}\left(1+\frac{y_m}{D_m}\right)^{-1}
\sum_\nu\frac{S_\nu}{z_\nu}G_{N,\nu}(h),
\tag{2}
$$
$$
S_m=\frac{q^m+u^m-(qu)^m}{D_m}
+\sum_{\ell\ge1}(-1)^{\ell-1}
\frac{M_m y_m^\ell}{D_m^{\ell+1}},
\qquad S_\nu=\prod_iS_{\nu_i}.
\tag{3}
$$

The scalar hook factor in (2) is retained. The finite normalized Gram polynomial is $G_{N,\nu}=\langle p_\nu,p_\nu\rangle_{N;h,0}$. No rank-dependent vacuum denominator has been added.

For radii $H,Q,U,Z\ge0$, let

$$
\|F\|_{H,Q,U,Z}
=\sum_{d,a,c,b\ge0}
H^dQ^aU^cZ^b\left|[h^dq^au^cz^b]F\right|.
\tag{4}
$$

This is a coefficient norm in all four variables, including the thermal variable $h$.

## Gram estimate and the degree reserve

For $n=|\nu|$ the previously derived affine-character contraction gives

$$
\|G_{N,\nu}\|_{h,1}
\le\sqrt{K_n}\,2^{\ell(\nu)}z_\nu,
\qquad K_n=\sum_{j=0}^np(j)^2.
\tag{5}
$$

For every $\epsilon>0$, the elementary Euler product gives the explicit bound

$$
\sqrt{K_n}\le e^{\epsilon n}\mathsf P_\epsilon,
\qquad
\mathsf P_\epsilon=\sum_{j\ge0}p(j)e^{-\epsilon j}
=\prod_{j\ge1}(1-e^{-\epsilon j})^{-1}<\infty.
\tag{6}
$$

Indeed $\sum_{j\le n}p(j)^2\le e^{2\epsilon n}\sum_{j\ge0}p(j)^2e^{-2\epsilon j}\le e^{2\epsilon n}\mathsf P_\epsilon^2$. This avoids any asymptotic partition estimate. Since $H\le1$, (5)--(6) also bound the $H$-weighted Gram norm.

## Positive activity envelope

Assume $0\le H,Q,U<1$ and $HZ<1-H$. Coefficientwise absolute values in (3) give

$$
\|S_m\|_{H,Q,U,Z}\le B_m,
\tag{7}
$$
$$
B_m=
\frac{Q^m+U^m+(QU)^m}{1-H^m}
+\frac{(1+Q^m)(1+U^m)(HZ)^m}
{(1-H^m)(1-H^m-(HZ)^m)}.
\tag{8}
$$

The scalar factor costs at most

$$
\mathsf A(H,Z)
=\prod_{m\ge1}
\left(1-\frac{(HZ)^m}{1-H^m}\right)^{-1}<\infty.
\tag{9}
$$

The underlying geometric series in (8) has nonnegative integer coefficients in $H,Q,U,Z$. It follows that

$$
B_m\le B_1^m.
\tag{10}
$$

For completeness, write the convergent series for $B_1$ as a sum of nonnegative monomial values, repeating a monomial according to its integer coefficient. Then $B_m$ is the sum of the $m$th powers of those values; this is bounded by the $m$th power of their sum. The argument also covers the factors $1+Q$, $1+U$ and every power of $(1-H)^{-1}$. Similarly $(HZ)^m/(1-H^m)\le[HZ/(1-H)]^m$, which proves convergence in (9).

## Uniform all-charge bound

Suppose $2B_1<1$ and choose any $\epsilon>0$ with $2e^\epsilon B_1<1$. Taking coefficient norms in (2), using (5)--(8), and summing over every partition gives

$$
\begin{aligned}
\|\mathcal W_N\|_{H,Q,U,Z}
&\le \mathsf A(H,Z)\mathsf P_\epsilon
\sum_\nu\prod_i\left(2e^{\epsilon\nu_i}B_{\nu_i}\right)\\
&=\mathsf A(H,Z)\mathsf P_\epsilon
\prod_{m\ge1}\left(1-2e^{\epsilon m}B_m\right)^{-1}\\
&\le\mathsf A(H,Z)\mathsf P_\epsilon
\prod_{m\ge1}\left(1-2(e^\epsilon B_1)^m\right)^{-1}<\infty.
\end{aligned}
\tag{11}
$$

Every constant is independent of $N\ge1$. The cancellation of $z_\nu$ against the source's $1/z_\nu$ is the decisive step. There is no remaining factorial in the insertion degree or the tangential charge. Positivity of the summation majorant permits Tonelli, so the formal identity (2) defines an actually convergent coefficient series throughout this domain.

The condition can be written without an infinite family of inequalities. Put

$$
D=1-H,\qquad T=Q+U+QU,\qquad x=HZ.
$$

Then

$$
B_1=\frac{TD+x}{D(D-x)},
$$

and the explicit sufficient domain is

$$
\boxed{
T<\frac{1-H}{2},\qquad
HZ<\frac{(1-H)(1-H-2T)}{3-H}.}
\tag{12}
$$

The second bound implies $HZ<1-H$. For example $H=1/4$, $Q=U=1/20$, $Z=1/4$ obeys (12), with $B_1=223/825$ and $2B_1=446/825<1$. The theorem controls the complete complex four-variable polydisk through its Wiener norm, rather than only its positive-real radial line.

Rank zero is separate but harmless: $\mathcal W_0=Z_A$, whose coefficient norm is bounded by

$$
\prod_{m\ge1}(1-H^m-(HZ)^m)^{-1}<\infty
\tag{13}
$$

under (12). Adding this fixed constant extends a uniform bound to all $N\ge0$.

## Consequence and remaining scale

For any strictly positive radii satisfying (12), (11) gives the rank-uniform coefficient estimate

$$
\left|[h^dq^au^cz^b]\mathcal W_N\right|
\le C(H,Q,U,Z)H^{-d}Q^{-a}U^{-c}Z^{-b}.
\tag{14}
$$

It also sums all four tails at once. If smaller radii are obtained by multiplying each radius by at most $\rho<1$, the coefficient mass with $d+a+c+b\ge L$ is at most $C\rho^L$. This supplies an exponential truncation estimate with no rank-dependent constant.

The domain contracts as $H\uparrow1$: its tangential budget is $Q+U+QU<(1-H)/2$, and its hook budget is also small. Consequently this result does not yield the all-tail dimension-normalized character bound at arbitrary fixed strict tangential radii, or the physical zero-pressure domain needed for a counterexample. It is a uniform summation theorem for the complete normalized hook source on the domain (12), not an assertion about the target coefficient entropy.
