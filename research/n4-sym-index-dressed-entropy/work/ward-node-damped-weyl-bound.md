# Damped Weyl bound for the complete source

Date: 2026-10-20. The complete enlarged source admits a bound with a universal coefficient multiplying \(N\sqrt r\) whenever every mode is accretive. After Cauchy extraction, this controls the full joint Taylor-majorant matrix on every strict bidisk with \(Q,U<1/\sqrt2\). In the critical sector \(N\le\sqrt r\), every source base larger than \(e^{\pi/\sqrt2}\approx9.221\) is allowed, with a rank-independent prefactor. This extends the parameter domain of the previously proved small universal-base estimate, but does not cover arbitrary strict \(Q,U<1\). The new derivation awaits independent review.

## Statement

Use the original and enlarged source conventions

\[
\begin{aligned}
P_N(F,G;q,u)
&=\mathbb E_{U(N)}
\operatorname{Exp}\!\left[
(q+u-qu)ZZ^{-1}+(1-u)FZ+(1-q)GZ^{-1}
\right],\\
\Phi_N(F,G;q,u)&=\operatorname{Exp}[-FG]P_N(F,G;q,u).
\end{aligned}
\tag{1}
\]

The degree-\((r,r)\) coefficient matrix \(\Phi_{N,r}\) is in the orthonormal Schur basis. It is the enlarged source throughout this note. Set

\[
M_m=(1-q^m)(1-u^m),\qquad
\delta_m=|\overline q^{\,m}-u^m|.
\tag{2}
\]

Suppose \(|q|,|u|<1\) and

\[
\Re M_m>0\qquad(m\ge1).
\tag{3}
\]

The product

\[
C(q,u)=\prod_{m\ge1}\max\{1,(\Re M_m)^{-1}\}
\tag{4}
\]

is finite, since \(\Re M_m=1+O(|q|^m+|u|^m)\). Then

\[
\boxed{
\|\Phi_{N,r}(q,u)\|_{\mathrm{op}}
\le
C(q,u)
\exp\!\left[
2\pi\sqrt{r\left(\frac{N^2}{8}+\frac1{12}\right)}
\right],
\qquad r\ge1.
}
\tag{5}
\]

This is a bound on the full matrix, not on a selected diagonal or a single coherent vector.

For scalar series, write
\(\|f\|_{Q,U}=\sum_{a,b}|[q^au^b]f|Q^aU^b\), and let

\[
\overline\Phi_{N,r}(Q,U)_{\alpha\beta}
=\|(\Phi_{N,r})_{\alpha\beta}\|_{Q,U}.
\tag{6}
\]

Fix

\[
0\le Q,U<s<1/\sqrt2.
\]

With the function from [the accretive source estimate](ward-node-accretive-source.md),

\[
\kappa(v)=
\begin{cases}
(1-v)^2,&0\le v\le\tfrac12,\\
\tfrac12-v^2,&\tfrac12\le v<1/\sqrt2,
\end{cases}
\qquad
C_s=\prod_{m\ge1}\kappa(s^m)^{-1},
\tag{7}
\]

put

\[
A_s(Q,U)=\frac{C_s}{(1-Q/s)(1-U/s)}.
\]

Then the full independent-parameter majorant satisfies

\[
\boxed{
\|\overline\Phi_{N,r}(Q,U)\|_{\mathrm{op}}
\le
A_s(Q,U)\,p(r)
\exp\!\left[
2\pi\sqrt{r\left(\frac{N^2}{8}+\frac1{12}\right)}
\right],
}
\tag{8}
\]

where \(p(r)\) is the partition number.

Consequently, for every

\[
L>e^{\pi/\sqrt2}\approx9.221
\tag{9}
\]

there is a finite \(A_{Q,U,L}\), independent of \(N,r\), such that

\[
\boxed{
\|\overline\Phi_{N,r}(Q,U)\|_{\mathrm{op}}
\le A_{Q,U,L}L^r,
\qquad r\ge1,\quad N\le\sqrt r.
}
\tag{10}
\]

In particular one may choose \(L<11.0703\).

## Exact one-mode norm

Let \(a^\dagger=x\), \(a=\partial_x\) on normalized Bargmann Fock space, and \(n=a^\dagger a\). The operator with kernel

\[
\exp[-vxy+\sigma x+\tau y],
\qquad 0<v<1,
\tag{11}
\]

acts by
\[
Tf(x)=e^{\sigma x}f(-vx+\tau).
\]

Its norm is exactly

\[
\boxed{
\|T\|_{\mathrm{op}}
=
\exp\!\left[
\frac{|\sigma|^2+|\tau|^2-2v\Re(\sigma\tau)}
{2(1-v^2)}
\right].
}
\tag{12}
\]

