# Exact zero pressure on a corner phase slice

The full signed Haar integral converges to a nonzero infinite-rank product on several physical phase families near the Macdonald corner. Besides the conjugate family in [ward-conjugate-ray.md](ward-conjugate-ray.md), these include an anti-conjugate tangential family, a family with one real electric fugacity and arbitrary phase in another, and a common cubic-root phase. These calculations prove zero scalar rank pressure on those families, but do not control the independent coefficient norm. The derivations below await independent review.

## Haar comparison

Use electric fugacities \(q,u,z\), angular fugacities \(s,h\), and physical balancing \(sh=quz\). Assume every fugacity has modulus strictly below one. Write

$$
K_m=\frac{(1-q^m)(1-u^m)(1-z^m)}{(1-s^m)(1-h^m)},
\qquad f_m=1-K_m.
\tag{1}
$$

If

$$
\operatorname{Re}K_m>0\qquad(m\ge1),
\tag{2}
$$

set \(\gamma_m=\max(\operatorname{Re}f_m,0)\). Strict fugacity radii give \(\sum_m|f_m|<\infty\); therefore \(0\le\gamma_m<1\) and \(\sum_m\gamma_m<\infty\). The exact index obeys

$$
\begin{aligned}
|I_N^U|
&\le\int_{U(N)}\exp\!\left[\sum_{m\ge1}\frac{\operatorname{Re}f_m}{m}|\operatorname{Tr}U^m|^2\right]dU\\
&\le\int_{U(N)}\exp\!\left[\sum_{m\ge1}\frac{\gamma_m}{m}|\operatorname{Tr}U^m|^2\right]dU\\
&\le\prod_{m\ge1}(1-\gamma_m)^{-1}<\infty.
\end{aligned}
\tag{3}
$$

The final bound is independent of \(N\). Indeed, expanding the nonnegative exponential gives \(\sum_\nu\gamma_\nu |p_\nu|^2/z_\nu\). The symmetric-group character expansion gives

$$
\int_{U(N)}|p_\nu|^2dU
=\sum_{\substack{\lambda\vdash|\nu|\\\ell(\lambda)\le N}}\chi^\lambda(\nu)^2
\le z_\nu,
$$

and summing \(\gamma_\nu\) over power partitions gives the product in (3). Monotone convergence justifies the nonnegative expansion. For \(SU(N)\), multiply (3) by the rank-independent factor \(\left|\exp(-\sum_mf_m/m)\right|\); the remaining adjoint integral is the same as the \(U(N)\) integral.

At each fixed strict-radius point satisfying (2), the same comparison holds in a sufficiently small open neighborhood: the finitely many low-mode inequalities are strict, while \(K_m\to1\) uniformly locally. This neighborhood may shrink as tangential radii tend to one.

## Nonzero infinite-rank limit

The strict condition (2) also controls cancellation. In fact,

$$
\boxed{\qquad
I_N^U\longrightarrow\prod_{m\ge1}K_m^{-1}
=\frac{(s;s)_\infty(h;h)_\infty}
{(q;q)_\infty(u;u)_\infty(z;z)_\infty}\ne0.
\qquad}
\tag{4}
$$

Here is a direct justification. The fixed finite family \((\operatorname{Tr}U^m/\sqrt m)_{m\le M}\) converges in distribution to independent standard complex Gaussian variables \((Z_m)_{m\le M}\). This follows from the exact stable Haar power-sum moments: each fixed mixed moment agrees with its Gaussian value once the rank exceeds its total degree, and the Gaussian law is moment-determinate. Furthermore,

$$
\sup_N\mathbb E\left|\sum_{m>M}\frac{f_m}{m}|\operatorname{Tr}U^m|^2\right|
\le\sum_{m>M}|f_m|\longrightarrow0,
$$

because \(\mathbb E|\operatorname{Tr}U^m|^2=\min(m,N)\). Thus the full exponent converges in distribution to \(\sum_mf_m|Z_m|^2\), whose series converges absolutely almost surely.

Since \(\gamma_m\to0\) and every \(\gamma_m<1\), choose \(p>1\) with \(p\sup_m\gamma_m<1\). The same Haar comparison gives

$$
\sup_N\mathbb E\left|\exp\!\left(\sum_m\frac{f_m}{m}|\operatorname{Tr}U^m|^2\right)\right|^p
\le\prod_m(1-p\gamma_m)^{-1}<\infty.
$$

