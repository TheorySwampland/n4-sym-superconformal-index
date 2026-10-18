# A controlled fifth-root group

Date: 2026-10-18. At the finite-period benchmark, a complete five-orbit of spectators has a positive conditional kernel with an explicit Haar limit. Its fifteen conditional Bethe roots have a finite grouped limit despite cubic degeneration of their Jacobians. The cross kernel of an actual radial scalar string also has a controlled limit on a compatible contour. These are conditional statements: internal string residues, Cartan factors, Weyl normalization, and the signed remaining integral are not replaced by positive quantities. The finite conditional residue identity used here is in [finite-beta-monodromy.md](finite-beta-monodromy.md).

## Exact orbit kernel

Use

$$
\beta=\frac{\pi}{\sqrt{15}},\quad
\zeta=e^{2\pi i/5},\quad p=e^{-\beta-\pi i/5},\quad
a=\zeta r,\quad b=\zeta^2p r^{-1/2},\quad 0<r<1.
\tag{1}
$$

Thus $ab^2=p^2$. Write $W_r(U)=\Gamma_e(aU^{\pm1};p,p)\Gamma_e(bU^{\pm1};p,p)^2/\Gamma_e(U^{\pm1};p,p)$. For five fixed spectators $v\zeta^j$, gamma multiplication gives exactly

$$
\prod_{j=0}^4W_r\!\left(\frac{y}{v\zeta^j}\right)
=F_A\!\left((y/v)^5\right),\qquad
A=r^5,\quad P=p^5=-e^{-5\beta},\quad B=b^5=P A^{-1/2},
\tag{2}
$$

where

$$
F_A(X)=\frac{\Gamma_e(AX^{\pm1};P,P)
\Gamma_e(BX^{\pm1};P,P)^2}{\Gamma_e(X^{\pm1};P,P)}.
\tag{3}
$$

All three parameters $A,B,P$ are real. Consequently $F_A(X)\ge0$ for $|X|=1$, with values at removable singularities understood by continuity. Define $\delta=1-A$ and assume $1/2\le A<1$. The exact scalar separation is

$$
F_A(X)=S_A(X)e^{L_A(X)},\qquad
S_A(X)=\frac{(1-X)(1-X^{-1})}{(1-AX)(1-A/X)},
\quad
L_A(X)=\sum_{m\ge1}\frac{g_m}{m}(X^m+X^{-m}),
\tag{4}
$$

$$
g_m=(1-A^m)\left[1-\frac{(1-B^m)^2}{(1-P^m)^2}\right].
\tag{5}
$$

This is a full-mode estimate. Put $t=A^{m/2}$ and $z=P^m$. Then

$$
g_m=\frac{z(1-t)^2(1+t)}{t(1-z)^2}
\left(2-\frac{z(1+t)}t\right).
\tag{6}
$$

Since $|P|<1/50$, $q=\sqrt2|P|<0.03$, and $1-t\le m\delta$,

$$
|g_m|\le\frac{4m^2\delta^2q^m(1+q^m)}{(1-|P|)^2},\qquad
\|L_A\|_\infty
\le\frac{8\delta^2}{0.98^2}
\left(\frac{0.03}{0.97^2}+\frac{0.0009}{0.9991^2}\right)
<\frac{\delta^2}{3}.
\tag{7}
$$

The norm in (7) is on the unit circle. In particular, no unbounded-frequency remainder is suppressed in this estimate.

## Conditional operator

With normalized Haar measure $d\mu$, the Poisson-kernel identity gives

$$
S_A(e^{i\theta})=\frac1A-
\frac{\delta}{A(1+A)}\mathcal P_A(\theta),\qquad
\int\mathcal P_A\,d\mu=1,\quad\mathcal P_A\ge0.
\tag{8}
$$

Hence

$$
\int S_A\,d\mu=\frac{2}{1+A},\quad
0\le S_A\le A^{-1},\quad
\|S_A-1\|_1\le\frac{\delta}{A}\left(1+\frac1{1+A}\right),
\quad
\int(1-S_A)_+\,d\mu\le\frac{\delta}{A(1+A)}.
\tag{9}
$$

Combining (7)--(9) proves the concrete bounds

$$
e^{-\delta^2/3}\frac2{1+A}
\le T_A:=\int F_A\,d\mu
\le e^{\delta^2/3}\frac2{1+A},\qquad
T_A=1+\frac\delta2+O(\delta^2),
\tag{10}
$$

