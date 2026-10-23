# Full antipodal normal pressure on the positive approach sheet

Date: 2026-10-23. On an explicit real parameter region, the complete closed physical period approaching an antipodal nome wall has the same quadratic-rank rate as its highest polygon coefficient. This holds at every polynomial normal scale, including \(h\asymp N^{-1}\), with no truncation in normal order or in the number of exposed roots. A parity decomposition and two exact finite-rank scalar partition functions give the upper bound; a positive two-cluster integral gives the lower bound.

The result concerns the entire closed component on its real approach sheet. It does not estimate the complex normal circle needed for the scalar residue, nor prevent cancellation in the residue's signed normal-derivative sum or in the surrounding Abel current. The exact full-residue representation is retained separately in [the cyclotomic residue transfer](double-scalar-cyclotomic-residue-transfer-30.md). The new deduction awaits independent review.

## Physical parameter region

Fix an integer \(a\ge1\) and real parameters satisfying

\[
0<p<1,\qquad u>1,\qquad q>0,\qquad
qu<p^{2a},\qquad (p+q)(u+1)<1.
\tag{1}
\]

Exclude the other simultaneous nome and flavor divisors. This is a nonempty region; for example \(p=1/5\), \(q=1/1000\), \(u=6/5\), \(a=1\) satisfy the strict inequalities. In particular \(p+q<1\), \(pu<1\), and \(u<p^{-1}\), so the gamma and theta expansions below use their actual indicated annuli.

Use the antipodal contact, with its original balancing relation,

\[
t=-rp^{-a},\qquad \lambda=-r,\qquad
h=1-r^2,\qquad w=pq/(tu),\qquad 0<r<1.
\tag{2}
\]

Only \(r\) varies. It is taken sufficiently close to one that the isolated physical factorization is valid:

\[
\mathfrak K(z;t,u)=U_r(z)Q_{-r}(z),\qquad
Q_{-r}(z)=\frac{(1-z)(1-z^{-1})}{(1+rz)(1+r/z)}.
\tag{3}
\]

The canceled factor \(U_r\) is the complete physical factor from [cyclotomic theta contact](double-scalar-cyclotomic-theta-current.md), not an auxiliary majorant. It is nonzero and holomorphic on one common annulus through \(r=1\). For real circle ratios, both \(\mathfrak K\) and \(Q_{-r}\) are positive away from their removable diagonal, so \(U_r\) has a real analytic logarithm there.

At even ranks \(N=2m\), let

\[
I_N(r)=\frac{\mathfrak c(r)^N}{N!}
\int_{\mathbb T^N}\prod_{i<j}U_r(z_i/z_j)Q_{-r}(z_i/z_j)\,d\mu(Z),
\qquad
J_N(r)=(1-r^2)^m I_N(r).
\tag{4}
\]

The Cartan factor \(\mathfrak c(r)\) is real and nonzero; its even power is positive. Thus these complete integrals are positive. Their physical source and Weyl normalization are exactly those of the closed contact current.

Let \(K_2\) be the full powered polygon kernel with nomes \(p^2,q^2\), flavors \(p^{-2a},u^2\), and define

\[
s_{\rm pol}=\frac14\log K_2(1)>0.
\tag{5}
\]

This is the already determined highest-coefficient pressure. If \(r_N\uparrow1\) and

\[
|\log(1-r_N)|=o(N),
\tag{6}
\]

then the complete normal period satisfies

\[
\boxed{
\lim_{\substack{N\to\infty\\2\mid N}}
\frac1{N^2}\log I_N(r_N)
=
\lim_{\substack{N\to\infty\\2\mid N}}
\frac1{N^2}\log J_N(r_N)
=s_{\rm pol}.
}
\tag{7}
\]

In particular this includes \(r_N=e^{-\sigma/N^\gamma}\) for every fixed \(\sigma,\gamma>0\). The case \(\gamma=1\) is an actual normal distance of order \(N^{-1}\); it is distinct from the gauge-pole regulator used in the finite-benchmark branch.

