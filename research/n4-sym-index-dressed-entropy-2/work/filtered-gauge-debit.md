# Signed debit for an analytic gauge neighborhood

Date: 2026-10-28. Ninth analytic batch. Status: a positive quadratic-rate cancellation debit for an actual filtered four-charge contribution near the completed scalar-period witness, awaiting independent review. The complement of this gauge filter remains uncontrolled. No bound for the full index, or below-gravity bound for this filtered piece, is claimed.

Fix a sufficiently large integer \(M\) from [the global scalar-period theorem](scalar-global-period.md), before taking the rank limit. Its scalar radius is \(r_M=e^{-1/(10M)}<1\). There is a common-scaling-invariant holomorphic trace-polynomial filter \(\Phi_N\), with \(0\le\Phi_N\le1\) on unitary matrices, which is exponentially close to one near the witness density modulo rotation and exponentially small outside a larger finite-moment neighborhood.

For this actual filtered contribution, a legal gauge graph gives a positive \(N^2\) decrease relative to its own modulus integral. The filter, complete physical source, Haar zeros, \(SU(N)\) subtraction, and all four external Cauchy integrals are retained. The step and debit are fixed positive numbers depending on \(M\), not on rank. Their dependence on \(M\) is specified constructively below; no polynomial lower bound in \(M^{-1}\) is asserted.

## Precise coefficient statement

Let \(R=(r_x,r_u,r_v,r_p)\) be the fixed legal four-fugacity radii supplied by the global scalar-period theorem, with \(r_x=r_M\) and \(r_q=r_xr_ur_v/r_p<1\). Write \(\mathcal T_R\) for their complete four-phase torus. Retain the exact source

\[
\mathcal S_N(X,U)=
\sum_{m\ge1}\frac{f_m(X)}m
\left(\operatorname{Tr}U^m\operatorname{Tr}U^{-m}-1\right),
\qquad q=xuv/p.
\tag{1}
\]

Define the filtered original gauge integral and its genuine four-charge coefficient by

\[
I_N^\Phi(X)=
\int_{SU(N)}\Phi_N(U)e^{\mathcal S_N(X,U)}\,dU,
\]
\[
c_N^\Phi(a)=
\frac1{(2\pi)^4}
\int_{\mathbb T^4}
R^{-a}e^{-ia\cdot\vartheta}
I_N^\Phi(Re^{i\vartheta})\,d\vartheta.
\tag{2}
\]

The comparison on the same torus is

\[
\mathfrak M_N^\Phi=
\frac1{(2\pi)^4}\int_{\mathbb T^4}
\int_{SU(N)}
\Phi_N(U)\left|e^{\mathcal S_N(Re^{i\vartheta},U)}\right|
\,dU\,d\vartheta.
\tag{3}
\]

There are constants \(d_M>0\) and \(C_M<\infty\) such that, for all sufficiently large \(N\) and every \(a\in\mathbb Z^4\),

\[
\boxed{
|c_N^\Phi(a)|
\le
R^{-a}\mathfrak M_N^\Phi
\exp\!\left[-d_MN^2+C_MN\log(N+1)\right].}
\tag{4}
\]

Thus (4) is an actual signed cancellation estimate relative to the **same filtered four-phase and gauge modulus integral**. It is not a comparison with an unrelated positive saddle. It holds simultaneously for the bounded adjacent-charge packets in [the scalar-window theorem](scalar-window-filter.md), and for the corresponding local windows after their ordinary Cauchy weights are included.

The exact decomposition

\[
c_N(a)=c_N^\Phi(a)+c_N^{\,1-\Phi}(a)
\tag{5}
\]

retains the complement and every filter overlap. The positive debit in (4) has not been shown large enough to cross the gravitational gap.

## Witness and nonzero gauge phase force

The global witness uses \(B=544/3375\), or \(B=1035/21296\), and

\[
w_0=B\frac{2197}{2040}<\frac15.
\]

For each sufficiently large fixed \(M\), its density is

\[
d\rho_M(\theta)=
\left(1+2\sqrt{w_M}\cos\theta\right)
P_{\eta_M}(M\theta)\frac{d\theta}{2\pi},
\qquad
w_M=w_0+O(M^{-1}).
\tag{6}
\]

The saved construction permits the uniform margins

