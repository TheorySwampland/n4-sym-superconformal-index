# A polynomial signed bound on a growing center interval

Date: 2026-10-22. The bare finite-strip center integral has a common phase sector and a polynomial lower bound on an interval whose length grows as a positive power of the population. This follows from a quantitative estimate on the integer window minors and a polynomial base determinant bound, rather than from nonvanishing at a single FI parameter. Put

$$
\begin{gathered}
c_0=\frac1{\sqrt3},\qquad
\gamma_*=\frac{2[-\log(1-c_0)-c_0]}{\pi^2c_0^2}
=0.172567\ldots,\qquad
\theta_0=\frac{200}{41\pi},\\
J_K=\left\lfloor\frac{K^{1/4}}{1300}\right\rfloor,\qquad
C_*=\frac{e^{-33-\gamma_*-\theta_0}}{200}.
\end{gathered}
$$

For \(K\ge10000\), the center integrand \(E_K\) defined below satisfies

$$
\boxed{
\left|\int_{-J_K-1/2}^{J_K+1/2}E_K(\xi)\,d\xi\right|
\ge C_*(2J_K+1)K^{-\gamma_*}.
}
\tag{1}
$$

The logarithm of the modulus of this signed integral is therefore bounded below by a constant times \(-\log K\), and has zero quadratic rate. The proof retains the actual finite endpoints and the center chirp.

This is a bound for the displayed growing interval. The remainder between that interval and the region where the nonstationary-column tail bound applies is not controlled here. Its possible cancellation with (1) remains an obstruction to a lower bound for the complete center integral. No conclusion is transferred to the physical \(h,v\) source. These new estimates await independent review.

## Finite moment and one-cell input

Retain the bare \(K\)-particle moments

$$
M_K(\xi)_{jk}
=\int_{-1}^{1}e^{i\pi Kx^2+2\pi i(j-k+\xi)x}\,dx,
\qquad 0\le j,k<K,
$$
$$
E_K(\xi)=e^{i\pi\xi^2}\det M_K(\xi).
\tag{2}
$$

The complete bare functional is \(e^{-i\pi/4}\int_{\mathbb R}E_K(\xi)\,d\xi\). Reflection of the integration variable gives
\(M_K(-\xi)=M_K(\xi)^{\mathsf T}\), hence

$$
E_K(-\xi)=E_K(\xi).
\tag{3}
$$

The [whole-cell sector estimate](finite-beta-center-cell-sector.md) proves, uniformly for real \(|\alpha|\le1/2\),

$$
\|M_K(\alpha)-U_K(\alpha)\|_{\rm op}
\le\frac1{\sqrt3}+\frac2{\sqrt{\pi K}}+\frac2K
<\frac{59}{100},\qquad K\ge10000,
\tag{4}
$$

where \(U_K(\alpha)\) is unitary. Therefore

$$
\|M_K(\alpha)^{-1}\|_{\rm op}\le\frac{100}{41},
\qquad
\left(\frac{41}{100}\right)^K
\le |E_K(\alpha)|
\le\left(\frac{159}{100}\right)^K.
\tag{5}
$$

That companion's exact rank-one endpoint flow also fixes a continuous relative logarithm with

$$
\left|\log\frac{E_K(\alpha)}{E_K(0)}\right|
\le\theta_0:=\frac{200}{41\pi}<\frac\pi2.
\tag{6}
$$

In addition, its trace and Hilbert--Schmidt estimates at zero FI give

$$
e^{-33-\gamma_*}K^{-\gamma_*}
\le |E_K(0)|
\le e^{33+\gamma_*}K^{\gamma_*}.
$$

Precisely, for \(T=U_K(0)^{-1}(U_K(0)-M_K(0))\), the companion proves
\(\|T\|\le c_0\), \(\|T\|_{\rm HS}^2\le2(1+\log K)/\pi^2\), and
\(|\operatorname{Tr}T|<33\). The determinant logarithm beyond its linear term is bounded by
\([-\log(1-c_0)-c_0]\|T\|_{\rm HS}^2/c_0^2\), giving the displayed polynomial bound. Thus both the phase and the magnitude on the complete base cell are controlled. The estimate below propagates them to a growing collection of neighboring cells.

