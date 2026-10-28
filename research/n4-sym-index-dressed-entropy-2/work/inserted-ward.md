# Uniform inserted trace on the real scalar axis

Date: 2026-10-28. Status: complete analytic bound and insertion identity; the original entropy proposition remains unresolved. The entry was read in full. No numerical test or independent review was performed.

## Result

Let \(0<t<\sqrt2-1\), let \(-1<x<1\) be real, and impose the full transverse phase torus

\[
|u|=|v|=|p|=t,\qquad q=xuv/p.
\tag{1}
\]

Every normalized adjoint-inserted head integral from [the signed-tail reduction](signed-remainder.md), with arbitrary cutoff \(M\) and arbitrary insertion partition \(\lambda\), satisfies

\[
\boxed{
|D_N(x)\mathcal W_{N,M,\lambda}(x,u,v,p)|\le C_t,
\qquad D_N(x)=\prod_{j=2}^N(1-x^j),
}
\tag{2}
\]

where \(C_t\) is finite and independent of rank, cutoff, partition, scalar radius, and all three transverse phases. In particular, at \(x=-e^{-\tau/N^2}\), the entire inserted family has upper logarithmic rate at most zero. The same estimate allows the full source in place of its head.

The new point is the full transverse torus. The proof uses \([\operatorname{Re}h_m]_+<1\), rather than \(|h_m|<1\), and establishes the needed real-part condition directly from the physical balance relation. At \(t=2/5\), the explicit uniform inequality \(\operatorname{Re}(1-h_m)\ge1/200\) is sufficient.

An exact derivative identity and a positive compression map organize the insertion family. They keep its singlet subtraction and factorial structure. Their positivity applies on the real scalar axis; no nonreal positive metric is assumed.

## Physical activity

Write

\[
g_m=(1-x^m)h_m,
\qquad
h_m=1-K_m,
\qquad
K_m=\frac{(1-u^m)(1-v^m)}{(1-p^m)(1-q^m)}.
\tag{3}
\]

The exact scalar and head exponents are those in the signed-tail note:

\[
S_N=\sum_{m\ge1}\frac{x^m}{m}\chi_m,
\qquad H_{N,M}=\sum_{m<M}\frac{g_m}{m}\chi_m,
\qquad \chi_m=|\operatorname{Tr}U^m|^2-1.
\]

For \(n=N^2\), the normalized insertion is

\[
A_{N,\lambda}(U)
=\prod_m\left(\frac{\chi_m(U)}{n-1}\right)^{\nu_m},
\qquad
\mathcal W_{N,M,\lambda}
=\int_{SU(N)}dU\,e^{S_N+H_{N,M}}A_{N,\lambda}.
\tag{4}
\]

The entire \(-1\) in \(\chi_m\) is retained.

## Uniform real-part inequality

For one mode, set

\[
s=t^m,\quad U=u^m,\quad V=v^m,\quad P=p^m,
\quad x^m=\sigma R,\quad 0\le R\le1,\quad\sigma\in\{1,-1\}.
\]

Then \(|U|=|V|=|P|=s\), \(Q=q^m=\sigma RUV/P\), and

\[
\operatorname{Re}K_m
=\frac{F_R}{|(1-P)(1-Q)|^2},
\qquad
F_R=\operatorname{Re}\left[(1-U)(1-V)
\overline{(1-P)(1-\sigma RUV/P)}\right].
\tag{5}
\]

For fixed \(U,V,P\) and sign \(\sigma\), the real polynomial \(F_R\) is affine in \(R\). It therefore suffices to bound its two endpoints.

At \(R=0\), every factor \(1-Z\), with \(|Z|=s\), has argument in \([-\arcsin s,\arcsin s]\) and modulus at least \(1-s\). Consequently, for \(s<1/2\),

\[
F_0\ge e_0(s):=(1-s)^3\cos(3\arcsin s)
=(1-s)^3\sqrt{1-s^2}(1-4s^2)>0.
\tag{6}
\]

For the positive endpoint \(\sigma=1,R=1\), write

\[
U=we^{ia},\quad V=we^{-ia},\quad
P=we^{ib},\quad Q=we^{-ib},\quad |w|=s.
\]

With \(A=\cos a\), \(B=\cos b\), the numerator and denominator are

\[
1-2Aw+w^2,\qquad 1-2Bw+w^2.
\]

Their cleared real product is bilinear in \(A,B\in[-1,1]\), so its minimum occurs at a corner of that square. Equal corners give \(|1\mp w|^4\ge(1-s)^4\); opposite corners give

\[
(1-s^2)^2-4(\operatorname{Im}w)^2
\ge1-6s^2+s^4.
\]

Thus

\[
F_1\ge e_+(s):=
\min\{(1-s)^4,\ 1-6s^2+s^4\}
\qquad(\sigma=1).
\tag{7}
\]

