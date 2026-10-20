# Fixed-rank obstruction for the complete node source

Date: 2026-10-20. At the strict complex parameters \(q=u=iV\), \(0<V<1\), a normalized matrix element of the complete original-node operator at each fixed rank \(N\ge1\) grows like \(\exp(2VN\sqrt r)\), up to a power of the source degree \(r\). The coefficient of \(N\sqrt r\) survives the complete node integral. Consequently neither a uniform \(\exp(C\sqrt{Nr})\) source bound nor a common \(\exp(C\sqrt r)\) envelope with a polynomial source cost per rank can hold for this operator. This also excludes the corresponding proposed bounds on complete interpolation-degree groups. The result concerns the full source, rather than a separated normal packet. The derivation below awaits independent review.

## Exact matrix element

Use the ordinary source frame of [the row-source note](ward-node-row-source.md). Its enlarged kernel is \(\Phi_N=\mathcal K_{\mathsf B_NJ}\), where \(Jp_m=-p_m\). Thus

\[
\mathcal K_{\mathsf B_N}(F,G)
=\operatorname{Exp}[FG]\,
\mathbb E_{U(N)}
\operatorname{Exp}\!\left[
(q+u-qu)ZZ^{-1}+(1-u)FZ-(1-q)GZ^{-1}
\right].
\tag{1}
\]

All alphabet expressions are plethystic. Equivalently,

\[
\mathsf B_N f[F]
=\mathbb E_{U(N)}W_{q,u}(U)\,
\operatorname{Exp}[(1-u)FZ]\,
f[F-(1-q)Z^{-1}],
\quad
W_{q,u}(U)=\operatorname{Exp}[(q+u-qu)ZZ^{-1}].
\tag{2}
\]

For strict parameter moduli, the series defining \(W_{q,u}\) converges uniformly on \(U(N)\); it is a smooth, generally complex, central function.

Set

\[
v_r=\frac{p_1^r}{\sqrt{r!}},
\qquad
M=(1-q)(1-u),
\qquad
b_{N,r}=\langle v_r,\mathsf B_Nv_r\rangle_{\rm Hall}.
\]

The vector \(v_r\) has Hall norm one. Only mode-one annihilation and creation contribute to this diagonal, so (2) gives the exact identity

\[
\boxed{
b_{N,r}
=\mathbb E_{U(N)}W_{q,u}(U)
L_r\!\left(M|\operatorname{Tr}U|^2\right),
\qquad
L_r(z)=\sum_{j=0}^r\binom rj\frac{(-z)^j}{j!}.
}
\tag{3}
\]

This includes the diagonal node factors and the complete Haar normalization.

## Fixed-rank asymptotic

Fix \(N\ge1\) and \(0<V<1\), and put

\[
q=u=iV,\qquad
a=V+i,\qquad
M=(1-iV)^2=-a^2,\qquad
\kappa=\frac{1+V^2}{(1-iV)^2}.
\tag{4}
\]

In particular, \(\operatorname{Re}a=V>0\). Then

\[
\boxed{
b_{N,r}
=
K_N(V)\,r^{-N^2/4}
e^{2Na\sqrt r}\bigl(1+o(1)\bigr),
\qquad r\longrightarrow\infty,
}
\tag{5}
\]

where

\[
\boxed{
K_N(V)
=
\frac{\prod_{j=1}^{N-1}j!}
{2^{N(N+1)/2}\pi^{N/2}}\,
\kappa^{N^2}e^{MN^2/2}a^{-N^2/2}
\ne0.
}
\tag{6}
\]

Powers of \(a\) use its branch in the right half-plane. The empty factorial product for \(N=1\) equals one. No uniformity in \(N\) is asserted or needed.

For the proof, Perron's outer Laguerre asymptotic, in [Deaño–Huertas–Marcellán, equation (3)](https://arxiv.org/pdf/1301.4266), gives uniformly for \(x\) in a compact subinterval of \((0,\infty)\),