## Integer window minor

Define moments on the translated interval and their relative matrix:

$$
A_K(\alpha)_{jk}
=\int_0^2e^{i\pi Kx^2+2\pi i(j-k+\alpha)x}\,dx,
\qquad H_K(\alpha)=A_K(\alpha)M_K(\alpha)^{-1}.
\tag{7}
$$

For \(0\le m\le K\), let \(H_{K,m}\) be the leading \(m\times m\) principal block; its empty determinant is one. The [integer window identity](finite-beta-center-window-minor.md) gives

$$
\boxed{\frac{E_K(m+\alpha)}{E_K(\alpha)}
=\det H_{K,m}(\alpha).}
\tag{8}
$$

For completeness, translation by one in (7) multiplies its moment of index \(n\) by
\((-1)^K e^{2\pi i\alpha}\) relative to the moment of index \(n+K\) on \([-1,1]\). To obtain \(M_K(m+\alpha)\), cyclically move the first \(m\) rows to the end and replace them by these translated rows. The row sign is \((-1)^{m(K-m)}\), the \(m\) translated-row factors are \((-1)^{Km}e^{-2\pi i m\alpha}\), and the center chirp contributes \(e^{i\pi m^2+2\pi i m\alpha}\). Their product is one. Multiplication by \(M_K(\alpha)^{-1}\) then leaves the leading block determinant in (8). Thus no population-dependent phase has been omitted.

## A quantitative row estimate

Write \(D_K=A_K-M_K\). Its entries are exactly

$$
D_K(\alpha)_{jk}
=\int_1^2e^{i\pi Kx^2+2\pi i(j-k+\alpha)x}\,dx
-\int_{-1}^0e^{i\pi Kx^2+2\pi i(j-k+\alpha)x}\,dx.
\tag{9}
$$

Two elementary oscillatory estimates suffice. On any real interval, completing the square and splitting at distance \(1/\sqrt\pi\) from the stationary point gives

$$
\left|\int_a^b e^{i\pi Kx^2+2\pi i\nu x}\,dx\right|
\le\frac3{\sqrt K}.
\tag{10}
$$

Indeed, in the scaled variable the central part is at most \(2/\sqrt\pi\), and the two one-sided tails contribute at most another \(2/\sqrt\pi\); their sum is smaller than \(3\). If the phase derivative has one sign and its endpoint minimum is \(2\pi d>0\), integration by parts and monotonicity give the additional estimate

$$
\left|\int_a^b e^{i\pi Kx^2+2\pi i\nu x}\,dx\right|
\le\frac1{\pi d}.
\tag{11}
$$

In the first integral of (9), one can take
\(d=K+j-k+\alpha\ge j+1/2>0\).
In the second, columns \(k\ge j+1\) have
\(d=k-j-\alpha\ge k-j-1/2>0\); the other \(j+1\) columns use (10).
The decreasing-function sum bound

$$
\sum_{\ell=1}^{\infty}
\min\left\{\frac9K,\frac1{\pi^2(\ell-1/2)^2}\right\}
\le\frac9K+\frac6{\pi\sqrt K}
\tag{12}
$$

follows by bounding the first term separately and the remainder by the integral of
\(\min\{9/K,1/(\pi^2 s^2)\}\) on \(s>0\).

For every \(0\le j<m\), (9)--(12) and
\(|a-b|^2\le2|a|^2+2|b|^2\) therefore prove

$$
\sum_{k=0}^{K-1}|D_K(\alpha)_{jk}|^2
\le\frac{18m}{K}+\frac{36}{K}+\frac{24}{\pi\sqrt K}.
\tag{13}
$$

For \(K\ge10000\) and \(m\le\sqrt K\), the right side is at most \(26/\sqrt K\). This estimate is uniform in the entire real cell \(|\alpha|\le1/2\); it uses both finite endpoint intervals in (9).

