# Gram quotient on the cyclic punctured sphere

The all-NS Gram quotient from [the normalization comparison](string-critical-normalization.md) has a two-sided exponential bound on an explicit family with arbitrarily large valence. Take

\[
X_n=\mathbb P^1\setminus\{z:z^n=1\},\qquad n\geq4.
\tag{1}
\]

For fixed boundary length \(L\) in the usual elementary-vertex range, let \(f_i\) be the local-coordinate maps obtained by inverse grafting at length \(L\), and put \(a_i=f_i'(0)\). Then there is a constant \(C_L\), independent of \(n\), such that

\[
\boxed{
e^{-C_Ln}\leq
\mathfrak G_n(X_n,f)
:=\frac{\det G_b}{\det G_\beta}\prod_i|a_i|^{-1}
\leq e^{C_Ln}.}
\tag{2}
\]

Both Gram matrices are those in the explicit polynomial bases of the preceding note. The result applies to an actual family in the elementary geometric region, rather than to arbitrary prescribed coordinate disks. It does not bound the quotient throughout that region or address Ramond sectors, supercurrent insertions, or nonzero ghost determinants.

The mechanism is explicit. The unequal Gram dimensions produce a factorial denominator. The puncture derivatives contribute \(n^n\), and their combination is exponential. Estimating either contribution separately would miss this cancellation.

## Elementary geometry

The surface \(X_n\) is the double of the regular ideal hyperbolic \(n\)-gon. One way to see the conformal identification is to use the order-\(n\) rotation of the double: it has two fixed points, which can be placed at \(0,\infty\), and its punctures form one orbit. A rescaling then places them at the roots in (1).

[Fanoni–Parlier, Proposition 5.3, pages 664–665](https://nyjm.albany.edu/j/2016/22-29v.pdf) identifies the systoles of this double as the doubles of the shortest orthogeodesics between nonconsecutive polygon sides. Their trigonometric formula gives

\[
\operatorname{sys}(X_n)
=4\operatorname{arccosh}\!\left(2\cos\frac\pi n\right)
\geq4\operatorname{arccosh}\sqrt2.
\tag{3}
\]

The fixed-length grafting map is a homeomorphism onto punctured moduli, so let \(Y_n(L)\) denote its inverse image. On the bordered core the complete punctured metric \(g_*\) and bordered metric \(g_B\) obey \(g_*\leq g_B\), as proved in [the grafted metric comparison](grafted-metric-comparison.md).

For any nonperipheral closed geodesic \(\eta\) of \(Y_n(L)\), its image in \(X_n\) represents a nonperipheral class. Its punctured geodesic representative minimizes length in that class. Consequently

\[
\ell_{g_B}(\eta)\geq\ell_{g_*}(\eta)
\geq\operatorname{sys}(X_n).
\tag{4}
\]

Thus \(Y_n(L)\) belongs to the elementary region whenever \(L\leq4\operatorname{arccosh}\sqrt2\). This includes the usual hyperbolic string-vertex range \(L\leq2\operatorname{arsinh}1\). The argument concerns the geodesic representative in the bordered core, so it does not identify the bordered and punctured systoles or their metrics.

## Orbifold metric

The map \(w=z^n\) is an orbifold covering from \(X_n\) to a sphere with cone angle \(2\pi/n\) at \(0,\infty\) and one cusp at \(1\). Write the complete curvature-minus-one orbifold metric as

\[
g_n=\rho_n(w)|dw|^2.
\]

Its pullback is the metric on \(X_n\):

\[
g_*=\widehat\rho_n(z)|dz|^2,
\qquad
\widehat\rho_n(z)=n^2|z|^{2n-2}\rho_n(z^n).
\tag{5}
\]

Let \(\rho_\infty\) be the complete three-cusp metric on \(\mathbb P^1\setminus\{0,1,\infty\}\). The maximum principle gives

\[
\rho_3\leq\rho_n\leq\rho_\infty\qquad(n\geq3).
\tag{6}
\]

For completeness, near a cone point \(\rho_n\) has order \(|w|^{-2+2/n}\). Hence \(\rho_3/\rho_n\to0\) for \(n>3\), while \(\rho_n/\rho_\infty\to0\). At the common cusp each ratio tends to one. If either logarithmic ratio had a positive maximum away from the singular point, the equation \(\Delta\log\rho=2\rho\) would contradict the maximum principle. This proves (6), including the end conditions.

Fix \(r_0\in(0,1/2)\) and \(u_0=-\log r_0\). The complete hyperbolic cone disk of radius \(e^A\), with angle \(2\pi/n\) at its center, has density

\[
\rho_{n,A}^{\mathrm{disk}}(r)
=\frac1{n^2r^2\sinh^2(({-\log r+A})/n)}.
\tag{7}
\]

Orbifold Schwarz comparison for the disk \(|w|<1\), which contains no singularity of the target other than its central cone point, gives

\[
\rho_n(w)\leq\rho_{n,0}^{\mathrm{disk}}(|w|).
\tag{8}
\]

A lower comparison uses a fixed \(A>0\). Put

\[
\mu_0=\min_{|w|=r_0}\rho_3(w)>0
\]

and choose \(A\) so that \([r_0^2(u_0+A)^2]^{-1}\leq\mu_0\). Since \(n\sinh(x/n)\geq x\), (7) then obeys

\[
\rho_{n,A}^{\mathrm{disk}}(r_0)\leq\mu_0
\leq\rho_n(w)\quad(|w|=r_0)
\]

for every \(n\). Both metrics have the same cone angle. After passing to the local chart \(w=\zeta^n\), their quotient is smooth at the center, so the ordinary maximum principle applies across that point as well as elsewhere in the disk. It follows that

\[
\boxed{
\frac1{n^2r^2\sinh^2(({-\log r+A})/n)}
\leq\rho_n(w)\leq
\frac1{n^2r^2\sinh^2(({-\log r})/n)}
\quad(0<r=|w|\leq r_0).}
\tag{9}
\]

The constant \(A\) is independent of \(n\). Inversion gives the same comparison at infinity. This controls the parts of the moment integrals where a compact-set estimate from (6) alone would be insufficient.

## Diagonal moment

Use the bases

\[
q_{b,k}=\frac{z^k(dz)^2}{z^n-1},\quad 0\leq k\leq n-4,
\qquad
q_{\beta,k}=\frac{z^k(dz)^{3/2}}{z^n-1},\quad0\leq k\leq n-3.
\tag{10}
\]

Rotation by \(2\pi/n\) preserves the metric. The distinct monomials in each displayed range have distinct characters under this rotation, so both Gram matrices are diagonal. Write their entries as \(A_{n,k}\) and \(B_{n,k}\), respectively. The norm conventions give

\[
A_{n,k}=\int_{\mathbb C}
\frac{|z|^{2k}}{|z^n-1|^2}\widehat\rho_n(z)^{-1}\,d^2z,
\qquad
B_{n,k}=\int_{\mathbb C}
\frac{|z|^{2k}}{|z^n-1|^2}\widehat\rho_n(z)^{-1/2}\,d^2z.
\tag{11}
\]

The change of variable \(w=z^n\), including its \(n\) sheets, yields the exact formulas

\[
A_{n,k}=n^{-3}\int_{\mathbb C}
\frac{|w|^{2(k+2)/n-4}}{|w-1|^2}\rho_n(w)^{-1}\,d^2w,
\tag{12}
\]

\[
B_{n,k}=n^{-2}\int_{\mathbb C}
\frac{|w|^{(2k+3)/n-3}}{|w-1|^2}\rho_n(w)^{-1/2}\,d^2w.
\tag{13}
\]

In particular, neither the powers of \(n\) nor the endpoint indices can be dropped before taking determinants.

Here and below \(F\asymp G\) means two positive quantities are bounded above and below by constant multiples independent of \(n,k\). The cone comparison proves

\[
\boxed{
A_{n,k}\asymp(k+1)^{-3}+(n-3-k)^{-3},
\quad0\leq k\leq n-4,}
\tag{14}
\]

\[
\boxed{
B_{n,k}\asymp(k+1)^{-2}+(n-2-k)^{-2},
\quad0\leq k\leq n-3.}
\tag{15}
\]

To prove the first endpoint estimate, restrict (12) to \(|w|<r_0\), where \(|w-1|\) is bounded above and below. Substitute \(u=-\log|w|\) and then \(t=u/n\). Equation (9) bounds that contribution between constant multiples of

\[
\int_{u_0/n}^{\infty}e^{-2(k+2)t}\sinh^2t\,dt
\quad\text{and}\quad
\int_{u_0/n}^{\infty}e^{-2(k+2)t}\sinh^2(t+A/n)\,dt.
\tag{16}
\]

Put \(p=k+2\), so \(2\leq p\leq n-2\). The lower integral is at least

\[
p^{-3}\int_{pu_0/n}^{\infty}e^{-2s}s^2\,ds
\geq p^{-3}\int_{u_0}^{\infty}e^{-2s}s^2\,ds.
\]

For the upper bound, use \(A/n\leq A/p\), expand \(\sinh(t+A/n)\), and use

\[
\int_0^\infty e^{-2pt}\sinh^2t\,dt
=\frac1{4p(p^2-1)},
\qquad
\int_0^\infty e^{-2pt}\cosh^2t\,dt\leq\frac{C}{p}.
\]

The result is \(O(p^{-3})\). This proves a contribution comparable to \((k+1)^{-3}\).

For (13), the same change of variable gives bounding integrals

\[
\int_{u_0/n}^{\infty}e^{-(2k+3)t}\sinh t\,dt,
\qquad
\int_{u_0/n}^{\infty}e^{-(2k+3)t}\sinh(t+A/n)\,dt.
\tag{17}
\]

Set \(p=2k+3\), so \(3\leq p\leq2n-3\). The lower bound follows from \(\sinh t\geq t\) and \(pu_0/n\leq2u_0\). The upper bound uses \(A/n\leq2A/p\), together with \(\int_0^\infty e^{-pt}\sinh t\,dt=(p^2-1)^{-1}\) and the analogous \(O(p^{-1})\) cosh integral. This gives \((k+1)^{-2}\).

Under inversion of the original \(z\) coordinate, the bases in (10) transform, up to phases, by

\[
q_{b,k}\longleftrightarrow q_{b,n-4-k},\qquad
q_{\beta,k}\longleftrightarrow q_{\beta,n-3-k}.
\tag{18}
\]

The endpoint at infinity therefore supplies exactly the second terms of (14)–(15).

Finally, on \(r_0\leq|w|\leq r_0^{-1}\), the powers of \(|w|\) in (12)–(13) remain bounded. By (6), the inverse metric is bounded above by that of \(\rho_3\). Its cusp at \(1\) makes both integrals finite: the local weights are at most constants times \(\log^2|w-1|\) and \(|w-1|^{-1}|\log|w-1||\), respectively. The middle contributions are consequently \(O(n^{-3})\) and \(O(n^{-2})\), which are absorbed by the right sides of (14)–(15). This completes the proof of those uniform comparisons.

## Determinant cancellation

Put \(m=n-3\). For \(0\leq k\leq m-1\), define

\[
d_k=\min(k+1,m-k),\qquad
e_k=\min(k+1,m+1-k).
\]

Then \(d_k\leq e_k\leq2d_k\), and (14)–(15) give

\[
\frac{A_{n,k}}{B_{n,k}}\asymp d_k^{-1}.
\tag{19}
\]

The extra beta entry \(B_{n,m}\asymp1\). Since the matrices are diagonal,

\[
\boxed{
\frac{c^n}{\lfloor m/2\rfloor!\,\lceil m/2\rceil!}
\leq\frac{\det G_b}{\det G_\beta}
\leq
\frac{C^n}{\lfloor m/2\rfloor!\,\lceil m/2\rceil!}.}
\tag{20}
\]

Here \(c,C>0\) are fixed. The factorial identity used is

\[
\prod_{k=0}^{m-1}d_k
=\lfloor m/2\rfloor!\,\lceil m/2\rceil!.
\]

It remains to include the puncture coordinate. Let the canonical cusp coordinate for \(g_n\) near \(w=1\) be

\[
q_n(w)=c_n(w-1)+O((w-1)^2).
\]

Choose its phase arbitrarily. Comparing the next term of the cusp expansions in (6) gives

\[
0<c_-\leq|c_n|\leq c_+<\infty,
\tag{21}
\]

where one can use the fixed canonical coefficients of \(\rho_3\) and \(\rho_\infty\) as endpoints. Indeed, the density is asymptotic to \([|w-1|^2(\log|w-1|+\log|c_n|)^2]^{-1}\), so the ordering of metrics orders these coefficients.

The canonical cusp coordinate at \(z_i^n=1\) is \(q_i(z)=q_n(z^n)\), hence

\[
\left|\frac{dz}{dq_i}(z_i)\right|=\frac1{n|c_n|}.
\tag{22}
\]

For the graft coordinate \(\xi\), [the coordinate comparison](string-critical-normalization.md#uniform-cusp-primary-factor) gives a fixed \(\kappa_L>0\) with

\[
\kappa_L\leq\left|\frac{dq_i}{d\xi}(0)\right|\leq1.
\]

Thus the actual graft derivative satisfies

\[
\frac{\kappa_L}{n c_+}\leq|a_i|\leq\frac1{n c_-},
\qquad
(n c_-)^n\leq\prod_i|a_i|^{-1}
\leq\left(\frac{n c_+}{\kappa_L}\right)^n.
\tag{23}
\]

Combining (20) and (23) reduces the logarithm of \(\mathfrak G_n\), up to an error bounded by \(C_Ln\), to

\[
n\log n-
\log\!\left(\lfloor(n-3)/2\rfloor!\,
\lceil(n-3)/2\rceil!\right).
\tag{24}
\]

Stirling's inequality makes (24) \(O(n)\). Its lower bound is also immediate from the factorial product being at most \(n^{n-3}\). Enlarging a constant to include the first few values of \(n\) proves (2).

## Scope

This is a full estimate for the specified Gram quotient on a family of genuine elementary vertices with unbounded valence. It excludes the cyclic root configuration as a source of superexponential growth of that quotient. It also identifies quantitatively why the puncture derivatives and the zero-mode Gram determinant must be combined before estimating them.

The simultaneous diagonalization is special to the cyclic family. The proof does not establish determinant comparison for a general configuration of punctures, where the moment matrices have off-diagonal entries and there is no single orbifold quotient with three marked points. That general estimate, the Ramond determinant line, and the other complete-vertex factors remain separate research problems. No finite-coupling SYM continuation claim follows from (2).
