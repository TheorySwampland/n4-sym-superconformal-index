# Uniform Weyl bound in a vertical modulus strip

Date: 2026-10-20. Write

$$
\tau=2m-1,\qquad
m=\left(\frac{1-q}{1+q}\right)^2,\qquad
\kappa=\frac1{4\pi^2}.
$$

For every complex \(\tau\) with \(|\operatorname{Re}\tau|\le1/4\), the normalized Weyl function avoids both \(i\pi\) and \(-i\pi\) throughout the closed disk \(|h|\le\kappa\). The bound is uniform in the unbounded variable \(\operatorname{Im}\tau\).

Consequently every nonzero solution of \(D_{\rm r}^2=D_{\rm c}^2\) in this strip satisfies \(|h|>\kappa\). Either higher target character additionally requires \(hD_{\rm c}^2=-\kappa\), so it must satisfy

$$
\boxed{
|h|>\kappa,\qquad
|D_{\rm r}|=|D_{\rm c}|<1,\qquad
\operatorname{Im}\tau\,\operatorname{Im}h<0.
}
\tag{1}
$$

The strict sign condition excludes the same-sign joint parameter sector, including its boundary. It is not an exclusion of an entire open region in the \(\tau\)-plane: the opposite-sign sector remains. This derivation is complete within the existing determinant and marking convention and awaits independent review.

## Half-interval inverse

Use the normalization of [the Weyl reduction](complex-gap-weyl-transmission.md):

$$
p_\tau(x)=x(1-\tau x),\qquad
w(x)=\frac2{1-x^2},\qquad 0<x<1.
$$

Let \(A_\tau\) be the realization of