\[
w_M\in[w_0/2,1/5],\qquad \eta_M^2\le2/3,\qquad
|\operatorname{Im}f_1(X_M^\pm)|\ge120/169.
\tag{7}
\]

In particular its density relative to \(d\theta/(2\pi)\) is at least

\[
a_*=
\left(1-\frac2{\sqrt5}\right)
\frac{1-\sqrt{2/3}}{1+\sqrt{2/3}}>0.
\tag{8}
\]

For normalized empirical moments \(p_m=N^{-1}\operatorname{Tr}U^m\), define the complete real gauge phase velocity

\[
v_i(X,U)=
\frac1N\operatorname{Im}\partial_{\theta_i}\mathcal S_N
=-2\sum_{m\ge1}
\operatorname{Im}f_m(X)\,
\operatorname{Im}(e^{im\theta_i}\overline{p_m}),
\]
\[
Q_N(X,U)=\frac1N\sum_i v_i(X,U)^2.
\tag{9}
\]

At the witness measure, orthogonality with respect to flat circle measure and the positive density lower bound give

\[
\int v_{\rho_M}^2\,d\rho_M
\ge2a_*\sum_{m\ge1}
(\operatorname{Im}f_m)^2|z_m|^2
\ge
c_0:=a_*w_0(120/169)^2>0,
\tag{10}
\]

where \(z_m=\int e^{im\theta}\,d\rho_M\). The same inequality holds at the conjugate external maximum because the force changes sign.

Choose small fixed neighborhoods \(\mathcal K_\pm\) of the two external maxima on \(\mathcal T_R\), and put \(\mathcal K=\mathcal K_+\cup\mathcal K_-\). Shrinking them if necessary, a fixed finite-moment neighborhood of the rotation orbit of \(\rho_M\) has

\[
Q_N(X,U)\ge\gamma,\qquad
\gamma:=\min\{c_0/2,1\}>0,
\quad X\in\mathcal K.
\tag{11}
\]

This assertion is uniform in rank. To construct the neighborhood, truncate (9) where the absolutely convergent force tail is smaller than a fixed fraction of \(c_0\); its squared average then depends on finitely many moments. Continuity in those moments proves (11), with the full force tail restored. No physical source mode is discarded.

## A finite invariant neighborhood polynomial

All \(z_m\) in (6) are real, and \(z_1=\sqrt{w_M}>0\). Choose an integer \(K\) large enough to implement (11) and the external-gap condition below. Put \(w=w_M\), and define

\[
\begin{aligned}
D_K(U)=\frac1{4(K+1)}
\Bigl[&(p_1p_{-1}-w)^2\\
&+\sum_{m=2}^{K}
(p_mp_{-1}^{\,m}-z_mw^{m/2})
(p_{-m}p_1^{\,m}-z_mw^{m/2})\Bigr].
\end{aligned}
\tag{12}
\]

This is a symmetric holomorphic Laurent polynomial in the gauge eigenvalues. It is invariant under their common multiplication by a nonzero complex number. On the original unitary torus,

\[
0\le D_K\le1.
\tag{13}
\]

Its zero set fixes the first \(K\) moments of the witness up to common rotation. Indeed \(D_K=0\) gives \(|p_1|^2=w>0\), and then \(p_m=z_me^{im\phi}\), with \(\phi=\arg p_1\). Thus, after choosing \(K\), a sufficiently small fixed \(d_0>0\) has

\[
D_K\le2d_0
\quad\Longrightarrow\quad
Q_N(X,U)\ge\gamma
\quad(X\in\mathcal K).
\tag{14}
\]

We take \(d_0<1/8\). All constants here may depend on the fixed \(M\).

For a constant \(k_0>0\) fixed below, let

\[
\ell_N=\lceil k_0N^2\rceil,\qquad
q(U)=\frac14+\frac{D_K(U)}2,\qquad
q_c=\frac14+\frac{d_0}{2},
\]
\[
\boxed{
\Phi_N(U)=
\sum_{j=0}^{\lfloor\ell_Nq_c\rfloor}
\binom{\ell_N}{j}
q(U)^j(1-q(U))^{\ell_N-j}.}
\tag{15}
\]

It follows that \(0\le\Phi_N\le1\). The elementary binomial Chernoff estimate gives

\[
D_K\le d_0/2:
\quad
1-\Phi_N\le e^{-\ell_Nd_0^2/8},
\]
\[
D_K\ge2d_0:
\quad
\Phi_N\le e^{-\ell_Nd_0^2/2}.
\tag{16}
\]

