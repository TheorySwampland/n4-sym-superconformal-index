# Native reference for the complete hook source

The complete hook constant term has an exact factorization into the native finite Macdonald density at parameters $(h,u)$ and an infinite virtual Cauchy bath. The product converges at every fixed rank on the natural source domain $H(1+Z)<1$. Two explicit calculations limit its reduction to one scalar bath: the absolute bath alphabet cannot be dominated by a subunit scalar uniformly as $Q\uparrow1$, and changing one geometric native reference does not give a scalar bath uniformly below one near the hook thermal boundary. These statements concern the specified reductions, not the complete signed trace. The derivation awaits independent review.

## Exact factorization

Use the complete hook generator of [ward-hook-resummation.md](ward-hook-resummation.md), with hook variable $z$, and put

$$
A_m=h^m\bigl(1-(-z)^m\bigr),\qquad
M_m=(1-q^m)(1-u^m),\qquad y=-hz.
$$

Here $y$ is a scalar letter: $p_m[y]=y^m=(-hz)^m$. A signed integer coefficient of an alphabet instead means signed multiplicity. Define the virtual alphabet $B$ by

$$
C=\frac{y}{1-h+y},\qquad B=q+(1-q)C,
\qquad
p_m[C]=\frac{y^m}{1-h^m+y^m}.
\tag{1}
$$

Direct subtraction gives the modewise identity

$$
\boxed{
1-\frac{M_m}{1-A_m}
=1-\frac{1-u^m}{1-h^m}
+\frac{1-u^m}{1-h^m}p_m[B].
}
\tag{2}
$$

Let $X=x_1+\cdots+x_N$, $X^{-1}=x_1^{-1}+\cdots+x_N^{-1}$, and define the normalized native constant-term functional

$$
\mathcal M_{N;h,u}[F]
=\frac{\operatorname{CT}_x F(X,X^{-1})\Delta_N(X;h,u)}
{\operatorname{CT}_x\Delta_N(X;h,u)},\qquad
\Delta_N=\prod_{i\ne j}\frac{(x_i/x_j;h)_\infty}{(ux_i/x_j;h)_\infty}.
$$

Combining the first two terms of (2) with Haar measure uses exactly the normalization in [ward-hall-thermal-source.md](ward-hall-thermal-source.md):

$$
Z_N(h,u)=\frac{(h;h)_\infty}{(u;u)_N(u^Nh;h)_\infty},\qquad Z_0=1.
$$

Consequently the entire finite-rank hook integral is

$$
\boxed{
I_N
:={\mathbb E}_{U(N)}\exp\left[\sum_{m\ge1}\frac1m
\left(1-\frac{M_m}{1-A_m}\right)p_m[X]p_m[X^{-1}]\right]
=Z_N\,\mathcal M_{N;h,u}
\left[\Omega\!\left[\frac{1-u}{1-h}BXX^{-1}\right]\right].
}
\tag{3}
$$

The rank-zero expression is one. In particular, with

$$
Z_A=\prod_{m\ge1}(1-A_m)^{-1},\qquad
G=\bigl((\xi;q)_\infty(\xi u;u)_\infty\bigr)^{-1},
$$

the full hook generator remains

$$
1+(1+z)\mathcal H(h,z;\xi,q,u)
=\frac{Z_A}{G}\sum_{N\ge0}\xi^N Z_N
\mathcal M_{N;h,u}\left[\Omega\!\left[\frac{1-u}{1-h}BXX^{-1}\right]\right].
\tag{4}
$$

Equation (4) is coefficientwise in $h,\xi$ as in the source note. Fixed-rank convergence below does not assert convergence of its grand-rank sum.

## Infinite bath product

The exact alphabet expansion is

$$
C=\sum_{a,b\ge0}(-1)^b\binom{a+b}{b}h^ay^{b+1}.
\tag{5}
$$

