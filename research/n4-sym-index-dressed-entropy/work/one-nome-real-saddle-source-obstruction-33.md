# Norm cost of real-saddle phase compensation

Date: 2026-10-23. A natural attempt to detect the large complex Whittaker operator norm is to use coherent source vectors, choose their imaginary fields to cancel the leading phase variation at a real equilibrium measure, and then control only centered fluctuations. This note proves that the normalization cost of those vectors already removes every positive quadratic rate. Adding arbitrary correlated imaginary Gaussian squeezing does not improve the optimized rate on the reflection-symmetric real slice. This rules out this particular family of tests; it is not an upper bound for the full degree-damped operator or for arbitrary coherent vectors. The derivation is new and awaits separate review.

## Exact test and positive equilibrium

Use the operator normalization of [the Whittaker norm theorem](one-nome-whittaker-norm-obstruction-32.md). Fix $0<|p|<1$ and set

$$
c_m=\frac1{1-p^m},\qquad
C_m=\operatorname{Re}c_m>0,\qquad
t_m=-\operatorname{Im}c_m,\qquad
g_m=|1-p^m|=|c_m|^{-1}.
\tag{1}
$$

The pure-vector coefficient is $f_m^{(0)}=1-c_m$, with imaginary part $t_m$. The stable positive Fock norm is

$$
\|p_\nu\|_g^2=z_\nu\prod_{m\in\nu}g_m.
$$

Let $\mathsf D$ count symmetric-function degree. For $0<r\le1$, the operator

$$
A_{N,r}=r^{\mathsf D/2}R_N^*M_{W_{N,p}}R_Nr^{\mathsf D/2}
\tag{2}
$$

has the same norm as $r^{\mathsf D}D_N$. The intervening diagonal phase from the stable bilinear pairing is unitary and commutes with degree. Its exact density is

$$
W_{N,p}(U)=\frac1{(p;p)_\infty}
\exp\sum_{m\ge1}\frac{1-c_m}{m}|p_m(U)|^2.
\tag{3}
$$

Choose a finite mode set $S$ and arbitrary coefficients $v_m$, $m\in S$. The real external potential is

$$
V(z)=\sum_{m\in S}\frac{v_mz^m+\overline v_mz^{-m}}m.
$$

For a probability measure $\mu$ on the unit circle put $u_m=\int z^m\,d\mu(z)$ and

$$
\mathcal E_v(\mu)
=-\sum_{m\ge1}\frac{C_m|u_m|^2}{m}
+2\operatorname{Re}\sum_{m\in S}\frac{v_mu_m}{m}.
\tag{4}
$$

The energy is interpreted as $-\infty$ if its negative series diverges. There is a unique maximizing probability measure $\mu_v$. Existence follows from compactness and upper semicontinuity of logarithmic energy. Strict concavity follows because every $C_m>0$ and the Fourier coefficients determine a measure.

