# Uniform complete residue for wide Hong–Liu grids

Date: 2026-10-28. Tenth analytic batch. Status: complete regulated amplitude and a completed label-group cancellation for a growing Hong–Liu class, awaiting independent review. This helper implements the parent route's wide-grid construction. No full standard-sum or full-index dominance claim is made.

Let $L=\log4$, $N=mn$, and retain the physical balanced radii

\[
|x|=e^{-\delta},\qquad |u|=|v|=\frac14,
\qquad |p|=|q|=\frac14e^{-\delta/2},
\qquad xuv=p^2,\qquad p=q.
\tag{1}
\]

Uniformly over every allowed phase and every standard label with

\[
0<\delta\le\frac1{100},\qquad n\delta\le\frac L4,
\tag{2}
\]

the complete grouped residue has the amplitude (25) below. At $\delta_N=1/\log(N+e)$, the whole selected class, including all $r$ and every divisor of $N$ in (2), has zero quadratic absolute pressure. Every source mode, the full Jacobian, and the original SU normalization are included.

## Raw multiplier and normalization

Put

\[
a_2=p/u,\qquad a_3=p/v,\qquad x=a_2a_3,
\qquad \rho_a=e^{-\delta/2}.
\tag{3}
\]

Thus $|a_2|=|a_3|=\rho_a$. Theta quasiperiodicity turns the full physical pair multiplier into

\[
R(z)=
\frac{\theta_p(xz)\theta_p(z/a_2)\theta_p(z/a_3)}
{\theta_p(z/x)\theta_p(a_2z)\theta_p(a_3z)},
\qquad K(z)=z\partial_z\log R(z).
\tag{4}
\]

It obeys $R(z^{-1})=R(z)^{-1}$ and $R(1)=-1$. Define the raw Laplacian eigenvalue for a character $\chi$ of a standard subgroup $H$ by

\[
\Lambda_\chi=\sum_{h\in H}K(e^{2\pi ih})[1-\chi(h)^{-1}].
\tag{5}
\]

With the Mamroud Jacobian convention used in [the horizontal helper](supporting-standard-uniform.md), the exact conversion is

\[
H_N=(-1)^{N-1}N\prod_{\chi\ne1}\Lambda_\chi,
\qquad
\boxed{\mathcal B_H=(-1)^{N-1}
\frac{\mathcal I_1^{N-1}\mathcal W_H}
{\prod_{\chi\ne1}\Lambda_\chi}.}
\tag{6}
\]

The sign follows because $K=1-\mathcal F$ for that helper's theta kernel. Equivalently it can be absorbed by defining the Laplacian with $-K$. The center and Weyl multiplicity has already been included; no extra factor $N$ remains in the second formula.

## Character and theta strip

For $0\le j<m$, $0\le k<n$, write

\[
z_{j,k}=e^{2\pi ij/m}p^{k/n}e^{2\pi irk/(mn)},
\]
\[
\chi_{b,c}(j,k)
=\exp\left[2\pi i\left(\frac{bj}{m}
+\left(\frac cn+\frac{br}{mn}\right)k\right)\right].
\tag{7}
\]

Here $0\le b<m$, $0\le c<n$, and $0\le r<n$. The group relation is $n(\tau+r/m)/n=r/m$ modulo the original periods; hence the carry term in (7) is necessary.

Put $P_0=-\log|p|=L+\delta/2$ and

\[
\gamma=\frac{P_0}{n}-\delta\ge3\delta.
\tag{8}
\]

For every vertical difference $1\le k<n$, all six theta arguments in (4), with $z=p^{k/n}$ times a phase, lie strictly in the fundamental annulus $|p|<|z|<1$ after the indicated flavor shifts. Indeed the largest upward modulus shift is $x^{-1}$, of logarithm $\delta$, and both endpoint clearances are at least $P_0/n-\delta=\gamma$. Therefore the following strip expansions are exact convergent series; no crossing correction is omitted.

Define

\[
C_\ell=(1-a_2^\ell)(1-a_3^\ell),\qquad
A_\ell=C_\ell(1-x^{-\ell}),
\]
\[
B_\ell=1-C_\ell\frac{1-p^\ell/x^\ell}{1-p^\ell}.
\tag{9}
\]

For the horizontal layer,

