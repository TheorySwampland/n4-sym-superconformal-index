# Periodic source in the matched Gram energy

This note proves a complementary large-rank pressure estimate for a positive Gaussian Gram ensemble. A triangular reference measure cancels the first-order deformation energy, while the positive Fourier density of the interaction controls periodic sources. The result holds for every source amplitude in the stated norm.

The limit is taken at fixed positive deformation. This note does not prove a uniform finite-rank insertion estimate, permit a rank-dependent deformation to be substituted into that limit, or resolve the affine source in the physical modular integrand. The finite-contour periodic insertion theorem is in [gram-source.md](gram-source.md). The obstruction to treating the undeformed affine source as periodic is in [cardy-torus.md, equations (52)–(58)](cardy-torus.md).

## Matched model

Fix constants \(0<c_-<1<c_+\) and \(K<\infty\). Let
\[
0<a\le a_0,\qquad c_-\le c\le c_+,
\qquad |c-1|\le Ka,
\qquad \alpha=a-ic,\qquad g=2ac.
\tag{1}
\]
The constant \(a_0>0\) is fixed and sufficiently small. All constants below may depend on \(c_-,c_+,K,a_0\), but not on \(a,c\), the source, or its amplitude. The relation \(g=2ac\) is an exact hypothesis; it is what cancels the order-\(a\) term in the source-free pressure.

For a probability measure \(\mu\) on \(\mathbb R\), use
\[
\widehat\mu(k)=\int e^{iky}\,d\mu(y),\qquad
M_2(\mu)=\int y^2\,d\mu(y),
\]
\[
L_{a,c}(d)=\log|2\sinh(\pi(a-ic)d)|,
\qquad
\mathcal E_{a,c}(\mu)
=\iint L_{a,c}(x-y)\,d\mu(x)d\mu(y)
-\pi gM_2(\mu).
\tag{2}
\]
The variational domain consists of probability measures with finite second moment; an infinite negative logarithmic energy is assigned the value \(-\infty\). For a complex source sequence \(s=(s_m)_{m\ge1}\), set
\[
S(s)=\sum_{m\ge1}|s_m|,\qquad
W(s)=\sum_{m\ge1}m|s_m|<\infty,
\qquad Q(s)=\sum_{m\ge1}m|s_m|^2,
\tag{3}
\]
\[
V_s(y)=2\operatorname{Re}\sum_{m\ge1}s_m e^{2\pi imy},
\qquad
F_{a,c}(s)=\sup_\mu\left[
\mathcal E_{a,c}(\mu)+\int V_s\,d\mu\right],
\qquad P_{a,c}=F_{a,c}(0).
\tag{4}
\]
The series for \(V_s\) and its first derivative converge uniformly. In particular, \(|V_s|\le2S(s)\).

**Theorem.** Under (1)–(4),
\[
\boxed{
F_{a,c}(s)-P_{a,c}
\le C W(s)^2+CaW(s).
}
\tag{5}
\]
This is an upper bound for arbitrary source amplitude. In particular, \(W(s)\le Ba\) gives an upper bound \(C_Ba^2\). An alternative sufficient norm is
\[
W(s)^2\le\zeta(2)\sum_{m\ge1}m^4|s_m|^2.
\tag{6}
\]
If the source frequencies in (4) are \(2\pi cm\) instead of \(2\pi m\), the same theorem holds for \(c\in[c_-,c_+]\) without the condition \(|c-1|\le Ka\).

## Source-free pressure