## Parity of the full regular source

Write the normally convergent Fourier expansion

\[
\log U_r(e^{i\phi})
=2c_0(r)+2\sum_{n\ge1}\frac{v_n(r)}n\cos(n\phi).
\tag{8}
\]

The coefficients are real. On a fixed interval \(r_0\le r\le1\), their common annular analyticity gives

\[
|v_n(r)|+|\partial_rv_n(r)|\le C\rho^n,
\qquad 0<\rho<1.
\tag{9}
\]

Define

\[
b_n=\frac{u^n-1}{1-q^n}
\sum_{j=1}^a\left(\frac{p^{jn}}{u^n}-\frac{q^n}{p^{jn}}\right)>0.
\tag{10}
\]

The positivity follows from \(qu<p^{2a}\). At the wall,

\[
c_0(1)=a\log u,\qquad v_{2k}(1)=b_{2k}.
\tag{11}
\]

For odd \(n\), set

\[
x=p^n,\quad y=q^n,\quad v=u^n,\quad
D=(1-x)(1-y),\quad C=x+y-xy,\quad B=1-x-y.
\]

The exact odd coefficient is

\[
\boxed{
v_n(1)-2
=\frac{2(v-1)}D\left(C-\frac Bv\right)-b_n<0
\qquad(n\text{ odd}).
}
\tag{12}
\]

To obtain (11)–(12), telescope the \(a\) powers of \(p\) in the physical gamma quotient. The finite theta quotient contributes constant \(2a\log u\) and coefficient \((-1)^nb_n\). For the remaining gamma quotient, the paired gamma coefficient at an inside radius \(s\) is

\[
\frac{s^n-(pq/s)^n}{(1-p^n)(1-q^n)}.
\tag{13}
\]

At the exterior radius \(1<s<p^{-1}\), shift once by \(p\) and invert the theta factor. Its coefficient becomes

\[
\frac{(p^n+q^n-(pq)^n)s^n+(1-p^n-q^n)s^{-n}}
{(1-p^n)(1-q^n)}.
\tag{14}
\]

Its angular constant is \(-2\log s\). The difference between the odd gamma coefficients at \(s=u\) and \(s=1\), with the two signs of the antipodal argument, is the first term on the right of (12). Dividing out \(Q_{-1}\) restores the displayed \(2\). The even gamma coefficients cancel. These operations use the full physical gamma quotient before taking the forced-contact limit.

The last inequality in (12) is elementary and uniform in mode. Condition (1) implies

\[
(pu)^n+(qu)^n+p^n+q^n
\le(p+q)(u+1)<1.
\tag{15}
\]

Hence \(Cv<(pu)^n+(qu)^n<B\), and the first term in (12) is negative. The theta term is negative as well. Thus the wall's entire odd sector has a strictly negative coefficient after the vector contribution is included.

For later use define the Haar-field coefficients

\[
f_n(r)=(-r)^n+v_n(r).
\tag{16}
\]

There is a fixed \(0\le c<1\), after increasing \(r_0<1\) if necessary, such that

\[
f_n(r)\le c r^n\qquad(n\text{ odd},\ r_0\le r<1).
\tag{17}
\]

Indeed, choose \(r_0>\rho\). By (9), all sufficiently high odd modes have
\(f_n(r)/r^n\le-1+C(\rho/r_0)^n\le0\). Only finitely many odd modes remain. At \(r=1\), equation (12) gives \(f_n(1)=v_n(1)-1<1\) for each of them. Continuity supplies one common \(c<1\).

For even modes put \(a_n(r)=\max(v_n(r),0)\). Then

\[
f_n(r)\le r^n+a_n(r),\qquad
\sum_{n\text{ even}}\frac{a_n(r)}n
=\sum_{n\text{ even}}\frac{b_n}n+O(1-r).
\tag{18}
\]

