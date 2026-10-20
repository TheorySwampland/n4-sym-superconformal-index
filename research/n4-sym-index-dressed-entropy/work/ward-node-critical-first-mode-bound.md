# Critical first-mode bound for the node source

Date: 2026-10-20. For the evaluated node parameters \(q=u=iV\), \(0<V<1\), the normalized \(p_1^r\) diagonal has an explicit exponential upper bound throughout every fixed window \(N\le c\sqrt r\). A direct Cauchy estimate gives a base below \(L_*=(e^\pi-1)/2\) whenever \(c<c_*=1.3876038216\ldots\), uniformly in \(V\), with a scalar prefactor depending on \(V\). In particular, \(N\le\sqrt r\) admits the base \(3e^{3/4}=6.351\ldots\). This is an upper bound for one evaluated matrix element. It neither bounds the full Schur coefficient majorant nor settles all critical ratios \(N/\sqrt r\). The derivation awaits independent review.

## Exact diagonal

Use the operator and normalization of [the fixed-rank obstruction note](ward-node-fixed-rank-source-obstruction.md):

\[
b_{N,r}
=\left\langle\frac{p_1^r}{\sqrt{r!}},
\mathsf B_N\frac{p_1^r}{\sqrt{r!}}\right\rangle
=\mathbb E_{U(N)}W_V(U)L_r(MX),
\qquad
X=|\operatorname{Tr}U|^2,\quad M=(1-iV)^2.
\tag{1}
\]

Here \(0\le X\le N^2\), and

\[
W_V(U)
=\exp\!\left[
\sum_{m\ge1}\frac{f_m}{m}|\operatorname{Tr}U^m|^2
\right],
\qquad
f_m=2(iV)^m-(-V^2)^m.
\tag{2}
\]

All Haar integrals are normalized. No large-rank approximation enters (1).

## Uniform background bound

The positive part \(\gamma_m=\max(\operatorname{Re}f_m,0)\) is

\[
\gamma_m=
\begin{cases}
V^{2m},&m\ \text{odd},\\
0,&m\equiv2\pmod4,\\
2V^m-V^{2m},&m\equiv0\pmod4.
\end{cases}
\tag{3}
\]

Thus \(0\le\gamma_m<1\) and \(\sum_m\gamma_m<\infty\). The elementary Haar-to-Hall estimate gives

\[
\boxed{
\mathbb E_{U(N)}|W_V(U)|
\le K(V):=
\prod_{\substack{m\ge1\\m\ {\rm odd}}}(1-V^{2m})^{-1}
\prod_{\substack{m\ge1\\4\mid m}}(1-V^m)^{-2}<\infty,
}
\tag{4}
\]

uniformly in \(N\).

Indeed, for a partition \(\lambda\), Schur orthogonality gives
\(\mathbb E_{U(N)}|p_\lambda(U)|^2
=\sum_{\ell(\mu)\le N}|\chi^\mu(\lambda)|^2\le z_\lambda\).
Expand the positive exponential with coefficients \(\gamma_m/m\), apply this inequality term by term, and sum the resulting geometric series:

\[
\mathbb E_{U(N)}
\exp\!\left[\sum_m\frac{\gamma_m}{m}|\operatorname{Tr}U^m|^2\right]
\le\prod_m(1-\gamma_m)^{-1}.
\tag{5}
\]

Finite-mode truncation and monotone convergence justify the expansion. Dropping the negative real coefficients in (2) proves (4). The prefactor \(K(V)\) is allowed to diverge as \(V\uparrow1\).

## Cauchy estimate

The Laguerre generating function is

\[
\sum_{r\ge0}L_r(z)t^r
=\frac1{1-t}\exp\!\left[-\frac{zt}{1-t}\right],
\qquad |t|<1.
\tag{6}
\]

For \(0<\rho<1\), the map \(w=t/(1-t)\) sends \(|t|=\rho\) to the circle with center \(\rho^2/(1-\rho^2)\) and radius \(\rho/(1-\rho^2)\). Since \(\operatorname{Re}M=1-V^2\) and \(|M|=1+V^2\), its exact support function gives

