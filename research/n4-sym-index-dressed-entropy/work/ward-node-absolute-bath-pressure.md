# Absolute bath pressure near a sixth root

Date: 2026-10-20. The total variation of the actual complex node bath has quadratic native-rank pressure at strict parameter values. Along \(q=u=R e^{i\pi/3}\), a concrete six-cluster trial measure gives a pressure lower bound growing as \(\frac1{24}\log(1/(1-R))\) when \(R\uparrow1\). Thus the isolated absolute-Haar step in the damped Weyl argument cannot give any universal critical source base on all strict parameter bidisks. The signed unmarked integral nevertheless stays bounded in \(N\) at every fixed \(R<1\). This is an obstruction to that absolute-value method, not a lower bound for the signed source or the physical pressure. The derivation awaits independent review.

## Bath and total variation

For \(|q|,|u|<1\), write

\[
W_N(U;q,u)
=\exp\!\left[
\sum_{m\ge1}
\frac{f_m}{m}|\operatorname{Tr}U^m|^2
\right],
\qquad
f_m=q^m+u^m-(qu)^m,
\tag{1}
\]

and define

\[
T_N(q,u)=\mathbb E_{U(N)}|W_N(U;q,u)|.
\tag{2}
\]

The Haar measure has total mass one. Put
\[
M_m=1-f_m=(1-q^m)(1-u^m).
\]

For a smooth strictly positive probability density \(\mu\) on the unit circle, let
\(\mu_m=\int e^{im\theta}\,d\mu(\theta)\). Then

\[
\boxed{
\liminf_{N\to\infty}\frac1{N^2}\log T_N(q,u)
\ge
\mathcal E_{q,u}(\mu)
:=-\sum_{m\ge1}\frac{\Re M_m}{m}|\mu_m|^2.
}
\tag{3}
\]

Here it is enough to use smooth densities with exponentially decaying Fourier coefficients, as below.

A direct proof uses the Weyl integration formula. Choose the \(N\) eigenangles at the quantiles of \(\mu\), and integrate over intervals of width \(N^{-3}\) around those angles. Since the density is bounded above and below, the quantile spacing is comparable to \(N^{-1}\). The logarithm of the integration volume and the normalization \(N!(2\pi)^N\) contribute \(O(N\log N)=o(N^2)\). The normalized logarithm of the squared Vandermonde converges to

\[
\iint\log|e^{i\theta}-e^{i\phi}|\,
d\mu(\theta)d\mu(\phi)
=-\sum_{m\ge1}\frac{|\mu_m|^2}{m}.
\tag{4}
\]

The logarithmic diagonal singularity contributes only \(O(N\log N)\) to the quantile discretization error. The bath potential is continuous at fixed strict \(q,u\), since its Fourier coefficients are absolutely summable. Its normalized logarithm converges to \(\sum_m\Re f_m|\mu_m|^2/m\), uniformly on the chosen intervals. Adding this limit to (4) proves (3).

Already a one-mode trial density gives positive pressure whenever one \(\Re M_m\) is negative. The next trial gives the stronger unbounded-radius obstruction.

## Six-cluster trial

Set

\[
q=u=R\zeta,\qquad
\zeta=e^{i\pi/3},\qquad 0<R<1.
\tag{5}
\]

Let \(P_R\) be the Poisson probability density on the circle, whose \(m\)-th Fourier coefficient is \(R^{|m|}\). At the six angles \(\theta_j=j\pi/3\), use the nonnegative weights

\[
p_j=\frac{1+\cos\theta_j}{6},
\qquad 0\le j\le5.
\tag{6}
\]

They sum to one. Define the smooth strictly positive probability density

\[
\mu_R=\sum_{j=0}^5p_jP_R(\,\cdot-\theta_j).
\tag{7}
\]

Its positive Fourier coefficients are

\[
(\mu_R)_m=
\begin{cases}
R^m,&m\equiv0\pmod6,\\
\tfrac12R^m,&m\equiv1,5\pmod6,\\
0,&m\equiv2,3,4\pmod6.
\end{cases}
\tag{8}
\]

For the nonzero residue classes in (8),

\[
\Re M_m=
\begin{cases}
(1-R^m)^2,&m\equiv0\pmod6,\\
1-R^m-\tfrac12R^{2m},&m\equiv1,5\pmod6.
\end{cases}
\tag{9}
\]

Consequently the trial energy is exactly

