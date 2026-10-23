# Exact pressure of the completed polygon marginal

Date: 2026-10-23. The highest coefficient of a closed cyclotomic nome contact has an exactly computable quadratic-rank rate on an open real parameter slice. Its full physical powered kernel is attractive when the remaining scalar is outside the unit circle and repulsive when it is inside. The attractive branch has strictly positive pressure. Thus the completed polygon marginal cannot in general be assigned a subquadratic norm, even after its permutation-cycle cancellation has been performed.

This is a result for the complete highest Laurent coefficient of the closed physical component in [cyclotomic theta contact](double-scalar-cyclotomic-theta-current.md), not for the sum over preceding scalar-wall components, its other Laurent coefficients, or the index coefficient window. The deduction awaits independent review.

## Parameter and physical current

Fix integers \(a\ge1\), \(d\ge2\), and a primitive \(d\)-th root \(\omega\). Take real parameters satisfying

\[
0<p<1,\qquad p<u,\qquad u\ne1,\qquad 0<q,\qquad qu<p^{2a}.
\tag{1}
\]

Exclude the additional divisor coincidences in the preceding closed-current theorem. Multiplicatively independent nomes and a generic remaining flavor suffice. Set

\[
t_0=\omega p^{-a},\qquad h=1-p^{ad}t^d,
\qquad P=p^d,\quad Q=q^d,\quad U=u^d.
\tag{2}
\]

The third flavor remains the balanced physical value \(w=pq/(tu)\). Every original Cartan factor and elliptic-gamma pair factor is retained. For ranks \(N=dm\), no singleton remains in the highest coefficient. With insertion one, the exact formula from that theorem is

\[
\mathcal H_{dm}:=\lim_{h\to0}h^m\mathcal I_{dm}^{\rm cl}(h)
=\frac{\mathfrak a_d^m}{m!}\,Z_m,
\qquad
Z_m=\int_{\mathbb T^m}\prod_{i<j}K(A_i/A_j)^d\,d\mu(A).
\tag{3}
\]

Here \(\mathfrak a_d\) is the finite nonzero physical polygon activity in that theorem, independent of \(m\), and \(d\mu\) is normalized product Haar measure. In particular, no anchor Vandermonde is present. The activity and \(m!\) affect \(\log|\mathcal H_{dm}|\) only by \(O(m\log m)\).

The kernel \(K\) is the entire canceled physical pair at nomes \(P,Q\), with flavors \(T=P^{-a}\) and \(U\):

\[
K(z)=\frac{\Gamma_e(Tz;P,Q)\Gamma_e(Uz;P,Q)
\Gamma_e(T/z;P,Q)\Gamma_e(U/z;P,Q)}
{\Gamma_e(z;P,Q)\Gamma_e(TUz;P,Q)
\Gamma_e(1/z;P,Q)\Gamma_e(TU/z;P,Q)}.
\tag{4}
\]

All statements below also apply to the diffuse binomial filter in the highest coefficient: its full original-slot statistic is exactly \(Q_N=1\) on these polygons, so the diffuse filter is one. The central filter is zero there. This assertion does not extend to the lower normal coefficients.

## Exact theta reduction

Use the multiplicative convention

\[
\theta(x;Q)=(x;Q)_\infty(Q/x;Q)_\infty.
\]

The gamma difference equation and theta inversion give, as canceled meromorphic identities,

\[
\begin{aligned}
K(z)
&=\prod_{j=1}^a
\frac{\theta(P^{-j}Uz;Q)\theta(P^{-j}U/z;Q)}
{\theta(P^{-j}z;Q)\theta(P^{-j}/z;Q)}\\
&=U^{2a}\prod_{j=1}^a
\frac{\theta(P^jz/U;Q)\theta(P^j/(Uz);Q)}
{\theta(P^jz;Q)\theta(P^j/z;Q)}.
\end{aligned}
\tag{5}
\]

This includes the value \(z=1\). Equation (1) implies

\[
Q<P^j<1,\qquad Q<P^j/U<1\qquad(1\le j\le a).
\tag{6}
\]

Consequently the paired theta factors on the unit circle are strictly positive squared moduli. In particular \(K(e^{i\phi})>0\) everywhere. The original complex polygon activity is an overall scalar in (3); it cannot cause cancellation inside \(Z_m\).

Expansion of the defining theta product on \(Q<|x|<1\) gives

\[
\log\theta(x;Q)=-\sum_{n\ge1}
\frac{x^n+Q^nx^{-n}}{n(1-Q^n)}.
\tag{7}
\]

The paired expansion therefore has the uniformly convergent real form

\[
\boxed{
\log K(e^{i\phi})=2a\log U+
2\sum_{n\ge1}\frac{b_n}{n}\cos(n\phi),
\qquad
b_n=\frac{U^n-1}{1-Q^n}
\sum_{j=1}^a\left(\frac{P^{jn}}{U^n}-\frac{Q^n}{P^{jn}}\right).
}
\tag{8}
\]

