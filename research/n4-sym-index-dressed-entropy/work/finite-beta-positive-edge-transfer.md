# Positive edge transfer and an integrable Fredholm envelope

Date: 2026-10-22. The complete inverse correction in the critical Gaussian edge model has a positive operator interpretation. This note proves that its finite-interval Fredholm determinant \(p(T)\) is strictly positive for every finite \(T\), and that

$$
0<p(T)\le
\exp\!\left[-\frac{T^2}{2}+24T^{3/2}+13T\right].
$$

Consequently \(p\) has a finite, strictly positive integral on the positive half-line. The proof retains the base-window inverse; it does not replace the edge transfer by the undressed generalized-sine kernel.

The operator is obtained by the scaling limit of the actual finite-window matrices. The companion [trace-norm limit](finite-beta-center-edge-trace-limit.md) proves convergence of their compressed transfer matrices; the [finite integrable envelope](finite-beta-center-integrable-envelope.md) controls the whole center line. Together with the [cell-phase limit](finite-beta-center-cell-phase-limit.md), these results identify a nonzero asymptotic coefficient for the complete bare Gaussian/vector strip. This note supplies the positive, integrable limiting profile and cites the finite-matrix bridges rather than reproving them. The actual affine source remains outside this theorem. These deductions await independent review.

## Edge operator

Work on \(\mathcal H=L^2(\mathbb R)\), with Fourier convention

$$
(\mathcal Ff)(t)=\int_{\mathbb R}e^{-2\pi itx}f(x)\,dx.
$$

Let \(P\) be multiplication by \(\mathbf1_{(0,\infty)}(x)\), let \(R=I-P\), and let

$$
Q=\mathcal F^{-1}\mathbf1_{(0,\infty)}(t)\mathcal F,
\qquad Q_-=I-Q.
$$

The unitary critical Gaussian propagator is

$$
C=\mathcal F^{-1}e^{i\pi t^2}\mathcal F,
\qquad
C(x,y)=e^{i\pi/4-i\pi(x-y)^2}.
$$

Put \(C_+=CQ\), \(C_-=CQ_-\). These are bounded operators, and \(C\) commutes with both frequency projections.

Define

$$
\begin{aligned}
\mathsf M
&=PCP+PC_-R+RC_+P+RCR,\\
\mathsf A_+
&=PC_+P+PCR,\\
\mathsf E&=C-\mathsf M=PC_+R+RC_-P.
\end{aligned}
\tag{1}
$$

The transfer operator on the positive position half-line is

$$
\boxed{
\mathsf H=\mathsf A_+\mathsf M^{-1}P.
}
\tag{2}
$$

Its existence is proved below. For \(T>0\), let \(P_T=\mathbf1_{(0,T)}\), and regard
\(\mathsf H_T=P_T\mathsf H P_T\) as an operator on \(L^2(0,T)\).

## Relation to the finite window

For the bare moment matrices, set

$$
\begin{aligned}
M_K(\alpha)_{jk}
&=\int_{-1}^1e^{i\pi Ku^2+2\pi i(j-k+\alpha)u}\,du,\\
A_K(\alpha)_{jk}
&=\int_0^2e^{i\pi Ku^2+2\pi i(j-k+\alpha)u}\,du.
\end{aligned}
$$

Use the edge coordinate \(x=j/\sqrt K\) on the left end of the index interval and \(x=(j-K)/\sqrt K\) on its right end. In a diagonal change of basis \(\widetilde B=G^\dagger BG\), take \(G=1\) on the left end and
\(G=(-1)^K e^{-2\pi i\alpha}\) on the right end.
The same twist occurs in both the completed Gaussian and its endpoint tail, so it is removed from both.

For fixed nonzero edge coordinates \(x,y\), completion of the square gives the following kernels after multiplication of the corresponding matrix entries by \(\sqrt K\):

$$
\begin{array}{c|cc}
 & y>0 & y<0\\ \hline
x>0:\ M_K & C & C_-\\
x<0:\ M_K & C_+ & C\\ \hline
x>0:\ A_K & C_+ & C\\
x<0:\ A_K & 0 & C_+
\end{array}
\tag{3}
$$

For example, a cross-end difference \(j-k=-K+\sqrt K(x-y)\) moves the Gaussian stationary point to the upper endpoint of \([-1,1]\), leaving the negative half of the rescaled Fresnel integral. In the window \([0,2]\), the same point is interior and leaves the whole Fresnel integral. The opposite cross-end stationary point lies outside \([0,2]\). These observations prove the entrywise limits in (3), uniformly on compact sets away from the coordinate split.

