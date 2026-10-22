# Balanced folded grid and its full-source linear correction

Date: 2026-10-23. A balanced binary lift of the uniform folded grid has a uniformly invertible full physical force Jacobian on the trace-zero section. Its first Newton displacement is $O(\log N/N)$ in the maximum norm, despite an order-one force at the starting grid. Both statements retain every affine-source mode and the original regulator $\delta_N=\beta/N^2$.

This gives a controlled linear step, not a nonlinear stationary construction. The guaranteed vector-pole clearance is only $1/N$, so the displacement bound is too large for the direct uniform Taylor-ball argument. A pole-scaled or microscopic nonlinear estimate is still required. The deductions await independent review. The [script](finite-beta-balanced-fold-linear-step.py) and [data](finite-beta-balanced-fold-linear-step.json) certify only the explicit arithmetic majorants; they perform no Newton iteration.

The [affine pair form](finite-beta-affine-pair-normal-form.md) supplies the full source. The existing balanced triangular lift constructions use the same rounding mechanism at the level of empirical measures; the new result here concerns the actual force Jacobian and its structured inverse.

## Balanced lift

For $j=0,\ldots,N-1$, put

$$
x_j=\frac{j+1/2}{N},\qquad
A_j=\sum_{\ell=0}^{j-1}x_\ell=\frac{j^2}{2N},\qquad
K_j=\left\lfloor A_j+\frac12\right\rfloor.
$$

Set

$$
k_j=-(K_{j+1}-K_j)\in\{0,-1\},\qquad
\bar s=\frac{A_N-K_N}{N},\qquad
s_j=x_j+k_j-\bar s.
\tag{1}
$$

Then $\sum_js_j=0$, so $z_j=p^{s_j}$ has determinant one. The folded positions remain a uniform grid, and every pair is a distance at least $1/N$ from an integer vector divisor. Their real differences lie in $(-2,2)$.

Let

$$
R_j=A_j-K_j-\frac jN(A_N-K_N),\qquad 0\le j\le N.
$$

The rounding error is at most $1/2$, so

$$
R_0=R_N=0,\qquad |R_j|\le1,\qquad
s_j=R_{j+1}-R_j.
\tag{2}
$$

Thus the force-bearing lift sequence is a cyclic discrete derivative of a uniformly bounded sequence. This cancellation is lost by bounding each $s_j$ independently.

## Exact grid force

Write the full force as

$$
F_\delta(s)=2\pi\cot(\pi s)+2\pi i s+S_\delta(s),
$$
$$
S_\delta(s)=h_\delta(s)+s h_\delta'(s)+v_\delta'(s),
\qquad
h_\delta(s)=\sum_{m\ge1}C_m(e^{2\pi ims}-e^{-2\pi ims}),
\tag{3}
$$

using additive notation for the periodic functions. The coefficients $C_m,V_m$ are the actual complete modular coefficients. Put

$$
D_\delta^\circ(s)=h_\delta'(s)
=2\pi i\sum_{m\ge1}mC_m(e^{2\pi ims}+e^{-2\pi ims}).
$$

At the folded grid, the cotangent sum vanishes exactly. The averages of $h_\delta$ and $v_\delta'$ also vanish: a mode not divisible by $N$ sums to zero, and a mode divisible by $N$ is an odd difference of two identical values. Hence the normalized full force is

$$
\boxed{
f_j:=\frac1N\sum_{\ell\ne j}F_{\delta_N}(s_j-s_\ell)
=2\pi i s_j+\bar D_N s_j
-\frac1N\sum_\ell
D_{\delta_N}^\circ(x_j-x_\ell)s_\ell,
}
\tag{4}
$$
$$
\bar D_N=\frac1N\sum_\ell D_{\delta_N}^\circ(x_j-x_\ell).
$$

The last average is independent of $j$. Equation (4) includes all modes divisible by $N$ through $\bar D_N$; no root-limit truncation is made.

Write $f=2\pi i\mathsf B_Ns$. This is a circular convolution operator. If

