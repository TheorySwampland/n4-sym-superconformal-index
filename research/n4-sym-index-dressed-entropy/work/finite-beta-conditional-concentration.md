# Concentration of the physical first-mode integral

Date: 2026-10-20. The complete physical first-mode Laplace integral can be restricted to $0.6<y<6.6$ if it is to have the proposed pressure $3\beta/2$. Both complementary integrals have a strictly smaller, certified upper rate. In particular, the entire region $y\ge9.9$ has upper rate below $0.064$, even with every physical higher mode retained. This places the scalar saddle that admits the simple narrow-arc contour outside the interval capable of supplying the proposed pressure.

The proof strengthens the original-circle estimate in [finite-beta-stable-remainder.md](finite-beta-stable-remainder.md) by retaining the actual second-mode coupling and the elementary constraint between the first two moments of a probability measure. It does not assume a scalar saddle, freeze the higher-mode source, or prove a lower bound for the retained integral. The new deduction awaits independent review.

## Exact integral and finite-rank bound

Use

$$
\beta=\frac\pi{\sqrt{15}},\quad
\alpha=\frac{2\pi}{5},\quad
\zeta=e^{i\alpha},\quad
p=e^{-\beta-i\pi/5},\quad
t_\delta=\zeta e^{-\delta},\quad
v_\delta=p\zeta^2e^{\delta/2},
$$
$$
g_m(\delta)=(1-t_\delta^m)
\left[1-\frac{(1-v_\delta^m)^2}{(1-p^m)^2}\right],
\qquad \delta_N=\frac\beta{N^2}.
\tag{1}
$$

Let $P_m=\operatorname{Tr}U^m$ and define the complete conditional function by

$$
\mathcal H_{N,\delta}(ab)
=\int_{U(N)}\exp\!\left[
\sum_{m\ge1}\frac{t_\delta^m}{m}|P_m|^2
+aP_1+bP_{-1}
+\sum_{m\ge2}\frac{g_m(\delta)}m|P_m|^2
\right]dH_N.
\tag{2}
$$

The finite-rank Gaussian identity, including its radial reduction, is

$$
I_N^U(\delta_N)
=N^2\int_0^\infty e^{-N^2y}
\mathcal H_{N,\delta_N}\!\left(N^2g_1(\delta_N)y\right)dy.
\tag{3}
$$

Choose the square root with positive real part and set

$$
\chi_\delta=\operatorname{Re}\sqrt{g_1(\delta)},\qquad
A_\delta=e^{-\delta}(1-\cos\alpha),\qquad
B_\delta=\frac{e^{-2\delta}(1-\cos2\alpha)-\operatorname{Re}g_2(\delta)}2.
\tag{4}
$$

Both penalties in (4) are positive for all sufficiently small $\delta$. At a physical radial field choose $a=b=N\sqrt{g_1(\delta)y}$ in (2).

For completeness, the useful Haar regularization follows from

$$
|1-e^{id}|^2\le r^{-1}|1-re^{id}|^2,\qquad r=e^{-\delta}.
$$

Its absolutely convergent Fourier expansion gives the pointwise inequality

$$
\log|\Delta(e^{i\boldsymbol\theta})|^2
\le-\sum_{m\ge1}\frac{r^m}{m}|P_m|^2
-N\log(1-r)+\delta\binom N2.
\tag{5}
$$

After the scalar source is added, the coefficient of $|P_m|^2/m$ is $-r^m(1-\cos m\alpha)$. For every nonresonant $m\ge3$, adding the physical higher source leaves this coefficient nonpositive by the all-mode estimate in finite-beta-stable-remainder.md. Its resonant estimate gives

$$
\sum_{5\mid m}\frac{|g_m(\delta)|}{m}
\le0.611\delta^2.
\tag{6}
$$

Thus no resonant mode is removed from the physical integrand. Its entire possible positive contribution is bounded by $0.611\delta^2N^2$.

Write $x=|\operatorname{Re}(P_1/N)|$. The empirical angular measure satisfies

$$
|P_1/N|^2\ge x^2,\qquad
\operatorname{Re}(P_2/N)
=2\,\frac1N\sum_i\cos^2\theta_i-1
\ge2x^2-1.
$$

In particular,

$$
|P_2/N|\ge(2x^2-1)_+.
\tag{7}
$$

Keep modes one and two in (5), apply (6)--(7), and integrate the normalized angular measure. With

$$
\mathcal B_{N,\delta}
=\frac1{N!}\exp\!\left[
-N\log(1-e^{-\delta})+\delta\binom N2
+0.611\delta^2N^2\right]
\tag{8}
$$

one obtains the exact bound

$$
\boxed{
e^{-N^2y}\left|
\mathcal H_{N,\delta}(N^2g_1(\delta)y)\right|
\le\mathcal B_{N,\delta}\,
e^{N^2\mathcal R_\delta(y)},}
\tag{9}
$$
$$
\mathcal R_\delta(y)
=\max_{0\le x\le1}
\left\{2\chi_\delta\sqrt y\,x-y
-A_\delta x^2-B_\delta(2x^2-1)_+^2\right\}.
\tag{10}
$$

