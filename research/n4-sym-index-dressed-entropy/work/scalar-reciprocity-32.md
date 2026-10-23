# Balanced scalar reciprocity obstruction

Date: 2026-10-23. The balanced scalar numerator has nonnegative Taylor coefficients at the scalar endpoint, but already its exact rank-two, transverse-degree-two coefficient is neither reciprocal nor real-rooted. After removing its forced endpoint and cyclotomic factors, it still has a zero strictly inside the unit disk and six nonreal zeros. Thus endpoint Taylor positivity does not give the reciprocal or real-root structure considered as a possible mechanism for signed scalar transport. This is an obstruction to that inference, not a large-rank entropy counterexample.

The [entry](../ENTRY.md) and [specified input](../input/81-n4-sym-index-dressed-entropy.md) were read for this batch. The exact scalar continuation is already described by the finite string formula in [scalar-chain-continuation.md](scalar-chain-continuation.md); evaluating the original torus integrand at an exterior scalar value is not the continuation of the interior index. No additional reciprocal identity follows from retaining that torus unchanged.

## Exact coefficient

Use the balanced specialization from [scalar-unit-principal-part-31.md](scalar-unit-principal-part-31.md),

\[
\mathcal P_N(z,t)=D_N(z^2)\mathcal I_N(z^2,t,t,zt),
\qquad D_N(u)=\prod_{d=2}^N(1-u^d).
\]

Write the single letter as \(f=z^2+\sum_{k\ge1}t^kg_k(z)\). Its first two coefficients are

\[
g_1(z)=2(1-z)(1-z^2),\qquad
g_2(z)=(1-z)(1-z^2)(3z-1).
\]

The exact rank-two oriented moments, with \(u=z^2\), are

\[
\mathfrak M_2(u;\chi)=u,\qquad
\mathfrak M_2(u;\chi^2)=1+u+u^2,\qquad
\mathfrak M_2(u;\chi^{(2)})=1-u+u^2.
\]

Here the last expression denotes the second Adams character, not the square of the character. Therefore the complete plethystic coefficient is

\[
\begin{aligned}
P(z):=[t^2]\mathcal P_2(z,t)
={}&z^2g_2(z)
+\frac12g_1(z)^2(1+z^2+z^4)\\
&+\frac12g_1(z^2)(1-z^2+z^4)\\
={}&(z-1)^2(z+1)Q(z),
\end{aligned}
\]

where

\[
\boxed{Q(z)=3z^7-z^6+3z^3-z^2-z+3.}
\]

This derives the coefficient directly from the physical letter and normalized Haar functional. The existing exact coefficient data in [exact-scalar-extension-30.json](exact-scalar-extension-30.json) give the same polynomial.

## Reciprocal and root test

Expanding gives

\[
P(z)=3-4z-3z^2+8z^3-3z^4-4z^5+2z^6+4z^7-2z^8-4z^9+3z^{10}.
\]

Its nonzero constant and leading terms force degree-ten reversal for any monomial reciprocal identity. The coefficients of \(z^2\) and \(z^8\) differ, so

\[
P(z)\ne z^{10}P(z^{-1}).
\]

The same failure survives after removing \((z-1)^2(z+1)\): the degree-two and degree-five coefficients of \(Q\) differ. Its equal positive endpoint coefficients also exclude an anti-reciprocal identity.

For \(0\le z\le1\),

\[
3-z-z^2\ge1,\qquad 3z^3-z^6\ge0,
\]

so \(Q(z)>0\). For \(z\ge1\), both \(3z^7-z^6\) and \(3z^3-z^2-z\) are positive. Thus \(Q\) has no nonnegative real root. On the negative axis,

\[
Q(-x)=-3x^7-x^6-3x^3-x^2+x+3
\]

has exactly one coefficient sign change. Descartes' rule of signs and the values \(Q(0)=3\), \(Q(-1)=-4\) show that \(Q\) has exactly one real root, in \((-1,0)\), with multiplicity one. Its other six roots are nonreal. In particular, removing the forced factors does not yield a real-rooted or unit-disk-zero-free polynomial.

Nevertheless, the endpoint Taylor expansion is

\[
\begin{aligned}
P(1+s)={}&12s^2+48s^3+133s^4+232s^5+268s^6\\
&+204s^7+97s^8+26s^9+3s^{10},
\end{aligned}
\]

which has the asserted nonnegative coefficients. This exact physical example prevents replacing the alternating change from the endpoint Taylor basis to the ordinary coefficient basis by either of the proposed structural shortcuts. It does not exclude a different large-rank identity or estimate controlling cancellation with the polynomial quotient.
