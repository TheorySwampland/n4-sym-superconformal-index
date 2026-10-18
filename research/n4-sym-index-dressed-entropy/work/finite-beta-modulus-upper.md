# Finite-temperature modulus upper bound

Date: 2026-10-18. At the fifth-root benchmark, two Fourier moments give a certified upper bound for the complete real-contour modulus energy. A pointwise regularization of the Haar factor transfers it to the actual index on the balanced approach $\delta_N=\beta_*/N^2$:

$$
\boxed{\displaystyle
\limsup_{N\to\infty}\frac1{N^2}\log|I_N^{SU}(\delta_N)|
\le U_*=1.74769453472316783296\ldots.}
\tag{1}
$$

A candidate with a limiting or limsup rate above $U_*$ cannot determine the complete physical pressure: if it contributes at that rate, its excess must cancel in the full contour sum. The current finite-rank oriented-saddle values near $2.23$ do not establish such an asymptotic rate. The bound remains above the formal black-hole pressure $1.21673360279208\ldots$ and does not determine the entropy. The proof retains the regulator at every finite rank; it does not integrate the unregularized scalar-pole modulus.

## Two-moment inequality

Use the benchmark of [finite-beta-energy.md](finite-beta-energy.md):

$$
\beta_*={\pi\over\sqrt{15}},\qquad
\zeta=e^{2\pi i/5},\qquad
p=e^{-\beta_*-i\pi/5},\qquad v=p\zeta^2,
$$
$$
f_m(0)=1-{(1-\zeta^m)(1-v^m)^2\over(1-p^m)^2},
\qquad a_m={\operatorname{Re}(f_m(0)-1)\over m}.
\tag{2}
$$

The sign certificate in that note gives $a_1>0$, $a_m<0$ for $m\ge2$ not divisible by five, and $a_{5k}=0$. In particular,

$$
\begin{aligned}
a_1&=2.73515294233726976560\ldots,\\
a_2&=-1.23005559575685739205\ldots.
\end{aligned}
\tag{3}
$$

Let $\mu$ be any probability measure on the circle, and rotate it so that $\mu_1=r\in[0,1]$. Jensen's inequality gives

$$
\operatorname{Re}\mu_2
=2\int\cos^2\theta\,d\mu(\theta)-1
\ge2r^2-1,
\qquad
|\mu_2|^2\ge(2r^2-1)_+^2.
\tag{4}
$$

Consequently every finite Fourier energy obtained by dropping modes beyond a cutoff at least two obeys

$$
\mathcal E(\mu)\le a_1r^2+a_2(2r^2-1)_+^2.
\tag{5}
$$

Here and below the unregularized infinite energy is considered only where it is defined, or as its corresponding nonpositive-tail limit. The finite-rank application will instead use an absolutely convergent regularized energy.

For $A>0$, $B<0$, and $A<-4B$, direct maximization over $y=r^2\in[0,1]$ gives

$$
\max_{0\le y\le1}\{Ay+B(2y-1)_+^2\}
=\mathcal U(A,B):={A\over2}-{A^2\over16B}.
\tag{6}
$$

The maximum occurs at $y=1/2-A/(8B)$. The coefficients (3) satisfy the strict interior condition. Thus

$$
\boxed{U_*={a_1\over2}-{a_1^2\over16a_2},\qquad
1.74769453472316<U_*<1.74769453472318.}
\tag{7}
$$

No numerical optimization of a trigonometric polynomial is required. The moment constraint (4) supplies an explicit dual certificate.

## Balanced regulator

Keep $p=q$ fixed and set

$$
t_\delta=\zeta e^{-\delta},\qquad
v_\delta=p\zeta^2e^{\delta/2},\qquad
t_\delta v_\delta^2=p^2,
\qquad 0<\delta\le\delta_0:={\beta_*\over100}.
\tag{8}
$$

Write

$$
f_m(\delta)=t_\delta^m+g_m(\delta),\qquad
g_m(\delta)=(1-t_\delta^m)
\left[1-{(1-v_\delta^m)^2\over(1-p^m)^2}\right],
$$
$$
c_m(\delta)
={\operatorname{Re}f_m(\delta)-e^{-\delta m}\over m}
={e^{-\delta m}(\cos(2\pi m/5)-1)+\operatorname{Re}g_m(\delta)\over m}.
\tag{9}
$$

These coefficients are absolutely summable for every positive $\delta$. The following estimates control every mode, including the resonant modes.

Put $R=e^{-\beta_*}$, $s_m=e^{-(\beta_*-\delta_0/2)m}$, and

$$
L_m=1-\cos(2\pi m/5)
+{6s_m+4s_m^2\over(1-R^m)^2}.
\tag{10}
$$

Differentiating $g_m$ in (9), or factoring the numerator of its bracket, gives

$$
|c_m(\delta)-a_m|\le L_m\delta.
\tag{11}
$$

Indeed, if $h_m=1-(1-v_\delta^m)^2/(1-p^m)^2$, then

$$
|h_m|\le{4s_m+2s_m^2\over(1-R^m)^2},\qquad
|h'_m|\le{m s_m(1+s_m)\over(1-R^m)^2},
$$

and $g'_m=m t_\delta^m h_m+(1-t_\delta^m)h'_m$. Formula (11) follows after division by $m$, including the differentiated scalar term.

Arb ball arithmetic certifies

