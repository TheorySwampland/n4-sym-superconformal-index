# Rank-two source bound at a small Hall radius

The complete rank-two Schur insertion satisfies the desired one-thermal-pole-per-cell estimate at every source degree, uniformly for Hall radius at most \(1/4\). The proof combines the scalar bath with the constant-term normalization before applying the Jacobi triple-product identity. This removes all exponential thermal growth from the numerator. A fixed fraction of the unrestricted partition pressure then controls the complete cycle generating function. The result does not cover every strict Hall radius; the deduction awaits independent review.

## Statement

Use the insertion and normalization of [the rank-two moment note](ward-hall-rank-two-moment.md):

$$
\mathcal C_{2,\eta}(h,u)
=W_2(h,u)
\left\langle
s_\eta\!\left[\frac{(u-1)ZZ^{-1}}{(1-h)^2}\right]
\right\rangle_{2;h,u},
\qquad
W_2=\frac1{(1-u)(1-u^2)(u^2h;h)_\infty},
\qquad \eta\vdash r.
\tag{1}
$$

For a formal series \(F\), write

$$
\|F\|_{H,U}=\sum_{a,b\ge0}|[h^au^b]F|H^aU^b,
\qquad
\delta=1-H,\qquad
\mathcal Z(H)=\frac1{(H;H)_\infty}.
$$

Then, for \(0\le H<1\), \(0\le U\le1/4\), and every \(r\ge1\),

$$
\boxed{
\|\mathcal C_{2,\eta}\|_{H,U}
\le 32\cdot64^r f^\eta\,\delta^{-r}\mathcal Z(H).
}
\tag{2}
$$

Both numerical constants are independent of \(H,U,r,\eta\). In particular, (2) is a joint coefficient-norm statement, including all thermal coefficients.

## Complete normalization and theta series

Put \(x=z_1/z_2\) and

$$
\Delta_2(x;h,u)
=\frac{(x;h)_\infty(x^{-1};h)_\infty}
{(ux;h)_\infty(u/x;h)_\infty}.
$$

The normalized expectation divides its constant term by \(\operatorname{CT}_x\Delta_2\). The finite scalar mass in [the thermal-source note](ward-hall-thermal-source.md) gives

$$
\boxed{
\frac{W_2}{\operatorname{CT}_x\Delta_2}
=\frac{(h;h)_\infty}{2(u;h)_\infty^2}.
}
\tag{3}
$$

For example, this follows directly by writing that mass as
\(Z_2=\frac12((h;h)_\infty/(u;h)_\infty)^2\operatorname{CT}\Delta_2\) and using \(Z_2=(h;h)_\infty W_2\).

The Jacobi triple product is

$$
\vartheta(x;h)
=(h;h)_\infty(x;h)_\infty(h/x;h)_\infty
=\sum_{n\in\mathbb Z}(-1)^n h^{n(n-1)/2}x^n.
$$

Since \((x^{-1};h)_\infty=(1-x^{-1})(h/x;h)_\infty\), (1) becomes

$$
\boxed{
\mathcal C_{2,\eta}
=\frac1{2(u;h)_\infty^2}
\operatorname{CT}_x
\frac{(1-x^{-1})\vartheta(x;h)}
{(ux;h)_\infty(u/x;h)_\infty}
s_\eta\!\left[
\frac{(u-1)(2+x+x^{-1})}{(1-h)^2}
\right].
}
\tag{4}
$$

The alphabet in the last expression is plethystic: its \(m\)th power sum contains \(2+x^m+x^{-m}\). Thus (4) retains the scalar bath, the finite-rank normalization, and every signed cycle factor.

Taking the absolute Laurent coefficient sum of the theta series gives

$$
\Theta(H)
=\sum_{n\in\mathbb Z}H^{n(n-1)/2}
=2\sum_{n\ge0}H^{n(n+1)/2}
\le 2+\sqrt{\frac{2\pi}{\delta}}.
\tag{5}
$$

For the inequality, use \(H^j\le e^{-\delta j}\) and bound the decreasing Gaussian sum by its integral. The factor \(1-x^{-1}\) has Laurent norm two, cancelling the explicit \(1/2\) in (4).

## Cycle majorant

