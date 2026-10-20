# Exact affine pair form

Date: 2026-10-20. The complete physical pair factor admits an exact Gaussian, sine, and affine-periodic factorization on a fixed strip at the fifth-root benchmark. Both periodic functions and the scalar normalization are explicit below. The regulator $\delta_N=\beta/N^2$ stays in the same analytic domain. This supplies the full source for a root-of-unity Chern–Simons calculation; it does not identify a completed cycle with the original compact integration cycle. The new deductions await independent review.

## Parameter

Use the multiplicative convention of [finite-beta-triangular-folded-hessian.md](finite-beta-triangular-folded-hessian.md):

$$
\begin{gathered}
\beta=\frac{\pi}{\sqrt{15}},\qquad
\tau=-\frac1{10}+\frac{i}{2\sqrt{15}},\qquad
p=e^{2\pi i\tau},\\
\Delta_1=\frac15+\frac{i\delta}{2\pi},\qquad
\Delta_2=\Delta_3=\frac3{10}
+\frac{i(\beta-\delta/2)}{2\pi},\\
y_I=e^{2\pi i\Delta_I},\qquad
(y_1,y_2,y_3)=(t,v,v),\qquad
\sum_I\Delta_I=1+2\tau .
\end{gathered}
\tag{1}
$$

The full pair factor, including the vector and all three chiral multiplets, is

$$
W_\delta(z)=
\frac{\prod_{I=1}^3\Gamma_e(y_Iz;p,p)\Gamma_e(y_I/z;p,p)}
{\Gamma_e(z;p,p)\Gamma_e(z^{-1};p,p)}.
\tag{2}
$$

Set

$$
\begin{gathered}
w=e^{2\pi ir},\qquad z=p^r=e^{2\pi i\tau r},\\
Q=e^{-2\pi i/\tau},\qquad
a_I=e^{-2\pi i\Delta_I/\tau},\qquad
b_I=Q/a_I=e^{-2\pi i(1-\Delta_I)/\tau},\\
S_\delta=-\frac{\pi i\Delta_1\Delta_2\Delta_3}{\tau^2}.
\end{gathered}
\tag{3}
$$

The displayed exponential definitions fix the logarithms of $Q,a_I,b_I$ used below. In particular, differentiating an expression in the mode number means differentiating these exponentials, rather than choosing principal logarithms independently.

## Pair identity

For every integer $m\ge1$, define

$$
\begin{aligned}
A_m&=\sum_Ia_I^m,\qquad B_m=\sum_Ib_I^m,\qquad q_m=Q^m,\\
C_m&=\frac{A_m-B_m}{m(1-q_m)},\\
V_m&=\frac{A_m+B_m-2q_m}{m(1-q_m)}
+\frac1{2\pi i}\frac{\partial C_m}{\partial m}.
\end{aligned}
\tag{4}
$$

An expression for $V_m$ without a mode derivative is

$$
\boxed{
\begin{aligned}
V_m={}&
\frac{\displaystyle\sum_I
\left[\left(1-\frac{\Delta_I}{\tau}\right)a_I^m
+\left(1+\frac{1-\Delta_I}{\tau}\right)b_I^m\right]-2q_m}
{m(1-q_m)}\\
&+\frac{B_m-A_m}{2\pi i\,m^2(1-q_m)}
+\frac{q_m(B_m-A_m)}{\tau m(1-q_m)^2}.
\end{aligned}}
\tag{5}
$$

Define the periodic functions

$$
h_\delta(w)=\sum_{m\ge1}C_m(w^m-w^{-m}),\qquad
v_\delta(w)=\sum_{m\ge1}V_m(w^m+w^{-m}).
\tag{6}
$$

There is no omitted constant Fourier coefficient in (6). The exact identity is

$$
\boxed{
W_\delta(p^r)=
\exp\left(2S_\delta-\frac{i\pi}{6}\right)
\exp\left[i\pi r^2+r h_\delta(w)+v_\delta(w)\right]
(2\sin\pi r)^2.
}
\tag{7}
$$

It initially holds on the strip specified below and extends through $r\in\mathbb Z$ by continuity. In particular, the Gaussian sign in this sine convention is positive. The affine source has the positive sign $r h_\delta(w)$.