To prove (12), use the unitary Weyl operator

\[
(W(\alpha)f)(x)
=e^{-|\alpha|^2/2+\alpha x}f(x-\overline\alpha)
\]

and \(Jf(x)=f(-x)\). Set

\[
\alpha=\frac{\sigma-v\overline\tau}{1-v^2},
\qquad
\beta=\frac{v\sigma-\overline\tau}{1-v^2}.
\]

Direct substitution gives

\[
W(\alpha)v^nJW(\beta)f(x)
=
e^{-(|\alpha|^2+|\beta|^2)/2+v\beta\overline\alpha}
e^{\sigma x}f(-vx+\tau).
\]

Both Weyl operators and \(J\) are unitary, and \(\|v^n\|=1\). Taking the modulus of the scalar factor proves (12).

## Damped source operator

Let \(\mathsf E=\sum_{m\ge1}m n_m\) be the source-degree operator. Fix \(h>0\), set \(t=e^{-h}\), and damp the source on both sides by \(t^{\mathsf E/2}\).

For the \(m\)-th mode use

\[
x=\frac{p_m(F)}{\sqrt m},\quad
y=\frac{p_m(G)}{\sqrt m},\quad
z=\frac{p_m(Z)}{\sqrt m},\quad
A=1-u^m,\quad B=1-q^m,\quad v=t^m.
\]

The enlarged source kernel at fixed \(Z\), after damping, is (11) with

\[
\sigma=\sqrt v\,Az,\qquad
\tau=\sqrt v\,B\overline z.
\]

Equation (12) therefore gives the source norm exponent

\[
\begin{aligned}
F_m|z|^2
&=
\frac{v(|A|^2+|B|^2)-2v^2\Re M_m}
{2(1-v^2)}|z|^2\\
&=
\left[
\frac{v\Re M_m}{1+v}
+\frac{v\delta_m^2}{2(1-v^2)}
\right]|z|^2.
\end{aligned}
\tag{13}
\]

The second equality uses
\[
|A|^2+|B|^2=2\Re(AB)+|A-\overline B|^2,
\qquad |A-\overline B|=\delta_m.
\]

Including the absolute value of the original bath weight adds
\((1-\Re M_m)|z|^2\). The resulting coefficient is

\[
1-\frac{\Re M_m}{1+t^m}
+\frac{t^m\delta_m^2}{2(1-t^{2m})}.
\tag{14}
\]

The last term is nonnegative. Since \(|p_m(Z)|\le N\), its contribution to the Haar integral is at most

\[
\exp\!\left[
N^2\sum_{m\ge1}
\frac{t^m\delta_m^2}{2m(1-t^{2m})}
\right].
\tag{15}
\]

For the remaining coefficient, set

\[
b_m=\max\left\{0,1-\frac{\Re M_m}{1+t^m}\right\}.
\]

Accretivity gives \(0\le b_m<1\), and \(b_m\) is summable. Haar-to-Hall Gaussian domination gives

\[
\begin{aligned}
&\mathbb E_{U(N)}
\exp\!\left(\sum_{m\ge1}\frac{b_m}{m}|p_m(Z)|^2\right)\\
&\qquad\le\prod_{m\ge1}(1-b_m)^{-1}
\le C(q,u)\prod_{m\ge1}(1+t^m).
\end{aligned}
\tag{16}
\]

For completeness, the first inequality follows by expanding into nonnegative power-sum monomials and using
\(\mathbb E_{U(N)}|p_\nu(Z)|^2\le z_\nu\).

Combining (12)–(16) yields

\[
\boxed{
t^r\|\Phi_{N,r}(q,u)\|_{\mathrm{op}}
\le
C(q,u)\prod_{m\ge1}(1+t^m)
\exp\!\left[
N^2\sum_{m\ge1}
\frac{t^m\delta_m^2}{2m(1-t^{2m})}
\right].
}
\tag{17}
\]

There is no need to assume that the undamped source vertex is a bounded operator. A rigorous finite-mode construction retains only the first \(K\) modes in the source vertex, with \(K\ge r\), and keeps the entire convergent bath. The vertex is then a bounded operator after damping by (12), and its Haar integral is well defined. The degree-\(r\) block is the desired one. For modes \(m>K\), the bath coefficient is \(1-\Re M_m\), which is bounded by the corresponding coefficient used in (16). Thus the same upper bound is uniform in \(K\). This also avoids an infinite product of undamped Weyl operators.

## Universal mode sum

For any \(|z|,|w|\le1\),

\[
\boxed{
\sum_{m\ge1}\frac{|z^m-w^m|^2}{m^2}
\le\frac{\pi^2}{2}.
}
\tag{18}
\]