$$
\|F_A-1\|_1\le4\delta,\qquad
\|F_A\|_\infty\le A^{-1}e^{\delta^2/3}.
\tag{11}
$$

For example, the residual contribution to the first estimate in (11) is at most $(4/3)e^{1/12}\delta^2/3<0.242\delta$, while the scalar contribution is at most $10\delta/3$. Therefore every bounded test function on the original conditional circle satisfies

$$
\left|\int F_A((y/v)^5)\phi(y)\,d\mu(y)
-\int\phi(y)\,d\mu(y)\right|
\le4\delta\|\phi\|_\infty,\qquad |v|=1.
\tag{12}
$$

For $q$ complete orbits, telescoping products gives the same statement with right side

$$
4q\delta A^{-(q-1)}e^{(q-1)\delta^2/3}\|\phi\|_\infty.
\tag{13}
$$

Thus this conditional operation is close to free Haar integration when $q=O(N)$ and $\delta=O(N^{-2})$.

## Grouped Bethe root

The nome-$P$ multiplier is

$$
\mathcal R_A(X)=\frac{F_A(PX)}{F_A(X)}
=\frac{\theta(AX;P)\theta(A^{-1/2}X;P)^2}
{\theta(A^{-1}X;P)\theta(A^{1/2}X;P)^2}.
\tag{14}
$$

For $1/2\le A<1$, it has degree three on $\mathbb C^*/P^{\mathbb Z}$. Its three roots of $\mathcal R_A=1$ are precisely

$$
X=-1,\qquad X=\sqrt P,\qquad X=-\sqrt P.
\tag{15}
$$

Theta inversion proves the first equality; $X^2=P$ and theta quasiperiodicity prove the other two. They are distinct, so degree three proves simplicity and exhausts the roots. The map $y\mapsto(y/v)^5$ from $\mathbb C^*/p^{\mathbb Z}$ to $\mathbb C^*/P^{\mathbb Z}$ has degree five. The fifteen conditional roots therefore form three groups of five. The finite conditional residue formula reduces exactly to

