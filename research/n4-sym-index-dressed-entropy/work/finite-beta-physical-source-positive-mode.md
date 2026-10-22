# One positive moment controls the physical gamma source

Date: 2026-10-22. At the actual benchmark and regulator \(\delta_N=\beta/N^2\), the periodic completion of the full gamma pair source has only \(O(N^{-1})\) total positive Fourier mass outside one fixed pair of characters. The distinguished character is \(\chi_0(X+Y\tau)=e^{2\pi iX}\). This gives a source bound for any actual Bethe configuration with controlled divisor clearance, including configurations outside the cyclic hard-elimination tube.

The finite-regulator statement is exact; it does not compare sampled values with a zero-regulator kernel near a moving pole. Together with a small \(\chi_0\)-moment, it supplies a subquadratic source bound on regular portions of a continuation. It does not resolve chiral contacts or bound the associated Jacobian and proper trace. These deductions await independent review.

## Physical kernel and character

Keep

\[
\tau=-\frac1{10}+\frac{i}{2\sqrt{15}},\qquad
y=\operatorname{Im}\tau,\qquad \beta=2\pi y,\qquad
p=e^{2\pi i\tau},\qquad \delta=\frac{\beta}{N^2}.
\tag{1}
\]

Write the additive flavor and its vertical coordinate as

\[
\eta=-\frac25+\frac{i\delta}{4\pi}
=X_\eta+\epsilon\tau,\qquad
\epsilon=\frac{\delta}{4\pi y}=\frac1{2N^2},\qquad
X_\eta=-\frac25+\frac{\epsilon}{10}.
\tag{2}
\]

The multiplicative flavor is \(a=e^{2\pi i\eta}\). The complete physical pair factor is

\[
W(z)=
\frac{\Gamma(a^2z;p,p)\Gamma(a^2/z;p,p)
\Gamma((p/a)z;p,p)^2\Gamma((p/a)/z;p,p)^2}
{\Gamma(z;p,p)\Gamma(1/z;p,p)}.
\tag{3}
\]

For \(u=X+Y\tau\), put

\[
f_\delta(u)=\log|W(e^{2\pi iu})|,\qquad
g_\delta(u)=\log|R(e^{2\pi iu})|,\qquad
\Phi_\delta(u)=f_\delta(u)-Yg_\delta(u).
\tag{4}
\]

The gamma shift relation gives \(f_\delta(u+\tau)-f_\delta(u)=g_\delta(u)\); the balanced multiplier \(R\) is elliptic. Thus \(\Phi_\delta\) is even and periodic on the fixed torus.

For the character
\[
\chi_{n,b}(u)=e^{2\pi i(nX+bY)},\qquad
w_{n,b}=n\tau-b,\qquad x_{n,b}=\operatorname{Re}w_{n,b},
\tag{5}
\]
write \(\widehat\Phi_\delta(n,b)\) for the normalized torus Fourier coefficient. Define

\[
\vartheta_{n,b}=2\pi(nX_\eta+b\epsilon)
=-\frac{4\pi n}{5}-2\pi\epsilon x_{n,b},
\]
\[
\begin{aligned}
D_\epsilon(\vartheta)
&=2-2\cos(2\vartheta)
+4\epsilon[\cos(2\vartheta)-\cos\vartheta],\\
C(\vartheta)&=2[\sin(2\vartheta)-2\sin\vartheta].
\end{aligned}
\tag{6}
\]

The exact answer at the actual regulator is

\[
\boxed{
\widehat\Phi_\delta(n,b)
=-\frac{y}{2\pi}
\left[
\frac{D_\epsilon(\vartheta_{n,b})}{|w_{n,b}|^2}
+\frac{C(\vartheta_{n,b})x_{n,b}}
{\pi|w_{n,b}|^4}
\right],\qquad (n,b)\ne(0,0),
}
\tag{7}
\]
\[
\boxed{\widehat\Phi_\delta(0,0)=\delta(1-\epsilon)^2.}
\tag{8}
\]

These coefficients are real. In particular their positive parts can be estimated without assuming a real contour for the particle positions.

## Periodic gamma primitive

Here is a direct derivation of (7)--(8). Define

\[
\begin{aligned}
T(u)&=\log|\theta(e^{2\pi iu};p)|
-\pi yY(Y-1),\\
H(u)&=\log|\Gamma(e^{2\pi iu};p,p)|
+(1-Y)\log|\theta(e^{2\pi iu};p)|
+\frac{2\pi y}{3}B_3(Y),
\end{aligned}
\tag{9}
\]