Thus this is an analytic gauge neighborhood, with quantified leakage, rather than a hard gauge indicator transported through a complex graph.

## Fixed clearance and complete gauge graph

Use a fixed strict complex neighborhood of \(\mathcal T_R\). There are \(R_*<1\) and a geometric envelope \(F_m\) such that every physical fugacity magnitude is at most \(R_*\), \(|f_m|\le F_m\), and

\[
\delta_0=-\log R_*>0,\qquad
F_j=\sum_{m\ge1}m^jF_m<\infty,
\qquad
F_1^+=\sum_{m\ge1}mF_me^{m\delta_0/2}<\infty.
\tag{17}
\]

One may obtain this envelope directly from
\(f_m=x^m+(1-x^m)h_m\) and the strict transverse bound. Define

\[
V=2F_0,\qquad L=2F_1,\qquad J=4F_1.
\tag{18}
\]

The complete velocity (9) obeys

\[
|v_i|\le V,\qquad
|v_i-v_j|\le L\,\operatorname{dist}_{\mathbb T}
(\theta_i,\theta_j),\qquad
\|Dv\|_{2\to2}\le J.
\tag{19}
\]

The last bound follows from the real symmetric Hessian representation in (9) and its row-sum bound. Common-rotation invariance gives \(\sum_i v_i=0\).

For \(s>0\), deform the whole gauge torus by

\[
\theta_i\longmapsto\theta_i+i s v_i(X,U),
\qquad
z_i\longmapsto z_i e^{-s v_i}.
\tag{20}
\]

Here \(v_i\) is evaluated on the original real torus. At every intermediate time the sum of imaginary shifts is zero, so the determinant-one condition is preserved. The common-center lift to \(U(N)\) remains harmless because both the source and filter are common-scaling invariant.

If \(s\le\delta_0/(4V)\), every gauge ratio gains modulus at most \(e^{2sV}\le e^{\delta_0/2}\). The complete physical power series therefore remains absolutely convergent on the homotopy. This proves directly that no scalar or regular-source pole is crossed. It also justifies every source derivative and remainder estimate below without a mode cutoff.

The graph is an embedding: its real angular coordinates are unchanged. The pulled-back Jacobian is \(\det(I+i sDv)\), restricted to the zero-sum hyperplane for \(SU(N)\). Since \(Dv\) is real symmetric,

\[
|\det(I+i sDv)|
\le\exp(Ns^2J^2/2).
\tag{21}
\]

This has only linear-rank logarithmic cost.

## Haar zeros and the first-order action decrease

The graph does not move a coincident pair off its Haar zero, because \(v_i=v_j\) whenever \(\theta_i=\theta_j\). The ratio of the deformed Haar pair factor to its original value extends continuously through that zero. If \(d=\theta_i-\theta_j\) and \(y=s(v_i-v_j)\), then

\[
\frac{|\sin((d+iy)/2)|^2}{\sin^2(d/2)}
=1+\frac{\sinh^2(y/2)}{\sin^2(d/2)}.
\tag{22}
\]

Using (19), \(|\sin(d/2)|\ge |d|/\pi\) for the shortest lift, and \(s\le1/(4V)\), the complete Haar cost is at most

\[
\exp(C_Hs^2N^2),\qquad
C_H=\frac{\pi^2L^2}{4}.
\tag{23}
\]

For the complete physical source, the first derivative along (20) is exactly

\[
\left.\frac{d}{ds}
\operatorname{Re}\mathcal S_N(\theta+i sv)
\right|_{s=0}
=-N\sum_i v_i^2=-N^2Q_N.
\tag{24}
\]

The \(-1\) \(SU(N)\) subtraction has zero gauge derivative and stays in the integrand. Expanding each exact pair exponential along the graph gives the uniform remainder

\[
\operatorname{Re}\mathcal S_N(\theta+i sv)
\le\operatorname{Re}\mathcal S_N(\theta)
-sN^2Q_N+C_Ss^2N^2,
\qquad
C_S=2V^2F_1^+.
\tag{25}
\]

The factor \(1/m\) in the original source is retained in this estimate. Equation (25) follows from
\(|e^{-ms(v_i-v_j)}-1+ms(v_i-v_j)|
\le m^2s^2(v_i-v_j)^2e^{2msV}/2\).

