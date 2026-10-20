# Thermal Hilbert–Schmidt obstruction

Date: 2026-10-20. For every fixed real $0<u<1$, the degree-normalized squared Hilbert–Schmidt norm of the Hall zero mode is unbounded. Its thermal average has an exact compound-Poisson representation and grows as $\exp(\operatorname{Li}_2(u^2)/\varepsilon)$ at thermal fugacity $Q=e^{-\varepsilon}\uparrow1$. This gives a precise positive limsup growth rate on the scale $\sqrt d$ for the degree-normalized squared norm. The calculation does not establish an obstruction to a normalized trace-norm estimate for either the zero mode or the complete grand operator. This is a new derivation awaiting independent review.

## Operator and thermal trace

Use the ordinary Hall inner product and the conjugated zero mode from [the operator note](ward-hall-operator-obstruction.md):

$$
D_u=\operatorname{CT}_z V_u(z),\qquad
V_u(z)=
\exp\left(\sum_{m\geq1}\frac{p_mz^m}{m}\right)
\exp\left(\sum_{m\geq1}(u^m-1)z^{-m}\partial_{p_m}\right).
\tag{1}
$$

Let $N$ be homogeneous degree, and write

$$
\mathcal P(Q)=\operatorname{Tr}Q^N
=\sum_{d\geq0}p(d)Q^d
=\frac1{(Q;Q)_\infty},
\qquad
h_d(u)=\operatorname{Tr}_{\Lambda_d}(D_u^*D_u).
\tag{2}
$$

Here $(a;Q)_\infty=\prod_{k\geq0}(1-aQ^k)$, and the adjoint is the ordinary Hall adjoint. Define the normalized thermal squared norm

$$
\mathcal H(Q,u)
=\frac{\sum_{d\geq0}h_d(u)Q^d}{\mathcal P(Q)}.
\tag{3}
$$

All thermal formulas below hold for $0<Q<1$ and $0\leq u\leq1$. The asymptotic statement keeps $0<u<1$ fixed.

For a normalized oscillator, thermal tracing of a normally ordered exponential gives

$$
\frac{\operatorname{Tr}\bigl(q^{a^*a}e^{Aa^*}e^{Ba}\bigr)}
{\operatorname{Tr}q^{a^*a}}
=\exp\left(\frac{qAB}{1-q}\right).
\tag{4}
$$

In $V_u(w)^*V_u(z)$, commuting the annihilation factor with the next creation factor gives $1/(1-x)$, where $x=z/w$. The two remaining source coefficients at mode $m$ have product

$$
\frac{2u^m-2+x^m+(1-u^m)^2x^{-m}}m.
$$

Thus normal ordering and (4) give the exact constant-term formula

$$
\boxed{
\mathcal H(Q,u)
=\operatorname{CT}_x\frac1{1-x}
\exp\left[
\sum_{m\geq1}\frac{Q^m}{m(1-Q^m)}
\left(2u^m-2+x^m+(1-u^m)^2x^{-m}\right)
\right].
}
\tag{5}
$$

The factor $1/(1-x)$ is expanded in nonnegative powers of $x$. Analytically the constant term can be extracted on any circle $Q<|x|<1$. Equivalently, the formulas follow coefficientwise in $Q$ and then converge on that annulus. No absolute value is inserted into the vertex before normal ordering.

## Compound-Poisson identity

Put

$$
A_m=\frac{Q^m}{m(1-Q^m)}.
\tag{6}
$$

Let $P_+$ and $P_-$ be independent nonnegative compound-Poisson random variables. Their jump-$m$ intensities are respectively

$$
A_m,\qquad A_m(1-u^m)^2.
\tag{7}
$$

The total intensities are finite at $Q<1$. Therefore their probability generating functions are the corresponding convergent Poisson exponentials. Since

$$
(2u^m-2)+1+(1-u^m)^2=u^{2m},
$$

the exponential in (5) is

$$
\exp\left(\sum_{m\geq1}A_mu^{2m}\right)
\mathbb E\,x^{P_+-P_-}.
$$

Multiplication by $\sum_{k\geq0}x^k$ selects exactly the event $P_+-P_-\leq0$. Also

