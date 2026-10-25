# Obstruction to a scalar differential closure of the complete first-mode tail

Date: 2026-10-25. Batch 44, based on clean baseline `3ee47cb`. The exploration entry was reread in full. At the actual physical source, already in gauge rank two, the complete first-mode Bessel transform satisfies no nonzero finite-order linear ordinary differential equation with rational coefficients. The same is true of the first-mode exponential transform and of the retained signed Laplace tail as a function of its cutoff. The proof uses the exact rank-two trace density and uncancelled poles of the complete physical product. This is a precise obstruction to one possible scalar closure, not a bound on the unresolved physical tail. It leaves nonlinear identities, equations with more general coefficients, and the finite native-jet operator available. No numerical calculation is used.

## Physical source and scalar transform

Fix the actual parameters

$$
p=e^{-13/170-5\pi i/102},\qquad
q=p^{50},\qquad x=\omega^2p^{17}=ie^{-13/10},
\qquad\omega=e^{2\pi i/3},
$$

$$
f_m=1-\frac{(1-x^m)^3}{(1-p^m)(1-q^m)}.
\tag{1}
$$

At rank two, retain the full bath

$$
\mathcal H_2(U)=\sum_{m\ge2}\frac{f_m}{m}
|\operatorname{Tr}U^m|^2.
$$

Define

$$
B_2(s)=\int_{U(2)}e^{\mathcal H_2(U)}
I_0\!\left(2\sqrt s\,|\operatorname{Tr}U|\right)dU,
$$

$$
Z_2(g)=\int_{U(2)}e^{\mathcal H_2(U)+g|\operatorname{Tr}U|^2}\,dU.
\tag{2}
$$

Both are entire in their displayed scalar argument. In this note, a function is called D-finite if it satisfies a nonzero finite-order linear differential equation with rational functions of that argument as coefficients. Constants in the equation are allowed to depend arbitrarily on the fixed physical source.

The result is

$$
\boxed{B_2(s)\text{ and }Z_2(g)\text{ are not D-finite}.}
\tag{3}
$$

## Exact rank-two trace density

Let $z=e^{i(\theta_1-\theta_2)}$ be the relative eigenvalue and put

$$
y=|\operatorname{Tr}U|^2=2+z+z^{-1},\qquad0\le y\le4.
$$

Probability Haar measure on $U(2)$ pushes forward to

$$
d\mu_2(y)=\frac1{2\pi}\sqrt{\frac{4-y}{y}}\,dy.
\tag{4}
$$

Indeed, the relative-angle density is $(1-\cos\theta)d\theta/(2\pi)$ and $y=2+2\cos\theta$. Moreover

$$
|\operatorname{Tr}U^m|^2=2+z^m+z^{-m}
=2+2T_m\!\left(\frac{y-2}{2}\right).
$$

Let

$$
E(z)=\exp\sum_{m\ge1}\frac{f_m z^m}{m},\qquad
c_0=\exp\left(2\sum_{m\ge1}\frac{f_m}{m}\right)\ne0.
$$

The complete complex bath therefore has the exact pushforward density

$$
\boxed{
\varrho(y)=\frac{c_0}{2\pi}
\sqrt{\frac{4-y}{y}}\,e^{-f_1y}E(z)E(z^{-1}),
\qquad y=2+z+z^{-1}.
}
\tag{5}
$$

The product $E(z)E(z^{-1})$ is invariant under $z\leftrightarrow z^{-1}$ and hence defines a single-valued meromorphic function of $y$. The density is analytic near every point of $(0,4)$, with only the displayed integrable algebraic endpoint factors on the real integration interval. The transforms in (2) are consequently

$$
B_2(s)=\int_0^4\varrho(y)I_0(2\sqrt{sy})\,dy,
\qquad
Z_2(g)=\int_0^4\varrho(y)e^{gy}\,dy.
\tag{6}
$$

## Uncancelled physical poles

Since $x^3=pq$, the exact letter decomposition is

$$
f_m=-\frac{p^m}{1-p^m}-\frac{q^m}{1-q^m}
+\frac{3x^m-3x^{2m}}{(1-p^m)(1-q^m)}.
$$

It gives the normally convergent meromorphic product

$$
\boxed{
E(z)=
\prod_{a\ge1}(1-p^a z)
\prod_{b\ge1}(1-q^b z)
\prod_{a,b\ge0}
\left(\frac{1-x^2p^aq^b z}{1-xp^aq^b z}\right)^3.
}
\tag{7}
$$

Normal convergence on compact sets away from the denominator zeros follows from $|p|,|q|,|x|<1$. After the one-nome specialization, every integer $n\ge17$ gives a pole

$$
z_n=\omega p^{-n}
\tag{8}
$$

of order $3[1+\lfloor(n-17)/50\rfloor]$. The denominator exponent is $n=17+a+50b$. The possible numerator zeros are

$$
z=p^{-j}\ (j\ge1),\qquad
z=\omega^2p^{-j}\ (j\ge34),
$$

with multiplicities that are irrelevant to noncancellation. Equality with (8) would force the same exponent $j=n$ by comparing moduli, and then require incompatible cube-root phases. Thus none of the poles in (8) is canceled.

At $z=z_n$, the argument $z_n^{-1}=\omega^2p^n$ lies strictly inside the unit disk. Every zero and pole of $E$ lies outside that disk, and its normally convergent product is nonzero there. Hence $E(z^{-1})$ does not cancel (8).

The corresponding singularities in the trace variable are

$$
\boxed{
y_n=2+\omega p^{-n}+\omega^2p^n,\qquad n\ge17.
}
\tag{9}
$$

