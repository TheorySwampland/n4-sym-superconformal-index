# Quadratic growth of a physical root-jet norm

Date: 2026-10-18. At every fixed sufficiently large even integer scalar onset, the settled endpoint coefficient bounds force exponential growth in the square of the root-jet order. The conclusion concerns a transverse coefficient and the corresponding weighted transverse supremum or Wiener norm. It does not give a lower bound for the numerical jet at the maximizing fugacity, or at the finite fifth-root benchmark.

The inputs are the endpoint lower and all-jet bounds of [scalar-endpoint-amplitude.md](scalar-endpoint-amplitude.md), and the rank-sensitive disk estimates of [scalar-retained-residue.md, equations (38)–(45)](scalar-retained-residue.md). They are used as established results. The new deduction applies their rank loss to an intermediate normalized root jet, rather than to a scalar coefficient or a complete root residue.

## Fixed physical family

Fix a sufficiently large even integer $s$, and set

$$
d=3s-1,\qquad
\zeta=e^{2\pi i(s-1)/d},\qquad
\beta={\pi\over\sqrt{(s+1)(3s-1)}},\qquad
B={s^3-s\over2}.
\tag{1}
$$

Then $d$ is odd and $\zeta$ is primitive of order $d$. These parameters remain fixed throughout the rank and jet limits. Write

$$
P_0={\beta\over2}(s-1)^2(s+1)>0,\qquad
S_0=P_0+2\beta B
={\pi\over2}(s-1)\sqrt{(s+1)(3s-1)}.
\tag{2}
$$

The matched onset point on the positive-phase branch is

$$
p_*=q_*=e^{-\beta-i\pi/d},\qquad
z_*=w_*=e^{-\beta+i\pi(2s-1)/d},\qquad t_*=\zeta.
$$

It obeys $\zeta z_*w_*=p_*^2$. Also $z_*^{d k}=w_*^{d k}=p_*^{d k}$, so every resonant residual parameter $h_{d k}$ vanishes there. This matches the resonant cancellation of the even-$s$ physical family; the norm result below does not evaluate the jet at this one point.

Use the independent transverse variables $(z,w,p)$, with $q=tzw/p$, and define

$$
F_N(t,z,w,p)=(t;t)_N I_{U(N)}(t,z,w,p),\qquad
x=1-t^d,\qquad t(x)=\zeta(1-x)^{1/d}.
\tag{3}
$$

The root germ is the exact scalar-normalized index, with its physical source retained. Let

$$
\mathcal J_{N,j}(z,w,p)=[x^j]F_N(t(x),z,w,p).
$$

Fix $0<\eta\le1$. For positive integers $j,M$, choose

$$
m=dj,\qquad N=dM,\qquad \eta M\le j\le M,\qquad
\mathbf q_m=((m^2-1)B,(m^2-1)B,0).
\tag{4}
$$

The transverse label is integral, and its grading is $H_m=2B(m^2-1)=O_s(m^2)$. The estimates below are uniform in this range, including $j=M$; constants may depend on the fixed $s$ and $\eta$.

## Exact leading rank

Let $b_n=n(n-1)/2$ and $D_n(t)=(t;t)_n$. The polynomial rank quotient $Q_r$ satisfies the exact convolution

$$
F_N(t)=\sum_{r=0}^N W_{N,r}(t)Q_r(t),\qquad
W_{N,r}(t)=t^{-b_N+b_{N-r}}{D_N(t)\over D_{N-r}(t)}.
\tag{5}
$$

Because $N$ is divisible by $d$, the weight has root order $\lceil r/d\rceil$. Thus only $r\le m$ contributes to $\mathcal J_{N,j}$. At its largest possible rank,

$$
[x^j]W_{N,m}(t(x))
=\chi_{N,m}c_{M,j},\qquad
\chi_{N,m}=\zeta^{-b_N+b_{N-m}},\qquad
c_{M,j}=d^j{M!\over(M-j)!}.
\tag{6}
$$

Here $|\chi_{N,m}|=1$; in the present odd-$d$ family it is in fact one. Consequently this rank contributes exactly $\chi_{N,m}c_{M,j}Q_{m,\mathbf q_m}(\zeta)$ to the selected transverse coefficient of the jet, without differentiating $Q_m$.

For a lower rank, write

$$
h=m-r=da+u,\qquad0\le u<d,\qquad
V_u=\prod_{v=1}^u(1-\zeta^v),\quad V_0=1.
$$

