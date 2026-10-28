# Rational center control and the radial block scale

Date: 2026-10-28. Sixth analytic batch. Status: exact complete signed root-center recurrence, denominator-uniform center bounds, and sharp physical rank-multiplier asymptotics. A full signed rational-arc pressure bound is not proved. The full entry and [scalar-uniform-projection.md](scalar-uniform-projection.md) were read. No numerical scan, delegation, report edit, commit, or independent review was performed.

## Result

Use \((x,u,v,p)\), impose \(q=xuv/p\), and set

\[
P_N=D_N(x)I_N,
\qquad D_N(x)=\prod_{j=2}^N(1-x^j),
\qquad
G_{\mathrm{orig}}=\sum_{m\ge1}\frac{g_m}{m},
\quad g_m=f_m-x^m.
\tag{1}
\]

Let \(\zeta\) be any primitive root of order \(d\), and write \(N=dL+s\), \(0\le s<d\). The exact complete root recurrence is

\[
\boxed{P_N(\zeta,u,v,p)=P_s(\zeta,u,v,p),}
\tag{2}
\]

with the essential algebraic conventions

\[
P_0=e^{-G_{\mathrm{orig}}},\qquad P_1=1.
\tag{3}
\]

The root values in (2) are analytic values of the normalized numerator; the original unnormalized index may have a scalar pole there. For fixed transverse radius \(t<1\), they satisfy an explicit bound \(\exp[O_t(s^2+s\log(s+1))]\), uniformly in the primitive numerator and every transverse phase. Thus the normalized root-center pressure is subquadratic uniformly through every denominator range \(d\le Q_N=o(N)\), not merely \(O(\log N)\).

For the actual-\(p\) Macdonald representation at \(t=2/9\), the completed product trace itself also reduces from rank \(N\) to rank \(s\). If \(d\mid N\), that product trace is exactly its vacuum value one; the full normalized physical function still contains the regular SU factor in (3).

On a radial/angular tube \(x=\zeta e^{-\tau/N^2+i\eta}\), \(|\eta|\le A/N^2\), the exact Macdonald rank multiplier obeys a uniform period-block bound through \(d=O(\log N)\). Its suppression at macroscopic length is only of order

\[
\exp\left[-\Theta\left(\frac Nd\log\frac Nd\right)\right].
\tag{4}
\]

An actual rectangular Macdonald shape of degree \(N^2\) realizes this scale. Thus the period factors do not by themselves provide a negative quadratic pressure for the unestimated product trace. Equations (2)–(4) do not promote the root-center estimate to a radial or angular patch estimate.

## Complete root recurrence

The finite Hall–Littlewood assembly from [cubic-hl.md](cubic-hl.md) is valid coefficientwise in the complete physical transverse source:

\[
P_N=e^{-G_{\mathrm{orig}}}
\operatorname{Tr}\bigl(C_N^{\mathrm{HL}}(x)T_h\bigr),
\qquad h_m=\frac{g_m}{1-x^m},
\]
\[
C_N^{\mathrm{HL}}(x)P_\lambda(X;x)
=d_{N,\ell}^{\mathrm{HL}}(x)P_\lambda(X;x),
\qquad
d_{N,\ell}^{\mathrm{HL}}(x)
=\prod_{j=N-\ell+1}^{N}(1-x^j),
\tag{5}
\]

with multiplier zero for \(\ell>N\). The Hall–Littlewood basis and its inverse transition matrix are polynomial in \(x\) on each finite symmetric-function degree block. Hence root specialization is legitimate before the finite-degree trace.

At \(x=\zeta\), every multiplier with \(\ell>s\) contains the factor \(1-\zeta^{N-s}=0\). For \(\ell\le s\), its exponents have the same residues as those in \(d_{s,\ell}^{\mathrm{HL}}\). Therefore

\[
C_N^{\mathrm{HL}}(\zeta)=C_s^{\mathrm{HL}}(\zeta)
\]

on every finite degree, which proves (2) coefficientwise. The full current norm below proves absolute convergence of the normalized transverse series on every strict balanced torus, so (2) also holds there as an analytic identity. Every physical source mode and the original singlet factor remain in this recurrence.

The rank-zero operator is the vacuum projector, so its completed source trace is one and its normalized physical function is \(e^{-G_{\mathrm{orig}}}\). Rank one has zero adjoint character and gives \(P_1=1\). Neither convention can be replaced by a common value without changing the exact normalization.