\[
K(z)=1+\sum_{\ell\ge1}B_\ell(z^\ell+z^{-\ell}),\qquad |z|=1.
\tag{10}
\]

For a nonzero vertical layer in the annulus just described,

\[
K(z)=-\sum_{\ell\ge1}
\frac{A_\ell}{1-p^\ell}(z^\ell+p^\ell z^{-\ell}).
\tag{11}
\]

To verify these formulas, use

\[
z\partial_z\log\theta_p(z)
=-\sum_{\ell\ge1}\frac{z^\ell-(p/z)^\ell}{1-p^\ell}
\]

in its defining annulus. In (11) the coefficient is

\[
x^\ell+a_2^{-\ell}+a_3^{-\ell}-x^{-\ell}-a_2^\ell-a_3^\ell
=C_\ell(1-x^{-\ell}).
\]

On the horizontal layer, invert the arguments outside the annulus using theta inversion; its constant term is exactly one. This yields (10), including the winding term.

## Exact finite alias

For a positive integer $\ell$ and $d$ modulo $n$, put

\[
Z_{\ell,d}=p^{\ell/n}e^{-2\pi id/n},\qquad
F_{\ell,d}=C_\ell\frac{1-Z_{\ell,d}/x^\ell}{1-Z_{\ell,d}},
\qquad \Phi_{\ell,d}=1-F_{\ell,d}.
\tag{12}
\]

Let $\widehat K_{b,c}=\sum_{j,k}K(z_{j,k})\chi_{b,c}(j,k)^{-1}$. Fourier selection in the horizontal coordinate followed by the finite geometric sum over $k$ gives

\[
\boxed{
\begin{aligned}
\widehat K_{b,c}/m
={}&\sum_{h\ge0}\Phi_{b+hm,c-hr}
+\sum_{h\ge1}\Phi_{hm-b,-c-hr},&&1\le b<m,\\
\widehat K_{0,c}/m
={}&1+\sum_{h\ge1}
[\Phi_{hm,c-hr}+\Phi_{hm,-c-hr}].
\end{aligned}}
\tag{13}
\]

In particular

\[
\widehat K_{0,0}/m=1+2\sum_{h\ge1}\Phi_{hm,-hr},
\qquad
\Lambda_{b,c}=\widehat K_{0,0}-\widehat K_{b,c}.
\tag{14}
\]

For example, a positive horizontal harmonic $\ell=b+hm$ contributes the vertical factor $Z_{\ell,c-hr}^k$; the $r$ phase in the original grid cancels its character phase. Its complete vertical coefficient is

\[
B_\ell-\frac{A_\ell}{1-p^\ell}
\sum_{k=1}^{n-1}Z_{\ell,c-hr}^k
=1-C_\ell\frac{1-Z_{\ell,c-hr}/x^\ell}{1-Z_{\ell,c-hr}},
\]

because $Z_{\ell,d}^n=p^\ell$. Negative harmonics give the second alias in (13). This verifies the formula with the actual twisted group law.

## Nonzero horizontal character

Uniformly in $d$ and $\ell\ge1$, equations (2) and (8) give

\[
|F_{\ell,d}|\ge\frac12(1-\rho_a^\ell)^3
\ge\frac{\delta^3}{128},
\qquad
|\Phi_{\ell,d}|\le C\delta^{-1}\rho_a^\ell.
\tag{15}
\]

For the first inequality use $|Z_{\ell,d}/x^\ell|=e^{-\gamma\ell}\le e^{-3\delta\ell}$ and $|1-Z|\le2$. For the second, write $F-1=(C_\ell-1)+A_\ell Z/(1-Z)$ and use $1-|Z|\ge1-e^{-4\delta}\ge2\delta$.

Set

\[
\epsilon_m=\rho_a^m=e^{-m\delta/2}.
\]

The two closest aliases in (13) then yield

\[
\Lambda_{b,c}/m
=F_{b,c}F_{m-b,-c-r}+O(\delta^{-2}\epsilon_m),
\qquad 1\le b<m.
\tag{16}
\]

The product correction follows from
$F_b+F_{m-b}-1=F_bF_{m-b}-\Phi_b\Phi_{m-b}$. Dividing by (15) gives relative error $O(\delta^{-8}\epsilon_m)$ per mode. Thus, whenever $N\delta^{-8}\epsilon_m\to0$,

