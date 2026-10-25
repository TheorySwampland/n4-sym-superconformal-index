# Nonlinear first-trace tail of the complete physical integral

Date: 2026-10-25. At the actual one-nome source $\theta=1.3$, the part of the full index with $|\operatorname{Tr}U|\ge0.99N$ is exponentially small:

$$
\boxed{
\left|\mathcal I_N^{\,|\operatorname{Tr}U|\ge0.99N}\right|
\le |\mathcal C|^{-1}e^{-0.014N^2},\qquad N\ge512.
}
$$

In fact the same bound holds after taking the absolute value of the integrand on this event. All higher modes and their physical complex phases are retained before this estimate. This is a domain inside the original full-dimensional unitary integral, not a block-clock restriction.

The argument combines a finite-rank smoothed Vandermonde inequality, the nonlinear constrained circular energy, and the repulsive real parts of the actual modes $2,3,4,5$. The bound is certified by the [256-bit calculation](one-nome-first-trace-nonlinear-tail-42.py) and [saved output](one-nome-first-trace-nonlinear-tail-42.json). The entry was reread in full. The new derivation awaits separate review.

The full absolute integral nevertheless has pressure at least $0.47144437\ldots$. Thus removal of the extreme first-trace tail does not prove confinement. Together with the rank-uniform higher-mode bath bound, it identifies the remaining possible source of positive pressure as a macroscopic intermediate first-trace sector.

## Actual full integral

Use

$$
p=\exp\!\left(-\frac\theta{17}-\frac{5\pi i}{102}\right),
\quad q=p^{50},\quad \xi=ie^{-\theta},\quad\theta=\frac{13}{10},
$$
$$
f_m=1-\frac{(1-\xi^m)^3}{(1-p^m)(1-q^m)},
\qquad
\mathcal C=\exp\sum_{m\ge1}\frac{f_m}{m}.
\tag{1}
$$

Writing $p_m(U)=\operatorname{Tr}U^m$, the original normalized index is exactly

$$
\mathcal I_N=\mathcal C^{-1}\mathbb E_{U(N)}e^{S_N(U)},
\qquad
S_N(U)=\sum_{m\ge1}\frac{f_m}{m}|p_m(U)|^2.
\tag{2}
$$

Common rotation leaves the integrand and every event used below invariant, so the equivalent anchored or SU formulation gives the same normalized integral. Define its first-trace tail by inserting $\mathbf1_{\{|p_1|\ge rN\}}$ in (2).

The bath estimates of [the first-mode reduction](one-nome-first-mode-bath-reduction-42.md) apply to

$$
B_N(U)=\sum_{m\ge2}\frac{f_m}{m}|p_m(U)|^2.
$$

In particular, if $a_m=\max(\operatorname{Re}f_m,0)$ and $C_b=\prod_{m\ge2}(1-a_m)^{-1}$, then

$$
\mathbb E e^{\operatorname{Re}B_N}\le C_b<\infty
\tag{3}
$$

uniformly in rank. The present estimate uses additional nonlinear constraints when the first trace is close to its maximum.

## Finite-rank smoothing inequality

Let $z_j=e^{i\vartheta_j}$ be the eigenvalues, let $\rho=N^{-1}\sum_j\delta_{\vartheta_j}$, and write $\rho_m=p_m(U)/N$. For $0<r<1$,

$$
|1-e^{it}|^2\le r^{-1}|1-re^{it}|^2.
$$

Apply this to every Vandermonde pair and expand the nonsingular logarithm on the right. The exact inequality is

$$
\log\prod_{i<j}|z_i-z_j|^2
\le
-N^2\sum_{m\ge1}\frac{r^m|\rho_m|^2}{m}
-N\log(1-r)-\frac{N(N-1)}2\log r.
\tag{4}
$$

Let $\nu$ be the Poisson smoothing of $\rho$ with parameter $\sqrt r$. Then $\nu_m=r^{m/2}\rho_m$, and its circular logarithmic energy is

$$
E(\nu)=\sum_{m\ge1}\frac{|\nu_m|^2}{m}.
\tag{5}
$$

