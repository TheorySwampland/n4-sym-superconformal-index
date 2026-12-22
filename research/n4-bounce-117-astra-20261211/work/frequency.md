# One finite real-frequency integral for the continued value

## A pointwise equivalence

Take $g_N(z)=z^{-6}H_N(z)$ and the positive spectral representation in [the time-axis argument](midpoint.md#space-time-input), after the ordinary thermal flat limit. Suppress $N$ in functions. Put
$$
p(z)=\int_{\omega>0}e^{-z\omega}\,d\mu(\omega),\qquad
g(z)=D_{\rm time}+p(z)+p(1-z)
$$
on $0<\Re z<1$. The constant includes all static weight. No momentum integration beyond that already present in the *local* temporal spectral measure is to be performed. The idea of a finite interval of frequencies is shared with the [current calculation for #116][current]. We need control of the value itself at finite rank here, including the truncation error across ranks.

For a nonnegative parameter $\omega$, take a Poisson variable of mean $3\omega/5$ and form the sum $S_\omega$ of that many independent positive integers with probabilities $\Pr(J=j)=2^{-j}$ for $j\ge1$. Take all draws independent. This auxiliary probability law defines a deterministic, nonnegative weight
$$
W_L(\omega)=e^{\omega/2}\Pr(S_\omega\le L)
$$
for integers $L\ge1$. Define
$$
T_{N,L}=D_{\rm time}+
\int_{0<\omega\le44L}
\left[
 e^{-i\omega/2}W_L(\omega)
 + e^{-(3-i)\omega/2}
\right]d\mu(\omega).
\tag{1}
$$
Write $B_N=1+M_N(49/50)$, with $M$ exactly the signed partial sum supremum of [#117](../input/problem.md). Then
$$
\boxed{\displaystyle
 \left|H_N^\gamma(z_b)-\frac i8 T_{N,L}\right|
 \le C B_N (20/21)^L .}
\tag{2}
$$
There is an absolute $C$. The use of $M_N$ here is logarithmic in the required interval length. In particular, choose **any** integers $L_N\ge1$ with
$$
 L_N\ge\frac{\log B_N}{\log(21/20)} .
\tag{3}
$$
Then the original upper growth exponent, finite or infinite, equals
$$
\limsup_N\frac{\log(1+|T_{N,L_N}|)}{\log c_N}.
$$
There is no separate bound to assume on $D_{\rm time}$, on the midpoint, or on an absolute OPE sum. If one establishes just $\log B_N=O(c_N^p)$, every $L_N=\lceil c_N^{p+\epsilon}\rceil$ with fixed $\epsilon>0$ suffices eventually. Neither this estimate on $\log B_N$ nor a polynomial bound on $T$ for the required lengths is presumed. The convergence as $L\to\infty$ at fixed $N$ alone does not give a uniform choice of $L_N$ by a power of $c_N$.

## Proof

The function $p$ is analytic on $\Re z>0$, by the physical strip and spectral positivity. On the positive-imaginary half of $|z|<1$ it continues as $z^{-6}H(z)-D_{\rm time}-p(1-z)$ with the radial logarithm on that half. This follows by gluing on the intersection, and agrees with the specified upper arc. In particular one of the two KMS terms has its ordinary Laplace integral even at $z_b$. No divergent integral has been analytically continued under the integral sign.

Use the disk
$$
z(w)=\tfrac1{10}+\tfrac i2-\frac{3w}{10(1-w/2)},\qquad
R=21/20 .
\tag{4}
$$
Its center of expansion is physical, $z(1)=z_b$, and for $|w|\le R$ one has $\Im z>1/16$, $|z|<24/25$. Indeed the image disk has center $1/10+i/2-3R^2/[20(1-R^2/4)]$ and radius $3R/[10(1-R^2/4)]$. On it, real-radius partial summation at $49/50$ gives $|H(z)|\le C B_N$, using the bounded argument and fixed radial gap. Positivity gives $|p(1-z)|+D_{\rm time}\le g(1/100)\le C B_N$. Thus $p(z(w))$ is bounded by $C B_N$ on the disk. Cauchy's estimate at $R$ gives a Taylor error at $w=1$ at most $C B_N R^{-L}$ through order $L$.

Termwise integration for Taylor coefficients is justified in a neighborhood of zero in $w$ by positive real Laplace width. Now
$$
\begin{aligned}
\mathbb E w^{S_\omega}
 &=\exp\left[\frac{3\omega}5\left(\frac{w}{2-w}-1\right)\right],\\
e^{-z(w)\omega}
 &=e^{-i\omega/2}e^{\omega/2}\mathbb E w^{S_\omega}.
\end{aligned}
$$
Summing the first $L+1$ coefficients gives exactly the first integrand of (1). This manipulation always has a finite Taylor cutoff. It does not use convergence of the positive spectral integral at negative real part.

For the omitted frequencies, nonnegativity of the coefficients gives
$$
0\le W_L(\omega)\le 8^L e^{-3\omega/50}
$$
by evaluating the generating function at $w=1/8$. Hence
$$
\int_{\omega>44L} W_L\,d\mu
\le e^{(\log 8-11/5)L}\,p(1/100)
\le C B_N R^{-L}.
$$
The other term has even smaller tail. Together with $z_b^6=i/8$ this proves (2). Conversely for $0<\omega\le L/4$, using $w=3/2$ in the generating function gives
$$
0\le 1-e^{-\omega/2}W_L(\omega)
\le e^{-(\log(3/2)-3/10)L}.
$$
Thus a real-frequency interval of length proportional to $L$ actually has the full backward exponential weight to small relative error. Pointwise relative accuracy there would not by itself control the signed integral.

## Substituting a projected bound in the error

One can remove from the error estimate the contribution of exact even dimensions above six. Keep the small-time positive test $\mathcal B$ and half-circle test $\mathcal J_r$ from [the strip note](strip.md), with $r<1/2$ and the support of the commutator test inside $(-r,r)$. Put
$$
\Lambda_N(b)=
\sup_{L'\ge0}
\left|\sum_{0<E\le L'}a_{E,N} b^E(e^{i\pi E}-1)\right|,\qquad b=49/50 .
$$
Then (2) and (3) also hold using
$$
 B_N'=1+|\mathcal J_r|+\mathcal B+\Lambda_N(b)
\tag{5}
$$
in place of $B_N$, with fixed test-dependent $C$. There is no hypothesis that the full exterior state belongs to a Hilbert space. Partial summation on the two original real series implies finiteness of $\Lambda_N(b)$ at each rank by first working at a radius above $b$.

To see the disk bound, $p(1-z)$ and $D_{\rm time}$ are bounded by $C(|\mathcal J_r|+\mathcal B)$ there using [strip (1), (3)](strip.md) on the real axis. At $\Re z>0$, integrating the physical second-derivative estimate twice on a segment from $1/2$ gives $|g(z)|\le C(|\mathcal J_r|+\mathcal B)|\Re z|^{-13}$. For $\Re z<0$ the same applies to $g(-z)$, while $z^6(g(z)-g(-z))$ is bounded by $C\Lambda_N(b)$ by partial summation at $b$. Both estimates hold on a fixed small neighborhood of the image disk in (4), inside $\Im z>0$, $|z|<b$. Apply the sub-mean inequality to $\log|g|$ on a small fixed circle about each point of the image disk. The average of $\log|\Re z+\eta\cos\theta|$ is at least $\log(\eta/2)$ at radius $\eta$, by the quadratic factorization on the unit circle. This removes the seam loss and proves the claimed bound. The frequency tail uses the same real-point estimate. Only the rank-independent constant changes.

The vacuum moment further bounds $\Lambda_N(b)$ by $C/\sqrt{c_N}$ times the square root of
$$
\sum_{E\notin2\mathbb Z}
 (1+E)^{14} b^{2E}\frac{|a_{E,N}|^2}{q_{E,N}},
$$
whenever finite, omitting zero weights. This last step loses signed cancellations and is optional. With $D_0=0$ and [spatial transfer](midpoint.md) the $\mathcal J_r$ term in (5) may also be omitted.

[current]: https://github.com/TheorySwampland/n4-sym-superconformal-index/blob/711abc6e9b26d050af23c197563142a3692b24b7/research/n4-bounce-116-astra-20261211/work/window.md

## Size of the positive weight for the actual probe

For every finite rank, removing the phase in the first term of (1) costs an explicitly computable exponential as $L\to\infty$,
$$
\boxed{\displaystyle
\int_{0<\omega\le44L} W_L(\omega)\,d\mu(\omega)
 = (7/2)^L
 \left[\frac75(60/7)^6\binom{L+5}{5}
       + O(B_N(1+L)^4)\right].}
\tag{6}
$$
Here take the original $B_N$. There is no rank-uniform onset claim, since the error itself contains $B_N$. This estimate only assumes that the lowest nonidentity thermal power is at least one as in a unitary four-dimensional theory.

Indeed before the frequency cutoff the integral is the coefficient of $w^L$ in
$$
\frac{p(s(w))}{1-w},\qquad
s(w)=\frac{1-(7/2)w}{10(1-w/2)} .
$$
For $|w|<2/7$ the real part of $s$ is strictly positive. Near the closed disk, within it, $|s|\le 7/30$. The KMS formula and real partial summation using $E\ge1$ show that $p(s)=s^{-6}+O(B_N|s|^{-5})$. Thus after subtracting $\frac75(60/7)^6(1-(7/2)w)^{-6}$ the remainder is bounded by $C B_N|1-(7/2)w|^{-5}$. On the circle of radius $(2/7)L/(L+1)$ the mean of this last inverse power is $O((1+L)^4)$. Cauchy's formula, followed by the tail bound above, gives (6).

Consequently the numerator in (1) contains cancellations of exponential relative size at each fixed theory even when the answer remains bounded. A pointwise estimate that ignores the frequency phase would lose them. The positive leading coefficient in (6) is fixed by the unit vacuum normalization of the actual scalar. The rate at which the cancellations set in across the specified SYM sequence is still open.
