# Uniform boundary scaling and local zero clearance

Date: 2026-10-25. The [positive one-minority Bloch expansion](finite-beta-one-minority-bloch-positive-expansion-39.md) gives a uniform large-cell law near \(u=\lambda^2=1\), including the acoustic frequency endpoints. More strongly, for every \(k\ge1\), the disk \(|u-1|\le1/4\) contains exactly one zero of the determinant polynomial at each frequency. That zero is simple and real. Its position satisfies

\[
0<k^2\bigl(u_k(s)-1\bigr)<2s\le\frac12
\qquad(0<s\le1/4),
\tag{1}
\]

and the polynomial has a quantitative distance bound throughout the entire fixed disk. These statements concern the acoustic-factor-removed polynomial; the frozen determinant still has its explicit factor \(s\). The underlying cell escapes at \(\lambda=1\), so a finite polynomial value there does not supply a regular finite cell.

This result supplies spectral information outside the unit coupling disk and avoids an all-roots-real claim for the full polynomial. It does not establish the varying-cell complementary inverse or an original-index saddle. The deduction awaits separate independent review.

## Normalization

Let

\[
k\ge1,\quad 0\le t\le1,\quad s=t(1-t),\quad
N_k=k!(k-1)!,
\qquad
a(t)=\frac{\sin\pi t}{\pi},
\qquad
b(t)=\frac{a(t)}s,
\tag{2}
\]

where \(b(0)=b(1)=1\) by continuous extension. In particular, \(a=sb\). The exact Newton formula is

\[
P_k(s,u)=\sum_{m=0}^k C_{k,m}(t)Q_m(u),
\]

with

\[
C_{k,m}(t)=\binom{k}{m}\binom{k+1}{m}
(t)_{k-m}(1-t)_{k-m}\ge0,
\qquad
Q_m(u)=\prod_{j=1}^m(j^2-u).
\tag{3}
\]

For \(m\ge1\), define

\[
L_m=\prod_{j=2}^m(j^2-1)
=\frac{(m-1)!(m+1)!}{2},
\qquad
E_m(\delta)=\prod_{j=2}^m
\left(1-\frac{\delta}{j^2-1}\right).
\tag{4}
\]

The empty product for \(m=1\) is one. Thus

\[
Q_m(1+\delta)=-\delta L_mE_m(\delta).
\]

Write

\[
A_k(t)=\frac{P_k(s,1)}{N_k},
\qquad
D_k(t)=-\frac{\partial_uP_k(s,1)}{k^2N_k},
\qquad
w_{k,m}(t)=\frac{C_{k,m}(t)L_m}{k^2N_k}.
\tag{5}
\]

Then \(w_{k,m}\ge0\), \(\sum_{m=1}^k w_{k,m}=D_k>0\), and the exact scaled formula is

\[
\boxed{
\frac{P_k(s,1+z/k^2)}{N_k}
=A_k-z\sum_{m=1}^k w_{k,m}E_m(z/k^2).
}
\tag{6}
\]

## Uniform coefficient estimate

Set

\[
c_r(t)=\frac{(t)_r(1-t)_r}{r!(r+1)!}.
\]

Gauss's hypergeometric sum, or Euler's beta integral after expanding \((1-x)^{-t}\), gives

\[
\sum_{r=0}^{\infty}c_r(t)
={}_2F_1(t,1-t;2;1)
=\frac1{\Gamma(2-t)\Gamma(1+t)}
=b(t).
\tag{7}
\]

For \(0<t<1\), Euler's integral reduces to a constant multiple of \(\int_0^1x^{-t}\,dx=1/(1-t)\); monotone convergence justifies integrating the nonnegative series. The endpoint formulas follow directly or by continuity.

The finite product identity gives

\[
A_k=s\prod_{j=1}^{k-1}
\left(1+\frac{s}{j(j+1)}\right),
\qquad
c_r=\frac{A_r}{r(r+1)}\quad(r\ge1).
\tag{8}
\]

The infinite product in (8) is \(a/s=b\). One can see this without a gamma asymptotic: \(A_{r+1}-A_r=sc_r\), \(A_1=s\), and (7) imply \(\lim_r A_r=sb=a\). Hence

\[
0\le c_r\le\frac{a}{r(r+1)},
\qquad
1\le b\le e^s\le\frac43,
\qquad
0\le a\le\frac13.
\tag{9}
\]

The omitted product tail obeys

\[
A_k=a e^{-R_k},
\qquad
0\le R_k=\sum_{j=k}^{\infty}
\log\left(1+\frac{s}{j(j+1)}\right)\le\frac sk.
\]

Therefore

\[
\boxed{
0\le a-A_k\le\frac{as}{k}\le\frac1{12k}.
}
\tag{10}
\]

