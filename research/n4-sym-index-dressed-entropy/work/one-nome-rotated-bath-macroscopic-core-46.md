# Rotated bath estimate on a complex macroscopic disk

Date: 2026-10-25. Batch 46, baseline `91b79cd`. The complete higher-mode bath has an exponentially accurate Gaussian response on a fixed complex macroscopic auxiliary-field disk. There are explicit physical constants $\delta,c,\kappa>0$ such that

$$
\sup_{|s|\le\delta N^2}
|e^{-s}B_N(s)-B_\infty|
\le A e^{-cN}+A'e^{-\kappa N^2}.
$$

The constants below are convergent sums and products of the actual physical coefficients. No smallness of the complete bath, numerical certificate, or omitted mode is used. The argument rotates each stable bath Gaussian before applying the exact Toeplitz Fredholm identity. A Gaussian tail estimate controls the large auxiliary bath fields where a direct determinant expansion would fail.

On the physical $150$-degree Laplace ray, this estimates the actual signed integral through radius $\delta N^2$ and leaves its remaining tail explicit. It also proves a fixed zero-free probe disk at the initial first-mode coupling for both the actual function and the prescribed frozen-first finite operator. The result does not determine the outer macroscopic tail or the physical pressure. The entry was reread in full. No computation, child agent, or separate review was used.

## Full bath and physical decay

Keep probability Haar measure, the fixed physical coefficients at $\theta=1.3$, and

$$
H_N=\sum_{m\ge2}\frac{f_m}{m}|p_m|^2,\qquad
B_N(s)=\mathbb E[e^{H_N}I_0(2\sqrt s\,|p_1|)],\qquad
B_\infty=\prod_{m\ge2}(1-f_m)^{-1}\ne0.
\tag{1}
$$

Common rotation gives $B_N(N^2h^2)=\mathbb E e^{H_N+Nh(p_1+p_{-1})}$ for every complex $h$. The first double-trace coupling is denoted separately by $z$; its physical value is $z=f_1$.

Thus $Z_N(z)=\mathbb E e^{z|p_1|^2+H_N}$ is the full unitary integral, and the established rank-independent Cartan factor converts $Z_N(f_1)$ to the physical index.

The certified physical bound is $\operatorname{Re}f_m<21/100$ for $m\ge2$. Put $P=|p|=e^{-13/170}$, so $|\xi|=P^{17}$ and $|q|=P^{50}$. The explicit coefficient formula gives, for example,

$$
|f_m|\le\frac{10P^m}{(1-P^2)(1-P^{100})},\qquad m\ge2.
\tag{2}
$$

Only geometric decay and the strict real-part bound are needed below.

## Stable Gaussian rotation

For every bath mode define

$$
\alpha_m=\frac{1-\overline{f_m}/2}{|1-f_m/2|},\qquad
\lambda_m^2=\alpha_m f_m,
$$
$$
c_m=\operatorname{Re}\alpha_m-(\operatorname{Re}\lambda_m)^2
=|1-f_m/2|-|f_m|/2.
\tag{3}
$$

Either square root for $\lambda_m$ gives the same estimates. The physical stability condition implies

$$
\boxed{
c_m=\frac{1-\operatorname{Re}f_m}{|1-f_m/2|+|f_m|/2}
\ge\frac{79}{100(1+|f_m|)}>0.
}
\tag{4}
$$

Also $c_m\le1$, $1-c_m=O(|f_m|)$, and

$$
d_m:=\operatorname{Re}[\alpha_m(1-f_m)]
=c_m+(\operatorname{Im}\lambda_m)^2\ge c_m.
\tag{5}
$$

Thus both the Gaussian comparison used for the original Toeplitz determinant and the Gaussian after its exact quadratic factor has been extracted are integrable. Define

$$
C_*:=\prod_{m\ge2}c_m^{-1}<\infty.
\tag{6}
$$

This rotation depends on the actual complex $f_m$. Replacing the bath by $|f_m|$ would lose (4).

For a finite bath cutoff $M$, the elementary complex Gaussian identity gives the exact representation

$$
B_N^{[M]}(N^2h^2)
=\int_{\mathbb C^{M-1}}
\prod_{m=2}^M\left[\frac{\alpha_m}{\pi}e^{-\alpha_m|w_m|^2}\,d^2w_m\right]
D_N(h,\boldsymbol w),
\tag{7}
$$

where $D_N$ is the Toeplitz determinant with symbol

$$
\Phi(z)=\exp\left[
Nh(z+z^{-1})+
\sum_{m=2}^M\frac{\lambda_m}{\sqrt m}
(w_mz^m+\overline{w_m}z^{-m})
\right].
\tag{8}
$$