The finite center identity from [integer window transport](finite-beta-center-window-minor.md) is

$$
\frac{E_K(m+\alpha)}{E_K(\alpha)}
=\det\!\left[\Pi_m^*A_K(\alpha)M_K(\alpha)^{-1}\Pi_m\right].
\tag{4}
$$

To identify its limit with \(\det\mathsf H_T\) when \(m/\sqrt K\to T\), entrywise convergence (3) alone is insufficient. The required trace-norm bridge is stated explicitly at the end of this note.

## Stable full inverse

For \(s>0\), define

$$
F(s)=\int_0^\infty e^{-2\pi sy-i\pi y^2}\,dy.
$$

The half-Fresnel kernel satisfies

$$
C_+(s)=C_-(-s)=iF(s).
$$

Consequently both off-diagonal blocks of \(\mathsf E\), after reflection of the negative half-line, have kernel \(iF(x+y)\), \(x,y>0\). Since

$$
|F(x+y)|\le\frac1{2\pi(x+y)},
$$

the weighted Schur test with weight \(x^{-1/2}\) gives

$$
\int_0^\infty\frac{y^{-1/2}}{2\pi(x+y)}\,dy
=\frac12x^{-1/2}.
$$

Thus

$$
\boxed{
\|\mathsf E\|_{\rm op}\le\frac12,
\qquad
\mathsf M=C-\mathsf E\text{ is invertible},
\qquad
\|\mathsf M^{-1}\|_{\rm op}\le2.
}
\tag{5}
$$

This controls the entire inverse in (2).

## Positive transfer

Let \(g\in P\mathcal H\), \(f=\mathsf M^{-1}g\), and put

$$
u=CPf,\qquad v=CRf.
$$

Unitarity gives \(\langle u,v\rangle=0\). The two position components of \(\mathsf Mf=g\) are

$$
g=P[u+Q_-v],
\qquad
0=R[Qu+v].
$$

Hence \(w=Qu+v\) belongs to \(P\mathcal H\) and is exactly
\(w=\mathsf H g\). It follows that

$$
\boxed{
\langle g,\mathsf H g\rangle
=\langle u+Q_-v,Qu+v\rangle
=\|Qu\|_2^2+\|Q_-v\|_2^2\ge0.
}
\tag{6}
$$

In particular, \(\mathsf H\) is a bounded self-adjoint positive operator.

Equality in (6) forces \(Qu=0\) and \(Q_-v=0\). Since \(C\) commutes with the frequency projections, this means that \(Pf\) is supported on the positive position half-line and negative frequency half-line, while \(Rf\) is supported on the opposite two half-lines. Each such \(L^2\) function is zero: the Fourier–Laplace transform of a function supported on one position half-line is a Hardy function, and vanishing on a frequency interval forces it to vanish identically. Therefore \(f=0\), hence \(g=0\).

We have proved strict positivity in the quadratic-form sense:

$$
\boxed{
\langle g,\mathsf H g\rangle>0
\quad\text{for every nonzero }g\in P\mathcal H.
}
\tag{7}
$$

This argument uses both the full inverse and the complementary frequency pieces in (1). It does not assert that \(\mathsf H\) is a contraction.

## Trace-class localization

Define the left-row window difference

$$
\mathsf D=\mathsf A_+-P\mathsf M
=-PC_-P+PC_+R.
$$

The resolvent identity gives

$$
\boxed{
\begin{aligned}
\mathsf H_T-I_T&=L_T+\mathcal R_T,\\
L_T&=P_T\mathsf D C^\dagger P_T,\\
\mathcal R_T&=
P_T\mathsf D C^\dagger\mathsf E\mathsf M^{-1}P_T.
\end{aligned}
}
\tag{8}
$$

There is an exact projection identity

$$
\mathsf D C^\dagger=P(CRC^\dagger-Q_-).
\tag{9}
$$

If \(V\) denotes multiplication by \(e^{-i\pi x^2}\), then
\(CRC^\dagger=VQ_-V^\dagger\). The delta terms cancel in the difference of these two projections, leaving the smooth kernel

$$
\boxed{
L_T(x,y)=
-e^{-i\pi(x^2-y^2)/2}
\frac{\sin[\pi(x^2-y^2)/2]}{\pi(x-y)},
\qquad L_T(x,x)=-x.
}
\tag{10}
$$