$$
\exp\left(\sum_{m\geq1}A_mu^{2m}\right)
=\frac1{(u^2Q;Q)_\infty}.
$$

Consequently,

$$
\boxed{
\mathcal H(Q,u)
=\frac{\mathbb P(P_+\leq P_-)}{(u^2Q;Q)_\infty}.
}
\tag{8}
$$

In particular, the normalized thermal squared norm is finite for every strict thermal radius. Formula (8) retains the cancellation in (5); estimating the integrand on a fixed contour would not identify the probability factor.

## Logistic limit

Set $Q=e^{-\varepsilon}$ and let $\varepsilon\downarrow0$. First consider a compound-Poisson variable $P_0$ with jump intensities $A_m$. Its probability generating function is

$$
\mathbb E\,x^{P_0}
=\frac{(Q;Q)_\infty}{(Qx;Q)_\infty},
\qquad
\mathbb P(P_0=n)
=(Q;Q)_\infty\frac{Q^n}{(Q;Q)_n}.
\tag{9}
$$

The finite sum telescopes because

$$
\frac{Q^n}{(Q;Q)_n}
=\frac1{(Q;Q)_n}-\frac1{(Q;Q)_{n-1}}
\quad(n\geq1).
$$

Hence its exact distribution function is

$$
\mathbb P(P_0\leq n)
=\frac{(Q;Q)_\infty}{(Q;Q)_n}
=(Q^{n+1};Q)_\infty.
\tag{10}
$$

For $n=\lfloor(\log(1/\varepsilon)+x)/\varepsilon\rfloor$, one has $Q^{n+1}\sim\varepsilon e^{-x}$. Expanding the logarithm of the last product in (10), the first term tends to $-e^{-x}$ and the sum of all higher terms tends to zero. Thus

$$
\varepsilon P_0-\log(1/\varepsilon)
\ \Longrightarrow\ G,
\qquad
\mathbb P(G\leq x)=e^{-e^{-x}}.
\tag{11}
$$

To compare $P_-$ with $P_0$, introduce an independent compound-Poisson variable $C$ with jump intensities

$$
A_m(2u^m-u^{2m}).
\tag{12}
$$

Then $P_-+C$ has the same distribution as $P_0$. Take this pair independent of $P_+$. The elementary bound $\varepsilon/(e^{\varepsilon m}-1)\leq1/m$ and summability of the powers of fixed $u<1$ give

$$
\begin{aligned}
\mathbb E(\varepsilon C)
&=\varepsilon\sum_{m\geq1}
\frac{Q^m}{1-Q^m}(2u^m-u^{2m})\\
&\longrightarrow
\sum_{m\geq1}\frac{2u^m-u^{2m}}m
=\log\frac{1+u}{1-u}
=:c(u),\\
\operatorname{Var}(\varepsilon C)
&=\varepsilon^2\sum_{m\geq1}
\frac{mQ^m}{1-Q^m}(2u^m-u^{2m})\\
&\leq\varepsilon\sum_{m\geq1}(2u^m-u^{2m})
\longrightarrow0.
\end{aligned}
\tag{13}
$$

It follows from (11)--(13) that

$$
\varepsilon(P_+-P_-)
\ \Longrightarrow\ G_1-G_0+c(u),
\tag{14}
$$

where $G_0,G_1$ are independent standard Gumbel variables. Their difference has logistic distribution function $1/(1+e^{-x})$: this follows directly by writing each Gumbel as minus the logarithm of an independent mean-one exponential variable. The limit distribution is continuous, so

$$
\boxed{
\mathbb P(P_+\leq P_-)
\longrightarrow\frac1{1+e^{c(u)}}
=\frac{1-u}{2}.
}
\tag{15}
$$

The same argument gives the limit $1/2$ at $u=0$. It is not uniform as $u\uparrow1$.

## Thermal pressure

Equations (8) and (15) prove

$$
\boxed{
\mathcal H(e^{-\varepsilon},u)
\sim\frac{1-u}{2(u^2e^{-\varepsilon};e^{-\varepsilon})_\infty}.
}
\tag{16}
$$

For any fixed $0<a<1$, expansion of the logarithm gives