$$
A_\tau f=-w^{-1}(p_\tau f')'
$$

in \(\mathcal H=L^2((0,1),w(x)\,dx)\), with zero logarithmic flux at zero and the vanishing endpoint condition at one. Its inverse has the Green kernel

$$
K_\tau(x,y)=
\int_{\max(x,y)}^1\frac{ds}{s(1-\tau s)}
\tag{2}
$$

relative to \(w(y)\,dy\). Define \(T:\mathcal H\to L^2((0,1),ds)\) by

$$
(Tf)(s)=\frac1{\sqrt s}\int_0^s w(y)f(y)\,dy.
$$

Then

$$
K_\tau=T^*M_{(1-\tau s)^{-1}}T,
\qquad
\|T\|_{\mathrm{HS}}^2
=\int_0^1\frac1s\log\frac{1+s}{1-s}\,ds
=\frac{\pi^2}{4}.
\tag{3}
$$

Fix \(0\le\rho<1\) and suppose \(|\operatorname{Re}\tau|\le\rho\). Since \(|1-\tau s|\ge1-\rho\),

$$
\boxed{
\|K_\tau\|
\le\|K_\tau\|_1
\le L_\rho:=\frac{\pi^2}{4(1-\rho)}.
}
\tag{4}
$$

The same estimate holds for \(K_{-\tau}\), independently of \(\operatorname{Im}\tau\).

Let \(a_\tau(z)\) be the logarithmic coefficient of the endpoint solution with flux one at \(x=1\). The established canonical normalization is

$$
R:=D_{\rm r}=-a_\tau(h),\qquad
C:=D_{\rm c}=a_{-\tau}(-h).
\tag{5}
$$

The [normalized spectral product](complex-gap-real-spectral-product.md#exact-fredholm-normalization) gives, on the real interval, \(a_\tau(z)=\det(I-zK_\tau)\). Both sides are holomorphic in \(\tau\) on \(|\operatorname{Re}\tau|<1\), by (2)–(3) and the endpoint equation. The identity theorem therefore gives

$$
a_\tau(z)=\det(I-zK_\tau)
=\prod_j\left(1-\frac{z}{\alpha_j(\tau)}\right).
\tag{6}
$$

Here \(\alpha_j(\tau)\) are the nonzero boundary eigenvalues, with algebraic multiplicity. The product is the trace-class Fredholm product, so there is no extra exponential factor.

## Spectral modulus in the same-sign sector

For an eigenfunction with eigenvalue \(\alpha\), integration by parts gives

$$
\alpha\int_0^1w|f|^2\,dx
=\int_0^1x|f'|^2\,dx
-\tau\int_0^1x^2|f'|^2\,dx.
\tag{7}
$$

Both derivative integrals are strictly positive, and the second is strictly smaller than the first. If \(\tau=r+it\), \(|r|<1\), it follows that

$$
\operatorname{Re}\alpha_j(\tau)>0,\qquad
\operatorname{sign}\operatorname{Im}\alpha_j(\tau)
=-\operatorname{sign}t
\quad(t\ne0).
\tag{8}
$$

There is at least one such eigenvalue. Indeed, (3) gives

$$
\operatorname{tr}K_\tau
=\int_0^1
\frac{\log[(1+s)/(1-s)]}{s(1-\tau s)}\,ds,
\qquad
\operatorname{Re}\operatorname{tr}K_\tau>0,
\tag{9}
$$

because \(\operatorname{Re}(1-\tau s)>0\). The trace-class eigenvalue trace formula rules out an empty nonzero spectrum. This also avoids assuming that a compact nonselfadjoint operator has a nonzero eigenvalue merely because it is nonzero.

Now take \(t\ge0\), \(h=u+iv\ne0\), and \(v\ge0\). Denote the right eigenvalues by \(\alpha_j=\alpha_j(\tau)\) and the complementary eigenvalues by \(\beta_j=\alpha_j(-\tau)\). They satisfy

$$
\operatorname{Re}\alpha_j,\operatorname{Re}\beta_j>0,
\qquad
\operatorname{Im}\alpha_j\le0,\quad
\operatorname{Im}\beta_j\ge0.
$$

If \(u\le0\), then \(\operatorname{Re}(h/\alpha_j)\le0\), so every factor satisfies

$$
\left|1-\frac h{\alpha_j}\right|^2
=1-2\operatorname{Re}\frac h{\alpha_j}
+\left|\frac h{\alpha_j}\right|^2>1.
$$

Thus \(|R|>1\). If \(u\ge0\), then \(\operatorname{Re}(h/\beta_j)\ge0\), and the factors of \(C=\prod_j(1+h/\beta_j)\) instead give \(|C|>1\). Local uniform convergence of the products and the existence of a nonzero eigenvalue preserve the strict inequalities. In either case,

$$
\boxed{
|R|=|C|,\quad t\ge0,\quad v\ge0,\quad h\ne0
\quad\Longrightarrow\quad |R|=|C|>1.
}
\tag{10}
$$

Conjugation proves the same statement when \(t\le0\) and \(v\le0\). The argument includes either real boundary. Under the higher-target normalization \(|h||C|^2=\kappa\), (10) would force

$$
|h|<\kappa.
\tag{11}
$$

## Resolvent comparison with zero energy

The flux-one Weyl solution at zero energy is

$$
\psi_\tau(x,0)
=\log x+\log(1-\tau)-\log(1-\tau x).
\tag{12}
$$

The logarithms are the branches continued from real \(-1<\tau<1\); in the present strip their arguments have positive real part. Set

$$
H_\tau(h)=M_\tau(h)-M_{-\tau}(-h),\qquad
H_\tau(0)=H_0(\tau)
=\log(1+\tau)-\log(1-\tau).
\tag{13}
$$

The established upper-detour formula and its square identity are

$$
D_{\rm s}=hCR[H_\tau(h)-i\pi],
$$
$$
H_\tau(h)^2+\pi^2
=\frac{C^2-R^2}{hC^2R^2}.
\tag{14}
$$

In particular, \(H=i\pi\) is the upper-detour condition. The other higher target gives \(H=-i\pi\) after imposing the central normalization. Below, both values are excluded simultaneously.

For \(|h|L_\rho<1\), the flux-normalized solutions obey

$$
\psi_\tau(\,\cdot\,,h)
=(I-hK_\tau)^{-1}\psi_\tau(\,\cdot\,,0).
\tag{15}
$$

The difference of the two solutions has zero logarithmic flux, which justifies use of \(K_\tau\) despite the individual logarithmic behavior at zero. The bilinear Lagrange identity at fixed complex \(\tau\) then gives

$$
\begin{aligned}
H_\tau(h)-H_0(\tau)
=h\int_0^1w\bigl[
&\psi_\tau(x,h)\psi_\tau(x,0)\\
&+\psi_{-\tau}(x,-h)\psi_{-\tau}(x,0)
\bigr]\,dx.
\end{aligned}
$$

This identity has no conjugation, because the two solutions use the same coefficient \(p_\tau\) on each half interval. Cauchy–Schwarz and (4)–(15) give

$$
\boxed{
|H_\tau(h)-H_0(\tau)|
\le\frac{|h|N_0(\tau)}{1-|h|L_\rho},
}
\tag{16}
$$

where

$$
N_0(\tau)=
\int_0^1w\left(
|\psi_\tau(x,0)|^2+
|\psi_{-\tau}(x,0)|^2
\right)\,dx.
$$

No restriction on the argument of \(h\) is used in (15)–(16).

## Uniform comparison with the nearest target value

Put \(b=1-\rho\). First suppose \(t=\operatorname{Im}\tau>0\) and write \(a=b/t\). Equation (12) can be expressed as an integral, giving

$$
|\psi_{\pm\tau}(x,0)|
\le\int_x^1\frac{ds}{s\sqrt{b^2+t^2s^2}}
=\frac1b\left[
\operatorname{arsinh}\frac ax-\operatorname{arsinh}a
\right].
$$

Consequently,

$$
N_0(\tau)\le\frac4{b^2}I(a),\qquad
I(a)=\int_0^1
\frac{[\operatorname{arsinh}(a/x)-\operatorname{arsinh}a]^2}
{1-x^2}\,dx.
\tag{17}
$$

Since \(|r|\le\rho\),

$$
\begin{aligned}
\pi-\operatorname{Im}H_0(\tau)
&=\arctan\frac{1+r}{t}
+\arctan\frac{1-r}{t}\\
&\ge2\arctan a.
\end{aligned}
\tag{18}
$$

Also \(0<\operatorname{Im}H_0(\tau)<\pi\), so \(i\pi\) is the nearer of the two target values. In particular, for

$$
d(\tau)=\min\{|H_0(\tau)-i\pi|,\,
|H_0(\tau)+i\pi|\},
$$

one has \(d(\tau)\ge2\arctan a\).

An elementary bound sufficient for all \(a>0\) is

$$
\boxed{
\frac{I(a)}{\arctan a}\le\frac{4K}{\pi},
\qquad
K=\frac{2\pi^2}{3}+1-\log2.
}
\tag{19}
$$

For completeness, when \(0<a\le1\), split the integral at \(x=1/2\). On the first part, discard the subtracted positive constant and use

$$
\int_0^\infty\operatorname{arsinh}(a/x)^2\,dx
=\frac{\pi^2a}{2}.
$$

This gives a contribution at most \(2\pi^2a/3\). On the second part,

$$
\operatorname{arsinh}(a/x)-\operatorname{arsinh}a
\le a(1/x-1),
$$

and hence the contribution is at most

$$
a^2\int_{1/2}^1\frac{1-x}{x^2}\,dx
=a^2(1-\log2).
$$

Thus \(I(a)\le Ka\), while \(\arctan a\ge\pi a/4\). For \(a\ge1\), the difference of inverse hyperbolic sines is at most \(-\log x\), so

$$
I(a)\le\int_0^1\frac{\log^2x}{1-x^2}\,dx
=\frac74\zeta(3)<K,
$$

and \(\arctan a\ge\pi/4\). This proves (19).

Combining (17)–(19),

$$
\boxed{
\frac{N_0(\tau)}{d(\tau)}
\le\frac{8K}{\pi(1-\rho)^2}.
}
\tag{20}
$$

The limit \(t=0\) is included by continuity. Conjugation proves the same estimate for \(t<0\), with \(-i\pi\) the nearer target value. The estimate tracks the shrinking distance to \(\pm i\pi\) as \(|t|\to\infty\); it does not use a positive uniform lower bound for that distance.

## Explicit disk and higher-target consequence

Take \(\rho=1/4\). Then \(b=3/4\), \(L_\rho=\pi^2/3\), and

$$
\kappa L_\rho=\frac1{12}.
$$

For every \(|h|\le\kappa\), (16) and (20) give

$$
\boxed{
\frac{|H_\tau(h)-H_0(\tau)|}{d(\tau)}
\le
\frac{128K}{33\pi^3}
=0.8614906766\ldots<1.
}
\tag{21}
$$

The strict inequality can be checked without decimal arithmetic: \(\log2>2/3\) and \(\pi>3\) imply

$$
\frac{128K}{33\pi^3}
<
\frac{128(2\pi^2+1)}{99\pi^3}
<
\frac{2432}{2673}<1.
$$

Thus \(H_\tau(h)\ne\pm i\pi\) on the entire closed disk. The same disk has no zero of \(R\) or \(C\), because \(|h|L_\rho<1\). For \(0<|h|\le\kappa\), equation (14) therefore gives \(R^2\ne C^2\).

The exclusion of \(h=0\) from that last statement is essential: \(R(0)=-1\) and \(C(0)=1\), so their squares do agree there. The numerator in (14) has the compensating factor \(h\); the meromorphic expression is removable at zero, and its value does not imply \(H_0(\tau)=\pm i\pi\).

Every higher target requires

$$
R^2=C^2,\qquad hC^2=-\kappa.
$$

It follows first from (21) that \(|h|>\kappa\), and then from the second equation that \(|R|=|C|<1\). This contradicts (10) whenever the imaginary parts of \(\tau\) and \(h\) have the same weak sign. Hence (1) follows, including the exclusion of either zero imaginary part.

In the modulus variable, the strip is

$$
\frac38\le\operatorname{Re}m\le\frac58.
$$

For \(q\) in the marked reference domain, \((1-q)/(1+q)\) has positive real part, so \(\operatorname{Im}m\) has the opposite sign from \(\operatorname{Im}q\). Therefore any remaining higher target in this strip must have

$$
\operatorname{sign}\operatorname{Im}h
=\operatorname{sign}\operatorname{Im}q\ne0.
$$

The result supplies an explicit spectral disk and a global sign restriction over an unbounded vertical strip. It does not control candidates in the opposite-sign \((\tau,h)\) sector, and it does not by itself thicken the full exclusion on the vertical line \(\operatorname{Re}m=1/2\) into an endpoint-only open neighborhood.
