# Imaginary force separation on the retained phase region

Date: 2026-10-28. Complete analytic derivation, awaiting independent review. The coefficient-window proposition remains unresolved. No numerical scan or independent review was used in this derivation.

## Result

On the scalar-boundary physical torus

\[
|x|=1,\qquad |u|=|v|=|p|=|q|=\tfrac12,
\qquad q=xuv/p,
\]

write

\[
f-1=(x-1)\frac{(1-u)(1-v)}{(1-p)(1-q)}=\lambda+i\eta.
\]

Then

\[
\boxed{\lambda\ge\tfrac32\quad\Longrightarrow\quad
|\eta|>\frac1{1000}.}
\tag{1}
\]

In particular, no retained phase has \(\operatorname{Im}f=0\). A slightly stronger qualitative consequence of the same calculation is that a positive real value \(f-1=\lambda\) must satisfy \(\lambda<5/4\).

The analogous statement for \(g=f-x\) is false. The last section supplies exact algebraic fugacities with

\[
x=i,\qquad f_1-1=2+i,\qquad g_1=3,\qquad g_4=0.
\]

Thus the retained phase region intersects even the simultaneous-zero exceptional set \(\operatorname{Im}g_1=\operatorname{Im}g_4=0\).

Two further restrictions nevertheless control the real regular-source case:

\[
\operatorname{Im}g_1=0,\quad\lambda\ge3/2
\quad\Longrightarrow\quad
\operatorname{Im}g_2\ne0,\qquad \lambda<18/5.
\]

Together with the corresponding stationary moment constraint \(z_2=0\), these bounds put the complete real energy below the benchmark residual target; the final section states the precise conditional implication.

## Physical parametrization

Complex conjugation preserves \(\lambda\) and reverses \(\eta\), so it suffices to take

\[
x=e^{2ih},\quad 0<h\le\pi/2,
\quad u=\tfrac12e^{i(S+D)},\quad v=\tfrac12e^{i(S-D)},
\]
\[
p=\tfrac12e^{i(S+h+E)},\qquad
q=\tfrac12e^{i(S+h-E)}.
\]

The excluded value \(h=0\) gives \(f-1=0\). Put

\[
a=\frac54,\quad b=\frac34,\quad
d=\cos D,\quad e=\cos E,\quad T=S+h,
\]
\[
C_n=a\cos S-d-ib\sin S,\qquad
C_d=a\cos T-e-ib\sin T.
\]

Direct factorization gives

\[
f-1=2i\sin h\,C_n/C_d.
\tag{2}
\]

Both \(d\) and \(e\) belong to \([-1,1]\), and the denominator never vanishes.

## Real-axis inverse bound

For \(\lambda>0\), define

\[
L=\frac{3\lambda}{8},\qquad R=\frac{3}{2\lambda},
\quad k=\cos h,\quad w=\sin^2h.
\]

The equations obtained by setting \(\eta=0\) in (2) are

\[
\begin{pmatrix}d_0\\e_0\end{pmatrix}
=M_0\begin{pmatrix}\cos S\\\sin S\end{pmatrix},
\qquad
M_0=
\begin{pmatrix}
a+L&L\cot h\\
a\cos h&-(a+R)\sin h
\end{pmatrix}.
\tag{3}
\]

Let

\[
Z=aL+(a^2+aR+b^2)w
=\frac{15\lambda}{32}
 +\left(\frac{17}{8}+\frac{15}{8\lambda}\right)w.
\]

The inverse is

\[
M_0^{-1}=\frac1Z
\begin{pmatrix}
(a+R)w&Lk\\
ak\sqrt w&-(a+L)\sqrt w
\end{pmatrix}.
\tag{4}
\]

The two columns of (4) have inner product \(-wk/Z^2\le0\), because \(LR=b^2\) and \(a^2-b^2=1\). The maximum Euclidean norm on the unit square therefore occurs at the opposite-sign vertices. Consequently,

\[
\|M_0^{-1}\|_{\infty\to2}^2=\frac{\mathcal M}{Z^2},
\]
\[
\mathcal M=[(a+R)w-Lk]^2
 +w[ak+(a+L)]^2.
\tag{5}
\]

The exact polynomial identity needed below is

\[
1024\lambda^2(Z^2-\mathcal M)=P,
\tag{6}
\]
\[
P=81\lambda^4+1080w\lambda^3
 -8w(578k^2+256k-403)\lambda^2
 +4320w^2\lambda+1296w^2.
\]

Since \(k^2=1-w\) and \(k\le1-w/2\),

\[
578k^2+256k-403\le431-706w.
\]

It follows that

