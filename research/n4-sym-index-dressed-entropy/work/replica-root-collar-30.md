# Root collar and fixed Fermi fugacity

This note concerns the exact scalar thermal factor and the thermal operator from [the thermal source gauge](finite-beta-thermal-source-gauge-30.md). The scalar factor evaluated at a fifth root phase is complex. Its logarithmic derivative is a complex canonical response, not the mean of a positive probability measure. No conclusion about the signed index coefficient asymptotic follows from the scalar calculation alone.

## Scalar response

Let \(\zeta=e^{2\pi i/5}\), \(c>0\) fixed, and
\[
q_N=\zeta e^{-c/N},\qquad
D_N(q)=\prod_{k=2}^N(1-q^k)^{-1}.
\]
Set
\[
P(t)=-\int_0^1\log(1-e^{-tu})\,du,
\qquad
r(t)=\int_0^1\frac{u}{e^{tu}-1}\,du=-P'(t).
\]
The logarithms below use the analytic determination
\(\log(1-z)=-\sum_{\ell\geq1}z^\ell/\ell\) for \(|z|<1\). Then
\[
\boxed{
\frac1N\log D_N(q_N)\longrightarrow\frac15P(5c),
\qquad
\frac1{N^2}q\partial_q\log D_N(q_N)\longrightarrow r(5c).
}
\tag{1}
\]
In particular \(N^{-1}\log|D_N(q_N)|\to P(5c)/5\).

To prove this, separate the five residue classes of \(k\). Their Riemann sums give
\[
-\frac15\int_0^1\sum_{j=0}^4
 \log(1-\zeta^j e^{-cu})\,du
=-\frac15\int_0^1\log(1-e^{-5cu})\,du.
\]
The root identity is exact for the stated branches: both sides vanish as the radial argument goes to zero, and the product of the five factors is \(1-e^{-5cu}\). The \(j=0\) endpoint has an integrable logarithmic singularity, giving at most \(O(\log N)\) error in the unnormalized logarithm; the other residue functions are smooth. Removing the \(k=1\) factor changes the logarithm by \(O(1)\).

For the derivative, the integrand at the root-zero endpoint has a removable singularity after multiplying by \(u\). The identity
\[
\sum_{j=0}^4\frac{\zeta^j w}{1-\zeta^j w}
=\frac{5w^5}{1-w^5}
\]
therefore proves the second limit by ordinary Riemann sums. The errors are \(O(N)\) in the unnormalized derivative. The imaginary part of \(\log D_N\) is \(O(1)\), and that of its logarithmic derivative is \(O(N)\), so both disappear in (1). These statements hold uniformly when \(c\) stays in a compact subset of \((0,\infty)\).

The scalar response \(r(5c)=1\) selects
\[
c=\frac{t(1)}5=0.1629302273495222\ldots,
\qquad t(1)=0.814651136747611\ldots.
\tag{2}
\]
This is the root-phased canonical response equation. It should not be identified with a positive scalar microcanonical saddle: root phases can cancel between charge sectors.

## Grand vacuum

For the scalar thermal operator \(D_qe_n=q^ne_n\), define
\[
V_N(s)=\det(I+sD_{q_N})=(-s;q_N)_\infty.
\]
For real \(s>0\), use the continuous logarithm obtained from \(V_N(0)=1\). Then
\[
\boxed{
\frac1N\log V_N(s)
\longrightarrow\Phi_c(s)
=-\frac{\operatorname{Li}_2(-s^5)}{25c},
\qquad
\frac1N s\partial_s\log V_N(s)
\longrightarrow\frac{\log(1+s^5)}{5c}.
}
\tag{3}
\]
Both limits are uniform on compact positive \(s\) intervals, and on compact subsets of the open wedge \(|\arg s|<\pi/5\).

One proof groups the product over \(n=5j+r\). The identity
\(\prod_{r=0}^4(1+s\zeta^r w)=1+s^5w^5\), valid with the continuous sum of logarithms, yields
\[
\Phi_c(s)=\frac15\int_0^\infty
 \log(1+s^5e^{-5cu})\,du.
\]
The residue functions and their derivatives are smooth and decay exponentially at infinity in the indicated wedge. The errors in the unnormalized logarithm and its first derivative are \(O(1)\). For \(|s|<1\), the same result follows directly from the logarithmic series: only terms whose degree is divisible by five survive after division by \(N\).