They are pairwise distinct. Indeed, $z+z^{-1}=w+w^{-1}$ implies $w=z$ or $w=z^{-1}$; two points $z_n,z_m$ outside the unit circle can satisfy neither alternative unless $n=m$. The map has nonzero derivative at each $z_n$, and $y_n\ne0,4$. Thus (5), continued from any interior real point, has infinitely many genuine finite complex poles. The exponential and algebraic factors in (5) do not remove them.

## Moment and Stieltjes argument

Write

$$
M_n=\int_0^4y^n\varrho(y)\,dy.
$$

Then

$$
B_2(s)=\sum_{n\ge0}\frac{M_n}{(n!)^2}s^n,
\qquad
Z_2(g)=\sum_{n\ge0}\frac{M_n}{n!}g^n.
\tag{10}
$$

Suppose first that $B_2$ were D-finite. Its Taylor coefficients $b_n=M_n/(n!)^2$ would satisfy a nontrivial recurrence

$$
\sum_{j=0}^J P_j(n)b_{n+j}=0
\tag{11}
$$

with polynomial coefficients, for all sufficiently large $n$. This follows by extracting coefficients of its differential equation. Multiplying (11) by $((n+J)!)^2$ yields

$$
\sum_{j=0}^J
P_j(n)\left[\frac{(n+J)!}{(n+j)!}\right]^2M_{n+j}=0.
\tag{12}
$$

Every bracket is a polynomial in $n$, so the moment sequence itself is P-recursive. The identical argument with the first power of the factorial applies if $Z_2$ is assumed D-finite.

The ordinary moment series and its Cauchy transform would then be D-finite:

$$
M(v)=\sum_{n\ge0}M_nv^n
=\int_0^4\frac{\varrho(y)}{1-vy}\,dy,
\qquad |v|<\frac14,
$$

$$
F(w)=\frac1wM(1/w)
=\int_0^4\frac{\varrho(y)}{w-y}\,dy.
\tag{13}
$$

The first claim follows by translating (12) back to a differential equation; the rational substitution and prefactor in the second preserve a finite-order rational-coefficient equation by the chain rule.

Choose an interior point of $(0,4)$ away from the finitely many singularities of that hypothetical equation. The two locally continued branches of $F$ have jump

$$
F_+(y)-F_-(y)=-2\pi i\,\varrho(y).
\tag{14}
$$

Both branches satisfy the same linear differential equation, so their difference would make the density germ D-finite. But a solution of such an equation is analytic at every ordinary point of the equation, and the rational coefficients have only finitely many finite singularities. This contradicts the infinitely many poles in (9). Equations (11)–(14) prove (3), and also show directly that the complete physical moment sequence $M_n$ is not P-recursive.

## Consequence for the signed cutoff tail

Use the physical first coefficient $f=f_1$ and valid ray $\phi=5\pi/6$. At rank two, the retained tail is

$$
\mathcal T_2(A)=\frac{e^{i\phi}}f\int_A^\infty
e^{-e^{i\phi}t/f}B_2(e^{i\phi}t)\,dt.
\tag{15}
$$

It is absolutely convergent at fixed rank and has derivative

$$
\mathcal T_2'(A)
=-\frac{e^{i\phi}}f
e^{-e^{i\phi}A/f}B_2(e^{i\phi}A).
\tag{16}
$$

If $\mathcal T_2$ satisfied a finite-order linear rational-coefficient equation in $A$, its derivative would be D-finite. Multiplication by the displayed exponential inverse and the linear change of variable would then make $B_2$ D-finite, contradicting (3). Therefore the actual complete signed tail does not admit this scalar closure either.

## Why the finite native jet is unaffected

This obstruction concerns the untruncated complete source. It does not rule out a finite operator preserving the prescribed nome degree. In this paragraph $B_2(p,s)$ denotes (2) before the nome is evaluated at $p_*$. Along the native curve, $f_m(p)=O(p^m)$, and

$$
|\operatorname{Tr}U^m|^2
=2+2T_m((y-2)/2)
$$

has degree $m$ in $y$. Consequently

$$
P_D(y)=\left(T_D e^{\mathcal H_2(p,y)}\right)(p_*)
$$

is an actual polynomial of degree at most $D$. If

$$
\mathcal L_s=s\frac{d^2}{ds^2}+\frac d{ds},
\qquad
B_{2,0}(s)=\int_0^4I_0(2\sqrt{sy})\,d\mu_2(y),
$$

then $\mathcal L_s I_0(2\sqrt{sy})=yI_0(2\sqrt{sy})$ gives the exact finite-jet identity

$$
\boxed{
(T_DB_2)(p_*,s)=P_D(\mathcal L_s)B_{2,0}(s).
}
\tag{17}
$$

The elementary rank-two Toeplitz evaluation is $B_{2,0}(s)=I_0(2\sqrt s)^2-I_1(2\sqrt s)^2$, so the base and every finite expression in (17) are D-finite. All operations in (17) are finite. In particular the native choice $D=348N^2$, specialized here to $N=2$, is not obstructed. The full meromorphic bath can arise as a limit of these polynomial operators without the limit being D-finite.

The result excludes only a finite-order linear scalar ODE with rational coefficients, or an equivalent polynomial-coefficient recurrence for the complete moments. It does not exclude nonlinear equations, equations with elliptic or other meromorphic coefficients, additional insertion variables, difference equations, or finite native-degree approximations. It supplies no estimate on the signed intermediate-trace integral and no extension of the controlled linear auxiliary core. Its use is to distinguish an unavailable exact scalar closure from the finite operator route that retains the native degree cutoff.