Then $W_{N,r}$ has root order $j-a$. The leading cleared scalar weight, relative to (6), has modulus

$$
{1\over d^a(M-j+1)_a|V_u|},\qquad
(M-j+1)_a=\prod_{v=1}^a(M-j+v).
\tag{7}
$$

Indeed, $N-r=d(M-j+a)+u$, and $D_{N-r}/x^{M-j+a}$ has root value $(M-j+a)!d^{M-j+a}V_u$, whereas $D_N/x^M$ has root value $M!d^M$. At the endpoint $j=M$, the rising factorial in (7) is simply $a!$.

## Rank loss absorbs every derivative

The settled endpoint estimate supplies

$$
|Q_{m,\mathbf q_m}(\zeta)|
\ge c_s m^{-2}
\exp\!\left[(m^2-1)P_0+\beta H_m\right].
\tag{8}
$$

Choose the common endpoint disk $|x|\le\rho_m=m^{-A}$, with a fixed sufficiently large $A$. The endpoint disk estimate applies at the arbitrary fixed label $\mathbf q_m$, not only at a lower rank's own saddle label. It gives, for every $r\ge\nu m$,

$$
\sup_{|x|\le\rho_m}|Q_{r,\mathbf q_m}(t(x))|
\le C_s m^{C_s}
\exp\!\left[(r^2-1)P_0+\beta H_m\right].
\tag{9}
$$

For $r<\nu m$, the established crude bound and the same polynomial disk transfer give

$$
\log\sup_{|x|\le\rho_m}|Q_{r,\mathbf q_m}(t(x))|
\le C_s r^2+\varepsilon mr+O_s(m\log m)+\beta H_m.
\tag{10}
$$

Choose $\nu$ and then $\varepsilon$ sufficiently small that $C_s\nu^2+\varepsilon\nu<P_0/2$. These choices do not depend on $j$.

On this disk, every cleared scalar denominator up to rank $N\le m/\eta$ differs from its root value by a relative $O_{s,\eta}(m^2\rho_m)=o(1)$. The monomial $t^{-b_N+b_{N-r}}$ also has bounded modulus there. Cauchy's estimate, (7), and the fact that only $a$ additional powers are needed therefore bound the rank-$r$ contribution by

$$
C_{s,\eta}c_{M,j}\,{\rho_m^{-a}\over d^a(M-j+1)_a|V_u|}
\sup_{|x|\le\rho_m}|Q_{r,\mathbf q_m}(t(x))|.
\tag{11}
$$

For $r\ge\nu m$, division by the leading coefficient in (6), followed by (8)–(9), gives at most

$$
m^{O_{s,\eta}(1)}
\exp\!\left[-P_0h(2m-h)+Aa\log m\right].
\tag{12}
$$

Since $a\le h/d$ and $2m-h\ge m$, the pressure gap absorbs the derivative cost, uniformly for all $h\ge1$ in this range. Their sum is $\exp[-c_s m+O_{s,\eta}(\log m)]$ relative to the leading term. For $r<\nu m$, (10) leaves a fixed gap on the $m^2$ scale, while $a\le j$ costs only $\exp[O_{s,\eta}(m\log m)]$. These terms are smaller still. No positive lower bound for $M-j$ was used, so the comparison includes the full-rank endpoint $m=N$.

Thus the complete, signed root-jet coefficient has the asymptotic

$$
\boxed{\displaystyle
[z^{q_{m,2}}w^{q_{m,3}}p^{q_{m,p}}]\mathcal J_{dM,j}
=\chi_{N,m}d^j{M!\over(M-j)!}\,
Q_{dj,\mathbf q_m}(\zeta)
\left[1+O_{s,\eta}\!\left(e^{-c_s m+O_{s,\eta}(\log m)}\right)\right].}
\tag{13}
$$

In particular this coefficient is nonzero for all sufficiently large $j$. Along every sequence with $\eta\le j/M\le1$, its unweighted quadratic rate satisfies

$$
\liminf_{j\to\infty}{1\over j^2}
\log\left|[z^{q_{m,2}}w^{q_{m,3}}p^{q_{m,p}}]\mathcal J_{dM,j}\right|
\ge d^2 S_0.
\tag{14}
$$

The scalar factor $d^jM!/(M-j)!$ contributes only $O_{s,\eta}(j\log j)$ to this logarithm.

