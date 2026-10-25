# Charge-conjugation window bound

Date: 2026-10-25. Batch 38. This independent route gives an exact coefficient upper bound for the charge-conjugation-twined SU($N$) index, through every integer rank. At the fixed interior charge $(24,24,24,0)$, that bound is strictly smaller than the prescribed gravitational entropy. This is a theorem about a different observable, not a counterexample to the ordinary signed-index question. It rules out replacing that observable by its charge-conjugation refinement while claiming that the local entropy is unchanged. The derivation awaits subsequent review.

The [entry](../ENTRY.md) and [specified question](../input/81-n4-sym-index-dressed-entropy.md) were read in full. No assumption on ordinary-index asymptotics is used. Charge conjugation is useful here because its odd powers have only an $O(N)$ adjoint character, while its even powers retain an $O(N^2)$ character.

## Exact twisted character

Let $C$ act on an adjoint matrix by $C(X)=-X^T$. This is the charge-conjugation symmetry commuting with the preserved supercharge; its action on the BPS letters and covariant derivatives is described in [Kim, Lee, Lee, and Song, Section 2.4](https://arxiv.org/html/2610.20340v1#S2.SS4). Define the separate index and its coefficients by

$$
\mathcal I_N^C(z)=\operatorname{Tr}_{\mathrm{BPS}}(-1)^F C z^a
=\sum_{a\in\mathbb Z^4}c_N^C(a)z^a.
\tag{1}
$$

The eigenvalues of $C$ on gauge-invariant states are $\pm1$, so $c_N^C(a)$ are signed integers. With the same chamber and letter function as in the input, the gauge-projected free-letter formula is

$$
\mathcal I_N^C(z)
=\int_{SU(N)}dU\,
\exp\left[\sum_{m\ge1}\frac{f(z^m)}m
\operatorname{Tr}_{\mathrm{adj}}T_U^m\right],
\qquad T_U=\operatorname{Ad}_U C.
\tag{2}
$$

Equation (2) follows by inserting $C$ in the gauge projection and applying the bosonic and fermionic determinant identities. All derivative modes and the equation-of-motion subtraction remain in $f$. In particular, no positivity of the ordinary coefficients is assumed.

Put $V=U\overline U$. Direct composition gives

$$
T_U(X)=-UX^TU^{-1},\qquad T_U^2=\operatorname{Ad}_V.
$$

For matrices $A,B$, the linear map $X\mapsto AX^TB$ on $\operatorname{End}(\mathbb C^N)$ has trace $\operatorname{Tr}(AB^T)$. Also

$$
U(V^T)U^{-1}=V^{-1}.
$$

Consequently, for every $k\ge0$,

$$
\begin{aligned}
\operatorname{Tr}_{\mathrm{adj}}T_U^{2k}
&=\operatorname{Tr}V^k\operatorname{Tr}V^{-k}-1,
&&k\ge1,\\
\operatorname{Tr}_{\mathrm{adj}}T_U^{2k+1}
&=1-\operatorname{Tr}V^{2k+1}.
\end{aligned}
\tag{3}
$$

For the odd formula, $T_U^{2k+1}(X)=-V^kUX^TU^{-1}V^{-k}$ has full matrix-space trace $-\operatorname{Tr}V^{2k+1}$. The identity matrix has eigenvalue $-1$, so removing it adds one. For the even formula, removing the identity subtracts one. Since $V$ and $T_U$ are unitary,

$$
\boxed{
\left|\operatorname{Tr}_{\mathrm{adj}}T_U^{2k}\right|\le N^2-1,
\qquad
\left|\operatorname{Tr}_{\mathrm{adj}}T_U^{2k+1}\right|\le N+1.
}
\tag{4}
$$

The second bound holds for every integer $N\ge2$; there is no even-rank restriction or asymptotic replacement of the Haar measure.

## Complete coefficient bound

Write $z=(x_1,x_2,x_3,p)$, $q=x_1x_2x_3/p$, and let $\beta\in K$ be a strict physical radius vector:

$$
|x_i|=e^{-\beta_i},\qquad |p|=e^{-\beta_4},\qquad
|q|=e^{-(\beta_1+\beta_2+\beta_3-\beta_4)}.
$$

The exact algebraic decomposition

$$
f=\frac{x_1+x_2+x_3-x_1x_2-x_1x_3-x_2x_3}{(1-p)(1-q)}
-\frac p{1-p}-\frac q{1-q}
\tag{5}
$$

gives a positive coefficientwise majorant $f_{\rm abs}$ by replacing the minus signs by plus signs. Set

$$
\begin{aligned}
f_{\rm abs}(X,P,Q)
&=\frac{\sum_iX_i+\sum_{i<j}X_iX_j}{(1-P)(1-Q)}
+\frac P{1-P}+\frac Q{1-Q},\\
\mathcal A(\beta)
&=\sum_{m\ge1}\frac1m
f_{\rm abs}(e^{-m\beta_1},e^{-m\beta_2},e^{-m\beta_3},
e^{-m\beta_4},e^{-m(\beta_1+\beta_2+\beta_3-\beta_4)}).
\end{aligned}
\tag{6}
$$

In the second line, the first three arguments form $X$. This converges at every $\beta\in K$. Uniformly over all external phases, $|f(z^m)|$ is bounded by the corresponding positive summand. Equations (2) and (4), followed by the triangle inequality for the normalized Haar integral, therefore give

$$
\boxed{
|\mathcal I_N^C(e^{-\beta+i\theta})|
\le\exp\left[
\frac{N^2-1}{2}\mathcal A(2\beta)
+(N+1)\left(\mathcal A(\beta)-\frac12\mathcal A(2\beta)\right)
\right].
}
\tag{7}
$$

The identity separating even and odd modes is exact. The $O(N)$ term in (7) depends on the fixed strict radius, which is sufficient for taking $N\to\infty$ first.

Define $L^C_{N,\epsilon}(\alpha)$ and $s^C_+(\alpha)$ by replacing $c_N$ with $c_N^C$ in the input's window definitions. Cauchy coefficient extraction in all four fugacities gives

$$
|c_N^C(a)|\le e^{\beta\cdot a}
\exp\left[
\frac{N^2-1}{2}\mathcal A(2\beta)
+(N+1)\left(\mathcal A(\beta)-\frac12\mathcal A(2\beta)\right)
\right].
\tag{8}
$$

A fixed window contains $O(N^8)$ coefficients, and its linear cost differs from $\beta\cdot\alpha$ by at most $\epsilon\|\beta\|_1$. Thus, for every $\alpha$ in the physical cone,

$$
\boxed{
s^C_+(\alpha)
\le\inf_{\beta\in K}\left[\beta\cdot\alpha+\frac12\mathcal A(2\beta)\right]
=\frac12U_{\rm abs}(\alpha),
\qquad
U_{\rm abs}(\alpha):=\inf_{\gamma\in K}
\left[\gamma\cdot\alpha+\mathcal A(\gamma)\right].
}
\tag{9}
$$

The substitution $\gamma=2\beta$ proves the final equality because $K$ is a cone. Every expression inside the infimum is nonnegative on the physical cone, so the added one in $L^C$ does not change the upper bound. Equations (7)–(9) hold along all integer ranks, before taking the shrinking-window limit.

## Fixed interior separation

Use the physical radius $\beta=\tau(2,2,2,3)$ and write $\mathcal A(\tau)$ for its value. At these radii,

$$
\mathcal A(\tau)=\sum_{m\ge1}\frac1m
\left[
\frac{3e^{-2m\tau}+3e^{-4m\tau}}{(1-e^{-3m\tau})^2}
+\frac{2}{e^{3m\tau}-1}
\right].
\tag{10}
$$

For every $s>0$,

$$
\frac{3e^{-2s}+3e^{-4s}}{(1-e^{-3s})^2}
=\frac{3\cosh s}{2\sinh^2(3s/2)}
\le\frac{2}{3s^2},
\qquad
\frac{2}{e^{3s}-1}\le\frac{2}{3s}.
\tag{11}
$$

For completeness, the first inequality is equivalent to
$\cosh(3s)-1\ge(9/2)s^2\cosh s$. Comparing coefficients of $s^{2n}$ reduces it to
$2\cdot3^{2n-2}\ge(2n)(2n-1)$ for every $n\ge1$. There is equality at $n=1$, the inequality holds at $n=2$, and the ratio of successive left sides is nine while the corresponding right-side ratio is less than nine. Hence

$$
\boxed{\mathcal A(\tau)
\le\frac{2\zeta(3)}{3\tau^2}+\frac{\pi^2}{9\tau}.}
\tag{12}
$$

Take the fixed interior point

$$
\alpha_*=(24,24,24,0)
$$

and choose $\tau=1/9$ in (9). Its physical grading is $144$, so (12) gives the explicit all-rank window bound

$$
\boxed{
s^C_+(\alpha_*)
\le16+\frac{27\zeta(3)+\pi^2}{4}
=26.5812851965\ldots.
}
\tag{13}
$$

The exact equal-charge comparison in [the geometric entropy bound](entropy-bound.md#fixed-physical-grading), with its parameter $z=4$, gives

$$
\boxed{
\widehat s_{\rm dress}(\alpha_*)
=\frac{3\pi\sqrt{39}}2
=29.4288597501\ldots.
}
\tag{14}
$$

The strict comparison needs no numerical certification: $\zeta(3)<5/4$ and $\pi^2<10$ put (13) below $431/16<27$, while $\pi>3$ and $\sqrt{39}>6$ put (14) above $27$. Therefore

$$
\boxed{s^C_+(\alpha_*)<\widehat s_{\rm dress}(\alpha_*).}
\tag{15}
$$

This is a genuine separation at one fixed interior charge for the twined observable, with the same order of limits as in the research question. It is not a finite-rank discrepancy, a normalized-coefficient statement, or an isolated zero.

## Large-charge consequence

Dominated convergence in (10) also gives

$$
\mathcal A(\tau)=\frac{2\zeta(3)}{3\tau^2}+o(\tau^{-2}).
$$

If $J=6a$ and $a\to\infty$ after defining the window rates, optimization on this one-parameter radius family gives

$$
s^C_+(a,a,a,0)
\le3\left(\frac{\zeta(3)}{48}\right)^{1/3}J^{2/3}
+o(J^{2/3}).
\tag{16}
$$

The fixed gravitational answer has leading term $\pi J^{2/3}/(2\,3^{1/6})$. Thus the ratio of the upper coefficient in (16) to the gravitational coefficient is

$$
\left(\frac{9\sqrt3\,\zeta(3)}{2\pi^3}\right)^{1/3}
=0.6710417117\ldots<1.
\tag{17}
$$

Only the strict finite benchmark (15) is needed for the route decision.

## Consequence for the ordinary index

Let $c_{N,+}(a)$ and $c_{N,-}(a)$ be the ordinary signed indices restricted to the two charge-conjugation eigenspaces. Then

$$
c_N=c_{N,+}+c_{N,-},\qquad
c_N^C=c_{N,+}-c_{N,-}.
\tag{18}
$$

There is no inequality bounding $|c_N|$ from below by $|c_N^C|$. If the original proposition holds at $\alpha_*$, (15) and the triangle inequality show that both $C$-eigenspace signed window sums have the same $N^2$ exponent as the ordinary index, while their difference has a strictly smaller upper exponent. Explicitly, for a fixed window and $A=\sum|c_N|$, $B=\sum|c_N^C|$,

$$
\frac{A-B}{2}\le\sum|c_{N,\pm}|\le\frac{A+B}{2}.
\tag{19}
$$

Thus a charge-conjugation decomposition does not remove the central signed-cancellation problem. The recent cohomological use of charge conjugation motivates examining this observable, but its proposed parity properties concern additional gradings and sectors; no contradiction with those claims is asserted here. The completed result is the exact twisted-adjoint formula, the all-integer coefficient-window bound, and the strict separate-observable comparison (15).
