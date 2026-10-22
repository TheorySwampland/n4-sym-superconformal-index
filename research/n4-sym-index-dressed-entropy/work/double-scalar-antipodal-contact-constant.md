# Exact rational antipodal contact constant

This note evaluates the positive rational contact integral that arises after resolving two groups of physical scalar rows near opposite phases. It concerns this local contact integral only; it does not replace the full theta current, relative boundary completion, or coupled Abel estimate.

## Definition

For positive integers \(a,b\), put

\[
P_m(z)=\prod_{1\le i<j\le m}\frac{(z_i-z_j)^2}{1+(z_i-z_j)^2},
\qquad w(u)=\frac1{u^2+1/4},
\]

and fix \(x_1=0\). The contact constant is

\[
Z_{a,b}=\int_{\mathbb R^{a+b-1}}
 P_a(x)P_b(y)\prod_{i=1}^{a}\prod_{j=1}^{b}w(x_i-y_j)
 \prod_{i=2}^{a}\frac{dx_i}{2\pi}
 \prod_{j=1}^{b}\frac{dy_j}{2\pi}.
\tag{1}
\]

The variables remain labelled: there is no \(1/(a!b!)\) in (1). Translation invariance and the change of anchor from \(x_1\) to \(y_1\) give

\[
Z_{a,b}=Z_{b,a}.
\tag{2}
\]

All these constants are finite and strictly positive. For finiteness, retain only the cross edges of a spanning tree of the complete bipartite graph, bound each omitted cross factor by \(4\), and use \(P_aP_b\le1\). Removing tree leaves integrates each retained Cauchy factor to \(\int w(u)\,du/(2\pi)=1\). Hence

\[
0<Z_{a,b}\le 4^{(a-1)(b-1)}.
\tag{3}
\]

## Singleton evaluation

The exact answer when one group contains one row is

\[
\boxed{Z_{1,b}=\frac1{b!}.}
\tag{4}
\]

More generally, for \(c,\lambda>0\), define

\[
I_b(c,\lambda)=\int_{\mathbb R^b}
 \prod_{j=1}^{b}\frac1{y_j^2+c^2}
 \prod_{1\le i<j\le b}\frac{(y_i-y_j)^2}{\lambda^2+(y_i-y_j)^2}
 \prod_{j=1}^{b}\frac{dy_j}{2\pi}.
\tag{5}
\]

Then

\[
\boxed{
I_b(c,\lambda)=\prod_{k=0}^{b-1}\frac1{2c+\lambda k}
=\lambda^{-b}\frac{\Gamma(2c/\lambda)}{\Gamma(b+2c/\lambda)}.
}
\tag{6}
\]

Here \(I_0=1\). Formula (4) is \(c=1/2,\lambda=1\).

### Determinant reduction

The Cauchy determinant identity gives

\[
\prod_{i<j}\frac{(y_i-y_j)^2}{\lambda^2+(y_i-y_j)^2}
=\det_{i,j}\!\left[\frac{\lambda}{\lambda+i(y_i-y_j)}\right].
\tag{7}
\]

Use

\[
\frac{\lambda}{\lambda+iu}
=\lambda\int_0^\infty e^{-\lambda s}e^{-ius}\,ds,
\qquad
\int_{\mathbb R}\frac{e^{iuy}}{y^2+c^2}\frac{dy}{2\pi}
=\frac{e^{-c|u|}}{2c}.
\tag{8}
\]

Continuous Cauchy–Binet followed by Andréief therefore yields

\[
I_b(c,\lambda)=
\left(\frac\lambda{2c}\right)^b
\int_{[0,\infty)^b}
e^{-\lambda\sum_js_j}
\det_{i,j}[e^{-c|s_i-s_j|}]\,d^bs.
\tag{9}
\]

There is no remaining \(b!\) in (9): the \(1/b!\) from Cauchy–Binet cancels the \(b!\) from Andréief. The integral is absolutely justified by expanding finite determinants: the Fourier integrals have integrable Cauchy weights and all Laplace factors have exponential decay.

### Ordered gap evaluation

On \(0\le s_1\le\cdots\le s_b\), elementary row elimination gives