The series converges uniformly on the closed bidisk and is subharmonic in each variable separately. Its maximum is therefore attained on \(|z|=|w|=1\). If their phase difference is \(\theta\in[0,2\pi]\), the sum equals

\[
2\sum_{m\ge1}\frac{1-\cos(m\theta)}{m^2}
=\pi\theta-\frac{\theta^2}{2}
\le\frac{\pi^2}{2}.
\]

The Fourier identity follows by integrating
\(\sum_{m\ge1}\sin(m\theta)/m=(\pi-\theta)/2\)
on \(0<\theta<2\pi\), or by its Abel-regularized version. Equality in (18) occurs at opposite boundary points.

Since

\[
\frac{t^m}{2(1-t^{2m})}
=\frac1{4\sinh(hm)}
\le\frac1{4hm},
\]

equation (18), with \(z=\overline q\) and \(w=u\), gives

\[
\sum_{m\ge1}
\frac{t^m\delta_m^2}{2m(1-t^{2m})}
\le\frac{\pi^2}{8h}.
\tag{19}
\]

Also, monotone integral comparison gives

\[
\begin{aligned}
\log\prod_{m\ge1}(1+e^{-hm})
&\le\frac1h\int_0^\infty\log(1+e^{-x})\,dx\\
&=\frac{\pi^2}{12h}.
\end{aligned}
\tag{20}
\]

Equations (17)–(20) show

\[
\|\Phi_{N,r}(q,u)\|_{\mathrm{op}}
\le C(q,u)
\exp\!\left[
hr+\frac{\pi^2}{h}
\left(\frac{N^2}{8}+\frac1{12}\right)
\right].
\tag{21}
\]

Minimizing in \(h>0\) proves (5).

## Independent Taylor majorant

On \(|q|=|u|=s<1/\sqrt2\), the accretivity estimate
\(\Re M_m\ge\kappa(s^m)\) makes (5) uniform, with \(C(q,u)\le C_s\).
Each Schur coefficient of the complete source is holomorphic on the strict parameter bidisk, as in [the finite source pole theorem](ward-node-finite-source-pole.md).

Cauchy's formula bounds every Taylor coefficient of every matrix entry by the right side of (5), with \(C_s\), multiplied by \(s^{-a-b}\). Summing at \(Q,U<s\) gives the common entry bound

\[
A_s(Q,U)
\exp\!\left[
2\pi\sqrt{r\left(\frac{N^2}{8}+\frac1{12}\right)}
\right].
\]

The matrix has \(p(r)\) rows and columns. A nonnegative matrix whose entries are bounded by \(H\) has operator norm at most \(p(r)H\). This proves (8). In particular, absolute values are taken after the full Euler source is formed and after Cauchy extraction; the bound is not restricted to evaluation on a real or conjugate parameter slice.

For \(N\le\sqrt r\), the exponent in (8) satisfies

\[
2\pi\sqrt{r\left(\frac{N^2}{8}+\frac1{12}\right)}
\le
\frac{\pi}{\sqrt2}r+\frac{\pi}{\sqrt3}\sqrt r.
\tag{22}
\]

The partition bound
\[
p(r)\le\exp\!\left(\pi\sqrt{\frac{2r}{3}}\right)
\]
follows from the ordinary partition product and an optimized coefficient radius. Thus the remaining factor in (8), after extracting
\(\exp(\pi r/\sqrt2)\), is \(\exp(O(\sqrt r))\). For any \(L\) in (9), this is absorbed into a finite constant times \(L^r\), proving (10).

More generally, the same argument for \(N\le\eta\sqrt r\) gives every base
\(L>e^{\pi\eta/\sqrt2}\), with \(\eta\) fixed.

## Scope

The estimate retains the entire Schur matrix and both source alphabets. Its universal all-mode coefficient is obtained by factoring each damped source operator into Weyl unitaries and a number contraction, then using the phase-correlated sum (18). Replacing \(\delta_m\) by two independent modewise upper bounds would lose that coefficient.

The restriction (3) enters at the absolute Haar comparison (16). If some \(\Re M_m\le0\), its stable Gaussian denominator disappears, and this argument can incur a quadratic native-rank cost. Thus neither (5) nor (10) is an arbitrary-strict-radius result.

The earlier accretive estimate gives the universal enlarged-source base \(8\) on bidisks below \(\sqrt{5/12}\), uniformly in all \(N,r\). The new result gives a base below \(11.0703\) on every bidisk below \(1/\sqrt2\), with the additional critical-sector condition \(N\le\sqrt r\). No inference to the remaining nonaccretive region or to every ratio \(N/\sqrt r\) is made.