## Why the analytic filter costs only second order

The polynomial \(q\) is real on the unitary torus. Along the purely imaginary graph,

\[
q_s=q_0+i s a+O(s^2),
\qquad a\in\mathbb R,\qquad q_0\in[1/4,3/4].
\tag{26}
\]

There is no real first-order displacement. A direct bound from (12), valid when \(2KsV\le1\), is

\[
|a|\le8V(K+1),\qquad
|q_s-q_0-i s a|
\le16V^2(K+1)^2s^2.
\tag{27}
\]

For example, each invariant \(p_mp_{-1}^{\,m}\) has modulus at most \(e^{2msV}\) along the graph, first derivative at most \(2mVe^{2msV}\), and second derivative at most \(4m^2V^2e^{2msV}\). The product rule in (12) gives the deliberately conservative constants (27).

Consequently, after increasing the harmless constant if needed,

\[
\left|\frac{q_s}{q_0}\right|,
\left|\frac{1-q_s}{1-q_0}\right|
\le e^{C_Bs^2},
\qquad
C_B=6000V^2(K+1)^2.
\tag{28}
\]

Every coefficient of the Bernstein sum in (15) is nonnegative on the original real torus. Applying (28) term by term yields the stronger relative bound

\[
\boxed{
|\Phi_N(\theta+i sv)|
\le e^{C_B\ell_Ns^2}\Phi_N(\theta).}
\tag{29}
\]

In particular, the exponential localization in (16) survives on the graph. Bounding the filter by its coefficient norm instead would unnecessarily introduce a first-order cost proportional to its degree.

## Leakage and an explicit positive step

Let

\[
E_\rho(X)=
\sum_{m\ge1}
\frac{(\operatorname{Re}f_m(X)-1)|z_m|^2}{m},
\qquad
b_*=\min_{X\in\mathcal T_R}E_\rho(X),
\]
\[
C_0=\sum_{m\ge1}\frac{F_m}{m}.
\tag{30}
\]

Both constants are finite. Normalized Haar measure gives the coarse global modulus bound \(e^{C_0N^2}\). On well-spaced quantile boxes for the positive density (6), (16) and the usual Vandermonde estimate give, uniformly on the whole external torus,

\[
\int_{SU(N)}\Phi_N|e^{\mathcal S_N}|\,dU
\ge
\exp\!\left[
N^2E_\rho(X)-C_MN\log(N+1)
\right].
\tag{31}
\]

The common-scaling-invariant filter permits the equivalent normalized \(U(N)\) lift. The positive density has fixed upper and lower bounds at the fixed \(M\); its quantile spacings are comparable to \(N^{-1}\). Boxes of width \(N^{-5}\) have only \(O_M(N\log N)\) logarithmic volume cost, and the source is uniformly analytic. These facts give (31) by the same quantile-box estimate already used for this witness. No new asymptotic source or Haar truncation is substituted.

Choose

\[
k_0=\frac{4(C_0-b_*+3)}{d_0^2},
\qquad
C=C_H+C_S+C_B(k_0+1).
\tag{32}
\]

An explicit legal fixed step is

\[
\boxed{
s_M=\min\left\{
1,\frac{\delta_0}{4V},\frac1{4V},
\frac1{2KV},\frac{\gamma}{4C}
\right\}>0.}
\tag{33}
\]

On \(D_K\le2d_0\), equations (14), (21), (23), (25), and (29) give a pointwise decrease relative to the original filtered modulus:

\[
|\text{pulled-back filtered integrand}|
\le
\Phi_N|e^{\mathcal S_N}|\,dU\,
\exp\left[-\frac34\gamma s_MN^2+O_M(N)\right].
\tag{34}
\]

On the complement, \(Q_N\ge0\) still holds, and (16), (29), and (32) make the leakage exponentially smaller than (31). In detail its raw upper exponent is at most
\(C_0-k_0d_0^2/2+Cs_M^2\le b_*-5\).
Thus it is bounded by \(e^{-5N^2+O_M(N\log N)}\) times the right side of (31).

Adding these two exact pullback pieces proves, uniformly for \(X\in\mathcal K\),

\[
\boxed{
|I_N^\Phi(X)|
\le
\exp\left[
-\frac{\gamma s_M}{2}N^2
+C_MN\log(N+1)
\right]
\int_{SU(N)}\Phi_N|e^{\mathcal S_N(X,U)}|\,dU.}
\tag{35}
\]

