# Global cubic phase bound with the eigenvalue constraint

This note proves the phase and eigenvalue-measure inequality needed in the high-temperature canonical bound. The proof is elementary and does not evaluate the signed index or its coefficients. The corresponding high-temperature passage and the angular root-of-unity sectors are treated in [cardy-bound.md](cardy-bound.md).

## Functional

Let \(B_3(x)=x^3-\tfrac32x^2+\tfrac12x\) on \([0,1]\), extended periodically to the real line. For a probability measure \(\rho\) on \(\mathbb R/\mathbb Z\), write

\[
\rho_m=\int e^{2\pi i m u}\,d\rho(u).
\]

For phases \(\delta_1,\delta_2,\delta_3\in\mathbb R/\mathbb Z\) satisfying \(\delta_1+\delta_2+\delta_3=0\) modulo one, define

\[
\mathcal F(\delta,\rho)
=\sum_{i=1}^3\sum_{m\geq1}
\frac{\sin(2\pi m\delta_i)}{m^3}|\rho_m|^2.
\tag{1}
\]

The series converges absolutely, uniformly in its arguments. The sharp bound is

\[
\boxed{\left|\mathcal F(\delta,\rho)\right|
\leq\frac{2\pi^3}{27}.}
\tag{2}
\]

Equality is attained by a point measure and \(\delta_1=\delta_2=\delta_3=1/3\), or its conjugate \(2/3\). The constraint that the pair measure is the difference of two independent samples from \(\rho\) matters: a pointwise absolute bound on the pair kernel would give a strictly larger answer.

The Fourier identity

\[
\sum_{m\geq1}\frac{\sin(2\pi m x)}{m^3}
=\frac{2\pi^3}{3}B_3(x)
\tag{3}
\]

reduces (2) to a bound on a polynomial kernel. Representatives \(\delta_i\in[0,1)\) have sum zero, one, or two. Sum zero is trivial; conjugation exchanges sum one and sum two. It therefore suffices to take \(a,b,c\geq0\), \(a+b+c=1\), and prove

\[
-\frac{3}{32}\leq
\iint K_{a,b,c}(u-v)\,d\rho(u)d\rho(v)
\leq\frac19,
\tag{4}
\]

where

\[
K_{a,b,c}(t)
=\frac12\sum_{d\in\{a,b,c\}}
\big[B_3(d+t)+B_3(d-t)\big].
\tag{5}
\]

The kernel is even and periodic; hence take \(0\leq t\leq1/2\). Its integral in (4), multiplied by \(2\pi^3/3\), is (1). Since \(3/32<1/9\), (4) proves (2) in both chambers.

## Upper bound

The identities \(B_3(x+1)-B_3(x)=3x^2\) and \(\sum B_3(a)=3abc\) give

\[
K(t)=3abc-\frac32t^2
+\frac32\sum_d(t-d)_+^2
-\frac32\sum_d(t-1+d)_+^2.
\tag{6}
\]

Away from the finitely many break points,

\[
K'(t)=3\left[-t+\sum_d(t-d)_+
-\sum_d(t-1+d)_+\right]\leq0.
\tag{7}
\]

For clarity, this last inequality follows by counting how many of \(a,b,c\) lie below \(t\):

