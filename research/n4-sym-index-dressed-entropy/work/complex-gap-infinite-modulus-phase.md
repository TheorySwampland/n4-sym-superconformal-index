# Short-pair phase at infinite modulus

Date: 2026-10-22. The actual short-pair determinant has a large-spectral cosine asymptotic uniform as \(m\to\infty\). Its phase uses the exact reciprocal elliptic period \(2\mathsf K(1/m)\), with no restriction on how quickly \(h/m\) grows relative to \(m\).

Put
$$
s=\frac1m,\qquad \lambda=\frac hm=k^2,\qquad
\ell_{\rm s}(s)=2\mathsf K(s).
$$
There are \(\delta,A,K>0\) such that
$$
\boxed{
\left|S_{\rm loc}(m,h)-\frac{\cos(\ell_{\rm s}(s)k)}{\pi}\right|
\le\frac A{|k|}e^{|\operatorname{Im}(\ell_{\rm s}(s)k)|}
}
\tag{1}
$$
for \(0<|s|<\delta\) and every complex \(k\) with \(|k|\ge K\). Every sufficiently large higher target therefore satisfies
$$
\boxed{|\operatorname{Im}(\ell_{\rm s}(s)k)|\le\log4.}
\tag{2}
$$
After choosing the sign of \(k\), this places \(k\) in an arbitrarily fixed small right sector for independent sufficiently small-\(s\) and large-\(k\) thresholds. It supplies the spectral sector for the separate long-determinant growth theorem.

## Exact reciprocal scalar problem

The [natural-scale reduction](complex-gap-infinite-modulus-natural-scale.md) gives
$$
-(p_\zeta(t)V_t)'=\lambda\frac{V}{t(1-t)},\qquad
p_\zeta(t)=(1-\zeta t)(1+\zeta(1-t)),\qquad \zeta^2=s,
\tag{3}
$$
with \(V(0)=0\), \(p_\zeta(0)V_t(0)=-\lambda\), and \(S_{\rm loc}=V(1)\).

The exact Möbius substitution
$$
t=\frac{(1+\zeta)r}{1+\zeta r},\qquad
r=\frac{t}{1+\zeta-\zeta t}
\tag{4}
$$
fixes the endpoints and gives
$$
p_\zeta(t)=\frac{(1+\zeta)(1-sr)}{(1+\zeta r)^2},\qquad
\frac{dt}{dr}=\frac{1+\zeta}{(1+\zeta r)^2},\qquad
\frac1{t(1-t)}=\frac{(1+\zeta r)^2}{(1+\zeta)r(1-r)}.
$$
Consequently (3) becomes exactly
$$
\boxed{
-\bigl((1-sr)V_r\bigr)'=\lambda\frac{V}{r(1-r)},\qquad
V(0)=0,\quad V_r(0)=-\lambda.
}
\tag{5}
$$
The endpoint value \(V(1)=S_{\rm loc}\) is unchanged. For small complex \(\zeta\), the image path can be deformed to the segment \(0<r<1\), because the extra pole \(r=1/s\) stays far away. This keeps the local canonical columns and introduces no peripheral twist.

Thus dependence on \(\zeta\) only through \(s=\zeta^2\) holds at the level of the scalar equation.

## Exact period and endpoint potential

Set
$$
x(r)=\int_0^r\frac{du}{\sqrt{u(1-u)(1-su)}},\qquad
\rho(r)=\left(\frac{1-sr}{r(1-r)}\right)^{1/4},\qquad f=\rho V.
\tag{6}
$$
Branches continue from real small \(s\). The total length is exactly
$$
\ell_{\rm s}(s)=x(1)
=2\int_0^{\pi/2}\frac{d\theta}{\sqrt{1-s\sin^2\theta}}
=2\mathsf K(s),
\tag{7}
$$
and the equation is
$$
-f_{xx}+Q_s(x)f=\lambda f,\qquad Q_s=\frac{\rho_{xx}}{\rho}.
\tag{8}
$$
At \(s=0\), \(r=\sin^2(x/2)\), \(\rho=\sqrt{2/\sin x}\), and
$$
Q_0(x)=\frac3{4\sin^2x}-\frac14.
\tag{9}
$$

For small complex \(s\), the inverse map is \(r=\operatorname{sn}^2(x/2\mid s)\). Along \(x=\ell_{\rm s}(s)y\), \(0\le y\le1\), it is holomorphic in \(s\) with no extra zero or pole. Its endpoint expansions give
$$
Q_s(x)=\frac3{4x^2}+O(1),\qquad
Q_s(x)=\frac3{4(\ell_{\rm s}(s)-x)^2}+O(1),
\tag{10}
$$
at the left and right endpoints, respectively. These expansions are analytic in \(s\); the interior compact segment has no singularity. Hence
$$
\ell_{\rm s}(s)^2Q_s(\ell_{\rm s}(s)y)
-\frac3{4y^2}-\frac3{4(1-y)^2}
\tag{11}
$$
extends to a bounded function on the closed interval, uniformly in a small disk of \(s\). Its bound is independent of the spectral parameter.

