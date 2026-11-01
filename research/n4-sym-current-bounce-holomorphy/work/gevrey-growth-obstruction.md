# Gevrey remainder and exponential continuation growth

A controlled Gevrey expansion strengthens the [polynomial growth obstruction](polynomial-growth-obstruction.md). If the leading strip coefficient is singular in a proposed common continuation domain, the holomorphic finite-parameter family must grow at least exponentially on the inverse optimal-truncation scale along a sequence. The proof uses extrapolation at parameter values in a fixed ratio interval, so no analytic dependence on the parameter is required.

For the current, a hypothetical Gevrey-\(4/3\) expansion in \(h=\lambda^{-1/2}\) would force growth at least \(\exp(c\lambda^{3/8})\) on some compact subset of every common continuation domain. The actual Gevrey remainder estimate has not been established. The first corrected inner equation identifies a compatible scale but does not provide that estimate.

## Precise statement

Let \(S\subset\Omega\subset\mathbb C\) be nonempty connected domains, and let

\[
F_h\in\operatorname{Hol}(\Omega),\qquad 0<h<h_*.
\]

Fix \(s>0\). Suppose there are \(f_k\in\operatorname{Hol}(S)\) such that, for every compact \(B\Subset S\), some constants \(C_B,A_B,h_B>0\) obey

\[
\left\|F_h-\sum_{k=0}^{q-1}h^kf_k\right\|_B
\leq C_B A_B^q(q!)^s h^q,
\qquad q\geq1,\quad 0<h<h_B.
\tag{1}
\]

The threshold \(h_B\) is independent of \(q\). This is the meaning of Gevrey order \(s\) used here; conventions that shift the order by one must be translated accordingly.

If

\[
\lim_{h\downarrow0}h^{1/s}
\log^+\|F_h\|_L=0
\qquad\text{for every }L\Subset\Omega,
\tag{2}
\]

then \(f_0\) extends holomorphically to \(\Omega\). Therefore, if \(f_0\) has no such extension, there exist \(L\Subset\Omega\), \(c>0\), and \(h_n\downarrow0\) with

\[
\boxed{\|F_{h_n}\|_L\geq
\exp(c h_n^{-1/s}).}
\tag{3}
\]

This is a compact-supremum, subsequential lower bound. It need not hold at the old singular point or for every small parameter. The conclusion is not a bound on the physical strip.

## Extrapolation on a fixed ratio interval

For \(q\geq2\), choose

\[
x_j=\frac12+\frac{j-1}{2(q-1)},\qquad 1\leq j\leq q.
\]

Let \(c_j\) be the Lagrange interpolation weights for evaluating a polynomial of degree at most \(q-1\) at zero from its values at \(x_j\):

\[
c_j=\prod_{\ell\ne j}\frac{-x_\ell}{x_j-x_\ell}.
\]

Then

\[
\sum_jc_j=1,\qquad
\sum_jc_jx_j^k=0\quad(1\leq k<q).
\tag{4}
\]

Since \(x_j\leq1\) and the spacing is \(1/[2(q-1)]\),

\[
\begin{aligned}
\sum_j|c_j|
&\leq[2(q-1)]^{q-1}
\sum_{j=1}^q\frac1{(j-1)!(q-j)!}\\
&=\frac{[4(q-1)]^{q-1}}{(q-1)!}
\leq(4e)^{q-1}.
\end{aligned}
\tag{5}
\]

Put \(K=4e\) and define the holomorphic extrapolation

\[
P_q(h)=\sum_{j=1}^qc_jF_{hx_j}.
\tag{6}
\]

All evaluated parameters belong to \([h/2,h]\). Equations (1), (4), and (5) give, on a fixed closed disk \(B\Subset S\),

\[
\|P_q(h)-f_0\|_B
\leq C_B(KA_Bh)^q(q!)^s.
\tag{7}
\]

No values of \(f_k\) outside \(S\) have been used.

## Exponentially accurate filtered family

Write \(p=1/s\). For a fixed small \(\kappa>0\), take

\[
q(h)=\lfloor\kappa h^{-p}\rfloor,
\qquad P(h)=P_{q(h)}(h).
\]

Only sufficiently small \(h\), with \(q(h)\geq2\), will be used. The elementary bound \(q!\leq q^q\) makes (7)

\[
\|P(h)-f_0\|_B
\leq C_B\big(KA_B\kappa^s\big)^{q(h)}.
\]

Choose \(\kappa\) so that

\[
a_\kappa=-\log(KA_B\kappa^s)>0.
\]

Then

\[
\log\|P(h)-f_0\|_B
\leq-a_\kappa\kappa h^{-p}+O(1).
\tag{8}
\]

On each outer compact \(L\Subset\Omega\), assumption (2) is uniform for the parameter interval \([h/2,h]\):

\[
\sup_{h/2\leq t\leq h}\log^+\|F_t\|_L=o(h^{-p}).
\]

The amplification bound (5) therefore yields

\[
\log^+\|P(h)\|_L
\leq\kappa\log K\,h^{-p}+o(h^{-p}).
\tag{9}
\]

In particular, for \(Q(h)=P(h)-P(h/2)\),

\[
\begin{aligned}
\log\|Q(h)\|_B
&\leq-a_\kappa\kappa h^{-p}+O(1),\\
\log^+\|Q(h)\|_L
&\leq2^p\kappa\log K\,h^{-p}+o(h^{-p}).
\end{aligned}
\tag{10}
\]

