# Full hook bound at positive mode parameters

The complete signed hook trace has an actual coefficient-norm bound when \(M_m=(1-q^m)(1-u^m)\) is positive real for every mode. This includes all real \(q,u\in(-1,1)\) and the conjugate slice \(u=\overline q\), \(|q|<1\). The finite-rank bound is uniform in rank and retains the full source and scalar prefactor. It implies absolute \((\xi,h,z)\) coefficient convergence throughout \(H(1+T)<1\), and an all-hook character estimate with only a polynomial loss in the external degree.

Combining that polynomial estimate with the frozen growing-tail theorem gives every universal tail base \(B>1\) on these parameter slices. Only this final removal of the polynomial loss uses the raw Macdonald multiplication lemma underlying the growing-tail theorem. There is no joint coefficient norm in \(q,u\) here. These new deductions await independent review.

## Parameter and norm

Fix \(|q|,|u|<1\) and suppose

$$
M_m=(1-q^m)(1-u^m)>0\qquad(m\ge1).
\tag{1}
$$

Both advertised slices satisfy (1). Put

$$
C_M(q,u)=\prod_{m\ge1}\max\{1,M_m^{-1}\},
\qquad
J_\rho(q,u)=(-\rho;|q|)_\infty(-\rho|u|;|u|)_\infty,
\qquad 0\le\rho<1.
\tag{2}
$$

The first product is finite because \(M_m=1+O(|q|^m+|u|^m)\). For nonnegative real \(q,u\), it is simply \(((q;q)_\infty(u;u)_\infty)^{-1}\).

Throughout, \(q,u\) are evaluated at the fixed point. The norm

$$
\|f\|_\rho=\sum_{n\ge0}|[\xi^n]f(\xi;q,u)|\rho^n
\tag{3}
$$

is only the grand-fugacity Wiener norm. Similarly, \(\|\cdot\|_{\rho,H,T}\) below is the joint coefficient norm in \(\xi,h,z\) at that same fixed parameter point.

Use the complete hook source and exact Haar representation from [ward-hook-resummation.md](ward-hook-resummation.md):

$$
A_m=h^m(1-(-z)^m),\qquad
Z_A=\prod_{m\ge1}(1-A_m)^{-1},
\qquad
\mathcal Z(s)=\prod_{m\ge1}(1-s^m)^{-1},
$$

$$
I_N(h,z;q,u)
=\mathbb E_{U(N)}
\exp\left[
\sum_{m\ge1}\frac1m
\left(1-\frac{M_m}{1-A_m}\right)|\operatorname{Tr}U^m|^2
\right],
\qquad I_0=1.
\tag{4}
$$

Write

$$
\mathcal T=1+(1+z)\mathcal H
=Z_A R_\infty\sum_{N\ge0}\xi^NI_N,
\qquad
R_\infty=(\xi;q)_\infty(\xi u;u)_\infty,
$$

$$
\mathcal H=\sum_{d\ge1}\sum_{b=0}^{d-1}h^dz^bX_{d,b},
\qquad
X_{d,b}=X_{(d-b,1^b)}.
\tag{5}
$$

The entire prefactor \(Z_A R_\infty\) is retained.

## Paired mode estimate

Let \(M>0\), \(|A|\le a<1\), and define

$$
\gamma=\max\left\{0,\operatorname{Re}\left(1-\frac{M}{1-A}\right)\right\}.
$$

Then \(0\le\gamma<1\), because \(\operatorname{Re}(1-A)^{-1}>0\). More precisely,

$$
\frac1{|1-A|(1-\gamma)}
=\max\left\{
\frac1{|1-A|},
\frac{|1-A|}{M(1-\operatorname{Re}A)}
\right\}.
\tag{6}
$$

The elementary disk estimate

$$
\frac{|1-A|}{1-\operatorname{Re}A}
\le\frac1{\sqrt{1-a^2}}
\le\frac1{1-a}
$$

follows, for example, by maximizing at \(\operatorname{Re}A=a^2\) on \(|A|=a\). Together with \(|1-A|\ge1-a\), it gives

$$
\boxed{
\frac1{|1-A|(1-\gamma)}
\le\frac{\max\{1,M^{-1}\}}{1-a}.
}
\tag{7}
$$