## Denominator-uniform signed center bound

Write

\[
\mathcal G(t)
=\sum_{m\ge1}\frac{4t^m+2t^{2m}}{m(1-t^m)^2}.
\tag{6}
\]

The complete current norm from [signed-contact-assembly.md](signed-contact-assembly.md), with every string partition retained, gives for \(s\ge1\)

\[
\boxed{
\sup_{\substack{|x|=1\\|u|=|v|=|p|=t}}
|P_s(x,u,v,p)|
\le2^{s-1}s!\exp[(2s^2+2)\mathcal G(t)].}
\tag{7}
\]

For rank zero, \(|G_{\mathrm{orig}}|\le2\mathcal G(t)\), so \(|P_0|\le e^{2\mathcal G(t)}\). These estimates are taken after the full signed center projection and retain the complete transverse coefficient tail.

Combining (2) and (7) proves

\[
\sup_{\substack{\zeta\text{ primitive of order }d\le Q_N\\
                  |u|=|v|=|p|=t}}
\log(1+|P_N(\zeta)|)
\le 2(Q_N^2+1)\mathcal G(t)
+O(Q_N\log(Q_N+1)+1).
\tag{8}
\]

In particular, (8) is \(o(N^2)\) whenever \(Q_N=o(N)\). More precisely, the exact bound uses \(s=N\bmod d\le\min(N,d-1)\). For \(d>N\), recurrence (2) is the tautological rank-\(N\) identity and supplies no rank reduction.

At the requested physical radius \(t=2/9\), a convenient explicit estimate is

\[
\mathcal G(2/9)
\le\frac{360}{49}\log\frac97
<\frac{720}{343}.
\tag{9}
\]

Indeed, \((4a+2a^2)/(1-a)^2\le(360/49)a\) for \(0\le a\le2/9\), and \(\log(9/7)<2/7\). Thus the quadratic constant in (7) can be taken to be \(1440/343\), with the displayed factorial factor unchanged. There is no phase or denominator scan in this bound.

## Actual-\(p\) product trace at the center

The exact reference in [scalar-uniform-projection.md](scalar-uniform-projection.md) is

\[
P_N=R_N(p,x)e^{-G_{\mathrm{ref}}}\,
\mathcal T_N,
\qquad
\mathcal T_N=\operatorname{Tr}^{\mathrm{comp}}(C_N(p,x)T_H),
\]
\[
R_N(p,x)=\frac{(px;p)_\infty}{(px^N;p)_\infty},
\quad
G_{\mathrm{ref}}=\sum_{m\ge1}\frac{a_mH_m}{m},
\quad a_m=\frac{1-x^m}{1-p^m}.
\tag{10}
\]

All physical phases remain free, and \(|H_m|\le(58/63)^m\) at \(t=2/9\). At a root of order \(d\), \(R_N(p,\zeta)=R_s(p,\zeta)\). Consequently (2) and the exact completed reference identity give

\[
\boxed{\mathcal T_N(\zeta,u,v,p)=\mathcal T_s(\zeta,u,v,p).}
\tag{11}
\]

For \(s=0\), define

\[
R_0(p,x)=\frac{(px;p)_\infty}{(p;p)_\infty}
=\exp\left[\sum_{m\ge1}
\frac{(1-x^m)p^m}{m(1-p^m)}\right].
\]

The exact relation

\[
G_{\mathrm{ref}}-G_{\mathrm{orig}}
=\sum_{m\ge1}\frac{(1-x^m)p^m}{m(1-p^m)}
\]

therefore gives \(R_0e^{-G_{\mathrm{ref}}}=e^{-G_{\mathrm{orig}}}\) and

\[
\boxed{d\mid N\quad\Longrightarrow\quad\mathcal T_N(\zeta)=1,}
\tag{12}
\]

while \(P_N(\zeta)=e^{-G_{\mathrm{orig}}(\zeta)}\). This distinction retains the SU subtraction exactly.

The finite reference bounds in the cited note give, at \(t=2/9\),

\[
|R_s|^{-1}\le e^{36/49},\qquad
|G_{\mathrm{ref}}|\le\frac{18}{7}\log\frac{63}{5}.
\tag{13}
\]

Together with (7), they provide an explicit denominator-uniform \(e^{O(s^2+s\log(s+1))}\) bound for the completed product trace itself. No absolute value of an uncompleted Macdonald shape series is used.

## Period bound on a shrinking tube

