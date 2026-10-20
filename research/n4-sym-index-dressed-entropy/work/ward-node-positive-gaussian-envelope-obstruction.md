# Positive Gaussian envelope obstruction for the correlated graph pair

The complete two-channel integrand can be regrouped so that all remaining bosonic creation and lowering operators lie outside a correlated pair of the maps $K_N=V_NG_N$. This identifies a precise limitation of estimating that pair only by its exact pointwise norms. If

$$
|q+u-qu|\ge1,
\tag{1}
$$

then no positive Gaussian realization of the required pairing makes the product of those two pointwise norm bounds integrable. This remains true under reciprocal rescaling of the factors and already follows from the first oscillator mode.

At $q=u=-Q$, condition (1) holds for $Q\ge\sqrt2-1$. Therefore this positive Gaussian envelope method cannot establish the desired arbitrary-radius full-source bound. This is an obstruction to that estimation method, not an obstruction to the full source itself. The derivation awaits independent review.

## Exact outer-bosonic regrouping

Use the notation and corrected triangular pairing of [the correlated scattering calculation](ward-node-correlated-scattering-gram.md). For each mode put $x=q^m$, $y=u^m$. The centered formal Gaussian pairing has

$$
\mathbb E(tw)=x,
\qquad
\mathbb E(zs)=y,
\qquad
\mathbb E(zw)=-xy,
\qquad
\mathbb E(ts)=0.
\tag{2}
$$

Write $A(t)=\sum_m t_ma_m$, $C(t)=\sum_m t_mc_m$, and let a superscript $\dagger$ on an expression with an independent argument denote the corresponding formal raising operator. Define

$$
T=t+z,
\qquad W=s+w.
\tag{3}
$$

The complete original source is the formal pairing of

$$
G_N^\sharp(s)e^{C^\dagger(w)}
\Gamma_N(R(T,W))e^{C(z)}G_N(t),
\tag{4}
$$

where

$$
G_N(t)=e^{C(t)}\Pi_Ne^{-A(t)},
\qquad
G_N^\sharp(s)=e^{-A^\dagger(s)}\Pi_Ne^{C^\dagger(s)}.
$$

The two elementary regroupings are

$$
\begin{aligned}
G_N^\sharp(s)e^{C^\dagger(w)}
&=e^{A^\dagger(w)}G_N^\sharp(W),\\
e^{C(z)}G_N(t)
&=G_N(T)e^{A(z)}.
\end{aligned}
\tag{5}
$$

They use only the commutation of the lowering operators among themselves and of the raising operators among themselves. The mixed graph identity is

$$
\Gamma_N(R(T,W))=V_N(\overline W)^\dagger V_N(T).
\tag{6}
$$

Since $G_N^\sharp(W)=G_N(\overline W)^\dagger$, equations (4)–(6) give the exact integrand

$$
\boxed{
 e^{A^\dagger(w)}
 K_N(\overline W)^\dagger K_N(T)
 e^{A(z)},
 \qquad K_N(T)=V_N(T)G_N(T).
}
\tag{7}
$$

The outer creation and lowering factors remain inside the same formal Gaussian pairing. In particular, their negative cross pairing in (2) has not been discarded.

The covariance of the two arguments of $K_N$ is

$$
\boxed{
\mathbb E(T_mW_m)
=c_m=q^m+u^m-(qu)^m.
}
\tag{8}
$$

The other relevant pairings are

$$
\mathbb E(T_mw_m)=q^m(1-u^m),
\qquad
\mathbb E(z_mW_m)=u^m(1-q^m),
\qquad
\mathbb E(z_mw_m)=-(qu)^m.
\tag{9}
$$

Thus (7) keeps the full virtual-alphabet covariance, both external bosonic factors, and their shared correlations.

## Positive Gaussian lemma

Let $T,W$ be arbitrary centered jointly complex Gaussian random variables defined on a positive probability space. They need not be circular, independent, or complex conjugates. Suppose

$$
\mathbb E(TW)=c.
$$

If $|c|\ge1$, then