Define
\[
\mathcal G_N(g,\alpha)
=\frac1{N!}\int_{\mathbb R^N}
e^{-\pi Ng\sum_i y_i^2}
\prod_{i<j}|2\sinh(\pi\alpha(y_i-y_j))|^2\,d^Ny.
\tag{7}
\]
The Gaussian Gram determinant evaluated in [cardy-torus.md, equations (26)–(27)](cardy-torus.md) gives
\[
\begin{aligned}
\log\mathcal G_N(g,\alpha)
={}&-\frac N2\log(Ng)
+\frac{\pi a^2}{3g}(N^2-1)\\
&+\sum_{j=1}^{N-1}(N-j)
\log\left(1-e^{-2\pi(a^2+c^2)j/(Ng)}\right).
\end{aligned}
\tag{8}
\]
At fixed \(a,c>0\), the normalized sum is an improper Riemann integral. Expanding its logarithm and integrating gives
\[
\begin{aligned}
P_{a,c}
={}&\frac{\pi a^2}{3g}
-\frac{\pi g}{12(a^2+c^2)}\\
&+\frac{g^2}{4\pi^2(a^2+c^2)^2}
\left[\zeta(3)-\operatorname{Li}_3
\left(e^{-2\pi(a^2+c^2)/g}\right)\right].
\end{aligned}
\tag{9}
\]
The variational identification of this limit with (4) is justified below. Substituting \(g=2ac\) simplifies (9) to
\[
\boxed{
P_{a,c}
=\frac{\pi a^3}{6c(a^2+c^2)}
+\frac{a^2c^2}{\pi^2(a^2+c^2)^2}
\left[\zeta(3)-\operatorname{Li}_3
\left(e^{-\pi(a^2+c^2)/(ac)}\right)\right].
}
\tag{10}
\]
Thus \(0\le P_{a,c}\le Ca^2\), uniformly in the matched model.

## Triangular reference

Take
\[
d\mu_0(y)=c(1-c|y|)_+\,dy,
\qquad
\varepsilon=\frac ac,\qquad A=\varepsilon-i,
\qquad q=e^{-2\pi\varepsilon}.
\tag{11}
\]
Its Fourier transform is
\[
\widehat\mu_0(k)
=\left(\frac{\sin(k/(2c))}{k/(2c)}\right)^2.
\tag{12}
\]
Consequently, both \(\widehat\mu_0\) and its derivative vanish at every \(2\pi cm\), \(m\ne0\).

After setting \(z=cy\), the density becomes \(T(z)=(1-|z|)_+\). Its autocorrelation is even and equals
\[
B(d)=\int T(z)T(z-d)\,dz
=\begin{cases}
\dfrac23-d^2+\dfrac{d^3}{2},&0\le d\le1,\\[2mm]
\dfrac{(2-d)^3}{6},&1\le d\le2,\\
0,&d\ge2.
\end{cases}
\tag{13}
\]
The elementary moments are
\[
\int z^2T(z)\,dz=\frac16,
\qquad 2\int_0^2dB(d)\,dd=\frac7{15}.
\tag{14}
\]
For \(d>0\),
\[
\log|2\sinh(\pi A d)|
=\pi\varepsilon d
-\operatorname{Re}\sum_{n\ge1}\frac{e^{-2\pi nAd}}n.
\tag{15}
\]
The linear term in (15) and the Gaussian potential contribute
\(7\pi\varepsilon/15-\pi\varepsilon/3=2\pi\varepsilon/15\). Hence the trial energy has the one-dimensional representation
\[
E_0:=\mathcal E_{a,c}(\mu_0)
=\frac{2\pi\varepsilon}{15}
-2\operatorname{Re}\sum_{n\ge1}\frac1n
\int_0^2B(d)e^{-2\pi nAd}\,dd.
\tag{16}
\]
For fixed \(\varepsilon>0\), termwise integration is justified by
\(\sum_n n^{-1}\int_0^2 B(d)e^{-2\pi n\varepsilon d}\,dd<\infty\).
Direct integration of (13) gives
\[
\int_0^2B(d)e^{-sd}\,dd
=\frac{2}{3s}-\frac2{s^3}
+\frac{3-4e^{-s}+e^{-2s}}{s^4}.
\tag{17}
\]
Using \(e^{-2\pi nA}=q^n\) in (16) therefore yields the exact expression
\[
\begin{aligned}
E_0={}&\frac{2\pi\varepsilon}{15}
-\operatorname{Re}\frac{2\zeta(2)}{3\pi A}
+\operatorname{Re}\frac{\zeta(4)}{2\pi^3A^3}\\
&-\operatorname{Re}
\frac{3\zeta(5)-4\operatorname{Li}_5(q)
+\operatorname{Li}_5(q^2)}{8\pi^4A^4}.
\end{aligned}
\tag{18}
\]
This formula extends twice continuously to \(\varepsilon=0\): after two derivatives, every polylogarithm has order at least three and is bounded by its zeta value. At that endpoint,
\[
E_0(0)=0,
\qquad
E_0'(0)
=\frac{2\pi}{15}
-\frac{2\zeta(2)}{3\pi}
-\frac{2\zeta(4)}{\pi^3}=0.
\tag{19}
\]
Taylor's formula proves
\[
|E_0|\le C\varepsilon^2\le Ca^2,
\qquad 0\le P_{a,c}-E_0\le Ca^2.
\tag{20}
\]

