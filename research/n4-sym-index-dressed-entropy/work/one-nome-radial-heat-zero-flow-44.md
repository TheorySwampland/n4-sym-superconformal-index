# Radial source heat equation and the full signed zero flow

Date: 2026-10-25. Batch 44, baseline `3ee47cb`. The complete physical higher-mode bath is retained throughout. The first double-trace coupling evolves an entire two-source generating function by an exact radial heat equation. Its source variable has entire order at most one half, so its canonical product contains no undetermined exponential factor. Consequently the actual signed pressure derivative is an absolutely convergent reciprocal sum over source zeros, and every simple source zero obeys a closed evolution equation.

A quantitative zero-free source-disc criterion would suppress the macroscopic first-mode response. Its hypotheses have not been established at the physical coupling. A distinct microscopic scaling shows how a nonzero pressure derivative can instead produce source zeros at distance $N^{-4}$ in the product of the two probes. This is a conditional consequence of the exact equation, not an assertion that the physical integral has that phase. The entry was reread in full. No numerical computation or separate review was performed.

## Full signed source

Write $p_m=\operatorname{Tr}U^m$, $p_{-m}=\overline{p_m}$ on $U(N)$, and keep the fixed physical bath

$$
\mathcal H_N=\sum_{m\ge2}\frac{f_m}{m}p_mp_{-m},
\qquad X=p_1p_{-1}=|p_1|^2\in[0,N^2].
$$

Only the first coupling is varied. Define

$$
F_N(t;a,b)=\mathbb E_{U(N)}
\exp\left[\mathcal H_N+tX+N(ap_1+bp_{-1})\right],
\qquad Z_N(t)=F_N(t;0,0).
\tag{1}
$$

The physical first coupling is $t=f_1$. The established Cartan factor gives $\mathcal I_N=\mathcal C^{-1}Z_N(f_1)$; it is independent of rank and does not change an $N^2$ pressure.

Both $a$ and $b$ are independent complex variables. Common rotation of $U$ and the entire source expansion imply

$$
F_N(t;a,b)=G_N(t,x),\qquad x=ab,
$$
$$
\boxed{
G_N(t,x)=\sum_{k\ge0}\frac{N^{2k}x^k}{(k!)^2}
\mathbb E\left[X^ke^{\mathcal H_N+tX}\right].
}
\tag{2}
$$

Thus $G_N$ is entire jointly in $t,x$. At $t=0$, it is precisely the previous full-bath transform at the macroscopic source scale:

$$
G_N(0,x)=\mathscr B_N(N^2x).
$$

No first-mode direction or higher-mode interaction has been removed.

## Exact heat equation and connected covariance

Differentiation of the two probes in (1) gives $\partial_a\partial_bF_N=N^2\partial_tF_N$. Since $\partial_a\partial_bG_N(t,ab)=xG_{N,xx}+G_{N,x}$,

$$
\boxed{\partial_tG_N=N^{-2}\left(x\partial_x^2+\partial_x\right)G_N.}
\tag{3}
$$

Equation (3) holds globally as an identity of entire functions, including at their zeros. On a zero-free germ let $S_N=N^{-2}\log G_N$. Then

$$
\boxed{
\partial_tS_N=x(\partial_xS_N)^2
+N^{-2}\left(x\partial_x^2S_N+\partial_xS_N\right).
}
\tag{4}
$$

The second term is an exact connected contribution. For the normalized complex expectation defined by (1), use the bilinear covariance $\operatorname{Cov}(A,B)=\langle AB\rangle-\langle A\rangle\langle B\rangle$. Direct source differentiation gives

$$
\langle p_1\rangle=NbS_{N,x},\qquad
\langle p_{-1}\rangle=NaS_{N,x},
$$
$$
\operatorname{Cov}(p_1,p_{-1})=S_{N,x}+xS_{N,xx},
\qquad
\operatorname{Cov}(p_1,p_1)=b^2S_{N,xx},
\qquad
\operatorname{Cov}(p_{-1},p_{-1})=a^2S_{N,xx}.
\tag{5}
$$

Consequently $\langle X\rangle=N^2xS_{N,x}^2+S_{N,x}+xS_{N,xx}$. At zero probe the two means vanish exactly, and