Indeed, $\operatorname{Re}\alpha_m>0$ and $\lambda_m^2/\alpha_m=f_m$, so each Gaussian integral restores $e^{f_m|p_m|^2/m}$ exactly.

## Absolute comparison for the finite Gaussian integral

For a real Fourier potential $V$ with zero constant term, Schur expansion and the Cauchy identity give

$$
\int_{U(N)}e^V\,dU
=\sum_{\ell(\nu)\le N}|s_\nu(V)|^2
\le\exp\sum_{m\ge1}m|V_m|^2.
$$

Here $s_\nu(V)$ denotes the Schur specialization with power sums $mV_m$. This is an exact finite-rank upper bound, with no large-rank Toeplitz approximation.

Apply this to the real part of the exponent in (8). The first Fourier coefficient is $N\operatorname{Re}h$, and the higher coefficient is $(\operatorname{Re}\lambda_m)w_m/\sqrt m$. Consequently

$$
\boxed{
|D_N(h,\boldsymbol w)|
\le\exp\left[N^2(\operatorname{Re}h)^2+
\sum_{m=2}^M(\operatorname{Re}\lambda_m)^2|w_m|^2\right].
}
\tag{9}
$$

Introduce the positive product Gaussian probability measure

$$
dQ_M=\prod_{m=2}^M\frac{c_m}{\pi}e^{-c_m|w_m|^2}\,d^2w_m
$$

and the exact complex weight

$$
W_M=\prod_{m=2}^M\frac{\alpha_m}{c_m}
\exp[-(\alpha_m-c_m)|w_m|^2].
$$

The two bounds needed later are then

$$
\boxed{
|W_MD_N(h,\boldsymbol w)e^{-N^2h^2}|
\le C_*e^{N^2(\operatorname{Im}h)^2},
}
$$
$$
\boxed{
\left|W_Me^{\sum_{m=2}^M\lambda_m^2|w_m|^2}\right|
\le C_*.
}
\tag{10}
$$

The first follows from (3) and (9); the second follows from (5). Moreover the exact Gaussian integral of the second expression without modulus is

$$
\mathbb E_{Q_M}\left[W_Me^{\sum_{m=2}^M\lambda_m^2|w_m|^2}\right]
=\prod_{m=2}^M(1-f_m)^{-1}=:B_\infty^{[M]}.
\tag{11}
$$

Thus the actual bath normalization, including its phase, appears after the quadratic Toeplitz factor is integrated.

## Analytic norm of the bath field

Fix an annulus radius

$$
1<R<P^{-1/2}.
$$

Define the positive constants

$$
a_m(R)=(R^m+R^{-m})\sqrt{\frac{|f_m|}{m}},\qquad
S:=\sum_{m\ge2}\frac{a_m(R)}{\sqrt{c_m}}<\infty,
$$
$$
C_R=\frac{R^{-2}}{(1-R^{-2})^2}.
\tag{12}
$$

Convergence follows from (2), (4), and $R\sqrt P<1$. The physical bath is nontrivial, so $S>0$. At finite cutoff put $A_M(\boldsymbol w)=\sum_{m=2}^Ma_m(R)|w_m|$.

There is a simple dimension-independent Gaussian estimate:

$$
\boxed{
\mathbb E_{Q_M}e^{A_M^2/(2S^2)}\le e,
\qquad
Q_M(A_M>L)\le e\,e^{-L^2/(2S^2)},
\qquad
\mathbb E_{Q_M}e^{2A_M}\le e^{1+2S^2}.
}
\tag{13}
$$

To prove it, set $u_m=\sqrt{c_m}w_m$ and $b_m=a_m(R)/\sqrt{c_m}$, so the $u_m$ are standard complex Gaussians and $\sum b_m\le S$. Cauchy--Schwarz gives $A_M^2\le S\sum b_m|u_m|^2$. The expectation of $\exp[\sum b_m|u_m|^2/(2S)]$ is $\prod(1-b_m/(2S))^{-1}\le e$, because each ratio is at most $1/2$ and $-\log(1-v)\le2v$ there. Markov's inequality gives the tail bound. Finally $2A_M\le A_M^2/(2S^2)+2S^2$ gives the last estimate.

## Complete Fredholm remainder

For $h\in\mathbb C$, define

$$
M_R(h)=\sqrt{(\operatorname{Re}h)^2(R-R^{-1})^2+
(\operatorname{Im}h)^2(R+R^{-1})^2},
\qquad \eta_R(h)=\log R-M_R(h).
\tag{14}
$$