\[
\det[e^{-c|s_i-s_j|}]
=\prod_{j=2}^{b}\left(1-e^{-2c(s_j-s_{j-1})}\right).
\tag{10}
\]

For example, subtract \(e^{-c(s_b-s_{b-1})}\) times row \(b-1\) from row \(b\); all entries before the final column vanish. Iterating proves (10).

Let \(g_1=s_1\), \(g_j=s_j-s_{j-1}\) for \(j\ge2\). The \(b!\) equal ordering chambers give

\[
\begin{aligned}
I_b(c,\lambda)
&=b!\left(\frac\lambda{2c}\right)^b
\frac1{\lambda b}
\prod_{k=1}^{b-1}
\left(\frac1{\lambda k}-\frac1{\lambda k+2c}\right)\\
&=\frac1{2c}\prod_{k=1}^{b-1}\frac1{2c+\lambda k},
\end{aligned}
\tag{11}
\]

which proves (6).

## Fredholm form

The positive trace-class kernel

\[
T_{c,\lambda}(s,t)=\frac\lambda{2c}
e^{-\lambda(s+t)/2-c|s-t|},\qquad s,t\ge0,
\tag{12}
\]

has Fredholm coefficient \(I_b(c,\lambda)/b!\). Consequently

\[
\det(1+zT_{c,\lambda})
=\sum_{b=0}^{\infty}\frac{(z/\lambda)^b}{b!\,(2c/\lambda)_b}
={}_0F_1\!\left(;\frac{2c}\lambda;\frac z\lambda\right).
\tag{13}
\]

In the physical normalization,

\[
T(s,t)=e^{-\max(s,t)},\qquad
\det(1+zT)=\sum_{b=0}^{\infty}\frac{z^b}{(b!)^2}
=I_0(2\sqrt z).
\tag{14}
\]

The series in (14) is entire and fixes the convention for the modified Bessel function. Thus factorial suppression is an exact consequence of exclusion in a positive determinant, and survives the contact singularity.

## General bound

There are two useful refinements of (3). Define

\[
C_b=\int_{\mathbb R}w(u)^b\frac{du}{2\pi}
=\binom{2b-2}{b-1}.
\tag{15}
\]

For any real \(y_1,\ldots,y_b\), Hölder gives

\[
\int_{\mathbb R}\prod_{j=1}^{b}w(x-y_j)\frac{dx}{2\pi}
\le C_b.
\tag{16}
\]

In (1), drop \(P_a\), integrate \(x_2,\ldots,x_a\) using (16), then apply (4) to the remaining \(y\) integral. Together with (2),

\[
Z_{a,b}\le
\min\left\{\frac{C_b^{a-1}}{b!},\frac{C_a^{b-1}}{a!}\right\}.
\tag{17}
\]

A separate bound retains more of the exclusion. Keep \(P_{a-1}(x_2,\ldots,x_a)\), discard only its interaction with the fixed \(x_1\), and keep cross weights \(w(x_i-y_1)\) for \(i\ge2\). Bound the remaining \((a-1)(b-1)\) cross weights by \(4\). Formula (4), translated by \(y_1\), integrates \(x_2,\ldots,x_a\) to \(1/(a-1)!\), and then the \(y\) integral to \(1/b!\). Symmetry gives

\[
\boxed{
Z_{a,b}\le
\min\left\{
\frac{C_b^{a-1}}{b!},\,
\frac{C_a^{b-1}}{a!},\,
\frac{\min(a,b)\,4^{(a-1)(b-1)}}{a!b!}
\right\}.
}
\tag{18}
\]

Every bound includes the exact singleton case. No uniform sharp claim is made when both \(a\) and \(b\) grow.

## Balanced suppression

The balanced case admits a much stronger bound:

\[
\boxed{Z_{n,n}\le n!\,4^{-n(n-1)/2}.}
\tag{18a}
\]

To prove it, the Cauchy double alternant rewrites the entire integrand of (1) as

\[
\frac{\left|\det_{i,j}\left[\frac1{x_i-y_j+i/2}\right]\right|^2}
{\displaystyle\prod_{i<i'}[1+(x_i-x_{i'})^2]
 \prod_{j<j'}[1+(y_j-y_{j'})^2]}.
\tag{18b}
\]

