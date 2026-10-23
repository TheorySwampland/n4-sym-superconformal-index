# Signed boundary condition at source infinity

Date: 2026-10-23. Batch 30. The complete thermal canonical coefficient has a rigorous relative strong-source asymptotic in a joint limit where the source grows much faster than the physical rare-field scale. The scalar root regulator is retained, the complement is controlled before taking a modulus of the final value, and a complete bounded analytic source tail is included.

This is a boundary condition at source infinity. It does not establish the limit with a fixed rare-field parameter followed by \(N\to\infty\), and it cannot evaluate the physical Gaussian saddle. The result awaits independent review.

## Statement and exact normalization

Let

\[
q_N=\zeta e^{-\beta/N^2},\qquad
\zeta=e^{2\pi i/5},\qquad \beta=\pi/\sqrt{15}.
\]

Let \(h_N(e^{i\theta})\) be analytic and uniformly bounded in one fixed strip \(|\operatorname{Im}\theta|<a\), \(a>0\). This allows every higher Fourier mode; no finite cutoff is imposed. Put

\[
X_N(z)=Ng_N(z+z^{-1})+h_N(z),\qquad
F_N=\frac{[s^N]\det[I+sD_{q_N}T(e^{X_N})]}
{q_N^{N(N-1)/2}/(q_N;q_N)_N}.
\tag{1}
\]

Fix \(0<\eta<\pi/2\). Suppose

\[
|\arg g_N|\le\frac{\pi}{2}-\eta,\qquad
G_N:=|g_N|\longrightarrow\infty,\qquad
\frac{G_N}{N^3\log G_N}\longrightarrow\infty.
\tag{2}
\]

Then

\[
\boxed{
F_N=
\frac{(q_N;q_N)_N}{(1-q_N)^{N^2}}\,
e^{2g_NN^2+Nh_N(1)}
\frac{\displaystyle\prod_{j=1}^{N-1}j!}
{(2\pi)^{N/2}(2Ng_N)^{N^2/2}}
[1+o(1)].}
\tag{3}
\]

The power of \(g_N\) uses its principal logarithm in the stated sector. All other factors retain their exact finite-rank values. In particular (3) is a signed relative asymptotic and proves nonvanishing for sufficiently large \(N\) along this regime.

Taking the continuous logarithm fixed by the prefactor in (3), Stirling summation gives

\[
\frac{\log F_N}{N^2}
=2g_N-\frac12\log(2g_N)-\frac34
-\log(1-\zeta)+o(1).
\tag{4}
\]

For the logarithmic modulus, take the real part of (4). The complete bounded analytic tail contributes the exact factor \(e^{Nh_N(1)}\) in (3), hence no quadratic pressure in this joint limit.

## Scalar integral and complement

Write

\[
S_q(e^{i\Delta})=
\frac{(1-e^{i\Delta})(1-e^{-i\Delta})}
{(1-qe^{i\Delta})(1-qe^{-i\Delta})}.
\]

The exact scalar Cauchy identity gives

\[
F_N=
\frac{(q_N;q_N)_N}{(1-q_N)^N}
\frac1{N!}\int_{[-\pi,\pi]^N}
\prod_{i<j}S_{q_N}(e^{i(\theta_i-\theta_j)})
\prod_i e^{2Ng_N\cos\theta_i+h_N(e^{i\theta_i})}
\frac{d^N\theta}{(2\pi)^N}.
\tag{5}
\]

The normalized scalar measure has total variation at most

\[
B_N=\prod_{j=1}^N\frac{|1-q_N^j|}{1-|q_N|^j},
\qquad \log B_N=O_\beta(N\log N),
\tag{6}
\]

as proved in [the first-mode Gaussian analysis](finite-beta-first-mode-average.md). The resonant factors cancel in this bound. In particular no quadratic multiple of \(\log(\beta/N^2)\) is paid for the full complement.

Set \(\varepsilon_N^2=\sqrt{\log G_N/(NG_N)}\). Condition (2) implies

\[
N^2\varepsilon_N^2\to0,\qquad N\varepsilon_N\to0,
\qquad
\frac{NG_N\varepsilon_N^2}{N^2\log G_N}\to\infty.
\tag{7}
\]

Outside the cube \(|\theta_i|\le\varepsilon_N\), at least one source loses at least \(c_\eta NG_N\varepsilon_N^2\) in real exponent. Equation (6) therefore bounds that entire signed complement in absolute value by

\[
\exp\!\left[
2N^2\operatorname{Re}g_N
-c_\eta NG_N\varepsilon_N^2+O(N\log N)
\right].
\tag{8}
\]

