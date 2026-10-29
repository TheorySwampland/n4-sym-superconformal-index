# Correlated contact norm

Date: 2026-10-28. Fifteenth analytic batch, baseline `e8f2f40`. **The complete positive canonical norm has the same quadratic pressure as the Gaussian average of the largest \(N\)-singular-value product of the actual four-step Hardy operator.** The reduction removes the canonical state entropy with zero quadratic cost while retaining every source and every Hardy contact. It gives a positive maximum-volume variational problem for the exact eight-step operator \((K_Z^4)^*K_Z^4\). An exact Gaussian phase test and an all-source upper cap are also proved below. Neither the singular-volume pressure nor a positive lower rate for the full norm has been evaluated.

The unit entry and fifteenth coordination record were read in full. The [correlated-rank bridge](native-correlated-rank.md), [four-step operator](native-gauge-loop.md), and [four-wall completion](native-hardy-resolvent.md) are unchanged inputs. The Markdown style skill is applied. There is no parameter scan, state cutoff, report edit, or commit.

## Actual positive current

Retain the physical family
\[
x=ir,\qquad r=e^{-\delta},\qquad X=x^4=r^4,
\qquad u=v=it,\quad p=te^{-i\pi/4},\quad q=rp,
\qquad t\in\{1/4,2/9\},
\]
\[
h_m=1-\frac{(1-u^m)(1-v^m)}{(1-p^m)(1-q^m)},
\qquad g_m=(1-x^m)h_m,
\qquad E_N=\frac{N(N-1)}2.
\tag{1}
\]
For the original independent standard complex Gaussians, set
\[
V_Z(z)=\sum_{m\ge1}\sqrt{\frac{g_m}{m}}
\bigl(Z_mz^m+\overline Z_mz^{-m}\bigr),
\qquad K_Z=D_xT(e^{V_Z}).
\tag{2}
\]
The same square root occurs on both legs. The quantity required by the existing original one-rank inequality is
\[
\boxed{
\mathfrak T_N=(X;X)_N X^{-E_N}
\mathbb E\left\|\bigwedge\nolimits^N(K_Z^4)\right\|_1.
}
\tag{3}
\]
It is the full Gaussian average of a positive trace norm. The signed trace of the exterior power is a different quantity.

Let
\[
L_N(Z)=\left\|\bigwedge\nolimits^N(K_Z^4)\right\|_{
\mathrm{op}}
=\prod_{j=0}^{N-1}s_j(K_Z^4),
\]
\[
\boxed{
\mathfrak P_N=(X;X)_N X^{-E_N}\mathbb E L_N(Z).
}
\tag{4}
\]
Thus (4) uses the maximum \(N\)-dimensional singular volume of the same four-step operator, followed by the complete common-field average. It does not use a selected diagonal minor or a separate average of the four steps.

## Canonical state entropy has zero quadratic cost

The exact Hardy identity can be written without splitting off its determinant:
\[
K_Z^4=D_X A_Z,
\qquad
A_Z=T(e^{V_3})T(e^{V_2})T(e^{V_1})T(e^{V_0}),
\qquad V_j(z)=V_Z(x^{-j}z).
\tag{5}
\]
Define the complete positive source bound
\[
C(Z)=\sum_{m\ge1}c_m|Z_m|,
\qquad
c_m=\sqrt{\frac{|g_m|}{m}}
\sum_{j=0}^3(r^{-jm}+r^{jm}).
\tag{6}
\]
The triangular Wiener–Hopf factorization of each factor in (5) gives both \(\|A_Z\|\le e^{C(Z)}\) and \(\|A_Z^{-1}\|\le e^{C(Z)}\). Consequently
\[
e^{-C(Z)}X^j\le s_j(K_Z^4)\le e^{C(Z)}X^j
\qquad(j\ge0).
\tag{7}
\]
All four Hardy factors are present in (5). The full physical geometric envelope for \(g_m\) implies
\[
C_1=\sum_mc_m\le C_t,
\qquad C_2=\sum_mc_m^2\le C_t
\tag{8}
\]
uniformly for sufficiently small \(\delta>0\). Consequently the complete Gaussian moment obeys
\[
\boxed{
M_C(\lambda):=\mathbb E e^{\lambda C(Z)}
\le\exp\left(\sqrt\pi C_1\lambda+
\frac{C_2}{4}\lambda^2\right),\qquad\lambda\ge0.
}
\tag{9}
\]
This follows by independent radial integration; no mode is deleted.

For any nonnegative summable sequence \(s=(s_j)\), put

\[
L_N=\prod_{j=0}^{N-1}s_j
\]