Let \(P_m\) select the first \(m\) coordinates. By (7),

$$
H_{K,m}-I_m=P_mD_KM_K^{-1}P_m^{\mathsf T}.
$$

The row estimate, (5), and the inequality
\(\|B\|_1\le\sqrt m\,\|B\|_{\rm HS}\) for an \(m\times m\) matrix give the new uniform bound

$$
\boxed{
\|H_{K,m}(\alpha)-I_m\|_1
\le\frac{100\sqrt{26}}{41}\,mK^{-1/4},
\qquad
m\le\sqrt K,\quad |\alpha|\le\frac12.
}
\tag{14}
$$

Here \(\|\cdot\|_1\) is the trace norm. In particular, all these window minors approach one uniformly whenever \(m=o(K^{1/4})\). This is an estimate on the actual finite moment matrix, with no limiting corner kernel substituted for it.

## A common sector on the growing interval

For a finite matrix \(B\), the exterior-power expansion of its determinant gives

$$
|\det(I+B)-1|\le e^{\|B\|_1}-1.
\tag{15}
$$

Since \(100\sqrt{26}/(41\cdot1300)<1/100\), equations (14)--(15) imply, for \(m\le J_K\),

$$
\left|\det H_{K,m}(\alpha)-1\right|
\le\varepsilon_*:=e^{1/100}-1.
\tag{16}
$$

The closed disk in (16) lies strictly in the right half-plane. Consequently

$$
|\det H_{K,m}|\ge1-\varepsilon_*,
\qquad
|\arg\det H_{K,m}|\le\arcsin\varepsilon_*.
\tag{17}
$$

Every real \(\xi\in[0,J_K+1/2]\) belongs to a cell \(m+\alpha\), with \(0\le m\le J_K\) and \(|\alpha|\le1/2\). Equations (6), (8), and (17), followed by the evenness (3), place the entire interval in one sector about the phase of \(E_K(0)\):

$$
\left|\arg\frac{E_K(\xi)}{E_K(0)}\right|
\le\theta_*:=\frac{200}{41\pi}
+\arcsin(e^{1/100}-1)<\frac\pi2.
\tag{18}
$$

In the same interval,

$$
|E_K(\xi)|\ge
(1-\varepsilon_*)e^{-33-\gamma_*-\theta_0}K^{-\gamma_*}.
\tag{19}
$$

The elementary constants satisfy
\((1-\varepsilon_*)\cos\theta_*>1/200\).
Projecting the full signed integral onto the phase of \(E_K(0)\) and using (18)--(19) proves (1). This projection is taken after all neighboring cells have been combined, so (1) is not a sum of unrelated modulus lower bounds.

The matching upper bound is

$$
\left|\int_{-J_K-1/2}^{J_K+1/2}E_K(\xi)\,d\xi\right|
\le(2J_K+1)e^{33+\gamma_*+\theta_0+1/100}K^{\gamma_*}.
\tag{20}
$$

Thus the complete signed integral over this growing interval has
\(K^{-2}\log|\cdot|\to0\).

## What remains outside the sector

The [nonstationary-column estimate](finite-beta-center-nonstationary-column-bound.md) controls the absolute tail beyond \((1+\eta)K\), for every fixed \(\eta>0\), with a negative quadratic exponent. The more refined threshold \(K+c\sqrt K\), \(c>2\), also has an explicit exponentially decaying tail.

Neither estimate bounds the intervening contribution
\(J_K+1/2<|\xi|<K+c\sqrt K\) relative to (1). In particular, an upper bound of zero quadratic rate on that intervening region would not exclude signed cancellation with the sector contribution. A phase estimate or a smaller absolute bound there is still needed to conclude nonvanishing of the complete finite-strip center integral.

The actual affine \(h,v\) source changes both the one-body moment operator and its source average. The uniform inverse in (5), the row estimate in (13), and the resulting sector have been proved only for the bare moments (2). The known \(K^2\)-scale source envelope does not justify applying this result to the physical source by a rank-uniform perturbation argument.