## Transverse norm and balanced path

For a Laurent series $G=\sum_{\mathbf q}G_{\mathbf q}z^{q_2}w^{q_3}p^{q_p}$, set

$$
\|G\|_{\beta,\infty}
=\sup_{|z|=|w|=|p|=e^{-\beta}}|G(z,w,p)|,
\qquad
\|G\|_{\beta,1}
=\sum_{\mathbf q}|G_{\mathbf q}|e^{-\beta(q_2+q_3+q_p)}.
$$

The root jets are holomorphic on a transverse polyannulus containing this torus, so these norms are well-defined and the Wiener sum is finite. The elementary Fourier coefficient inequality is

$$
|G_{\mathbf q}|e^{-\beta(q_2+q_3+q_p)}
\le\|G\|_{\beta,\infty}\le\|G\|_{\beta,1}.
$$

Combining it with (8) and (13) proves

$$
\boxed{\displaystyle
\liminf_{j\to\infty}{1\over j^2}
\log\|\mathcal J_{dM,j}\|_{\beta,\infty}
\ge d^2P_0>0.}
\tag{15}
$$

This is uniform over $\eta\le j/M\le1$, and the same lower bound holds for the weighted Wiener norm. If $j/M\to\theta\in(0,1]$, equivalently

$$
\liminf{1\over N^2}\log\|\mathcal J_{N,j}\|_{\beta,\infty}
\ge\theta^2P_0.
$$

In particular the full-rank endpoint jet retains the full pressure rate:

$$
\boxed{\displaystyle
\liminf_{M\to\infty}{1\over(dM)^2}
\log\|\mathcal J_{dM,M}\|_{\beta,\infty}\ge P_0.}
\tag{16}
$$

The balanced $p=q$ path at the matched onset point is obtained by the local rescaling

$$
\widetilde F_N(x;Z,W,P)
=F_N\!\left(t(x),(t(x)/\zeta)^{-1/2}Z,
(t(x)/\zeta)^{-1/2}W,P\right).
\tag{17}
$$

At $(Z,W,P)=(z_*,w_*,p_*)$, this keeps $p=q=p_*$ while varying $t$ and the two transverse chirals. For general independent $Z,W,P$ it is a holomorphic physical family with $q=\zeta ZW/P$. After transverse extraction, (17) is exactly the twist

$$
[Z^{q_2}W^{q_3}P^{q_p}]\widetilde F_N
=(1-x)^{-(q_2+q_3)/(2d)}
[z^{q_2}w^{q_3}p^{q_p}]F_N.
\tag{18}
$$

For the label in (4), its exponent is $O_s(m^2)$. Its modulus on the disk in (9) is $1+o(1)$, and its value at zero is one. Inserting it into (11) therefore preserves the leading term and every rank-gap estimate. Equations (13)–(16) consequently hold also for $[x^j]\widetilde F_{dM}$. This handles all derivatives of the balanced physical source; it does not identify these jets with fixed-transverse-variable jets term by term.

The standard scalar-normalized special-unitary index obeys the same conclusion. Apply the argument to $\overline Q_r=I_{U(1)}^{-1}Q_r$ before transverse extraction, using its established endpoint lower bound, and include the scalar analytic factor $(1-t)^{-1}$. The leading term in (13) then contains $\overline Q_{m,\mathbf q_m}(\zeta)/(1-\zeta)$. No individual extracted coefficient is divided by the numerical abelian factor.

## Consequence for uniform estimates

With $N=dM\le dj/\eta$, any bound of the form

$$
\|[x^j]F_N\|_{\beta,\infty}
\le C^{j+1}(N+1)^{A_0j}(j!)^{B_0}
$$

for fixed constants $C,A_0,B_0$ has logarithm only $O_{s,\eta}(j\log j)$ and contradicts (15). The same applies to a derivative bound after the usual factor $j!$ is included. Thus a quadratic-in-jet exponential cost cannot in general be replaced by factorial and polynomial-rank costs in this transverse norm, even within the physical sufficiently small-temperature family.

This result is compatible with exact bounded-rank reduction at every fixed jet order and with the logarithmic partial-sum estimate in [uniform-root-jet.md](uniform-root-jet.md). It concerns a jet order proportional to rank. It supplies no pointwise lower bound for the jet at one transverse phase, no control of the signed sum over all jet orders, and no claim at the finite $s=2$ benchmark.
