# Collinear continuation and its endpoint current

Date: 2026-10-23. Batch 33. A small real conditional core admits an explicit continuation to the full triangular segment without crossing any pole of the complete physical pair kernel. This remains true at the original finite regulator. Along this chosen continuation, the first new singularity of the pair logarithm is the internal vector-zero row at the triangular endpoint. The scalar poles do not force a prior crossing.

The finite-rank integral itself is holomorphic through that vector-zero geometry. An exact endpoint-current formula connects its two core contours. The formula retains every physical tail mode and every endpoint contribution; it does not assert that the actual stationary cut follows this path, that the endpoint current is small, or that the original index has the proposed pressure.

## Complete conditional pair factor

Use

\[
\beta=\frac\pi{\sqrt{15}},\qquad
\gamma=\frac\pi5,\qquad
p=e^{-\beta-i\gamma},\qquad
t=e^{-\delta+2i\gamma},\qquad
v=e^{-\beta+\delta/2+3i\gamma},
\qquad 0\le\delta\le\beta/4.
\tag{1}
\]

Thus \(tv^2=p^2\). The original sequence \(\delta_N=\beta/N^2\) belongs to this interval for \(N\ge2\). Let

\[
W_\delta(x)=
\frac{\Gamma_e(tx;p,p)\Gamma_e(t/x;p,p)
\Gamma_e(vx;p,p)^2\Gamma_e(v/x;p,p)^2}
{\Gamma_e(x;p,p)\Gamma_e(1/x;p,p)}.
\tag{2}
\]

For a finite head \(1\le m\le M\), keep the physical coefficient convention

\[
c_m=\frac{1-t^m}{m}
\left[1-\frac{(1-v^m)^2}{(1-p^m)^2}\right],
\tag{3}
\]

and define the exact retained-tail factor

\[
W_{>M,\delta}(x)=
W_\delta(x)
\exp\left[-\sum_{m=1}^{M}c_m(x^m+x^{-m})\right].
\tag{4}
\]

The finite exponential changes no divisor. On the original unit torus, (4) equals the scalar pair factor times the complete Gaussian tail after mode \(M\); away from the Fourier annulus, (4) is its meromorphic product continuation. It is never replaced by a truncated Fourier series.

Let

\[
b_{\rm v}=\gamma-i\beta,
\qquad e^{ib_{\rm v}}=p^{-1}.
\tag{5}
\]

Choose any fixed \(0<a<\gamma\), and consider the straight endpoint homotopy

\[
b(s)=a+(\gamma-a)s-i\beta s,
\qquad 0\le s\le1,
\qquad \Gamma_s=[-b(s),b(s)]
\tag{6}
\]

in angular coordinates. The initial \(a\) can be the small real core used by the [conditional-domain theorem](finite-beta-holomorphic-conditional-domain-32.md).

## Divisor clearance

Every positive difference of two parameters on \(\Gamma_s\) lies in

\[
T_a=\operatorname{conv}\{0,2a,2b_{\rm v}\},
\tag{7}
\]

and every negative difference lies in \(-T_a\). Indeed, such a difference is \(2x b(s)\), with \(0\le x\le1\), whose three convex weights are \(1-x\), \(x(1-s)\), and \(xs\). In particular, points in \(T_a\) satisfy

\[
0\le\Re d\le2\gamma,
\qquad -2\beta\le\Im d\le0,
\qquad -\Im d\le(\beta/\gamma)\Re d.
\tag{8}
\]

Here is a complete divisor check. The poles of \(\Gamma_e(ux;p,p)\) occur at \(ux=p^{-n}\), and its zeros at \(ux=p^{n+2}\), with \(n\ge0\). At \(x=e^{id}\), one representative of each angular row is

\[
\begin{array}{c|c}
\text{factor and divisor}&d\pmod{2\pi}\\ \hline
\Gamma_e(tx)\text{ pole}&(n-2)\gamma-i(n\beta+\delta)\\
\Gamma_e(vx)\text{ pole}&(n-3)\gamma-i((n+1)\beta-\delta/2)\\
\Gamma_e(tx)\text{ zero}&-(n+4)\gamma+i((n+2)\beta-\delta)\\
\Gamma_e(vx)\text{ zero}&-(n+5)\gamma+i((n+1)\beta+\delta/2).
\end{array}
\tag{9}
\]

The reciprocal factors add the negatives of these rows. Multiplicities do not affect the clearance argument.

Only finitely many rows can meet the height bound in (8). For the \(t\)-pole row these are \(n=0,1\), together with \(n=2\) only at \(\delta=0\). They lie respectively at \(-2\gamma-i\delta\), \(-\gamma-i(\beta+\delta)\), and \(-2i\beta\). None lies in \(T_a\cup(-T_a)\). At \(\delta=0\), the first row is real, but \(\pm2\gamma\) is outside the triangles because \(a<\gamma\). For the \(v\)-pole row, only \(n=0,1\) need be considered; their negative real and negative imaginary parts exclude both triangles. The \(t\)-zero row has only \(n=0\) in the height range, at real part \(-4\gamma\). The \(v\)-zero row has \(n=0\), and possibly \(n=1\) at the limiting height; their real parts are \(-5\gamma\) and \(-6\gamma\). Neither those representatives nor their \(2\pi=10\gamma\) translates meet the allowed real range. All remaining rows have height greater than \(2\beta\).