\[
\prod_{b=1}^{m-1}\prod_{c=0}^{n-1}\Lambda_{b,c}
=m^{N-n}\mathcal D_{\infty,n}
[1+O(N\delta^{-8}\epsilon_m)],
\tag{17}
\]
\[
\boxed{
\mathcal D_{\infty,n}
=\prod_{\ell\ge1}
\left[
\frac{(1-a_2^\ell)^n(1-a_3^\ell)^n
(1-(p/x^n)^\ell)}{1-p^\ell}
\right]^2.}
\tag{18}
\]

Indeed the second edge in (16) just permutes $b$ and $c$, and

\[
\prod_{c=0}^{n-1}F_{\ell,c}
=C_\ell^n\frac{1-(p/x^n)^\ell}{1-p^\ell}.
\]

The complete tail $\ell\ge m$ costs $O(n\delta^{-2}\epsilon_m)$ in its logarithm, which is included in (17).

## Vertical soft character

Define

\[
\varrho=e^{2\pi i(m\tau+r)/n},\qquad T=x^m.
\tag{19}
\]

For $1\le c<n$, the $b=0$ difference in (13) is exactly

\[
\boxed{
\Lambda_{0,c}
=2m\sum_{h,j\ge1}
(1-a_2^{hm})(1-a_3^{hm})(x^{-hm}-1)
(1-\cos(2\pi jc/n))\varrho^{hj}.}
\tag{20}
\]

All terms are retained. The leading $h=j=1$ term is

\[
2m\frac{\varrho}{T}(1-\cos(2\pi c/n))
[1+O(\epsilon_m)].
\]

This is a uniform relative estimate even for $c=1$. The inequality

\[
1-\cos(j\theta)\le j^2(1-\cos\theta)
\]

bounds the complete $j$ tail relative to the leading trigonometric factor. Moreover

\[
|\varrho/T|=e^{-m\gamma}\le\epsilon_m^6,
\qquad |\varrho|\le\epsilon_m^8,
\]

so the $h\ge2$ and $j\ge2$ sums are uniformly smaller. Consequently

\[
\boxed{
\prod_{c=1}^{n-1}\Lambda_{0,c}
=m^{n-1}n^2(\varrho/T)^{n-1}
[1+O(n\epsilon_m)].}
\tag{21}
\]

The exact product $\prod_{c=1}^{n-1}2(1-\cos(2\pi c/n))=n^2$ fixes its normalization and phase. When $n=1$, (21) means the empty product one.

Combining (17) and (21) proves eventual nonvanishing of every full Jacobian in this selected class, with the uniform determinant

\[
\prod_{\chi\ne1}\Lambda_\chi
=m^{N-1}n^2(\varrho/T)^{n-1}\mathcal D_{\infty,n}
[1+O(N\delta^{-8}\epsilon_m)].
\tag{22}
\]

## Complete gamma product

Let $P=p^m$, $U=u^m$, $V=v^m$, and let $W_{\rm eff}$ be the full pair kernel at $(P,T,U,V)$. Exact root-of-unity multiplication gives

\[
\boxed{
\mathcal I_1^{N-1}\mathcal W_H
=\frac{m^N}{\mathcal I_1}
(\mathcal I_1^{\rm eff})^N
\left[\prod_{0\le k<l<n}
W_{\rm eff}(\varrho^{k-l})\right]^m.}
\tag{23}
\]

No gamma factor has been dropped. Here $|a_2^m|=|a_3^m|=\epsilon_m$, $|T|=\epsilon_m^2$, and $|P|^{1/n}/|T|=e^{-m\gamma}$.

For $z=\varrho^k$, $1\le k<n$, theta inversion and $\Gamma_e(Pz;P,P)=\theta_P(z)\Gamma_e(z;P,P)$ give the exact factorization

\[
W_{\rm eff}(z)=\frac1T\frac{\theta_P(z)^2}{\theta_P(z/T)}
\Gamma_e(Tz;P,P)\Gamma_e(PT/z;P,P)
\prod_{w\in\{U,V\}}\Gamma_e(wz;P,P)\Gamma_e(w/z;P,P).
\]