## Conditional negative energy

For a real signed measure \(\nu\) of total mass zero, define
\[
D_{a,c}(\nu)
=-\iint L_{a,c}(x-y)\,d\nu(x)d\nu(y),
\qquad
M_1(\nu)=\int|y|\,d|\nu|(y).
\tag{21}
\]
Initially take a smooth compactly supported density; the formulas extend by truncation and regularization to the finite-energy differences used below. Use the Fourier convention
\(\widehat f(k)=\int e^{iky}f(y)\,dy\), with inverse factor \(1/(2\pi)\).

The real-line version of (15) is
\[
L_{a,c}(d)=\pi a|d|
-\sum_{m\ge1}\frac{e^{-2\pi am|d|}\cos(2\pi cm d)}m.
\tag{22}
\]
For positive \(a\), the second term converges in \(L^1(\mathbb R)\). The identities
\[
\widehat{|d|}(k)=-\frac2{k^2},\qquad
\widehat{e^{-\lambda|d|}\cos(\omega d)}(k)
=\frac{\lambda}{\lambda^2+(k-\omega)^2}
+\frac{\lambda}{\lambda^2+(k+\omega)^2}
\tag{23}
\]
give, with the first identity understood distributionally on zero-mass pairings,
\[
D_{a,c}(\nu)
=\frac1{2\pi}\int_{\mathbb R}
\mathcal W_{a,c}(k)|\widehat\nu(k)|^2\,dk\ge0,
\tag{24}
\]
\[
\mathcal W_{a,c}(k)
=\frac{2\pi a}{k^2}
+2\pi a\sum_{m\ge1}
\left[
\frac1{(2\pi am)^2+(k-2\pi cm)^2}
+\frac1{(2\pi am)^2+(k+2\pi cm)^2}
\right].
\tag{25}
\]
At \(k=0\), the zero-mass condition and finite first moment imply \(|\widehat\nu(k)|\le M_1(\nu)|k|\), so the first term is integrable locally. An infinite right side is allowed for general signed measures; the source upper bound is then trivial. For probability measures with finite logarithmic self-energy and finite first moment, the correction-kernel form in (22) is finite; its positivity and Cauchy–Schwarz also give finite mutual energy. Thus differences of the finite-energy measures used below have finite (24), agreeing with (21).

There is also a useful estimate for measures of nonzero mass. Each kernel \(e^{-\lambda|d|}\cos(\omega d)\) in (22) has nonnegative Fourier transform. Its quadratic form on a probability measure is therefore nonnegative. Insert an Abel factor \(r^m\), \(0<r<1\), in the series first. As \(r\uparrow1\), finite logarithmic energy permits passage to the limit in the kernel integral, and monotone convergence applies to the nonnegative quadratic forms. This gives
\[
\iint\bigl[L_{a,c}(x-y)-\pi a|x-y|\bigr]\,d\mu(x)d\mu(y)\le0.
\tag{26}
\]
It follows that
\[
\mathcal E_{a,c}(\mu)
\le\pi a\iint|x-y|\,d\mu(x)d\mu(y)-\pi gM_2(\mu)
\le2\pi a\sqrt{M_2(\mu)}-\pi gM_2(\mu).
\tag{27}
\]
This estimate supplies the moment control needed for arbitrary source amplitude.

## Lorentzian sampling

Set \(\lambda_m=2\pi am\) and \(\omega_m=2\pi cm\), and retain the positive-frequency part of the \(m\)-th Lorentzian on its central band:
\[
D_m(\nu)
=\frac1{2\pi}\int_{|k-\omega_m|\le\lambda_m}
\frac{2\pi a\,|\widehat\nu(k)|^2}
{\lambda_m^2+(k-\omega_m)^2}\,dk.
\tag{28}
\]
All summands in (25) are nonnegative, so
\(\sum_m D_m(\nu)\le D_{a,c}(\nu)\). The bands need not be disjoint: each \(D_m\) uses its own distinct Lorentzian summand.