\[
L_r(Mx^2)
=
\frac{e^{Mx^2/2}}{2\sqrt\pi\,(ax)^{1/2}}\,
r^{-1/4}e^{2ax\sqrt r}
\bigl(1+O(r^{-1/2})\bigr).
\tag{7}
\]

Indeed, the arguments \(Mx^2\) lie off the positive real axis and \(\sqrt{-Mx^2}=ax\). This is the only special-function asymptotic used.

The maximum of \(x=|\operatorname{Tr}U|\) is \(N\), attained exactly on the central circle \(U=e^{i\phi}I\). In Weyl coordinates near that circle, write

\[
\theta_j=\phi+\eta_j,\qquad
\eta\in H:=\left\{\eta\in\mathbb R^N:\sum_j\eta_j=0\right\}.
\]

The local changes in the trace and Haar density are

\[
\begin{aligned}
\left|\sum_j e^{i\eta_j}\right|
&=N-\frac12|\eta|^2+O(|\eta|^4),\\
\prod_{i<j}|e^{i\eta_i}-e^{i\eta_j}|^2
&=\prod_{i<j}(\eta_i-\eta_j)^2\bigl(1+O(|\eta|^2)\bigr).
\end{aligned}
\tag{8}
\]

At the central circle,

\[
W_{iV,iV}(e^{i\phi}I)
=\exp\!\left(
N^2\sum_{m\ge1}\frac{2(iV)^m-(-V^2)^m}{m}
\right)
=\kappa^{N^2}.
\tag{9}
\]

This nonzero value is independent of \(\phi\). The Jacobian is
\(d\theta_1\cdots d\theta_N=\sqrt N\,d\phi\,d_H\eta\).
After the center integral and the Weyl factor \(1/(N!(2\pi)^N)\), the local measure therefore has coefficient
\(\sqrt N/(N!(2\pi)^{N-1})\).

Substitute (7)–(9) in (3), and scale \(\eta=r^{-1/4}y\). The transverse measure and the squared Vandermonde contribute
\(r^{-(N^2-1)/4}\), while (7) supplies the remaining \(r^{-1/4}\). The limiting transverse integral is

\[
J_N(a)
=\int_H e^{-a|y|^2}
\prod_{i<j}(y_i-y_j)^2\,d_Hy
=a^{-(N^2-1)/2}J_N(1).
\tag{10}
\]

The equality first follows by scaling for positive real \(a\), then by holomorphic continuation to \(\operatorname{Re}a>0\). In particular it is nonzero. Its value is

\[
J_N(1)
=
2^{-N(N-1)/2}\pi^{(N-1)/2}
\prod_{j=1}^N j!.
\tag{11}
\]

One direct evaluation is to adjoin the orthogonal center coordinate, whose Gaussian integral is \(\sqrt\pi\), and use the Vandermonde determinant with monic Hermite polynomials. Their squared norms are \(\sqrt\pi\,2^{-j}j!\); determinant integration gives (11).

The local limit is justified by dominated convergence. On a sufficiently small fixed neighborhood of \(H=0\), the real part of the centered exponent is at most \(-cV\sqrt r\,|\eta|^2\). After scaling, a Gaussian times a fixed polynomial dominates the Vandermonde and the bounded amplitudes. Combining (7), the measure coefficient, (9), and (10)–(11) gives exactly (6).

For completeness, the complement is exponentially smaller. Outside a sufficiently small central neighborhood, compactness gives \(x\le N-\varepsilon\) for some \(\varepsilon>0\). On \(x\in[\delta,N-\varepsilon]\), uniformity in (7) gives growth at most a fixed power of \(r\) times \(e^{2V(N-\varepsilon)\sqrt r}\). For \(0\le x\le\delta\), the defining finite sum gives

\[
\begin{aligned}
|L_r(Mx^2)|
&\le\sum_{j=0}^r\frac{(r|M|x^2)^j}{(j!)^2}\\
&\le \exp(2\sqrt{|M|}\,x\sqrt r).
\end{aligned}
\tag{12}
\]

