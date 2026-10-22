# Uniform center-cell phase and signed integral

Date: 2026-10-22. This note proves a polynomial signed lower bound for a complete FI cell of the center-retaining bare Gaussian–vector backbone. It strengthens the zero-FI inverse estimate from [the Fresnel endpoint construction](finite-beta-full-strip-fresnel-endpoint.md) to the whole cell \([-\tfrac12,\tfrac12]\), uses the exact endpoint flow to control its phase, and bounds the normalized zero-FI determinant by a trace estimate. It also controls selected chirp columns of the full inverse correction needed for an integer change of window. It does not yet combine the other FI cells into a lower bound for the full center integral. These new deductions await independent review.

## Definition

Let

$$
\begin{aligned}
M_K(\xi)_{jk}
&=\int_{-1}^1 e^{i\pi Ku^2+2\pi i(j-k+\xi)u}\,du,\\
U_K(\xi)_{jk}
&=\frac{e^{i\pi/4}}{\sqrt K}
e^{-\pi i(j-k+\xi)^2/K},\\
E_K(\xi)&=e^{i\pi\xi^2}\det M_K(\xi),
\qquad 0\le j,k<K.
\end{aligned}
\tag{1}
$$

For real \(\xi\), \(U_K(\xi)\) is unitary. The full bare strip functional is

$$
\mathcal Z_K[1]=e^{-i\pi/4}\int_{\mathbb R}E_K(\xi)\,d\xi.
\tag{2}
$$

Its distant tails were controlled separately in [the center tail construction](finite-beta-center-tail-sector.md). No tail estimate is used as a substitute for the cell phase argument below.

## Fresnel parameter derivative

For \(a>0\), put

$$
F_K(a)=\int_0^\infty e^{-2\pi ay-i\pi Ky^2}\,dy.
\tag{3}
$$

Absolute integration and one integration by parts give

$$
|F_K(a)|\le\frac1{2\pi a},
\qquad
K F_K'(a)=i[1-2\pi aF_K(a)].
$$