$$
\boxed{
\mathbb E\exp\!\left(\frac{|T|^2+|W|^2}{2}\right)=\infty.
}
\tag{10}
$$

To prove this, put $\theta=\arg c$ and

$$
D=\frac{T+e^{i\theta}\overline W}{\sqrt2}.
$$

Cauchy–Schwarz and the arithmetic-geometric mean inequality give

$$
\begin{aligned}
\mathbb E|D|^2
&=\frac{\mathbb E|T|^2+\mathbb E|W|^2+2|c|}{2}\\
&\ge2|c|.
\end{aligned}
\tag{11}
$$

The real two-dimensional Gaussian vector $(\Re D,\Im D)$ therefore has a covariance eigenvalue at least $\mathbb E|D|^2/2\ge|c|$. A real Gaussian variable of variance $\sigma^2\ge1$ has divergent expectation of $e^{X^2/2}$. Hence

$$
\mathbb E e^{|D|^2/2}=\infty.
$$

Finally, $|D|^2\le|T|^2+|W|^2$, proving (10).

The statement is invariant under reciprocal balancing. For every $\alpha>0$, replace $T,W$ by $\sqrt\alpha T,W/\sqrt\alpha$. Their cross pairing is still $c$, so

$$
\mathbb E\exp\!\left(
\frac{\alpha|T|^2+\alpha^{-1}|W|^2}{2}
\right)=\infty
\qquad(|c|\ge1).
\tag{12}
$$

The weaker separate-square-integrability condition fails as well. Finiteness of both $\mathbb E e^{\alpha|T|^2}$ and $\mathbb E e^{\alpha^{-1}|W|^2}$ would require $\alpha\mathbb E|T|^2<1$ and $\alpha^{-1}\mathbb E|W|^2<1$, contradicting $|\mathbb E(TW)|\ge1$.

## Application to the exact graph norm

The established coherent graph norm is

$$
\|K_N(T)\|=
\exp\!\left(\frac12\sum_m|T_m|^2\right),
\tag{13}
$$

independently of $N$. Estimating the pair in (7) solely by the product of (13) gives the scalar envelope

$$
\|K_N(\overline W)\|\,\|K_N(T)\|
=
\exp\!\left(\frac12\sum_m(|T_m|^2+|W_m|^2)\right).
\tag{14}
$$

For any positive Gaussian realization of the formal pairings, the first-mode marginal has $\mathbb E(T_1W_1)=q+u-qu$. By (10), the expectation of (14) diverges whenever (1) holds. No assumption about the remaining modes is needed. In particular, neither changing the positive Gaussian realization nor balancing the row and column norms can make this envelope integrable on that parameter region.

At the negative real point $q=u=-Q$,

$$
|q+u-qu|=2Q+Q^2\ge1
\quad\Longleftrightarrow\quad
Q\ge\sqrt2-1.
\tag{15}
$$

More generally, on a bidisk with radii $Q,U$, the negative corner gives the obstruction whenever $Q+U+QU\ge1$.

## Scope of the limitation

A parameter Cauchy estimate does not remove this problem for the obstructed target radii. Every larger bidisk with $Q'>Q$, $U'>U$ also satisfies $Q'+U'+Q'U'>1$ when the target satisfies $Q+U+QU\ge1$. Consequently it still contains a negative corner where the same positive Gaussian envelope diverges.

The conclusion concerns only the full pointwise operator norm envelope (14), or its reciprocal balancing. It does not show divergence of the actual paired operator in (7), of any fixed source-degree block, or of the joint Taylor coefficient majorant. It does not rule out a complex contour representation, a coefficientwise cancellation involving the virtual alphabet (8), or a stronger bound using the wedge coefficients of $K_N$ together with the external factors. In particular, replacing (7) by (14) discards exactly the correlations that a successful full-source estimate may need.

The exact regrouping (7) therefore isolates the remaining task: control the correlated kernel $K_N(\overline W)^\dagger K_N(T)$ and the external negative pairing before taking an absolute Gaussian envelope. The pointwise graph norm alone cannot complete that step at arbitrary strict physical radii.