The second assertion follows from (9) and the Lipschitz property of the positive part. Combining (5), (8), and the exact identity \(U_1(z)U_1(-z)=K_2(z^2)\) gives

\[
c_0(r)+\sum_{n\text{ even}}\frac{a_n(r)}n
=s_{\rm pol}+O(1-r).
\tag{19}
\]

## Full-rank upper bound

Let \(p_n(U)=\operatorname{Tr}U^n\). Restoring the exact vector Haar measure in (4), including the diagonal subtraction, gives

\[
I_N(r)=\mathfrak c(r)^N
e^{c_0(r)N(N-1)-N\sum_{n\ge1}f_n(r)/n}
\int_{U(N)}\exp\!\left[
\sum_{n\ge1}\frac{f_n(r)}n|p_n(U)|^2\right]dU.
\tag{20}
\]

The scalar factor outside the Haar integral has logarithm \(c_0(r)N^2+O(N)\), uniformly as \(r\uparrow1\): the regular coefficients obey (9), while
\(\sum(-r)^n/n=-\log(1+r)\). The Cartan factor has a nonzero finite limit.

Use \(|p_n|\le N\) only for the attractive even excess in (18). The remaining field is bounded by

\[
f_n^{\rm ref}(r)
=\begin{cases}r^n,&n\text{ even},\\cr^n,&n\text{ odd},\end{cases}
=w_+r^n+w_-(-r)^n,
\qquad w_\pm=\frac{1\pm c}2.
\tag{21}
\]

Both weights are positive and sum to one. Hölder's inequality on the positive Haar measure therefore yields

\[
\begin{aligned}
\int_{U(N)}e^{\sum f_n|p_n|^2/n}dU
\le{}&
\exp\!\left[N^2\sum_{n\text{ even}}\frac{a_n(r)}n\right]\\
&\times Z_N(r)^{w_+}Z_N(-r)^{w_-},
\end{aligned}
\tag{22}
\]

where the full scalar Haar partition is exactly

\[
Z_N(z)=\int_{U(N)}e^{\sum_{n\ge1}z^n|p_n|^2/n}dU
=\sum_{\ell(\nu)\le N}z^{|\nu|}
=\prod_{j=1}^N(1-z^j)^{-1}.
\tag{23}
\]

The first equality with the partition sum follows from the ordinary Cauchy identity and Haar character orthogonality. It holds for every \(|z|<1\), including the real value \(-r\). Both integrands entering Hölder are positive there, even though the odd coefficients of the second are negative.

Every denominator in either finite product is at least \(1-r\) in absolute value. Consequently

\[
\boxed{
\log I_N(r)
\le s_{\rm pol}N^2+C(1-r)N^2+CN
+N\log\frac1{1-r}.
}
\tag{24}
\]

The finite-rank products are essential. Replacing them by an infinite Gaussian partition would give a cost of order \((1-r)^{-1}\) and would lose some of the normal scales allowed in (6).

## A full positive lower contribution

Write \(N=2m\), and restrict the first \(m\) labeled roots to an arc of half-width \(w\) about zero and the remaining \(m\) to an arc of the same width about \(\pi\). Use

\[
0<1-r\ll w\ll1.
\tag{25}
\]

On this entire product region, the complete regular physical source obeys

\[
N\log|\mathfrak c(r)|+
\sum_{i<j}\log U_r(z_i/z_j)
\ge s_{\rm pol}N^2-CN^2(w+1-r)-CN.
\tag{26}
\]

To see the leading constant, there are \(m(m-1)\) same-cluster pairs and \(m^2\) opposite-cluster pairs. Their limiting regular values give

\[
m^2\bigl[\log U_1(1)+\log U_1(-1)\bigr]
=m^2\log K_2(1)=s_{\rm pol}N^2.
\tag{27}
\]

