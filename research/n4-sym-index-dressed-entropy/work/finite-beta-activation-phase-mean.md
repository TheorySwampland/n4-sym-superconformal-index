# A uniform bound for the activation period

Date: 2026-10-22. The remaining activation period has an explicit first coefficient at the actual regulator, with a uniform full-source error below \(4.3\times10^{-4}\). Its real part is strictly negative. The estimate retains the complete elliptic multiplier and does not replace it by its first Fourier mode. These deductions await independent review.

## Period and parameter

Use \(L=-\beta-i\pi/5\), \(\beta=\pi/\sqrt{15}\), \(\delta=\beta/N^2\), and the full multiplier \(R\). Put

$$
\kappa(s)=\partial_s\log R(p^s),\qquad
R_t(s)=R(tp^s),\qquad
J_\delta=\int_0^1
\kappa(s)\frac{R_t(s)}{1+R_t(s)}\,ds.
\tag{1}
$$

The value at the pole \(R_t(0)=\infty\) is understood by analytic continuation of its quotient. The denominator in (1) is nonzero along the real period by the bound proved below.

Use the exact dual coordinate from [the cap torsion weight note](finite-beta-cap-torsion-weight-pair.md):

$$
\epsilon=e^{-\pi\sqrt{15}/2}<0.003,\qquad
q=-i\epsilon^5,\qquad \eta=\delta/\beta,
$$
$$
a=-\epsilon^{2-\eta/4}e^{5\pi i\eta/8},\qquad
b=\frac q{a^2}
=-i\epsilon^{1+\eta/2}e^{-5\pi i\eta/4}.
\tag{2}
$$

The letters \(a,b\) in this note are multiplicative dual parameters. For \(Z=e^{2\pi is}\), the exact multiplier is

$$
R(p^s)=
\frac{\theta(a^2Z;q)\theta(Z/a;q)^2}
{\theta(Z/a^2;q)\theta(aZ;q)^2}.
\tag{3}
$$

Since the scalar shift \(t\) has dual coordinate \(a^2\) modulo \(q\), theta quasiperiodicity gives

$$
\boxed{
r(Z):=R_t(s)^{-1}
=-bZ^{-1}
\frac{\theta(Z;q)\theta(cZ;q)^2}
{\theta(dZ;q)\theta(aZ;q)^2},\qquad
c=\frac{a^3}q,\quad d=\frac{a^4}q.}
\tag{4}
$$

This identity contains every source mode.

## Uniform product estimate

Assume \(0<\eta\le1/100\), which includes all sufficiently large physical ranks. The exact parameters obey

$$
\begin{gathered}
|b|\le\epsilon,\qquad
|a|\le1.02\epsilon^2,\qquad
|c|\le1.05\epsilon,\qquad
|d|\le1.07\epsilon^3,\\
|q/a|\le\epsilon^3,\qquad
|q/c|\le\epsilon^4,\qquad
|q/d|\le\epsilon^2.
\end{gathered}
\tag{5}
$$

For example, these numerical constants follow from \(\log\epsilon^{-1}=\pi\sqrt{15}/2<6.1\) and the exponents in (2).

On \(|Z|=1\), factor the known scalar zero:

$$
r(Z)=b(1-Z^{-1})M(Z),
$$
$$
M(Z)=(qZ;q)_\infty(q/Z;q)_\infty
\frac{\theta(cZ;q)^2}
{\theta(dZ;q)\theta(aZ;q)^2}.
\tag{6}
$$

Every factor in \(M\) has its convergent product logarithm. For \(0<|q|<|x|<1\),

$$
\sup_{|Z|=1}|\log\theta(xZ;q)|
\le
\frac{-\log(1-|x|)-\log(1-|q/x|)}
{1-|q|}.
\tag{7}
$$

Applying (7), and its one-sided-product counterpart, to (6) with (5) gives

$$
\|\log M\|_\infty\le2.2\epsilon.
\tag{8}
$$