\[
\max_{|t|=\rho}
\operatorname{Re}\!\left[-\frac{Mt}{1-t}\right]
=A_V(\rho)
:=
\frac{(1+V^2)\rho-(1-V^2)\rho^2}{1-\rho^2}
=\frac{\rho}{1+\rho}+\frac{V^2\rho}{1-\rho}.
\tag{7}
\]

Consequently, for every \(x\ge0\) and integer \(r\ge0\),

\[
\boxed{
|L_r(Mx)|
\le\frac{\rho^{-r}}{1-\rho}\exp[xA_V(\rho)].
}
\tag{8}
\]

Equations (1), (4), and (8) imply the exact bound

\[
|b_{N,r}|
\le\frac{K(V)}{1-\rho}\rho^{-r}
\exp[N^2A_V(\rho)].
\tag{9}
\]

In particular, whenever \(N\le c\sqrt r\),

\[
\boxed{
|b_{N,r}|
\le\frac{K(V)}{1-\rho}
\exp\!\left\{r\left[-\log\rho+c^2A_V(\rho)\right]\right\}.
}
\tag{10}
\]

For \(c=1\), choose \(\rho=1/3\). Then \(A_V(1/3)=1/4+V^2/2\), so

\[
\boxed{
|b_{N,r}|
\le\frac32K(V)
\left[3e^{1/4+V^2/2}\right]^r
\le\frac32K(V)(3e^{3/4})^r,
\qquad N\le\sqrt r.
}
\tag{11}
\]

This bound retains the original complex node before taking its absolute value.

## Optimized critical window

Uniformly for \(0<V<1\),
\(A_V(\rho)\le2\rho/(1-\rho^2)\).
Define

\[
F_c(\rho)=-\log\rho+\frac{2c^2\rho}{1-\rho^2}.
\tag{12}
\]

For \(c>0\), its unique minimizer \(\rho_c\in(0,1)\) satisfies

\[
c^2=\frac{(1-\rho_c^2)^2}{2\rho_c(1+\rho_c^2)}.
\tag{13}
\]

The right-hand side decreases strictly from \(+\infty\) to \(0\). Substitution into (12) gives

\[
F_c(\rho_c)
=-\log\rho_c+\frac{1-\rho_c^2}{1+\rho_c^2}.
\tag{14}
\]

For the comparison constant
\[
L_*=\frac{e^\pi-1}{2}=11.070346\ldots,
\]
let \(\rho_*\) be the unique solution of

\[
-\log\rho_*+\frac{1-\rho_*^2}{1+\rho_*^2}
=\log L_*,
\qquad
c_*^2=\frac{(1-\rho_*^2)^2}{2\rho_*(1+\rho_*^2)}.
\tag{15}
\]

Numerically,

\[
\rho_*=0.22329617155\ldots,\qquad
c_*=1.38760382164\ldots.
\tag{16}
\]

Thus every fixed \(0<c<c_*\) has

\[
|b_{N,r}|
\le\frac{K(V)}{1-\rho_c}L(c)^r,
\qquad
L(c):=\exp F_c(\rho_c)<L_*,
\qquad N\le c\sqrt r.
\tag{17}
\]

The constant \(c_*\) is the threshold of this particular optimized Cauchy bound. It is not asserted to be a threshold of the actual coefficient.

## Hille–Hardy envelope

A complementary estimate, useful without restricting \(x/r\), is

\[
\boxed{
|L_r((1-iV)^2x)|
\le e\sqrt{\frac{r+2}{2}}\,
\exp\!\left[\frac{1-V^2}{2}x+2V\sqrt{rx}\right],
\quad r\ge1,\quad x\ge0,\quad0\le V\le1.
}
\tag{18}
\]