Every gamma argument and its complementary argument $P^2/(\cdot)$ now has modulus $O(e^{-m\gamma})$, and the two theta arguments have the same uniform clearance. Their defining product series therefore prove

\[
W_{\rm eff}(\varrho^k)=T^{-1}[1+O(e^{-m\gamma})]
\]

uniformly in $k$, phase, and label. Also $\mathcal I_1^{\rm eff}=1+O(e^{-m\delta})$. Consequently (23) becomes

\[
\boxed{
\mathcal I_1^{N-1}\mathcal W_H
=\frac{m^N}{\mathcal I_1}
T^{-m n(n-1)/2}
[1+O(Nn e^{-m\gamma}+N e^{-m\delta})].}
\tag{24}
\]

The prefactor powers $m$ and $N$ are included in the errors.

## Completed residue and label group

Equations (6), (22), and (24) give the nonzero full amplitude

\[
\boxed{
\mathcal B_{m,n,r}
=(-1)^{N-1}\frac{m}{n^2\mathcal I_1\mathcal D_{\infty,n}}
T^{-m n(n-1)/2}(T/\varrho)^{n-1}
\left[1+O(N\delta^{-8}e^{-m\delta/2})\right].}
\tag{25}
\]

This formula is uniform in the whole class (2) whenever its stated error tends to zero. In particular it includes $n=1$ and agrees with the previously completed horizontal amplitude.

The leading factor has a controlled logarithm. Since

\[
|p/x^n|=e^{-P_0+n\delta}\le e^{-3L/4}<1,
\]

the same Euler-product estimate as in the horizontal helper gives

\[
|\log|\mathcal D_{\infty,n}||\le C+\frac{4\pi^2 n}{3\delta}.
\tag{26}
\]

The exact original abelian factor obeys (24)–(25) of that helper, uniformly in phase. The displayed powers in (25) then imply

\[
\boxed{
|\log|\mathcal B_{m,n,r}||
\le \frac{\delta N^2}{2}+CN+C\frac n\delta
+C\log(N+1)+C\log(1/\delta).}
\tag{27}
\]

At $\delta_N=1/\log(N+e)$, condition (2) gives $n\le L/(4\delta_N)$ and $m\ge4N\delta_N/L$. Thus the relative error in (25) is at most

\[
CN\delta_N^{-8}\exp[-2N\delta_N^2/L]\longrightarrow0.
\]

There are $O(\delta_N^{-2})$ selected labels, including every $r$ for every allowed divisor. Therefore

\[
\boxed{
\lim_{N\to\infty}\frac1{N^2}
\log\left(1+\sum_{\substack{mn=N,\ n\delta_N\le L/4\\0\le r<n}}
|\mathcal B_{m,n,r}|\right)=0.}
\tag{28}
\]

This completed class is exponentially smaller than the positive-rate basic supporting contribution. The estimate holds through all integer ranks.

There is also an exact leading cancellation inside each complete $r$ group. Every leading factor in (25) other than $\varrho^{-(n-1)}$ is independent of $r$, while

\[
\varrho^{-(n-1)}=
 e^{-2\pi im\tau(n-1)/n}e^{2\pi ir/n}.
\]

For $n>1$, summing over all $r$ therefore annihilates the full displayed leading amplitude. If $A_{m,n}$ denotes its value with that last phase removed, then

\[
\boxed{
\left|\sum_{r=0}^{n-1}\mathcal B_{m,n,r}\right|
\le Cn|A_{m,n}|N\delta^{-8}e^{-m\delta/2}.}
\tag{29}
\]

No lower bound for that signed group is asserted. Its cancellation and all omitted errors are part of the original standard-residue organization, rather than an incoherent numerator estimate.

## Scope

The selected region contains growing labels $m\ge cN/\log N$ and all corresponding twists $r$. It does not contain the basic label $(1,N,0)$ at large rank, and it leaves the mixed-grid region $n\delta_N>L/4$ uncontrolled. There, the common annular-strip argument in (11) no longer applies to every vertical difference, so the present alias proof cannot simply be extended without its crossing terms.

Equations (25)–(29) concern actual complete isolated standard residues. They do not include nonstandard or continuous Bethe currents, determine original-cycle incidence, or perform the independent spin-difference extraction away from $p=q$. No full-index entropy conclusion follows.