The physical value of $g_2$ is used in (4). In particular, (9) is not a bound for the larger norm formed by taking absolute values of every coefficient in a higher-mode coupling expansion. The actual complete source is the quantity needed in (3).

## Certified limiting rate

At the root, the constants are

$$
\begin{aligned}
\chi&=1.88852768225544433\ldots,\\
A&=0.690983005625052576\ldots,\\
\operatorname{Re}g_2(0)&=-0.651094197138767360\ldots,\\
B&=1.23005559575685739\ldots.
\end{aligned}
\tag{11}
$$

Let $\mathcal R$ be (10) with these limiting constants. On $x\le1/\sqrt2$ its objective is a concave quadratic. On $x\ge1/\sqrt2$ its derivative is

$$
D_y(x)=2\chi\sqrt y-2Ax-8Bx(2x^2-1),
\quad
D_y'(x)=-2A-8B(6x^2-1)<0.
\tag{12}
$$

Consequently a sign bracket for $D_y$ isolates its unique interior maximum, when present. The [Arb certificate](finite_beta_conditional_concentration.py) gives

$$
\begin{array}{c|c|c}
y&\text{maximizing }x&\mathcal R(y)\\ \hline
0.6&0.786615472238\ldots&1.204442155747\ldots<1.204443\\
6.6&0.968850470497\ldots&1.205757289323\ldots<1.205758\\
9.9&1&0.063188657601\ldots<0.063189.
\end{array}
\tag{13}
$$

The relevant pressure is

$$
P_*:=\frac{3\beta}{2}
=1.21673360279208357\ldots.
\tag{14}
$$

The computations certify the displayed strict inequalities at 192-bit precision. They use only the finitely many constants (11), sign brackets for (12), and interval evaluation of the objective. All remaining Fourier modes are covered analytically by (5)--(6).

## Integrated tail

For any $Y>0$, the low interval obeys the elementary bound

$$
\sup_{0\le y\le Y}\mathcal R_\delta(y)
\le\max\{Y,\mathcal R_\delta(Y)\}.
\tag{15}
$$

To see this, fix $x$. If $x\ge\sqrt Y/\chi_\delta$, the function $2\chi_\delta\sqrt y\,x-y$ increases throughout $0\le y\le Y$, so its maximum is at $Y$. For the complementary $x$, its maximum over all $y\ge0$ is $\chi_\delta^2x^2\le Y$; dropping the nonpositive penalties proves the other branch of (15).

For $Y>\chi_\delta^2$, differentiation with respect to $y$ gives uniformly in $0\le x\le1$

$$
\mathcal R_\delta(y)
\le\mathcal R_\delta(Y)
-\left(1-\frac{\chi_\delta}{\sqrt Y}\right)(y-Y),
\qquad y\ge Y.
\tag{16}
$$

The coefficient in parentheses at $Y=6.6$ tends to a number greater than $0.26$. Also $\log\mathcal B_{N,\delta_N}=O(N\log N)$ and $\mathcal R_{\delta_N}(Y)\to\mathcal R(Y)$. Integrating (9) with (15)--(16) therefore proves

$$
\boxed{\begin{aligned}
\limsup_{N\to\infty}\frac1{N^2}
\log\!\left[N^2\int_0^{0.6}e^{-N^2y}
|\mathcal H_{N,\delta_N}(N^2g_1(\delta_N)y)|\,dy\right]
&<1.204443,\\
\limsup_{N\to\infty}\frac1{N^2}
\log\!\left[N^2\int_{6.6}^{\infty}e^{-N^2y}
|\mathcal H_{N,\delta_N}(N^2g_1(\delta_N)y)|\,dy\right]
&<1.205758.
\end{aligned}}
\tag{17}
$$

Likewise the tail beginning at $9.9$ has upper rate strictly below $0.063189$.

The scalar vacuum normalization $(t_{\delta_N};t_{\delta_N})_N$ has logarithmic modulus $O(N\log N)$, so the same quadratic-rate comparisons hold after multiplying (3) by it. The abelian factor relating the full $U(N)$ and $SU(N)$ indices is bounded above and below here: its scalar part is $(1-t_\delta)^{-1}$ and its regular part has a normally convergent exponent near $\delta=0$. Hence (17) also transfers to the $SU(N)$ normalization. There is no additional unrestricted-partition contribution $\beta/10$ in (17); the estimate is for the actual finite-rank integral (2), including its diagonal scalar source.

## Consequence for the contour problem

If the full index has pressure $P_*$, its signed integral over $0.6<y<6.6$ must have that same pressure, because the two discarded terms in (17) are exponentially smaller. This is a necessary localization, not proof that the retained terms have pressure $P_*$.

The construction and obstruction in [finite-beta-scalar-contour-rigidity.md](finite-beta-scalar-contour-rigidity.md) concern the scalar critical arc. Its numerical fit into one fifth-sector occurs only around $y>9.94284$, and the locally certified example is $y=16$. Equation (17) excludes the larger interval $y\ge6.6$ for the pressure of the complete physical index. Thus the compatible narrow arc is useful local evidence, but it cannot settle the retained pressure mechanism. For the tracked scalar branch, the numerical evidence places the retained interval in the wider-contour regime; the rigorous estimate does not classify every possible critical contribution.