Therefore there is a fixed \(d_{\rm ch}>0\), uniform in \(0\le\delta\le\beta/4\), such that

\[
\operatorname{dist}
\big(T_a\cup(-T_a),\{
\text{all chiral zeros and poles in angular coordinates}\}\big)
\ge d_{\rm ch}.
\tag{10}
\]

Compactness gives the uniform lower bound after the finite enumeration; the unlisted rows escape vertically. In particular, the positive scalar pole is \(2\gamma+i\delta\), above the triangles. Its distance obeys the explicit bound

\[
\operatorname{dist}(2\gamma+i\delta,T_a)
\ge
\frac{2\beta(\gamma-a)}
{\sqrt{(\gamma-a)^2+\beta^2}}>0.
\tag{11}
\]

Thus scalar-pole proximity is not a topological necessity on the continuation (6).

## First logarithmic wall

The complete vector factor is exactly

\[
\frac1{\Gamma_e(x;p,p)\Gamma_e(1/x;p,p)}
=-x^{-1}\theta(x;p)^2.
\tag{12}
\]

It has double zeros at \(x=p^k\), \(k\in\mathbb Z\), and no poles on \(\mathbb C^*\). On the difference domain (7), these zeros are

\[
d=0,\quad \pm b_{\rm v},\quad\pm2b_{\rm v}.
\tag{13}
\]

For \(s<1\), only the ordinary coincidence zero \(d=0\) lies on \(\Gamma_s-\Gamma_s\). At \(s=1\), the differences \(\pm b_{\rm v}\) become internal pair divisors, while \(\pm2b_{\rm v}\) occur at the endpoint pair. All have order two, because (10) excludes chiral cancellation.

The loss of logarithmic regularity has a quantitative scale. The distance from \(b_{\rm v}\) to the full line through \(b(s)\) is

\[
\frac{|\Im(b_{\rm v}\overline{b(s)})|}{|b(s)|}
=\frac{\beta a(1-s)}{|b(s)|}
\ge\frac{\beta a}{|b_{\rm v}|}(1-s).
\tag{14}
\]

The same estimate with factor two holds for \(2b_{\rm v}\). Hence every compact subpath \(s\le1-\epsilon\) has a regular pair logarithm after removing only the coincidence square. That analytic neighborhood necessarily shrinks as the vector row enters at \(s=1\). This is the first new pair-logarithm divisor along this geometric path; it is not a classification of the first instability of a stationary solution.

One can retain a fixed analytic factorization through the wall itself. There is a simply connected neighborhood of \(T_a\cup(-T_a)\), independent of the regulator, on which

\[
W_\delta(e^{id})=
d^2(d^2-b_{\rm v}^2)^2(d^2-4b_{\rm v}^2)^2
G_\delta(d),
\tag{15}
\]

where \(G_\delta\) is holomorphic and nonzero, with uniform upper and lower bounds on a smaller fixed neighborhood. Take a sufficiently thin neighborhood in (10), exclude all other vector zeros, and divide out the five listed double zeros. The resulting function has a holomorphic logarithm. Equation (15) is an exact factorization, not a Taylor approximation. Its extra pair diagonals explain why the regular one-cut theorem cannot simply be carried through the endpoint while retaining only the usual Vandermonde.

## Exact endpoint-current formula

For finite independent head coefficients \(u_m,w_m\), let

\[
\phi(\theta)=\sum_{m=1}^{M}
(u_me^{im\theta}+w_me^{-im\theta}),
\tag{16}
\]

and define the symmetric complete conditional integrand

\[
f_{N,M}(\theta_1,\ldots,\theta_N)=
e^{N\sum_i\phi(\theta_i)}
\prod_{i<j}W_{>M,\delta}(e^{i(\theta_i-\theta_j)}).
\tag{17}
\]

No restriction to a physical stationary head is made. For \(b\) in a fixed complex neighborhood of the path (6), put

\[
H_{N,M}(b)=\frac1{N!}
\int_{[-b,b]^N}f_{N,M}(\boldsymbol\theta)
\prod_i\frac{d\theta_i}{2\pi}.
\tag{18}
\]

The divisor clearance proves that (18) is holomorphic in \(b\), uniformly as a domain statement in the regulator, including a neighborhood of \(b=b_{\rm v}\). Vector zeros do not obstruct this statement. The finite head exponential is entire in every angular coordinate, and the complete tail remains exactly (4).

Define the two endpoint insertions by

\[
E_{N,M}^{\pm}(b)=\frac1{(N-1)!}
\int_{[-b,b]^{N-1}}
f_{N,M}(\pm b,\theta_2,\ldots,\theta_N)
\prod_{j=2}^{N}\frac{d\theta_j}{2\pi}.
\tag{19}
\]