The parity identities

$$
h_\delta(w^{-1})=-h_\delta(w),\qquad
v_\delta(w^{-1})=v_\delta(w)
\tag{8}
$$

make the right side even in $r$. Under $r\mapsto r+1$, its multiplier is

$$
-w\,e^{h_\delta(w)}
=-w\prod_{I=1}^3
\frac{\theta_Q(a_I/w)}{\theta_Q(a_Iw)}.
\tag{9}
$$

Thus it reproduces the exact physical transport multiplier, including its sign, from the folded-Hessian note.

## Modular derivation

The modular gamma identity and independent-flavor two-ladder coefficient are recorded in [squashed-core.md](squashed-core.md) and [finite-beta-source.md](finite-beta-source.md). The underlying identity is [Narukawa's modular relation, equation (1)](https://arxiv.org/pdf/math/0306164). The following specialization also fixes the polynomial normalization in (7).

First split the two angular periods as

$$
\sigma=\tau e^s,\qquad \tau'=\tau e^{-s},
\tag{10}
$$

and choose $\Delta_I(s)$ with $\Delta_I'(0)=0$ and $\sum_I\Delta_I(s)=1+\sigma+\tau'$. For example, add $\tau(\cosh s-1)$ to each of $\Delta_2,\Delta_3$. Keep the additive pair argument $u=\tau r$ fixed while taking $s\to0$.

The coefficient in the $\sigma$ ladder is

$$
\mathfrak a_{\sigma,m}(s)=
\frac{\displaystyle
\sum_I\frac{b_{I,\sigma}^m-
\mathcal A_\sigma^m a_{I,\sigma}^m}
{1-\mathcal A_\sigma^m}
-Q_\sigma^m}
{m(1-Q_\sigma^m)},\qquad
\mathcal A_\sigma=e^{2\pi i e^{-2s}}.
\tag{11}
$$

Here $a_{I,\sigma},b_{I,\sigma},Q_\sigma$ use $\sigma$ in place of $\tau$ in (3). The other ladder is obtained by $s\mapsto-s$. Expansion gives

$$
\mathfrak a_{\sigma,m}(s)
=-\frac{C_m}{4\pi i m s}+\frac{V_m}{2}+O(s),\qquad
\mathfrak a_{\tau',m}(s)
=\frac{C_m}{4\pi i m s}+\frac{V_m}{2}+O(s).
\tag{12}
$$

Their respective pair exponentials are
$e^{\pm2\pi imr e^{-s}}$ and $e^{\pm2\pi imr e^s}$. Multiplying before taking the limit cancels the singular coefficients and leaves

$$
r C_m(w^m-w^{-m})+V_m(w^m+w^{-m}).
\tag{13}
$$

This derives the entire nonpolynomial source in (7). On every strict smaller strip, the grouped limit is normally convergent: the numerator exponentials retain a uniform geometric gap, and the removable coalescing quotients and their derivatives cost only polynomial factors in $m$.

For completeness, the equal-period Narukawa polynomial is

$$
\mathcal Q(x)=
\frac{x^3}{3\tau^2}
-\frac{(2\tau-1)x^2}{2\tau^2}
+\frac{(5\tau^2+1-6\tau)x}{6\tau^2}
-\frac{(2\tau-1)(\tau^2-2\tau)}{12\tau^2}.
\tag{14}
$$

The chiral polynomial contribution is

$$
\exp\left[
-\pi i\sum_I\{\mathcal Q(\Delta_I-1+u)
+\mathcal Q(\Delta_I-1-u)\}\right].
\tag{15}
$$

Balance in (1) gives the two exact algebraic reductions

$$
\begin{aligned}
\sum_I\mathcal Q(\Delta_I-1)
&=\frac{\Delta_1\Delta_2\Delta_3}{\tau^2}
-\frac{2\tau+5+2/\tau}{12},\\
\sum_I\mathcal Q''(\Delta_I-1)
&=-\frac{1+2\tau}{\tau^2}.
\end{aligned}
\tag{16}
$$

Hence (15) contributes
$\exp[2S_\delta+i\pi(2\tau+5+2/\tau)/6]$
and the quadratic factor $\exp[i\pi(1+2\tau)r^2]$.

The vector identity and its modular theta transformation are

$$
\frac1{\Gamma_e(z;p,p)\Gamma_e(z^{-1};p,p)}
=-z^{-1}\theta_p(z)^2
\tag{17}
$$

and

$$
\begin{aligned}
-z^{-1}\theta_p(z)^2
={}&-\exp\left[-\frac{i\pi}{3}(\tau+\tau^{-1})\right]
e^{-2\pi i\tau r^2}(2\sin\pi r)^2\\
&\times\exp\left[
-2\sum_{m\ge1}
\frac{Q^m(w^m+w^{-m})}{m(1-Q^m)}\right].
\end{aligned}
\tag{18}
$$

The $\tau$-dependent Gaussian terms cancel between (15) and (18), leaving $e^{i\pi r^2}$. Their scalar factors multiply to
$-\exp(2S_\delta+5\pi i/6)=\exp(2S_\delta-i\pi/6)$, proving the normalization in (7). The last line of (18) is precisely the $-2q_m$ contribution already included in $V_m$.

## Cartan normalization

Let

$$
I_1=(p;p)_\infty^2\prod_{I=1}^3\Gamma_e(y_I;p,p).
\tag{19}
$$

The pair's local zero gives a branch-independent check on its scalar:

$$
\lim_{r\to0}\frac{W_\delta(p^r)}{(2\sin\pi r)^2}
=\tau^2I_1^2
=\exp\left(2S_\delta-\frac{i\pi}{6}
+2\sum_{m\ge1}V_m\right).
\tag{20}
$$

The unsquared Cartan identity on the modular branch fixed by (1) is

$$
\boxed{
\tau I_1
=-\exp\left(S_\delta-\frac{i\pi}{12}
+\sum_{m\ge1}V_m\right).
}
\tag{21}
$$

One obtains its sign directly, without selecting a square root of (20). Dedekind modularity gives

$$
(p;p)_\infty^2
=\frac1{-i\tau}
\exp\left[-\frac{\pi i}{6}(\tau+\tau^{-1})
-2\sum_{m\ge1}\frac{Q^m}{m(1-Q^m)}\right].
\tag{22}
$$

The single-argument chiral modular factors have polynomial
$-\pi i\sum_I\mathcal Q(\Delta_I-1)$ and nonpolynomial exponent
$\sum_m[V_m+2Q^m/(m(1-Q^m))]$.
Equations (16) and (22) therefore give
$\tau I_1=i\exp[S_\delta+5\pi i/12+\sum_mV_m]$, which is (21).

## Rank form

Choose additive lifts $r_i$ with $\sum_i r_i=0$, put
$w_i=e^{2\pi ir_i}$, and define

$$
P_m=\sum_iw_i^m,\qquad
\mathcal L_m=
\sum_i r_i\left(w_i^mP_{-m}-w_i^{-m}P_m\right).
\tag{23}
$$

The exact identities

$$
\begin{aligned}
\sum_{i<j}(r_i-r_j)^2&=N\sum_i r_i^2,\\
\sum_{i<j}(r_i-r_j)h_\delta(w_i/w_j)
&=\sum_{m\ge1}C_m\mathcal L_m,\\
\sum_{i<j}v_\delta(w_i/w_j)
&=\sum_{m\ge1}V_m(P_mP_{-m}-N)
\end{aligned}
\tag{24}
$$

turn (7) and (21) into

$$
\boxed{
\begin{aligned}
(\tau I_1)^{N-1}\prod_{i<j}W_\delta(p^{r_i-r_j})
={}&(-1)^{N-1}
e^{(N^2-1)(S_\delta-i\pi/12)}
\prod_{i<j}(2\sin\pi(r_i-r_j))^2\\
&\times\exp\left[
i\pi N\sum_i r_i^2+
\sum_{m\ge1}
\{C_m\mathcal L_m+V_m(P_mP_{-m}-1)\}\right].
\end{aligned}}
\tag{25}
$$

The factor $\tau^{N-1}$ is the Jacobian of $u_i=\tau r_i$ in independent trace-section coordinates. Formula (25) is an identity of densities before assigning any integration cycle; a separately chosen induced Euclidean measure may have its own fixed trace-section factor. In particular, the constant $-1$ inside the periodic source is retained. Dropping it would change the exact normalization.

At the equally spaced lifts
$r_j=(j-(N+1)/2)/N$, all $\mathcal L_m$ vanish and
$P_mP_{-m}=N^2\mathbf1_{N\mid m}$. Also
$\prod_{i<j}(2\sin\pi(r_i-r_j))^2=N^N$ and
$N\sum_i r_i^2=(N^2-1)/12$. Thus (25) gives the exact evaluation

$$
\boxed{
\frac{(\tau I_1)^{N-1}}{N^N}
\prod_{i<j}W_\delta(p^{r_i-r_j})
=(-1)^{N-1}
\exp\left[(N^2-1)S_\delta+
\sum_{m\ge1}V_m
\left(N^2\mathbf1_{N\mid m}-1\right)\right].
}
\tag{26}
$$

This is a grid evaluation, not an integral or an assertion about its incidence. It makes the action transparent: at $\delta=0$,

$$
S_0=\frac{\pi\sqrt{15}}{10}+\frac{7\pi i}{10},
\tag{27}
$$

and at $\delta_N=\beta/N^2$ the change
$(N^2-1)(S_{\delta_N}-S_0)$ is $O(1)$. The source in (26) is also $O(1)$; its multiples-of-$N$ part is exponentially small by the coefficient bound below.

## Domain and continuation

Let

$$
\rho_\delta=\max_I\{|a_I|,|b_I|\}.
\tag{28}
$$

When $|Q|<|a_I|<1$, the Fourier series in (6) converge normally on

$$
\rho_\delta<|w|<\rho_\delta^{-1},
\qquad
|\operatorname{Im}r|<
\frac{-\log\rho_\delta}{2\pi}.
\tag{29}
$$

Every fixed derivative is normally convergent on a strict smaller annulus. This follows directly from (4)–(5), which give
$|C_m|+|V_m|\le K\rho_\delta^m/m$
with a locally bounded parameter-dependent $K$.

At the physical benchmark, put
$\kappa=\pi\sqrt{15}/2$ and $\varepsilon=e^{-\kappa}$. The exact zero-regulator values are

$$
\begin{gathered}
Q=-i\varepsilon^5,\qquad
a_1=-i\varepsilon,\qquad a_2=a_3=-\varepsilon^2,\\
b_1=\varepsilon^4,\qquad b_2=b_3=i\varepsilon^3.
\end{gathered}
\tag{30}
$$

At real $\delta\ge0$, their moduli are

$$
\begin{aligned}
|a_1|&=e^{-\kappa-15\delta/4},&
|b_1|&=e^{-4\kappa+15\delta/4},\\
|a_2|=|a_3|&=e^{-2\kappa+15\delta/8},&
|b_2|=|b_3|&=e^{-3\kappa-15\delta/8}.
\end{aligned}
\tag{31}
$$

Consequently the single annulus
$\varepsilon<|w|<\varepsilon^{-1}$, or strip
$|\operatorname{Im}r|<\sqrt{15}/4$, works for every
$0\le\delta\le\beta$, including the whole sequence $\delta_N$.
For example,

$$
|C_m|\le\frac{6\varepsilon^m}{m(1-\varepsilon^5)},
\qquad
|V_m|\le K_\beta\frac{\varepsilon^m}{m}
\tag{32}
$$

with one finite constant $K_\beta$. The latter follows by bounding the fixed logarithms in the differentiated form (4). Thus the result retains all Fourier modes uniformly in rank; it is not a truncation.

For (25), every pair ratio must initially lie in a common strict subannulus of (29). The original meromorphic gamma product then continues the combined right side of (7) along any admissible parameter or coordinate path. Beyond the initial annulus, the individual functions $h_\delta$ and $v_\delta$ may acquire logarithmic branches; their continuations must be correlated so that the full expression remains the original $W_\delta$. One cannot replace that continuation by independently reselecting logarithms or by applying the initial Fourier expansion outside its domain.

In particular, (7) and (25) authorize pointwise substitution on an already justified contour. They do not authorize moving a compact contour to a Chern–Simons completion, discarding crossed divisors, or comparing different lifts of a cycle without the corresponding transport factors. Those are separate current and contour questions.
