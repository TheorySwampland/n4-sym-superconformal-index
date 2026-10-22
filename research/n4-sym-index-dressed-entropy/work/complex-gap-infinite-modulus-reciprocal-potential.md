# Reciprocal potential and uniform long-interval growth at infinite modulus

Date: 2026-10-22. An exact reciprocal and imaginary Jacobi transformation puts the long right interval at \(m\to\infty\) into a modified-Bessel problem with uniformly integrable remainder. The limiting potential has constant term \(1/4\), so the exact growing spectral parameter is

$$
p=\sqrt{\frac hm+\frac14}.
\tag{1}
$$

The endpoint indices remain \(1\) and \(0\). The unit-normalized endpoint Wronskian has relative error \(O(1/|p|)\), uniformly in large \(m\) and all sufficiently large \(p\) in a fixed right sector. No relation between \(|p|\) and \(\log|m|\) is imposed.

The length-independent modified-Bessel estimate is the proved input from [the long collision interval](complex-gap-uniform-long-interval-growth.md#length-independent-bessel-estimate). This note supplies the exact transformed potential and its uniform weighted norm. [The companion growth argument](complex-gap-infinite-modulus-uniform-growth.md) fixes the canonical determinant prefactor and applies the estimate to the target equations. These new derivations await independent review.

## Exact reciprocal equation

Use the elliptic parameter convention throughout. The canonical right scalar equation is

$$
-\phi_{tt}+V_m(t)\phi=h\phi,
\qquad
V_m(t)=\frac{1+2\operatorname{cn}(t\mid m)}{4\operatorname{sn}(t\mid m)^2}-\frac m4,
\tag{2}
$$

on the marked interval from \(0\) to \(2\mathsf K(m)\). Put

$$
n=\frac1m,\qquad \lambda=\frac hm,\qquad
\sigma=\operatorname{sgn}(\operatorname{Im}m),\qquad
w=\sqrt m\,t,\qquad v=-i\sigma w.
\tag{3}
$$

The square root of \(m\) is principal. The reciprocal Jacobi identities are

$$
\operatorname{sn}(t\mid m)=m^{-1/2}\operatorname{sn}(w\mid n),
\qquad
\operatorname{cn}(t\mid m)=\operatorname{dn}(w\mid n).
\tag{4}
$$

They are [DLMF 22.17.2–22.17.3](https://dlmf.nist.gov/22.17), expressed using the parameter rather than the modulus. Thus the intermediate potential is

$$
\frac{V_m(t)}m
=\frac{1+2\operatorname{dn}(w\mid n)}{4\operatorname{sn}(w\mid n)^2}-\frac14.
\tag{5}
$$

The imaginary Jacobi transformation gives

$$
\operatorname{sn}(iv\mid n)
=i\frac{\operatorname{sn}(v\mid1-n)}{\operatorname{cn}(v\mid1-n)},
\qquad
\operatorname{dn}(iv\mid n)
=\frac{\operatorname{dn}(v\mid1-n)}{\operatorname{cn}(v\mid1-n)}.
\tag{6}
$$

These are the [imaginary transformations in DLMF 22.6(iv)](https://dlmf.nist.gov/22.6#iv); parity gives the same resulting potential for \(w=-iv\). Equations (2)–(6) yield

$$
\boxed{
-F''+U_{n,1}(v)F=-\lambda F,
\qquad
U_{n,1}(v)=
\frac{1+2\operatorname{cn}(v\mid1-n)\operatorname{dn}(v\mid1-n)}{4\operatorname{sn}(v\mid1-n)^2}.}
\tag{7}
$$

Introduce the exact coefficient

$$
a_n(v)=\frac1{2\operatorname{sn}(v\mid1-n)}.
\tag{8}
$$

The two endpoint partners are

$$
U_{n,1}=a_n^2-a_n',\qquad
U_{n,0}=a_n^2+a_n'
=\frac{1-2\operatorname{cn}(v\mid1-n)\operatorname{dn}(v\mid1-n)}{4\operatorname{sn}(v\mid1-n)^2}.
\tag{9}
$$

Their singular coefficients at zero are respectively

$$
c_1=\frac34,\qquad c_0=-\frac14,
\qquad c_\nu=\nu^2-\frac14.
\tag{10}
$$

## Exact marked length

The reciprocal connection formula for the complete elliptic integral gives the long length

$$
\boxed{
\ell_\sigma(m)
=-2i\sigma\sqrt m\,\mathsf K(m)
=2\mathsf K(1-n)-2i\sigma\mathsf K(n).}
\tag{11}
$$

The formula uses the upper or lower continuation according to \(\sigma\); see [DLMF 19.7.3](https://dlmf.nist.gov/19.7.E3). In particular, if

$$
\Log(-m)=\Log m-i\sigma\pi,
\tag{12}
$$

then

$$
\ell_\sigma(m)
=\Log(-16m)+O\!\left(\frac{\log|m|}{|m|}\right).
\tag{13}
$$

Its real part tends to infinity, its imaginary part stays bounded, and its argument tends uniformly to zero on either principal half-plane, including approaches to the slit lips. The exponent below always uses the exact length (11), not the approximation (13).

Reflection about the endpoint exchanges the partners. The Jacobi period identities give

$$
\operatorname{sn}(\ell_\sigma-v\mid1-n)
=\operatorname{sn}(v\mid1-n),
\qquad
U_{n,1}(\ell_\sigma-v)=U_{n,0}(v).
\tag{14}
$$

Thus the left regular solution uses index \(1\), and the right regular solution, measured from the right endpoint, uses index \(0\). The latter is the branch without a logarithm.

## Paired partial fraction for the reciprocal coefficient

Set

$$
\alpha=\frac{\pi}{2\mathsf K(n)},\qquad
Z=\alpha\mathsf K(1-n),\qquad
Q=e^{-2Z},\qquad z=\alpha v.
\tag{15}
$$

Then the exact identity is

$$
\boxed{
b_n(z):=\frac{a_n(z/\alpha)}\alpha
=\frac12\coth z
+\frac12\sum_{j=1}^{\infty}(-1)^j
\left[\coth(z-2jZ)+\coth(z+2jZ)\right].}
\tag{16}
$$

The pairing in (16) is part of the definition of the series. Each pair tends to zero exponentially with \(j\), so it converges normally off its poles. Both sides have period \(i\pi\), change sign under translation by \(2Z\), and have poles at \(2jZ+ki\pi\), with residue \((-1)^j/2\). Their difference is an entire elliptic function, hence constant; the sign-changing translation makes that constant zero. The anti-period of the paired sum can also be obtained by reindexing symmetric finite sums: the two unmatched boundary terms have opposite limiting constants and cancel.

The half-interval endpoint is exactly

$$
z_*:=\frac{\alpha\ell_\sigma}{2}
=Z-\frac{i\sigma\pi}{2}.
\tag{17}
$$

It has the same real part as \(Z\). Moreover,

$$
\alpha=1+O(n),\qquad
Q=\frac n{16}(1+O(n\log n)).
\tag{18}
$$

On the straight segment from \(0\) to \(z_*\), write

$$
b_n(z)=\frac12\coth z+\varepsilon_n(z).
\tag{19}
$$

The paired coth expansion gives uniform bounds

$$
\varepsilon_n(z)=O(|Q|^2|z|)\quad(z\to0),
\tag{20}
$$
$$
|\varepsilon_n(z)|+|\varepsilon_n'(z)|
\le C|Q|^2e^{2\operatorname{Re}z}
\qquad(\operatorname{Re}z\ge1).
\tag{21}
$$

For example, each paired term can be expanded in \(e^{-4jrZ}\sinh(2rz)\), \(r\ge1\). The \(j=1\) scale is \(|Q|^2\), and on this half segment \(e^{2\operatorname{Re}z}\le |Q|^{-1}\). The derivative has the same bound. Oddness gives (20), including a derivative bound \(O(|Q|^2)\) on a fixed initial segment. No pole other than the initial one approaches this ray.

Since \((\tfrac12\coth z)^2=\tfrac14+\tfrac14\operatorname{csch}^2z\), the actual endpoint potentials have the exact decomposition

$$
\boxed{
U_{n,\nu}(v)
=\alpha^2\left[
\frac14+c_\nu\operatorname{csch}^2(\alpha v)
+E_{n,\nu}(\alpha v)
\right],
\qquad \nu=0,1.}
\tag{22}
$$

Here \(E_{n,1}=\coth z\,\varepsilon_n+\varepsilon_n^2-\varepsilon_n'\) and \(E_{n,0}\) has the opposite last sign. Near zero both errors are bounded by \(C|Q|^2\); beyond the initial segment,

$$
|E_{n,\nu}(z)|\le C|Q|^2e^{2\operatorname{Re}z}.
\tag{23}
$$

In particular the limiting potentials are

$$
U_{0,1}(v)=\frac14+\frac3{4\sinh^2v},
\qquad
U_{0,0}(v)=\frac14-\frac1{4\sinh^2v}.
\tag{24}
$$

## Uniform weighted norm

Let

$$
\theta=\arg\ell_\sigma,
\qquad H=\frac{|\ell_\sigma|}{2},
\qquad v=e^{i\theta}x,
\qquad 0<x<H.
\tag{25}
$$

Use the exact spectral shift (1), and define

$$
q_{n,\nu}(x)
=e^{2i\theta}\left[U_{n,\nu}(e^{i\theta}x)-\frac14\right]
-\frac{c_\nu}{x^2}.
\tag{26}
$$

After the endpoint phase normalization, the equation is

$$
f''-\left[(pe^{i\theta})^2+\frac{c_\nu}{x^2}\right]f
=q_{n,\nu}(x)f.
\tag{27}
$$

There is one constant \(M\) such that

$$
\boxed{
\int_0^H\chi_\nu(x)|q_{n,\nu}(x)|\,dx\le M,
\qquad
\chi_1=1,\quad \chi_0(x)=1+\log(1+1/x),}
\tag{28}
$$

uniformly as \(n\to0\) on the stated branches.

To prove this, put \(\beta=\alpha e^{i\theta}\). Substitution of (22) into (26) separates the remainder into three terms:

$$
\begin{aligned}
q_{n,\nu}(x)
={}&c_\nu\left[
\beta^2\operatorname{csch}^2(\beta x)-\frac1{x^2}
\right]\\
&+e^{2i\theta}\frac{\alpha^2-1}{4}
+e^{2i\theta}\alpha^2E_{n,\nu}(\beta x).
\end{aligned}
\tag{29}
$$

The first term is bounded near zero and is \(O(x^{-2}+e^{-cx})\) for \(x\ge1\), uniformly because \(\beta\to1\). Its weighted integral is therefore bounded. The constant term contributes at most

$$
C|n|\int_0^H\chi_\nu(x)\,dx
=O\!\left(|n|\log(1/|n|)\right).
\tag{30}
$$

For the image term, (23) and \(\operatorname{Re}(\beta H)=\operatorname{Re}Z\) give

$$
\int_0^H\chi_\nu(x)|E_{n,\nu}(\beta x)|\,dx
\le C|Q|^2\left(1+e^{2\operatorname{Re}Z}\right)
\le C|Q|=O(|n|).
\tag{31}
$$

The critical logarithm is integrable on the initial segment and bounded on its complement. Equations (29)–(31) prove (28). In particular the constant shift induced by \(\alpha\ne1\) is harmless after integration; it is not multiplied by an unbounded spectral parameter.

## Uniform endpoint wave

Let \(F_1\) and \(F_0\) be the exact normalized solutions of the two partner equations, with

$$
F_1(v)\sim v^{3/2},\qquad
F_0(v)\sim v^{1/2}
\quad(v\to0),
\tag{32}
$$

and no logarithm in the second condition. There are constants \(M_0,P_0,C>0\) such that, for \(|m|\ge M_0\), \(|p|\ge P_0\), and \(|\arg p|\le\pi/8\),

$$
\begin{aligned}
F_1(\ell_\sigma/2)
&=\sqrt{\frac2\pi}\,p^{-3/2}e^{p\ell_\sigma/2}
\left(1+O(|p|^{-1})\right),\\
F_1'(\ell_\sigma/2)
&=\sqrt{\frac2\pi}\,p^{-1/2}e^{p\ell_\sigma/2}
\left(1+O(|p|^{-1})\right),\\
F_0(\ell_\sigma/2)
&=\frac1{\sqrt{2\pi}}p^{-1/2}e^{p\ell_\sigma/2}
\left(1+O(|p|^{-1})\right),\\
F_0'(\ell_\sigma/2)
&=\frac1{\sqrt{2\pi}}p^{1/2}e^{p\ell_\sigma/2}
\left(1+O(|p|^{-1})\right).
\end{aligned}
\tag{33}
$$

All errors have a common bound \(C/|p|\), independent of \(m\). Indeed, \(H\to\infty\), \(\theta\to0\), and the spectral value \(pe^{i\theta}\) lies in \(|\arg(pe^{i\theta})|\le\pi/4\) after increasing \(M_0\). The weighted norm (28) is exactly the hypothesis of the length-independent modified-Bessel lemma. Undoing the rotation cancels the endpoint phases, leaving the powers of \(p\) displayed in (33).

Reflection (14) identifies the global right solution as \(F_0(\ell_\sigma-v)\). With \(W(f,g)=fg'-f'g\), its unit-normalized endpoint Wronskian is consequently

$$
\boxed{
W_v\left(F_1(v),F_0(\ell_\sigma-v)\right)
=-\frac2{\pi p}e^{p\ell_\sigma}
\left(1+O(|p|^{-1})\right).}
\tag{34}
$$

This estimate covers all large \(|h/m|\) whose exact square root \(p\) lies in the indicated right sector. The separate short-pair target equation supplies that sector in the application. Neither \(p\) nor \(\ell_\sigma\) may be replaced by a leading approximation in the exponent without a further scale restriction: even \((p-\sqrt{h/m})\ell_\sigma\) need not be small when the two parameters diverge independently.

The companion note converts (34) to the canonical \(R=D_{\rm r}\) using the exact endpoint normalization. No compact-\(\nu\) hypergeometric remainder from the previous finite-\(h/m\) analysis is used here.