For the negative endpoint \(\sigma=-1,R=1\), instead write

\[
P=iwe^{ib},\qquad Q=iwe^{-ib}.
\]

Its denominator is \(1-2iBw-w^2\). Direct multiplication gives

\[
F_1=(1-s^2)
\{1+s^2-2A\operatorname{Re}w+2B\operatorname{Im}w\}.
\]

Since \(|\operatorname{Re}w|+|\operatorname{Im}w|\le\sqrt2s\),

\[
F_1\ge e_-(s):=
(1-s^2)(1+s^2-2\sqrt2s)
\qquad(\sigma=-1).
\tag{8}
\]

All three functions \(e_0,e_+,e_-\) are positive for \(0\le s<\sqrt2-1\) and decrease on this interval. For \(e_-\), each displayed positive factor decreases; the other cases follow directly from their formulas. Define

\[
c_t=\frac{\min\{e_0(t),e_+(t),e_-(t)\}}{(1+t)^4}>0.
\tag{9}
\]

Affine interpolation in \(R\), together with \(|(1-P)(1-Q)|^2\le(1+t)^4\), now proves

\[
\boxed{
\operatorname{Re}K_m\ge c_t,
\qquad
\operatorname{Re}h_m\le1-c_t,
}
\tag{10}
\]

uniformly over every mode, every real scalar \(-1<x<1\), and the complete transverse torus (1). The relation between \(q\) and the other fugacities was used at both endpoints; independent choices of the four transverse phases would not give the same assertion.

At \(t=2/5\), a convenient rational lower bound is

\[
\boxed{\operatorname{Re}K_m\ge\frac1{200}.}
\tag{11}
\]

To check it without decimal arithmetic, the three numerators in (9) satisfy

\[
e_0(2/5)=\frac{243\sqrt{21}}{15625},
\quad e_+(2/5)=\frac{41}{625},
\quad e_-(2/5)=\frac{21(29-20\sqrt2)}{625}.
\]

Use \(\sqrt{21}>4\), \(\sqrt2<99/70\), and \((1+2/5)^4=2401/625\). Each numerator exceeds \((2401/625)/200\). These rational inequalities suffice for (11).

## Contraction with the real activity

The complete activity has the summable bound

\[
|h_m|\le b_m(t):=\frac{6t^m}{(1-t^m)^2}.
\]

Set

\[
\bar a_m(t)=\min\{1-c_t,b_m(t)\}.
\tag{12}
\]

Then \([\operatorname{Re}h_m]_+\le\bar a_m<1\), \(\sup_m\bar a_m\le1-c_t\), and \(\sum_m\bar a_m<\infty\). In (11), one may simply use \(c_t=1/200\) in this definition.

For real \(-1<x<1\), the scalar unitary measure

\[
d\mu_x(U)
=\exp\left(\sum_{m\ge1}\frac{x^m}{m}
|\operatorname{Tr}U^m|^2\right)dU
\tag{13}
\]

is positive, and every \(1-x^m\) is positive. Separating the SU singlet factor gives

\[
D_N\mathcal W_{N,M,\lambda}
=(x;x)_N e^{-G_{<M}}
\int d\mu_x(U)
\exp\left(\sum_{m<M}\frac{(1-x^m)h_m}{m}
|\operatorname{Tr}U^m|^2\right)A_{N,\lambda}(U),
\]

where \(G_{<M}=\sum_{m<M}(1-x^m)h_m/m\). Taking the modulus here and using \(|A_{N,\lambda}|\le1\) yields a positive-activity integral with activity \(a_m=[\operatorname{Re}h_m]_+\) for \(m<M\), and zero activity otherwise.

The Hall–Littlewood norm identity and the real-scalar operator bound in [extensive-trace.md, equations (19), (21), and (34)](extensive-trace.md) give

\[
(x;x)_N\int d\mu_x\,
\exp\left(\sum_m\frac{(1-x^m)a_m}{m}
|\operatorname{Tr}U^m|^2\right)
=\operatorname{Tr}(C_N(x)T_a)
\le2\prod_m(1-a_m)^{-1}.
\tag{14}
\]

This trace converges absolutely because \(0\le a_m\le\bar a_m<1\). The constant two covers both real signs of \(x\); on the positive interval it can be replaced by one.

Finally, \(-\operatorname{Re}G_{<M}\le2\sum_m b_m/m\), and hence (2) holds with the explicit finite constant

\[
\boxed{
C_t=2\exp\left(2\sum_{m\ge1}\frac{b_m(t)}m\right)
\prod_{m\ge1}(1-\bar a_m(t))^{-1}.
}
\tag{15}
\]