$$
\begin{aligned}
L_1&<11.939768,& L_2&<3.909286,& L_3&<2.487172,\\
a_2+L_2\delta_0&<-1.19834519,&
a_3+L_3\delta_0&<-0.47896625.
\end{aligned}
\tag{12}
$$

For every $m\ge4$ not divisible by five,

$$
{|g_m(\delta)|\over e^{-\delta m}}
\le {8e^{-(\beta_*-3\delta_0/2)m}
+4e^{-(2\beta_*-2\delta_0)m}\over(1-R^m)^2}
\le Q_4<0.361546,
\tag{13}
$$

where $Q_4$ is the middle expression evaluated at $m=4$. Since

$$
1-\cos(2\pi/5)-Q_4>0.32943787,
\tag{14}
$$

all these $c_m$ are negative. Together with (12), this covers every nonresonant mode $m\ge2$.

For $m=5k$, $p^m=(-1)^kR^m$ and $v_\delta^m=p^m e^{\delta m/2}$. Therefore

$$
|h_m(\delta)|
\le{\delta m\,s_m(1+s_m)\over(1-R^m)^2},\qquad
|1-t_\delta^m|\le\delta m.
$$

With $s=e^{-(\beta_*-\delta_0/2)}$, summing the resulting geometric derivative series gives

$$
\boxed{\displaystyle
\sum_{k\ge1}(c_{5k}(\delta))_+
\le C_{\rm res}\delta^2,
\qquad
C_{\rm res}:={5s^5(1+s^5)\over(1-R^5)^2(1-s^5)^2}
<0.096529.}
\tag{15}
$$

This retains the possible positive resonant contribution instead of discarding it.

Define $A_\delta=a_1+L_1\delta$ and $B_\delta=a_2+L_2\delta$. On $[0,\delta_0]$, the bounds above give $A_\delta>0$, $B_\delta<0$, and $A_\delta<-4B_\delta$. Applying (4) to the two retained modes and using $|\mu_m|\le1$ for (15) proves, for every probability measure,

$$
\sum_{m\ge1}c_m(\delta)|\mu_m|^2
\le\mathcal U(A_\delta,B_\delta)+C_{\rm res}\delta^2
\le U_*+11\delta+0.096529\delta^2.
\tag{16}
$$

For the last inequality, the derivative of $\mathcal U(A_\delta,B_\delta)$ is at most

$$
\left({1\over2}-{A_{\delta_0}\over8B_{\delta_0}}\right)L_1
+{A_{\delta_0}^2\over16B_{\delta_0}^2}L_2
<10.861570<11.
\tag{17}
$$

All numerical bounds in (7), (12), (14), (15), and (17) are reproduced by [finite_beta_upper.py](finite_beta_upper.py), using 192-bit Arb arithmetic. Every infinite tail is bounded by an explicit geometric expression.

## Finite-rank Haar estimate

Use normalized Haar measure and the auxiliary unitary index

$$
I_N^U(\delta)=\int_{U(N)}
\exp\left[\sum_{m\ge1}{f_m(\delta)\over m}
|\operatorname{Tr}U^m|^2\right]dU.
\tag{18}
$$

The physical special-unitary index is $I_N^{SU}=I_N^U/I_1^U$. This is the usual removal of the abelian adjoint factor, with the same convention as [finite-beta-oriented-contour.md](finite-beta-oriented-contour.md). The integrand depends only on eigenvalue ratios, so the common circle introduces no additional rank-dependent estimate.

For $r=e^{-\delta}$ and real $\theta$,

$$
|1-e^{i\theta}|^2\le r^{-1}|1-r e^{i\theta}|^2.
$$

Let $P_m=\sum_j e^{im\theta_j}$ and $\mu_{N,m}=P_m/N$. Multiplying this inequality over pairs and expanding only the strictly convergent regularized logarithm gives the pointwise estimate

$$
\log|\Delta(e^{i\theta})|^2
\le-\sum_{m\ge1}{r^m\over m}|P_m|^2
-N\log(1-r)+\delta\binom N2.
\tag{19}
$$

Combining (16), (18), and (19), then integrating normalized angular measure, yields

$$
\boxed{\displaystyle
|I_N^U(\delta)|
\le {1\over N!}
\exp\left\{
N^2[U_*+11\delta+0.096529\delta^2]
-N\log(1-e^{-\delta})+\delta\binom N2
\right\}.}
\tag{20}
$$

In fact (20) bounds the integral of the modulus before integration, so it controls every real gauge configuration, including neighborhoods of the approaching scalar pair poles. The bound uses no interchange at $\delta=0$ and no exclusion of those neighborhoods.

Along $\delta_N=\beta_*/N^2$, (8) holds for $N\ge10$. The extra terms in (20) are $O(N\log N)$, while the two source perturbations contribute only $O(1)$. Finally,

$$
I_1^U(\delta)
={1\over1-t_\delta}
\exp\left[\sum_{m\ge1}{g_m(\delta)\over m}\right]
\tag{21}
$$

has modulus bounded above and below by positive constants on $[0,\delta_0]$: $1-\zeta\ne0$ and the regular sum converges uniformly. Dividing by this scalar proves (1).

The same argument gives (1) for any positive sequence $\delta_N\to0$ with $\log(1/\delta_N)=o(N)$. Exponentially fine regulators need not have the same diagonal cost and are not included in that statement. Exact-root cancellation and the signed saddle decomposition remain separate questions; this upper bound only rules out a larger surviving pressure on the stated physical approaches.