* None: \(K'/3=-t\).
* One, say \(a<t\): \(K'/3=-a\); an upper crossing would force the other two variables to sum to less than \(t\), which is impossible in this case.
* Two, say \(a,b<t\): set \(z=a+b\). Without an upper crossing \(c\leq1-t\), so \(z\geq t\) and \(K'/3=t-z\leq0\). With an upper crossing \(c>1-t\), its contribution cancels \(t-z\), so \(K'=0\).
* Three: there is no upper crossing, and \(K'/3=2t-1\leq0\).

Continuity covers each break point. Thus

\[
K(t)\leq K(0)=3abc\leq\frac19.
\tag{8}
\]

This proves the upper bound in (4), and shows that clumping is optimal in the sum-one chamber.

## Lower bound

The useful pointwise lower bound is

\[
\boxed{K(t)\geq-\frac34t^2
\qquad(0\leq t\leq1/2).}
\tag{9}
\]

Here is a proof using the same crossing decomposition.

If none of \(a,b,c\) lies below \(t\), then \(t\leq1/3\), and the minimum product at fixed sum with each variable at least \(t\) is \(t^2(1-2t)\). Therefore

\[
K(t)\geq\left(\frac32-6t\right)t^2
\geq-\frac12t^2.
\]

If exactly one variable \(a\) lies below \(t\), formula (6) becomes

\[
K(t)=3abc-3at+\frac32a^2.
\]

At fixed \(a\), the minimum of \(bc\) subject to \(b,c\geq t\) and \(b+c=1-a\) occurs when one of \(b,c\) equals \(t\). Thus it suffices to consider the boundary of the following two-variable case.

Suppose \(a,b\leq t\leq c\), and set \(z=a+b\), \(w=ab\leq z^2/4\). If \(c\geq1-t\), equivalently \(z\leq t\), the upper-crossing term gives

\[
K(t)=-3wz\geq-\frac34z^3
\geq-\frac38t^2.
\]

If \(c\leq1-t\), then \(t\leq z\leq\min(2t,1-t)\), and

\[
K(t)=\frac32(t-z)^2-3wz
\geq\frac32(t-z)^2-\frac34z^3.
\]

For \(t>0\), put \(r=z/t\in[1,2]\). Since \(z\leq1-t\), we have \(t\leq1/(r+1)\). Consequently,

\[
\begin{aligned}
\frac{2(t-z)^2-z^3+t^2}{t^2}
&=2(r-1)^2+1-r^3t\\
&\geq\frac{r^3-2r^2-r+3}{r+1}\\
&=\frac{1-(r-1)(2-r)(r+1)}{r+1}>0.
\end{aligned}
\]

The final numerator is at least \(1-3/4=1/4\), because \((r-1)(2-r)\leq1/4\) and \(r+1\leq3\). This proves (9) in this case as well.

Finally, if all three variables are at most \(t\), then none has an upper crossing and

\[
K(t)=3abc-3(ab+ac+bc)+3t^2-3t+\frac32.
\]

The product \((1-a)(1-b)(1-c)=ab+ac+bc-abc\leq8/27\) yields

\[
K(t)+\frac34t^2
\geq\frac{15}{4}t^2-3t+\frac{11}{18}
=\frac{15}{4}\left(t-\frac25\right)^2+\frac1{90}>0.
\]

The case \(t=0\) is immediate, completing the proof of (9).

Let \(d(u-v)\in[0,1/2]\) be circular distance. Its square has the absolutely convergent Fourier series

\[
d(t)^2=\frac1{12}
+\frac1{\pi^2}\sum_{m\geq1}
\frac{(-1)^m\cos(2\pi mt)}{m^2}.
\]

Because the difference measure has Fourier coefficients \(|\rho_m|^2\in[0,1]\),

\[
\begin{aligned}
\iint d(u-v)^2\,d\rho(u)d\rho(v)
&=\frac1{12}+\frac1{\pi^2}
\sum_{m\geq1}\frac{(-1)^m|\rho_m|^2}{m^2}\\
&\leq\frac1{12}+\frac1{\pi^2}
\sum_{m\text{ even}}\frac1{m^2}
=\frac18.
\end{aligned}
\]

Integrating (9) now gives the lower bound \(-3/32\) in (4). This is deliberately a nonsharp lower bound; its strict separation from \(-1/9\) is enough to establish the sharp absolute maximum.

## Angular offset

For equal angular radii \(p=e^{-s+i s u}\), \(q=e^{-s+i s v}\), with limiting scalar phases of product one, the leading real part of the exact letter expression contributes

\[
-\frac{2(u+v)}{(1+u^2)(1+v^2)}\,
\mathcal F(\delta,\rho)
\tag{10}
\]

to \(s^2\) times the canonical energy. This follows from

\[
\prod_i(1-e^{2\pi im\delta_i})
=-2i\sum_i\sin(2\pi im\delta_i),
\qquad
\operatorname{Re}\frac{i}{(1-iu)(1-iv)}
=-\frac{u+v}{(1+u^2)(1+v^2)}.
\]

The other sharp factor is

\[
\sup_{u,v\in\mathbb R}
\frac{2|u+v|}{(1+u^2)(1+v^2)}
=\frac{3\sqrt3}{4}.
\tag{11}
\]

Indeed, write \(u=\tan A\), \(v=\tan B\), with \(A,B\in(-\pi/2,\pi/2)\). The expression without the factor two is

\[
|\sin(A+B)|\cos A\cos B
\leq\frac12|\sin(A+B)|[1+\cos(A+B)].
\]

The right side is maximized when \(\cos(A+B)=1/2\); equality in the first inequality requires \(A=B\). Thus the maximizers are \(u=v=\pm1/\sqrt3\).

Combining (2) and (11), the maximum of (10) is

\[
\boxed{\frac{\pi^3}{6\sqrt3}.}
\tag{12}
\]

One maximizing choice is \(\delta_i=1/3\), \(u=v=-1/\sqrt3\), and a clumped limiting eigenvalue measure. Its conjugate is another. A root resonance of joint order \(k\) replaces \(\rho_m\) by \(\rho_{km}\), replaces the scalar phases by their \(k\)-th powers, and multiplies the functional by \(k^{-3}\). Thus no such sector can increase this leading constant. The needed uniform limiting argument, including phases approaching resonances at other rates and the Haar term, belongs to [cardy-bound.md](cardy-bound.md).

The elementary proof above is complete as written, but has not undergone an independent review.