\[
P\ge81\lambda^4+(1080\lambda-3448)\lambda^2w+Cw^2,
\qquad
C=5648\lambda^2+4320\lambda+1296.
\tag{7}
\]

For \(\lambda\ge3/2\), put \(B=[3448-1080\lambda]_+\le1828\). Completing the square in \(w\), and using \(C\ge12708\), yields

\[
P\ge\left(81-\frac{B^2}{4C}\right)\lambda^4
\ge15\lambda^4.
\tag{8}
\]

The last inequality is purely rational:
\(1828^2=3341584<66\cdot50832\).
Also

\[
\frac Z\lambda
\le\frac{15}{32}+\frac{17}{12}+\frac56
=\frac{87}{32}.
\]

Combining (5), (6), and (8) proves the uniform inverse contraction

\[
\boxed{
\|M_0^{-1}\|_{\infty\to2}^2
\le1-\frac5{2523}
\qquad(\lambda\ge3/2).}
\tag{9}
\]

For the qualitative extension \(\lambda\ge5/4\), the discriminant of the quadratic in (7), after its positive factor \(\lambda^4\) is removed, is

\[
(3448-1080\lambda)^2-324C
=-663552\lambda^2-8847360\lambda+11468800.
\]

This is decreasing for positive \(\lambda\) and equals \(-627200\) at \(\lambda=5/4\). Hence \(P>0\) for every \(\lambda\ge5/4\), which already excludes an exact real positive value there.

## Quantitative imaginary separation

For the actual complex value \(\lambda+i\eta\), the real and imaginary parts of (2) give

\[
d=d_0-\frac{\eta b}{\lambda}\sin S
       +\frac{\eta^2b}{2\lambda\sin h}\sin T,
\qquad
e=e_0+\frac{\eta b}{\lambda}\sin T.
\tag{10}
\]

The original product ratio has modulus at most nine, so

\[
\lambda\le|f-1|\le18\sin h.
\]

If \(\lambda\ge3/2\), then (10) gives

\[
\|M_0(\cos S,\sin S)^T\|_\infty
\le1+\delta,
\qquad
\delta=\frac{|\eta|}{2}+3\eta^2.
\tag{11}
\]

Since the vector \((\cos S,\sin S)\) has Euclidean norm one, (9) implies

\[
1\le\sqrt{1-5/2523}\,(1+\delta)
\le\left(1-\frac5{5046}\right)(1+\delta).
\tag{12}
\]

But \(|\eta|\le1/1000\) would imply
\(\delta\le503/10^6<5/5046\), making the final expression in (12) strictly less than one. This proves (1).

This bound concerns the first-mode coefficient alone. Its use in a gauge-force debit still requires the support or Fourier assumptions in the corresponding stationarity argument.

## Real regular-source condition

There is a simpler exact condition for \(\operatorname{Im}g=0\). Put \(r=\sin h\), \(k=\cos h\), and fix \(\lambda=\operatorname{Re}(f-1)>0\). Since \(\operatorname{Im}x=2rk\), the required imaginary part is \(\eta=2rk\). Define

\[
C=a+\frac{2br^2}{\lambda},\qquad
D=a+\frac{b\lambda}{2r^2}.
\tag{13}
\]

Substitution in the two real equations underlying (10), followed by the rotation from \(S\) to \(T=S+h\), gives the equivalent conditions

\[
\boxed{e=C\cos T,\qquad d=k e+rD\sin T.}
\tag{14}
\]

These equations are sufficient as well as necessary: they are the real and imaginary parts of the same nonsingular equation (2). Consequently, a phase with the prescribed \(h,\lambda\) and \(\operatorname{Im}g=0\) exists exactly when

\[
\boxed{rD\sqrt{1-C^{-2}}\le1+k.}
\tag{15}
\]

To see this, \(|e|\le1\) restricts \(|\cos T|\le1/C\). For fixed \(|\cos T|\), the smaller possible value of \(|d|\) is the absolute value of \(rD\sqrt{1-\cos^2T}-kC|\cos T|\). Before this expression crosses zero, it decreases strictly as \(|\cos T|\) increases. At \(|\cos T|=1/C\), its signed value is \(rD\sqrt{1-C^{-2}}-k\), which is always greater than \(-1\). Thus the image intersects \([-1,1]\) precisely when (15) holds.

## Simultaneous-zero witness

Choose \(h=\pi/4\) and \(\lambda=2\), so

\[
r=k=\frac1{\sqrt2},\qquad C=\frac{13}{8},\qquad D=\frac{11}{4}.
\]

Set