after arranging it in decreasing order. For \(0<\eta<1\), every \(N\)-element product \(a_J\) is at most \(L_N\), hence
\[
e_N(s)=\sum_Ja_J
\le L_N^{1-\eta}\sum_Ja_J^\eta
=L_N^{1-\eta}e_N(s^\eta).
\tag{10}
\]
Use (7) in the second factor. With
\[
p_N(Z)=(X;X)_N X^{-E_N}L_N(Z),
\]
one obtains the pointwise, all-state estimate
\[
\begin{split}
(X;X)_N X^{-E_N}
\left\|\bigwedge\nolimits^N(K_Z^4)\right\|_1
&\le
\frac{(X;X)_N^\eta}{(X^\eta;X^\eta)_N}
e^{\eta N C(Z)}p_N(Z)^{1-\eta}.
\end{split}
\tag{11}
\]
Gaussian Hölder now gives the complete finite-rank comparison
\[
\boxed{
\mathfrak P_N\le\mathfrak T_N
\le
\frac{(X;X)_N^\eta}{(X^\eta;X^\eta)_N}
M_C(N)^\eta\,\mathfrak P_N^{1-\eta}.
}
\tag{12}
\]
The first inequality is the operator-norm/trace-norm inequality. The second is performed after all canonical products have been retained and before any field limit.

Take the prescribed slow radius and an auxiliary exponent
\[
\delta_N=\frac1{\log(N+e)},\qquad
\eta_N=\sqrt{\delta_N}.
\tag{13}
\]
Equations (9), (12), and
\[
-\log(e^{-a};e^{-a})_\infty\le\frac{\pi^2}{6a}
\]
give
\[
\log\frac{(X;X)_N^{\eta_N}}
{(X^{\eta_N};X^{\eta_N})_N}
+\eta_N\log M_C(N)
\le
\frac{\pi^2}{24\eta_N\delta_N}
+O_t(\eta_NN^2+\eta_NN)=o(N^2).
\tag{14}
\]
In particular,
\[
\boxed{
\frac{\log(1+\mathfrak T_N)-
\log(1+\mathfrak P_N)}{N^2}\longrightarrow0.
}
\tag{15}
\]
Both lower and upper added-one quadratic pressures therefore agree. The conclusion is through all integer ranks and includes the complete Gaussian source. Canonical state entropy is not the remaining obstruction for this positive comparison route.

The same assertion holds for the raw logarithms. Indeed, the lower half of (7) and Jensen give
\[
\mathfrak P_N\ge (X;X)_N\mathbb E e^{-NC(Z)}
\ge\exp\left[-\frac{\pi^2}{24\delta}-N\mathbb E C(Z)\right].
\tag{15a}
\]
This has logarithm \(o(N^2)\) on (13). Inserting it back into (12) yields \(\log\mathfrak T_N-\log\mathfrak P_N=o(N^2)\), and both raw lower quadratic pressures are nonnegative.

## Exact positive volume variational problem

Set
\[
H_Z=(K_Z^4)^*K_Z^4
=\bigl(T(e^{\overline V_Z})D_{\overline x}\bigr)^4
\bigl(D_xT(e^{V_Z})\bigr)^4.
\tag{16}
\]
This is the positive eight-step Hardy operator. If \(F:\mathbb C^N\to H^2\) is an isometry, the min-max principle gives
\[
\boxed{
L_N(Z)=\sup_{F^*F=I_N}
\det(F^*H_ZF)^{1/2}.
}
\tag{17}
\]
Together, (4), (15), and (17) are a positive variational interface for the actual full norm. The maximizing subspace is allowed to depend on the whole field. Replacing it by a predetermined scalar or contact packet would only give a trial lower bound, which would still need to be integrated over the original Gaussian measure.

For completeness, the Gaussian entropy formula is exact here. Let \(\mathcal Q\) run over probability measures absolutely continuous with respect to the original product Gaussian \(\gamma\), and let \(D(\mathcal Q\Vert\gamma)\) denote relative entropy. Then
\[
\boxed{
\begin{split}
\log\mathfrak P_N
={}&\log(X;X)_N-E_N\log X\\
&+\sup_{\mathcal Q}
\left\{
\mathbb E_{\mathcal Q}
\sup_{F^*F=I_N}\frac12\log\det(F^*H_ZF)
-D(\mathcal Q\Vert\gamma)
\right\}.
\end{split}
}
\tag{18}
\]
One may first use bounded truncations of the logarithm and then pass to the limit; the two sides of (7) and (9) provide the required integrability.

For a Cameron–Martin shift \(Z\mapsto Z+Nz\), with \(z\in\ell^2\), the entropy cost is exactly
\[
D(\gamma_{Nz}\Vert\gamma)=N^2\sum_m|z_m|^2.
\tag{19}
\]
Thus a rigorous singular-volume lower under such a shifted *full* Gaussian law would give a rigorous lower rate for (3), with the displayed quadratic cost. A deterministic conditional field calculation alone does not perform this step.

