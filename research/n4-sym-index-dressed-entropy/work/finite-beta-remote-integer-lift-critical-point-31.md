# Exact critical point in a remote integer-lift sector

Date: 2026-10-23. At every fixed rank \(N\ge2\), the complete physical force has an exact trace-zero critical point in each sufficiently remote sector of the form constructed below. The result retains every modular mode and the original regulator \(\delta_N=\beta/N^2\). It follows from a strictly convex rational equilibrium and a holomorphic perturbation in inverse lift separation.

These critical points have real span of order \(TN\), where the integer \(T\) tends to infinity. They do not approach the triangular profile and do not resolve its nonlinear correction. No pressure, coefficient-window rate, or physical-cycle incidence is inferred. The new deduction awaits separate independent review.

## Rational equilibrium

For \(i=1,\ldots,N\), set

$$
\kappa_i=i-\frac{N+1}{2}.
\tag{1}
$$

Their sum is zero, and every difference \(\kappa_i-\kappa_j\) is an integer. The individual values may be half-integers; this does not affect pair periodicity or the trace constraint.

On the ordered real trace-zero chamber \(x_1<\cdots<x_N\), consider

$$
V_N(x)
=
N\sum_i\kappa_i x_i
-\sum_{i<j}\log(x_j-x_i)
=
\frac N2\sum_{i<j}(x_j-x_i)
-\sum_{i<j}\log(x_j-x_i).
\tag{2}
$$

The linear term dominates logarithmic growth when the span diverges, and the logarithms diverge positively at a collision while the configuration remains bounded. Thus \(V_N\) attains its minimum in the interior. Its Hessian is the positive weighted complete-graph Laplacian

$$
(L_x u)_i=\sum_{j\ne i}\frac{u_i-u_j}{(x_i-x_j)^2}.
\tag{3}
$$

It is strictly positive on the trace-zero section, so the minimum is unique. Its equation is

$$
\boxed{
\sum_{j\ne i}\frac1{x_i-x_j}=N\kappa_i,\qquad
\sum_i x_i=0.
}
\tag{4}
$$

No Lagrange multiplier remains: summing the unconstrained gradients gives zero.

Two elementary estimates will be useful. Multiplying (4) by \(x_i\) and summing gives

$$
\sum_{i<j}(x_j-x_i)=N-1.
\tag{5}
$$

Every adjacent gap contributes with coefficient \(i(N-i)\ge N-1\) to this sum. Hence

$$
x_N-x_1\le1.
\tag{6}
$$

Summing (4) over the first \(i\) particles gives

$$
\sum_{a\le i<b}\frac1{x_b-x_a}
=\frac{Ni(N-i)}2.
$$

Its summands are positive, so

$$
\boxed{
x_{i+1}-x_i\ge\frac2{Ni(N-i)}
\ge\frac8{N^3}.
}
\tag{7}
$$

Finally, every pair separation is at most one by (6). Therefore

$$
\langle u,L_xu\rangle
\ge N\|u\|_2^2
\qquad\left(\sum_i u_i=0\right).
\tag{8}
$$

The unique rational equilibrium supplies a nonsingular global \(N\)-particle starting point, rather than independent microscopic cells.

## Complete source at a collapsed folded configuration

Use the exact [affine pair force](finite-beta-affine-pair-normal-form.md), in additive notation:

$$
F_\delta(s)
=
2\pi\cot\pi s+2\pi i s
+h_\delta(s)+s h_\delta'(s)+v_\delta'(s).
\tag{9}
$$

Here \(h_\delta\) is odd and one-periodic, while \(v_\delta\) is even and one-periodic. Their complete Fourier series converge normally on the common source strip. Define

$$
c_\delta=2\pi i+h_\delta'(0),
\qquad
\gamma_\delta=-\frac2{c_\delta}.
\tag{10}
$$

For \(0\le\delta\le\beta/4\), the actual coefficient bound from [the balanced-grid theorem](finite-beta-balanced-fold-linear-step.md) gives

$$
|h_\delta'(0)|
\le4\pi\sum_{m\ge1}|mC_m|
\le\frac{4\pi(1.02)}{399}
<0.033.
\tag{11}
$$

Consequently \(c_\delta\ne0\), and both \(|\gamma_\delta|\) and its reciprocal are bounded uniformly on this regulator interval. In particular, no modular source has been discarded from the leading force: its affine term changes the leading coefficient from \(2\pi i\) to \(c_\delta\).