\[
\begin{aligned}
\mathcal E(R)
={}&-\sum_{\substack{m\ge1\\6\mid m}}
\frac{R^{2m}-2R^{3m}+R^{4m}}m\\
&+\frac14
\sum_{\substack{m\ge1\\m\equiv1,5\ (6)}}
\frac{-R^{2m}+R^{3m}+\tfrac12R^{4m}}m.
\end{aligned}
\tag{10}
\]

Define the explicit scalar function

\[
A(x)=
\sum_{\substack{m\ge1\\m\equiv1,5\ (6)}}\frac{x^m}{m}
=\frac12\log\frac{1+x}{1-x}
-\frac16\log\frac{1+x^3}{1-x^3}.
\tag{11}
\]

The first equality selects the odd integers that are not divisible by three. Summing the two terms of (10) gives

\[
\boxed{
\mathcal E(R)
=\frac16\log
\frac{(1-R^{12})(1-R^{24})}{(1-R^{18})^2}
+\frac14\left[-A(R^2)+A(R^3)+\frac12A(R^4)\right].
}
\tag{12}
\]

Every expression in (12) is finite at fixed \(R<1\). As \(x\uparrow1\),

\[
A(x)=
\frac13\log\frac1{1-x}
+\frac13\log2+\frac16\log3+o(1).
\tag{13}
\]

Substitution into (12) proves

\[
\boxed{
\mathcal E(R)
=
\frac1{24}\log\frac1{1-R}
+\frac{13}{24}\log2-\frac{19}{48}\log3+o(1),
\qquad R\uparrow1.
}
\tag{14}
\]

In particular, \(\mathcal E(R)\to+\infty\). Equations (3) and (14) imply

\[
\boxed{
\liminf_{N\to\infty}\frac1{N^2}
\log T_N(R\zeta,R\zeta)
\ge\mathcal E(R),
}
\tag{15}
\]

with an explicit lower bound unbounded over strict radii. The order of limits is important: \(R<1\) is fixed while \(N\to\infty\), and only the resulting lower bound is then examined as \(R\uparrow1\).

## Signed cancellation

The signed unmarked integral is
\[
Z_N(q,u)=\mathbb E_{U(N)}W_N(U;q,u).
\]
The exact empty-source grand identity from [the node source recursion](ward-node-source-recursion.md) is

\[
\sum_{N\ge0}\xi^NZ_N(q,u)
=\frac1{(\xi;q)_\infty(\xi u;u)_\infty}.
\tag{16}
\]

At \(|q|,|u|\le R<1\), coefficient majorization gives

\[
\begin{aligned}
|Z_N(q,u)|
&\le
[\xi^N]\frac1{(\xi;R)_\infty(\xi R;R)_\infty}\\
&\le\frac1{(R;R)_\infty^2}.
\end{aligned}
\tag{17}
\]

For the last inequality, split off the factor \((1-\xi)^{-1}\). Its degree-\(N\) coefficient is a partial sum of the nonnegative coefficients of
\(\prod_{j\ge1}(1-\xi R^j)^{-2}\), bounded by the value of that product at \(\xi=1\).

Thus the positive quadratic pressure in (15) is eliminated by complex cancellation even before source insertions are considered. It cannot be transferred to the signed source.

## Consequence for the Weyl method

In [the damped Weyl bound](ward-node-damped-weyl-bound.md), the full source is first kept intact, damped in source degree, and then bounded by an integral of the pointwise operator norm against \(|W_N|\). The one-mode source norm has exponent

\[
\frac{|\sigma|^2+|\tau|^2-2v\Re(\sigma\tau)}
{2(1-v^2)}
\ge0,
\qquad 0<v<1.
\tag{18}
\]

Indeed,
\(2|\sigma\tau|\le|\sigma|^2+|\tau|^2\).
Hence the pointwise damped source norm is at least one. That positive norm integral is therefore at least \(T_N(q,u)\), independently of the damping choice.

Fix any finite proposed universal base \(L>1\). By (14), one can choose a fixed strict \(R<1\) with \(\mathcal E(R)>\log L\). The positive norm integral then has growth exceeding \(L^{N^2}\), even before the coefficient-extraction factor is included. A prefactor with logarithm \(o(N^2)\) cannot absorb it. The same conclusion holds at any fixed critical ratio \(r/N^2>0\), by choosing \(R\) so that \(\mathcal E(R)>(r/N^2)\log L\).

Therefore the nonaccretive extension cannot be obtained by improving only the pointwise Weyl norm or its damping optimization while retaining an isolated absolute-Haar bath integral. A successful extension must preserve cancellation between the complex bath and the source or use a different correlated representation. No lower bound for the actual full source norm, no failure of a universal source base, and no conclusion about the physical entropy proposition follows from this method obstruction.