The missing \(m\) same-cluster pairs and the Cartan factor cost \(O(N)\). Uniform regularity of \(U_r\) gives the remaining error in (26).

The singular reference factors cannot be estimated separately by their worst values. Let \(X,Y\) be independent uniforms on \([-w,w]\), and put \(D=X-Y\). The exact paired identity is

\[
\boxed{
\log Q_{-r}(e^{iD})+\log Q_{-r}(-e^{iD})
=-2\log r-\log\left(1+\frac{s_r^2}{\sin^2D}\right),
\qquad s_r=\frac{1-r^2}{2r}.
}
\tag{28}
\]

The density of \(D\) is bounded by \((2w)^{-1}\). For small \(w\), \(|\sin D|\ge c|D|\), and the elementary integral

\[
\int_{\mathbb R}\log(1+A^2/x^2)\,dx=2\pi A
\qquad(A>0)
\tag{29}
\]

therefore proves

\[
\mathbb E\log\left(1+\frac{s_r^2}{\sin^2D}\right)
\le C\frac{1-r}{w},\qquad
\bigl|\mathbb E\log Q_{-r}(e^{iD})\bigr|
\le C(1+|\log w|).
\tag{30}
\]

The expected logarithm of the entire reference product over these two independent clusters is

\[
m^2\mathbb E\bigl[\log Q_{-r}(e^{iD})+
\log Q_{-r}(-e^{iD})\bigr]
-m\mathbb E\log Q_{-r}(e^{iD}).
\tag{31}
\]

Equations (28)–(30) bound (31) below by
\(-CN^2(1-r)/w-CN(1+|\log w|)\). This retains the cancellation of the paired same-cluster and opposite-cluster logarithmic energies before estimation. All logarithmic singularities are integrable under the chosen product probability measure.

Jensen's inequality now supplies a lower bound for the full positive reference integral on that product region. Its normalized torus volume is \((w/\pi)^N\), and the original Weyl factor contributes \(-\log N!=O(-N\log N)\). Combining these facts with (26) gives

\[
\log I_N(r)
\ge s_{\rm pol}N^2
-CN^2\left(w+\frac{1-r}{w}+1-r\right)
-CN\bigl(1+\log N+|\log w|\bigr).
\tag{32}
\]

Choose \(w=\sqrt{1-r}\). Multiplication by \((1-r^2)^m\) changes the logarithm by only \(O(N(1+|\log(1-r)|))\). Thus

\[
\boxed{
\log J_N(r)
\ge s_{\rm pol}N^2-CN^2\sqrt{1-r}
-CN\bigl(1+\log N+|\log(1-r)|\bigr).
}
\tag{33}
\]

The same lower bound holds for \(I_N\), with an adjusted constant. Since \(0<1-r^2<1\), the upper bound (24) for \(I_N\) also bounds \(J_N\). Equations (24), (33), and (6) prove (7).

## What the normal-scale result settles

The complete physical period, including all normal defects and all gauge roots, is controlled at the positive normal scales in (6). For \(h\asymp N^{-1}\), this is a statement about the resummed normal function, not an inference from its highest coefficient or from a sublinear Taylor truncation. For normal points outside the first Taylor disk, the function is the same closed period continued along its positive approach sheet.

A determinant-one projection of this common-rotation-invariant integral, followed by its single finite nonzero abelian division, does not change the quadratic rate. The proof remains restricted to the real antipodal parameter region (1) and even ranks. It does not establish an original four-charge coefficient asymptotic.

The actual scalar residue is

\[
-\frac12[h^{m-1}]\frac{h^m\mathcal I_{2m}^{\rm cl}(h)}{1-h}.
\tag{34}
\]

Although (7) controls the full positive approach value, it supplies neither a uniform bound on a complete complex normal circle nor a sign for the normal coefficients in (34). Positivity of the gauge integral on one approach ray is insufficient for either conclusion. The full transfer formula in the companion note retains that unresolved signed operation exactly.