The last inequality follows by bounding the diagonal subseries of
\(e^s e^s\), with \(s=\sqrt{r|M|}\,x\).
Choose \(\delta>0\) so that \(\sqrt{|M|}\delta<VN\). Since \(W_{iV,iV}\) is bounded on the compact group, this part is also exponentially smaller than (5). This proves the full asymptotic, including the nonzero leading coefficient.

## Complete source norm

Let \(\overline\Phi_{N,r}(Q,U)\) denote the entrywise absolute Taylor coefficient majorant in the Schur basis. The operator \(J\) is a signed permutation of that basis, so multiplication by \(J\) does not change the operator norm of the majorant. Pointwise domination and (3)–(5) imply

\[
\boxed{
\liminf_{r\to\infty}
\frac{\log\|\overline\Phi_{N,r}(V,V)\|_{\rm op}}{\sqrt r}
\ge 2VN,
\qquad N\ge1.
}
\tag{13}
\]

The same lower bound holds for the evaluated Hall operator norm of \(\mathsf B_N(iV,iV)\). Thus coefficientwise majorization is not responsible for this growth.

In particular, there cannot be constants \(A,C\), independent of \(N,r\), and arbitrary finite rank factors \(M_N\), such that

\[
\|\overline\Phi_{N,r}(V,V)\|_{\rm op}
\le A M_N e^{C\sqrt{Nr}}
\quad\text{for every }N,r.
\tag{14}
\]

For each fixed \(N\), divide its logarithm by \(\sqrt r\) and let \(r\) tend to infinity. Equations (13)–(14) would give \(2VN\le C\sqrt N\) for every \(N\), a contradiction.

The same argument rules out a common envelope
\[
A M_N e^{C\sqrt r}[C(r+2)]^{cN}
\tag{15}
\]
with \(A,C,c\) independent of \(N,r\): its fixed-\(N\) square-root exponent is at most \(C\).

## Interpolation-degree consequence

Use the complete groups \(\mathsf C_D(\xi)\) of [the interpolation-degree note](ward-node-interpolation-degree.md), with

\[
\mathsf B(\xi)=G(\xi)\sum_{D\ge0}\xi^D\mathsf C_D(\xi).
\tag{16}
\]

Suppose that, at some fixed \(0<\rho<1\), their joint coefficient-majorant operator norms obeyed either

\[
\|\overline{\mathsf C_D|_{\Lambda_r}}\|_{\rho,V,V}
\le A_D(r+2)^{cD}e^{C\sqrt{Dr}}
\tag{17}
\]
or
\[
\|\overline{\mathsf C_D|_{\Lambda_r}}\|_{\rho,V,V}
\le A_D[C(r+2)]^{cD}e^{C\sqrt r},
\tag{18}
\]
where each \(A_D<\infty\), while \(C,c\) are independent of \(D,r\). These hypotheses allow arbitrary additional \(D\)-dependent factors, including \(e^{CD^2}\).

Extracting \(\xi^N\) in (16) involves only \(D\le N\). The finite scalar norm of \(G\), coefficient extraction at \(\rho\), and the triangle inequality would then bound the fixed-\(N\) square-root growth exponent of \(\mathsf B_N\) by \(C\sqrt N\) under (17), or by \(C\) under (18). Both contradict (13) for sufficiently large fixed \(N\). Thus these proposed full-group bounds are false, irrespective of the construction used to prove holomorphy.

## Scope

The obstruction preserves the complete node integral and uses independent complex tangential parameters within their strict bidisk. It does not refute a universal exponential source base \(L^r\), nor does it determine the physical index pressure. In particular, \(\exp(cN\sqrt r)\) is compatible with such a base after paying a quadratic rank factor. The obstruction explains why that quadratic loss cannot be removed through the proposed full-source operator bounds.

Cancellation in a more specific thermal, character, or physical contraction remains a separate possibility. No conclusion about those narrower contractions follows by replacing them with the full operator norm.