## Full-source Gaussian upper cap

There is an improved upper cap for the positive norm itself. Choose the square-root branches so that
\[
a_m=\operatorname{Re}\sqrt{g_m/m}\ge0,
\qquad
Y_Z(\theta)=\operatorname{Re}V_Z(e^{i\theta})
=2\sum_{m\ge1}a_m\operatorname{Re}(Z_me^{im\theta}).
\tag{20}
\]
This is a real centered Gaussian process with constant variance
\[
\boxed{
\sigma_t^2(r)=\operatorname{Var}Y_Z(\theta)
=\sum_{m\ge1}\frac{|g_m|+\operatorname{Re}g_m}{m}.
}
\tag{21}
\]
The quantity is independent of the square-root signs. The same-field Schatten inequality, applied to \(\bigwedge^N K_Z\), gives
\[
\begin{split}
\left\|\bigwedge\nolimits^N(K_Z^4)\right\|_1
&\le\left\|\bigwedge\nolimits^N K_Z\right\|_4^4\\
&\le e^{4N\sup_\theta Y_Z(\theta)}
\frac{X^{E_N}}{(X;X)_N}.
\end{split}
\tag{22}
\]
Hence
\[
\mathfrak T_N\le
\mathbb E e^{4N\sup_\theta Y_Z(\theta)}.
\tag{23}
\]

An elementary grid argument suffices to complete every mode in this expectation. Let
\[
D(Z)=2\sum_{m\ge1}ma_m|Z_m|,
\qquad D_1=\sum_m2ma_m,
\qquad D_2=\sum_m(2ma_m)^2.
\]
The full source envelope makes \(D_1,D_2\) uniformly finite. On a grid of \(M\) equally spaced angles,
\[
\sup_\theta Y_Z(\theta)
\le\max_{0\le j<M}Y_Z(2\pi j/M)+\frac\pi M D(Z).
\]
For \(\epsilon>0\), Gaussian evaluation of each grid value and Hölder with exponents \(1+\epsilon\) and \((1+\epsilon)/\epsilon\) yield
\[
\boxed{
\begin{split}
\log\mathbb E e^{\lambda\sup Y}
\le{}&\log M+
\frac{1+\epsilon}{2}\lambda^2\sigma_t^2(r)
+\frac{\pi^{3/2}D_1\lambda}{M}\\
&+\frac{D_2(1+\epsilon)\pi^2\lambda^2}
{4\epsilon M^2}.
\end{split}
}
\tag{24}
\]
With \(\lambda=4N\), \(M=\lceil N^2\rceil\), and \(\epsilon=N^{-1}\),
\[
\boxed{
\log\mathfrak T_N
\le8\sigma_t^2(r_N)N^2+O_t(N+\log N),
\qquad
\limsup_N\frac{\log(1+\mathfrak T_N)}{N^2}
\le8\sigma_t^2(1).
}
\tag{25}
\]
This is a cap on the required positive correlated norm, not on its signed canonical trace. It retains the exact real part of the physical square root and every Gaussian mode. It is positive and does not establish the desired zero rate.

## Exact Gaussian phase test

The norm also admits a useful exact family of lower tests. Let \(a_m\) be complex numbers with \(\operatorname{Re}a_m\ge1\), equal to \(1\) outside a finite set. Put
\[
w_a(Z)=\exp\left[-\sum_m(a_m-1)|Z_m|^2\right],
\qquad |w_a(Z)|\le1,
\]
\[
g_m^{(a)}=\frac{g_m}{a_m},
\qquad c(a)=\prod_m a_m^{-1}.
\tag{26}
\]
Let \(K_Z^{(a)}\) be (2) with these modified activities and the same scalar \(x\). The following is an operator identity after the canonical coefficient has been fixed:
\[
\boxed{
\mathbb E\left[w_a(Z)\bigwedge\nolimits^N(K_Z^4)\right]
=c(a)\,
\mathbb E\bigwedge\nolimits^N\bigl((K_Z^{(a)})^4\bigr).
}
\tag{27}
\]
For one mode, expand the analytic operator in \(Z,\overline Z\) and use
\[
\frac1\pi\int_{\mathbb C}e^{-a|Z|^2}
Z^p\overline Z^{\,q}\,d^2Z
=\mathbf1_{p=q}\,p!\,a^{-p-1}.
\tag{28}
\]
The canonical bound, which is exponential in \(|Z|\), justifies this operation at fixed \(N,r\). Apply it to the finite modified head and then retain the full original tail. Equivalently one may first take finite Hardy sections; the trace-norm bounds above justify their limit. No grand-rank Gaussian average is used.