where \(B_3(Y)=Y^3-\frac32Y^2+\frac12Y\).
The theta and gamma shift identities show that both functions are periodic. Reflection gives \(T(-u)=T(u)\) and \(H(-u)=-H(u)\).

Their nonconstant Fourier coefficients are

\[
\widehat T(n,b)=-\frac{y}{2\pi|w_{n,b}|^2},
\qquad
\widehat H(n,b)=
\frac{iy\,x_{n,b}}{2\pi^2|w_{n,b}|^4}.
\tag{10}
\]

For completeness, when \(n>0\), the convergent gamma and theta expansions in \(0<Y<1\) reduce the second integral to

\[
\widehat H(n,b)=\frac1{2n}
\left[\frac1{Z^2}-\frac1{\widetilde Z^2}\right],
\qquad
Z=2\pi i(n\tau-b),\quad
\widetilde Z=2\pi i(n\bar\tau-b).
\tag{11}
\]

The endpoint exponentials cancel in this expression. Equation (10) follows immediately. For \(n=0\), the horizontal means in (9) are respectively \(\pi yY(1-Y)\) and \((2\pi y/3)B_3(Y)\); their one-dimensional Fourier series give the same formulas. The means are \(\widehat T(0,0)=\pi y/6\) and \(\widehat H(0,0)=0\).

Equivalently,

\[
\log|\Gamma(e^{2\pi iu};p,p)|
=H(u)+(Y-1)T(u)+J(Y),\qquad
J(Y)=\frac{\pi y}{3}Y(Y-1)(Y-2).
\tag{12}
\]

Use (12) at the additive pair flavors \(2\eta,\tau-\eta,0\), with multiplicities \(1,2,-1\), respectively. Their weighted vertical sum is \(2\), equal to their total multiplicity. Therefore the \(Y^2\) term in the polynomial pair sum cancels. Subtracting \(Yg_\delta\) gives the exact periodic identity

\[
\begin{aligned}
\Phi_\delta(u)={}&
H(u+2\eta)-H(u-2\eta)
-2H(u+\eta)+2H(u-\eta)\\
&+(2\epsilon-1)[T(u+2\eta)+T(u-2\eta)]\\
&-2\epsilon[T(u+\eta)+T(u-\eta)]+2T(u)
+4\pi y\epsilon(1-\epsilon)^2.
\end{aligned}
\tag{13}
\]

Applying (10) to (13) proves (7). The coefficients of the mean of \(T\) cancel, so its remaining constant is exactly (8).

## The zero-regulator sign

At \(\epsilon=0\), (7) reduces to the coefficient in [the uniform cyclic-source calculation](finite-beta-cyclic-source-height.md):

\[
\widehat\Phi_0(n,b)
=-\frac{y}{2\pi}
\left[
\frac{D_n}{|w_{n,b}|^2}
+\frac{C_nx_{n,b}}{\pi|w_{n,b}|^4}
\right],
\]
\[
D_n=2-2\cos(2\pi n/5),\qquad
C_n=2[\sin(2\pi n/5)+2\sin(4\pi n/5)].
\tag{14}
\]

The complete sign statement is

\[
\boxed{
\widehat\Phi_0(n,b)\le0
\quad\hbox{unless }(n,b)=(1,0)\hbox{ or }(-1,0).
}
\tag{15}
\]

Every coefficient with \(5\mid n\) is zero. In the other classes,
\[
\left|\frac{C_n}{D_n}\right|=
\begin{cases}
\cot(\pi/10),&n\equiv\pm1\pmod5,\\
\tan(\pi/5),&n\equiv\pm2\pmod5.
\end{cases}
\tag{16}
\]

Complete the square in
\[
D_n(x^2+n^2y^2)+(C_n/\pi)x.
\]
For \(|n|\ge4\), the \(n^2y^2\) term dominates even the larger ratio in (16). For \(n=\pm2,\pm3\), the smaller ratio suffices. Only \(n=\pm1\) remains. At \(n=1\), put \(q=\cot(\pi/10)/\pi\), so \(0<q<1\), and use \(x=-1/10-b\). The expression divided by \(D_1\) is
\[
x^2+y^2+qx.
\]
It is positive for every \(b\ne0\), and negative at \(b=0\). The negative-frequency case follows by evenness. This proves (15).

Denote the positive coefficient by