Consequently, with \(r_0(Z)=b(1-Z^{-1})\),

$$
\boxed{
\|r-r_0\|_\infty\le4.5\epsilon^2,\qquad
\|r\|_\infty\le2.014\epsilon<1.}
\tag{9}
$$

These are absolute bounds, including \(Z=1\). In particular \(1+r\) never vanishes on the period.

## Exact logarithmic derivative

Theta inversion in (3) gives the normally convergent Fourier representation

$$
R(p^s)=-Z\exp\!\left[
\sum_{n\ge1}C_n(Z^n-Z^{-n})\right],
$$
$$
C_n=
\frac{b^n+2a^n-a^{2n}-2(q/a)^n}
{n(1-q^n)}.
\tag{10}
$$

Therefore

$$
k(Z):=\frac{\kappa(s)}{2\pi i}
=1+\sum_{n\ge1}nC_n(Z^n+Z^{-n}),\qquad
\int_0^1k(e^{2\pi is})\,ds=1.
\tag{11}
$$

The complete coefficient sum, using (5), satisfies

$$
\begin{aligned}
\|k-1\|_\infty
&\le\frac{2}{1-|q|}
\left[
\frac{|b|}{1-|b|}
+\frac{2|a|}{1-|a|}
+\frac{|a|^2}{1-|a|^2}
+\frac{2|q/a|}{1-|q/a|}
\right]\\
&\le2.02\epsilon.
\end{aligned}
\tag{12}
$$

Thus the normalization \(\int_0^1\kappa(s)\,ds=2\pi i\) is retained exactly.

## First coefficient and error

Let \(\langle f\rangle=\int_0^1f(e^{2\pi is})\,ds\). Equations (1) and (11) imply

$$
\frac{J_\delta}{2\pi i}
=1-\left\langle\frac{kr}{1+r}\right\rangle,
\qquad \langle r_0\rangle=b.
\tag{13}
$$

Writing \(r/(1+r)=r-r^2/(1+r)\) bounds the difference from \(b\) without discarding any term:

$$
\begin{aligned}
\left|
\left\langle\frac{kr}{1+r}\right\rangle-b
\right|
&\le
\|r-r_0\|_\infty
+\frac{\|r\|_\infty^2}{1-\|r\|_\infty}
+\frac{\|k-1\|_\infty\|r\|_\infty}{1-\|r\|_\infty}\\
&<13\epsilon^2.
\end{aligned}
\tag{14}
$$

Combining (2), (13), and (14) proves

$$
\boxed{
\left|J_\delta-2\pi i(1-b)\right|
\le26\pi\epsilon^2<4.3\times10^{-4},
\qquad 0<\delta\le\beta/100.}
\tag{15}
$$

The leading correction is explicitly

$$
-2\pi ib
=-2\pi\epsilon^{1+\eta/2}
\cos(5\pi\eta/4)
+2\pi i\epsilon^{1+\eta/2}
\sin(5\pi\eta/4).
\tag{16}
$$

In particular, (15) implies the uniform sign

$$
\boxed{\operatorname{Re}J_\delta
\le-\frac95\pi\epsilon<0.}
\tag{17}
$$

At \(\delta=0\), the first correction in (16) is \(-2\pi\epsilon\), approximately \(-0.0143\). A formal second-order cancellation can sharpen that limiting expansion, but no such cancellation is needed for (15) or (17).

## Use in the activation derivative

For the activation expression

$$
H_*=\Lambda_T+i\pi(2q_*-1)-4\pi i+h(q_*)+J_\delta,
\qquad q_*=\frac25,
\tag{18}
$$

one may therefore replace \(J_\delta\) by the explicit \(2\pi i(1-b)\) with the certified error (15). The separate period \(\Lambda_T\), the source \(h(q_*)\), and the geometric use of this derivative are unchanged. This note does not infer a global physical packet bound from the sign of this one period.