The measure \(a\,dt/(\lambda_m^2+t^2)\) on \([-\lambda_m,\lambda_m]\) has mass \(1/(4m)\) and first absolute moment \(a\log2\). Since
\[
|\widehat\nu(\omega_m)-\widehat\nu(\omega_m+t)|
\le M_1(\nu)|t|,
\]
weighted averaging and Cauchy–Schwarz give
\[
\boxed{
|\widehat\nu(2\pi cm)|
\le2\sqrt{mD_m(\nu)}
+4am\log2\,M_1(\nu).
}
\tag{29}
\]
Thus
\[
\begin{aligned}
2\operatorname{Re}\sum_ms_m\widehat\nu(2\pi cm)
&\le4\sqrt{Q(s)D_{a,c}(\nu)}
+8a\log2\,M_1(\nu)W(s),
\end{aligned}
\]
and completing the square proves
\[
\boxed{
2\operatorname{Re}\sum_ms_m\widehat\nu(2\pi cm)
-D_{a,c}(\nu)
\le4Q(s)+8a\log2\,M_1(\nu)W(s).
}
\tag{30}
\]
Changing the sampling frequencies from \(cm\) to \(m\) adds at most
\[
4\pi|c-1|M_1(\nu)W(s)
\tag{31}
\]
to the right side of (30). Assumption (1) absorbs this into \(CaM_1(\nu)W(s)\).

## Equilibrium and source amplitude

The confining quadratic term, bounded continuous source, and logarithmic collision singularity ensure that the suprema in (4) are attained. One can prove this directly by replacing the interaction below by a truncated kernel, using the quadratic upper bound to obtain tightness, and passing to a maximizing subsequence. Denote an unsourced maximizer by \(\mu_*\), and a sourced maximizer by \(\mu_s\).

Conditional negativity makes \(\mathcal E_{a,c}\) concave. For any finite-energy probability measure \(\mu\), its exact quadratic expansion along the segment from \(\mu_*\) to \(\mu\) and the maximality of \(\mu_*\) imply
\[
\mathcal E_{a,c}(\mu)-P_{a,c}
\le-D_{a,c}(\mu-\mu_*).
\tag{32}
\]
Applying this to \(\mu_0\), equations (20) and (27) give
\[
D_{a,c}(\mu_*-\mu_0)\le Ca^2,
\qquad M_2(\mu_*)\le C,
\qquad M_1(\mu_*-\mu_0)\le C.
\tag{33}
\]
For the second statement, use \(P_{a,c}\ge0\), \(g=2ac\), and (27). Equation (29), the vanishing samples in (12), and the frequency shift (31) now yield
\[
|\widehat\mu_*(2\pi m)|
\le Ca(\sqrt m+m),
\qquad
\left|\int V_s\,d\mu_*\right|\le CaW(s).
\tag{34}
\]

For an arbitrary source, \(|V_s|\le2S(s)\) gives
\[
F_{a,c}(s)\ge P_{a,c}-2S(s),
\qquad
\mathcal E_{a,c}(\mu_s)\ge P_{a,c}-4S(s)\ge-4S(s).
\]
Together with (27), this implies
\[
M_2(\mu_s)\le C\left(1+\frac{S(s)}a\right),
\qquad
M_1(\mu_s-\mu_*)\le C\left(1+\sqrt{\frac{S(s)}a}\right).
\tag{35}
\]
Apply (32) to \(\mu_s\), then (30)–(31) to \(\nu=\mu_s-\mu_*\), and finally (34)–(35). This proves the more explicit intermediate bound
\[
F_{a,c}(s)-P_{a,c}
\le4Q(s)+CaW(s)+C\sqrt{aS(s)}\,W(s).
\tag{36}
\]
Since
\[
Q(s)\le W(s)^2,\qquad S(s)\le W(s),
\qquad \sqrt{aS(s)}\le\frac{a+S(s)}2,
\]
equation (36) proves (5), with no restriction on source amplitude. Inequality (6) is Cauchy–Schwarz applied to \(m|s_m|=(m^2|s_m|)/m\).