This is uniform even for insertion partitions of unbounded size. In particular there is no factorial, degree, or length loss for the family needed in the signed-tail reduction. At \(x=-e^{-\tau/N^2}\), the established bound \(|D_N(x)|^{-1}=\exp[O_\tau(N\log N)]\) makes the pressure consequence immediate.

The proof uses a positive scalar reference and a convergent positive activity trace on a precisely proved physical phase domain. It makes no general comparison between an inserted signed integral and the uninserted signed integral. The resulting estimate is nevertheless an upper bound on the actual complete inserted integral, with the original three transverse phase integrations still available.

## Exact insertion algebra

It is useful to separate the formal activity variables \(h_m\) temporarily from their physical substitution. Define

\[
F_N(h;x)=D_N(x)I_N(h;x)
=e^{-\sum_m(1-x^m)h_m/m}\operatorname{Tr}(C_N(x)T_h).
\]

Coefficientwise differentiation gives the exact identity

\[
\boxed{
D_N\mathcal W_{N,M,\lambda}
=\left.
\prod_m\left[
\frac{m}{(n-1)(1-x^m)}\partial_{h_m}
\right]^{\nu_m}F_N(h;x)
\right|_{h_m=h_m^{\rm phys}\ (m<M),\ h_m=0\ (m\ge M)}.
}
\tag{16}
\]

The singlet exponential in \(F_N\) makes the inserted observable \(|\operatorname{Tr}U^m|^2-1\), rather than \(|\operatorname{Tr}U^m|^2\). Applying absolute bounds separately to the derivatives in (16) can lose large factorials; (15) bounds the completed derivative instead.

There is also a positive compression representation on the real scalar axis. Let \(\mathcal H_x\) be the Hall–Littlewood Hilbert space used in the preceding note, and let \(B_N\) be its finite-rank evaluation map into \(L^2(d\mu_x)\), scaled by \((x;x)_N^{1/2}\). The finite-rank norm identity is

\[
B_N^*B_N=C_N(x),\qquad \|C_N(x)\|\le2.
\tag{17}
\]

For any bounded real, center-invariant insertion \(A\), define

\[
C_N^A=B_N^*M_A B_N.
\tag{18}
\]

This preserves homogeneous symmetric-function degree and gives the exact inserted trace

\[
D_N\mathcal W^A=e^{-G_{<M}}\operatorname{Tr}(C_N^A T_{h,<M})
\tag{19}
\]

where the occupation series converges absolutely, and elsewhere as its physical analytic continuation when available. For \(-1\le A\le1\),

\[
-C_N\le C_N^A\le C_N,
\qquad \|C_N^A\|\le2.
\tag{20}
\]

For a nonempty normalized adjoint partition the stronger pointwise range \(-1/(n-1)\le A_{N,\lambda}\le1\) follows because a negative product contains at least one factor of modulus at most \(1/(n-1)\). Thus

\[
-\frac1{n-1}C_N\le C_N^{A_{N,\lambda}}\le C_N.
\tag{21}
\]

Define the positive insertion

\[
Z_{N,\lambda}(U)
=\prod_m\left(\frac{|\operatorname{Tr}U^m|^2}{n}\right)^{\nu_m}.
\]

A telescoping product estimate gives

\[
\|A_{N,\lambda}-Z_{N,\lambda}\|_\infty
\le\frac{\ell(\lambda)}{n-1},
\quad
0\le C_N^{Z_{N,\lambda}}\le C_N,
\quad
\|C_N^{A_{N,\lambda}}-C_N^{Z_{N,\lambda}}\|
\le\frac{2\ell(\lambda)}{n-1}.
\tag{22}
\]

For \(\ell(\lambda)=O(n/\log N)\), this is a vanishing operator-norm difference. It is not an automatic pressure comparison for arbitrary signed traces: outside a trace-class activity domain, or after macroscopic charge extraction, a separate trace bound is required. The physical contraction (14) is one such bound on the domain proved above.

## Limitation and use

The radius threshold is natural for this particular real-part criterion. At the negative endpoint, choose

\[
u=v=t e^{i\pi/4},\qquad p=q=t e^{-i\pi/4},\qquad x=-1.
\]

The cleared real part in (8) equals \(e_-(t)\), which is negative for \(\sqrt2-1<t<1\). The same failure persists for \(x=-r\) with \(r<1\) sufficiently close to one and \(q=-ruv/p\). Thus (10) cannot hold on every larger transverse torus by the same criterion. This does not decide the signed pressure there.

Equation (2) is established only at real scalar phase. Extending it to a nonreal scalar region requires analytic propagation or a separate contour estimate. Its full transverse phase coverage permits such an extension to be used in the original four-charge Cauchy or Gaussian integral; the earlier small transverse polydisk alone did not provide that coverage. No lower bound on the retained signed assembly, or entropy equality, follows from the present note.
