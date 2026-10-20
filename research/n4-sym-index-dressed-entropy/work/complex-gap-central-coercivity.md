# Central-circle coercivity excludes a first-strip soft gap

Date: 2026-10-20. The right-pair analytic matching condition and the required central monodromy are incompatible throughout the marked domain \(0<|q|<1\), \(-\pi<\arg q<\pi\). The proof combines the [right-pair spectral sector](complex-gap-elliptic-boundary-spectrum.md#complex-sector) with a coercive energy identity on a circle surrounding the central pair. It excludes the necessary soft connection, without an inverse-moment reconstruction or a numerical zero search. The derivation is complete within the stated regularity and marking assumptions and awaits independent review.

## Statement and domain

Consider the [soft-gap connection](complex-gap-soft-matching.md#marked-domain-and-connection)

$$
\frac{d\phi}{du}
=
\begin{pmatrix}
0&F_1(u)\\
hF_2(u)&0
\end{pmatrix}\phi,
\qquad
F_1(u)=\frac{1+q}{(u-1)(u+q)},
\quad
F_2(u)=\frac{1+q}{(u-q)(u+1)}.
\tag{1}
$$

Here

$$
q=e^{-\pi a},\qquad
h=g^2,\qquad
\mathcal Q=\{0<|q|<1,\ -\pi<\arg q<\pi\}.
\tag{2}
$$

The pole marking is continued from \((-1,-q,q,1)\) at positive real \(q\). The canonical determinant \(D_{\rm r}(q,h)=0\) means that a nonzero solution is analytic at both \(u=q\) and \(u=1\). Let \(M_{\rm c}\) denote the monodromy around the central poles \(-q,q\).

**Proposition.** For every \(q\in\mathcal Q\), if \(D_{\rm r}(q,h)=0\), then \(M_{\rm c}\) has no eigenvalue of modulus one. In particular,

$$
\operatorname{tr}M_{\rm c}\notin[-2,2].
\tag{3}
$$

The soft moment curve requires \(\operatorname{tr}M_{\rm c}=1\), so the two [modular matching equations](complex-gap-soft-matching.md#modular-matching) have no simultaneous solution in this domain.

In terms of the original gap, the result excludes regular straight-gap soft solutions with

$$
\operatorname{Re}a>0,\qquad |\operatorname{Im}a|<1,
\tag{4}
$$

whenever the nondegenerate soft connection is necessary. The lines \(|\operatorname{Im}a|=1\), higher collision strips, Fredholm poles, and degenerate configurations not covered by that construction are outside the proposition.

## Bridge from the moment problem

This application is a necessary-condition argument for the regular, mass-normalized finite-arc moment problem. Suppose, for contradiction, that its soft-endpoint function \(\mathcal S(a)\) vanishes at a regular point in (4). The [exact shape and Wronskian identities](complex-gap-wronskian-equation.md) then give, for the three-component moment curve \(X(s)\),

$$
Q(X)=\mathcal C,\qquad Q(X')=M^2,\qquad
M=-\frac{16}{\pi},
$$
$$
\mathscr D(s)^2
=4M^6\frac{\cosh(\pi s)+1}
{\cosh(\pi s)-\cosh(\pi a)}.
\tag{B1}
$$

Here \(Q\) is the fixed nondegenerate quadratic form on the moment space and \(\mathscr D=\det[X,X',X'']\). Regularity makes \(\mathcal C\) finite. The Gram determinant identity rules out \(\mathcal C=0\): that value forces \(\Xi=\nu=-1\), whereas softness gives \(\Xi=\nu=\cosh(\pi a)\). Equality \(\cosh(\pi a)=-1\) cannot occur in (4).

Consequently

$$
\omega^2=\frac{M^2}{\mathcal C}\ne0,\qquad
g=\frac{\omega}{\pi}\ne0,\qquad
h=\frac{M^2}{\pi^2\mathcal C}\ne0.
\tag{B2}
$$

The orthonormal frame formed from \(X/\sqrt{\mathcal C}\), \(X'/\sqrt{M^2}\), and their normal has constant speed \(\omega\). The Wronskian in (B1) fixes its curvature. Its spin lift, on the endpoint double cover

$$
z=e^{\pi s}
=\frac{q^{-1}u^2-q}{u^2-1},
\tag{B3}
$$

is exactly the [four-cusp system](complex-gap-soft-fuchsian.md#endpoint-cover) with off-diagonal entries \(gF_1,gF_2\). The constant gauge \(\phi=(\psi_1,g\psi_2)^{\mathsf T}\) gives (1). The endpoint preimages \(u=0,\infty\) are ordinary points; the only poles are \(-1,-q,q,1\), with nonzero nilpotent residues and local trace \(+2\).

The original moment jumps and translations fix the [pulled-back modular marking](complex-gap-soft-character.md#marking-of-the-covering):

$$
(M_{-1},M_{-q},M_q,M_1)
\sim(L^{-1},L,T,T^{-1}),
$$
$$
T=\begin{pmatrix}1&1\\0&1\end{pmatrix},
\qquad
L=\begin{pmatrix}1&0\\-1&1\end{pmatrix}.
\tag{B4}
$$

The local trace signs fix the spin lift. The right pair in (B4) is inverse, so its canonical analytic eigenvectors are dependent and \(D_{\rm r}=0\). The central product has trace one. These are necessary conditions on the same connection, with the same continued paths, and the proposition proves they are incompatible.

The marking starts at a positive real gap and continues within the simply connected domain (4). Its exponential parameter is exactly \(\mathcal Q\); translating \(a\) by a logarithmic period is not part of this identification. Isolated Fredholm poles can be avoided in continuing the moment identities, but they are excluded as candidate regular solutions. No inverse-moment reconstruction is assumed: it is the hypothetical existing moment curve that supplies the frame and the necessary connection.

## Input from the right pair

Set

$$
k=\frac{1-q}{1+q},\qquad
b=\frac{2\sqrt q}{1+q},\qquad
m=k^2,\qquad b^2=1-m.
\tag{5}
$$

The square root is principal. The [fixed-interval energy identity](complex-gap-elliptic-boundary-spectrum.md#complex-sector), with its spectral parameter \(\Lambda=h\), implies the following necessary condition for \(D_{\rm r}=0\):

$$
\begin{cases}
0<\arg h<\arg b^2,&\operatorname{Im}q>0,\\
h>0,&0<q<1,\\
\arg b^2<\arg h<0,&\operatorname{Im}q<0.
\end{cases}
\tag{6}
$$

All arguments in (6) are principal. In particular, \(h\ne0\). The sector restriction holds for every right-pair eigenvalue and does not assume continuation along one chosen eigenvalue branch.

The case \(h=0\) is excluded even without the moment bridge: the canonical right-pair determinant is \(D_{\rm r}(q,0)=-1\), so it cannot satisfy the analytic-pair condition.

For completeness, the energy identity and its domain can be stated directly. With a real parameter \(r\in[0,1]\), use

$$
D(r;m)=\sqrt{1-4mr(1-r)},\qquad
u(r)=\frac{(1-q)(2r-1)+(1+q)D(r;m)}2,
\tag{R1}
$$

where the square root has positive real part and \(D(0;m)=D(1;m)=1\). For \(q\in\mathcal Q\), one has \(\operatorname{Re}k>0\) and \(\operatorname{Im}k=-2\operatorname{Im}q/|1+q|^2\). Thus nonreal \(q\) gives nonreal \(m\), while \(0<q<1\) gives \(0<m<1\); in either case \(m\notin[1,\infty)\). Hence \(D\) never vanishes on the interval. The path has endpoints \(q,1\), avoids all four poles in its interior, and has the same continued marking as the segment from \(q\) to \(1\). These properties hold at positive real \(q\) and continue without a pole crossing throughout \(\mathcal Q\).

The first component \(y\) of a nonzero analytic-pair solution satisfies

$$
-\frac{d}{dr}\bigl[(1-r)D(r;m)y'(r)\bigr]
=h\,\frac{y(r)}{rD(r;m)},
\tag{R2}
$$

with \(y=O(r)\) at zero and \(y,y'\) bounded at one. Multiplication by \(\overline y\) gives

$$
\int_0^1(1-r)D|y'|^2\,dr
=h\int_0^1\frac{|y|^2}{rD}\,dr.
\tag{R3}
$$

Both integrals converge. The boundary term vanishes at zero because \(y=O(r)\), and at one because of the factor \(1-r\). The analytic-pair solution is nonzero, so neither \(y\) nor \(y'\) vanishes identically.

For \(\operatorname{Im}q>0\), one has \(\operatorname{Im}m<0\) and \(0<\gamma=\arg(1-m)<\pi\). The coefficient \(D\) has argument between \(0\) and \(\gamma/2\), and its reciprocal has the opposite argument. The two form integrals in (R3) therefore have arguments strictly between \(0,\gamma/2\) and \(-\gamma/2,0\), respectively. Strictness follows from analyticity of a nonzero solution: its mass or derivative cannot be concentrated at the endpoints or the midpoint. Their ratio gives \(0<\arg h<\gamma=\arg b^2\). Real \(q\) gives \(h>0\), and conjugation gives the lower-half-plane case in (6). This justifies the entire right-pair input using complex coefficients on a fixed real integration domain.

## Circle and Floquet condition

Put

$$
s=\sqrt q,\qquad u(t)=s e^{it},\qquad 0\le t\le2\pi.
\tag{7}
$$

Since \(|q|<|s|<1\), this circle encloses exactly \(-q,q\) and crosses no pole. Its monodromy is conjugate to the marked central pair product, up to inversion or ordering conventions that leave its trace and unit-circle spectrum unchanged. This assertion follows directly for \(0<q<1\), and then continues throughout \(\mathcal Q\) without a pole crossing.

Write \(Y(t)=\phi_1(u(t))\) and \(V(t)=\phi_2(u(t))\). The identities

$$
\frac{(u-1)(u+q)}u
=(1+q)(-k+ib\sin t),
$$
$$
\frac{(u-q)(u+1)}u
=(1+q)(k+ib\sin t)
$$

give the exact pulled-back system

$$
Y'=-\frac{iV}{k-ib\sin t},
\qquad
V'=\frac{ihY}{k+ib\sin t}.
\tag{8}
$$

Suppose that \(M_{\rm c}\) has an eigenvalue \(\mu\) with \(|\mu|=1\). Its eigenvector defines a nonzero horizontal solution of (8) satisfying

$$
(Y,V)(t+2\pi)=\mu(Y,V)(t).
\tag{9}
$$

The denominators in (8) are nonzero because the circle avoids all poles. Its coefficients are periodic, so \(Y'\) has the same multiplier. The component \(Y\) cannot vanish identically: the first equation would force \(V=0\).

Eliminating \(V\) yields

$$
\frac{d}{dt}\left[(k-ib\sin t)Y'\right]
=\frac{hY}{k+ib\sin t}.
\tag{10}
$$

Multiply by \(\overline Y\) and integrate. The boundary term vanishes because the two endpoint values of \(\overline Y(k-ib\sin t)Y'\) agree by \(|\mu|=1\). Therefore

$$
\boxed{
\int_0^{2\pi}(k-ib\sin t)|Y'|^2\,dt
+h\int_0^{2\pi}\frac{|Y|^2}{k+ib\sin t}\,dt=0.}
\tag{11}
$$

All coefficients and solutions are smooth on this circle. No singular endpoint limit or selfadjointness assumption at complex \(q\) enters this identity. For the required central trace one, the two multipliers are explicitly \(e^{\pm i\pi/3}\).

## A common positive half-plane

First take \(\operatorname{Im}q>0\). Define

$$
\theta=2\arctan\sqrt q=x+iy.
\tag{12}
$$

The principal branches give

$$
0<x<\frac\pi2,\qquad y>0,\qquad
k=\cos\theta,\quad b=\sin\theta.
\tag{13}
$$

One elementary way to check the range is to write \(s=p+ir\), with \(p,r>0\) and \(p^2+r^2<1\). Then

$$
e^{i\theta}=\frac{1+is}{1-is}
=\frac{1-p^2-r^2+2ip}{(1+r)^2+p^2}.
$$

This number has positive real and imaginary parts and modulus less than one; hence \(0<x<\pi/2\) and \(y>0\).

The two endpoints

$$
k+ib=e^{i\theta},\qquad k-ib=e^{-i\theta}
\tag{14}
$$

have arguments \(x\) and \(-x\), respectively. For real \(t\), both \(k+ib\sin t\) and \(k-ib\sin t\) lie on the segment joining these endpoints. That segment is contained in the sector \(-x\le\arg z\le x\), whose aperture is strictly less than \(\pi\). Thus

$$
|\arg(k\pm ib\sin t)|\le x,\qquad
\left|\arg\frac1{k+ib\sin t}\right|\le x.
\tag{15}
$$

Let \(\beta=\arg b\). From

$$
b=\sin x\cosh y+i\cos x\sinh y
$$

one obtains

$$
0<\beta<\frac\pi2-x,
\qquad
\tan\beta=\cot x\,\tanh y.
\tag{16}
$$

In particular \(0<2\beta<\pi\), so \(\arg b^2=2\beta\). The right-pair sector (6), with \(\alpha=\arg h\), implies

$$
0<\frac\alpha2<\beta,\qquad
x+\frac\alpha2<\frac\pi2.
\tag{17}
$$

Multiply (11) by \(e^{-i\alpha/2}\). By (15)–(17), both coefficient functions

$$
e^{-i\alpha/2}(k-ib\sin t),
\qquad
\frac{e^{-i\alpha/2}h}{k+ib\sin t}
\tag{18}
$$

have strictly positive real part for every \(t\). Taking the real part of (11) is now impossible: both integrals are nonnegative, and the second is strictly positive because \(Y\) is a nonzero continuous function.

For \(0<q<1\), the same calculation has \(y=\alpha=0\) and \(0<x<\pi/2\), so it gives the same contradiction. For \(\operatorname{Im}q<0\), complex conjugation reduces the argument to the upper half-plane. This proves the proposition.

## Consequence and scope

The central target is elliptic: its trace is one. The right analytic-pair condition forces \(h\) into a sector where the central circle equation is coercive under every unitary Floquet boundary condition. This is the incompatibility that the separate endpoint analyticity and local nilpotent residues do not detect.

An [operator-form crosscheck](complex-gap-soft-floquet-sector.md) derives the same exclusion from the anti-selfadjoint Floquet derivative. The angular proof above also covers the possible multipliers \(1\) and \(-1\), which require care if the derivative is inverted.

The conclusion is stronger than the previous real-axis exclusion and supersedes a two-variable search for first-strip solutions of the matching equations. It does not rule out different continuation markings after additional matter-pole collisions. It also does not by itself decide whether the original index has saddles outside the regular straight-gap ansatz.