The exact Macdonald rank multiplier is

\[
d_{N,\lambda}(p,x)
=\prod_{(i,j)\in\lambda}
\frac{1-p^{j-1}x^{N-i+1}}
     {1-p^jx^{N-i}},
\qquad \ell=\ell(\lambda)\le N.
\tag{14}
\]

Separate its first-column numerator:

\[
d_{N,\lambda}=d_{N,\ell}^{\mathrm{HL}}(x)\,
R_{N,\lambda}^{\mathrm{col}}(p,x),
\qquad
|R_{N,\lambda}^{\mathrm{col}}|
\le M_t^N,
\quad
M_t=\prod_{j\ge1}\frac{1+t^j}{1-t^j}.
\tag{15}
\]

The rowwise bound follows by retaining the first denominator and all higher-column numerators and denominators. It is uniform in the partition width and degree.

Let

\[
x=\zeta e^{-\tau/N^2+i\eta},\qquad
h_N=N\left(\frac\tau{N^2}+|\eta|\right),
\]
\[
L_d=\sum_{a=1}^{d-1}\frac1{|1-\zeta^a|}
\le\frac d2(1+\log d),
\qquad L_1=0.
\tag{16}
\]

For every integer \(j\le N\), \(|x^j-\zeta^j|\le h_N\). A complete interval of \(d\) consecutive first-column factors has one resonant factor at most \(h_N\). The others obey

\[
\prod_{a=1}^{d-1}(|1-\zeta^a|+h_N)
\le d\,e^{h_NL_d},
\]

using \(\prod_{a=1}^{d-1}|1-\zeta^a|=d\). At most \(d-1\) leftover factors cost \(2^d\). Thus

\[
\boxed{
|d_{N,\lambda}(p,x)|
\le M_t^N2^d
\left[d h_Ne^{h_NL_d}\right]^{\lfloor\ell/d\rfloor}.}
\tag{17}
\]

For fixed \(A,C,\tau,t\), uniformly on \(|\eta|\le A/N^2\), \(d\le C\log N\), and every partition degree, this implies for all sufficiently large \(N\)

\[
|d_{N,\lambda}(p,x)|
\le M_t^N2^d
\left[\frac{2d(\tau+A)}N\right]^{\lfloor\ell/d\rfloor}.
\tag{18}
\]

At \(t=2/9\), \(\log M_t\le36/49\). This is a genuine uniform improvement of the unstructured \((2M_t)^N\) multiplier estimate, but it is still a multiplier estimate, not a norm or trace bound for \(C_NT_H\).

## Sharp physical column and rectangle

The scale in (18) is realized by actual Macdonald multipliers. Suppose \(d\mid N\), put \(L=N/d\), and first take the full column \(\lambda=(1^N)\). Its exact multiplier is

\[
d_{N,(1^N)}(p,x)
=\frac{\prod_{j=1}^{N}(1-x^j)}
       {\prod_{j=0}^{N-1}(1-px^j)}.
\tag{19}
\]

At the radial regulator \(x=\zeta e^{-\tau/N^2}\), uniformly for \(|p|\le t<1\) and \(d\le C\log N\),

\[
\boxed{
\begin{aligned}
\log|d_{N,(1^N)}|
={}&-L\log L
+L\left(\log\tau-1-\log|1-p^d|\right)\\
&+O_{t,\tau,C}\left(\log(L+1)+1+\frac{d^2}{N}\right).
\end{aligned}}
\tag{20}
\]

For the derivation, the resonant factors are

\[
\prod_{k=1}^{L}(1-e^{-\tau dk/N^2})
=\left(\frac{\tau d}{N^2}\right)^L L!\,e^{O_\tau(1)}.
\]

The nonresonant factors have root product \(d^L\). For a nonzero residue phase \(\phi\), the function \(\log|1-e^{-s+i\phi}|\) has derivative \(-1/2\) at zero and second derivative bounded in modulus by \(1/[4\sin^2(\phi/2)]\). Summing its radial Taylor errors gives \(O_\tau(1+d^2/N)\). The denominator in (19) has root value \((1-p^d)^L\), and its radial logarithmic change is \(O_t(\tau)\). Stirling's elementary logarithmic estimate proves (20).

The same calculation works for every rectangle \(\lambda=(W^N)\), uniformly in its width \(W\ge1\). The higher-column root products telescope, replacing the denominator \((1-p^d)^L\) by \((1-p^{dW})^L\). Hence