The Haar empirical-measure large-deviation theorem of [Hiai–Petz](https://www.numdam.org/item/AIHPB_2000__36_1_71_0.pdf), followed by the Laplace principle for the continuous pair perturbation in (3), gives

$$
\lim_{N\to\infty}\frac1{N^2}
\log\int |W_{N,p}(U)|e^{N\sum_iV(z_i)}dU
=\mathcal E_v(\mu_v).
\tag{5}
$$

Indeed, $C_m-1$ decays exponentially, so the added pair functional is continuous and bounded on probability measures. The Haar rate is $\sum_{m\ge1}|u_m|^2/m$, with zero at the uniform measure. The scalar prefactor in (3) has zero quadratic rate. Thus (5) retains the entire vector interaction.

In the rest of the note, $u_m$ means the Fourier coefficient of this actual positive equilibrium $\mu_v$.

## Coherent phase compensation

For a coefficient list $a$ of finite support define

$$
F_{N,a}=\exp\left(N\sum_m\frac{a_mp_m}{m}\right),
\qquad
\|F_{N,a}\|_g^2
=\exp\left(N^2\sum_m\frac{g_m|a_m|^2}{m}\right).
\tag{6}
$$

Choose

$$
a_m=r^{-m/2}(v_m+i t_m\overline u_m),\qquad
b_m=r^{-m/2}(v_m-i t_m\overline u_m),\qquad m\in S,
\tag{7}
$$

and zero coefficients outside $S$. In the matrix element
$\langle F_{N,a},A_{N,r}F_{N,b}\rangle$, the added angular potential is exactly

$$
\sum_{m\in S}\frac{
(v_m-i t_m\overline u_m)z^m
+(\overline v_m-i t_mu_m)z^{-m}}m.
\tag{8}
$$

Its real part is $V$. For each active mode, the total imaginary interaction becomes

$$
\frac{t_m}{m}\left[
|p_m-Nu_m|^2-N^2|u_m|^2
\right].
\tag{9}
$$

Thus (7) cancels the order-$N$ imaginary fluctuation at the real equilibrium. Modes outside $S$ remain exactly as in (3). It is unnecessary to estimate any fluctuation in order to bound the test from above.

Define the normalized test

$$
Q_N=\frac{|
\langle F_{N,a},A_{N,r}F_{N,b}\rangle|}
{\|F_{N,a}\|_g\|F_{N,b}\|_g}.
$$

The modulus inequality, (5), and (6) give

$$
\begin{aligned}
\limsup_{N\to\infty}N^{-2}\log Q_N
\le{}&-\sum_{m\ge1}\frac{C_m|u_m|^2}{m}\\
&+\sum_{m\in S}\frac{
2\operatorname{Re}(v_mu_m)
-g_mr^{-m}(|v_m|^2+t_m^2|u_m|^2)}m.
\end{aligned}
\tag{10}
$$

Completing the square in $v_m$ yields

$$
\boxed{
\limsup_{N\to\infty}N^{-2}\log Q_N
\le
\sum_{m\in S}\frac{H_m(r)|u_m|^2}{m}
-\sum_{m\notin S}\frac{C_m|u_m|^2}{m},
}
\tag{11}
$$

where

$$
H_m(r)=r^m|c_m|-C_m
-r^{-m}\frac{(\operatorname{Im}c_m)^2}{|c_m|}.
\tag{12}
$$

The function $x|c_m|-(\operatorname{Im}c_m)^2/(x|c_m|)$ increases with $x>0$. Since $r^m\le1$,

$$
H_m(r)\le H_m(1)
=C_m\left(\frac{C_m}{|c_m|}-1\right)\le0.
\tag{13}
$$

Every such coherent test has nonpositive quadratic rate. When $p^m$ is nonreal and $u_m\ne0$ for an active mode, its contribution in (13) is strictly negative. This includes arbitrarily strong real external potentials and gapped real equilibrium measures. No local central-limit theorem or unproved signed saddle asymptotic is used in the upper estimate.

## Diagonal imaginary squeezing

The same obstruction persists if part of the phase compensation is moved into quadratic holomorphic source terms. For clarity take real $v_m,u_m$; this includes reflection-symmetric real potentials. Modes are independent in the Fock norm, so work with one active mode and suppress its index. Put $x=r^m$, $g=g_m$, $t=t_m$, and choose a real number $\lambda$ satisfying

$$
|\lambda t|g<x.
\tag{14}
$$

The effective sources after degree damping are

$$
\begin{aligned}
G:&\quad -\frac{i\lambda t}{2m}p_m^2
+\frac Nm\bigl(v-i(1-\lambda)tu\bigr)p_m,\\
\overline F:&\quad -\frac{i\lambda t}{2m}p_{-m}^2
+\frac Nm\bigl(v-i(1-\lambda)tu\bigr)p_{-m}.
\end{aligned}
\tag{15}
$$

To obtain the actual Fock vectors, divide the quadratic coefficients by $x$ and the linear coefficients by $\sqrt x$. Condition (14) is exactly their Gaussian normalizability condition. The added quadratic terms are purely imaginary on the unitary contour, so the modulus integral still has potential $V$ and energy (4). Expanding around $p_m=Nu$ shows that the leading imaginary linear fluctuation is again canceled.

For a complex Gaussian coordinate of variance $g$,

$$
\left\|e^{s z^2/2+\ell z}\right\|^2
=\frac{
\exp\left[\dfrac{g(|\ell|^2+g\operatorname{Re}(s\overline\ell^2))}
{1-g^2|s|^2}\right]}
{\sqrt{1-g^2|s|^2}}.
\tag{16}
$$

Applying this with $z=p_m/\sqrt m$, the quadratic-rate normalization cost of the paired vectors is $m^{-1}\mathcal C_\lambda(v,u)$, where

$$
\mathcal C_\lambda(v,u)=
\frac{g}{x[1-(g\lambda t/x)^2]}
\left[v^2+(1-\lambda)^2t^2u^2
+\frac{2g\lambda(1-\lambda)t^2}{x}vu\right].
\tag{17}
$$

The determinant factor in (16) is independent of $N$. Direct square completion gives the exact identity

$$
\sup_{v\in\mathbb R}
\{2vu-\mathcal C_\lambda(v,u)\}
=\left(\frac{x}{g}-\frac{g t^2}{x}\right)u^2.
\tag{18}
$$

The result is independent of $\lambda$. Subtracting $C_mu^2$ recovers precisely $H_m(r)u^2$ from (12). Therefore every admissible amount of diagonal imaginary squeezing leaves the same nonpositive optimized bound. The endpoint $\lambda=0$ is the coherent calculation; full quadratic compensation, when normalizable, is $\lambda=1$.

## Correlated imaginary squeezing

The same calculation permits arbitrary mixing between the finitely many active modes. Continue to assume real $v_m,u_m$, and use the normalized mode coordinates

$$
z_m=p_m/\sqrt m,\qquad
\mathsf u_m=u_m/\sqrt m,\qquad
\mathsf v_m=v_m/\sqrt m.
$$

Put $T=\operatorname{diag}(t_m)$ and $G=\operatorname{diag}(g_mr^{-m})$. The latter is the effective covariance for the norm of a source specified after degree damping. Let $K$ be any real symmetric matrix on the active modes. Use the paired effective sources

$$
-\frac i2 z^TKz+N[\mathsf v-i(T-K)\mathsf u]^Tz,
\tag{19}
$$

and its negative-mode counterpart with the same coefficients. Their added quadratic potential is purely imaginary on the unitary contour. At the real equilibrium, the imaginary linear fluctuation of the complete bath and both sources cancels exactly. Their real potential is still (4).

Define

$$
Q=G^{1/2}KG^{1/2},\quad
w=G^{-1/2}\mathsf u,\quad
x=G^{1/2}\mathsf v,\quad
y=G^{1/2}(T-K)\mathsf u.
$$

The exact normalizability condition is $\|Q\|_2<1$. Integrating the real and imaginary parts of the complex Fock Gaussian gives, apart from the rank-independent determinant prefactor, the quadratic-rate norm cost

$$
\mathcal C_K=x^TMx+y^TMy+2x^TQM y,
\qquad M=(I-Q^2)^{-1}.
\tag{20}
$$

Here $M$ commutes with $Q$ because it is a function of $Q$; no commutation between $K$ and $T$ or $G$ is assumed. Completing the square in $x$ yields

$$
\begin{aligned}
\sup_x\{2x^Tw-\mathcal C_K\}
&=w^T(I-Q^2)w-2w^TQy-y^Ty\\
&=w^Tw-\|Qw+y\|_2^2\\
&=\mathsf u^TG^{-1}\mathsf u-\mathsf u^TTGT\mathsf u.
\end{aligned}
\tag{21}
$$

The last equality uses $Qw+y=G^{1/2}T\mathsf u$. The result is independent of the entire squeezing matrix. Subtracting the bath's real equilibrium energy again gives exactly the right side of (11), and hence a nonpositive rate. Off-diagonal imaginary squeezing therefore does not repair this family of real-equilibrium tests. Squeezing with a nonzero real quadratic part changes the modulus equilibrium and is outside this theorem.

## Remaining operator problem

The unweighted operator still has the strictly positive quadratic lower bound established in batch 32. Equations (11)–(18) explain why reproducing that lower bound with real-equilibrium phase compensation is ineffective: the norm required to prepare the compensating sources costs at least the prospective gain.

This does not restrict the determinant-localized polynomial tests used in that lower bound, homogeneous coefficient-selected coherent vectors, Gaussian states with a real quadratic potential, coherent states whose relevant equilibrium contour is complex, or a direct contraction with the complete physical source. In particular, it neither proves nor refutes a rank-uniform estimate $\|D_N|_d\|\le C\kappa^d$ with $\kappa<7/6$. The degree-damped operator and the actual signed trace remain open targets.