\[
\tau=\frac{-8+i\sqrt{105}}{13},\qquad
\zeta=\frac{1+i}{\sqrt2},\qquad \sigma=\tau/\zeta,
\]
\[
d=\frac{-1+11\sqrt{105}/52}{\sqrt2},\qquad
\chi=d+i\sqrt{1-d^2}.
\tag{16}
\]

Here \(0<d<1\). For example, \(\sqrt{105}>10\) gives positivity, whereas \(\sqrt{105}<11\) and \(121/52<12/5<1+\sqrt2\) give the upper bound. Hence \(\tau,\zeta,\sigma,\chi\) all have modulus one.

Now take

\[
\boxed{x=i,\qquad p=q=-\tau/2,\qquad
u=\sigma\chi/2,\qquad v=\sigma\chi^{-1}/2.}
\tag{17}
\]

These fugacities satisfy the exact physical balance \(xuv=pq\). In the phase parametrization, \(e=-1\), \(\cos T=-8/13\), and \(\sin T=\sqrt{105}/13\). Therefore

\[
C\cos T=-1=e,
\]
\[
k e+rD\sin T
=\frac{-1+11\sqrt{105}/52}{\sqrt2}=d.
\]

Equation (14) proves exactly that

\[
f_1-1=2+i,\qquad g_1=f_1-x=3.
\tag{18}
\]

For the fourth Adams mode, \(x^4=1\), so the exact factorization
\(g_4=(1-x^4)(1-K_4)\) gives \(g_4=0\). No denominator vanishes, since every transverse fourth-power modulus is \(1/16\).

Thus \(\operatorname{Re}(f_1-1)=2>3/2\), while both \(\operatorname{Im}g_1\) and \(\operatorname{Im}g_4\) vanish. This is a point in the exceptional phase set, not a construction of a stationary gauge measure or a lower bound on the signed coefficient entropy. The full-support criterion based on \(\operatorname{Im}f_1\) and the contact-free criterion based on \(\operatorname{Im}g_1\) must remain distinct.

## Second-mode nonvanishing

Assume \(\operatorname{Im}g_1=0\) and \(\lambda\ge3/2\). The antipodal estimate in [phase-cover.md](phase-cover.md) excludes \(h=\pi/2\), since there \(\lambda\le4/3\). Thus take \(0<h<\pi/2\) and put

\[
t=\tan h>0,\qquad y=\sin T,\qquad z=\cos T.
\]

Equation (14) reads

\[
e=Cz,\qquad d=\frac{Cz+tDy}{\sqrt{1+t^2}},
\]
\[
C=\frac54+\frac{3t^2}{2\lambda(1+t^2)},\qquad
D=\frac54+\frac{3\lambda(1+t^2)}{8t^2}.
\tag{19}
\]

For the second Adams mode, set

\[
d_2=2d^2-1,\quad e_2=2e^2-1,\quad
y_2=2yz,\quad z_2^{\mathrm{phase}}=z^2-y^2,
\quad a_2=\frac{17}{16},\quad c_2=\frac12.
\]

Here \(z_2^{\mathrm{phase}}\) is a trigonometric abbreviation, not a gauge Fourier moment. The real numerator controlling \(\operatorname{Im}g_2\) is

\[
F_2=\sin(2h)(c_2z_2^{\mathrm{phase}}-a_2e_2)y_2
 -(d_2-e_2\cos(2h))(a_2z_2^{\mathrm{phase}}-c_2e_2).
\tag{20}
\]

Indeed, if \(C_{d,2}\) denotes the nonzero denominator analogous to \(C_d\), then

\[
\operatorname{Im}g_2=\frac{\sin(2h)F_2}{|C_{d,2}|^2}.
\]

Substituting (19) into (20), and using \(y^2+z^2=1\), gives the exact factorization

\[
F_2=
\frac{9A_1A_2H Q}{512\lambda^4t^2(1+t^2)^5},
\tag{21}
\]
\[
A_1=\lambda(1+t^2)+6t^2,\qquad
A_2=3\lambda(1+t^2)+2t^2,
\]
\[
H=\lambda^2(1+t^2)^2y^2+4t^4z^2>0,
\]
\[
Q=3\lambda^2(1+t^2)^2y^2
 +20\lambda t(1+t^2)yz
 +[20\lambda t^2(1+t^2)+12t^4]z^2.
\tag{22}
\]

All factors outside \(Q\) in (21) are strictly positive. If \(z=0\), then \(Q>0\). Otherwise a real zero of \(Q\) would require

\[
A:=25-15\lambda\ge0,\qquad
t^2\le\frac A B,\qquad B:=15\lambda+9,
\]

and its slope would satisfy