$$
\begin{aligned}
\log\frac1{(ae^{-\varepsilon};e^{-\varepsilon})_\infty}
&=\sum_{m\geq1}\frac{a^m}{m(e^{\varepsilon m}-1)}\\
&=\frac{\operatorname{Li}_2(a)}\varepsilon
+\frac12\log(1-a)+O_a(\varepsilon).
\end{aligned}
\tag{17}
$$

Consequently the normalized thermal squared norm has the full equivalent

$$
\boxed{
\mathcal H(e^{-\varepsilon},u)
\sim\frac{(1-u)\sqrt{1-u^2}}2
\exp\left(\frac{\operatorname{Li}_2(u^2)}\varepsilon\right),
\qquad 0<u<1\text{ fixed}.
}
\tag{18}
$$

Let $A_0=\pi^2/6$ and $L(u)=\operatorname{Li}_2(u^2)$. Since $\log\mathcal P(e^{-\varepsilon})\sim A_0/\varepsilon$, the unnormalized thermal trace satisfies

$$
\boxed{
\log\left(\sum_{d\geq0}h_d(u)e^{-\varepsilon d}\right)
\sim\frac{A_0+L(u)}\varepsilon.
}
\tag{19}
$$

At $u=1$, the operator is exactly $D_1=I$, so $\mathcal H(Q,1)=1$. This is consistent with the failure of uniformity in (15)--(18), not a limiting instance of their fixed-$u$ asymptotic.

## Degree consequence

A uniform estimate $h_d(u)\leq C(u)p(d)$ would imply $\mathcal H(Q,u)\leq C(u)$ for every $Q<1$, contradicting (18). One can extract a sharper subsequential statement without assuming a coefficient asymptotic or a Tauberian regularity condition:

$$
\boxed{
\limsup_{d\to\infty}
\frac1{\sqrt d}\log\frac{h_d(u)}{p(d)}
=2\left(\sqrt{A_0+L(u)}-\sqrt{A_0}\right)>0.
}
\tag{20}
$$

Here is the coefficient argument. For a nonnegative sequence $a_d$ satisfying

$$
\log\sum_{d\geq0}a_de^{-\varepsilon d}
\sim\frac A\varepsilon,
\qquad A>0,
$$

coefficientwise domination gives

$$
\log a_d\leq\varepsilon d+
\log\sum_{n\geq0}a_ne^{-\varepsilon n}.
$$

Choosing $\varepsilon=\sqrt{A/d}$ proves $\limsup \log a_d/\sqrt d\leq2\sqrt A$. Conversely, if this limsup were less than $2\sqrt A$, then for some $0<c<2\sqrt A$ and finite constant $K$ one would have $a_d\leq Ke^{c\sqrt d}$. Completing the square in $c\sqrt d-\varepsilon d$, or comparing its sum with the corresponding integral, gives

$$
\log\sum_{d\geq0}a_de^{-\varepsilon d}
\leq\frac{c^2}{4\varepsilon}+O(\log(1/\varepsilon)),
$$

which contradicts the assumed pressure. Thus the limsup equals $2\sqrt A$. Apply this to (19), then use the classical Hardy--Ramanujan partition asymptotic $\log p(d)=2\sqrt{A_0d}+o(\sqrt d)$ to obtain (20).

Equation (20) asserts a limsup and the resulting infinitely many growing degree ratios. It does not assert the same rate along every degree.

## Scope

The result rules out a degree-uniform estimate for the normalized squared Hilbert–Schmidt norm of $D_u$. It also rules out any proof that requires this particular thermal average to remain bounded as $Q\uparrow1$.

It does **not** rule out an estimate of the form $\|D_u|_{\Lambda_d}\|_1\leq A(u)p(d)$. An increasing normalized second singular-value moment can be caused by a small set of large singular values, while the normalized first moment remains bounded. No singular-value distribution estimate closing that gap is proved here.

The calculation concerns one zero mode. The complete grand operator $\mathcal R_\xi=F_{\xi,u}(D_u)$ retains its functional-calculus cancellation, as in [the width reduction](ward-hall-width.md). No trace-norm obstruction for $\mathcal R_\xi$, no normalized character counterexample, and no resolution of the entropy proposition follows from (18) or (20).