Differentiation of the two moving endpoints gives the exact identities

\[
\boxed{
\frac{d}{db}H_{N,M}(b)
=\frac{E_{N,M}^{+}(b)+E_{N,M}^{-}(b)}{2\pi},}
\tag{20}
\]

\[
\boxed{
H_{N,M}(b_{\rm v})-H_{N,M}(a)
=\frac1{2\pi}\int_0^1
b'(s)\big[E_{N,M}^{+}(b(s))+E_{N,M}^{-}(b(s))\big]\,ds.}
\tag{21}
\]

For example, pull (18) back by \(\theta_j=bx_j\). Differentiating the factor \(b^N\) and the arguments produces a sum of divergences \(\partial_{x_j}(x_jf)\); integrating each divergence gives its two boundary faces. Symmetry and \(N/N!=1/(N-1)!\) give precisely (20), including its normalization.

Equation (21) is also the boundary formula for the synchronous homotopy of the full \(N\)-chain. At every point of its side current, all retained variables and the endpoint variable have the same \(s\), so their pair differences obey (7). There is no residue current hidden in (21). The right side is the complete endpoint current for this homotopy, with the remaining \(N-1\) variables still integrated and with their full mutual interaction retained.

## Normalization and limitation

On the original unit circle, the exact Cauchy identity gives

\[
\mathcal F_{N,M}
=(t;t)_N(1-t)^{-N}H_{N,M}(\mathbb T),
\tag{22}
\]

where \(\mathcal F_{N,M}\) is the normalized conditional object from batch 32, with the complete pair tail after mode \(M\) and its separate diagonal factor omitted. Thus multiplying every term of (21) by the same prefactor preserves the canonical normalization. The tail diagonal is \(\exp[N\sum_{m>M}c_m]\), and the physical outer Gaussian action is still

\[
\Psi(u,w)-\sum_{m=1}^{M}\frac{u_mw_m}{c_m},
\qquad
u_m=c_m\mu_{-m},\quad w_m=c_m\mu_m.
\tag{23}
\]

Here \(c_m\) already includes \(1/m\). Nothing in the contour calculation changes this penalty or replaces the finite-head Gaussian integral by an all-mode recentering.

There is an exact interface with continuation of the conditional saddle in source space. Allow \(u_m,w_m\) to vary smoothly along the same parameter \(s\), at fixed finite-rank fugacities. Write \(H(s)=H_{N,M}(b(s);u(s),w(s))\), and let \(\langle P_m\rangle_s\) denote its signed normalized moment wherever \(H(s)\ne0\). Then the full chain rule is

\[
\begin{aligned}
\frac{d}{ds}\left[
\frac{\log H(s)}{N^2}
-\sum_{m\le M}\frac{u_mw_m}{c_m}\right]
={}&\sum_{m\le M}
\left[
u_m'\left(\frac{\langle P_m\rangle_s}{N}-\frac{w_m}{c_m}\right)
+w_m'\left(\frac{\langle P_{-m}\rangle_s}{N}-\frac{u_m}{c_m}\right)
\right]\\
&+\frac{b'(s)}{2\pi N^2}
\frac{E_{N,M}^{+}(s)+E_{N,M}^{-}(s)}{H(s)}.
\end{aligned}
\tag{24}
\]

The canonical factor in (22) is source- and endpoint-independent, so it does not alter (24). The formula includes both the Gaussian penalty and the boundary correction to an envelope calculation. Integrating only the moment term while moving the core endpoints would omit the last term.

For pressure transport, an exponentially small endpoint current would be sufficient but is not necessary. On a zero-avoiding path, the weaker estimate

\[
\int_0^1
\left|b'(s)
\frac{E_{N,M}^{+}(s)+E_{N,M}^{-}(s)}{H(s)}\right|ds
=o(N^2)
\tag{25}
\]

would make its contribution to the normalized logarithm vanish. Equations (24)–(25) identify a concrete signed estimate to seek. Neither a zero-avoiding path nor (25) is supplied by the divisor-clearance theorem: zeros of the integrated function differ from poles of its integrand. No pressure conclusion is inferred here.

The result rules out an unavoidable scalar-pole barrier between the small real core and the triangular segment. It gives an exact, pole-free continuation of the complete conditional function and identifies the new logarithmic wall as a vector-zero row. It does not show that a critical measure follows (6), that the conditional partition function has no zeros along it, or that the endpoint current in (21) is negligible. Those are distinct analytic questions. The [independent core-deformation result](finite-beta-full-tail-core-connection-33.md) extends the geometry to an exact full-circle identity with every exterior and cap term retained. Its larger two-triangle domain includes the moderate complex endpoint in [the numerical continuation](finite-beta-one-cut-continuation-33.md). Quantitative global dominance remains established only near the batch-32 large real-source domain.

The endpoint current is therefore a concrete remaining signed connection problem. Treating it as absent would lose an actual boundary term even though no pole was crossed. Treating the vector zero as a pole residue would introduce a term that the exact finite-rank homotopy does not have.