Factorial cancellation in (3)–(5), with \(r=k-m\), gives the other exact coefficient identity:

\[
\boxed{
D_k=\frac12\left(1+\frac1k\right)
\sum_{r=0}^{k-1}c_r
\left(1+\frac1{k-r}\right).
}
\tag{11}
\]

For completeness, put

\[
S_k=\sum_{r=0}^{k-1}c_r,\qquad
T_k=b-S_k,\qquad
B_k=\sum_{r=0}^{k-1}\frac{c_r}{k-r}.
\]

The uniform bounds needed below are

\[
0\le T_k\le\frac ak,
\qquad
\frac1k\le B_k
\le\frac1k+
\frac{a[k-1+2H_{k-1}]}{k(k+1)}.
\tag{12}
\]

The upper bound follows from the exact partial-fraction sum

\[
\sum_{r=1}^{k-1}\frac1{r(r+1)(k-r)}
=\frac{k-1+2H_{k-1}}{k(k+1)}.
\]

For \(k\ge2\), \(H_{k-1}\le k/2\) yields \(B_k\le(1+2a)/k\le5/(3k)\). Since \(B_k\ge T_k\), equations (11)–(12) imply the useful lower bound

\[
D_k\ge\frac b2\left(1+\frac1k\right).
\]

For the upper error, use

\[
D_k-\frac b2
=-\frac{T_k}{2}+\frac{S_k}{2k}
+\frac12\left(1+\frac1k\right)B_k.
\]

Dropping the negative term and using (9), (12) gives at most \(23/(12k)<2/k\) when \(k\ge2\). For \(k=1\), \(D_1=2\) directly. Thus all frequencies, including both endpoints, satisfy

\[
\boxed{
\frac b2\left(1+\frac1k\right)\le D_k,
\qquad
0\le D_k-\frac b2\le\frac2k,
\qquad
D_k\le2b\le\frac83.
}
\tag{13}
\]

The last estimate follows directly from (11).

## Uniform scaling law

The elementary identity

\[
\sum_{j=2}^{\infty}\frac1{j^2-1}=\frac34
\tag{14}
\]

controls every higher power in the product \(E_m\). For complex \(\delta\),

\[
|E_m(\delta)-1|
\le e^{3|\delta|/4}-1
\le\frac{3|\delta|}{4}e^{3|\delta|/4}.
\tag{15}
\]

Use (6), (10), (13), and (15). For every \(k\ge1\), every \(t\in[0,1]\), and every complex \(z\),

\[
\boxed{
\left|
\frac{P_k(s,1+z/k^2)}{N_k}
-a(t)+\frac{zb(t)}2
\right|
\le
\frac{1/12+2|z|}{k}
+\frac{2|z|^2}{k^2}
\exp\left(\frac{3|z|}{4k^2}\right).
}
\tag{16}
\]

In particular,

\[
\frac{P_k(s,1+z/k^2)}{k!(k-1)!}
\longrightarrow
\frac{\sin\pi t}{\pi}
\left(1-\frac{z}{2t(1-t)}\right)
=\frac{b(t)}2(2s-z)
\tag{17}
\]

uniformly for \(t\in[0,1]\) and \(z\) in any fixed compact subset of \(\mathbb C\). The right side has endpoint value \(-z/2\). This uniform statement includes frequencies tending to zero with \(k\); it is stronger than a fixed-frequency limit.

For any fixed \(R>1/2\), (16) also gives the usual Rouché conclusion for sufficiently large \(k\), uniformly in \(t\): there is exactly one zero in \(|z|<R\), because the limiting affine function has boundary modulus at least \((R-1/2)/2\). The next argument supplies a larger neighborhood and a result for every \(k\).

## Exact local zero theorem

Define \(h_m(\delta)=\delta E_m(\delta)\). Expand the product in elementary symmetric functions of the positive numbers \(1/(j^2-1)\). Their sum is at most \(3/4\), so

\[
|h_m'(\delta)-1|
\le\sum_{q\ge1}(q+1)\frac{x^q}{q!}
=(1+x)e^x-1,
\qquad x=\frac{3|\delta|}{4}.
\]

On \(|\delta|\le1/4\), one has \(x\le3/16\), and \(e^x\le1/(1-x)\) gives

\[
\boxed{
|h_m'(\delta)-1|\le\frac{2x}{1-x}\le\frac6{13}.
}
\tag{18}
\]

Set

\[
\mathcal H_k(\delta)
=\sum_{m=1}^k C_{k,m}L_m h_m(\delta),
\qquad
W_k=\sum_{m=1}^k C_{k,m}L_m=k^2N_kD_k>0.
\]

Then \(P_k(s,1+\delta)=P_k(s,1)-\mathcal H_k(\delta)\). All weights are nonnegative, so (18) yields