## Canonical normalization

Let \(u_{\rm L},u_{\rm R}\) solve (8) with unit leading endpoint powers \(x^{3/2}\) and \((\ell_{\rm s}-x)^{3/2}\). The left canonical column gives
$$
f_{\rm L}(x)\sim-\frac{\lambda}{2\sqrt2}x^{3/2}.
$$
The right column has \(Y(1)=1,V(1)=0\), so \((1-s)V_r(1)=-\lambda\), and
$$
f_{\rm R}(x)\sim\frac{\lambda}{2\sqrt2}(\ell_{\rm s}-x)^{3/2}.
\tag{12}
$$
These coefficients are independent of \(s\): the factors involving \(1-s\) cancel between the coordinate and \(\rho\).

Reconstruction gives \(Y=-(1-sr)V_r/\lambda\). With the order \(S_{\rm loc}=\det(f_{\rm R}^{\rm vector},f_{\rm L}^{\rm vector})\),
$$
W_x(f_{\rm L},f_{\rm R})
=(1-sr)W_r(V_{\rm L},V_{\rm R})
=-\lambda S_{\rm loc}.
$$
Substituting (12),
$$
\boxed{S_{\rm loc}=\frac{\lambda}{8}W_x(u_{\rm L},u_{\rm R}).}
\tag{13}
$$
This identity extends through \(\lambda=0\) by analytic continuation and fixes the coefficient in (1).

## Uniform Bessel comparison

Both endpoints have Bessel index \(1\). Their unit-leading reference solutions are
$$
u_{\rm L}^0(x)=\frac2k\sqrt x\,J_1(kx),\qquad
u_{\rm R}^0(x)=\frac2k\sqrt{\ell_{\rm s}-x}\,
J_1(k(\ell_{\rm s}-x)).
\tag{14}
$$
Apply the endpoint Volterra comparison from [the uniform Bessel proof](complex-gap-uniform-bessel-growth.md) to (11), now with index \(1\) at both ends. Its absolute kernel estimate is uniform in the direction of \(k\); reflection \(k\mapsto-k\) covers either half-plane. At the midpoint the errors in the solution and derivative are smaller by \(O(|k|^{-1})\) than their Bessel envelopes.

The large-argument phases are \(kx-3\pi/4\) and \(k(\ell_{\rm s}-x)-3\pi/4\). Therefore
$$
W_x(u_{\rm L},u_{\rm R})
=\frac8{\pi k^2}\cos(k\ell_{\rm s})
+O\left(\frac{e^{|\operatorname{Im}(k\ell_{\rm s})|}}{|k|^3}\right),
\tag{15}
$$
uniformly for small \(s\) and all directions of large \(k\). The leading coefficient follows directly from
$$
\frac2k\sqrt x\,J_1(kx)
\sim\sqrt{\frac8\pi}\,k^{-3/2}\cos(kx-3\pi/4).
$$
Equation (13), with \(\lambda=k^2\), proves (1).

## Target phase localization

The exact marked conditions give
$$
S_{\rm loc}\in\left\{0,\frac{i}{2\pi},-\frac{i}{2\pi}\right\}.
\tag{16}
$$
Let \(v=|\operatorname{Im}(\ell_{\rm s}(s)k)|\). Equation (1) implies
$$
\sinh v\le|\cos(\ell_{\rm s}(s)k)|
\le\frac12+\frac{\pi A}{|k|}e^v.
$$
For \(|k|\ge4\pi A\), this gives \(e^v\le4\), proving (2). Choose the sign so that \(\operatorname{Re}(\ell_{\rm s}(s)k)\ge0\). Since \(\ell_{\rm s}(s)\to\pi\), sufficiently small \(s\) and large \(k\) place \(k\) in any prescribed fixed right sector.

In particular \(p=\sqrt{k^2+1/4}\), with \(p/k\to1\), lies in the sector \(|\arg p|\le\pi/8\) after taking a smaller fixed sector for \(k\). This is the shifted spectral parameter of the long-interval equation.

The exact period is essential. Replacing \(\ell_{\rm s}(s)\) by \(\pi\) introduces a phase error \(O(|s k|)\), which need not tend to zero when \(|h/m|\to\infty\). No such replacement is made here.
