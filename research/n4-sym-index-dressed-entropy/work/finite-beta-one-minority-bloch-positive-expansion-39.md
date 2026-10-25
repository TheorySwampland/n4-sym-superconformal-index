# A positive Bloch determinant expansion for one minority root

Date: 2026-10-25. For every cell size \(l=k+1\), the two-color branch with one \(A\)-root and \(k\) \(B\)-roots is regular throughout \(|\lambda|<1\). Its frozen Bloch determinant has an explicit positive Newton expansion. A common-sector estimate proves that this determinant is nonzero at every real frequency \(0<\theta<1\), uniformly on compact coupling disks. This is an all-size result for the fractions \(1/(k+1)\) and, after exchanging colors, \(k/(k+1)\).

The proof is algebraic and uses the coefficient conjugacy of [the general Bloch pencil](finite-beta-quasipolynomial-bloch-pencil-38.md) and the balanced terminating transformation [DLMF 16.4.14](https://dlmf.nist.gov/16.4.E14). It does not settle arbitrary color fractions, the variable-cell inverse, the nonlinear original-index saddle, or the entropy asymptotic. The deduction awaits separate independent review.

## Cell branch

Fix \(k\ge1\), put \(l=k+1\), and choose

\[
A(z)=z-1,\qquad
B(z)=\sum_{j=0}^k B_jz^j
={}_2F_1\!\left(\begin{matrix}-k,1-\lambda\\-k-\lambda\end{matrix};z\right),
\qquad
B_j=\frac{(-k)_j(1-\lambda)_j}{(-k-\lambda)_j\,j!}.
\tag{1}
\]

The normalization of \(B\) is immaterial. Substituting \(A=z-1\) into the cell equation gives

\[
z(1-z)B''+
\bigl[-k-\lambda+(k+\lambda-2)z\bigr]B'
+k(1-\lambda)B=0,
\tag{2}
\]

which is exactly the hypergeometric equation for (1). At \(\lambda=0\), one has \(B=1+z+\cdots+z^k\), so \(AB=z^{k+1}-1\) and this is the uniform-cell continuation.

For \(|\lambda|<1\), every denominator in the finite sum (1) is nonzero, and

\[
B(0)=1,\qquad
B_k=\frac{(1-\lambda)_k}{(1+\lambda)_k}\ne0,
\qquad
B(1)=\frac{(-k-1)_k}{(-k-\lambda)_k}
=\frac{(k+1)!}{(1+\lambda)_k}\ne0.
\tag{3}
\]

The value at one is Chu–Vandermonde's finite summation. Hence \(B\) has degree \(k\), no zero root, and no root at the \(A\)-root. A multiple root \(z_0\notin\{0,1\}\) would satisfy \(B(z_0)=B'(z_0)=0\); uniqueness for the ordinary differential equation (2) at that ordinary point would force \(B\equiv0\). All roots are therefore simple, nonzero, and mutually distinct throughout the disk. Since the disk is simply connected, the roots can be labeled holomorphically on it, and each labeled root admits a holomorphic logarithm.

The boundary \(\lambda=1\) is different: in this normalization \(B\to1\), so all \(k\) roots escape to infinity. Polynomial identities below continue to that boundary, but the regular finite cell does not.

## Coefficient determinant

Set \(t=\theta\in(0,1)\) and \(s=t(1-t)\). In the domain basis consisting of the scalar \(a\) and the monomials \(b_j=z^j\), \(0\le j<k\), the multiplication pencil has

\[
K(a,b)=aB+(z-1)b.
\]

Thus its \(b_j\)-column is \(z^{j+1}-z^j\), while the quasipolynomial linearization has the \(b_j\)-column

\[
U_jz^{j+1}-V_jz^j,
\qquad
U_j=(j+t-k)(j+t+1-\lambda),
\qquad
V_j=(j+t)(j+t-l-\lambda).
\tag{4}
\]

Its \(a\)-column has coefficient \(B_jH_j\) at \(z^j\), where

\[
H_j=(j+t)(j+t-l)-\lambda j+\lambda kt.
\tag{5}
\]

With increasing monomial order in the target and the stated domain order, \(\det K=B(1)\). Cofactor expansion along the \(a\)-column therefore gives the exact identity

\[
D_k(t,\lambda):=\frac{\det H_t}{\det K}
=
\frac{\displaystyle\sum_{j=0}^k
B_jH_j\prod_{i<j}V_i\prod_{i=j}^{k-1}U_i}
{B(1)}.
\tag{6}
\]

Empty products are one. The physical frozen symbol satisfies

\[
\det J(t)
=\left(\frac{4\pi^2}{l^2}\right)^lD_k(t,\lambda).
\tag{7}
\]

## Positive Newton expansion

Define