Uniform integrability therefore permits passage to the Gaussian expectation, which is \(\prod_m(1-f_m)^{-1}\). The product converges and is nonzero because \(\sum_m|f_m|<\infty\) and \(\operatorname{Re}(1-f_m)>0\). This proves (4). Multiplication by \(\exp(-\sum_mf_m/m)\) gives the corresponding nonzero \(SU(N)\) limit. In particular, both groups satisfy \(N^{-2}\log|I_N|\to0\).

## Anti-conjugate family

Let \(0<s,h<1\), choose \(0<|q|<1\), and impose

$$
u=-\overline q,\qquad z=-\frac{sh}{|q|^2},\qquad sh<|q|^2.
\tag{5}
$$

For even \(m\), the tangential numerator is \(|1-q^m|^2>0\). For odd \(m\),

$$
\operatorname{Re}\bigl[(1-q^m)(1+\overline{q^m})\bigr]
=1-|q|^{2m}>0.
\tag{6}
$$

All other factors in \(K_m\) are positive real. Thus (2) holds. This includes the common fourth-root phase \(q=u=iR\), \(0<R<1\), but permits every phase of \(q\).

## One real electric fugacity

Let \(0<s,h<1\), \(u\in(-1,1)\setminus\{0\}\), \(0<|q|<1\), and

$$
z=\frac{sh}{qu},\qquad |z|<1.
\tag{7}
$$

For each mode, write

$$
u^m=\varepsilon v,\qquad
q^m=a e^{i\phi},\qquad
z^m=\varepsilon b e^{-i\phi},
\qquad \varepsilon\in\{-1,1\},\quad 0<a,b,v<1.
$$

Then

$$
\operatorname{Re}\bigl[(1-q^m)(1-z^m)\bigr]
=1+\varepsilon ab-(a+\varepsilon b)\cos\phi
\ge
\begin{cases}
(1-a)(1-b),&\varepsilon=1,\\
(1-\max(a,b))(1+\min(a,b)),&\varepsilon=-1.
\end{cases}
\tag{8}
$$

Both lower bounds are positive. Multiplication by \(1-u^m>0\) and division by the positive angular denominators prove (2). Thus the phase of \(q\) is arbitrary on this physical slice. Electric permutation gives the corresponding result whenever one of the three electric fugacities is real and the angular fugacities are positive real.

## Common cubic-root phase

Let \(\omega=e^{2\pi i/3}\), \(0<R<1\), \(0<s,h<1\), and

$$
q=u=R\omega,\qquad z=\frac{sh}{R^2}\omega,\qquad sh<R^2.
\tag{9}
$$

For \(3\mid m\), every factor of \(K_m\) is positive real. Otherwise set \(r=R^m\), \(a=(sh/R^2)^m\), and \(w=\omega^m\). Since \(\operatorname{Re}w=\operatorname{Re}w^2=-1/2\),

$$
\begin{aligned}
\operatorname{Re}\bigl[(1-rw)^2(1-aw)\bigr]
&=1+r-\frac{r^2}{2}+a\left(\frac12-r-r^2\right)\\
&=(1-a)\left(1+r-\frac{r^2}{2}\right)
+a\frac32(1-r^2)>0.
\end{aligned}
\tag{10}
$$

Hence (2) holds, as it does for the conjugate common phase \(\omega^2\). Together with real fugacities and (5), this treats every common root of order at most four.

The same elementary criterion fails near the unit circle for every primitive common root of order \(k\ge5\). At \(s=z=0\), \(h\in(0,1)\), choose a mode whose root phase is \(e^{2\pi i/k}\). As \(R\uparrow1\), its numerator has real part

$$
\operatorname{Re}(1-e^{2\pi i/k})^2
=2\cos(2\pi/k)\,[\cos(2\pi/k)-1]<0.
\tag{11}
$$

The sign persists at nearby strict radii and sufficiently small positive physical \(s,z\). It invalidates (2) there, but gives no lower bound for the signed integral: already the exact Macdonald slice has cancellation beyond the modulus of its integrand.

## Scope

Equations (3)–(10) concern the complete finite-rank index, rather than a selected saddle. They rule out these phase families as sources of positive scalar pressure arbitrarily close to the corner. Their phase constraints leave the independent multi-variable coefficient norm in [corner-threshold.md](corner-threshold.md) uncontrolled. The higher-root failure in (11) identifies where this particular Haar majorant stops; it is not evidence of a positive full-index pressure.