Equivalently,

$$
L_T(x,y)=
-\frac{x+y}{2}\int_0^1
e^{-i\pi t x^2}e^{i\pi t y^2}\,dt.
$$

This is an integral of two rank-one kernels. It proves trace-class localization directly, with

$$
\boxed{
\|L_T\|_1\le\frac{T^2}{\sqrt3},
\qquad
\operatorname{Tr}L_T=-\frac{T^2}{2}.
}
\tag{11}
$$

The Hilbert–Schmidt estimate has a useful sharp coefficient:

$$
\boxed{\|L_T\|_{\rm HS}^2\le\frac{T^2}{2}.}
\tag{12}
$$

Indeed, set \(t=(x+y)/2\), \(v=x-y\). Extending the \(v\)-integration to the whole line bounds it by
\(\int_{\mathbb R}\sin^2(\pi tv)/(\pi^2v^2)\,dv=t\); integrating \(0<t<T\) proves (12).

## Full inverse correction

The elementary bounds

$$
|F(s)|\le\min\!\left\{\frac12,\frac1{2\pi s}\right\},
\qquad
|F'(s)|\le\min\!\left\{2,\frac1{2\pi s^2}\right\}
$$

give

$$
\sup_{s\ge d}|F(s)|+\int_d^\infty|F'(s)|\,ds
\le\frac2{1+d}.
\tag{13}
$$

For \(x\in(0,T)\), the kernel of \(\mathsf D\) on \(y>0\) is \(-C_-(x-y)\), and on \(y<0\) it is \(C_+(x-y)\). The region \(0<y<x\) uses \(|C_-|\le3/2\); all other regions use the decaying half-Fresnel bound. Since

$$
\int_0^\infty
\min\!\left\{\frac14,\frac1{4\pi^2s^2}\right\}\,ds
=\frac1{2\pi},
$$

we obtain

$$
\boxed{
\|P_T\mathsf D\|_{\rm HS}^2
\le\frac98T^2+\frac T\pi.
}
\tag{14}
$$

The other factor in (8) is localized after Gaussian propagation. Its kernel has, on either output half-line, the form

$$
(\mathsf E C^\dagger)(x,y)
=i e^{-i\pi/4}
\int_0^\infty
F(|x|+t)e^{i\pi(y\pm t)^2}\,dt.
$$

Every real Fresnel interval has absolute integral at most four. Integration by parts against its bounded primitive and (13) therefore give

$$
|(\mathsf E C^\dagger)(x,y)|
\le\frac8{1+|x|}.
$$

The bound is uniform in the input coordinate \(y\). Thus

$$
\|\mathsf E C^\dagger P_T\|_{\rm HS}^2\le128T.
$$

Since
\(\mathsf E\mathsf M^{-1}
=(I-\mathsf E C^\dagger)^{-1}\mathsf E C^\dagger\),
equation (5) gives

$$
\boxed{
\|\mathsf E\mathsf M^{-1}P_T\|_{\rm HS}^2\le512T.
}
\tag{15}
$$

The two Hilbert–Schmidt factors in (8) prove that \(\mathcal R_T\) is trace class, with

$$
\boxed{
\|\mathcal R_T\|_1
\le\sqrt{512T\left(\frac98T^2+\frac T\pi\right)}
\le24T^{3/2}+13T.
}
\tag{16}
$$

Also, (9) implies \(\|\mathsf D C^\dagger\|_{\rm op}\le1\), because it is a compression of the difference of two orthogonal projections. Consequently

$$
\boxed{\|\mathcal R_T\|_{\rm HS}^2\le512T.}
\tag{17}
$$

All these estimates retain the full inverse correction.

## Positive integrable envelope

Equations (8), (11), and (16) show that \(\mathsf H_T-I_T\) is trace class. Equations (6)–(7) show that \(\mathsf H_T\) is positive and injective. A positive injective compact perturbation of the identity has a strictly positive Fredholm determinant. Define

$$
p(T)=\det\nolimits_{L^2(0,T)}\mathsf H_T,\qquad p(0)=1.
$$

Then

$$
\boxed{p(T)>0\quad\text{for every finite }T\ge0.}
\tag{18}
$$

The scalar inequality \(\log\lambda\le\lambda-1\) for positive eigenvalues yields

$$
\begin{aligned}
\log p(T)
&\le\operatorname{Tr}(\mathsf H_T-I_T)\\
&\le-\frac{T^2}{2}+24T^{3/2}+13T.
\end{aligned}
$$