\[
Q_m(u)=\prod_{j=1}^m(j^2-u)=(1-\lambda)_m(1+\lambda)_m,
\qquad u=\lambda^2,
\qquad Q_0=1.
\]

Then

\[
\boxed{
D_k(t,\lambda)=(-1)^{k+1}sP_k(s,\lambda^2),
\qquad
P_k(s,u)=\sum_{m=0}^k
\binom{k}{m}\binom{k+1}{m}
(t)_{k-m}(1-t)_{k-m}\,Q_m(u).
}
\tag{8}
\]

The expression is a polynomial in \(s\), because

\[
(t)_r(1-t)_r
=\prod_{j=0}^{r-1}\bigl[s+j(j+1)\bigr].
\tag{9}
\]

For real \(0<t<1\), every coefficient of every \(Q_m\) in (8) is strictly positive. Three specializations are

\[
\begin{aligned}
P_k(0,u)&=(k+1)\prod_{j=1}^k(j^2-u),\\
P_k(s,0)&=\prod_{j=1}^k\bigl[s+j(j+1)\bigr],\\
P_k(s,1)&=s\prod_{j=1}^{k-1}\bigl[s+j(j+1)\bigr].
\end{aligned}
\tag{10}
\]

The first and third follow directly from (8); the second also follows from the uniform-cell eigenvalues \((j+t)(j+t-l)\), \(0\le j<l\), at \(\lambda=0\).

### Finite telescoping identity

A proof of (8) can be made with one finite telescoping step. Work first at generic parameters to avoid removable hypergeometric singularities. Put

\[
C=(t-k)_k(t+1-\lambda)_k,
\]

and introduce the finite summands

\[
\begin{aligned}
T_j&=\frac{(-k)_j(1-\lambda)_j(t)_j(t-l-\lambda)_j}
{(-k-\lambda)_j(t-k)_j(t+1-\lambda)_j\,j!},\\
S_j&=\frac{(-k)_j(-\lambda)_j(t)_j(t-l-\lambda)_j}
{(-k-\lambda)_j(t-l)_j(t+1-\lambda)_j\,j!},\\
F_j&=\frac{(-k)_j(-\lambda)_j(t)_j(t-l-\lambda)_j}
{(-k-\lambda)_j(t-k)_j(t+1-\lambda)_j\,j!}.
\end{aligned}
\tag{11}
\]

The numerator of (6) is \(C\sum_j H_jT_j\), and

\[
T_j=-\frac{j-\lambda}{\lambda}F_j,
\qquad
S_j=\frac{j+t-l}{t-l}F_j.
\tag{12}
\]

Set

\[
\begin{aligned}
\alpha(j)&=(j-k)(j+t)(j-\lambda)(j+t-l-\lambda),\\
\beta(j)&=(j-k-\lambda)(j+t-k)(j+t+1-\lambda)(j+1).
\end{aligned}
\]

Direct polynomial expansion gives

\[
\alpha(j)-\beta(j-1)
=(j-\lambda)H_j+\lambda tl(j+t-l),
\qquad
\frac{F_{j+1}}{F_j}=\frac{\alpha(j)}{\beta(j)}.
\tag{13}
\]

Consequently,

\[
\begin{aligned}
\sum_{j=0}^k
\bigl[(j-\lambda)H_j+\lambda tl(j+t-l)\bigr]F_j
&=\sum_{j=0}^k
\bigl[\beta(j)F_{j+1}-\beta(j-1)F_j\bigr]\\
&=0.
\end{aligned}
\]

The lower boundary vanishes because \(\beta(-1)=0\); the upper boundary vanishes because \((-k)_{k+1}=0\). Equations (12)–(13) prove

\[
\sum_{j=0}^k H_jT_j=tl(t-l)\sum_{j=0}^k S_j.
\tag{14}
\]

### Balanced transformation

Consider the balanced terminating series

\[
G={}_4F_3\!\left(
\begin{matrix}-k,-k,t,1-t\\2,-k-\lambda,-k+\lambda\end{matrix};1
\right).
\]