$$
T_A=-\sum_{X\in\{-1,\sqrt P,-\sqrt P\}}
\frac{F_A(X)}{X\mathcal R_A'(X)}.
\tag{16}
$$

Root representatives may be shifted by $P$ without changing the summands. As in the linked contour note, a small initial displacement of the conditional circle avoids roots lying on its boundary.

This is more singular termwise than a simple root collision. Put $\lambda=\log A$ and $D=X\partial_X$. Away from the theta divisor,

$$
\log\mathcal R_A(X)
=\frac{\lambda^3}{4}D^3\log\theta(X;P)+O(\lambda^5).
\tag{17}
$$

The linear term cancels by balance. The third logarithmic derivative is proportional to the derivative of the Weierstrass elliptic function, whose three simple zeros are the nontrivial two-torsion points (15). Thus the Jacobians in (16) vanish cubically; their individual reciprocals diverge cubically. Equation (10) controls their complete signed sum and proves its limit is one. At $A=1$, the multiplier is identically one, so division by $1-\mathcal R_A$ before grouping would discard this finite free contribution.

## Radial scalar string

An actual scalar residue has spectators $v a^j$, not $v\zeta^j$. Only the cross interaction with another coordinate is considered here; evaluating the string's internal pair density itself would hit its defining poles. Write

$$
H_A(u)=\prod_{j=0}^4W_r(u/a^j),\qquad u=y/v,
\quad h_m=1-\frac{(1-b^m)^2}{(1-p^m)^2}.
\tag{18}
$$

The scalar and regular factors both telescope exactly:

$$
H_A(u)=\mathcal S_A(u)e^{\mathcal L_A(u)},\qquad
\mathcal S_A(u)=\frac{(1-a^{-4}u)(1-u^{-1})}
{(1-au)(1-A/u)},
\tag{19}
$$

$$
\mathcal L_A(u)=\sum_{m\ge1}\frac{h_m(1-A^m)}m
\bigl[(a^{-4}u)^m+u^{-m}\bigr].
\tag{20}
$$

Assume $A\ge0.9$ and $|v|=1$. The two scalar endpoint poles are $u=A$ and $u=a^{-1}$. Neither lies between $|u|=r^2$ and $|u|=1$. The regular series is holomorphic throughout this closed annulus. Thus the conditional contour can be moved to $y=r^2z$, $|z|=1$, provided the remaining test factor is holomorphic in the swept annulus.

On this centered contour, with $|w|=1$,

$$
\mathcal S_A(r^2w)=f(\zeta w)f(w^{-1}),\qquad
f(w)=\frac{1-r^{-2}w}{1-r^3w},\qquad
|f(w)|\le A^{-1/2}.
\tag{21}
$$

The last inequality follows by squaring: its difference is $(1-r)(1-r^5)\ge0$. In particular, $\|\mathcal S_A\|_\infty\le A^{-1}$. Also

$$
\|\mathcal S_A-1\|_1
\le(1+A^{-1/2})\delta r^{-2}
\int\frac{d\mu(w)}{|1-r^3w|}
\le3\delta\log(8/\delta).
\tag{22}
$$

For the final bound, $1-r^3\ge3\delta/5$ and $r^3\ge0.9$; integrating $[(1-r^3)^2+4r^3\theta^2/\pi^2]^{-1/2}$ bounds the displayed integral by $\log(8/\delta)$.

The regular estimate is again over all modes. Set $s=|p|<0.45$ and $q=sA^{-1/2}<0.475$. Then

$$
\sum_{m\ge1}|h_m|r^{-2m}
\le\frac1{(1-s)^2}
\left(\frac{4q}{1-q}+\frac{2q^2}{1-q^2}\right)<14,
\qquad
\|\mathcal L_A\|_\infty\le28\delta<30\delta.
\tag{23}
$$

Here $(1-A^m)/m\le\delta$. Consequently the pulled-back string kernel on the centered circle satisfies

$$
\|H_A(r^2\cdot)\|_\infty\le e^{32\delta},\qquad
\|H_A(r^2\cdot)-1\|_1
\le10e^{30\delta}\delta\log(8/\delta).
\tag{24}
$$

For $q$ strings with unit-modulus centers, the same contour works for every cross kernel. Against a test function holomorphic in $r^2\le|y|\le1$, the conditional integral differs from its free integral by at most

$$
10q\delta\log(8/\delta)e^{32q\delta}
\sup_{|y|=r^2}|\phi(y)|.
\tag{25}
$$

This is $O(\log N/N)$ times the test norm when $q=O(N)$ and $\delta=O(N^{-2})$. Without holomorphic contour transport, (24) is still a statement for arbitrary bounded tests on the centered circle; it is not such a statement for arbitrary bounded tests on a different circle.

## Complete radial-string center integral

Two actual five-strings have an especially simple cross interaction. For $x=v/w$, the exact scalar identity is

$$
\prod_{i,j=0}^4S_a(xa^{i-j})
=a^{-25}\frac{(1-x)^2}{(1-Ax)(1-A^{-1}x)}
=A^{-4}S_A(x).
\tag{26}
$$

Indeed $S_a(U)=a^{-1}(1-U)^2/[(1-aU)(1-a^{-1}U)]$, and the discrete second difference of the triangular multiplicity $5-|i-j|$ cancels every factor except the two endpoints and the central double zero. The full regular cross logarithm has coefficients

$$
\prod_{i,j=0}^4W_r(xa^{i-j})
=A^{-4}S_A(x)\exp\!\left[
\sum_{m\ge1}\frac{c_m}{m}(x^m+x^{-m})\right],
\qquad
c_m=\frac{h_m a^{-4m}(1-A^m)^2}{1-a^m}.
\tag{27}
$$

The apparent small denominator is harmless uniformly in the mode. If $5\nmid m$, $|1-a^m|\ge\sin(2\pi/5)>0.95$. If $5\mid m$, set $t=r^{m/2}$ and $z=p^m$; then balance gives the exact cancellation

$$
\frac{h_m}{1-a^m}
=\frac{z}{t(1+t)(1-z)^2}
\left(2-\frac{z(1+t)}t\right).
\tag{28}
$$

For $A\ge0.9$, both cases yield

$$
\left|\frac{h_m a^{-4m}}{1-a^m}\right|
\le21q_*^m,\qquad q_*=|p|A^{-9/10}<\frac12,
\quad
2\sum_{m\ge1}\frac{|c_m|}{m}
\le42\delta^2\frac{q_*}{(1-q_*)^2}<90\delta^2.
\tag{29}
$$

Let $\mathcal J_M$ denote the integral over unit-modulus centers of the product of these complete cross interactions, excluding internal string residues. The scalar center integral is exactly

$$
\mathcal J_M^{(0)}
=A^{-4\binom M2}\int_{\mathbb T^M}\prod_{i<j}S_A(v_i/v_j)\,d\mu^M
=A^{-4\binom M2}\frac{M!\delta^M}{(A;A)_M},
\quad (A;A)_M=\prod_{j=1}^M(1-A^j).
\tag{30}
$$

The last equality follows from the scalar Cauchy determinant and its Fourier cycle expansion. The remaining scalar measure is positive, so the complex regular factor obeys the relative estimate

$$
\left|\frac{\mathcal J_M}{\mathcal J_M^{(0)}}-1\right|
\le\exp\!\left(90\binom M2\delta^2\right)-1.
\tag{31}
$$

For $M\delta\to0$, expansion of $1-(1-\delta)^j$ gives

$$
\log\mathcal J_M^{(0)}
=\frac94\delta M(M-1)+O(\delta^2M^3).
\tag{32}
$$

Thus if $M\sim N/5$ and $\delta N^2\to c$, the signed center factor tends to $e^{9c/100}$. In the frequently used radial scaling $r=e^{-\beta/N^2}$, one has $c=5\beta$ and this limit is $e^{9\beta/20}$. Equation (31) gives a vanishing relative error, rather than only an upper bound on its modulus.

The diagonal normalization matters for the internal regular factor. Set $g_m=(1-a^m)h_m$, $G=\sum_m g_m/m$, and $V_m=\sum_{j=1}^M v_j^m$. On $N=5M$ complete strings, the pair-only regular exponent is

$$
\sum_{m\ge1}\frac{c_mV_mV_{-m}}m-NG.
\tag{33}
$$

The full $U(N)$ regular source includes the diagonal factor $e^{NG}$ and is therefore $\sum_m c_mV_mV_{-m}/m=O(\delta^2M^2)$ uniformly on these centers. With the $SU(N)$ diagonal factor $e^{(N-1)G}$, the remaining multiplier is $e^{-G}$ times this small source. The pair-only within-string source is not itself $O(\delta^2)$: it is $\sum_m(c_m-5g_m)/m$. No internal residue constant or Weyl combinatorial factor has been included in (30)--(33).

## Orbit center integral and limit of scope

For $M$ imposed complete root orbits, their mutual cross interaction is

$$
\mathcal G_M(A)=\int_{\mathbb T^M}
\prod_{i<j}F_A(X_i/X_j)^5\,d\mu(X_1)\cdots d\mu(X_M).
\tag{34}
$$

Positivity, (9), and $\prod_k(1-d_k)\ge1-\sum_kd_k$ for $0\le d_k\le1$ imply

$$
e^{-\frac53\binom M2\delta^2}
\left[1-\frac{5\binom M2\delta}{A(1+A)}\right]
\le\mathcal G_M(A)
\le\left(A^{-1}e^{\delta^2/3}\right)^{5\binom M2},
\tag{35}
$$

when the lower bracket is positive. If $M=\lfloor N/5\rfloor$ and $A=e^{-5\beta/N^2}$, these bounds tend to $1-\beta/4>0$ and $e^{\beta/2}$ respectively. Thus the imposed orbit-center integral has no $N^2$ pressure in this scaling. It is not a residue-cycle contribution or a lower bound for the full index: internal factors and the measure transverse to the orbit manifold are absent from (34).

Finally, arbitrary spectators still have genuine conditional scalar pinches. An inside pole $y=av_i$ and an outside pole $y=v_j/a$ approach the same unit-circle point when $v_j/v_i\to\zeta^2$. A test factor with such poles can obstruct the contour move in (25). A closed chain of scalar relations at the limit requires $\zeta^\ell=1$, hence length divisible by five, but this algebraic observation alone does not estimate the signed multivariable pinch. Ordinary collisions of Bethe roots away from physical poles are handled by grouping the corresponding residues on a fixed enclosing contour. Equations (10)--(17) additionally control one explicit degenerating continuous Bethe locus; they do not provide a uniform bound over arbitrary moving spectator configurations.