\[
\log|d_{N,(W^N)}|
=-L\log L
+L\left(\log\tau-1-\log|1-p^{dW}|\right)
+O_{t,\tau,C}\left(\log(L+1)+1+\frac{d^2}{N}\right).
\tag{21}
\]

The radial error remains uniform in \(W\), because the sum of all higher-column corrections is bounded by a convergent series in \(t^j\). In particular, \(W=N\) gives symmetric-function degree \(D=N^2\), yet the rank factor still has only the subquadratic scale (4). Increasing the row width does not increase the number of scalar root zeros.

## Actual jet depth

The exact zero order in the Hall–Littlewood rank weight is

\[
v_{N,\ell}
=\left\lfloor\frac Nd\right\rfloor
-\left\lfloor\frac{N-\ell}{d}\right\rfloor.
\tag{22}
\]

Consequently the complete normalized Taylor jet of order \(k\) at \(\zeta\) involves only Hall–Littlewood lengths

\[
\ell\le s+dk.
\tag{23}
\]

This is the all-order version of the cubic depth identity and includes the derivatives of the full physical source. Macroscopic length first enters at order \(\Theta(N/d)\), not at a quadratic order.

The rectangular multiplier gives a sharp nonzero leading coefficient. If \(d\mid N\), \(L=N/d\), then

\[
\boxed{
[(x-\zeta)^L]\,d_{N,(W^N)}(p,x)
=(-\zeta^{-1})^L
\frac{d^{2L}L!}{(1-p^{dW})^L}.}
\tag{24}
\]

There are exactly \(L\) resonant first-column factors. Their derivatives contribute \((-\zeta^{-1})^Ld^LL!\), while the nonresonant root products contribute \(d^L\); all higher-column factors telescope as above.

This is not an artificial generic nonnormal example. At the actual balanced physical root point

\[
x=\zeta,\qquad u=v=t,\qquad p=\zeta t,\qquad q=t,
\]

the physical Macdonald residual satisfies \(H_m=t^m\). Thus the limiting \(T_H\) acts by the nonzero scalar \(t^D\) on degree \(D\); the physical source does not annihilate this degree block at the center. At the radial regulator the same fixed \(u,v,p\) remain on the required balanced transverse torus. Formula (24) is the exact nonzero rank-multiplier jet, not a computation of the entire biorthogonal shape-trace jet: derivatives of the source and the moving basis must still be assembled. Its source factor at the center is suppressing, and no signed-pressure lower bound is inferred.

For comparison, the primary [Descouens–Morita root factorization](https://arxiv.org/abs/math/0611522) gives
\(Q'_{(W^d)}(X;p,\zeta)=(-1)^{(d-1)W}(p_d\circ h_W)(X)\).
It identifies exact fused root blocks. It does not by itself turn the full finite-rank product trace into independent blocks, and no such factorization of the physical trace is assumed here.

## Remaining patch requirement

The signed center theorem (2), the complete product identity (11), and the multiplier tube bound (18) hold with explicit denominator dependence. None bounds the growing-degree biorthogonal diagonal entries of \(T_H\) in the moving Macdonald basis, nor the completed sum of those entries after the radial root zeros have been included. The exact activity estimate \(|H_m|\le(58/63)^m\) does not supply that matrix estimate by multiplying separate spectra.

Equations (20)–(24) locate the concrete limitation of a period-factor argument: degree-\(N^2\) physical rectangles enter at root order \(N/d\), and their rank suppression is only \(\exp[-O((N/d)\log(N/d))]\). A separate quadratic-scale bound or a signed resummation of the complete product is still needed. This statement does not claim that those rectangles produce positive pressure; the full trace can cancel and the physical source can suppress them.

Choosing a rank subsequence divisible by all \(1,\ldots,k\) makes every center of order at most \(k\) collapse to the rank-zero complete source factor, or to the vacuum in the product trace. It does not bound the moving radial and angular jets around those centers. Likewise, any change to a stronger scalar regulator must be used through the separately proved invariance of the **full** phase supremum; a fixed rational patch is not individually regulator invariant.

The useful next estimate is therefore a completed signed product bound on \(|x-\zeta|=O(N^{-2})\) or another explicitly stated arc scale, uniform in \(d\) and in every transverse phase. The present work establishes its exact center value and the sharp period scales that such a bound must retain. It does not re-prove the arithmetic cover, and it does not claim the requested rational-arc theorem.
