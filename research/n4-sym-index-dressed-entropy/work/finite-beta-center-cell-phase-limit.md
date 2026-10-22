# Collective center-cell phase from a macroscopic resolvent

Date: 2026-10-22. The complete real FI cell has a rank-uniform asymptotic phase profile determined by a bounded self-adjoint integral operator. Its signed average has one explicit phase, with a strictly positive modulus bounded away from zero. The same profile applies uniformly to translated cells with integer centers \(m=o(K)\), provided their inverse on the constant vector stays uniformly bounded. This is a precise interface between the collective cell average and the ordered-minor edge problem.

The base-cell assertion is unconditional. An explicit inverse estimate also verifies the translated-cell hypothesis throughout \(|m|+1/2\leq\sqrt K/16\), for \(K\geq10000\). This does not control the relative phases or magnitudes of the integer-center values \(E_K(m)\), so it does not by itself prove a lower bound for the complete center integral. The deductions await independent review.

## Matrix and exact endpoint flow

Use the bare finite-strip matrices

$$
\begin{aligned}
M_K(\xi)_{jk}
&=\int_{-1}^{1}e^{i\pi Ku^2+2\pi i(j-k+\xi)u}\,du,\\
U_K(\xi)_{jk}
&=\frac{e^{i\pi/4}}{\sqrt K}
e^{-i\pi(j-k+\xi)^2/K},\\
E_K(\xi)&=e^{i\pi\xi^2}\det M_K(\xi),
\qquad \sigma_K=(-1)^K,
\qquad 0\leq j,k<K.
\end{aligned}
\tag{1}
$$

For real \(\xi\), \(U_K(\xi)\) is unitary. The complete functional is \(e^{-i\pi/4}\int_{\mathbb R}E_K(\xi)\,d\xi\), as in the [finite window transfer](finite-beta-center-flag-transfer-determinant.md).

Integration by parts in each moment gives the exact [endpoint flow](finite-beta-center-cell-sector.md):

