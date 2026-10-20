# Boundary occupation denominator exchange

A complete normalized occupation block admits a joint thermal–Hall coefficient bound with universal exponential base two. The signed activity factor exchanges an occupation denominator with a scalar-bath denominator at the same thermal exponent. After the exchange there is exactly one denominator at each positive thermal exponent, so the bound uses the unrestricted partition factor only once. This result applies to the specified block; it does not yet bound the full interacting current expansion. The derivation awaits independent review.

## Normalized occupation block

Use the native gap oscillator from [the boundary-commutator formula](ward-hall-native-boundary-commutator.md):

$$
b|n\rangle=\sqrt{1-h^n}\,|n-1\rangle,
\qquad
b^\dagger|n\rangle=\sqrt{1-h^{n+1}}\,|n+1\rangle.
\tag{1}
$$

For $a\ge0$, its normalized geometric occupation trace is

$$
\begin{aligned}
M_a(h,v)
&=(1-v)\operatorname{Tr}\!\left(v^n b^a(b^\dagger)^a\right)\\
&=(1-v)\sum_{n\ge0}v^n(h^{n+1};h)_a
=\frac{(h;h)_a}{(vh;h)_a}.
\end{aligned}
\tag{2}
$$

Indeed, $(h^{n+1};h)_a=(h;h)_a{n+a\brack a}_h$, and the generating function of this Gaussian binomial coefficient is $(v;h)_{a+1}^{-1}$. Reversing the order of the oscillator powers multiplies (2) by $v^a$:

$$
(1-v)\operatorname{Tr}\!\left(v^n(b^\dagger)^ab^a\right)
=v^aM_a(h,v).
\tag{3}
$$

In rank $N\ge2$, the gap adjacent to the bottom shift has occupation weight $v=u^{N-1}$. Retain the complete scalar bath

$$
W_N(h,u)=\frac{1}{(u;u)_N(u^Nh;h)_\infty},
\qquad
\mathcal Z(H)=\frac1{(H;H)_\infty}.
\tag{4}
$$

The block estimated here is precisely

$$
\boxed{
B_{N,a}(h,u)
=W_N(h,u)\,
\frac{(1-u)^a}{a!(1-h)^{2a}}\,
M_a(h,u^{N-1})
=
W_N(h,u)\,
\frac{(1-u)^a(h;h)_a}
{a!(1-h)^{2a}(u^{N-1}h;h)_a}.
}
\tag{5}
$$

The activity normalization $1/a!$ in (5) is retained throughout the proof. Equation (5) defines a local block, rather than asserting that the complete degree-$a$ native current trace consists of this block alone.

## Exact denominator exchange

Set $x=u^N$ and $y=u^{N-1}$, so that $x=uy$. At every positive thermal exponent $j$,

$$
1-u=(1-xh^j)-u(1-yh^j).
\tag{6}
$$

Apply (6) independently at $j=1,\ldots,a$ before taking coefficient norms. It gives

$$
\boxed{
\begin{aligned}
&\frac{(1-u)^a}
{(xh;h)_\infty(yh;h)_a}\\
&\quad=
\sum_{S\subseteq\{1,\ldots,a\}}
\frac{(-u)^{|S|}}
{\displaystyle
\prod_{j\in S}(1-xh^j)
\prod_{\substack{1\le j\le a\\j\notin S}}(1-yh^j)
\prod_{j>a}(1-xh^j)}.
\end{aligned}
}
\tag{7}
$$

For $j\notin S$, the first summand of (6) cancels the bath denominator $1-xh^j$, leaving the occupation denominator. For $j\in S$, the second summand cancels the occupation denominator and leaves the bath denominator. Thus every summand in (7) contains exactly one denominator at each positive thermal exponent. The factor $(u;u)_N^{-1}$ from (4) is unchanged.

## Joint coefficient estimate

For a Taylor series $F(h,u)=\sum_{m,n\ge0}F_{m,n}h^mu^n$, write

$$
\|F\|_{H,U}
=\sum_{m,n\ge0}|F_{m,n}|H^mU^n,
\qquad
0\le H,U<1,
\qquad
\delta=1-H.
\tag{8}
$$

Each reciprocal denominator in (7) has nonnegative Taylor coefficients. Since its thermal exponent is $j$ and its Hall exponent is positive, its norm is at most $(1-H^j)^{-1}$. Therefore (7) implies

$$
\left\|
\frac{(1-u)^a}
{(xh;h)_\infty(yh;h)_a}
\right\|_{H,U}
\le
\sum_{S\subseteq\{1,\ldots,a\}}U^{|S|}
\prod_{j\ge1}\frac1{1-H^j}
=(1+U)^a\mathcal Z(H).
\tag{9}
$$

The remaining thermal numerator is a positive Gaussian factorial:

$$
\frac{(h;h)_a}{(1-h)^{2a}}
=\frac{[a]_h!}{(1-h)^a},
\qquad
[a]_h!=\prod_{j=1}^a(1+h+\cdots+h^{j-1}),
\qquad
\|[a]_h!\|_H\le a!.
\tag{10}
$$

Combining (5), (9), and (10) proves

$$
\boxed{
\|B_{N,a}\|_{H,U}
\le
\frac{(1+U)^a}{(U;U)_N}\,
\delta^{-a}\mathcal Z(H)
\le
\frac{2^a}{(U;U)_\infty}\,
\delta^{-a}\mathcal Z(H).
}
\tag{11}
$$

This is uniform in $N\ge2$, $a\ge0$, and the strict radii, with universal source-degree base two. It is a joint Taylor-coefficient bound, not only a pointwise bound at positive real parameters. The empty block $a=0$ is included: $B_{N,0}=W_N$. Multiplication by any monomial $h^\alpha u^\beta$ with $\alpha,\beta\ge0$ preserves the last bound; in particular, (3) satisfies it as well.

## Remaining interacting block problem

The [pyramid current expansion](ward-hall-pyramid-current.md) produces local oscillator words, but a product involving several gap sites generally yields more than one occupation denominator at the same thermal exponent. The exact exchange (7) does not by itself handle those collisions.

Even contiguous Hall exponents require further grouping. For three denominators at a common thermal variable $t$,

$$
D_i=1-u^{b+i}t,\qquad i=0,1,2,
$$

one has the exact partial-fraction identity

$$
\frac{(1-u)^2}{D_0D_1D_2}
=
\frac1{1+u}\frac1{D_0}
-\frac{u}{D_1}
+\frac{u^3}{1+u}\frac1{D_2}.
\tag{12}
$$

Taking separate norms in (12) introduces the Hall factor $(1-U)^{-1}$ through $(1+u)^{-1}$. Repeating that argument independently at many thermal exponents would give a source-degree cost depending on $U$, which (11) avoids for a single occupation block.

To extend (11) to the complete Schur source, one still needs a grouped expansion that controls these coincident occupation denominators, the oscillator-word coefficients, and the original cycle centralizer together. No estimate for that complete interacting expression follows from the present block lemma.