By norm duality,
\[
\boxed{
\mathfrak T_N\ge
|c(a)|(X;X)_N X^{-E_N}
\left\|\mathbb E\bigwedge\nolimits^N
\bigl((K_Z^{(a)})^4\bigr)\right\|_1
\ge |c(a)|\left|\mathfrak A_N^{(4)}(g^{(a)})\right|.
}
\tag{29}
\]
Here the last quantity is the complete signed four-gauge integral with the modified activities. Every contact and every canonical state remains in that integral.

For the first physical mode, take
\[
a_1=1+i\frac{\operatorname{Im}g_1}{\operatorname{Re}g_1}.
\]
Then \(|w_{a_1}|=1\) and
\[
g_1^{(a)}=\operatorname{Re}g_1>1.
\tag{30}
\]
A finite higher head can simultaneously be made arbitrarily small by taking large \(\operatorname{Re}a_m\), while the entire unmodified tail is bounded by the physical geometric envelope. The product \(c(a)\) is nonzero and has no quadratic rank cost for any fixed head. One may also take a rank-dependent logarithmic head and polynomially large precisions, provided the resulting \(\log|c(a)|^{-1}=O((\log N)^2)\) is kept explicitly. Such a test is a legitimate lower bound for the original full norm. It does not identify the modified signed current with the original signed index.

## Common-arc diagnostic and remaining cancellation

There is an exact phase simplification in the limiting root model. It explains why a positive norm barrier is plausible, but it does not by itself prove one.

At \(x=i\), suppose every eigenangle of all four colors lies in one interval of width less than \(\pi/2\). For a neighboring difference \(\Delta\) in this interval,
\[
1-ie^{i\Delta}
=2\sin\left(\frac\pi4+\frac\Delta2\right)
e^{i(\Delta/2-\pi/4)}.
\tag{31}
\]
The sine is positive. Around the four-color cycle, the sum of all pair differences is zero. Therefore the full scalar Cauchy product has the constant phase
\[
\boxed{
\prod_{a=0}^3\prod_{i,j=1}^N
\left(1-i e^{i(\theta_{a,i}-\theta_{a+1,j})}\right)^{-1}
=(-1)^{N^2}\,\{
\text{positive real function}\}.
}
\tag{32}
\]
With a real positive first activity \(b>1\) and no higher activity, the restricted common-arc integral consequently has a positive real amplitude after this global phase is removed.

For an explicit rate, restrict every angle to \([-\alpha,\alpha]\), where \(\alpha=\pi/6\). Then
\[
\left|\sum_aP_{a,1}\right|\ge4N\cos\alpha,
\qquad
\left|1-i e^{i\Delta}\right|\le2.
\]
The Haar mass of this arc has the elementary lower bound
\[
\liminf_{N\to\infty}\frac1{N^2}
\log\Pr\{\operatorname{spec}(U)\subset e^{i[-\alpha,\alpha]}\}
\ge\log\frac{\sin\alpha}{2}.
\tag{33}
\]
To verify it, use \(2\sin(|\theta-\phi|/2)\ge(\sin\alpha/\alpha)|\theta-\phi|\) and the exact Vandermonde integral on \([-\alpha,\alpha]\). The monic Legendre norms are
\[
h_j=\frac{2^{2j+1}\alpha^{2j+1}}
{(2j+1)\binom{2j}{j}^2},
\qquad
\int_{[-\alpha,\alpha]^N}\Delta(\theta)^2d\theta
=N!\prod_{j=0}^{N-1}h_j.
\]
Their logarithmic asymptotic gives (33) directly. For the four-color restricted integral \(J_N^{\mathrm{arc}}(b)\), equations (32)–(33) imply
\[
\boxed{
\liminf_N\frac1{N^2}\log|J_N^{\mathrm{arc}}(b)|
\ge12b-12\log2>0.
}
\tag{34}
\]

Equation (34) is deliberately not asserted as a lower bound for (3) or (29). The remaining parts of the signed four-gauge cycle include quarter-separated scalar pole regions. An absolute lower on one fixed-phase cell does not control their coherent sum. At strict \(x=ir_N\), (31) also acquires a small pointwise phase correction; an \(o(N^2)\) bound on that correction alone is not a noncancellation theorem for its integral. A complete contour decomposition, an outlier estimate with the correct phase, or a direct positive singular-volume trial in (17) is still needed.

The rigorous result of this record is the whole-norm equality of pressures (15), the exact eight-step variational problem (17)–(19), the completed positive upper cap (25), and the full-source lower-test identity (27)–(29). The common-arc estimate identifies a concrete prospective expanding region and its unresolved complement. No zero rate, positive full-norm lower rate, original signed pressure, or entropy conclusion is claimed.