## Analytic inverse-separation family

Let \(t\) be a complex parameter near zero. For trace-zero \(v\) near \(\gamma_\delta x\), define

$$
\begin{aligned}
G_{\delta,i}(v,t)=\frac1N\sum_{j\ne i}\biggl[
&2\pi t\cot\!\bigl(\pi t(v_i-v_j)\bigr)
+2\pi i\bigl(\kappa_i-\kappa_j+t^2(v_i-v_j)\bigr)\\
&+t h_\delta\!\bigl(t(v_i-v_j)\bigr)\\
&+\bigl(\kappa_i-\kappa_j+t^2(v_i-v_j)\bigr)
h_\delta'\!\bigl(t(v_i-v_j)\bigr)\\
&+t v_\delta'\!\bigl(t(v_i-v_j)\bigr)
\biggr].
\end{aligned}
\tag{12}
$$

The first term has a removable singularity at \(t=0\) when \(v_i\ne v_j\). All remaining terms are holomorphic on the common source strip. Parity makes (12) an even holomorphic function of \(t\), and antisymmetry under \(i\leftrightarrow j\) makes its total force zero.

At \(t=0\),

$$
G_{\delta,i}(v,0)
=
\frac2N\sum_{j\ne i}\frac1{v_i-v_j}
+c_\delta\kappa_i.
\tag{13}
$$

Equation (4), together with \(2/\gamma_\delta=-c_\delta\), gives the exact zero

$$
G_\delta(\gamma_\delta x,0)=0.
\tag{14}
$$

On the trace-zero section its derivative is

$$
D_vG_\delta(\gamma_\delta x,0)
=-\frac2{N\gamma_\delta^2}L_x.
\tag{15}
$$

It is invertible by (8), with

$$
\left\|
\bigl(D_vG_\delta(\gamma_\delta x,0)\bigr)^{-1}
\right\|_2
\le\frac{|\gamma_\delta|^2}{2}.
\tag{16}
$$

The holomorphic implicit-function theorem now supplies a unique local trace-zero branch

$$
v_\delta(t)=\gamma_\delta x+O_N(t^2),
\qquad
G_\delta(v_\delta(t),t)=0.
\tag{17}
$$

The evenness follows from uniqueness and the evenness of (12). At fixed \(N\), the source bounds, the nonzero gaps in (7), and compactness of \(0\le\delta\le\beta/4\) permit one sufficiently small parameter neighborhood uniformly over that regulator interval. No radius uniform in increasing \(N\) is claimed.

## Physical integer subsequence

The family (12) is an auxiliary analytic family. Its connection with the actual physical force uses an exact integer identity, rather than replacing a noninteger period by an integer.

Let \(T\) be a sufficiently large positive integer and put

$$
\boxed{
r_i(T,\delta)=T\kappa_i+\frac1T v_{\delta,i}(1/T).
}
\tag{18}
$$

Every pair difference \(T(\kappa_i-\kappa_j)\) is an integer. The periodic functions in (9) can therefore be evaluated at \((v_i-v_j)/T\), while their affine factors retain the complete integer lift. Direct substitution gives

$$
G_{\delta,i}(v,1/T)
=
\frac1T\left[
\frac1N\sum_{j\ne i}
F_\delta\!\left(
T(\kappa_i-\kappa_j)+\frac{v_i-v_j}{T}
\right)\right].
\tag{19}
$$

Thus (17) proves that (18) is an exact critical point of the complete physical pair force. Its trace is exactly zero, and hence the original gauge eigenvalues \(z_i=p^{r_i}\) have determinant one.

At every fixed rank,

$$
r_i(T,\delta)
=
T\kappa_i+\frac{\gamma_\delta x_i}{T}
+O_N(T^{-3}).
\tag{20}
$$

For sufficiently large \(T\), its pair imaginary parts lie in the common physical source strip. The nearest vector divisor to each pair is its displayed integer lift, and (7) yields

$$
\min_{i\ne j,\ m\in\mathbb Z}|r_i-r_j-m|
\ge
\frac{|\gamma_\delta|}{2T}
\min_i(x_{i+1}-x_i)
\ge\frac{4|\gamma_\delta|}{TN^3}.
\tag{21}
$$