\[
\left|\frac yz\right|
\le\frac{t\,[10+2\sqrt{A-Bt^2}]}{3\lambda(1+t^2)}.
\tag{23}
\]

Since \(\lambda\ge3/2\), one has \(A\le5/2\), \(B\ge63/2\), and

\[
t\le\sqrt{5/63}<2/7,
\qquad
2t\sqrt{A-Bt^2}\le\frac A{\sqrt B}
\le\frac5{\sqrt{126}}<\frac5{11}.
\]

The right side of (23) is therefore strictly less than

\[
\frac{20/7+5/11}{9/2}
=\frac{170}{231}<\frac34.
\tag{24}
\]

But \(|e|=C|z|\le1\), with \(C\ge5/4\), forces

\[
\left|\frac yz\right|\ge\sqrt{C^2-1}\ge\frac34.
\]

This contradiction proves \(Q\ne0\), and hence

\[
\boxed{\operatorname{Im}g_1=0,\quad\lambda\ge3/2
\quad\Longrightarrow\quad\operatorname{Im}g_2\ne0.}
\tag{25}
\]

The argument in fact gives \(Q>0\), so \(\operatorname{Im}g_2>0\) for the chosen representative \(0<h<\pi/2\); simultaneous complex conjugation reverses this sign.

## Energy bound on the real regular-source locus

Still assume \(\operatorname{Im}g_1=0\), and put

\[
v=\frac\lambda{2\sin^2h}>0,
\qquad
J(v)=\left(a+bv\right)^2
\left[1-\left(a+\frac b v\right)^{-2}\right].
\]

For the fixed values \(a=5/4\), \(b=3/4\),

\[
J(v)=\frac{3(v+3)(3v+1)(3v+5)^2}{16(5v+3)^2}.
\tag{26}
\]

The feasibility condition (15) is equivalent to

\[
(1-k)J(v)\le1+k,\qquad k=\cos h\in[0,1].
\tag{27}
\]

If \(J(v)\le1\), then \(v<1\): otherwise \(a+bv\ge2\) and \(a+b/v\ge5/4\) would give \(J(v)\ge36/25>1\). Therefore \(\lambda=2v\sin^2h<2\) in this case.

If \(J(v)>1\), equation (27) gives

\[
k\ge\frac{J-1}{J+1},\qquad
\lambda=2v(1-k^2)\le\frac{8vJ}{(J+1)^2}.
\]

The final rational function is strictly below \(18/5\). An explicit positive-polynomial certificate is

\[
9(J+1)^2-20vJ
=\frac{3P_8(v)}{256(5v+3)^4}>0,
\tag{28}
\]
\[
\begin{aligned}
P_8(v)={}&19683v^8+46440v^7-43884v^6+910680v^5\\
&+5679442v^4+10627800v^3+8606484v^2
 +3105000v+408483.
\end{aligned}
\]

Its only negative coefficient is harmless, because

\[
46440v^7-43884v^6+910680v^5
\ge v^5[46440(v^2-v+1)+864240]>0.
\]

Thus in all cases,

\[
\boxed{\operatorname{Im}g_1=0,\quad\lambda>0
\quad\Longrightarrow\quad\lambda<\frac{18}{5}.}
\tag{29}
\]

## Conditional stationary consequence

Let \(\mu\) be a gauge eigenvalue probability measure with Fourier moments \(z_m\). Suppose a stationary-force argument gives

\[
(\operatorname{Im}g_m)z_m=0\qquad(m\ge1).
\tag{30}
\]

If \(z_1\ne0\), equation (30) gives \(\operatorname{Im}g_1=0\). In the retained region, (25) then forces \(z_2=0\). The positive semidefiniteness of the \(3\times3\) Toeplitz moment matrix yields \(|z_1|^2\le1/2\). Consequently, using (29) and the higher-mode bound from [phase-cover.md](phase-cover.md),

\[
\sum_{m\ge1}\frac{\operatorname{Re}(f_m-1)}m|z_m|^2
<\frac95+\frac{2080}{35721}
<\frac95+\frac3{50}
=\frac{93}{50}<\frac{15}{8}.
\tag{31}
\]

If \(z_1=0\), the complete positive tail is already below \(3/8\), so (31) is automatic. Thus every measure satisfying (30) lies below this residual benchmark threshold, including the common-zero witness (17), if that witness admits such a measure at all.

Equation (31) is conditional on the force-to-moment implication (30). Establishing that implication on a proposed support, making the resulting pressure debit quantitative, and controlling a contributing signed contour remain separate obligations. Nothing here alone proves the original coefficient-window entropy equality or its failure.
