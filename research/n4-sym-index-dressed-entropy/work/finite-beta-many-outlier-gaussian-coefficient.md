# The many-outlier Gaussian coefficient

Date: 2026-10-20. The even-outlier lift cancellation leads to a squared characteristic polynomial of a traceless Gaussian Hermitian matrix. Its coefficient has an exact finite sum, a positive integral, and an explicit large-dimension asymptotic. These formulas evaluate the nonzero local coefficient in [the fixed-outlier theorem](finite-beta-many-outlier-local-insertion.md); they do not make that theorem uniform when the number of outliers grows with the core size.

## Gaussian normalization

Put

$$
\Delta(x)=\prod_{i<j}(x_i-x_j),\qquad
\bar x=\frac1m\sum_{i=1}^m x_i,\qquad
Z_m=\int_{\mathbb R^m}e^{-\pi\sum_i x_i^2}\Delta(x)^2\,dx.
\tag{1}
$$

The monic Hermite norm for the weight \(e^{-\pi x^2}\) is \(j!/(2\pi)^j\). Integrating the two Vandermonde determinants therefore gives

$$
Z_m=(2\pi)^{-m(m-1)/2}\prod_{j=1}^m j!.
\tag{2}
$$

Let \(X\) be the Gaussian Hermitian ensemble whose eigenvalue density is proportional to

$$
e^{-\frac12\sum_i\lambda_i^2}\Delta(\lambda)^2.
$$

Define the dimensionless traceless moment

$$
Q_m=
\mathbb E\det\!\left(X-\frac{\operatorname{Tr}X}{m}I\right)^2
=\mathbb E\prod_i(\lambda_i-\bar\lambda)^2.
\tag{3}
$$

For every \(m\ge2\), this is strictly positive: the integrand is nonnegative, and is positive on an open subset of the trace-zero eigenvalue hyperplane. Rescaling \(\lambda_i=\sqrt{2\pi}\,x_i\) gives the exact real Gaussian integral

$$
\boxed{
\int_{\mathbb R^m}
e^{-\pi\sum_i x_i^2}\Delta(x)^2
\prod_i\left(mx_i-\sum_jx_j\right)^2\,dx
=
Z_m(2\pi)^{-m}m^{2m}Q_m.}
\tag{4}
$$

In particular the polynomial produced by the even lift sum has a nonzero Gaussian integral. Positivity in (3) concerns this real coefficient after contour rotation, rather than positivity of the original physical source.

## Exact coefficient

Write \(\operatorname{He}_j\) for the monic probabilists' Hermite polynomial, normalized by

$$
\int_{\mathbb R}\operatorname{He}_j(x)\operatorname{He}_k(x)
\frac{e^{-x^2/2}}{\sqrt{2\pi}}\,dx
=j!\,\delta_{jk}.
$$

The averaged characteristic-polynomial square is

$$
P_m(z)=\mathbb E\det(zI-X)^2
=\operatorname{He}_m(z)\operatorname{He}_{m+1}'(z)
-\operatorname{He}_{m+1}(z)\operatorname{He}_m'(z).
\tag{5}
$$

One can obtain (5) directly by adjoining the two factors \(z-\lambda_i\) to the two Vandermonde determinants, integrating with the Hermite orthogonality, and taking their two added arguments to coincide. Equivalently,

$$
P_m(z)=m!\sum_{j=0}^m\frac{\operatorname{He}_j(z)^2}{j!}.
\tag{6}
$$

