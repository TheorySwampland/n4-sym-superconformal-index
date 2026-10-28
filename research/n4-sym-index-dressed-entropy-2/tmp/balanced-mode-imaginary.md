# Imaginary first-mode separation on the retained phase region

Date: 2026-10-28. Analytic scratch derivation for integration into the parent phase note. No numerical scan or independent review was used.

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

The analogous statement for \(g=f-x\) is false. The last section supplies an exact algebraic witness with \(\operatorname{Im}g=0\) and \(\operatorname{Re}(f-1)>594/245>3/2\).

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

## Real regular-source witness

Let \(\rho\) be the unique number in \((2/3,7/10)\) satisfying

\[
F(\rho)=\frac54\rho-1
-\sqrt{1-\rho^2}\left(1-\frac52\rho+\rho^2\right)=0.
\tag{13}
\]

Existence and uniqueness require no approximate root calculation. At \(2/3\),

\[
F(2/3)=-\frac16+\frac{2\sqrt5}{27}<0;
\]

at \(7/10\),

\[
F(7/10)=-\frac18+\frac{13\sqrt{51}}{500}>0.
\]

Writing \(B(\rho)=1-(5/2)\rho+\rho^2\) and \(k=\sqrt{1-\rho^2}\), one has

\[
F'(\rho)=\frac54+\frac\rho k B(\rho)-kB'(\rho)
\ge\frac54-\frac{13}{50}+\frac7{10}\frac{11}{10}
=\frac{44}{25}>0
\]

throughout that interval. Squaring (13), with both sides having the same negative sign there, shows equivalently that \(\rho\) is the unique root in this interval of

\[
16\rho^5-80\rho^4+116\rho^3-91\rho+40=0.
\tag{14}
\]

Put \(\zeta=k+i\rho\) and choose the exact algebraic fugacities

\[
x=\zeta^2,\qquad u=v=\frac i2,
\qquad p=q=-\frac{i\zeta}{2}.
\tag{15}
\]

They have the required moduli and satisfy \(q=xuv/p\). In the notation above,

\[
C_n=-1-ib,\qquad C_d=1-a\rho-ibk,
\qquad |C_d|^2=(a-\rho)^2.
\]

Thus

\[
\operatorname{Im}(f-x)
=\frac{2\rho F(\rho)}{(a-\rho)^2}=0,
\tag{16}
\]

whereas

\[
\operatorname{Re}(f-1)
=\frac{(3/2)\rho(1+k-(5/4)\rho)}{(5/4-\rho)^2}
>\frac{594}{245}>\frac32.
\tag{17}
\]

For the rational lower bound, use \(\rho>2/3\), \(\rho<7/10\), \(k>7/10\), and \((5/4-\rho)^2<(7/12)^2\). Here \(\operatorname{Im}f=\operatorname{Im}x=2\rho k>0\), consistently with (1).

Therefore the retained-region exceptional set \(\operatorname{Im}g_1=0\) is nonempty. The full-support criterion based on \(\operatorname{Im}f_1\) and the contact-free criterion based on \(\operatorname{Im}g_1\) must remain distinct.