Thus

$$
\boxed{
0<p(T)\le
\exp\!\left[-\frac{T^2}{2}+24T^{3/2}+13T\right],
\qquad
p(T)\le e^{-T^2/4}\quad(T\ge10000).
}
\tag{19}
$$

Local trace-norm continuity of the compressions gives continuity of \(p\), with \(p(0)=1\). Therefore the complete limiting envelope has a finite nonzero signed integral:

$$
\boxed{0<\int_0^\infty p(T)\,dT<\infty.}
\tag{20}
$$

The constants are deliberately conservative. The conclusion is qualitative positivity and integrability of the full limiting envelope.

## Bridge to the original integral

The finite transfer decomposes in the same order as (8):

$$
\begin{aligned}
H_{K,m}-I_m
={}&
\Pi_m^*(A_K-M_K)U_K^{-1}\Pi_m\\
&+
\Pi_m^*(A_K-M_K)U_K^{-1}
(U_K-M_K)M_K^{-1}\Pi_m.
\end{aligned}
\tag{21}
$$

This order exposes two localized Hilbert–Schmidt factors in the inverse correction. The [complete-cell construction](finite-beta-center-cell-sector.md) already controls the modulated columns of \((U_K-M_K)U_K^{-1}\).

The companion [trace-norm theorem, equations (1) and (26)](finite-beta-center-edge-trace-limit.md) proves convergence of (21) to (8), uniform for bounded \(m/\sqrt K\) and \(|\alpha|\le1/2\). Consequently, if \(m/\sqrt K\to T\), then

$$
\frac{E_K(m+\alpha)}{E_K(\alpha)}\longrightarrow p(T)>0
$$

on each fixed compact \(T\)-interval. Positivity of \(\mathsf H_T\) also gives a fixed-\(T\) spectral gap. The common gauge in (3) removes both parity and the cell variable from the limiting operator, and its restriction to the retained positive-edge coordinates is the identity. Thus the profile \(p\) is independent of both variables.

A separate finite-matrix estimate is needed for uniform integrability outside those fixed intervals: the limiting bound (19) alone does not control finite-\(K\) tails. The [finite integrable envelope, equations (22), (26), and (29)](finite-beta-center-integrable-envelope.md) proves this estimate through the entire center line.

That proof uses discrete versions of the trace and Hilbert–Schmidt estimates and the following inequality, which does not require positivity of the finite matrices. For any finite matrix \(B\),

$$
|\det(I+B)|
\le
\exp\!\left[
\operatorname{Re}\operatorname{Tr}B
+\frac12\|B\|_{\rm HS}^2
\right].
\tag{22}
$$

Applying (22) to (21) preserves a negative quadratic term because the discrete leading trace and Hilbert–Schmidt estimates retain the coefficients in (11)–(12), with inverse corrections of the size in (16)–(17). Outside the integer-window range, the companion proof uses a singular-value bound and the [far-center endpoint estimate](finite-beta-center-tail-sector.md).

Finally let \(E_K(\xi)=e^{i\pi\xi^2}\det M_K(\xi)\), \(\sigma=(-1)^K\), and let \(F_\sigma\) be the base-cell ratio limit from the [cell-phase theorem](finite-beta-center-cell-phase-limit.md). Its average \(C_\sigma=\int_{-1/2}^{1/2}F_\sigma(\alpha)\,d\alpha\) is nonzero. The exact center representation of the full bare strip is \(\mathcal Z_K=e^{-i\pi/4}\int_{\mathbb R}E_K(\xi)\,d\xi\). Combining the companion bridges with (20) gives

$$
\boxed{
\frac{\mathcal Z_K}{\sqrt K\,E_K(0)}
\longrightarrow
2e^{-i\pi/4}C_\sigma\int_0^\infty p(T)\,dT
\ne0
}
\tag{23}
$$

along each parity subsequence, as proved in [the complete signed center limit, equation (31)](finite-beta-center-integrable-envelope.md). In particular, the bare strip is nonzero for all sufficiently large \(K\), and its polynomial base determinant bound gives \(\log|\mathcal Z_K|=O(\log K)\), hence zero quadratic logarithmic rate.

This combined conclusion uses all four notes. The continuum positivity argument alone does not establish either finite-matrix bridge, and none of these bare-strip statements supplies the physical \(h,v\) source transfer.