The second filtered family uses a different extrapolation order. Its strip error is smaller exponentially, while its larger order accounts for the factor \(2^p\) in the outer estimate.

## Propagation and holomorphic limit

Choose a bounded connected domain \(D\Subset\Omega\) with smooth boundary, containing the seed disk \(B\), and a connected \(D'\Subset D\) also containing \(B\). Let \(\theta>0\) be the minimum on \(\overline{D'}\) of the harmonic measure of \(\partial B\) in \(D\setminus B\), extended as one on \(B\).

The two-constant estimate proved in [the earlier note](polynomial-growth-obstruction.md) applies to \(Q(h)\) and gives

\[
\log\|Q(h)\|_{\overline{D'}}
\leq\kappa\left[-\theta a_\kappa
+(1-\theta)2^p\log K\right]h^{-p}
+o(h^{-p}).
\tag{11}
\]

Here \(a_\kappa\to\infty\) as \(\kappa\downarrow0\). Choose one fixed \(\kappa\) small enough that the bracket in (11) is strictly negative. There is then \(d>0\) such that

\[
\|P(h)-P(h/2)\|_{\overline{D'}}
\leq\exp(-d h^{-p})
\tag{12}
\]

for every sufficiently small \(h\). On a dyadic sequence \(h_n=2^{-n}h_0\), the right side is summable. The holomorphic functions \(P(h_n)\) converge uniformly on \(\overline{D'}\). Their limit agrees with \(f_0\) on \(B\) by (8).

Exhaust \(\Omega\) by such connected domains. Each may use its own \(\kappa\). The resulting holomorphic limits agree by the identity theorem, since all extend the same seed germ. This proves the extension statement. Negating (2), with its nonnegative left side, gives (3).

This proof uses only positive real parameter values and the explicit remainder bound (1). It is not an application of Borel summability or analyticity in a complex coupling sector.

## Sharp exponential scale

The scale \(h^{-1/s}\) cannot be improved from these hypotheses. Let \(p=1/s\),

\[
a(z)=1+i(z-\tfrac12)=i(z-z_b),\qquad
\Lambda=h^{-p},
\]

and define

\[
F_h(z)=\frac{1-e^{-a(z)\Lambda}
\left[1+a(z)\Lambda+\tfrac12a(z)^2\Lambda^2\right]}{a(z)^3}
=\frac12\int_0^\Lambda t^2e^{-a(z)t}\,dt.
\tag{13}
\]

Each \(F_h\) is entire. On \(S\), \(\operatorname{Re}a>1/2\), so it has leading coefficient \(f_0=1/a^3\) and every higher power coefficient zero. Its error on a strip compact is bounded by a fixed polynomial in \(\Lambda\) times \(e^{-\delta\Lambda}\). Absorbing the polynomial into half the exponential and optimizing \(\Lambda^{sq}e^{-\delta\Lambda/2}\) gives (1) with order \(s\). For example,

\[
\sup_{x>0}x^{sq}e^{-\delta x/2}
=\left(\frac{2sq}{e\delta}\right)^{sq}
\leq\left(\frac{2s}{\delta}\right)^{sq}(q!)^s.
\]

At points with \(\operatorname{Re}a<0\), the growth has exponential order \(\exp(|\operatorname{Re}a|h^{-p})\), up to polynomial factors. Every neighborhood of \(z_b\) contains such points. At the old pole itself, however,

\[
F_h(z_b)=\frac{\Lambda^3}{6}=\frac{h^{-3/s}}6,
\tag{14}
\]

which is only polynomial. This is an analytic calibration, not a SYM spectral construction. It explains why neither (3) nor the earlier superpolynomial obstruction can be strengthened to an exponential bound specifically at \(z_b\).

## Conditional current implication

If the exact current family has a complete Gevrey-\(s\) expansion on \(S\), with leading term equal to the classical response, and extends to one \(\Omega_\epsilon\), then its classical third-order pole forces

\[
\|F_{\lambda_n}\|_L
\geq\exp\left(c\lambda_n^{1/(2s)}\right)
\]

on some compact \(L\Subset\Omega_\epsilon\) along \(\lambda_n\to\infty\). For \(s=4/3\), this becomes

\[
\boxed{\|F_{\lambda_n}\|_L\geq
\exp(c\lambda_n^{3/8}).}
\tag{15}
\]

The [corrected inner current equation](current-core-perturbation.md) has parameter \(\gamma\nu^4\), and repeated moments \(\Gamma(4n+b+1)\) paired with \(h^{3n}\) suggest precisely this Gevrey order under additional iteration and remainder hypotheses. They do not establish those hypotheses for the full string expansion. [The exact massive Euclidean model](massive-resolvent-scale.md) gives a concrete alternative: its coefficients grow as \(\Gamma(2n+6)\), with an optimal remainder of order \(e^{-c\lambda^{1/4}}\). Finite low-order cancellations leave that Gevrey-2 growth unchanged. The actual IIB current projection of this model is unproved, but the calculation prevents selecting a full-series Gevrey order from the isolated \(\gamma\nu^4\) iteration.

Thus (15) is a quantitative conditional consequence of smoothing, not a prediction of the exact current amplitude or a verdict on the proposition. The proposition permits this growth. Establishing both the Gevrey strip estimate and an off-strip bound smaller than its exponential scale would instead refute a common holomorphic domain.