Differentiating the absolutely convergent integral also gives
\(|F_K'(a)|\le(2\pi a^2)^{-1}\). Hence

$$
\boxed{
|F_K'(a)|\le
\min\!\left\{\frac2K,\frac1{2\pi a^2}\right\}.
}
\tag{4}
$$

The first bound in (4) retains the quadratic Fresnel cancellation near the corner \(a=O(1)\). Replacing it by the second bound alone loses the uniform improvement below.

## Full-cell inverse bound

For \(n=j-k\), the exact two-tail formula is

$$
(U_K(\xi)-M_K(\xi))_{jk}
=i(-1)^K\left[
e^{2\pi i\xi}F_K(K+n+\xi)
+e^{-2\pi i\xi}F_K(K-n-\xi)
\right].
\tag{5}
$$

For \(|\xi|\le\tfrac12\), all arguments of \(F_K\) remain positive. Define, for an integer \(a\ge1\),

$$
d_K(a)=\min\!\left\{\frac2K,\frac1{2\pi(a-\tfrac12)^2}\right\}.
$$

The mean-value estimate from (4) gives

$$
|F_K(a\pm\xi)|\le\frac1{2\pi a}+|\xi|d_K(a).
$$

Therefore the matrix in (5) is entrywise dominated by

$$
B_{jk}+|\xi|\,[d_K(K+j-k)+d_K(K-j+k)],
\qquad
B_{jk}=\frac1{2\pi}
\left[\frac1{K+j-k}+\frac1{K-j+k}\right].
\tag{6}
$$

The established weighted Schur estimate is
\(\|B\|_{\rm op}\le1/\sqrt3\). Each of the two correction matrices has every row sum and column sum bounded by

$$
S_K=\sum_{a=1}^{\infty}d_K(a)
\le\frac2K+\frac2{\sqrt{\pi K}}.
\tag{7}
$$

For completeness, apply the decreasing-function sum bound to
\(f(x)=\min\{2/K,(2\pi x^2)^{-1}\}\): the sum over \(x=a-\tfrac12\) is at most \(\sup f+\int_0^\infty f(x)\,dx\), and the latter integral is \(2/\sqrt{\pi K}\). The ordinary Schur test and \(2|\xi|\le1\) now prove

$$
\boxed{
\sup_{|\xi|\le1/2}
\|M_K(\xi)-U_K(\xi)\|_{\rm op}
\le c_K:=
\frac1{\sqrt3}+\frac2{\sqrt{\pi K}}+\frac2K.
}
\tag{8}
$$

Whenever \(c_K<1\), this implies throughout the complete cell

$$
\boxed{
\|M_K(\xi)^{-1}\|_{\rm op}\le\frac1{1-c_K},
\qquad
|\det M_K(\xi)|\ge(1-c_K)^K.
}
\tag{9}
$$

Unlike the earlier estimate proportional to \((1-|\xi|)^{-1}\), the new bound tends to \(1/\sqrt3\) uniformly up to both half-integer endpoints.

## Signed integral over the complete cell

The exact rank-one endpoint flow gives, wherever \(M_K(\xi)\) is invertible,

$$
\frac{E_K'(\xi)}{E_K(\xi)}
=\frac{2i(-1)^K}{K}\sin(2\pi\xi)\,
\mathbf1^T M_K(\xi)^{-1}\mathbf1.
\tag{10}
$$

Since \(\|\mathbf1\|_2^2=K\), (9) yields

$$
\left|\frac{E_K'(\xi)}{E_K(\xi)}\right|
\le\frac{2|\sin(2\pi\xi)|}{1-c_K}.
\tag{11}
$$

Choose the continuous logarithm of \(E_K(\xi)/E_K(0)\) equal to zero at \(\xi=0\). Integrating (11) from zero to any \(|\xi|\le\tfrac12\) gives

$$
\boxed{
\left|\log\frac{E_K(\xi)}{E_K(0)}\right|
\le\frac{1-\cos(2\pi\xi)}{\pi(1-c_K)}
\le\vartheta_K:=\frac2{\pi(1-c_K)}.
}
\tag{12}
$$

In particular, its continuously chosen phase has absolute value at most \(\vartheta_K\). If \(\vartheta_K<\pi/2\), the whole cell lies in a strict common half-plane after rotation by the phase of \(E_K(0)\). Thus

$$
\boxed{
\begin{aligned}
\operatorname{Re}\!\left[
\frac{\overline{E_K(0)}}{|E_K(0)|}
\int_{-1/2}^{1/2}E_K(\xi)\,d\xi
\right]
&\ge \cos(\vartheta_K)(1-c_K)^K,\\
\left|\int_{-1/2}^{1/2}E_K(\xi)\,d\xi\right|
&\ge \cos(\vartheta_K)(1-c_K)^K.
\end{aligned}
}
\tag{13}
$$

This controls the signed integral over an interval of fixed positive length; it is not merely a pointwise nonvanishing statement.

An explicit sufficient population threshold is \(K\ge10000\). Then \(c_K<59/100\), and

$$
\frac2{\pi(1-c_K)}
<\frac{200}{41\pi}<\frac\pi2.
$$

Consequently

$$
\boxed{
\left|\int_{-1/2}^{1/2}E_K(\xi)\,d\xi\right|
\ge
\cos\!\left(\frac{200}{41\pi}\right)
\left(\frac{41}{100}\right)^K,
\qquad K\ge10000.
}
\tag{14}
$$

The upper bound \(|E_K(\xi)|\le2^K\) on the real line gives the matching zero quadratic rate:

$$
\boxed{
\lim_{K\to\infty}
\frac1{K^2}
\log\left|\int_{-1/2}^{1/2}E_K(\xi)\,d\xi\right|=0.
}
\tag{15}
$$

No conclusion about finitely many \(K<10000\) is needed for (15).

## Chirp-column localization

The same endpoint estimates also control the action of the entire error matrix on selected columns of the completed Gaussian inverse. This supplies a resolvent estimate for the integer-FI change of window.

Rotating the integration ray in (3) by \(-\pi/4\) gives the additional bound

$$
|F_K(a)|\le\frac1{2\sqrt K},\qquad a\ge0.
$$

Together with (4), an elementary integral yields, for every \(d>0\),

$$
\boxed{
\sup_{a\ge d}|F_K(a)|
+\int_d^\infty |F_K'(a)|\,da
\le\frac2{d+\sqrt K}.
}
\tag{16}
$$

For explicit constants, the first term multiplied by \(d+\sqrt K\) is at most \((1+1/\pi)/2\). The integral, bounded using the minimum in (4), multiplied by \(d+\sqrt K\) is at most \(2/\sqrt\pi\). Their sum is less than two.

We use the following elementary quadratic-sum estimate: for any real \(s\), any integer interval \(I\) of at most \(K\) consecutive indices, and either sign of the quadratic phase,

$$
\boxed{
\left|\sum_{k\in I}e^{i\pi(k-s)^2/K}\right|
\le8\sqrt K.
}
\tag{17}
$$

Here is a direct proof with deliberately loose constants. For \(K\ge4\), the phase increment divided by \(2\pi\) is \((k-s+\tfrac12)/K\). Remove indices where its distance from an integer is at most \(K^{-1/2}\). There are at most \(4\sqrt K+4\) such indices. The remainder consists of at most two intervals on which the increment is monotone and stays between \(2\pi/\sqrt K\) and \(2\pi(1-1/\sqrt K)\), after subtracting a multiple of \(2\pi\). Summation by parts with \((e^{i\Delta_k}-1)^{-1}=-\tfrac12-\tfrac i2\cot(\Delta_k/2)\) bounds each remaining interval by \(2/\sin(\pi/\sqrt K)\le\sqrt K\). Thus the total is at most \(6\sqrt K+4\le8\sqrt K\). For \(K<4\), the trivial bound suffices.

Set \(Q_K(\alpha)=U_K(\alpha)-M_K(\alpha)\). For a fixed row \(j\), formula (5) and (16) bound the endpoint value plus total variation of its entries, as \(k\) runs through \(0,\ldots,K-1\), by

$$
2w_{K,j},
\qquad
w_{K,j}=
\frac1{j+\tfrac12+\sqrt K}
+\frac1{K-j-\tfrac12+\sqrt K}.
\tag{18}
$$

Each column of \(U_K(\alpha)^{-1}\) is a quadratic chirp of modulus \(K^{-1/2}\). Applying summation by parts to that column, using (17) and (18), proves the entrywise estimate

$$
\boxed{
|(Q_K(\alpha)U_K(\alpha)^{-1})_{j\ell}|
\le16w_{K,j},
\qquad |\alpha|\le\tfrac12.
}
\tag{19}
$$

This estimate holds uniformly for every column \(\ell\). By midpoint convexity,

$$
\sum_{j=0}^{K-1}
\frac1{(\sqrt K+j+\tfrac12)^2}
\le\int_0^K\frac{dx}{(\sqrt K+x)^2}
\le K^{-1/2}.
$$

The inequality \((a+b)^2\le2a^2+2b^2\) therefore gives
\(\sum_jw_{K,j}^2\le4K^{-1/2}\). If \(\Pi\) embeds any chosen \(m\) coordinate columns into \(\mathbb C^K\), we obtain

$$
\boxed{
\|Q_K(\alpha)U_K(\alpha)^{-1}\Pi\|_{\rm HS}^2
\le \frac{1024m}{\sqrt K},
\qquad |\alpha|\le\tfrac12.
}
\tag{20}
$$

This controls the selected chirp columns themselves, rather than replacing them by unmodulated coordinate columns.

When \(c_K<1\), put \(B=Q_KU_K^{-1}\). Since
\(M_K=(I-B)U_K\), the exact identity

$$
Q_KM_K^{-1}=(I-B)^{-1}B
$$

and (20) imply

$$
\boxed{
\|Q_K(\alpha)M_K(\alpha)^{-1}\Pi\|_{\rm HS}^2
\le \frac{1024m}{(1-c_K)^2\sqrt K}.
}
\tag{21}
$$

## Change-of-window resolvent

Let

$$
A_K(\alpha)_{jk}
=\int_0^2 e^{i\pi Ku^2+2\pi i(j-k+\alpha)u}\,du,
\qquad
D_K^{\rm win}=A_K-M_K.
$$

For the inclusion \(\Pi_m\) of the first \(m\) coordinate columns, the compressed transfer matrix decomposes exactly as

$$
\begin{aligned}
\Pi_m^* A_KM_K^{-1}\Pi_m
={}&I_m+\Pi_m^*D_K^{\rm win}U_K^{-1}\Pi_m\\
&+\Pi_m^*D_K^{\rm win}U_K^{-1}Q_KM_K^{-1}\Pi_m.
\end{aligned}
\tag{22}
$$

Suppose a separate window estimate supplies

$$
\|\Pi_m^*D_K^{\rm win}\|_{\rm HS}^2
\le C_{\rm win}\frac m{\sqrt K}.
\tag{23}
$$

Then the final term of (22), including the complete inverse correction, has trace norm at most

$$
\boxed{
\left\|
\Pi_m^*D_K^{\rm win}U_K^{-1}Q_KM_K^{-1}\Pi_m
\right\|_1
\le
\frac{32\sqrt{C_{\rm win}}}{1-c_K}
\frac m{\sqrt K}.
}
\tag{24}
$$

This follows from the Hilbert–Schmidt product inequality, unitarity of \(U_K\), and (21). Equation (24) is conditional on the explicit window estimate (23); no such estimate is silently obtained from the base inverse bound. For \(m\le\varepsilon\sqrt K\), it makes the inverse correction uniformly small when \(\varepsilon\) is sufficiently small. The leading term in (22) and the relative phase of its determinant still require analysis.

## Uniform trace bound at zero FI

Let

$$
\mathsf T_K=U_K(0)^{-1}[U_K(0)-M_K(0)],
\qquad c_0=\frac1{\sqrt3}.
$$

The established zero-FI bound gives \(\|\mathsf T_K\|_{\rm op}\le c_0<1\). Entrywise domination by the matrix \(B\) in (6) also gives

$$
\boxed{
\|\mathsf T_K\|_{\rm HS}^2
\le\frac1{\pi^2}
\left[\frac1K+2\sum_{r=1}^{K-1}\frac1r\right]
\le\frac2{\pi^2}(1+\log K).
}
\tag{25}
$$

Indeed \(B_{jk}\le[\pi(K-|j-k|)]^{-1}\), and a difference \(j-k=n\) occurs \(K-|n|\) times.

To bound the trace, scaling in (3) gives
\(F_K(a)=K^{-1/2}F_1(a/\sqrt K)\). Put \(h(x)=xF_1(x)\). An integration by parts yields

$$
h'(x)=2\pi i\int_0^\infty
y^2e^{-2\pi xy-i\pi y^2}\,dy.
$$

For \(x\ge1\), this gives \(|h'(x)|\le(2\pi^2x^3)^{-1}\). For \(0<x\le1\), the bounds already proved give
\(|h'(x)|\le|F_1(x)|+x|F_1'(x)|\le\tfrac12+2x\). Thus

$$
\operatorname{Var}_{(0,\infty)}h
\le C_h:=\frac32+\frac1{4\pi^2}.
\tag{26}
$$

For \(0\le n<K\), set \(r=K-n\) and

$$
w_n=r[F_K(r)+F_K(2K-r)].
$$

Its supremum is at most \(1/\pi\). The first summand has total variation at most \(C_h\), by scaling. For the second summand,

$$
\int_0^K
\left|\frac{d}{dr}\bigl[rF_K(2K-r)\bigr]\right|\,dr
\le\int_0^K\frac{K\,dr}{\pi(2K-r)^2}
=\frac1{2\pi}.
$$

Consequently the variation of \(w_n\) is at most \(C_h+1/(2\pi)\). Directly from the Toeplitz entries,

$$
\operatorname{Tr}\mathsf T_K
=\frac{i(-1)^Ke^{-i\pi/4}}{\sqrt K}
\sum_{n=-(K-1)}^{K-1}
e^{i\pi n^2/K}
(K-|n|)[F_K(K+n)+F_K(K-n)].
\tag{27}
$$

The summand is even in \(n\). Applying (17) and summation by parts on \(0\le n<K\) gives

$$
\boxed{
|\operatorname{Tr}\mathsf T_K|
\le16\left(C_h+\frac3{2\pi}\right)+\frac1\pi
<33.
}
\tag{28}
$$

The bound is uniform in the population. It retains the quadratic Gauss cancellation in the trace instead of estimating each matrix entry absolutely.

## Polynomial determinant and cell bound

For \(0<c<1\), define

$$
\mathfrak f(c)=
\sum_{\ell=2}^\infty\frac{c^{\ell-2}}{\ell}
=\frac{-\log(1-c)-c}{c^2},
\qquad
\gamma=\frac2{\pi^2}\mathfrak f(c_0)
\simeq0.17256694.
$$

The convergent matrix logarithm and
\(|\operatorname{Tr}\mathsf T_K^\ell|
\le c_0^{\ell-2}\|\mathsf T_K\|_{\rm HS}^2\), \(\ell\ge2\), imply

$$
\left|
\log\det(I-\mathsf T_K)+\operatorname{Tr}\mathsf T_K
\right|
\le\mathfrak f(c_0)\|\mathsf T_K\|_{\rm HS}^2.
$$

Since \(|\det U_K(0)|=1\), equations (25) and (28) prove

$$
\boxed{
e^{-33-\gamma}K^{-\gamma}
\le |E_K(0)|=|\det M_K(0)|
\le e^{33+\gamma}K^\gamma.
}
\tag{29}
$$

This is an all-population polynomial bound, with deliberately conservative constants.

For \(K\ge10000\), let \(\vartheta_0=200/(41\pi)<\pi/2\). Equation (12) controls both the modulus ratio and the phase:

$$
|E_K(\xi)|\ge e^{-\vartheta_0}|E_K(0)|,
\qquad
\left|\arg\frac{E_K(\xi)}{E_K(0)}\right|\le\vartheta_0,
\qquad |\xi|\le\tfrac12.
$$

Integrating its positive projection and using (29) sharpens (14) to

$$
\boxed{
\left|\int_{-1/2}^{1/2}E_K(\xi)\,d\xi\right|
\ge
e^{-33-\gamma-\vartheta_0}
\cos(\vartheta_0)\,K^{-\gamma},
\qquad K\ge10000.
}
\tag{30}
$$

The analogous upper bound is
\(\left|\int_{-1/2}^{1/2}E_K\right|
\le e^{33+\gamma+\vartheta_0}K^\gamma\).
Thus the signed complete-cell integral has a controlled polynomial size, stronger than its zero quadratic rate.

## Remaining center sum

The full strip still contains the sum of all integer translates of this cell. The bound (13) measures phase relative to \(E_K(0)\) only inside the central cell. Applying it independently to a different completed Gaussian matrix without its changed endpoint window would be invalid.

The exact integer-FI row-window reduction under development expresses
\(E_K(m+\alpha)/E_K(\alpha)\), \(|\alpha|\le\tfrac12\), as a leading principal minor of a finite-window transfer matrix. Estimate (9) supplies a uniform base inverse for that construction. To deduce a full-center lower bound, those minors must supply coherent phase or a sufficient signed average over the relevant \(m=O(\sqrt K)\) cells, together with control of the remaining cells.

This note treats only \(\phi=1\). A full physical \(h,v\) insertion changes the moment matrix, its endpoint flow, and its bulk derivative term. The bare estimate (14) cannot be transferred through that source average without additional control.