The bounded tail changes the \(O(N\log N)\) term only by \(O(N)\). The logarithmic modulus of the candidate main term in (3) is

\[
2N^2\operatorname{Re}g_N
-\frac12N^2\log G_N+O(N^2+N\log N).
\tag{9}
\]

The last condition in (7) makes (8) negligible relative to (9). Thus the complement cannot cancel the local main term.

## Local signed Gaussian integral

Uniformly for \(q=q_N\) and small complex \(\Delta\),

\[
S_q(e^{i\Delta})
=\frac{\Delta^2}{(1-q)^2}[1+O(\Delta^2)].
\tag{10}
\]

The constants are uniform because \(q_N\) stays away from \(1\), and the other scalar divisors stay a fixed distance from \(\Delta=0\). On the local cube the complete pair-factor relative error is \(1+O(N^2\varepsilon_N^2)\). Uniform analyticity of the tail gives

\[
\prod_i e^{h_N(e^{i\theta_i})}
=e^{Nh_N(1)}[1+O(N\varepsilon_N)].
\tag{11}
\]

For complex \(g_N=G_Ne^{i\phi_N}\), rotate each local interval to
\(\theta=e^{-i\phi_N/2}x\), \(-\varepsilon_N\le x\le\varepsilon_N\).
The integrand is analytic throughout this small product domain. The connecting arcs have at least one coordinate of modulus \(\varepsilon_N\); along them
\(\operatorname{Re}(g_N\theta^2)\ge c_\eta G_N|\theta|^2\).
Taylor's bound for the cosine preserves half this decay for large \(N\). The resulting boundary integrals are negligible relative to (9), by the same last condition in (7); their finite products and the number of faces contribute at most \(O(N^2+N\log N)\) to the exponent.

On the rotated cube write the source as

\[
\prod_i e^{2Ng_N\cos\theta_i}
=e^{2g_NN^2}e^{-NG_N\sum_i x_i^2}e^{E_N(\boldsymbol x)},
\qquad
|E_N(\boldsymbol x)|
\le CNG_N\varepsilon_N^2\sum_i x_i^2.
\tag{12}
\]

The source error is controlled after integration. If \(Z_G\) denotes the full positive Gaussian Vandermonde integral, then the relative absolute error from replacing \(e^{E_N}\) by \(1\) on the cube is bounded by

\[
\frac1{Z_G}\int_{\mathbb R^N}
\Delta(\boldsymbol x)^2e^{-NG_N\sum_i x_i^2}
\left(e^{CNG_N\varepsilon_N^2\sum_i x_i^2}-1\right)d^Nx
=(1-C\varepsilon_N^2)^{-N^2/2}-1=o(1).
\tag{13}
\]

Thus a pointwise quartic error estimate is unnecessary. The pair and tail errors in (10)--(11) are uniformly \(o(1)\) by (7), and the same Gaussian comparison controls their multiplication by \(e^{E_N}\). The common rotation phase from the measure and the squared Vandermonde is \(e^{-i\phi_NN^2/2}\), fixing the power of \(g_N\) in (3).

Replacing the truncated Gaussian integral by the full one costs \(o(1)\) relatively. For example its positive Gaussian complement is bounded by
\(\exp[-NG_N\varepsilon_N^2/2]\,2^{N^2/2}\) times the full integral. The elementary Hermite orthogonality evaluation is

\[
\int_{\mathbb R^N}e^{-NG_N\sum_i x_i^2}
\prod_{i<j}(x_i-x_j)^2\,d^Nx
=(2\pi)^{N/2}(2NG_N)^{-N^2/2}
\prod_{j=1}^{N}j!.
\tag{14}
\]

Insert (10)--(14) into (5). The factor \(1/N!\) removes the last factorial in (14), while the scalar denominator powers combine as
\((1-q_N)^{-N}(1-q_N)^{-N(N-1)}=(1-q_N)^{-N^2}\).
This proves (3).

## Scope of the boundary condition

The factorial product satisfies
\(\log\prod_{j=1}^{N-1}j!=\frac12N^2\log N-\frac34N^2+O(N\log N)\).
Also \(\log(q_N;q_N)_N=O(N\log N)\) on its radial product branch. These identities give (4), including its sign and constant.

In the physical Gaussian parametrization, a fixed rare-field parameter has \(u_1,w_1=O(N)\), hence \(g=O(1)\). Condition (2) requires a much larger source. The theorem supplies an exact connection condition at infinity and verifies the formal strong-source expression there. It does not justify substituting a finite complex saddle into (4), interchanging the source and rank limits, or claiming the corresponding approximate physical pressure.