Keeping the positive part in \(\gamma\) is essential for this pairing. Bounding the scalar factor and Gaussian envelope separately would introduce an unnecessary product of \(1+a\).

For the actual modes, set \(H=|h|\), \(T=|z|\), and

$$
a_m=H^m(1+T^m),\qquad s=H(1+T)<1.
$$

Then \(|A_m|\le a_m\le s^m<1\). The numbers

$$
\gamma_m=\max\left\{0,\operatorname{Re}\left(1-\frac{M_m}{1-A_m}\right)\right\}
$$

are summable: their defining complex activities tend to zero geometrically.

The Haar moment inequality

$$
\mathbb E_{U(N)}|p_\lambda(U)|^2\le z_\lambda
$$

therefore gives, by expansion of a nonnegative quadratic exponential,

$$
|I_N|
\le\mathbb E_{U(N)}
\exp\left(\sum_{m\ge1}\frac{\gamma_m}{m}|p_m(U)|^2\right)
\le\prod_{m\ge1}(1-\gamma_m)^{-1}.
\tag{8}
$$

This comparison is uniform in \(N\). It uses Haar character orthogonality, as proved in [ward-finite-time.md](ward-finite-time.md#gaussian-moment-envelope), rather than a pointwise estimate of the traces by \(N\).

Multiplying (8) by the actual modulus of \(Z_A\) and applying (7) mode by mode proves

$$
\boxed{
|Z_AI_N|
\le C_M(q,u)\,\mathcal Z_2(H,T)
\le C_M(q,u)\,\mathcal Z(H(1+T)),
\qquad
\mathcal Z_2(H,T)=\prod_{m\ge1}\frac1{1-H^m(1+T^m)}.
}
\tag{9}
$$

Equation (9) holds for every \(N\ge0\) and for every complex \(h,z\) in the natural scalar domain. No term of the source or lower-rank contribution has been discarded.

## Complete grand sum

Because \(\|R_\infty\|_\rho\le J_\rho\), equation (9) implies absolute convergence of the complete grand-rank series and gives the pointwise source estimate

$$
\boxed{
\|\mathcal T(h,z;\cdot,q,u)\|_\rho
\le K_\rho(q,u)\,\mathcal Z_2(H,T)
\le K_\rho(q,u)\,\mathcal Z(H(1+T)),
\qquad
K_\rho=\frac{C_MJ_\rho}{1-\rho}.
}
\tag{10}
$$

The norm here includes every grand coefficient. The source variables on the left are evaluated complex numbers; their coefficient norm is obtained next.

The estimate is uniform as \(N\to\infty\) at each fixed strict parameter point. Its prefactor may diverge as the parameter radii approach one. This is compatible with the order of limits in the intended character estimate, but does not convert (10) into a \(q,u\) Wiener bound.

## Polynomial character estimate

There is a universal constant \(C\) such that, for all \(d\ge1\) and \(0\le b\le d-1\),

$$
\boxed{
\|X_{d,b}\|_\rho
\le C K_\rho(q,u)(d+1)^4p(d)\binom{d-1}{b}.
}
\tag{11}
$$

Here is coefficient extraction with every loss explicit. For \(d\ge1\), define

$$
F_d(z)=[h^d]\mathcal T=(1+z)P_d(z),\qquad
P_d(z)=\sum_{b=0}^{d-1}z^bX_{d,b}.
$$

The polynomials have degrees at most \(d\) and \(d-1\), respectively. Fix \(T>0\) and choose \(H=s/(1+T)\), \(0<s<1\). If \(F_{d,k}=[z^k]F_d\), two Cauchy extractions give

$$
\|F_{d,k}\|_\rho
\le K_\rho(1+T)^d s^{-d}\mathcal Z(s)\,T^{-k}.
$$

Polynomial division by \(1+z\) gives the two exact recursions

$$
X_{d,b}=\sum_{k=0}^b(-1)^{b-k}F_{d,k}
=\sum_{k=b+1}^d(-1)^{k-b-1}F_{d,k}.
\tag{12}
$$

Use the first recursion when \(T\le1\), and the second when \(T\ge1\). Each sum has at most \(d\) terms and every relevant \(T^{-k}\) is at most \(T^{-b}\). Consequently

$$
\|X_{d,b}\|_\rho
\le dK_\rho
(1+T)^dT^{-b}s^{-d}\mathcal Z(s).
\tag{13}
$$

These recursions hold in the coefficient Banach space (3); they include the column hook without an endpoint exception.

Let \(A_0=\pi^2/6\), choose \(s=e^{-\sqrt{A_0/d}}\), and use

$$
\log\mathcal Z(e^{-\varepsilon})
=\sum_{k\ge1}\frac1{k(e^{k\varepsilon}-1)}
\le\frac{A_0}{\varepsilon}.
$$

The Hardy–Ramanujan estimate, with finitely many small degrees absorbed into a universal constant, then gives

$$
s^{-d}\mathcal Z(s)\le C(d+1)p(d).
\tag{14}
$$

For \(1\le b\le d-1\), take \(T=b/(d-b)\). The probability at \(b\) for the binomial distribution with parameters \(d,b/d\) is a maximum of its \(d+1\) probabilities and hence is at least \(1/(d+1)\). Consequently

$$
(1+T)^dT^{-b}
\le(d+1)\binom db
\le(d+1)^2\binom{d-1}{b}.
\tag{15}
$$

For \(b=0\), take \(T\downarrow0\), giving the same weaker upper bound. Combining (13)–(15) proves (11). The power four is only a convenient polynomial loss, not an optimized exponent.

## Joint source coefficient norm

Equation (11) already implies an unconditional full source norm throughout the natural scalar domain. If \(s=H(1+T)<1\), then

$$
\boxed{
\|\mathcal H\|_{\rho,H,T}
\le\frac{C K_\rho(q,u)}{1+T}
\sum_{d\ge1}(d+1)^4p(d)s^d
<\infty.
}
\tag{16}
$$

Indeed, the sum over \(b\) is exactly \((1+T)^{d-1}\). Thus the entire \(\xi,h,z\) Taylor series is absolutely convergent on this domain. This conclusion uses (9) and elementary coefficient extraction; it does not depend on a growing-tail or raw Macdonald estimate.

## Universal tail base

The stronger all-hook statement is: for every fixed \(B>1\) and \(0\le\rho<1\), there is a finite \(A_B(\rho;q,u)\) such that

$$
\boxed{
\|X_{d,b}\|_\rho
\le A_B(\rho;q,u)\,p(d)\binom{d-1}{b}B^b,
\qquad d\ge1,\quad0\le b\le d-1.
}
\tag{17}
$$

The choice of \(B>1\) is independent of \(q,u\) throughout the parameter family (1). The prefactor is allowed to depend on the fixed parameter point.

For the patch, fix any \(0<\alpha<1/2\), for example \(\alpha=1/4\), and choose strict radii \(Q>|q|\), \(U>|u|\). [The generic growing-tail theorem](ward-generic-growing-tail.md), equation (3), bounds the complete joint \((\xi,q,u)\) coefficient norm by \(A_\alpha p(d)\dim\mu\) for \(b\le d^\alpha\). Evaluation at the present \(q,u\) is bounded by that norm. On either zero-parameter axis the separately proved [Hall growing-tail theorem](ward-hall-growing-tail.md) applies as well.

For \(b>d^\alpha\), use (11) and

$$
\sup_{d\ge1}(d+1)^4B^{-d^\alpha}<\infty.
$$

These two regions prove (17). The growing-tail input depends on the raw power-sum multiplication estimate in [ward-macdonald-skew.md, equation (6)](ward-macdonald-skew.md#endpoint-restriction), via the retained insertion estimate in [ward-thermal-skew-insertion.md](ward-thermal-skew-insertion.md). That dependency is part of (17); it is not required for (9)–(16).

Summing (17) also gives the simpler, though narrower, source bound

$$
\|\mathcal H\|_{\rho,H,T}
\le\frac{A_B(\rho;q,u)}{1+BT}
\left[\mathcal Z\bigl(H(1+BT)\bigr)-1\right],
\qquad H(1+BT)<1.
\tag{18}
$$

No estimate with the exact tail base \(B=1\) is asserted here. Nor do the real and conjugate parameter slices supply the full independent \(q,u\) coefficient norm needed by the generic physical hypothesis.