The first expression is the maximum of $\operatorname{Re}[h(z^{-1}-z)]$ on $|z|=R$. For $b=\Phi_-/\Phi_+$ and $c=b^{-1}$, Cauchy's inequality therefore gives

$$
|b_n|,\ |c_{-n}|
\le R^{-n}e^{NM_R(h)+A_M},\qquad n\ge1.
$$

The exact Toeplitz Fredholm identity, in the form of [Basor--Widom, equation (1)](https://arxiv.org/pdf/math/9909010), is

$$
D_N(h,\boldsymbol w)
=e^{N^2h^2+\sum_{m=2}^M\lambda_m^2|w_m|^2}
\det(I-K_N),
$$

with $K_N=U_NV_N$ and the same Hankel tails as in the [critical heat proof](one-nome-critical-heat-zero-profile-45.md). The preceding coefficient bounds yield

$$
\boxed{\|K_N\|_1\le C_R e^{-2N\eta_R(h)+2A_M}.}
\tag{15}
$$

Assume $\eta:=\eta_R(h)>0$. On the event $A_M\le N\eta/2$, the trace norm is at most $C_R$. The determinant inequality $|\det(I-K)-1|\le\|K\|_1e^{1+\|K\|_1}$, equations (10), and (13) give the integrated error on this event at most

$$
A_R e^{-2N\eta},\qquad
A_R:=C_*C_R\exp(2+C_R+2S^2).
$$

On its complement, use the two exact comparisons (10), rather than expanding the determinant. Equation (13) bounds the error there by

$$
eC_*\left(1+e^{N^2(\operatorname{Im}h)^2}\right)
e^{-N^2\eta^2/(8S^2)}.
$$

All constants are independent of $M$. At each fixed $N$, the original unitary integrals $B_N^{[M]}$ converge locally uniformly to $B_N$, since $|p_m|\le N$ and $\sum|f_m|/m<\infty$; the finite products in (11) converge to $B_\infty$. Passing $M\to\infty$ in the uniform estimate proves

$$
\boxed{
\begin{aligned}
|e^{-N^2h^2}B_N(N^2h^2)-B_\infty|
\le{}&A_R e^{-2N\eta_R(h)}\\
&+eC_*\left(1+e^{N^2(\operatorname{Im}h)^2}\right)
e^{-N^2\eta_R(h)^2/(8S^2)}.
\end{aligned}
}
\tag{16}
$$

No infinite-dimensional complex Gaussian measure is needed for this passage. Every bath mode has been retained after the finite-cutoff estimate is established.

In particular, define

$$
\beta_R(h)=\frac{\eta_R(h)^2}{8S^2}-(\operatorname{Im}h)^2.
$$

The domain $\eta_R(h)>0$, $\beta_R(h)>0$ is a fixed open complex neighborhood of every real $h$ satisfying $|h|<\log R/(R-R^{-1})$. On its compact subsets, (16) gives an exponentially accurate macroscopic complex-source estimate and hence a zero gap for all sufficiently large ranks. This domain does not shrink with rank.

## An explicit physical disk

Choose, for definiteness,

$$
R=P^{-1/4}=e^{13/680},\qquad
r_0=\min\left\{\frac{\log R}{2(R+R^{-1})},\frac{\log R}{8S}\right\},
\qquad
\delta=r_0^2>0,
$$
$$
\kappa=\frac{(\log R)^2}{64S^2}>0,\qquad
\varepsilon_N=A_RR^{-N}+2eC_*e^{-\kappa N^2}.
\tag{17}
$$

For $|h|\le r_0$, one has $\eta_R(h)\ge(\log R)/2$ and $\beta_R(h)\ge\kappa$. Equation (16) therefore gives the uniform disk estimate

$$
\boxed{
\sup_{|s|\le\delta N^2}|e^{-s}B_N(s)-B_\infty|
\le\varepsilon_N.
}
\tag{18}
$$

Every constant in (17) is specified by the actual physical source and convergent sums or products. The proof gives no claim that $\delta$ is numerically large. In particular,

$$
\boxed{|B_N(s)|\ge\tfrac12|B_\infty|e^{\operatorname{Re}s}
\quad(|s|\le\delta N^2)}
\tag{19}
$$

for every rank with $\varepsilon_N\le|B_\infty|/2$. This controls a fixed disk in the macroscopic variable $s/N^2$, including all its complex directions.

The same disk is zero-free for the initial frozen-first finite operator. Indeed, $G_N(0,x)=B_N(N^2x)$, while the [finite-operator approximation](frozen-first-mode-finite-operator-44.md) has error at most $41e^{64+67N-7N^2/5}$ for $|x|\le1$. Here $\delta<1$ follows directly from (17). Since $C(p_*)B_\infty=1-f_1$, the approximation error is eventually smaller than one quarter of $|1-f_1|e^{-\delta N^2}$. Consequently

$$
\boxed{
|\mathcal Y_N(0,x)|\ge\tfrac14|1-f_1|e^{N^2\operatorname{Re}x}
\quad(|x|\le\delta)
}
\tag{20}
$$

for all sufficiently large ranks. This is a proved fixed probe gap at the actual stable anchor, not a proposed zero test.

## Actual physical tail through a macroscopic radius

Set $z=f_1$, $\phi=5\pi/6$, and

$$
\alpha_\phi=\operatorname{Re}[e^{i\phi}(z^{-1}-1)]>0.
$$

The exact finite-rank physical cycle is

$$
Z_N(z)=\frac{e^{i\phi}}z\int_0^\infty
e^{-e^{i\phi}t/z}B_N(e^{i\phi}t)\,dt.
$$

Keep its actual signed tail

$$
\mathcal T_N(L)=\frac{e^{i\phi}}z\int_L^\infty
e^{-e^{i\phi}t/z}B_N(e^{i\phi}t)\,dt.
\tag{21}
$$

At finite rank this converges absolutely by the established sublinear-in-$|s|$ growth of $B_N$. On $0\le t\le\delta N^2$, equation (18) controls the signed difference from $B_\infty e^{e^{i\phi}t}$. Direct integration yields

$$
\boxed{
\left|Z_N(f_1)-\frac{B_\infty}{1-f_1}
-\mathcal T_N(\delta N^2)\right|
\le\frac{\varepsilon_N}{|f_1|\alpha_\phi}
+\frac{|B_\infty|}{|1-f_1|}e^{-\alpha_\phi\delta N^2}.
}
\tag{22}
$$

This moves the unresolved physical tail from a cutoff proportional to $N$ to a fixed positive multiple of $N^2$, with an exponential error. There is also a direct estimate of the intervening signed tail. For every $0\le L\le\delta N^2$,

$$
\boxed{
\begin{aligned}
\mathcal T_N(L)-\mathcal T_N(\delta N^2)
={}&\frac{B_\infty}{1-f_1}
\left[e^{-e^{i\phi}(f_1^{-1}-1)L}
-e^{-e^{i\phi}(f_1^{-1}-1)\delta N^2}\right]
+\mathcal E_N(L),\\
|\mathcal E_N(L)|\le{}&
\frac{\varepsilon_N}{|f_1|\alpha_\phi}e^{-\alpha_\phi L}.
\end{aligned}
}
\tag{23}
$$

In particular, the actual part of the former tail between a cutoff $L=cN$, $c>0$, and $\delta N^2$ is exponentially small. The bath phases are retained throughout this estimate.

## Positive core and its closing arc

The positive auxiliary-axis core can be large at the physical coupling. Its closing arc must remain part of the contour deformation. For $L\le\delta N^2$, the complete integrand $e^{-s/f_1}B_N(s)/f_1$ is entire. Hence

$$
\boxed{
\frac1{f_1}\int_0^L e^{-s/f_1}B_N(s)\,ds
+\frac1{f_1}\int_{Le^{i[0,\phi]}}e^{-s/f_1}B_N(s)\,ds
=\frac1{f_1}\int_0^{Le^{i\phi}}e^{-s/f_1}B_N(s)\,ds.
}
\tag{24}
$$

The arc has its increasing-angle orientation. Equation (18) estimates the right side by a decaying Gaussian core. It does not discard the arc or bound the positive core in isolation. In the leading Gaussian expression, the exponentially large endpoint of the positive segment cancels the corresponding endpoint of the arc exactly. The equality (24) preserves that cancellation for the complete bath before any error estimate is applied.

## Remaining macroscopic estimate

The result supplies an actual fixed complex-source region, a fixed initial probe gap for the specified finite family, and a signed estimate of the physical auxiliary tail through radius $\delta N^2$. The outer tail in (21) is still present in (22). In particular, no estimate of the region beyond the positive auxiliary critical edge $s=N^2/4$ is asserted, and no positive or vanishing physical pressure follows.

The earlier critical-source zero theorem still shows that heat evolution toward the real first coupling $g=1$ destroys a fixed probe gap. The new initial disk is compatible with that theorem: it controls $G_N(0,x)$, while the physical coupling remains $g=f_1$. Controlling the remaining macroscopic part of its actual signed cycle is the next unresolved step.