$$
\boxed{
q_N(t):=\frac1{N^2}\frac{Z_N'(t)}{Z_N(t)}
=\frac{\langle X\rangle_{t;0,0}}{N^2}
=N^{-2}S_{N,x}(t,0).
}
\tag{6}
$$

Hence dropping the connected term in (4) would force the entire zero-probe pressure derivative to vanish by assumption. It is not justified when the signed connected expectation of $X$ is of order $N^2$.

For example, at $a=b=h$, put $L=(p_1+p_{-1})/2$ and $T=(p_1-p_{-1})/(2i)$. The same identities give

$$
\operatorname{Cov}(T,T)=\tfrac12S_{N,x},\qquad
\operatorname{Cov}(L,L)=\tfrac12S_{N,x}+xS_{N,xx}.
$$

These are complex bilinear covariances, without a positivity assertion. They retain the angular response that would be lost by fixing one first-mode direction.

## Canonical product with no exponential ambiguity

Use the established bath constant

$$
C_b=\prod_{m\ge2}(1-a_m)^{-1},\qquad
a_m=\max(\operatorname{Re}f_m,0),\qquad
\mathbb E e^{\operatorname{Re}\mathcal H_N}\le C_b.
$$

Choosing $a=b=\sqrt{x}$ in (1), and only using $|p_1|\le N$, gives

$$
\boxed{
|G_N(t,x)|\le C_b
\exp\left[N^2\left((\operatorname{Re}t)_++2\sqrt{|x|}\right)\right].
}
\tag{7}
$$

This finite-rank growth statement is used for entire-function factorization and the conditional criterion below. It is not a signed macroscopic-tail estimate.

For fixed $N,t$, (7) proves entire order at most $1/2$ in $x$. Suppose $Z_N(t)=G_N(t,0)\ne0$, and list all source zeros $x_j(t)$ with multiplicity. Hadamard factorization at order less than one has genus zero and a constant exponential factor. It therefore gives

$$
\boxed{
G_N(t,x)=Z_N(t)\prod_j\left(1-\frac{x}{x_j(t)}\right),
\qquad \sum_j\frac1{|x_j(t)|}<\infty.
}
\tag{8}
$$

The product and its logarithmic derivative converge locally uniformly away from zeros. There is no free factor $e^{c_N(t)x}$ that could conceal part of the response. The applicable factorization theorem is stated in [Siu's complex-analysis notes, page 4](https://people.math.harvard.edu/~siu/math213a/weierstrass_and_hadamard_factorization_of_entire_function.pdf).

Taking logarithmic derivatives in (8) gives

$$
S_{N,x}(t,x)=N^{-2}\sum_j\frac1{x-x_j(t)},\qquad
S_{N,xx}(t,x)=-N^{-2}\sum_j\frac1{(x-x_j(t))^2}.
\tag{9}
$$

In particular the full signed pressure derivative and balanced connected covariance are

$$
\boxed{
q_N(t)=-N^{-4}\sum_j\frac1{x_j(t)},
\qquad
\operatorname{Cov}(p_1,p_{-1})
=-N^{-2}\sum_j\frac{x_j(t)}{(x-x_j(t))^2}.
}
\tag{10}
$$

These sums are absolutely convergent at each point where they are defined. Their values need not have either sign, since the physical bath and the source zeros are complex.

## Closed zero flow

Let $x_j(t)$ be a simple source zero on a local coupling domain where $Z_N(t)\ne0$. Differentiating $G_N(t,x_j(t))=0$ and applying (3) gives

$$
\dot x_j=-N^{-2}\left(1+x_j\frac{G_{N,xx}(t,x_j)}{G_{N,x}(t,x_j)}\right).
$$

The canonical product implies $G_{N,xx}(t,x_j)/G_{N,x}(t,x_j)=2\sum_{k\ne j}(x_j-x_k)^{-1}$. Therefore

$$
\boxed{
\dot x_j(t)=-N^{-2}\left[
1+2x_j(t)\sum_{k\ne j}\frac1{x_j(t)-x_k(t)}
\right].
}
\tag{11}
$$

The sum is absolutely convergent. Equation (11) is local for simple zeros; a zero collision requires continuation of the full zero multiset, and no labeled simple-zero equation is asserted at a collision. If a source zero reaches $x=0$, then $Z_N(t)=0$ and the normalized formulas (6), (8)--(11) cease to apply there. The unnormalized heat equation (3) remains valid.

All bath dependence enters the initial function $G_N(0,x)=\mathscr B_N(N^2x)$, hence its initial zero configuration and normalization. Equations (10)--(11) retain that dependence without an unclosed hierarchy of higher-mode correlators. They do not establish the location of those zeros or control their collective evolution to the physical coupling.

## Exact pressure along a coupling path

The [batch-43 Laguerre estimate](one-nome-laguerre-bath-tail-43.md) gives $Z_N(0)\to C_\infty^{\mathrm b}\ne0$, with an exponential rank error. Thus $Z_N(0)\ne0$ for every sufficiently large rank.

For such a rank, let $\gamma$ run from $0$ to $t_*$ and avoid the zeros of $Z_N$ everywhere, including its endpoint. Continue the logarithm along $\gamma$. Then

$$
\boxed{
\frac1{N^2}\left[\log_\gamma Z_N(t_*)-\log Z_N(0)\right]
=-\frac1{N^4}\int_\gamma\sum_j\frac1{x_j(t)}\,dt.
}
\tag{12}
$$

Its branch-independent real part is

$$
\frac1{N^2}\log\left|\frac{Z_N(t_*)}{Z_N(0)}\right|
=-\frac1{N^4}\operatorname{Re}\int_\gamma\sum_j\frac1{x_j(t)}\,dt.
\tag{13}
$$

For fixed rank, reciprocal zero sums converge locally uniformly on compact coupling paths avoiding $Z_N=0$. One way to see uniformity is to combine the uniform form of (7), a positive minimum of $|Z_N(t)|$ on the path, and Jensen's formula: the zero-count bound is $O(1+N^2\sqrt r)$, and its reciprocal tail is $O(r^{-1/2})$ as $r\to\infty$. Thus the integral in (12) is well-defined even when zero labels permute.

Taking $t_*=f_1$ would give the physical pressure identity whenever that endpoint is nonzero. No nonvanishing statement at $f_1$ is assumed. If $Z_N(f_1)=0$, its log modulus is $-\infty$ and (12) is not an endpoint formula for that rank. A common path with uniform rank control is also an additional requirement, not a consequence of fixed-rank entire dependence.

## Quantitative zero-free probe criterion

Fix a coupling $t$ with $Z_N(t)\ne0$, and suppose $G_N(t,x)$ has no zero for $|x|<R$. Define

$$
A_N(t)=(\operatorname{Re}t)_+
+\frac{\log C_b-\log|Z_N(t)|}{N^2}\ge0.
\tag{14}
$$

The logarithm $H_N(x)=\log[G_N(t,x)/Z_N(t)]$ is analytic on this disc and satisfies $H_N(0)=0$. Equation (7) implies

$$
\operatorname{Re}H_N(x)\le N^2\left(A_N(t)+2\sqrt R\right).
$$

The Carathéodory derivative bound, equivalently the derivative form of the Borel--Carathéodory argument, gives $|H_N'(0)|\le2N^2(A_N+2\sqrt R)/R$. For completeness, if $\operatorname{Re}H\le M$ and $H(0)=0$, the analytic map $H/(2M-H)$ takes the disc into the closed unit disc; Schwarz's lemma gives $|H'(0)|\le2M/R$. Using $H_N'(0)=N^4q_N(t)$ proves

$$
\boxed{
|q_N(t)|\le\frac{2\left(A_N(t)+2\sqrt R\right)}{N^2R}.
}
\tag{15}
$$

For an open disc one first applies this argument at radius $r<R$ and then lets $r\uparrow R$.

Consequently, suppose a common finite-length path $\gamma$ from $0$ to $f_1$ avoids $Z_N=0$, $A_N$ is bounded uniformly on that path, and the generating functions are zero-free on probe discs of radius $R_N$ with $N^2R_N\to\infty$. Equation (15) then gives $\sup_\gamma|q_N|\to0$, and (12) proves vanishing $N^2$ pressure. A fixed positive probe radius is sufficient. None of these physical-path hypotheses is currently proved.

Conversely, if $|q_N(t)|\ge q_0>0$ and $A_N(t)\le A_0$, a disc of radius $K/N^2$ cannot be zero-free for all large ranks whenever $K>2A_0/q_0$. This is a quantitative necessary source-zero accumulation statement. It does not by itself establish the sharper $N^{-4}$ scale, since complex reciprocal sums can have cancellations and many zeros may contribute.

## Microscopic boundary condition at zero probe

There is an exact scaling that resolves the connected term rather than dropping it. Whenever $Z_N(t)\ne0$, put

$$
\mathcal R_N(t,\zeta)=\frac{G_N(t,\zeta/N^4)}{Z_N(t)}.
$$

Rescaling (3), while retaining the derivative of the normalization, gives

$$
\boxed{
\left(\zeta\partial_\zeta^2+\partial_\zeta\right)\mathcal R_N
=q_N(t)\mathcal R_N+N^{-2}\partial_t\mathcal R_N,
\qquad
\mathcal R_N(t,0)=1,\quad
\partial_\zeta\mathcal R_N(t,0)=q_N(t).
}
\tag{16}
$$

This is an exact equation for the actual normalized signed integral. Suppose, on a coupling neighborhood, that $q_N\to q$, $\mathcal R_N$ converges locally uniformly in $\zeta$, and $N^{-2}\partial_t\mathcal R_N\to0$ locally uniformly. These are additional hypotheses. The limiting analytic solution of (16) is then uniquely fixed by its value at zero:

$$
\boxed{
\mathcal R(t,\zeta)=\sum_{k\ge0}\frac{[q(t)\zeta]^k}{(k!)^2}
=I_0\left(2\sqrt{q(t)\zeta}\right).
}
\tag{17}
$$

For $q(t)\ne0$, Hurwitz's theorem near each simple limiting zero gives source zeros with

$$
\boxed{
x_j(t)=\frac1{N^4}\left[-\frac{j_{0,j}^{\,2}}{4q(t)}+o(1)\right]
\quad\text{for each fixed zero index }j.
}
\tag{18}
$$

Here $j_{0,j}$ is the $j$th positive zero of $J_0$. The relation between $I_0$ and $J_0$ and simplicity of these zeros are recorded in [DLMF 10.27.6](https://dlmf.nist.gov/10.27.E6) and [DLMF 10.21(i)](https://dlmf.nist.gov/10.21.i). If a signed radial saddle has $X/N^2\to M^2$ with enough control to pass the normalized source series, it yields $q=M^2$ and the same profile (17). Equation (16) shows exactly which analytic control is needed without postulating that saddle.

An individual zero at this scale contributes order one to $-N^{-4}\sum_jx_j^{-1}$. Thus the apparently small connected term in (4) can retain a finite response inside a shrinking probe layer. Local convergence in (17) does not justify interchanging the limit with the complete reciprocal zero sum; control of its remaining tail would still be needed.

In the known stable half-plane, the Gaussian source limit instead gives $q_N=O(N^{-2})$ and $\mathcal R_N(t,\zeta)\to1$ on compact $\zeta$ sets. Equivalently, $G_N(t,x)/Z_N(t)$ has the Gaussian limit $\exp[N^2x/(1-t)]$ when $N^2x$ stays bounded. This fixed-field statement contains no zero at the $N^{-4}$ scale and makes no assertion for fixed nonzero macroscopic $x$.

## Finite analytic family for a zero-count test

The [batch-44 frozen-first-mode construction](frozen-first-mode-finite-operator-44.md) gives a finite analytic family for the same observable. Keep the physical first coupling $t$ independent of the nome while taking the Taylor polynomial of degree $D=348N^2$ in the nome. Set

$$
\mathfrak c(p)=\prod_{m\ge1}(1-f_m(p)),\qquad
Y_N(t,x)=\left.\mathcal T_D^p\left[
\mathfrak c(p)\,\mathbb E\left[
e^{tX+\mathcal H_N(p)}I_0(2N\sqrt{xX})
\right]\right]\right|_{p=p_*}.
\tag{19}
$$

The Bessel expression in (19) is entire in $x$. The coupling $t$ is not Taylor expanded. Write $\mathfrak c_* =\mathfrak c(p_*)\ne0$. The uniform approximation theorem for this construction is

$$
\boxed{
|\mathfrak c_*G_N(t,x)-Y_N(t,x)|\le\varepsilon_N,
\qquad
\varepsilon_N=41e^{64+67N-1.4N^2},
\quad \operatorname{Re}t\le3,\quad |x|\le1.
}
\tag{20}
$$

At $x=0$ the exponent improves from $-1.4N^2$ to $-3.4N^2$. Since the nome truncation commutes with the two source derivatives, $Y_N$ obeys exactly the same heat equation as $G_N$:

$$
\partial_tY_N=N^{-2}(xY_{N,xx}+Y_{N,x}).
\tag{21}
$$

Its seed is $Y_N(0,x)=H_D(N^2x)$, where $H_D(s)$ is a finite sum of Toeplitz minors. The [explicit finite Bessel module](finite-native-bessel-module-44.md) writes it as a rational Laurent combination of the $N+1$ functions

$$
V_j(s)=I_0(2\sqrt s)^{N-j}
\left[\frac{I_1(2\sqrt s)}{\sqrt s}\right]^j,
\qquad 0\le j\le N.
$$

Their explicit connection is

$$
V_j'(s)=(N-j)V_{j+1}(s)+\frac j s\bigl(V_{j-1}(s)-V_j(s)\bigr),
\tag{22}
$$

with the terms outside $0\le j\le N$ omitted. Apparent Laurent singularities cancel in the entire seed. The corresponding full heat integral, for $t\ne0$ and an admissible ray with $\operatorname{Re}(e^{i\phi}/t)>0$, is

$$
Y_N(t,x)=\frac{e^{-N^2x/t}}{t}
\int_{0}^{\infty e^{i\phi}}
e^{-s/t}I_0\left(\frac{2N\sqrt{xs}}t\right)H_D(s)\,ds.
\tag{23}
$$

Thus the entire first-mode interaction and its phase remain in a finite analytic family; a finite polynomial approximation to $e^{tX}$ has not been introduced.

Here is a sufficient test using only that family. Let $\gamma$ be a common finite-length path from $0$ to $f_1$ inside $\operatorname{Re}t\le3$. Suppose $0<R_N\le1$, $N^2R_N\to\infty$, and, uniformly for $t\in\gamma$,

$$
\#\{x:|x|<R_N,\ Y_N(t,x)=0\}=0,
\qquad
\min_{|x|=R_N}|Y_N(t,x)|\ge2\varepsilon_N.
\tag{24}
$$

Multiplicity is included in the zero count. The minimum-modulus principle first gives $|Y_N|\ge2\varepsilon_N$ throughout the disc. Equation (20) then gives $|\mathfrak c_*G_N|\ge\varepsilon_N$ there, and Rouché's theorem transfers the zero count. In particular,

$$
A_N(t)\le 4.4+o(1)
\quad\text{uniformly on }\gamma,
\qquad
\sup_\gamma|q_N(t)|=O\left(\frac1{N^2R_N}\right).
\tag{25}
$$

The fixed factors $\mathfrak c_*$ and $C_b$ only contribute $O(N^{-2})$ to the first bound. Combining (25) with (12) proves zero $N^2$ pressure if (24) holds. The straight segment from $0$ to $f_1$ lies in the stated coupling half-plane, so the domain itself is compatible with the physical endpoint.

No zero count or boundary gap in (24) has been proved. The finite differential module specifies an exact target for such a proof; it does not provide a uniform-rank gap automatically.

## Remaining signed problem

The source-zero formulation is an exact finite-rank alternative to discarding the unresolved signed Laplace tail. The full pressure is determined by the reciprocal zero sum in (12), and the initial bath is retained through $\mathscr B_N(N^2x)$. A proof of the conditional probe-disc criterion, a controlled microscopic zero configuration, or a signed estimate for the remaining reciprocal zero mass could decide the macroscopic response. None has yet been established on a path to $f_1$.

In particular, the zero flow is complex, source zeros need not lie on a real axis, and no positive repulsion or equilibrium interpretation is used. Fixed-field Laguerre convergence controls the stable core but does not locate the zero configuration at the macroscopic field scale. The physical index pressure and its possible cancellations remain unresolved.