$$
\kappa=2\sum_{m\ge1}|mC_m|,
$$

then

$$
\|\mathsf B_N\|_{\infty\to\infty}\le1+2\kappa.
\tag{5}
$$

Because circular convolution commutes with the cyclic difference, (2) gives $f=2\pi i\,\Delta(\mathsf B_NR)$ with $\|\mathsf B_NR\|_\infty\le1+2\kappa$. Thus the complete source preserves the useful discrepancy structure of the force.

## Bare inverse and discrete variation

Let $\mathsf A_N$ be the positive cotangent force Laplacian on the trace-zero section. Its nonconstant Fourier eigenvalues are

$$
a_m=\frac{4\pi^2m(N-m)}N,\qquad 1\le m\le N-1.
\tag{6}
$$

This follows from the finite identity

$$
\sum_{\ell=1}^{N-1}
\frac{1-\cos(2\pi m\ell/N)}{\sin^2(\pi\ell/N)}
=2m(N-m).
$$

The bare full force Jacobian is

$$
\mathsf J_0=-\mathsf A_N+2\pi i I
\tag{7}
$$

on this section. The zero constant mode is omitted throughout.

The convolution kernel of $\mathsf A_N^{-1}$ is

$$
G_\ell=\frac1N\sum_{m=1}^{N-1}a_m^{-1}e^{2\pi im\ell/N}
=\frac1{2\pi^2N}\sum_{m=1}^{N-1}
\frac{\cos(2\pi m\ell/N)}m.
\tag{8}
$$

The second equality uses integer $\ell$. Extend that cosine expression to a smooth periodic function of real $\ell$. Its derivative and the finite sine-sum formula give

$$
\sum_{\ell=0}^{N-1}|G_{\ell+1}-G_\ell|
\le\frac1{2\pi^2N}
\int_0^{2\pi}\left|\sum_{m=1}^{N-1}\sin(m\theta)\right|d\theta
\le\frac{1+\log N}{\pi N}.
\tag{9}
$$

For the last inequality use

$$
\left|\sum_{m=1}^{N-1}\sin(m\theta)\right|
\le\min\left(N,\frac1{|\sin(\theta/2)|}\right)
$$

and $\sin(\theta/2)\ge\theta/\pi$ on $0\le\theta\le\pi$. Discrete summation by parts therefore proves

$$
\boxed{
\|\mathsf A_N^{-1}\Delta R\|_\infty
\le\frac{1+\log N}{\pi N}\|R\|_\infty.
}
\tag{10}
$$

There is also a uniform unstructured inverse bound. Parseval and Cauchy–Schwarz imply

$$
\|\mathsf A_N^{-1}\|_{\infty\to\infty}
\le\left(\sum_{m=1}^{N-1}a_m^{-2}\right)^{1/2}
\le\frac1{\sqrt{12}\pi}.
\tag{11}
$$

Indeed $a_m\ge2\pi^2\min(m,N-m)$, and the resulting sum is bounded by twice the convergent reciprocal-square sum. Thus the Neumann factor $2\pi i\mathsf A_N^{-1}$ has norm at most $1/\sqrt3<1$, and

$$
\boxed{
\|\mathsf J_0^{-1}\|_{\infty\to\infty}
\le c_0:=\frac1{2\pi(\sqrt3-1)}.
}
\tag{12}
$$

Equations (10) and (12) retain the distinction between a small correction to a discrepancy force and the merely bounded inverse for arbitrary forcing.

## Full physical Jacobian

The complete source gives a uniformly bounded perturbation of (7) on this real lifted grid. Let $\epsilon=e^{-\pi\sqrt{15}/2}<1/400$. The exact coefficient formulas imply, for $0\le\delta\le\beta/4$ and every $m\ge1$,

$$
|C_m|\le1.02\,\frac{\epsilon^m}{m},\qquad
|V_m|\le3.3\,\frac{\epsilon^m}{m}.
\tag{13}
$$

For clarity, these convenient constants follow from the actual modular bases:

$$
|a_1|\le\epsilon,\quad |a_2|=|a_3|\le2\epsilon^2,\quad
|b_1|\le3\epsilon^4,\quad |b_2|=|b_3|\le\epsilon^3,
\quad |Q|=\epsilon^5.
$$

Thus $\sum_I|a_I|^m\le(1+4\epsilon)\epsilon^m$ and $\sum_I|b_I|^m\le(3\epsilon^3+2\epsilon^2)\epsilon^m$. In the explicit formula for $V_m$, the flavor weights satisfy $|1-\Delta_I/\tau_{\rm e}|\le3$, $|1+(1-\Delta_I)/\tau_{\rm e}|\le8$, and $|1/\tau_{\rm e}|<7$. Bounding its three terms with these inequalities gives (13). The script checks the resulting scalar majorants using $\epsilon\le1/400$.

For real $|s|\le2$, differentiate (3) to obtain

$$
|S_\delta'(s)|
\le8\pi(1.02)\frac{\epsilon}{1-\epsilon}
+\{16\pi^2(1.02)+8\pi^2(3.3)\}
\frac{\epsilon}{(1-\epsilon)^2}
<1.13.
\tag{14}
$$

The source Jacobian is the symmetric Laplacian

$$
(\mathsf E_Nu)_j
=\frac1N\sum_{\ell\ne j}
S_{\delta_N}'(s_j-s_\ell)(u_j-u_\ell).
$$

It preserves the trace-zero section and has $\|\mathsf E_N\|_\infty<2.26$. The actual Jacobian is $\mathsf J_N=\mathsf J_0+\mathsf E_N$. Equations (12) and (14) give

$$
\|\mathsf J_0^{-1}\mathsf E_N\|_\infty<\frac12,
$$

and hence

$$
\boxed{\quad
\|\mathsf J_N^{-1}\|_{\infty\to\infty}<0.43
\quad(N\ge2).
\quad}
\tag{15}
$$

This is a uniform inverse of the actual finite-rank trace-section force Jacobian at the specified balanced grid, including all physical source modes. It is not an inverse theorem at arbitrary nearby configurations.

## Structured first Newton displacement

Let

$$
u=-\mathsf J_N^{-1}f.
$$

Apply the full-source Neumann inverse, then the bare factor in (12), then the summation-by-parts estimate (10) to the force representation (4)–(5). Since $\|R\|_\infty\le1$,

$$
\|u\|_\infty
\le
\frac{2(1+2\kappa)}
{(1-\|\mathsf J_0^{-1}\mathsf E_N\|_\infty)(1-1/\sqrt3)}
\frac{1+\log N}{N}.
$$

The explicit majorants above give

$$
\boxed{\quad
\|u\|_\infty<10\,\frac{1+\log N}{N}.
\quad}
\tag{16}
$$

The constant is deliberately coarse. The point of (16) is its rank dependence, produced by the oscillatory balanced lift rather than by a small raw force.

## Nonlinear limitation

The starting configuration has vector-pole clearance $1/N$. A maximum-norm ball of radius $c/N$ is therefore an elementary common pole-free neighborhood, but (16) does not place the Newton displacement inside it. Even within such a ball, the direct absolute estimate on the second force derivative has scale $N^2$: a folded separation of order $k/N$ gives a cotangent second derivative of order $N^3/k^3$, followed by the normalized sum over particles. Thus the usual maximum-norm quadratic-remainder estimate does not close with the bound in (16).

This is a limitation of the current estimates, not an impossibility theorem for a nearby critical point. A successful nonlinear construction must control the differences $u_j-u_\ell$ relative to their individual folded separations, exploit their complex direction, or solve a microscopic cell equation before applying a global inverse. Uniform invertibility at the initial grid and a vanishing unscaled displacement do not establish such control.

The result supplies a concrete full-source linear approximation at every rank. It leaves the exact stationary construction, physical-cycle incidence, local integrated normalization, and signed noncancellation unresolved.

Run the arithmetic bound check with

~~~sh
uv run research/n4-sym-index-dressed-entropy/work/finite-beta-balanced-fold-linear-step.py
~~~