Drop the reciprocal \(y\)-group denominator, which is at most one, and integrate \(y_1,\ldots,y_n\) by Andréief. The entrywise Gram integral is

\[
\int_{\mathbb R}
\frac1{x_i-y+i/2}\frac1{x_j-y-i/2}\frac{dy}{2\pi}
=\frac1{1-i(x_i-x_j)}.
\tag{18c}
\]

Its determinant is \(P_n(x)\), and therefore

\[
Z_{n,n}\le n!
\int_{\mathbb R^{n-1}}
\prod_{i<j}f(x_i-x_j)\prod_{i=2}^{n}\frac{dx_i}{2\pi},
\qquad f(u)=\frac{u^2}{(1+u^2)^2}.
\tag{18d}
\]

Both \(\sup f=1/4\) and \(\int f(u)\,du/(2\pi)=1/4\). Keep the factors of any spanning tree, bound each of the other \(\binom n2-n+1\) factors by \(1/4\), and integrate tree leaves. The total factor is \(4^{-\binom n2}\), proving (18a). In particular, the logarithm of this upper bound has a negative quadratic term \(-n^2\log2\).

For \(1\le a\le b\), keep \(a\) of the \(y\) variables in the balanced contact, retain the internal repulsion of the other \(b-a\) variables and their cross factors with \(x_1=0\), and bound their remaining cross factors by \(4\). Their singleton integral is \(1/(b-a)!\), so

\[
\boxed{
Z_{a,b}\le\frac{a!}{(b-a)!}\,
4^{(a-1)(b-a)-a(a-1)/2}.
}
\tag{18e}
\]

The symmetric statement holds for \(b\le a\). This is a finite rational contact bound; it does not control the coefficients or residual operations multiplying the contact in the full index.

## Two-row result

The separate derivation [Two-center contact](double-scalar-two-center-contact.md) evaluates every \(Z_{2,b}\), using a fourth-order Green operator and its two-dimensional boundary determinant. In its notation,

\[
\begin{aligned}
I_b(x)
&=\int_{\mathbb R^b}P_b(y)
\prod_{j=1}^{b}\frac1{(y_j^2+1/4)((y_j-x)^2+1/4)}
\prod_j\frac{dy_j}{2\pi}\\
&=\frac{\binom{2b}{b}}{b!\prod_{j=1}^{b}(x^2+j^2)}.
\end{aligned}
\tag{19}
\]

In particular,

\[
Z_{2,b}=\frac{\binom{2b}{b}}{(b!)^3}\frac b{b+1}
\left[\frac{3b}{2(2b-1)}-H_{2b-1}+H_{b-1}\right],
\tag{20}
\]

where \(H_0=0\). It follows that

\[
Z_{2,b}\sim
\left(\frac34-\log2\right)
\frac{4^b}{\sqrt{\pi b}\,(b!)^3}.
\tag{21}
\]

The first values are \(Z_{2,1}=1/2\), \(Z_{2,2}=1/12\), \(Z_{2,3}=7/864\), and \(Z_{2,4}=41/103680\). The rectangle hook-product extrapolation from \(Z_{1,b}\) and \(Z_{2,2}\) is false: at \((a,b)=(2,3)\) it would give \(1/144\), which differs from \(7/864\).

For \(a\ge2\), retaining one pair of \(x\) rows and applying (16) to each of the other rows gives the additional bound

\[
Z_{a,b}\le C_b^{a-2}Z_{2,b}.
\tag{22}
\]

The symmetric bound \(Z_{a,b}\le C_a^{b-2}Z_{2,a}\) holds for \(b\ge2\). Thus every fixed number \(a\ge2\) of rows inherits at least the cubic factorial suppression in \(b\), up to an exponential factor and a power of \(b\).

## Scope

Equations (4), (6), (18), and (18a)–(18e) have complete elementary derivations here. The complete two-center calculation is in the linked note, with a complementary [exterior-square derivation](double-scalar-two-center-exterior-square.md). The arbitrary \(a,b\) integral is positive and finite, with quadratic suppression proved for balanced groups, but its sharp joint growth remains open. Applying these constants to the original entropy problem still requires the physical scaling normalization, all simultaneous contact strata, and the signed relative Abel completion.