Expand the source by the Frobenius formula. A cycle of length \(m\) contributes

$$
\frac{u^m-1}{(1-h^m)^2}(2+x^m+x^{-m}),
$$

whose absolute coefficient norm at Laurent radius one is at most
\(4(1+U^m)/(1-H^m)^2\).
Using \(|\chi^\eta(\nu)|\le f^\eta\), the cycle centralizers sum exactly into an exponential. Consequently, for every \(0<t<1\),

$$
\frac{t^r}{f^\eta}\|\mathcal C_{2,\eta}\|_{H,U}
\le
\frac{\Theta(H)}{(U;H)_\infty^4}
\exp\!\left(
4\sum_{m\ge1}
\frac{(1+U^m)t^m}{m(1-H^m)^2}
\right).
\tag{6}
$$

Here each reciprocal product has nonnegative coefficients. The four factors \((U;H)_\infty^{-1}\) in (6) arise from the two scalar factors and the two Laurent denominator factors in (4). Equation (6) bounds the coefficient of \(t^r\) by evaluation of a single nonnegative generating series; no separate factorial estimate of the source is used.

Set \(t=c\delta\) with \(c=1/64\). Since \(U\le1/4\),

$$
4\sum_{m\ge1}
\frac{(1+U^m)t^m}{m(1-H^m)^2}
\le
\frac{5c}{\delta}
+\frac{5c^2}{2(1-c)}.
\tag{7}
$$

The first term isolates \(m=1\). For \(m\ge2\), use \(1-H^m\ge\delta\), \(4(1+U^m)\le5\), and
\(\sum_{m\ge2}t^m/m\le t^2/(2(1-t))\).

## Pressure reserve

Separate the four \(h^0\) factors:

$$
\frac1{(U;H)_\infty^4}
=\frac1{(1-U)^4(UH;H)_\infty^4}.
$$

The exact logarithmic ratio to the unrestricted bath is

$$
\log\frac{(UH;H)_\infty^{-4}}{\mathcal Z(H)}
=-\sum_{k\ge1}
\frac{1-4U^k}{k}\frac{H^k}{1-H^k}.
$$

All summands on the right are nonpositive for \(U\le1/4\). Retaining only \(k=2\) gives

$$
\begin{aligned}
\log\frac{(UH;H)_\infty^{-4}}{\mathcal Z(H)}
&\le-\frac{3H^2}{8(1-H^2)}
\le-\frac{3H^2}{16\delta}\\
&\le\frac38-\frac{3}{16\delta}.
\end{aligned}
\tag{8}
$$

Combining (6)--(8), and noting \(3/16-5c=7/64\), yields

$$
\frac{(c\delta)^r}{f^\eta}\|\mathcal C_{2,\eta}\|_{H,U}
\le
\mathcal Z(H)
\left(\frac43\right)^4
\exp\!\left(\frac38+\frac{5c^2}{2(1-c)}\right)
\Theta(H)e^{-7/(64\delta)}.
\tag{9}
$$

The remaining factor is uniformly bounded. Indeed,

$$
\Theta(H)e^{-7/(64\delta)}
\le
2+\sqrt{2\pi}\sqrt{\frac{32}{7e}}.
$$

The product of this bound with the two constant factors in (9) is less than \(32\). Equation (2) follows.

## Grand prefactor and scope

The complete rank-two contribution carries the Ward factor \((\xi;u)_\infty\xi^2\). Thus, for \(0\le\rho<1\),

$$
\left\|(\xi;u)_\infty\xi^2\mathcal C_{2,\eta}\right\|_{\rho,H,U}
\le
32\rho^2(-\rho;U)_\infty
64^r f^\eta\delta^{-r}\mathcal Z(H),
\qquad 0\le U\le1/4.
\tag{10}
$$

This proves an all-source-degree joint estimate at finite rank two and nonzero Hall radius. It uses the unrestricted partition pressure and therefore does not preserve the smaller pressure of the earlier coarse source estimate. The restriction \(U\le1/4\) belongs to this proof: after the theta identity, taking absolute coefficients leaves four Hall baths, and the pressure comparison (8) supplies a uniform reserve only in the stated range. No conclusion for \(1/4<U<1\), or for arbitrary finite rank, is claimed.