Take $r=r_N=1-1/N$. The eigenvalue density of probability Haar measure includes $1/N!$. Since $\log N!\ge N\log N-N$ and $-\log(1-1/N)\le1/(N-1)$, the total non-energy remainder in (4) obeys

$$
-N\log(1-r_N)-\frac{N(N-1)}2\log r_N-\log N!
\le\frac{3N}{2}.
\tag{6}
$$

This gives an explicit finite-rank estimate with only an $O(N)$ loss.

## Nonlinear energy at fixed first moment

For any probability measure on the circle with $|\nu_1|=x$, the sharp constrained energy is

$$
\boxed{
E(\nu)\ge J(x),\qquad
J(x)=
\begin{cases}
x^2,&0\le x\le1/2,\\
\displaystyle\frac14-\frac12\log\bigl(2(1-x)\bigr),&1/2\le x<1.
\end{cases}
}
\tag{7}
$$

This is the constrained form of the classical [Gross--Witten circular equilibrium](https://doi.org/10.1103/PhysRevD.21.446), with the normalization made explicit here. For $x\le1/2$, the density $(1+2x\cos\vartheta)/(2\pi)$ has no higher moments and attains $E=x^2$.

For $x>1/2$, put $g=[4(1-x)]^{-1}$. The minimizer of $E-2g\operatorname{Re}\nu_1$ is

$$
d\nu_x(\vartheta)=
\frac{2g}{\pi}\cos\frac\vartheta2
\sqrt{\frac1{2g}-\sin^2\frac\vartheta2}\,d\vartheta,
\quad
\left|\sin\frac\vartheta2\right|\le\frac1{\sqrt{2g}}.
\tag{8}
$$

The substitution $y=\sin(\vartheta/2)$ makes this a normalized semicircle measure and gives $\nu_{x,1}=1-1/(4g)=x$. Its logarithmic Euler potential is constant on the support and increases away from either endpoint: on the positive complementary arc its derivative is

$$
4g\cos\frac\vartheta2
\sqrt{\sin^2\frac\vartheta2-\frac1{2g}}\ge0.
$$

The Fourier energy of a zero-mass signed perturbation is nonnegative, so this Euler inequality proves global minimality. Along this minimizing family, $J'(x)=2g=[2(1-x)]^{-1}$. Integrating from $J(1/2)=1/4$ proves the second branch of (7). Thus (7) is a nonlinear variational inequality, not an asymptotic substitution for the finite-rank density.

Higher moments also cannot all remain small when $x$ is close to one. Let $T_m$ be the Chebyshev polynomial. After rotation, take $\nu_1=x$ real. The function equal to $-1$ below $\cos(\pi/m)$ and to $T_m(t)$ above that point is convex and bounded above by $T_m(t)$ on $[-1,1]$. Jensen's inequality therefore gives

$$
\operatorname{Re}\nu_m\ge T_m(x)
\quad\text{if }x\ge\cos(\pi/m).
\tag{9}
$$

For clarity, $T_m'(t)=m\sin(m\arccos t)/\sqrt{1-t^2}$ increases from zero as $t$ increases from $\cos(\pi/m)$ to one. Its monotonicity follows from $y\cot y$ decreasing on $(0,\pi)$, so the stated extension is convex. If $x\ge\cos(\pi/(2m))$, (9) has a nonnegative right side, and

$$
|\nu_m|^2\ge T_m(x)^2.
\tag{10}
$$

The use of (10) below is limited to $2\le m\le5$ and $x>0.98$, safely inside its valid interval.

## Retaining the repulsive physical modes

The interval certificate proves the all-mode inequality

$$
\boxed{
\operatorname{Re}f_m<\alpha R_0^m,
\qquad m\ge2,
\quad \alpha=\frac14,\quad R_0=\frac{255}{256}.
}
\tag{11}
$$

It checks $2\le m\le32$ directly. For the remaining modes, with $P=|p|$, the physical numerator gives

$$
|f_m|\le C_{33}P^m,\qquad
C_{33}=
\frac{1+3P^{528}+3P^{1089}+P^{1617}+2P^{1650}}
{(1-P^{33})(1-P^{1650})}.
$$

The code proves $P<R_0$ and $C_{33}(P/R_0)^{33}<0.100<1/4$. This covers every $m\ge33$.

The same calculation retains the negative low-mode real parts:

$$
\begin{array}{c|r}
m&\operatorname{Re}f_m\\\hline
1&2.8857774919364548540\ldots\\
2&-1.2377138862215108087\ldots\\
3&-0.4829179776074646291\ldots\\
4&-0.1532997257906639485\ldots\\
5&-0.0456538824799990687\ldots
\end{array}
\tag{12}
$$

For $r_N\ge R_0$, combine (11) with the smoothed moments. Since $\operatorname{Re}f_m<0$ for $2\le m\le5$,

$$
\begin{aligned}
E(\nu)-\frac{\operatorname{Re}B_N}{N^2}
&=|\nu_1|^2+
\sum_{m\ge2}\left(1-\frac{\operatorname{Re}f_m}{r_N^m}\right)
\frac{|\nu_m|^2}{m}\\
&\ge (1-\alpha)E(\nu)+\alpha|\nu_1|^2
+\sum_{m=2}^5(\alpha-\operatorname{Re}f_m)\frac{|\nu_m|^2}{m}.
\end{aligned}
\tag{13}
$$

All unlisted modes remain in the nonnegative remainder discarded in (13). No finite-mode approximation to the original source has been made.

Define, for $x>0.98$,

$$
L(x)=(1-\alpha)J(x)+\alpha x^2
+\sum_{m=2}^5\frac{\alpha-\operatorname{Re}f_m}{m}T_m(x)^2.
\tag{14}
$$

Equations (7), (10), and (13) give

$$
E(\nu)-\frac{\operatorname{Re}B_N}{N^2}\ge L(x),
\qquad x=|\nu_1|=\sqrt{r_N}\,\frac{|p_1|}{N}.
\tag{15}
$$

Keeping the physical first-mode factor in (2), the logarithm of the complete absolute eigenvalue density is therefore at most

$$
\frac{3N}{2}
-N^2\left[L(x)-\frac{\operatorname{Re}f_1}{r_N}x^2\right].
\tag{16}
$$

## Uniform tail certificate

Set

$$
R_*:=\frac{511}{512},\qquad
x_*:=0.99\sqrt{R_*},\qquad
b_*:=\frac{\operatorname{Re}f_1}{R_*}.
$$

The certificate proves $x_*>0.98$ and $b_*<3$. On $x\ge x_*$, each $T_m(x)^2$ in (14) increases. Consequently

$$
\frac d{dx}\bigl[L(x)-b_*x^2\bigr]
\ge \frac{1-\alpha}{2(1-x)}-2b_*
>18.75-6>0.
\tag{17}
$$

For every $N\ge512$, the event $|p_1|\ge0.99N$ implies $x\ge x_*$ and $\operatorname{Re}f_1/r_N\le b_*$. The certified minimum gap is

$$
L(x_*)-b_*x_*^2
=0.0170539542443708131380\ldots.
\tag{18}
$$

Subtracting the maximum possible volume cost $3/(2N)\le3/1024$ gives

$$
L(x_*)-b_*x_*^2-\frac3{1024}
=0.0141242667443708131380\ldots>0.014.
$$

Integrating (16) over a subset of the probability angular torus, whose ordinary volume is at most one, proves

$$
\boxed{
\mathbb E_{U(N)}
\left[\mathbf1_{\{|p_1|\ge0.99N\}}e^{\operatorname{Re}S_N}\right]
\le e^{-0.014N^2},\qquad N\ge512.
}
\tag{19}
$$

Equation (19), followed by the constant $|\mathcal C|^{-1}$, proves the announced bound for the actual signed tail. No contour deformation or first-mode Gaussian approximation is involved.

## Transfer to the auxiliary contour tail

The same calculation with the first-mode term omitted is stronger:

$$
\mathbb E\left[\mathbf1_{\{|p_1|\ge0.99N\}}
e^{\operatorname{Re}B_N}\right]\le e^{-2.84N^2},
\qquad N\ge512.
\tag{19a}
$$

The saved certificate checks $L(x_*)-3/1024>2.84$. Let $\mathscr B_N^>(s)$ be the entire Bessel transform of this event with the complex bath retained. The elementary Bessel bound gives

$$
|\mathscr B_N^>(s)|
\le\exp\!\left[-2.84N^2+2N\sqrt{h(s)}\right],
\qquad h(s)=\frac{|s|+\operatorname{Re}s}{2}.
\tag{19b}
$$

Use the globally valid ray $\arg s=5\pi/6$ and the cutoff $R_N=\log N/\sin^2(5\pi/12)$ from [the Ward decomposition](one-nome-first-mode-ward-tail-42.md). The portion of its Laplace integral over $0\le|s|\le R_N$ with this event inserted is $O(e^{-2.8N^2})$: (19b) has only an $O(N\sqrt{\log N})$ correction there. The complete Laplace integral of the same event is bounded by (19). Subtracting the core from that exact finite-rank identity proves

$$
\boxed{
\mathcal T_N(R_N)
=\mathcal T_N^{\,|p_1|<0.99N}(R_N)
+O(e^{-0.014N^2}).
}
\tag{19c}
$$

This step preserves the signed auxiliary tail; it does not attempt to bound its infinite contour by an absolute Gaussian majorant. It connects the nonlinear physical-domain bound directly to the remaining tail in the exact Ward formula.

## Absolute mass still grows exponentially

The complete absolute integral cannot itself be bounded uniformly in rank. For $0<a<1/2$, use the smooth strictly positive probability density

$$
d\rho_a(\vartheta)=\frac{1+2a\cos\vartheta}{2\pi}\,d\vartheta.
$$

It has $\rho_{a,1}=a$, $\rho_{a,m}=0$ for every $m\ge2$, and $E(\rho_a)=a^2$. Its full real source action minus Haar energy is exactly

$$
(\operatorname{Re}f_1-1)a^2.
\tag{20}
$$

An elementary neighborhood lower bound makes this a rigorous pressure lower bound. Choose quantile points of $\rho_a$, whose mutual spacing is bounded below by a positive constant times $N^{-1}$, and let each angle vary in an interval of radius $N^{-3}$. The logarithm of the volume, including $1/N!$, is $-O(N\log N)$. The discrete logarithmic energy tends to $E(\rho_a)$; the near-diagonal part is bounded by $O(\delta|\log\delta|)+O(\log N/N)$ before sending $\delta\to0$. The small neighborhoods preserve that limit. Absolute convergence of the physical source Fourier series makes its normalized action converge uniformly on those neighborhoods. Integrating only there proves the lower bound (20) for the limiting logarithmic mass.

Letting $a\uparrow1/2$ yields

$$
\boxed{
\liminf_{N\to\infty}\frac1{N^2}
\log\mathbb E e^{\operatorname{Re}S_N}
\ge\frac{\operatorname{Re}f_1-1}{4}
=0.4714443729841137135\ldots>0.
}
\tag{21}
$$

The constant Cartan factor does not affect this pressure. Equation (21) concerns total variation, not the signed index. It establishes an actual large absolute mass in the original contour, beyond the obstruction of a particular auxiliary-field envelope.

## Remaining first-trace sector

The opposite, small-trace domain has a simple bound from (3):

$$
\left|\mathcal I_N^{\,|p_1|\le\varepsilon N}\right|
\le |\mathcal C|^{-1}C_b
\exp\!\left[(\operatorname{Re}f_1)\varepsilon^2N^2\right].
\tag{22}
$$

For any $\varepsilon_N\to0$, this domain has at most zero upper pressure. Combined with (19), any strictly positive pressure of the full signed integral must be carried by a macroscopic intermediate first-trace sector, with $|p_1|/N$ bounded away from zero and below $0.99$, in the corresponding decomposition. Equation (21) also shows that this intermediate sector contains exponentially large absolute mass when $\varepsilon<1/2$.

The full higher-mode bath has therefore been retained while two ends of the first-trace problem have been controlled. The [Ward-current decomposition](one-nome-first-mode-ward-tail-42.md) supplies a complementary statement on the auxiliary contour: its logarithmically growing core gives the stable first-mode factor with an explicit vanishing error, and the remaining signed tail is retained. The unresolved step is the signed cancellation and contour geometry in the remaining sector. Neither the nonlinear tail bound nor the large absolute mass settles that question or determines the physical pressure.