\[
\boxed{
\sigma=\widehat\Phi_0(1,0)
=-\frac{y}{2\pi}
\left[\frac{D_1}{|\tau|^2}
+\frac{C_1\operatorname{Re}\tau}{\pi|\tau|^4}\right]
=2.847004176971\ldots .
}
\tag{17}
\]

The decimal is descriptive; the sign proof and subsequent bounds use the exact expression.

## Positive mass at the actual regulator

The key finite-regulator factorization is

\[
\boxed{
D_\epsilon(\vartheta)
=4(1-\cos\vartheta)
[(1-\epsilon)+(1-2\epsilon)\cos\vartheta]\ge0,
}
\tag{18}
\]

for \(0\le\epsilon\le1/2\). Indeed the second bracket has minimum \(\epsilon\).
Because \(C(\vartheta)\) is bounded, (7) consequently gives the uniform positive-tail estimate

\[
(\widehat\Phi_\delta(n,b))_+
\le \frac{C}{|w_{n,b}|^3}.
\tag{19}
\]

At a fixed frequency, differentiating (6)--(7) in \(\epsilon\) gives

\[
|\widehat\Phi_\delta(n,b)-\widehat\Phi_0(n,b)|
\le C\epsilon\left(|w_{n,b}|^{-1}+|w_{n,b}|^{-2}\right).
\tag{20}
\]

The original lattice is fixed and has a positive shortest length. Therefore, for \(T\ge1\),

\[
\sum_{0<|w|\le T}|w|^{-1}\le CT,\qquad
\sum_{|w|>T}|w|^{-3}\le C/T.
\tag{21}
\]

For frequencies other than the two in (15), apply (20) inside the disk and (19) outside. Taking \(T=\epsilon^{-1/2}\) proves

\[
\boxed{
\sum_{(n,b)\notin\{(0,0),(1,0),(-1,0)\}}
(\widehat\Phi_\delta(n,b))_+
\le C\sqrt\epsilon=\frac{C}{N}.
}
\tag{22}
\]

Also \(\widehat\Phi_\delta(\pm1,0)=\sigma+O(\epsilon)\). Equation (22) controls the actual moving flavor. In particular, the infinitely many high-frequency perturbations of the zero coefficients in (14) have not been omitted.

## Smoothed source inequality

Let \(u_1,\ldots,u_N\) be arbitrary points on the original torus, and let
\[
\mu=\frac1N\sum_{i=1}^N\delta_{u_i},\qquad
\widehat\mu(n,b)=\frac1N\sum_i\overline{\chi_{n,b}(u_i)}.
\tag{23}
\]
Smooth \(\Phi_\delta\) by the flat heat multiplier
\(e^{-t^2|w_{n,b}|^2}\), and call the result \(\Phi_{\delta,t}\).
The Fourier sum is now absolutely convergent. Removing its diagonal gives

\[
\sum_{i<j}\Phi_{\delta,t}(u_i-u_j)
=\frac{N^2}{2}\sum_{n,b}
\widehat\Phi_\delta(n,b)e^{-t^2|w_{n,b}|^2}
|\widehat\mu(n,b)|^2
-\frac N2\Phi_{\delta,t}(0).
\tag{24}
\]

Near the vector divisor, \(\Phi_\delta(u)=2\log|u|+O(1)\), uniformly for the present small regulators. Thus
\(\Phi_{\delta,t}(0)=2\log t+O(1)\). Use \(|\widehat\mu|\le1\), (8), (17), and (22) in (24). Since \(N^2\epsilon=1/2\) and \(N^2\sqrt\epsilon=O(N)\), one obtains

\[
\boxed{
\sum_{i<j}\Phi_{\delta,t}(u_i-u_j)
\le \sigma N^2|\widehat\mu(1,0)|^2
+N\log(1/t)+CN,\qquad 0<t<t_0.
}
\tag{25}
\]

This inequality holds for every point configuration, with no Bethe or pencil assumption.

## Unsmoothing on a regular Bethe configuration

For an actual Bethe configuration, write
\[
\mathcal A_i=\prod_{j\ne i}R(e^{2\pi i(u_i-u_j)}).
\]
The completion identity is exact:

\[
\log|\mathcal W_N|
=\sum_{i<j}\Phi_\delta(u_i-u_j)
+\sum_iY_i\log|\mathcal A_i|.
\tag{26}
\]

The last term vanishes when all physical multipliers have modulus one, in particular on the Bethe target. Equation (26) retains the original gamma source and is valid for any choice of torus representatives.