This is the monic Hermite specialization of the [Christoffel--Darboux identity](https://dlmf.nist.gov/18.2.E12).

The scalar \(\bar\lambda\) is independent of the traceless eigenvalues and has variance \(1/m\). Indeed,

$$
\sum_i\lambda_i^2=\sum_i(\lambda_i-\bar\lambda)^2+m\bar\lambda^2,
$$

while the Vandermonde is translation invariant. If
\(Q_m(z)=\mathbb E\prod_i[z-(\lambda_i-\bar\lambda)]^2\), Gaussian averaging therefore gives the polynomial identity

$$
P_m(z)=e^{\partial_z^2/(2m)}Q_m(z),
\qquad
Q_m=\left[e^{-\partial_z^2/(2m)}P_m(z)\right]_{z=0}.
\tag{7}
$$

The exponential differential operator terminates on these polynomials; no backward heat equation is being posed on a function space.

The equal-argument [Mehler identity](https://dlmf.nist.gov/18.18.E28), after changing to the probabilists' normalization, reads

$$
\sum_{j=0}^{\infty}\frac{\operatorname{He}_j(z)^2}{j!}u^j
=(1-u^2)^{-1/2}
\exp\!\left(\frac{u z^2}{1+u}\right).
\tag{8}
$$

Combining (6)--(8), and using
\([e^{-\partial_z^2/(2m)}e^{a z^2}]_{z=0}=(1+2a/m)^{-1/2}\)
as a formal power-series identity, yields

$$
\boxed{
Q_m=m!\,[u^m]\,
(1-u)^{-3/2}
\left(1+\left(1+\frac2m\right)u\right)^{-1/2}.}
\tag{9}
$$

Here \(m\) is fixed while the coefficient is extracted. The coefficient function in (9) is consequently different for each \(m\).

Reexpanding the last expression around \(u/(1-u)\) gives the finite sum

$$
\boxed{
Q_m=m!\sum_{j=0}^m
\binom{m+1}{j+1}\binom{2j}{j}
\left(-\frac{m+1}{2m}\right)^j.}
\tag{10}
$$

Equivalently,

$$
Q_m=(m+1)!\,
{}_2F_1\!\left(-m,\frac12;2;2+\frac2m\right).
\tag{11}
$$

Expanding the polynomial in the following integral and evaluating its beta moments proves another exact expression:

$$
\boxed{
\frac{Q_m}{(m+1)!}
=\frac2\pi\int_0^1
t^{-1/2}(1-t)^{1/2}
\left[1-\frac{2(m+1)}m\,t\right]^m\,dt.}
\tag{12}
$$

For even \(m\), (12) is itself a positive representation. A few exact values are

$$
Q_2=\frac{15}{4},\qquad
Q_4=\frac{13545}{256},\qquad
Q_6=\frac{3086125}{1728}.
\tag{13}
$$

These values follow from rational arithmetic in (10).

## Oscillatory coefficient and physical factor

For \(K>0\), define the oscillatory integrals by rotating every coordinate onto \(e^{i\pi/4}\mathbb R\), as in the local outlier calculation. Homogeneity then gives

$$
\int e^{\pi iK\sum_i x_i^2}\Delta(x)^2\,dx
=e^{i\pi m^2/4}Z_m K^{-m^2/2},
\tag{14}
$$
$$
\boxed{
\int e^{\pi iK\sum_i x_i^2}\Delta(x)^2
\prod_i\left(mx_i-\sum_jx_j\right)^2\,dx
=
e^{i\pi m(m+2)/4}
Z_m(2\pi)^{-m}m^{2m}Q_m
K^{-m(m+2)/2}.}
\tag{15}
$$

The phases retain the measures as well as the homogeneous polynomial degrees.

In the physical local lift sum, let

$$
W_N(p^x)=w_{2,N}x^2+O(x^4),\qquad
R_N(p^x)=-\exp\!\left(\kappa_Nx+O(x^3)\right),
\qquad
a=\frac{m(m-1)}2.
\tag{16}
$$

The exact lift multiplier is

$$
\prod_{i=1}^m M(S_i),\qquad
S_i=\prod_{j\ne i}R_N(p^{x_i-x_j}),\qquad
M(z)=\frac{(1+z)^2}{4z}.
\tag{17}
$$

For odd \(m\), \(S_i(0)=1\), so this multiplier has constant term one. For even \(m\),

$$
\prod_iM(S_i)
=
\left(-\frac{\kappa_N^2}{4}\right)^m
\prod_i\left(mx_i-\sum_jx_j\right)^2
+\text{terms of higher total degree}.
\tag{18}
$$

Consequently the fixed-\(m\) local coefficient, before multiplying the common one-body source \(F_{K,N}(1)^m\), is

$$
C_{m,N}^{\mathrm{odd}}
=
\left(-\frac{L}{2\pi i}\right)^m
w_{2,N}^{\,a}
e^{i\pi m^2/4}Z_m,
\qquad m\ \text{odd},
\tag{19}
$$
$$
\boxed{
C_{m,N}^{\mathrm{even}}
=
\left(-\frac{L}{2\pi i}\right)^m
w_{2,N}^{\,a}
\left(-\frac{\kappa_N^2}{4}\right)^m
e^{i\pi m(m+2)/4}
Z_m(2\pi)^{-m}m^{2m}Q_m,
\qquad m\ \text{even}.}
\tag{20}
$$

The respective powers are \(K^{-m^2/2}\) and \(K^{-m(m+2)/2}\). These formulas are nonzero for sufficiently large physical \(N\), because \(w_{2,N}\ne0\), \(\kappa_N\ne0\), and \(Q_m>0\). The actual coefficient nonvanishing is supplied by [the two-outlier certificate](finite-beta-two-outlier-signed-insertion.md).

At \(m=2\), \(Z_2=1/\pi\), and the factor in (15) is \(15/(\pi^3K^4)\). Formula (20) therefore gives exactly

$$
C_{2,N}=-\frac{15L^2w_{2,N}\kappa_N^4}{64\pi^5},
\tag{21}
$$

including its complex orientation.

## Growth in the number of outliers

The positive representation (12) also determines the dimension dependence. Along even \(m\to\infty\),

$$
\boxed{
Q_m=(m+1)!\sqrt{\frac{2}{\pi m}}
\left[
1+\frac{e^2/4-1}{m}+O(m^{-2})
\right].}
\tag{22}
$$

Both endpoints of (12) contribute. To see their relative sizes, put \(a_m=2+2/m\), and split the integral into fixed small neighborhoods of zero and one and their complement. On the complement, \(|1-a_mt|\le1-c\) for a fixed \(c>0\) and all sufficiently large \(m\), so its contribution is exponentially small.

Near zero, use \(u=ma_mt\). Expanding

$$
(1-u/m)^m
=e^{-u}\left[1-\frac{u^2}{2m}+O(m^{-2}(u^3+u^4))\right],
$$

together with \((1-u/(ma_m))^{1/2}\), gives the endpoint contribution

$$
\sqrt{\frac{2}{\pi m}}
\left[1-\frac1m+O(m^{-2})\right].
\tag{23}
$$

The coefficient \(-1/m\) includes the expansion of \(a_m^{-1/2}\). The remainders can be integrated by first restricting \(u\) to a small power of \(m\); the omitted tail is exponentially small.

Near one, put \(s=1-t\). For even \(m\),

$$
(1-a_mt)^m
=(a_m-1)^m
\left(1-\frac{a_m}{a_m-1}s\right)^m.
$$

Here \((a_m-1)^m=e^2[1+O(m^{-1})]\), and the weight is \(s^{1/2}[1+O(s)]\). Its contribution to (12) is

$$
\sqrt{\frac{2}{\pi m}}
\left[\frac{e^2}{4m}+O(m^{-2})\right].
\tag{24}
$$

Equations (23) and (24) prove (22). The endpoint at one is essential for the first correction even though it is smaller than the endpoint at zero.

In particular,

$$
\log\!\left((2\pi)^{-m}m^{2m}Q_m\right)
=3m\log m-m[1+\log(2\pi)]+O(\log m).
\tag{25}
$$

Thus the additional even-parity coefficient has logarithmic size \(O(m\log m)\), rather than \(O(m^2\log m)\). The latter scale already appears in the ordinary Vandermonde Gaussian:

$$
\log Z_m
=\frac12m^2\log m
-\left(\frac34+\frac12\log(2\pi)\right)m^2
+O(m\log m).
\tag{26}
$$

Equations (22)--(26) are exact coefficient asymptotics as \(m\) changes. They do not control the remainder of the physical stationary-phase expansion uniformly in \(m\). In particular, the lift variable \(S_i\) involves \(m-1\) pair multipliers, so its Taylor neighborhood shrinks relative to the ordinary eigenvalue scale when \(m\) grows. Nor do these coefficient estimates control the physical contact complement or the signed integral over the full core. Those require separate estimates; no exchange of the fixed-\(m\), large-\(K\) limit with \(m\to\infty\) is made.

There is nevertheless a precise statement for the Gaussian polynomial model itself. If \(m/K\to r\in(0,\infty)\), the absolute values of both exact Gaussian integrals (14) and (15), denoted respectively by \(\mathcal G_{m,K}^{\rm odd}\) and \(\mathcal G_{m,K}^{\rm even}\), obey

$$
\frac1{m^2}\log|\mathcal G_{m,K}^{\rm odd}|
\longrightarrow \frac12\log\frac r{2\pi}-\frac34,
\qquad
\frac1{m^2}\log|\mathcal G_{m,K}^{\rm even}|
\longrightarrow \frac12\log\frac r{2\pi}-\frac34.
\tag{27}
$$

Indeed, the ratio of the two absolute values is
\(K^{-m}(2\pi)^{-m}m^{2m}Q_m\), whose logarithm is \(O(m\log m)\). The parity cancellation therefore changes the quadratic scale neither of these two polynomial Gaussian models. Extending this observation to the full physical integrand would require precisely the uniform approximation and global signed controls excluded above.