Because \(QU<P^{2a}\le P^{2j}\), each summand in parentheses is positive. Thus every \(b_n\) is positive for \(u>1\) and negative for \(p<u<1\). They decay exponentially, with \(\sum n|b_n|<\infty\). This sign concerns the full physical powered marginal after the exact gamma telescope; it is not an absolute replacement of a signed bath.

## Attractive branch

Suppose \(u>1\), and put

\[
\ell_0=\log K(1),\qquad C_2=\sum_{n\ge1}nb_n>0.
\]

Equation (8) proves the global pointwise maximum and a quadratic lower estimate:

\[
0\le\ell_0-\log K(e^{i\phi})
=2\sum_{n\ge1}\frac{b_n}{n}(1-\cos n\phi)
\le C_2\phi^2.
\tag{9}
\]

The maximum occurs only at \(\phi=0\bmod2\pi\), since \(b_1>0\). An upper bound for (3) is consequently

\[
\log Z_m\le d\binom m2\ell_0.
\tag{10}
\]

For a lower bound, restrict every anchor angle to \([-m^{-1/2},m^{-1/2}]\). This set has normalized measure \((\pi\sqrt m)^{-m}\), and every pair difference has absolute value at most \(2m^{-1/2}\). Positivity and (9) give the finite-rank estimate

\[
d\binom m2\ell_0-2dC_2(m-1)-m\log\pi-\frac m2\log m
\le\log Z_m\le d\binom m2\ell_0.
\tag{11}
\]

Thus the complete positive marginal, including the rank normalization in (3), obeys

\[
\boxed{
\lim_{m\to\infty}\frac{\log|\mathcal H_{dm}|}{(dm)^2}
=\frac{\log K(1)}{2d}
=a\log u+\frac1d\sum_{j=1}^a
\log\frac{\theta(p^{dj}/u^d;q^d)}{\theta(p^{dj};q^d)}
>a\log u>0.
}
\tag{12}
\]

No selected configuration is substituted for the integral: (11) proves matching upper and integrated lower bounds. The maximizing empirical measure consists of coincident anchors, while its original \(dm\)-slot alphabet consists of \(d\) equally populated polygon vertices. It remains diffuse for the original first-mode filter.

## Repulsive branch

Suppose \(p<u<1\). For \(p_n(A)=\sum_iA_i^n\), equation (8) gives the exact identity

\[
\log\prod_{i<j}K(A_i/A_j)^d
=da\log U\,m(m-1)
+d\sum_{n\ge1}\frac{b_n}{n}\bigl(|p_n(A)|^2-m\bigr).
\tag{13}
\]

Since \(b_n<0\), dropping \(|p_n|^2\) gives an upper bound. Under independent normalized Haar measure, \(\mathbb E|p_n|^2=m\), and Jensen's inequality gives a lower bound for the same positive integral. Therefore

\[
da\log U\,m(m-1)
\le\log Z_m
\le da\log U\,m(m-1)+dm\sum_{n\ge1}\frac{|b_n|}{n}.
\tag{14}
\]

It follows that

\[
\boxed{
\lim_{m\to\infty}\frac{\log|\mathcal H_{dm}|}{(dm)^2}
=\frac a d\log U=a\log u<0.
}
\tag{15}
\]

The uniform anchor measure simultaneously sets every nonzero Fourier moment to zero and maximizes the limiting energy. The finite-rank argument (14) requires no unproved interchange of a variational limit with the integral.

## Scope of the rate

The parameters in (1) form an open real slice of the meromorphic continuation. They are fixed before rank tends to infinity. For example \(p=3/5\), \(q=1/40\), \(a=1\) satisfy (1) at both \(u=4/5\) and \(u=6/5\). For \(d=2\), the rates are respectively \(-0.223143551314\ldots\) and \(0.261275480909\ldots\). [The calculation](polygon_pressure.py) and [its output](polygon-pressure.json) compare the theta product with the convergent Fourier series and evaluate the explicit finite-rank bounds for \(Z_m\) in ordinary floating point. These numerical values illustrate the analytic theorem.

A single fixed nonzero abelian divisor changes neither rate. A determinant-one projection of this common-rotation-invariant kernel also has the same normalized integral; all original trace branches must be retained when it is derived from a chartwise representation. The argument is only for \(N\in d\mathbb N\), as explicitly required by (3), and asserts no all-integer-rank coefficient-window result.

The attractive rate disproves a generic zero-pressure estimate for this completed highest contact coefficient. It does not disprove the desired full-index bound: the actual coupled Abel current contains other Laurent orders and other components, and may cancel (3). Nor does it compare (12) with the gravitational pressure on the physical two-scalar phase box, which is a different parameter regime. A sharp full-current estimate must retain this nonzero rate, establish a suitable physical-domain gap, or prove cancellation against the rest of that current. Treating the contact operation alone as having subquadratic cost would miss the full physical marginal's exponential growth.