Assume the nonzero pair differences have distance at least \(r\), with \(0<r<r_0\), from the physical vector and chiral divisor classes
\[
0,\qquad \pm\eta,\qquad \pm2\eta.
\tag{27}
\]
The logarithmic local expansions imply a second-derivative bound \(Cr^{-2}\) on disks avoiding these divisors, uniformly in \(\delta\). One can take, for example,
\[
t=\frac{c\,r}{N^2\sqrt{1+\log(1/r)}}
\tag{28}
\]
in the heat comparison. The local second-moment error summed over pairs is bounded, and the Gaussian tail reaching a divisor is exponentially smaller. Equations (25)--(28) give

\[
\boxed{
\log|\mathcal W_N|
\le \sigma N^2|\widehat\mu(1,0)|^2
+CN[\log(N+1)+\log(1/r)]
}
\tag{29}
\]

on the actual Bethe target. Off that target, add the exact final term of (26). In particular, polynomial divisor clearance costs only \(O(N\log N)\).

This is a sufficient regular-region criterion. It deliberately displays the contact cost rather than inferring divisor clearance from an integrable or algebraic parameterization.

## Whole-pencil bound and scope

For a cyclic subgroup
\[
H_{k,s}=\left\langle\frac{\tau+s}{k}\right\rangle,
\]
the character in (5) restricts to its generator as
\[
\chi_{n,b}\!\left(\frac{\tau+s}{k}\right)
=e^{2\pi i(ns+b)/k}.
\tag{30}
\]
Thus the positive character is always the fixed original-torus character \((n,b)=(1,0)\); it is not a character chosen anew in each reduced cusp.

Let \(Q_\varepsilon=Q_0+\varepsilon Q_1\), \(\varepsilon\in\mathbb P^1\), be the two-character theta pencil of [the uniform pencil-moment theorem](finite-beta-theta-pencil-low-moment.md), with degree \(N=3k\) and zeros counted with multiplicity. Its proved bound, applied to the fixed character above, is
\[
|\widehat\mu(1,0)|\le C\frac{H+\log(k+1)}{N},
\qquad N=3k,
\tag{31}
\]
uniformly over the entire projective pencil, including multiple-root parameters. Applying (25) gives the unconditional completed-source energy bound
\[
\boxed{
\sum_{i<j}\Phi_{\delta,t}
(u_i(\varepsilon)-u_j(\varepsilon))
\le C(H+\log(k+1))^2+3k\log(1/t)+Ck.
}
\tag{32}
\]

There is no root-separation condition in (32), because the kernel is smoothed. The regulator in that kernel is the original \(\delta_{3k}\), and the moment is taken on the original torus.

On a portion of the pencil that also lies on the actual Bethe target and has divisor clearance \(r\), equation (29) gives
\[
\boxed{
\log|\mathcal W_{3k}|
\le C(H+\log(k+1))^2
+Ck[\log(k+1)+\log(1/r)].
}
\tag{33}
\]

For the remaining wall labels outside the already controlled growth range,
\[
R=|w|^2\ge \exp(c\sqrt{\log k}),\qquad H=ky/R=o(k).
\tag{34}
\]
Choose any smoothing scale obeying
\[
e^{-C_0(H+\log^2(k+1))}\le t<t_0.
\tag{35}
\]
The whole-pencil right side of (32) is then \(o(k^2)\), uniformly in its projective parameter. More explicitly its possible costs are
\[
O\!\left(H^2+kH+k\log^2(k+1)\right)=o(k^2).
\tag{36}
\]
If an actual Bethe continuation additionally has \(\log(1/r)=o(k)\), (33) supplies the same conclusion for its unsmoothed gamma source. No conservation of the moment along a Volterra flow has been used.

The estimate concerns the completed actual-source energy and, on a regular Bethe configuration, the complete uncontracted gamma coefficient. At a chiral contact its ordinary scalar can have a pole. A finite-target limit still needs the physical blowup, canonical Jacobian, target transformation, and proper source class; simply sending \(t\) or \(r\) to zero in these inequalities gives no bound. Nor does the theta-pencil theorem assert that its whole pencil lies on the Bethe locus or belongs to one complete nearby physical group. Those contact and support questions remain separate from the uniform whole-pencil bound (32).

The finite-regulator periodic identity (13) was also compared directly with the original convergent gamma products at \(N=3,10\), with discrepancy below \(10^{-38}\). The factorization (18) and the mean polynomial in (8) were checked as exact polynomial identities. These checks support the normalization; the proof is (9)--(22).