For $|h|=H$, $|q|=Q$, $|z|=Z$, set $Y=HZ$. If $H+Y<1$, the joint coefficient norms satisfy

$$
\|C\|=\frac{Y}{1-H-Y},\qquad
\|p_m[B]\|
=Q^m+(1+Q^m)\frac{Y^m}{1-H^m-Y^m}.
\tag{6}
$$

For a scalar letter $a$, write

$$
K_N(a)=\prod_{i,j=1}^N
\frac{(ua x_i/x_j;h)_\infty}{(a x_i/x_j;h)_\infty}.
$$

Equations (1) and (5) give the complete Cauchy product

$$
\boxed{
\Omega\!\left[\frac{1-u}{1-h}BXX^{-1}\right]
=K_N(q)\prod_{a,b\ge0}
\left[\frac{K_N(h^ay^{b+1})}{K_N(qh^ay^{b+1})}\right]^{(-1)^b\binom{a+b}{b}}.
}
\tag{7}
$$

On equal-radius $x_i$ contours, every bath letter has modulus at most $\max(Q,Y)<1$, and their total absolute mass is finite by (6). The logarithm of each Cauchy factor is bounded by a constant times its letter modulus, with the constant depending on the fixed strict radii and $N$. This proves absolute convergence of the product in (7), including its inverse factors.

Introducing a scalar $t$ multiplying every bath letter gives a product analytic for $|t|<1/\max(Q,Y)$. Its Cauchy expansion therefore converges when grouped by total bath degree. This statement does not bound the absolute sum of the individual Macdonald partition terms within each degree. Direct factorwise estimates of (7) have a logarithmic cost proportional to $N^2$.

## One scalar majorant

The total mass of the absolute bath alphabet is

$$
T=Q+(1+Q)\frac{HZ}{1-H-HZ}.
$$

Domination of all its power sums by one positive scalar letter $\beta<1$ requires $T\le\beta$ already at $m=1$. Conversely, if $T<1$, the positive alphabet inequality $\sum_j a_j^m\le(\sum_j a_j)^m$ permits $\beta=T$. Thus this particular reduction is possible exactly when

$$
\boxed{T<1\quad\Longleftrightarrow\quad
2HZ<(1-Q)(1-H).}
\tag{8}
$$

At fixed $H>0$, this condition admits no fixed positive $Z$ as $Q\uparrow1$. It also fails near $H(1+Z)=1$ for every fixed $Q<1$ and $Z>0$. This is an obstruction to one absolute scalar majorant, not to the infinite virtual product itself.

## One geometric reference

The same issue cannot be removed merely by choosing one geometric native base that follows the first thermal mode. Fix real $0<z<1$ and $0\le q<1$, write $s=h(1+z)$, and approach $s\uparrow1$. For a native reference with parameters $(t,u)$, the exact residual power sums would be

$$
B_m^{(t)}
=1-(1-q^m)\frac{1-t^m}{1-A_m}.
\tag{9}
$$

Assume $0\le t<1$ and that $t$ has a limit along this approach. If that limit is below one, then $1-A_1=1-s$ and $|B_1^{(t)}|\to\infty$. If $t\to1$, then for every fixed $m\ge2$,

$$
A_m\longrightarrow
\kappa_m=\frac{1-(-z)^m}{(1+z)^m}<1,
\qquad B_m^{(t)}\longrightarrow1.
\tag{10}
$$

In either case no fixed $\beta<1$ can satisfy $|B_m^{(t)}|\le\beta^m$ for all $m$ uniformly near the boundary. The natural choice $t=s$ displays the mismatch directly: $B_1^{(s)}=q$, while every fixed higher mode tends to one.

This second statement concerns a single geometric native reference with the second parameter $u$ retained, followed by a uniform subunit scalar bath majorant. It does not exclude several references, an infinite virtual bath, a larger auxiliary construction, or cancellation in the complete signed constant term and grand-rank sum. No character bound for the full hook generator follows from (3)–(10) alone.