Extracting the coefficient of degree \(N\) leads to the finite positive saddle
\[
\boxed{s_*^5=e^{5c}-1.}
\tag{4}
\]
Indeed \(s_*\Phi_c'(s_*)=1\). Its logarithmic Hessian is
\[
(s\partial_s)^2\Phi_c(s_*)
=\frac{1-e^{-5c}}c>0.
\]
At (2), \(s_*=1.047039077341704\ldots\); the [scalar computation](replica_scalar_wall_30.py) reproduces these constants. On the coefficient circle the leading vacuum modulus has five maxima, at the five rotations of \(s_*\), because
\(|1+s_*^5 e^{5i\theta}e^{-5cu}|\leq1+s_*^5e^{-5cu}\), with equality precisely when \(5\theta\in2\pi\mathbb Z\).

The exact coefficient formula independently checks the action:
\[
e_N(D_{q_N})=\frac{q_N^{N(N-1)/2}}{(q_N;q_N)_N},
\qquad
\lim\frac1N\log|e_N(D_{q_N})|
=\frac15P(5c)-\frac c2
=\Phi_c(s_*)-\log s_*.
\tag{5}
\]
When \(5\mid N\), the explicit phase of \(q_N^{N(N-1)/2}\) is one; the five saddle rotations also have the same degree-\(N\) extraction phase. Formula (5) remains the reliable coefficient identity and does not require a saddle dominance assumption. At (2), its limiting rate is \(0.1984290866788851\ldots\). This is an \(O(N)\) vacuum rate, not an \(O(N^2)\) entropy.

## Resolvent advantage

The fixed saddle gives direct access to the thermal gauge beyond its earlier \(|s|<1\) estimates. Since every \(q_N^n\) lies on one of five root rays,
\[
\boxed{
\|(I+sD_{q_N})^{-1}\|\leq\csc(\pi/5),\qquad s>0,
}
\tag{6}
\]
uniformly in \(s,N,c\). The closest root ray to the negative real axis is separated by \(\pi/5\), and minimizing \(|1+t e^{i\theta}|\) over \(t\geq0\) proves the bound. On a closed wedge
\(|\arg s|\leq\pi/5-\eta\), the corresponding bound is \(\csc\eta\).

Thus, if \(R-I\) is the trace-class correction in the thermal gauge,
\[
C_N(s)=\det[I+s(I+sD_q)^{-1}D_q(R-I)]
\]
satisfies throughout that wedge
\[
|C_N(s)|\leq
\exp[(1+\csc\eta)\|R-I\|_1].
\tag{7}
\]
For every fixed Gaussian source, the thermal note bounds the right side uniformly as the regulator tends to zero. The same construction applies to the five rotated good wedges. It provides a fixed Fermi fugacity and a uniformly bounded complementary resolvent for the rare-source analysis. It does not control the signed boundary amplitude at rare sources, nor its behavior on all intervening coefficient-contour arcs.

## Local regulator freedom

The replacement of \(\delta_N=\beta/N^2\) by \(\delta'_N=c/N\) is harmless for the specified local absolute-coefficient entropy, provided it is used as a change of coefficient-extraction radius inside the convergence chamber. It is not an equality of unprojected grand-canonical free energies.

For general radii \(\rho_N,\rho'_N\) satisfying
\(\|\log\rho'_N-\log\rho_N\|_\infty=O(N^{-1})\), and any fixed window \(W_{N,\varepsilon}(\alpha)\),
\[
\sup_{a\in W_{N,\varepsilon}(\alpha)}
|a\cdot(\log\rho'_N-\log\rho_N)|=O(N).
\]
Consequently the two weighted local \(\ell^1\) sums, and the square roots of the two weighted local \(\ell^2\) sums, differ by factors between \(e^{-CN}\) and \(e^{CN}\). Their \(N^{-2}\) logarithms have the same limit or upper/lower limits. Adding 1 to the sums preserves these inequalities at this scale. Exact Cauchy coefficient extraction is radius-independent before weights are introduced.

In the physical specialization \(x_1=q\), \(x_2=x_3=v\), \(y=p\), with \(qv^2=p^2\), changing \(\delta\) by \(\Delta\delta\) changes a monomial's radial weight by
\[
\exp\!\left[\Delta\delta\left(-a_1+\frac{a_2+a_3}{2}\right)\right].
\tag{8}
\]
At \(a/N^2=(5,3,3,0)\), the new-to-old factor is
\(\exp[-2cN+2\beta]\). Throughout a fixed window it remains \(e^{O(N)}\). Both radius families lie in the chamber for sufficiently large \(N\).

Therefore the root collar \(\delta=c/N\) is available for the actual localized coefficient problem and furnishes the fixed saddle (4). A useful next step is to combine (6)--(7) with [finite rare-mode localization](replica-rare-mode-localization-30.md) while preserving the signed conditional amplitude. The scalar thermodynamics alone neither proves that amplitude is nonzero nor identifies its \(N^2\) rate.