The threshold may depend on \(N\), and the last inequality is asserted only after that threshold. Consequently, for every integer rank \(N\ge2\), choosing the original regulator \(\delta=\delta_N=\beta/N^2\) gives an exact physical critical point for every sufficiently large integer \(T\). This conclusion retains the full regulator sequence through all ranks.

## Fixed-rank density

The exact pair identity also determines how the density behaves along this remote branch at fixed \(N\). To distinguish the periodic source from the vector branch in (17), denote its value at zero by

$$
\mathfrak v_\delta
=v_\delta^{\mathrm{per}}(0)
=2\sum_{m\ge1}V_m.
\tag{A1}
$$

For one pair, put \(d=x_i-x_j\) and \(K=\kappa_i-\kappa_j\). Equation (20) gives

$$
s=r_i-r_j=TK+\frac{\gamma_\delta d}{T}+O_N(T^{-3}).
$$

The Gaussian and affine-source cross terms combine exactly at leading order:

$$
2\pi iK\gamma_\delta d
+K h_\delta'(0)\gamma_\delta d
=Kc_\delta\gamma_\delta d=-2Kd.
\tag{A2}
$$

The \(T^2\) Gaussian term is \(i\pi T^2K^2\), with unit modulus. The periodic function \(v_\delta^{\mathrm{per}}\) is even, and the sine is expanded at its displayed integer zero. The full pair factor therefore obeys

$$
\begin{aligned}
\log|W_\delta(p^{r_i-r_j})|
={}&-2\log T+2\operatorname{Re}S_\delta
+\operatorname{Re}\mathfrak v_\delta\\
&+2\log\!\left(2\pi|\gamma_\delta|\,|x_i-x_j|\right)
-2(\kappa_i-\kappa_j)(x_i-x_j)
+O_N(T^{-2}).
\end{aligned}
\tag{A3}
$$

All modular modes remain in \(S_\delta,\mathfrak v_\delta,\gamma_\delta\). Let \(M=N(N-1)/2\), and write
\(\Delta(x)=\prod_{i<j}(x_j-x_i)>0\). The trace and virial identities give

$$
\sum_{i<j}(\kappa_i-\kappa_j)(x_i-x_j)
=N\sum_i\kappa_i x_i
=\frac{N(N-1)}2.
\tag{A4}
$$

Thus the complete pair magnitude has the explicit asymptotic

$$
\boxed{
\prod_{i<j}|W_\delta(p^{r_i-r_j})|
=\frac{\mathcal C_{N,\delta}}{T^{N(N-1)}}
\left(1+O_N(T^{-2})\right),
}
\tag{A5}
$$

where

$$
\mathcal C_{N,\delta}
=
e^{\,N(N-1)\operatorname{Re}S_\delta
+M\operatorname{Re}\mathfrak v_\delta-N(N-1)}
(2\pi|\gamma_\delta|)^{N(N-1)}
\Delta(x)^2>0.
\tag{A6}
$$

The original Cartan, Weyl, and fixed trace-coordinate factors are independent of \(T\); retaining their actual prefactor multiplies (A5) by its fixed modulus. At the original positive regulator \(\delta_N\), the Cartan factor is nonzero by the exact modular identity. Consequently the full fixed-rank density has the same power \(T^{-N(N-1)}\).

This is a pointwise fixed-\(N\), large-\(T\) statement. Its remainder is not asserted uniform in increasing \(N\), and it is not an integrated contribution or an entropy limit.

## Limitation for the triangular problem

The construction proves global critical-point existence in these remote sectors, but it has the wrong macroscopic support for the desired benchmark mechanism. Its real span is

$$
\max_i\operatorname{Re}r_i-\min_i\operatorname{Re}r_i
=
T(N-1)+O_N(T^{-1}).
\tag{22}
$$

Its folded roots approach one common point, while its integer lifts separate without bound. It therefore does not continue the bounded triangular configuration in [the microscopic matching theorem](finite-beta-microscopic-triangular-matching-30.md), and its local inverse does not solve that configuration's interface problem.

No deformation of the original gauge cycle to (18), no integrated local normalization, and no cancellation estimate is supplied. The theorem shows explicitly why the existence of an exact all-rank physical critical point is weaker than identifying the critical configuration and signed contribution relevant to the proposed entropy.