Apply [Whipple's transformation, DLMF 16.4.14](https://dlmf.nist.gov/16.4.E14), with

\[
n=k,\quad a=t,\quad b=-k,\quad c=1-t,\quad
 d=-k-\lambda,\quad e=2,\quad f=-k+\lambda.
\]

Its balance condition is \(d+e+f=a+b+c+1-k\), and its prefactor gives

\[
G=\frac{(2-t)_k(1+t-\lambda)_k}
{(k+1)!(1-\lambda)_k}\sum_{j=0}^k S_j.
\tag{15}
\]

Use (3), (14), \((t-k)_k=(-1)^k(1-t)_k\), and
\((2-t)_k/(1-t)_k=(l-t)/(1-t)\). Equation (6) becomes

\[
D_k=(-1)^{k+1}s\,(k+1)Q_k(\lambda^2)G.
\tag{16}
\]

Finally, the term with series index \(r=k-m\) in \((k+1)Q_kG\) equals the term with index \(m\) in (8), since

\[
\frac{Q_k}{(-k-\lambda)_r(-k+\lambda)_r}=Q_{k-r},
\qquad
\frac{(k+1)(-k)_r^2}{(2)_r\,r!}
=\binom{k}{k-r}\binom{k+1}{k-r}.
\]

This proves (8) at generic parameters. All sides are rational identities before cancellation and polynomial identities afterward, so continuation supplies every removable parameter value, including \(\lambda=0\).

## Sector estimate

Let \(|u|\le1\) and first suppose \(u\ne1\). Every factor \(j^2-u\) has positive real part; its argument has the opposite sign to \(\operatorname{Im}u\). The arguments of \(Q_0,\ldots,Q_k\) therefore lie in one interval starting at zero, whose width is bounded by

\[
\sum_{j=1}^k\arcsin\frac1{j^2}
\le\frac\pi2+\sum_{j=2}^{\infty}\frac1{j^2-1}
=\frac\pi2+\frac34<\pi.
\tag{17}
\]

Here \(\arcsin x\le x/(1-x)\) for \(0\le x<1\), and the last series telescopes. A common rotation places every \(Q_m\) in a sector centered on the positive real axis with half-angle at most \(\pi/4+3/8\). Define

\[
c_0=\cos\left(\frac\pi4+\frac38\right)>0.
\]

Because all Newton coefficients in (8) are positive,

\[
\boxed{
|P_k(s,u)|\ge c_0\sum_{m=0}^k
\binom{k}{m}\binom{k+1}{m}
(t)_{k-m}(1-t)_{k-m}|Q_m(u)|>0.
}
\tag{18}
\]

At \(u=1\), all \(m\ge1\) terms vanish and the \(m=0\) term is positive, so the same inequality and nonvanishing conclusion hold there by continuity. The polynomial is therefore zero-free on the entire closed disk \(|u|\le1\) whenever \(s>0\). The regular frozen cell conclusion uses \(|\lambda|<1\).

For \(|\lambda|\le r<1\), keeping only the \(m=k\) term gives the useful frequency-independent lower bound

\[
\boxed{
|P_k(s,\lambda^2)|
\ge c_0(k+1)\prod_{j=1}^k(j^2-r^2),
\qquad 0<t<1.
}
\tag{19}
\]

Thus the physical determinant obeys

\[
|\det J(t)|
\ge
\left(\frac{4\pi^2}{l^2}\right)^l
s\,c_0(k+1)\prod_{j=1}^k(j^2-r^2).
\tag{20}
\]

This preserves precisely the one acoustic factor \(s\). For each fixed \(k\) and \(r<1\), compactness of the regular labeled cell branch and the explicit adjugate formula also give a frozen inverse estimate

\[
\|J(t)^{-1}\|\le\frac{C_{k,r}}{t(1-t)},
\qquad |\lambda|\le r,\quad 0<t<1.
\tag{21}
\]

The constant includes the chosen logarithm branch and the finite-dimensional changes of basis. No bound uniform in \(k\), and no inverse for a varying or nonperiodic cell sequence, is asserted.

## Endpoint and outside-disk limitation

The first identity in (10) implies \(P_k(0,\lambda^2)\ne0\) for \(|\lambda|<1\). Hence the determinant has a simple frequency zero at \(t=0\), so the zero-frequency cell matrix has rank \(l-1\). Its only kernel is the common translation. This also verifies finite-cell nondegeneracy across the whole open coupling disk.

There cannot be a frequency-uniform open neighborhood crossing the real coupling \(\lambda=1\). At \((s,u)=(0,1)\), the polynomial has a simple zero in \(u\), and (10) gives

\[
\partial_sP_k(0,1)=(k-1)!k!,
\qquad
\partial_uP_k(0,1)=-(k+1)\prod_{j=2}^k(j^2-1).
\]

The real implicit-function branch of zeros therefore has

\[
\boxed{
u_*(s)=1+\frac{2}{(k+1)^2}s+O(s^2),
\qquad
\lambda_*(s)=1+\frac1{(k+1)^2}s+O(s^2).
}
\tag{22}
\]

For small positive \(s\), these are real nonzero-frequency determinant zeros just outside the coupling disk. Near \(\lambda=1\), the polynomial \(B\) has degree \(k\) whenever \(\lambda\ne1\); (2)–(3) still exclude root collisions at these nearby generic values. Thus (22) reflects an actual frozen Bloch singularity on the nearby regular continuation, not merely a formal zero caused by a vanished normalization. A coupling path extending outside the disk must be compared with this frequency-dependent zero set. The original-index entropy problem remains open.