\[
\left|\frac{\mathcal H_k'(\delta)}{W_k}-1\right|
\le\frac6{13}.
\tag{19}
\]

For any \(\delta_1,\delta_2\) in the closed disk, integrate (19) along their connecting segment, which stays inside the disk. This proves

\[
\frac7{13}W_k|\delta_1-\delta_2|
\le
|\mathcal H_k(\delta_1)-\mathcal H_k(\delta_2)|
\le\frac{19}{13}W_k|\delta_1-\delta_2|.
\tag{20}
\]

Thus \(P_k(s,\cdot)\) is injective on this disk and has nonzero derivative everywhere there. There is at most one zero, and any zero is simple. Since the coefficients are real, a zero in the disk must be real.

It remains to locate a zero. Suppose \(0<s\le1/4\). At \(z=0\), the right side of (6) is \(A_k>0\). At the real point \(z=2s\), each product obeys

\[
E_m(2s/k^2)
\ge1-\frac{3s}{2k^2},
\tag{21}
\]

by multiplying factors in \([0,1]\) and using (14). Equations (10), (13) therefore imply

\[
\begin{aligned}
\frac{P_k(s,1+2s/k^2)}{N_k}
&\le a-2sD_k\left(1-\frac{3s}{2k^2}\right)\\
&\le a\left[
1-\left(1+\frac1k\right)
\left(1-\frac{3}{8k^2}\right)
\right]<0.
\end{aligned}
\tag{22}
\]

The strict inequality holds for every \(k\ge1\), since
\(8k^2-3k-3>0\). A real root consequently lies between \(1\) and \(1+2s/k^2\). For \(k\ge2\), this entire interval lies in \(|u-1|\le1/8\). For \(k=1\), the explicit polynomial is \(P_1=s-2(u-1)\), so its root is \(1+s/2\), again at distance at most \(1/8\). At \(s=0\), the root is exactly \(u=1\), since \(P_k(0,u)=(k+1)Q_k(u)\).

Combining existence with (20) proves:

\[
\boxed{
\begin{gathered}
\text{For every }k\ge1\text{ and }0\le s\le1/4,
\text{ the disk }|u-1|\le1/4\\
\text{contains exactly one zero }u_k(s).
\text{ It is simple and real, with }u_k(0)=1,\\
0<z_k(s):=k^2(u_k(s)-1)<2s\le1/2
\quad\text{for }s>0.
\end{gathered}
}
\tag{23}
\]

The root varies real analytically with \(s\) on the frequency interval. At the positive square root \(\lambda_k(s)=\sqrt{u_k(s)}\), the exact confinement is

\[
0<\lambda_k(s)-1
<\frac{s}{k^2}\le\frac1{4k^2}.
\tag{24}
\]

## Root asymptotic and clearance

At the root, \(0<E_m(u_k-1)\le1\). Equation (6) gives \(z_k\ge A_k/D_k\). Using (10), (13), and \(b\ge1\) yields

\[
2s\frac{k-s}{k+4}
\le z_k(s)<2s
\qquad(s>0).
\]

Hence the root asymptotic can be made relative to the acoustic frequency:

\[
\boxed{
0\le 2s-z_k(s)
\le\frac{2s(4+s)}{k+4}
\le\frac{17s}{2(k+4)}.
}
\tag{25}
\]

In particular, \(z_k(s)=2s+O(s/k)\) and \(k^2(\lambda_k(s)-1)=s+O(s/k)\), uniformly down to \(s=0\).

More directly useful away from the zero is (20) with \(\delta_2=u_k(s)-1\). Throughout the entire fixed disk \(|u-1|\le1/4\),

\[
\boxed{
\frac{|P_k(s,u)|}{N_k}
\ge\frac7{13}k^2D_k|u-u_k(s)|
\ge\frac7{26}k^2|u-u_k(s)|
\ge\frac7{26}\operatorname{dist}
\left(k^2(u-1),[0,1/2]\right).
}
\tag{26}
\]

This is uniform in both \(k\) and frequency and allows \(|k^2(u-1)|\) to grow with \(k\), unlike a bounded-\(z\) asymptotic alone. The only local zero is the real curve in (23).

For the physical frozen matrix, the prior coefficient conjugacy gives

\[
\det J(t)=\left(\frac{4\pi^2}{(k+1)^2}\right)^{k+1}
(-1)^{k+1}sP_k(s,\lambda^2).
\]

Thus (26) immediately gives a determinant clearance estimate after restoring this explicit prefactor and the acoustic factor \(s\). It does not by itself bound all changes of basis or produce a norm estimate uniform in cell size. Applying this result to a coarse coupling path requires verifying that its exterior portion lies in \(|\lambda^2-1|\le1/4\) and avoids the real zero interval specified above.