Start with the \(\alpha=0\) case of the [Hille–Hardy formula, DLMF 18.18.27](https://dlmf.nist.gov/18.18.E27), continued to the two arguments \(z,\overline z\):

\[
\sum_{n\ge0}t^n|L_n(z)|^2
=\frac1{1-t}
\exp\!\left[-\frac{2t\operatorname{Re}z}{1-t}\right]
I_0\!\left(\frac{2|z|\sqrt t}{1-t}\right),
\qquad0<t<1.
\tag{19}
\]

Take \(z=Mx\), \(t=e^{-2s}\), and use \(I_0(y)\le e^y\) for \(y\ge0\). Extracting a single nonnegative summand yields

\[
\log|L_r(Mx)|
\le rs-\frac12\log(1-e^{-2s})
+\frac{1-V^2}{2}x
+\frac x2\left[(1+V^2)\operatorname{csch}s
-(1-V^2)\operatorname{coth}s\right].
\tag{20}
\]

The inequalities \(\operatorname{csch}s\le1/s\le\operatorname{coth}s\) bound the final bracket by \(2V^2/s\). Choose
\[
s=\max\!\left(V\sqrt{x/r},\,1/r\right).
\]
Then \(rs+V^2x/s\le2V\sqrt{rx}+1\), and
\(1-e^{-2s}\ge1-e^{-2/r}\ge2/(r+2)\).
This proves (18), including \(x=0\) and \(V=0\). For example, (18) and (4) give
\[
|b_{N,r}|
\le eK(V)\sqrt{\frac{r+2}{2}}
\exp\!\left[\frac{1-V^2}{2}N^2+2VN\sqrt r\right].
\tag{21}
\]
Equation (11) is stronger for the uniform numerical comparison at \(N\le\sqrt r\).

## Fixed-rank prefactor calibration

The fixed-rank asymptotic has a nonzero coefficient

\[
K_N(V)=
\frac{\prod_{j=1}^{N-1}j!}
{2^{N(N+1)/2}\pi^{N/2}}\,
\kappa^{N^2}e^{MN^2/2}(V+i)^{-N^2/2},
\qquad
\kappa=\frac{1+V^2}{(1-iV)^2}.
\tag{22}
\]

Its modulus satisfies \(|\kappa|=1\) and \(|V+i|=\sqrt{1+V^2}\). Euler–Maclaurin summation gives

\[
\log\prod_{j=1}^{N-1}j!
=\frac{N^2}{2}\log N-\frac{3N^2}{4}
+\frac N2\log(2\pi)-\frac1{12}\log N+O(1).
\tag{23}
\]

The linear terms cancel exactly in (22). Hence

\[
\log|K_N(V)|
=\frac{N^2}{2}\log N-a(V)N^2-\frac1{12}\log N+O(1),
\qquad
a(V)=\frac14+\frac{\log2}{2}+\frac{V^2}{2}
+\frac14\log(1+V^2).
\tag{24}
\]

If \(N/\sqrt r\to c>0\), the explicit prefactor alone therefore obeys

\[
\frac1r\log\!\left(|K_N(V)|r^{-N^2/4}\right)
\longrightarrow
\frac{c^2}{2}\log c-a(V)c^2.
\tag{25}
\]

This displays the cancellation between the \(N^2\log N\) contribution and the \(N^2\log r\) contribution. The frozen theorem establishes
\(b_{N,r}\sim K_Nr^{-N^2/4}e^{2N(V+i)\sqrt r}\) only with \(N\) fixed. Equation (25) is a statement about its explicit prefactor and supplies no uniform error estimate for that theorem. In particular, adding \(2Vc\) to (25) does not establish a critical growth rate for \(b_{N,r}\).

## Scope

The result controls the actual evaluated \(p_1^r\) diagonal on the parameter curve \(q=u=iV\), with \(V<1\) fixed as \(N,r\) vary. It proves compatibility with a source base below \(L_*\) within the bounded critical window (17). It gives no lower bound in that window, no conclusion for all \(c>0\), no full operator or Schur coefficient-majorant bound, and no determination of physical pressure.