## Passage to the ensemble pressure

Normalize (7) to a probability measure \(\mathbf P_{N,a,c}\), and put
\[
p_m(y)=\sum_{j=1}^N e^{2\pi imy_j}.
\tag{37}
\]
For every fixed \(a,c\) satisfying (1), and every fixed source satisfying (3),
\[
\lim_{N\to\infty}\frac1{N^2}
\log\mathbf E_{N,a,c}
\exp\left(2N\operatorname{Re}\sum_ms_mp_m\right)
=F_{a,c}(s)-P_{a,c}.
\tag{38}
\]
Here is a direct variational justification. Let \(Z_N(s)\) denote the unnormalized integral with the source insertion, and define
\[
H_s(x,y)=L_{a,c}(x-y)
-\frac{\pi g}{2}(x^2+y^2)
+\frac{V_s(x)+V_s(y)}2.
\tag{39}
\]
The exponent in \(Z_N(s)\) is exactly
\[
\sum_{i\ne j}H_s(y_i,y_j)
+\sum_i[-\pi g y_i^2+V_s(y_i)].
\tag{40}
\]
The kernel \(H_s\) is bounded above, tends to \(-\infty\) at a collision, and satisfies a quadratic upper bound at infinity. Set \(H_s^{(M)}=\max(H_s,-M)\). This is bounded and continuous, including on the diagonal. For the empirical measure \(\mu_N\),
\[
\sum_{i\ne j}H_s(y_i,y_j)
\le N^2\iint H_s^{(M)}\,d\mu_Nd\mu_N+MN.
\]
Integrating the residual one-body factor in (40) gives
\[
\limsup_{N\to\infty}N^{-2}\log Z_N(s)
\le\sup_\mu\iint H_s^{(M)}\,d\mu d\mu.
\tag{41}
\]
The right side decreases to \(F_{a,c}(s)\) as \(M\to\infty\). To see the needed compactness, write the quadratic upper bound as \(H_s(x,y)\le C-b(x^2+y^2)\), with \(b>0\) at fixed parameters. Then \(H_s^{(M)}(x,y)\le C-\min\{b(x^2+y^2),M+C\}\), which bounds the truncated second moments of a sequence nearly attaining these suprema. This gives tightness as \(M\to\infty\), and a finite second moment for any weak limit. For every fixed truncation level, bounded continuity permits passage to that weak limit; subsequently decreasing the kernel to \(H_s\) gives the claimed upper bound by monotone convergence after subtraction of a common upper constant.

For the converse bound, take a smooth compactly supported probability density \(r\) with finite entropy. Jensen's inequality against \(r^{\otimes N}\) gives
\[
\begin{aligned}
\log Z_N(s)\ge{}&N(N-1)\iint L_{a,c}(x-y)r(x)r(y)\,dxdy\\
&-\pi gN^2\int y^2r(y)\,dy
+N^2\int V_s(y)r(y)\,dy\\
&-N\int r\log r-\log N!.
\end{aligned}
\tag{42}
\]
The last line is subleading at order \(N^2\). Truncation followed by mollification approximates any finite-energy probability measure in (4); the only local singularity for \(a>0\) is logarithmic. Taking the supremum therefore proves
\(\lim N^{-2}\log Z_N(s)=F_{a,c}(s)\). At \(s=0\), this also justifies the identification used in (9). Subtracting the source-free limit gives (38).

Combining (5) and (38) yields
\[
\boxed{
\lim_{N\to\infty}\frac1{N^2}
\log\mathbf E_{N,a,c}
\exp\left(2N\operatorname{Re}\sum_ms_mp_m\right)
\le CW(s)^2+CaW(s).
}
\tag{43}
\]
The proof supplies no error bound in (38) uniform as \(a\downarrow0\). It consequently does not establish the finite-rank moment-generating estimate needed to insert a quadratic source by a Gaussian auxiliary-field integral. It also concerns the bounded periodic observables (37), not the unbounded active-alphabet observables \(\sum_j e^{2\pi m\alpha y_j}\), whose positive quadratic exponential moments on the completed real line can diverge. The affine source and the change in the Vandermonde under its removal remain outside this theorem.