$$
\frac{E_K'(\xi)}{E_K(\xi)}
=2i\sigma_K\sin(2\pi\xi)\,c_K(\xi),
\qquad
c_K(\xi)=\frac1K\mathbf1^{\mathsf T}M_K(\xi)^{-1}\mathbf1,
\tag{2}
$$

where the inverse exists. No approximation has been made in the center chirp.

The Toeplitz symbol on \(0\leq q\leq1\) is

$$
f_{K,\xi}(q)
=e^{i\pi Kq^2+2\pi i\xi q}
+e^{i\pi K(q-1)^2+2\pi i\xi(q-1)}.
\tag{3}
$$

Its modulus is at most two. Thus \(\|M_K(\xi)\|_{\rm op}\leq2\), uniformly on the entire real axis. This bound will be used to extend convergence from smooth test functions to \(L^2\).

## Macroscopic integral operator

On \(L^2(0,1)\), define

$$
B_\alpha(x,y)
=\frac1{2\pi}\left[
\frac{e^{2\pi i\alpha}}{1+x-y}
+\frac{e^{-2\pi i\alpha}}{1-x+y}
\right],
\qquad |\alpha|\leq\frac12.
\tag{4}
$$

The corner singularities are interpreted through the bounded integral operator obtained by extension from compactly supported smooth functions. It obeys

$$
\boxed{
B_\alpha^*=B_\alpha,
\qquad
\|B_\alpha\|_{\rm op}\leq\frac1{\sqrt3}.
}
\tag{5}
$$

For the norm, the absolute kernel is bounded by that of \(B_0\). The weighted Schur bound for the finite positive Cauchy matrix

$$
\frac1{2\pi}
\left[\frac1{K+j-k}+\frac1{K-j+k}\right]_{j,k=0}^{K-1}
$$

is \(1/\sqrt3\), proved in the [complete-cell construction](finite-beta-center-cell-sector.md). Its Riemann sums converge on compactly supported test functions to the kernel \(B_0\). The uniform bound therefore passes to the limit and gives its bounded extension. Kernel domination then gives the same bound for \(B_\alpha\). The identity \(B_\alpha(x,y)=\overline{B_\alpha(y,x)}\) proves self-adjointness. The operator depends continuously in norm on \(\alpha\).

For \(\sigma\in\{1,-1\}\), put

$$
L_{\sigma,\alpha}=I-i\sigma B_\alpha,
\qquad
c_\sigma(\alpha)
=\left\langle1,L_{\sigma,\alpha}^{-1}1\right\rangle_{L^2(0,1)}.
\tag{6}
$$

The scalar product is conjugate-linear in its first entry. The constant function has norm one. Since \(B_\alpha\) is self-adjoint, \(L_{\sigma,\alpha}\) is invertible with inverse norm at most one. The spectral theorem gives

$$
\boxed{
\frac34\leq\operatorname{Re}c_\sigma(\alpha)\leq1,
\qquad
|\operatorname{Im}c_\sigma(\alpha)|\leq\frac{\sqrt3}{4}.
}
\tag{7}
$$

Indeed, \((I-i\sigma B)^{-1}=(I+i\sigma B)(I+B^2)^{-1}\), and the spectrum of \(B\) lies in \([-1/\sqrt3,1/\sqrt3]\).

## Strong convergence and its uniformity

Let \(J_K:\mathbb C^K\to L^2(0,1)\) be the isometry

$$
(J_Kv)(x)=\sqrt K\,v_j,
\qquad j/K\leq x<(j+1)/K,
\qquad P_K=J_KJ_K^*.
\tag{8}
$$

Thus \(J_K^*1=K^{-1/2}\mathbf1\). Lift a matrix \(A\) by
\(\widehat A=J_KAJ_K^*+(I-P_K)\).

Let \(h_K/K\to0\). Uniformly for integer \(|m|\leq h_K\), \(|\alpha|\leq1/2\), and on each fixed \(L^2\) test vector, the following strong limits and their adjoint limits hold:

$$
\boxed{
\begin{aligned}
\widehat U_K(m+\alpha)&\longrightarrow I,\\
\widehat M_K(m+\alpha)
&\longrightarrow L_{\sigma_K,\alpha}.
\end{aligned}
}
\tag{9}
$$

The parity dependence means that the corresponding limit is used on each of the two parity subsequences.

Here are details that distinguish (9) from an operator-norm assertion. For a smooth function supported in a compact subinterval of \((0,1)\), the sampled Gaussian sum for \(U_K(m+\alpha)\) has its principal stationary point at
\(y=x+(m+\alpha)/K\). Poisson summation of that sampled sum gives stationary points shifted by every integer. Only the principal point can meet this compact support for \(0\leq x\leq1\), once \(K\) is large; all other terms are bounded by repeated integration by parts. The stationary Gaussian factor cancels \(e^{i\pi/4}\), leaving the test function at \(x+(m+\alpha)/K\), which tends to its value at \(x\). This is uniform for the stated \(m,\alpha\). Unitarity extends the convergence to every \(L^2\) test vector and also gives the adjoint convergence.

For the endpoint correction, define

$$
F_K(a)=\int_0^\infty e^{-2\pi ay-i\pi Ky^2}\,dy,
\qquad a>0.
\tag{10}
$$

The exact two-tail formula is

$$
(U_K(\xi)-M_K(\xi))_{jk}
=i\sigma_K\left[
e^{2\pi i\xi}F_K(K+j-k+\xi)
+e^{-2\pi i\xi}F_K(K-j+k-\xi)
\right].
\tag{11}
$$

For \(a>0\),

$$
\left|F_K(a)-\frac1{2\pi a}\right|
\leq\frac{K}{4\pi^2a^3}.
\tag{12}
$$

This follows from \(|e^{-i\pi Ky^2}-1|\leq\pi Ky^2\) under the absolutely convergent Laplace integral. When the input test function stays a fixed distance from both endpoints, both arguments in (11) are bounded below by a positive multiple of \(K\), uniformly in the output coordinate. Equation (12), the condition \(m=o(K)\), and Riemann summation therefore give the strong limit \(i\sigma_K B_\alpha\) for the correction.

The norms of the correction matrices are uniformly bounded by three, using \(\|U_K\|=1\) and (3). Density now extends the convergence to all \(L^2\) vectors. Applying the same argument to the transposed conjugate kernels proves the adjoint limit. Compactness of the \(\alpha\)-interval, or directly the uniformly bounded phase factors in (11), makes these strong limits uniform in \(\alpha\). They are also uniform in all \(|m|\leq h_K\).

Equation (9) is not convergence in operator norm. The microscopic endpoint operators can remain nontrivial, and their determinants are not evaluated by this argument.

## The base-cell limit

The established inverse estimate

$$
\sup_{|\alpha|\leq1/2}
\|M_K(\alpha)^{-1}\|_{\rm op}\leq\frac{100}{41},
\qquad K\geq10000,
\tag{13}
$$

together with (9), gives the strong resolvent limit. In particular,

$$
\sup_{|\alpha|\leq1/2}
\left|c_K(\alpha)-c_{\sigma_K}(\alpha)\right|\longrightarrow0.
\tag{14}
$$

Define

$$
F_\sigma(\alpha)
=\exp\left[
2i\sigma\int_0^\alpha
\sin(2\pi t)c_\sigma(t)\,dt
\right].
\tag{15}
$$

Integrating the exact logarithmic flow (2) proves the uniform asymptotic

$$
\boxed{
\sup_{|\alpha|\leq1/2}
\left|\frac{E_K(\alpha)}{E_K(0)}
-F_{\sigma_K}(\alpha)\right|\longrightarrow0.
}
\tag{16}
$$

The error is uniform in the cell, but no explicit decay rate is claimed. The large-rank limit has retained a nonconstant, order-one complex phase. Replacing it by the value at \(\alpha=0\) would change the leading signed cell average.

## Exact phase of the limiting cell average

The transpose and adjoint symmetries of (4) imply

$$
c_\sigma(-\alpha)=c_\sigma(\alpha),
\qquad
c_{-\sigma}(\alpha)=\overline{c_\sigma(\alpha)},
\qquad
c_\sigma(1/2-\alpha)=\overline{c_\sigma(\alpha)}.
\tag{17}
$$

For the last identity use
\(B_{1/2-\alpha}=-B_\alpha^{\mathsf T}\).
Consequently \(F_\sigma\) is even, \(F_{-\sigma}=\overline{F_\sigma}\), and

$$
\boxed{
F_\sigma(1/2)=e^{i\sigma\phi},
\qquad
F_\sigma(1/2-\alpha)
=e^{i\sigma\phi}\overline{F_\sigma(\alpha)},
\qquad
\frac3{2\pi}\leq\phi\leq\frac2\pi.
}
\tag{18}
$$

The endpoint modulus is exactly one. The phase bounds follow from (7), since
\[
\phi=2\int_0^{1/2}\sin(2\pi t)\operatorname{Re}c_+(t)\,dt.
\]
For \(0\leq\alpha\leq1/2\), the phase of \(F_+(\alpha)\) increases from zero to \(\phi\). Also (7) gives

$$
e^{-\sqrt3/(2\pi)}
\leq |F_\sigma(\alpha)|
\leq e^{\sqrt3/(2\pi)}.
\tag{19}
$$

Pairing \(\alpha\) with \(1/2-\alpha\) in the complete cell integral now proves

$$
\boxed{
\begin{aligned}
C_\sigma
:=\int_{-1/2}^{1/2}F_\sigma(\alpha)\,d\alpha
&=e^{i\sigma\phi/2}c_*,\\
e^{-\sqrt3/(2\pi)}\cos(1/\pi)
&\leq c_*\leq e^{\sqrt3/(2\pi)}.
\end{aligned}
}
\tag{20}
$$

Here \(c_*\) is real, positive, and independent of \(\sigma\). In particular, the complete base cell obeys the signed asymptotic

$$
\boxed{
\int_{-1/2}^{1/2}E_K(\alpha)\,d\alpha
=E_K(0)e^{i\sigma_K\phi/2}\bigl(c_*+o(1)\bigr).
}
\tag{21}
$$

This identifies the leading phase of the cell average. It is stronger than merely placing the cell in an unspecified half-plane.

## Transfer to a moving integer cell

Let \(\mathcal M_K\subset\mathbb Z\) satisfy
\(\max_{m\in\mathcal M_K}|m|=o(K)\). Suppose \(M_K(m+\alpha)\) is invertible throughout these cells and, for some fixed \(A<\infty\),

$$
\sup_{\substack{m\in\mathcal M_K\\|\alpha|\leq1/2}}
\frac{\|M_K(m+\alpha)^{-1}\mathbf1\|_2}{\sqrt K}
\leq A.
\tag{22}
$$

Then (16) and (21) extend uniformly to the moving cells:

$$
\boxed{
\begin{aligned}
\sup_{\substack{m\in\mathcal M_K\\|\alpha|\leq1/2}}
\left|\frac{E_K(m+\alpha)}{E_K(m)}
-F_{\sigma_K}(\alpha)\right|&\longrightarrow0,\\
\int_{-1/2}^{1/2}E_K(m+\alpha)\,d\alpha
&=E_K(m)e^{i\sigma_K\phi/2}\bigl(c_*+o(1)\bigr).
\end{aligned}
}
\tag{23}
$$

Only the inverse on the constant vector is needed, rather than a bound on the entire inverse. To prove this, write
\(v_K=J_KM_K(m+\alpha)^{-1}J_K^*1\) and
\(w_{\sigma,\alpha}=(L_{\sigma,\alpha}^*)^{-1}1\).
Then \(\widehat M_Kv_K=1\), and

$$
\left\langle1,v_K\right\rangle-c_{\sigma,\alpha}
=\left\langle
\bigl(L_{\sigma,\alpha}^*-\widehat M_K^*\bigr)
w_{\sigma,\alpha},v_K
\right\rangle,
\qquad c_{\sigma,\alpha}:=c_\sigma(\alpha).
\tag{24}
$$

The vectors \(w_{\sigma,\alpha}\) form a compact set as \(\alpha\) varies. Uniform adjoint strong convergence in (9), uniform operator bounds, and (22) make the right side tend uniformly to zero. Equation (2), with \(\sin(2\pi(m+\alpha))=\sin(2\pi\alpha)\), then proves (23).

This criterion separates the macroscopic cell phase from microscopic edge stability. A uniform inverse estimate for a positive edge transfer, after finite-to-edge convergence has been proved, would verify (22) on its corresponding \(m=O(\sqrt K)\) range.

## An unconditional square-root range

For completeness, the criterion is already valid on a fixed nonzero square-root range:

$$
\boxed{
\|M_K(\xi)^{-1}\|_{\rm op}\leq10,
\qquad
K\geq10000,\quad |\xi|\leq\frac{\sqrt K}{16}.
}
\tag{25}
$$

Here is an explicit estimate. Continue (10) by the convergent rotated ray

$$
F_K(a)=\frac{e^{-i\pi/4}}{\sqrt K}
\int_0^\infty
e^{-\pi s^2-2\pi(a/\sqrt K)e^{-i\pi/4}s}\,ds.
\tag{26}
$$

This expression is entire in \(a\); hence (11) continues to every real \(\xi\). For \(a\geq-T\sqrt K\), differentiation and
\(\sqrt2\pi Ts\leq\pi s^2/2+\pi T^2\) give

$$
|F_K'(a)|\leq\frac{C_T}{K},
\qquad C_T=2e^{\pi T^2}.
\tag{27}
$$

For positive \(a\) the Laplace formula also gives
\(|F_K'(a)|\leq(2\pi a^2)^{-1}\).
Put \(t=|\xi|\leq T\sqrt K\). Compare the two shifted terms in (11) with \(F_K(K\pm(j-k))\), leaving their unit phases unchanged. For an integer argument \(a\geq2t\), the derivative along that shift is bounded by
\(\min\{C_T/K,2/(\pi a^2)\}\); for \(a<2t\), use \(C_T/K\). Summing these bounds over a row or column and applying the Schur test yields

$$
\begin{aligned}
\|U_K(\xi)-M_K(\xi)\|_{\rm op}
&\leq \frac1{\sqrt3}
+4C_T\frac{t^2}{K}
+2C_T\frac tK
+4t\sqrt{\frac{2C_T}{\pi K}}\\
&<\frac9{10},
\qquad T=\frac1{16},\quad K\geq10000.
\end{aligned}
\tag{28}
$$

The first term uses the same positive Cauchy Schur bound as (5), together with \(|F_K(a)|\leq(2\pi a)^{-1}\) for \(a>0\). Unitarity of \(U_K(\xi)\) proves (25). Thus (23) holds unconditionally and uniformly for all integer
\(|m|+1/2\leq\sqrt K/16\).

## Remaining signed problem

The common phase in (23) controls the continuous average inside each stable cell. It does not by itself control the integer-center factors \(E_K(m)\) or the sum over all \(m\). In particular, multiplying a uniform \(o(1)\) error by an uncontrolled signed sum is not justified. The companion [trace-norm edge limit](finite-beta-center-edge-trace-limit.md) supplies the uniform determinant profile, and [the finite integrable envelope](finite-beta-center-integrable-envelope.md) supplies domination for the remaining center cells. Together with the [positive edge transfer](finite-beta-positive-edge-transfer.md), these results close the complete bare signed asymptotic.

The operator limit above concerns the bare Gaussian–vector source. The actual affine source changes the one-body moment operators under its joint auxiliary-field expectation. No bound uniform over that expectation, and no full-source phase transfer, is claimed here.