All deformation and localization steps apply to the full holomorphic gauge cycle. The split into the two regions is made only after pulling back that exact cycle; no hard gauge boundary is deformed.

## Completing all four external Cauchy integrals

The saved global scalar-period theorem gives exactly two maxima of \(E_\rho\), at \(X_M^\pm\). Write their common value as \(E_*\). Choose \(\Gamma>0\), with \(\Gamma\le1/8\), so that

\[
E_\rho(X)\le E_*-8\Gamma
\qquad(X\in\mathcal T_R\setminus\mathcal K).
\tag{36}
\]

The finite-moment neighborhood in (14) can also be chosen so that its original gauge modulus has upper rate at most \(E_\rho(X)+\Gamma\), uniformly over the entire external torus. This is a genuine upper estimate despite the Haar zeros. One direct construction uses, for \(0<a<1\),

\[
|1-e^{id}|^2\le
a^{-1}|1-ae^{id}|^2.
\tag{37}
\]

The resulting smoothed Haar energy is a convergent Fourier series. Choose \(a\) sufficiently close to one that its value at \(\rho_M\), including the cost \(-\tfrac12\log a\), differs from the true Haar energy by less than \(\Gamma/4\). Then truncate that convergent series and the fixed-radius physical source to choose \(K\), and decrease \(d_0\) to control their finitely many moments. This gives the asserted uniform upper bound with an \(O_M(N\log N)\) finite-rank remainder. All omitted Fourier tails are bounded in this upper estimate, not removed from the signed integral.

The filter leakage outside \(D_K\le2d_0\) is already covered by (32). Hence

\[
\int_{\mathcal T_R\setminus\mathcal K}
|I_N^\Phi(X)|\,d\vartheta
\le
\exp\left[
(E_*-6\Gamma)N^2+O_M(N\log N)
\right].
\tag{38}
\]

Conversely, quantile gauge boxes and a polynomially small external phase box about either maximum give

\[
\mathfrak M_N^\Phi
\ge
\exp\left[
E_*N^2-O_M(N\log N)
\right].
\tag{39}
\]

Combining (35), (38), and (39), and then retaining the exact monomial of every original four-charge Cauchy integral, proves (4), for example with

\[
\boxed{
d_M=
\min\left\{\frac{\gamma s_M}{4},\,2\Gamma\right\}>0.}
\tag{40}
\]

No external phase boundary is deformed in this argument. The gauge equality is applied fibrewise on \(\mathcal K\), and the original external torus is only partitioned for estimation. The external complement has the already established global gap. The scalar radius, all transverse radii, the dependent fugacity \(q\), and the original four monomial exponents are unchanged.

All constants can be chosen uniformly on a sufficiently small fixed compact parameter neighborhood of the chosen witness. The two external maxima remain inside \(\mathcal K\), the strict complementary gap and the force lower bound remain positive, and all five physical radii stay below the same \(R_*<1\). Take the suprema and minima in (17), (30), and (36) over that compact family and decrease \(d_0\) once. The filter is fixed during each external Cauchy integral; this uniformity does not make its coefficients depend on the external integration point.

Because the filter is independent of \(X\), both terms in (5) are holomorphic original coefficient series in the strict chamber. Its common-scaling invariance also makes the \(SU(N)\) and normalized \(U(N)\) ratio-invariant formulations identical. There is no extra abelian theory or implicit centre integral omitted from the filtered piece.

## Meaning and limitation

The completed scalar-period witness has a nonzero signed gauge phase force. At a fixed interior scalar radius this force produces an actual positive \(N^2\) cancellation debit for a localized holomorphic gauge contribution, including its complete four-charge coefficient extraction. Haar zeros and filter leakage do not invalidate the decrease.

The debit in (40) is measured against the same filtered modulus quantity in (3). The estimate does not say that the central witness action is reduced by a specified amount, nor that the filtered modulus maximum equals its value at the central density. In particular, the debit need not exceed the witness's previously established excess above gravity.

The exact complementary filtered coefficient in (5) remains part of the original index. No uniform bound on that complement or on the full signed gauge integral is inferred. This is a local signed cancellation result at fixed \(M\), not an entropy counterexample or a resolution of the universal proposition.
